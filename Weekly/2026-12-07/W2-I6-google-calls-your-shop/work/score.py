"""Quiet score for a signature explainer: soft pluck arpeggio + low pad, a soft chime on each scene change,
voice lines from vo/<id>.wav at the times in timing.json, music ducked about 7 dB under the voice,
two-pass loudnorm to -16 LUFS. Usage: python score.py [root_midi] [bpm]. Writes score_vo.wav."""
import json, subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt
SR = 44100
T = json.load(open("timing.json")); DUR = T["end"]; N = int(SR * DUR)
ROOT = int(sys.argv[1]) if len(sys.argv) > 1 else 62
BPM = float(sys.argv[2]) if len(sys.argv) > 2 else 92
rng = np.random.default_rng(7)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def tt(d): return np.arange(int(d * SR)) / SR
def lp(x, f): return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)
mus = np.zeros(N)
def put(sig, at, g=1.0):
    i = int(at * SR)
    if i >= N or i < 0: return
    s = sig[: N - i] * g; mus[i:i + len(s)] += s
def pluck(m, d=0.7):
    t = tt(d); f = hz(m)
    s = (np.sin(2*np.pi*f*t) + 0.25*np.sin(4*np.pi*f*t) + 0.08*np.sin(6*np.pi*f*t)) * np.exp(-t*6)
    return lp(s * np.minimum(1, t / 0.006), 3500)
def pad(ms, d):
    t = tt(d); s = sum(np.sin(2*np.pi*hz(m)*t + rng.uniform(0, 6)) + 0.3*np.sin(2*np.pi*hz(m)*1.003*t) for m in ms)
    env = np.minimum(1, t / 1.0) * np.minimum(1, (d - t) / 1.0)
    return lp(s, 800) * env
def chime():
    t = tt(1.4); s = sum(np.sin(2*np.pi*hz(ROOT + 24 + m)*t) * np.exp(-t*(3.5+i)) for i, m in enumerate([0, 7, 12]))
    return lp(s, 5000) * 0.5
R = ROOT
arp = [R, R+4, R+7, R+12, R+7, R+4, R+9, R+7]            # major, soft
chords = [[R-12, R-5, R, R+4], [R-15, R-8, R-3, R+4], [R-19, R-12, R-7, R-3], [R-17, R-10, R-5, R+2]]  # I vi IV V
beat = 60 / BPM / 2
k = 0; t = 0.0
while t < DUR - 1.2:
    put(pluck(arp[k % 8] + (12 if (k // 16) % 2 else 0)), t, 0.13); k += 1; t += beat
bar = 60 / BPM * 4
for i, c0 in enumerate(np.arange(0, DUR, bar)):
    put(pad(chords[i % 4], bar + 1.0), c0, 0.045)
for a in T["at"][1:]: put(chime(), a, 0.08)
fade = np.ones(N); fl = int(1.4 * SR); fade[-fl:] = np.linspace(1, 0, fl); mus *= fade
fi = int(0.03 * SR); mus[:fi] *= np.linspace(0.3, 1, fi)
vo = np.zeros(N)
cfg = json.load(open("vo_script.json", encoding="utf-8"))
for ln, at in zip(cfg["lines"], T["vo"]):
    with wave.open(f"vo/{ln['id']}.wav") as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
    i = int(at * SR); x = x[: N - i]; vo[i:i + len(x)] += x * 10 ** (ln.get("gain", 0) / 20)
env = lp(np.abs(vo), 5); duck = 1 - 0.55 * np.clip(env / 0.04, 0, 1)
mix = vo + mus * duck
mix = mix / max(1e-9, np.max(np.abs(mix))) * 0.9
st = (np.stack([mix, mix], 1) * 32767).astype(np.int16)
with wave.open("score_raw.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", "score_raw.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "score_raw.wav", "-af", af, "-ar", "44100", "score_vo.wav"], check=True)
print("wrote score_vo.wav", DUR, "s")
