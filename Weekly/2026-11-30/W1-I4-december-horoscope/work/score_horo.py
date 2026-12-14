"""Light score for the horoscope Reel: soft pluck arpeggio + pad (D major pentatonic, 100 BPM), a chime on each sign,
voice lines from vo/<id>.wav at VO_AT, music ducked under the voice, then loudnorm to -16 LUFS. Writes score_vo.wav."""
import json, subprocess, wave
import numpy as np
from scipy.signal import butter, sosfilt
SR = 44100; DUR = 37.3; N = int(SR * DUR)
VO_AT = [0.15, 2.95, 7.65, 12.9, 17.45, 22.15, 28.05, 32.9]
rng = np.random.default_rng(4)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def tt(d): return np.arange(int(d * SR)) / SR
def lp(x, f): return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)
mus = np.zeros(N)
def put(sig, at, g=1.0):
    i = int(at * SR)
    if i >= N: return
    s = sig[: N - i] * g; mus[i:i + len(s)] += s
def pluck(m, d=0.6):
    t = tt(d); f = hz(m)
    s = (np.sin(2*np.pi*f*t) + 0.3*np.sin(4*np.pi*f*t) + 0.1*np.sin(6*np.pi*f*t)) * np.exp(-t*7)
    return s * np.minimum(1, t / 0.004)
def pad(ms, d):
    t = tt(d); s = sum(np.sin(2*np.pi*hz(m)*t + rng.uniform(0, 6)) for m in ms)
    env = np.minimum(1, t / 1.2) * np.minimum(1, (d - t) / 1.2)
    return lp(s, 900) * env
def chime():
    t = tt(1.6); s = sum(np.sin(2*np.pi*hz(m)*t) * np.exp(-t*(3+i)) for i, m in enumerate([86, 93, 98]))
    return s * 0.5
beat = 60 / 100 / 2
pent = [62, 66, 69, 74, 71, 69, 66, 69]
chords = [[50, 57, 62, 66], [47, 54, 59, 62], [43, 50, 55, 59], [45, 52, 57, 61]]
k = 0; t = 0.0
while t < DUR - 1.5:
    put(pluck(pent[k % 8] + (12 if (k // 16) % 2 else 0)), t, 0.16); k += 1; t += beat
for i, c0 in enumerate(np.arange(0, DUR, 4.8)):
    put(pad(chords[i % 4], 5.4), c0, 0.05)
for a in VO_AT[1:7]: put(chime(), a - 0.15, 0.12)
put(chime(), VO_AT[7] - 0.1, 0.16)
fade = np.ones(N); fade[-int(1.5*SR):] = np.linspace(1, 0, int(1.5*SR)); mus *= fade
vo = np.zeros(N)
cfg = json.load(open("vo_script.json", encoding="utf-8"))
for ln, at in zip(cfg["lines"], VO_AT):
    with wave.open(f"vo/{ln['id']}.wav") as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
    i = int(at * SR); vo[i:i + len(x)] += x[: N - i] * 10 ** (ln.get("gain", 0) / 20)
env = lp(np.abs(vo), 6); duck = 1 - 0.55 * np.clip(env / 0.05, 0, 1)
mix = vo + mus * duck
mix = mix / max(1e-9, np.max(np.abs(mix))) * 0.9
st = (np.stack([mix, mix], 1) * 32767).astype(np.int16)
with wave.open("score_raw.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "score_raw.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "44100", "score_vo.wav"], check=True)
print("wrote score_vo.wav")
