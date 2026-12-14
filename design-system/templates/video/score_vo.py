"""Voiceover trailer score: music (120 BPM, A minor) built in code, the voice lines from vo/<id>.wav
placed at VO_AT, music ducked about 7 dB under the voice, mixed near -16 LUFS. DUR and VO_AT are set
for the W0 launch trailer v2 (35 s); change them, and the arrangement, for a new video.
Writes score_vo.wav (stereo, 44.1 kHz). Usage: python score_vo.py
"""
import wave

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

SR = 44100
DUR = 25.0
N = int(SR * DUR)
rng = np.random.default_rng(11)

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def tt(d): return np.arange(int(d * SR)) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], "band", fs=SR, output="sos"), x)
def saw(f, t): return 2 * ((f * t) % 1.0) - 1

dry = np.zeros((N, 2))      # direct bus
verb = np.zeros((N, 2))     # sent to the reverb

def put(bus, sig, start, pan=0.0, gain=1.0):
    i = int(round(start * SR))
    if i >= N: return
    s = sig[: N - i] * gain
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    bus[i:i + len(s), 0] += s * l * 1.414
    bus[i:i + len(s), 1] += s * r * 1.414

# ---------------- instruments ----------------
def tick(level=0.25):
    t = tt(0.06)
    s = np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 120) + 0.5 * hp(rng.standard_normal(len(t)), 3000) * np.exp(-t * 300)
    return s * level

def drone(d):
    t = tt(d)
    s = np.sin(2 * np.pi * 55 * t) + 0.4 * np.sin(2 * np.pi * 110.3 * t) + 0.3 * lp(rng.standard_normal(len(t)), 200)
    return s * np.linspace(0, 1, len(t)) ** 2

def braam(d, level=1.0, bright=1200):
    t = tt(d)
    s = np.zeros(len(t))
    for m in (33, 45, 52, 57):                       # A1 A2 E3 A3
        for det in (-0.08, 0.0, 0.08):
            s += saw(hz(m) * 2 ** (det / 12), t + rng.uniform(0, 1))
    s = np.tanh(s * 0.9)
    s = lp(s, bright, 4)
    s += 1.2 * np.sin(2 * np.pi * (55 + 40 * np.exp(-t * 6)) * t)   # sub with a small drop
    env = np.minimum(1, t / 0.015) * np.exp(-t * (2.2 / d * 1.5))
    return s * env * level * 0.35

def impact(level=1.0, d=1.2):
    t = tt(d)
    f = 38 + 140 * np.exp(-t * 22)
    kick = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4.5)
    body = lp(rng.standard_normal(len(t)), 1800) * np.exp(-t * 14) * 0.8
    tom = np.sin(2 * np.pi * (90 * np.exp(-t * 3)) * t) * np.exp(-t * 7) * 0.5
    return np.tanh((kick + body + tom) * 1.4) * level * 0.55

def crash(d=3.0, level=1.0):
    t = tt(d)
    return hp(rng.standard_normal(len(t)), 4000) * np.exp(-t * 1.6) * level * 0.18

def glitch(level=1.0):
    t = tt(0.22)
    n = rng.standard_normal(len(t))
    gate = (np.floor(t * 64) % 2 == 0).astype(float)
    crushed = np.round(n * 4) / 4
    blip = np.sign(np.sin(2 * np.pi * hz(81) * t)) * 0.4 * (t < 0.06)
    return (bp(crushed, 600, 5000) * gate + blip) * np.exp(-t * 9) * level * 0.35

def tom(level=1.0):
    t = tt(0.4)
    s = np.sin(2 * np.pi * np.cumsum(60 + 50 * np.exp(-t * 25)) / SR) * np.exp(-t * 9)
    return (s + 0.3 * lp(rng.standard_normal(len(t)), 600) * np.exp(-t * 30)) * level * 0.5

def clap(level=1.0):
    t = tt(0.25)
    n = bp(rng.standard_normal(len(t)), 900, 4000)
    env = np.exp(-t * 28) + 0.6 * np.exp(-((t - 0.012) ** 2) / 1e-5) + 0.5 * np.exp(-((t - 0.024) ** 2) / 1e-5)
    return n * env * level * 0.4

def hat(level=1.0):
    t = tt(0.05)
    return hp(rng.standard_normal(len(t)), 7000) * np.exp(-t * 110) * level * 0.12

def bass16(m, level=1.0):
    t = tt(0.11)
    s = lp(saw(hz(m), t) + 0.5 * saw(hz(m) * 1.005, t), 700)
    return np.tanh(s * 1.6) * np.exp(-t * 18) * level * 0.32

def whoosh(d=0.35, level=1.0, up=True):
    t = tt(d)
    n = rng.standard_normal(len(t))
    out = np.zeros(len(t))
    steps = 12
    for k in range(steps):
        a, b = k * len(t) // steps, (k + 1) * len(t) // steps
        c = 400 * (12 ** (k / steps)) if up else 5000 / (12 ** (k / steps))
        out[a:b] = bp(n, c, min(c * 2.2, 18000))[a:b]
    env = np.sin(np.pi * np.linspace(0, 1, len(t))) ** 1.5
    return out * env * level * 0.5

def bell(m, level=1.0, d=1.0):
    t = tt(d)
    f = hz(m)
    s = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6) + 0.2 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 10)
    return s * np.exp(-t * 4) * level * 0.12

def riser(d):
    t = tt(d)
    n = rng.standard_normal(len(t))
    out = np.zeros(len(t))
    steps = 24
    for k in range(steps):
        a, b = k * len(t) // steps, (k + 1) * len(t) // steps
        c = 300 * (20 ** (k / steps))
        out[a:b] = bp(n, c, min(c * 1.8, 18000))[a:b]
    pitch = hz(45) * 2 ** (2 * t / d)
    tone = np.tanh(2 * np.sin(2 * np.pi * np.cumsum(pitch) / SR))
    env = (t / d) ** 2.2
    return (out * 0.6 + lp(tone, 2500) * 0.35) * env * 0.5

def pad(d, level=1.0):
    t = tt(d)
    s = np.zeros(len(t))
    for m in (45, 57, 60, 64, 71):                   # A minor add9
        for det in (-0.1, 0.1):
            s += saw(hz(m) * 2 ** (det / 12), t + rng.uniform(0, 1))
    s = lp(s, 1400, 4)
    env = np.minimum(1, t / 0.08) * np.minimum(1, np.maximum(0, (d - t) / 1.5))
    return s * env * level * 0.05



# ================= W0 trailer v2: arrangement (35.0 s, timed to the natural voice) =================
import json
DUR = 35.0
N = int(SR * DUR)
dry = np.zeros((N, 2)); verb = np.zeros((N, 2))

def put(bus, sig, start, pan=0.0, gain=1.0):
    i = int(round(start * SR))
    if i >= N: return
    s = sig[: N - i] * gain
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    bus[i:i + len(s), 0] += s * l * 1.414
    bus[i:i + len(s), 1] += s * r * 1.414

M = 0.8

# 0 to 5.5: the reckless AI under the opening line (hook from frame 1)
put(dry, braam(2.2, .7), 0.0); put(verb, braam(2.2, .35), 0.0)
put(dry, impact(0.6), 0.0)
for k, st in enumerate((0.0, 0.75, 1.5, 2.25)):
    put(dry, glitch(0.6), st, pan=[-.6, .6, -.3, .3][k])
for k in range(1, 7):
    put(dry, tick(0.12 + 0.02 * k), k * 0.5, pan=0.2 if k % 2 else -0.2)
put(dry, drone(3.8), 0.0, gain=0.16)
put(dry, impact(0.85), 3.75); put(verb, impact(0.5), 3.75); put(dry, crash(1.2, .4), 3.75)
put(dry, drone(1.6), 3.9, gain=0.12)

# 6 to 9: the turn
put(dry, impact(0.9), 6.0); put(verb, impact(0.5), 6.0); put(dry, crash(1.5, .5), 6.0)
put(dry, whoosh(0.3, .6), 6.7)
put(dry, impact(0.9), 7.0); put(verb, impact(0.5), 7.0)
put(dry, whoosh(0.45, .9), 8.55)

# groove 9 to 27.5
pattern = [45, 45, 57, 45, 45, 48, 45, 55, 45, 45, 57, 45, 52, 45, 48, 43]
for k in range(int((27.5 - 9.0) / 0.125)):
    st = 9.0 + k * 0.125
    if 21.5 <= st < 24.5 and (st - 21.5) % 1.0 < 0.25:
        continue
    put(dry, bass16(pattern[k % 16], 0.85), st)
    put(dry, hat(0.7 if k % 2 else 0.35), st, pan=0.35)
for k in range(int((27.5 - 9.0) / 0.5)):
    st = 9.0 + k * 0.5
    put(dry, tom(0.85 if k % 2 == 0 else 0.6), st)
    if k % 2 == 1: put(dry, clap(0.85), st); put(verb, clap(0.4), st)
for st in (9.0, 11.0, 13.0, 15.0):
    put(dry, whoosh(0.3, .7), st - 0.3)
    put(dry, impact(0.6), st); put(verb, impact(0.35), st)

# 17 to 21.5: proof
put(dry, whoosh(0.3, .9), 16.7); put(dry, impact(0.5), 17.0)
for st, m in ((17.3, 81), (17.75, 84), (18.25, 81), (18.45, 88)):
    put(dry, bell(m, .9, 0.8), st, pan=.3); put(verb, bell(m, .5, .8), st)
for m in (81, 88, 95):
    put(dry, bell(m, 1.2, 1.4), 19.75); put(verb, bell(m, .9, 1.4), 19.75)
put(dry, impact(0.6), 19.75)
put(dry, impact(0.7), 20.5); put(dry, crash(1.0, .35), 20.5)

# 21.5 to 24.5: one stab per word
for st in (21.5, 22.5, 23.5):
    put(dry, braam(0.9, 0.75, 1500), st); put(verb, braam(0.9, .35, 1500), st)
    put(dry, impact(0.75), st)
    put(dry, whoosh(0.25, .6), st - 0.25)

# 24.5 to 28: how we work, riser, vacuum
put(dry, whoosh(0.3, .8), 24.2)
put(dry, impact(0.6), 24.5)
put(dry, impact(0.6), 25.5); put(verb, impact(.35), 25.5)
put(dry, riser(2.0), 25.5, gain=0.85)
for k in range(int((27.5 - 25.5) / 0.25)):
    st = 25.5 + k * 0.25
    put(dry, tick(0.15 + 0.02 * k), st)
    if st >= 26.75: put(dry, tick(0.2), st + 0.125)
put(dry, crash(0.55, 1.2)[::-1], 27.2)

# 28 to 35: title
put(dry, braam(5.0, 1.0, 1000), 28.0); put(verb, braam(5.0, 0.5, 1000), 28.0)
put(dry, impact(1.1, 2.0), 28.0); put(verb, impact(0.7, 2.0), 28.0)
put(dry, crash(4.0, .8), 28.0)
put(dry, pad(7.0, 1.0), 28.0); put(verb, pad(7.0, 0.5), 28.0)
put(dry, impact(0.5), 30.0); put(dry, bell(93, 1.1, 1.5), 30.0); put(verb, bell(93, .8, 1.5), 30.0)
put(dry, bell(88, 0.8, 1.6), 31.5); put(verb, bell(88, .6, 1.6), 31.5)
put(dry, bell(81, 0.7, 1.8), 32.1); put(verb, bell(81, .6, 1.8), 32.1)

ir_t = tt(1.6)
ir = np.stack([rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.2), rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.2)], 1)
ir = lp(ir.T, 5000).T
wet = np.stack([fftconvolve(verb[:, c], ir[:, c])[:N] for c in range(2)], 1)
wet *= 0.9 / (np.max(np.abs(wet)) + 1e-9) * np.max(np.abs(verb)) * 3
music = (dry + 0.28 * wet) * M

def silence(buf, a, b, fade=0.004):
    i, j, k = int(a * SR), int(b * SR), int(fade * SR)
    buf[i - k:i] *= np.linspace(1, 0, k)[:, None]
    buf[i:j] = 0
silence(music, 5.5, 6.0); silence(music, 27.75, 28.0)
music = np.tanh(music * 1.1)

# voice
VO_AT = {"L01": 0.25, "L02": 3.8, "L03": 6.0, "L04": 7.0, "L05": 9.05, "L06": 11.0, "L07": 13.1, "L08": 15.1, "L09": 17.25,
         "L10": 21.55, "L11": 22.55, "L12": 23.55, "L13": 24.55, "L14": 25.55, "L15": 28.5, "L16": 30.0, "L17": 31.5}
cfg = json.load(open("vo_script.json", encoding="utf-8"))
vo = np.zeros(N); vsend = np.zeros(N)
for ln in cfg["lines"]:
    w = wave.open(f"vo/{ln['id']}.wav")
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768.0
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.8 * 10 ** (ln["gain"] / 20)
    i = int(VO_AT[ln["id"]] * SR); j = min(N, i + len(x))
    vo[i:j] += x[: j - i]; vsend[i:j] += x[: j - i] * ln["verb"]
hall_t = tt(2.4)
hall = rng.standard_normal(len(hall_t)) * np.exp(-hall_t * 2.4)
hall = lp(hp(hall, 200), 4500); hall /= np.sqrt(np.sum(hall ** 2))
vwet = fftconvolve(vsend, hall)[:N] * 0.9
pre = int(0.03 * SR); vwet = np.concatenate([np.zeros(pre), vwet[:-pre]])
voice = np.stack([vo + vwet * 0.9, vo + np.roll(vwet, int(0.011 * SR)) * 0.9], 1)

env = np.abs(vo)
a_up, a_dn = np.exp(-1 / (0.02 * SR)), np.exp(-1 / (0.35 * SR))
sm = np.zeros(N); acc = 0.0
step = 64
for k in range(0, N, step):
    v = env[k:k + step].max()
    acc = (a_up if v > acc else a_dn) ** step * acc + (1 - (a_up if v > acc else a_dn) ** step) * v
    sm[k:k + step] = acc
duck = 1 - 0.55 * np.clip(sm / 0.5, 0, 1)
music *= duck[:, None]

mix = music * 0.85 + voice * 1.0
fo = int(0.35 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix = np.tanh(mix * 1.05)
PEAK_DB = -4.1
mix *= 10 ** (PEAK_DB / 20) / np.max(np.abs(mix))
with wave.open("score_vo.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype("<i2").tobytes())
print(f"score_vo.wav {DUR}s rms {20*np.log10(np.sqrt(np.mean(mix**2))):.1f} dBFS")
