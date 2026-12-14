"""Original music bed, synthesised here (no samples, nothing licensed). 120 BPM, cuts land on the half-second grid.
python audio/bed.py <out.wav> <seconds> --tick 3,6,9,12,15 --hit 19 --stamp 0.17
"""
import sys, wave
import numpy as np

SR = 48000
args = sys.argv[1:]
out, dur = args[0], float(args[1])
def times(flag):
    return [float(x) for x in args[args.index(flag) + 1].split(",")] if flag in args else []

n = int(SR * dur)
mix = np.zeros(n)
rng = np.random.default_rng(7)

def add(at, sig):
    i = int(at * SR)
    if i >= n:
        return
    j = min(n, i + len(sig))
    mix[i:j] += sig[: j - i]

def t(d):
    return np.arange(int(SR * d)) / SR

def kick(g=0.55):
    x = t(0.28)
    f = 48 + 70 * np.exp(-x * 28)
    return g * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 13)

def hat(g=0.07):
    x = t(0.05)
    nz = rng.standard_normal(len(x))
    nz = np.diff(nz, prepend=0)
    return g * nz * np.exp(-x * 90)

def pluck(freq, g=0.16, d=0.32):
    x = t(d)
    return g * (np.sin(2 * np.pi * freq * x) + 0.3 * np.sin(4 * np.pi * freq * x)) * np.exp(-x * 11)

def pad(freqs, d, g=0.05):
    x = t(d)
    env = np.minimum(1, x / 0.6) * np.minimum(1, (d - x) / 0.6)
    s = sum(np.sin(2 * np.pi * f * x) + np.sin(2 * np.pi * f * 1.004 * x) for f in freqs)
    return g * env * s / len(freqs)

def bass(freq, d=0.45, g=0.2):
    x = t(d)
    return g * np.sin(2 * np.pi * freq * x) * np.minimum(1, x / 0.01) * np.exp(-x * 4)

# A minor-ish loop, one chord per 4 beats (2 s)
chords = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [261.63, 329.63, 392.0], [196.0, 246.94, 293.66]]
roots = [55.0, 43.65, 65.41, 49.0]
beat = 0.5
for b in range(int(dur / beat)):
    at = b * beat
    bar = (b // 4) % 4
    if b % 4 == 0:
        add(at, pad(chords[bar], 2.0))
    add(at, kick(0.5 if b % 2 == 0 else 0.32))
    add(at + beat / 2, hat())
    if b % 2 == 0:
        add(at, bass(roots[bar] * 2))
    if at >= 3.0:  # arpeggio joins with the first fix
        add(at, pluck(chords[bar][b % 3] * 2))
        add(at + beat / 2, pluck(chords[bar][(b + 1) % 3] * 2, g=0.09))

for at in times("--tick"):
    add(at, pluck(1320, 0.34, 0.2)); add(at + 0.09, pluck(1760, 0.26, 0.2))
for at in times("--stamp"):
    add(at, kick(0.95)); x = t(0.12); add(at, 0.18 * rng.standard_normal(len(x)) * np.exp(-x * 45))
for at in times("--hit"):
    x = t(0.9); add(at, 0.1 * np.diff(rng.standard_normal(len(x)), prepend=0) * np.exp(-x * 5)); add(at, kick(0.9))

fade = int(SR * 1.2)
mix[-fade:] *= np.linspace(1, 0, fade)
mix = np.tanh(mix * 1.1)
mix *= 0.7 / max(1e-9, np.max(np.abs(mix)))
pcm = (np.stack([mix, mix], axis=1) * 32767).astype("<i2")
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("wrote", out, dur, "s")
