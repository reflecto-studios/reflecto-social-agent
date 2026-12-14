"""Score for W2-I5 Christmas countdown (wit skit, no voiceover). Built from the template score_vo.py: its instruments are kept,
the arrangement is replaced by a light 120 BPM groove in F major with sleigh-bell hats, a counter tick, a phone ring and a chime
per ticked card; no voice track. Mixed to -16 LUFS. Writes score_vo.wav. Usage: python score_vo.py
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




# ================= wit skit additions (no voiceover): light instruments, one bus, mix to -16 LUFS =================
import subprocess, json, re

def setup(dur):
    global DUR, N, dry, verb
    DUR = dur; N = int(SR * DUR)
    dry = np.zeros((N, 2)); verb = np.zeros((N, 2))

def put(bus, sig, start, pan=0.0, gain=1.0):
    i = int(round(start * SR))
    if i >= N or i + len(sig) <= 0: return
    if i < 0: sig = sig[-i:]; i = 0
    s = sig[: N - i] * gain
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    bus[i:i + len(s), 0] += s * l * 1.414
    bus[i:i + len(s), 1] += s * r * 1.414

def kick(level=1.0):
    t = tt(0.3)
    s = np.sin(2 * np.pi * np.cumsum(48 + 90 * np.exp(-t * 30)) / SR) * np.exp(-t * 11)
    return s * level * 0.55

def pluck(m, level=1.0, d=0.45):
    t = tt(d); f = hz(m)
    s = np.sin(2*np.pi*f*t) + 0.35*np.sin(4*np.pi*f*t) + 0.12*np.sin(6*np.pi*f*t)
    return s * np.exp(-t * 8) * np.minimum(1, t / 0.004) * level * 0.25

def sbass(m, level=1.0, d=0.24):
    t = tt(d); f = hz(m)
    s = np.sin(2*np.pi*f*t) + 0.25*np.sin(4*np.pi*f*t)
    return s * np.exp(-t * 7) * np.minimum(1, t / 0.006) * level * 0.4

def jingle(level=1.0):
    t = tt(0.12)
    n = bp(rng.standard_normal(len(t)), 6000, 14000)
    shim = sum(np.sin(2*np.pi*f*t) for f in (5200, 6900, 8300)) * 0.15
    return (n + shim) * np.exp(-t * 40) * level * 0.22

def buzz(d=0.45, level=1.0):
    t = tt(d)
    s = np.sign(np.sin(2*np.pi*165*t)) * (0.6 + 0.4*np.sin(2*np.pi*31*t))
    s = lp(s, 900)
    env = np.minimum(1, t / 0.01) * np.minimum(1, (d - t) / 0.03)
    gate = ((t % 0.22) < 0.17).astype(float)
    return s * env * gate * level * 0.12

def scribble(d, level=1.0):
    t = tt(d)
    n = bp(rng.standard_normal(len(t)), 2500, 7000)
    am = 0.5 + 0.5 * np.abs(np.sin(2*np.pi*7.5*t + rng.uniform(0, 3)))
    env = np.minimum(1, t / 0.03) * np.minimum(1, np.maximum(0, (d - t) / 0.05))
    return n * am * env * level * 0.05

def pop(level=1.0):
    t = tt(0.09)
    s = np.sin(2*np.pi*np.cumsum(500 + 900*np.exp(-t*60))/SR) * np.exp(-t*45)
    return s * level * 0.3

def finish(name="score_vo.wav", lufs=-16.0, verb_amt=0.25):
    ir_t = tt(1.4)
    ir = np.stack([rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.6), rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.6)], 1)
    ir = lp(ir.T, 5000).T
    wet = np.stack([fftconvolve(verb[:, c], ir[:, c])[:N] for c in range(2)], 1)
    wet *= 0.9 / (np.max(np.abs(wet)) + 1e-9) * (np.max(np.abs(verb)) + 1e-9) * 3
    mix = dry + verb_amt * wet
    fo = int(0.4 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
    fi = int(0.01 * SR); mix[:fi] *= np.linspace(0, 1, fi)[:, None]
    mix = np.tanh(mix * 1.2); mix *= 0.5 / np.max(np.abs(mix))
    with wave.open("score_raw.wav", "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype("<i2").tobytes())
    # two-pass loudnorm (linear) to the target, true peak -1.5 dBTP
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", "score_raw.wav", "-af", f"loudnorm=I={lufs}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
    m = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr).group(0))
    af = (f"loudnorm=I={lufs}:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "score_raw.wav", "-af", af, "-ar", str(SR), name], check=True)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", name, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1]
    print(f"{name} {DUR}s integrated {i} LUFS")

# ================= W2-I5 arrangement (12.5 s), timed to trailer.src.html =================
setup(12.5)
T2, TODO, TD, CHECK, END = 1.2, 3.6, [3.85, 5.75, 7.65], 1.0, 9.7
b8 = 0.25
bassline = [41, 41, 48, 41, 46, 46, 53, 46, 38, 38, 45, 38, 43, 43, 48, 47]
mel = [(0, 77), (1, 81), (2, 84), (3, 81), (4, 79), (6, 77), (8, 77), (9, 81), (10, 84), (11, 86), (12, 84), (14, 81)]
k = 0; t0 = 0.0
while t0 < 12.0:
    put(dry, sbass(bassline[k % 16], 0.9), t0)
    put(dry, jingle(0.9 if k % 2 else 0.45), t0, pan=0.3)
    if k % 4 == 0: put(dry, kick(0.8), t0)
    if k % 4 == 2: put(dry, clap(0.35), t0); put(verb, clap(0.2), t0)
    k += 1; t0 += b8
for rep in range(4):
    for st, m in mel:
        at = rep * 16 * b8 + st * b8
        if 0.6 <= at < 12.0: put(dry, pluck(m, 0.5), at, pan=-0.2); put(verb, pluck(m, 0.3), at)
# countdown rolling to 14
for i, at in enumerate((0.0, 0.19, 0.38)): put(dry, tick(0.25), at, pan=0.4)
put(dry, pop(0.6), 0.5); put(dry, bell(88, 0.7, 0.8), 0.5)
# words
for i in range(5): put(dry, pop(0.25), -0.15 + 0.17 * i, pan=-0.3)
for i in range(6): put(dry, pop(0.25), T2 + 0.15 * i, pan=-0.3)
put(dry, whoosh(0.5, 0.45), T2 - 0.05)
put(dry, impact(0.35), T2 + 0.75)
put(dry, whoosh(0.35, 0.4), TODO - 0.1)
# cards, ticks and the site reacting
for i, s0 in enumerate(TD):
    put(dry, whoosh(0.25, 0.3, up=False), s0 - 0.05)
    put(dry, bell([84, 88, 91][i], 0.9, 0.8), s0 + CHECK); put(verb, bell([84, 88, 91][i], .5, .8), s0 + CHECK)
put(dry, scribble(0.25, 2.0), TD[0] + CHECK)
def ring(d=1.4):
    t = tt(d)
    s = (np.sin(2*np.pi*1300*t) + np.sin(2*np.pi*1650*t)) * ((t * 20) % 1 < 0.5) * ((t % 0.7) < 0.45)
    return lp(s, 3000) * 0.05
put(dry, ring(1.4), TD[1] + CHECK, pan=0.2)
put(dry, whoosh(0.3, 0.3), TD[2] + CHECK)
# end card
put(dry, whoosh(0.35, 0.45), END - 0.1)
for i in range(7): put(dry, pop(0.25), END + 0.25 + 0.14 * i, pan=-0.3)
for m in (77, 81, 84, 89): put(dry, bell(m, 0.9, 1.4), 12.0 - 0.9); put(verb, bell(m, 0.6, 1.4), 11.1)
finish()
