"""Lo-fi score for the Gen Z launch video: 33.6 s, 100 BPM (beat 0.6 s, bar 2.4 s).

Soft electric-piano chords (Am7 Fmaj7 Cmaj7 G6), a sine bass, a gentle swung
kit (enters at bar 2), vinyl crackle, soft UI pops on messages and stickers,
ticks on the checklist, a record scratch at 9.6 s with a short stop, and a
chime on the end card. Quiet master: peak -4 dBFS. Writes score.wav.
"""
import wave

import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
DUR = 33.6
N = int(SR * DUR)
BEAT, BAR = 0.6, 2.4
rng = np.random.default_rng(5)

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def tt(d): return np.arange(int(d * SR)) / SR
def lp(x, f): return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)
def hp(x, f): return sosfilt(butter(2, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)

mix = np.zeros((N, 2))
def put(sig, start, pan=0.0, gain=1.0):
    i = int(round(start * SR))
    if i >= N or i < 0: return
    s = sig[: N - i] * gain
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    mix[i:i + len(s), 0] += s * l
    mix[i:i + len(s), 1] += s * r

CHORDS = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [43, 47, 50, 52]]   # Am7 Fmaj7 Cmaj7 G6
ROOTS = [33, 29, 36, 31]

def epiano(m, d, level=1.0):
    t = tt(d); f = hz(m) * (1 + 0.0015 * np.sin(2 * np.pi * 0.7 * t))     # a little tape wow
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 3) + 0.08 * np.sin(2 * np.pi * 7 * f * t) * np.exp(-t * 12)
    s *= (1 + 0.12 * np.sin(2 * np.pi * 4.5 * t))                         # tremolo
    env = np.minimum(1, t / 0.01) * np.exp(-t * 0.9) * np.minimum(1, (d - t) / 0.15)
    return lp(s * env, 3000) * level * 0.045

def kick(level=1.0):
    t = tt(0.35)
    return np.sin(2 * np.pi * np.cumsum(48 + 60 * np.exp(-t * 30)) / SR) * np.exp(-t * 9) * level * 0.32

def snare(level=1.0):
    t = tt(0.3)
    n = bp(rng.standard_normal(len(t)), 900, 5000) * np.exp(-t * 18)
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25) * 0.4
    return lp(n + body, 6000) * level * 0.16

def hat(level=1.0):
    t = tt(0.06)
    return hp(rng.standard_normal(len(t)), 7000) * np.exp(-t * 90) * level * 0.045

def bass(m, d, level=1.0):
    t = tt(d)
    s = np.sin(2 * np.pi * hz(m) * t) + 0.15 * np.sin(2 * np.pi * 2 * hz(m) * t)
    return s * np.minimum(1, t / 0.01) * np.exp(-t * 1.6) * np.minimum(1, (d - t) / 0.08) * level * 0.2

def pop(m=84, level=1.0):
    t = tt(0.12)
    f = hz(m) * (1 + 0.6 * np.exp(-t * 60))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 35) * level * 0.09

def tick(level=1.0):
    t = tt(0.09)
    return (np.sin(2 * np.pi * 1760 * t) * np.exp(-t * 60) + 0.5 * np.sin(2 * np.pi * 2637 * t) * np.exp(-t * 80)) * level * 0.07

def chime(m, level=1.0):
    t = tt(1.8)
    f = hz(m)
    s = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 3 * t) * np.exp(-t * 5)
    return s * np.exp(-t * 2.2) * level * 0.06

def scratch():
    d = 0.35; t = tt(d)
    rate = 1 + 0.9 * np.sin(2 * np.pi * t / d * 2)                            # back and forth
    ph = np.cumsum(220 * rate) / SR
    s = np.sign(np.sin(2 * np.pi * ph)) * 0.3 + bp(rng.standard_normal(len(t)), 500, 3500) * 0.7
    return lp(s, 3500) * np.hanning(len(t)) * 0.18

# chords, one per bar, plus a soft re-strike on beat 3
for b in range(14):
    st = b * BAR
    ch = CHORDS[b % 4]
    for k, m in enumerate(ch):
        put(epiano(m, BAR + 0.2), st + k * 0.012, pan=(k - 1.5) * 0.2)
        put(epiano(m + 12, 1.0, 0.35), st + 1.2 + k * 0.01, pan=(k - 1.5) * 0.25)
    if b >= 1 and b < 13:
        put(bass(ROOTS[b % 4] + 12, 1.1), st)
        put(bass(ROOTS[b % 4] + 12, 0.5, 0.7), st + 1.5)

# kit from bar 1 (2.4 s) to bar 13 (31.2 s), lazy swing
SW = 0.035
for b in range(1, 13):
    st = b * BAR
    for pos, lvl in ((0, 1.0), (1.5, 0.55)):     # beats
        put(kick(lvl), st + pos * BEAT)
    for pos in (1, 3):
        put(snare(1.0), st + pos * BEAT + 0.01, pan=0.05)
    for e in range(8):
        put(hat(0.9 if e % 2 == 0 else 0.55), st + e * BEAT / 2 + (SW if e % 2 else 0), pan=0.3)

# vinyl: hiss + crackle
hiss = lp(rng.standard_normal(N), 4000) * 0.006
cr = np.zeros(N); idx = rng.integers(0, N, 260); cr[idx] = rng.uniform(.2, 1, 260) * rng.choice([-1, 1], 260)
cr = bp(cr, 1500, 8000) * 0.35
mix[:, 0] += hiss + cr; mix[:, 1] += hiss + cr * 0.8

# UI sounds
for st, m in ((0.3, 79), (1.8, 84), (3.0, 76)): put(pop(m), st)
for k in range(6): put(pop(84 if k % 2 == 0 else 88, 0.9), 5.1 + k * 0.6, pan=(-0.3 if k % 2 == 0 else 0.3))
put(pop(81), 10.2)
for k in range(4): put(tick(1.0), 13.2 + k * 1.2)
put(pop(86), 17.4)
put(pop(79), 19.3); put(pop(84, .8), 19.9); put(pop(84, .8), 21.0)
put(chime(88, 1.0), 21.6); put(chime(95, .7), 21.6)
put(pop(86), 22.2)
for st, m in ((24.6, 81), (25.2, 84), (25.8, 88)): put(pop(m), st)
put(pop(79), 28.9)
put(chime(81, 1.0), 30.0); put(chime(88, .8), 30.0); put(pop(91, .8), 30.6)

# the joke: scratch at 9.6, music stops until "anyway" on 10.2
i, j = int(9.62 * SR), int(10.2 * SR)
fade = int(0.02 * SR)
mix[i:i + fade] *= np.linspace(1, 0, fade)[:, None]
mix[i + fade:j] = 0
put(scratch(), 9.6, gain=1.0)

# master: quiet, soft-clipped, fades
mix = lp(mix.T, 12000).T
fo = int(1.0 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.5
fi = int(0.05 * SR); mix[:fi] *= np.linspace(0, 1, fi)[:, None]
mix = np.tanh(mix * 1.2) / 1.2
mix *= 10 ** (-4.0 / 20) / np.max(np.abs(mix))
mean = 20 * np.log10(np.sqrt(np.mean(mix ** 2)))
with wave.open("score.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype("<i2").tobytes())
print(f"score.wav {DUR}s mean {mean:.1f} dBFS peak -4.0")
