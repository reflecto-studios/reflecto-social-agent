"""Trailer score for the launch reel: 25 s, 120 BPM grid from t=0, A minor.

Ticks and a drone (0-3), braam and glitches (3-5), hard silence (5-5.5),
impacts on the turn, drums + 16th bass ostinato under the rules, proof and build
(7.5-19.75), whooshes into cuts, pings on chat events, a riser with accelerating
ticks (17.25-19.75), a reverse suck and silence (19.75-20.25), a mega hit and a
held A minor pad for the title. Writes score.wav (stereo, 44.1 kHz).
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

# ---------------- arrangement ----------------
for k in range(1, 6):                            # ticks on beats 0.5..2.5
    put(dry, tick(0.22 + 0.04 * k), k * 0.5, pan=0.2 if k % 2 else -0.2)
put(dry, drone(3.0), 0.0, gain=0.22)
put(dry, whoosh(0.4, 0.9), 2.6)

put(dry, braam(2.0, 1.0), 3.0); put(verb, braam(2.0, 0.5), 3.0)
put(dry, impact(0.9), 3.0)
for k, st in enumerate((3.0, 3.5, 4.0, 4.5)):
    put(dry, glitch(1.0), st, pan=[-.6, .6, -.3, .3][k])
for k in range(4):                               # alarm on eighths 4.5-5.0
    tb = tt(0.1); beep = np.sign(np.sin(2 * np.pi * hz(81) * tb)) * np.exp(-tb * 20) * 0.08
    put(dry, beep, 4.5 + k * 0.125)

put(dry, impact(1.0), 5.5); put(verb, impact(0.6), 5.5); put(dry, crash(1.5, .6), 5.5)
put(dry, whoosh(0.3, .7), 5.95)
put(dry, impact(1.0), 6.25); put(verb, impact(0.6), 6.25)
put(dry, whoosh(0.45, 1.0), 7.05)

# groove: 7.5 to 19.75
pattern = [45, 45, 57, 45, 45, 48, 45, 55, 45, 45, 57, 45, 52, 45, 48, 43]
for k in range(int((19.75 - 7.5) / 0.125)):
    st = 7.5 + k * 0.125
    if 15.0 <= st < 17.25 and (st - 15.0) % 0.75 < 0.125:
        continue                                 # leave room for the word stabs
    put(dry, bass16(pattern[k % 16], 1.0), st, pan=0.0)
    put(dry, hat(0.8 if k % 2 else 0.4), st, pan=0.35)
for k in range(int((19.75 - 7.5) / 0.5)):
    st = 7.5 + k * 0.5
    put(dry, tom(1.0 if k % 2 == 0 else 0.7), st)
    if k % 2 == 1: put(dry, clap(1.0), st); put(verb, clap(0.5), st)

for st in (8.5, 9.5, 10.5):                      # rule hits
    put(dry, whoosh(0.3, .8), st - 0.3)
    put(dry, impact(0.7), st); put(verb, impact(0.4), st)
put(dry, impact(0.8), 7.5); put(verb, impact(0.4), 7.5)

put(dry, whoosh(0.3, 1.0), 11.2)                 # whip into proof
put(dry, impact(0.6), 11.5)
for st, m in ((11.75, 81), (12.25, 84), (12.75, 81), (13.0, 88)):
    put(dry, bell(m, 1.0, 0.8), st, pan=.3); put(verb, bell(m, .6, .8), st)
for m in (81, 88, 95):                           # confirm chime
    put(dry, bell(m, 1.4, 1.4), 13.5); put(verb, bell(m, 1.0, 1.4), 13.5)
put(dry, impact(0.7), 13.5)
put(dry, impact(0.8), 14.0); put(dry, crash(1.0, .4), 14.0)

for st in (15.0, 15.75, 16.5):                   # word stabs
    put(dry, braam(0.75, 0.9, 1600), st); put(verb, braam(0.75, .4, 1600), st)
    put(dry, impact(0.9), st)
    put(dry, whoosh(0.25, .7), st - 0.25)

put(dry, whoosh(0.3, .9), 16.95)
put(dry, impact(0.7), 17.25)
put(dry, impact(0.7), 18.25); put(verb, impact(.4), 18.25)
put(dry, riser(2.5), 17.25, gain=1.0)
for k in range(int((19.75 - 17.25) / 0.25)):     # accelerating ticks
    st = 17.25 + k * 0.25
    put(dry, tick(0.18 + 0.02 * k), st)
    if st >= 18.75: put(dry, tick(0.25), st + 0.125)

# reverse suck into the vacuum
rc = crash(0.55, 1.4)[::-1]
put(dry, rc, 19.45)

# title
put(dry, braam(4.5, 1.2, 1000), 20.25); put(verb, braam(4.5, 0.6, 1000), 20.25)
put(dry, impact(1.3, 2.0), 20.25); put(verb, impact(0.8, 2.0), 20.25)
put(dry, crash(4.0, 1.0), 20.25)
put(dry, pad(4.75, 1.0), 20.25); put(verb, pad(4.75, 0.5), 20.25)
put(dry, impact(0.6), 21.75); put(dry, bell(93, 1.3, 1.5), 21.75); put(verb, bell(93, 1.0, 1.5), 21.75)
put(dry, bell(88, 0.9, 1.6), 22.5); put(verb, bell(88, .7, 1.6), 22.5)
put(dry, bell(81, 0.8, 1.8), 23.0); put(verb, bell(81, .7, 1.8), 23.0)

# ---------------- reverb, silences, master ----------------
ir_t = tt(1.6)
ir = np.stack([rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.2), rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.2)], 1)
ir = lp(ir.T, 5000).T
wet = np.stack([fftconvolve(verb[:, c], ir[:, c])[:N] for c in range(2)], 1)
wet *= 0.9 / (np.max(np.abs(wet)) + 1e-9) * np.max(np.abs(verb)) * 3
mix = dry + 0.28 * wet

def silence(a, b, fade=0.004):
    i, j, k = int(a * SR), int(b * SR), int(fade * SR)
    mix[i - k:i] *= np.linspace(1, 0, k)[:, None]
    mix[i:j] = 0
for a, b in ((5.0, 5.5), (20.0, 20.25)):
    silence(a, b)

mix = np.tanh(mix * 1.15)
fade = np.ones(N); fn = int(0.8 * SR); fade[-fn:] = np.linspace(1, 0, fn) ** 1.5
mix *= fade[:, None]
mix *= 10 ** (-1.0 / 20) / np.max(np.abs(mix))
rms = 20 * np.log10(np.sqrt(np.mean(mix ** 2)))
with wave.open("score.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype("<i2").tobytes())
print(f"score.wav {DUR}s rms {rms:.1f} dBFS")
