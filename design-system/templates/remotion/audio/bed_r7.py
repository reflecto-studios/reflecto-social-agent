"""Original soundtrack for the R7 reel, synthesised here (no samples). 112 BPM pulse, key clicks under every typed
character, a whoosh on each whip, a soft hit on each flash. Times mirror src/scenes/R7.tsx.
python audio/bed_r7.py <out.wav>
"""
import sys, wave
import numpy as np

SR = 48000
DUR = 24.8
n = int(SR * DUR)
music = np.zeros(n)
fx = np.zeros(n)
rng = np.random.default_rng(5)

def t(d): return np.arange(int(SR * d)) / SR
def add(buf, at, sig):
    i = int(at * SR)
    if i >= n or i < 0: return
    j = min(n, i + len(sig)); buf[i:j] += sig[: j - i]

def kick(g=0.5):
    x = t(0.34); f = 44 + 80 * np.exp(-x * 30)
    return g * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 10)
def hat(g=0.035):
    x = t(0.045); return g * np.diff(rng.standard_normal(len(x)), prepend=0) * np.exp(-x * 110)
def clap(g=0.09):
    x = t(0.16); return g * np.diff(rng.standard_normal(len(x)), prepend=0) * (np.exp(-x * 30) + 0.7 * np.exp(-((x - 0.02) * 200) ** 2))
def bass(f, d=0.5, g=0.2):
    x = t(d); return g * (np.sin(2 * np.pi * f * x) + 0.25 * np.sin(4 * np.pi * f * x)) * np.minimum(1, x / 0.008) * np.exp(-x * 4.5)
def pad(freqs, d, g=0.075):
    x = t(d); env = np.minimum(1, x / 0.35) * np.minimum(1, (d - x) / 0.35)
    s = sum(np.sin(2 * np.pi * f * x) + np.sin(2 * np.pi * f * 1.005 * x) + 0.3 * np.sin(4 * np.pi * f * x) for f in freqs)
    return g * env * s / len(freqs)
def bell(f, g=0.09, d=0.7):
    x = t(d); return g * (np.sin(2 * np.pi * f * x) + 0.4 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-x * 9)) * np.exp(-x * 6)
def click(g=0.16):
    x = t(0.03); f = 1800 + rng.uniform(-350, 350)
    return g * (np.sin(2 * np.pi * f * x) * 0.4 + np.diff(rng.standard_normal(len(x)), prepend=0) * 0.6) * np.exp(-x * 190)
def whoosh(d=0.55, g=0.2):
    x = t(d); nz = rng.standard_normal(len(x))
    k = np.linspace(0.02, 0.35, len(x)) ; y = np.empty_like(nz); acc = 0.0
    for i, v in enumerate(nz):
        acc += k[i] * (v - acc); y[i] = acc
    return g * y * np.sin(np.pi * np.minimum(1, x / d)) ** 2 * 2.6
def hit(g=0.5):
    x = t(1.2); s = np.sin(2 * np.pi * np.cumsum(36 + 60 * np.exp(-x * 14)) / SR) * np.exp(-x * 4)
    return g * s + 0.05 * np.diff(rng.standard_normal(len(x)), prepend=0) * np.exp(-x * 7)

beat = 60 / 112
chords = [[220.0, 277.2, 329.6], [185.0, 220.0, 277.2], [146.8, 185.0, 220.0], [164.8, 207.7, 246.9]]
roots = [55.0, 46.25, 36.7, 41.2]
for b in range(int(DUR / beat) + 1):
    at = b * beat; bar = (b // 4) % 4
    if b % 4 == 0: add(music, at, pad(chords[bar], beat * 4 + 0.3))
    if at < 1.9: continue                      # the opening is only the pad, the icons and the clicks
    if 18.4 <= at < 20.2: continue             # drop out under the giant typing
    add(music, at, kick(0.46 if b % 2 == 0 else 0.34))
    add(music, at + beat / 2, hat()); add(music, at + beat * 0.75, hat(0.018))
    if b % 2 == 1: add(music, at, clap())
    add(music, at, bass(roots[bar] * 2, 0.4)); add(music, at + beat * 0.75, bass(roots[bar] * 2, 0.22, 0.12))
    if at >= 4.3 and b % 2 == 0: add(music, at + beat / 2, bell(chords[bar][(b // 2) % 3] * 4, 0.05))

def typing(text, start, cps, g=0.16):
    for i, ch in enumerate(text):
        if ch != " ": add(fx, start + i / cps, click(g))

typing("We build the", 1.98, 17)
typing("Websites", 6.0, 9, 0.2)
typing("Built by the people you talk to.", 9.82, 30, 0.12)
typing("Two projects at a time.", 18.46, 19, 0.3)
typing("Built for you, not rented.", 22.12, 30, 0.12)
typing("We build yours.", 23.36, 20, 0.24)
for at, f in [(0.05, 659), (0.34, 880), (0.82, 740), (1.02, 1175), (3.15, 880), (3.43, 1047), (3.71, 1319), (20.55, 880), (21.2, 1319), (24.1, 1760)]:
    add(fx, at, bell(f, 0.1))
for at in [1.82, 2.68, 4.1, 7.75, 11.05, 13.6, 15.55, 18.1, 19.2]:
    add(fx, at, whoosh())
for at in [8.86, 20.2]:
    add(fx, at - 0.45, whoosh(0.5, 0.24)); add(fx, at, hit())
for at in [4.3, 15.72, 18.42]:
    add(fx, at, hit(0.34))
for at in [15.95, 16.42, 17.02, 17.5]:
    add(fx, at, click(0.28)); add(fx, at, bell(988, 0.05, 0.3))

mix = music * 0.9 + fx
mix[-int(SR * 0.9):] *= np.linspace(1, 0, int(SR * 0.9))
mix = np.tanh(mix * 1.15); mix *= 0.72 / np.max(np.abs(mix))
pcm = (np.stack([mix, mix], axis=1) * 32767).astype("<i2")
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("ok")
