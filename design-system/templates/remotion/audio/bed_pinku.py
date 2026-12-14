"""Original comic bed for the Pinku reel, synthesised here (no samples). Dhol-like groove, a plucked tune,
a hard stop to a ticking clock while the shop is frozen, then a louder wedding band.
python audio/bed_pinku.py <out.wav>
"""
import sys, wave
import numpy as np

SR = 48000
DUR = 17.0
n = int(SR * DUR)
mix = np.zeros(n)
rng = np.random.default_rng(11)

def t(d): return np.arange(int(SR * d)) / SR
def add(at, sig):
    i = int(at * SR)
    if i >= n: return
    j = min(n, i + len(sig)); mix[i:j] += sig[: j - i]

def dha(g=0.6):
    x = t(0.3); f = 62 + 90 * np.exp(-x * 22)
    return g * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 11)
def tak(g=0.22):
    x = t(0.09)
    return g * (np.sin(2 * np.pi * 410 * x) + 0.6 * rng.standard_normal(len(x))) * np.exp(-x * 55)
def pluck(f, g=0.2, d=0.35):
    x = t(d); v = 1 + 0.006 * np.sin(2 * np.pi * 7 * x)
    return g * sum(np.sin(2 * np.pi * f * k * np.cumsum(v) / SR) / k for k in (1, 2, 3, 4)) * np.exp(-x * 9)
def band(f, d=0.24, g=0.11):
    x = t(d); env = np.minimum(1, x / 0.02) * np.minimum(1, (d - x) / 0.04)
    return g * env * np.tanh(3 * (np.sin(2 * np.pi * f * x) + 0.5 * np.sin(2 * np.pi * f * 2 * x)))

tune = [392, 440, 494, 440, 392, 330, 392, 294, 392, 440, 494, 587, 523, 494, 440, 392]
step = 0.25
def groove(a, b, lead=pluck, vol=1.0):
    for k in range(int((b - a) / step)):
        at = a + k * step; p = k % 8
        if p in (0, 3, 6): add(at, dha(0.55 * vol))
        if p in (2, 4, 7): add(at, tak(0.2 * vol))
        add(at, lead(tune[k % 16]) * vol)

groove(0.0, 6.0)
groove(6.0, 7.5, vol=0.6)
add(7.55, pluck(196, 0.3, 0.9))                       # the page tears, the tune drops
groove(7.8, 8.85)                                      # busy shop
x = t(0.5); add(8.9, 0.5 * np.sin(2 * np.pi * np.cumsum(520 * np.exp(-x * 6) + 40) / SR) * np.exp(-x * 4))  # power down
for k in range(4): add(9.3 + k * 0.42, tak(0.3))      # the clock ticks in the silence
groove(11.0, 15.0, lead=band, vol=1.05)               # wedding band
for k in range(8): add(11.0 + k * 0.5, dha(0.35))
groove(15.0, 16.4)
add(16.4, dha(0.8)); add(16.4, pluck(587, 0.3, 0.6))

fade = int(SR * 0.3); mix[-fade:] *= np.linspace(1, 0, fade)
mix = np.tanh(mix * 1.1); mix *= 0.7 / np.max(np.abs(mix))
pcm = (np.stack([mix, mix], axis=1) * 32767).astype("<i2")
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
