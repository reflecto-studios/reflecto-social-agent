"""Soundtrack for the launch video: 22 s, 120 BPM, one beat grid from t=0.

Progression per 2 s bar: C G Am F, repeating, ending on Am (bar 10).
Kick on beats from 2.0 s, hats on off-beat eighths 4.0 to 18.5 s,
bass on roots, a warm pad, plucks on scene 2 events and scene 3 lines,
a filtered-noise riser into the outro at 18.5 s. Writes music.wav.
"""
import wave

import numpy as np

SR = 44100
DUR = 22.0
BEAT = 0.5
N = int(SR * DUR)
t_all = np.arange(N) / SR
rng = np.random.default_rng(7)

def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)

# chord roots and tones (MIDI)
CHORDS = {"C": [60, 64, 67], "G": [55, 59, 62], "Am": [57, 60, 64], "F": [53, 57, 60]}
ROOT = {"C": 36, "G": 43, "Am": 45, "F": 41}
PROG = ["C", "G", "Am", "F"]
chord_of_bar = [PROG[i % 4] for i in range(11)]

mix = np.zeros(N)

def add(sig, start):
    i = int(start * SR)
    j = min(N, i + len(sig))
    if i < N:
        mix[i:j] += sig[: j - i]

def env(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e

def lowpass(x, cutoff):
    # one-pole low-pass, enough to soften
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.zeros_like(x)
    acc = 0.0
    for k in range(len(x)):
        acc = (1 - a) * x[k] + a * acc
        y[k] = acc
    return y

# pad: detuned soft saws (few harmonics), one chord per bar
for b, name in enumerate(chord_of_bar):
    n = int(2.0 * SR) + int(0.3 * SR)
    tt = np.arange(n) / SR
    sig = np.zeros(n)
    for m in CHORDS[name]:
        for det in (-0.12, 0.12):
            f = hz(m) * 2 ** (det / 12)
            for h, amp in ((1, 1.0), (2, 0.35), (3, 0.15)):
                sig += amp * np.sin(2 * np.pi * f * h * tt + rng.uniform(0, 6.28))
    sig *= env(n, 0.25, 0.4) * 0.018
    level = 0.75 if b < 2 else 1.0
    add(sig * level, b * 2.0)

# bass: root, eighth-note pulse on beats 1 and 3, from 4.0 s
for b, name in enumerate(chord_of_bar):
    for k, off in enumerate((0.0, 0.25, 1.0, 1.25)):
        st = b * 2.0 + off
        if st < 4.0 or st >= 21.0:
            continue
        n = int(0.24 * SR)
        tt = np.arange(n) / SR
        f = hz(ROOT[name])
        s = np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(2 * np.pi * 2 * f * tt)
        s = np.tanh(1.5 * s) * env(n, 0.005, 0.12) * (0.16 if k % 2 == 0 else 0.1)
        add(s, st)
# final held bass note under the outro chord
n = int(3.5 * SR); tt = np.arange(n) / SR
add(np.sin(2 * np.pi * hz(45) * tt) * env(n, 0.02, 2.5) * 0.12, 18.5)

# kick: soft sine drop, on beats 2.0 to 18.5, one accent at 18.5
def kick(level):
    n = int(0.3 * SR); tt = np.arange(n) / SR
    f = 45 + 75 * np.exp(-tt * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-tt * 11) * level
for k in range(int(2.0 / BEAT), int(18.5 / BEAT)):
    st = k * BEAT
    add(kick(0.32 if st >= 4.0 else 0.18), st)
add(kick(0.42), 18.5)

# hats: short high noise on off-beat eighths 4.0 to 18.5
hp_noise = lambda n: np.diff(rng.standard_normal(n + 1))
for k in range(int(4.0 / 0.25), int(18.5 / 0.25)):
    st = k * 0.25
    if k % 2 == 0:
        continue
    n = int(0.05 * SR); tt = np.arange(n) / SR
    add(hp_noise(n) * np.exp(-tt * 90) * 0.035, st)

# plucks: in key, soft, on scene events
def pluck(midi, level=0.11, dur=0.6):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = hz(midi)
    s = np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt)
    return s * np.exp(-tt * 7) * env(n, 0.003, 0.05) * level
for st, m in ((4.5, 76), (5.0, 79), (6.5, 76), (7.0, 79), (8.0, 84), (8.5, 81)):
    add(pluck(m, 0.08), st)
for st, m in ((11.5, 69), (12.0, 72), (12.5, 76)):          # Am arpeggio over bar 5 (G) -> passing tones in key
    add(pluck(m + 12, 0.11), st)
for st, m in ((15.2, 72), (16.0, 76)):
    add(pluck(m + 12, 0.09), st)
for st, m in ((19.0, 69), (19.5, 72), (20.0, 76), (20.25, 81)):
    add(pluck(m + 12, 0.09, 1.2), st)

# swells: low filtered noise into each cut, and a riser into the outro
def swell(length, cutoff, level):
    n = int(length * SR)
    s = lowpass(rng.standard_normal(n), cutoff)
    s /= np.max(np.abs(s)) + 1e-9
    return s * np.linspace(0, 1, n) ** 2 * level
for cut in (4.0, 11.0, 15.0):
    add(swell(0.5, 900, 0.05), cut - 0.5)
add(swell(1.0, 1800, 0.08), 17.5)

# master: gentle saturation, fades, peak at -1.5 dBFS
mix = np.tanh(mix * 1.4) / 1.4
mix *= env(N, 0.04, 0.9)
mix *= 10 ** (-1.5 / 20) / np.max(np.abs(mix))
rms_db = 20 * np.log10(np.sqrt(np.mean(mix ** 2)))
stereo = np.stack([mix, mix], axis=1)
with wave.open("music.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((stereo * 32767).astype("<i2").tobytes())
print(f"music.wav {DUR}s, rms {rms_db:.1f} dBFS")
