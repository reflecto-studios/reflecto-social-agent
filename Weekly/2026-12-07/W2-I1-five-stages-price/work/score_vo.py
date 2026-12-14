"""Score for W2-I1 (5 stages of answering "price?"): 120 BPM groove in C major, a whoosh and bell on every stage change, the groove drops out on stage 3.
Built from the template score_vo.py (same instruments), with no voice track. Writes score_raw.wav and score_vo.wav (-16 LUFS).
Usage: python score_vo.py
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



def pluck(m, d=0.5, level=1.0):
    t = tt(d); f = hz(m)
    s = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t) + 0.1 * np.sin(6 * np.pi * f * t)) * np.exp(-t * 8)
    return s * np.minimum(1, t / 0.004) * level * 0.25

def softpad(ms, d, level=1.0):
    t = tt(d); s = sum(np.sin(2 * np.pi * hz(m) * t + rng.uniform(0, 6)) for m in ms)
    env = np.minimum(1, t / 0.6) * np.minimum(1, np.maximum(0, (d - t) / 0.8))
    return lp(s, 1200) * env * level * 0.06

def buzz(d=0.45, level=1.0):
    t = tt(d)
    s = np.tanh(3 * np.sin(2 * np.pi * 160 * t)) * (np.sin(2 * np.pi * 9 * t) > -0.2)
    return lp(s, 900) * np.minimum(1, t / 0.01) * np.minimum(1, (d - t) / 0.05) * level * 0.12

def key(level=1.0):
    t = tt(0.03)
    return hp(rng.standard_normal(len(t)), 2500) * np.exp(-t * 220) * level * 0.15

# ================= W2-I1 five stages of "price?": arrangement (13.5 s, 120 BPM, C major, no voice) =================
DUR = 13.5
N = int(SR * DUR)
dry = np.zeros((N, 2)); verb = np.zeros((N, 2))
ST = [0.5, 1.5, 3.0, 5.5, 8.0]; END = 9.5

# 0 to 0.5: the 11:04 notification, phone buzzing from frame 0
put(dry, buzz(0.45, 1.0), 0.0)
put(dry, bell(88, 0.9, 0.9), 0.02, pan=.2); put(verb, bell(88, .4, .9), 0.02)
put(dry, bell(93, 0.8, 1.0), 0.14, pan=-.2); put(verb, bell(93, .4, 1.0), 0.14)

# groove under stages 1, 2 and 4 (the counter pulses on these beats)
bassline = [48, 48, 55, 48, 52, 48, 55, 57]
def groove(a, b, lvl=1.0):
    for k in range(int(round((b - a) / 0.25))):
        st = a + k * 0.25
        put(dry, bass16(bassline[k % 8], 0.7 * lvl), st)
        put(dry, hat(0.5 if k % 2 else 0.25), st, pan=0.35)
        if k % 2 == 0: put(dry, tom(0.55 * lvl), st)
        if k % 4 == 2: put(dry, clap(0.55 * lvl), st); put(verb, clap(0.25 * lvl), st)
groove(0.5, 3.0)
groove(5.5, 8.0, 0.8)

# a whoosh and a bell on every stage change
chords = [[72, 76, 79], [74, 77, 81], [76, 79, 84], [77, 81, 84], [72, 76, 79]]
for st, ch in zip(ST, chords):
    put(dry, whoosh(0.22, .45), st - 0.22)
    for m in ch: put(dry, bell(m, 0.6, 0.7), st); put(verb, bell(m, .3, .7), st)

# stage 1: thumbs typing the long reply
for k in range(13): put(dry, key(0.9 + 0.3 * (k % 3 == 0)), 0.56 + k * 0.069, pan=-.3 + .05 * (k % 5))
# stage 2: send swoosh, then the catalogue pops in
put(dry, whoosh(0.25, .6, up=True), 1.5); put(dry, pluck(84, .4, 1.0), 2.05); put(dry, pluck(91, .4, .8), 2.12)

# stage 3: seen. the groove drops out; two dings on the blue ticks, then an awkward quiet hat
put(dry, bell(84, 1.0, 1.2), 3.08); put(dry, bell(91, 0.9, 1.4), 3.2); put(verb, bell(91, .6, 1.4), 3.2)
for k in range(10): put(dry, hat(0.25), 3.5 + k * 0.2, pan=.35)
put(dry, softpad([60, 64, 67], 2.4, 0.7), 3.1)

# stage 4: typing... (ticks) and not (a little drop)
for a, b in ((5.75, 6.6), (7.0, 7.55)):
    k = 0
    while a + k * 0.09 < b: put(dry, key(0.7), a + k * 0.09, pan=.25); k += 1
    put(dry, whoosh(0.3, .35, up=False), b)

# stage 5: acceptance. a sliding-down line, the phone lands face down
for st, m in ((8.0, 79), (8.22, 76), (8.44, 72), (8.66, 67)):
    put(dry, pluck(m, .6, 1.0), st); put(verb, pluck(m, .4, .6), st)
put(dry, impact(0.35, 0.6), 8.5)
put(dry, softpad([55, 60, 64], 1.6, 0.8), 8.0)

# end card: warm C major, slow plucks, a final bell
put(dry, softpad([48, 55, 64, 67, 74], 4.0, 1.0), END); put(verb, softpad([60, 67, 76], 4.0, .6), END)
arp = [72, 76, 79, 84, 79, 76]
for k in range(14): put(dry, pluck(arp[k % 6], .5, .7), END + 0.05 + k * 0.25, pan=.25 if k % 2 else -.25)
put(dry, bell(96, 0.7, 1.6), END + 1.25); put(verb, bell(96, .5, 1.6), END + 1.25)

# ---------------- mixdown: music only (no voice track), then two-pass loudnorm to -16 LUFS ----------------
ir_t = tt(1.4)
ir = np.stack([rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.6), rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.6)], 1)
ir = lp(ir.T, 5000).T
wet = np.stack([fftconvolve(verb[:, c], ir[:, c])[:N] for c in range(2)], 1)
wet *= 0.9 / (np.max(np.abs(wet)) + 1e-9) * np.max(np.abs(verb)) * 3
mix = dry + 0.25 * wet
mix = np.tanh(mix * 1.05)
fo = int(0.45 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
fi = int(0.004 * SR); mix[:fi] *= np.linspace(0, 1, fi)[:, None]
mix *= 10 ** (-6 / 20) / np.max(np.abs(mix))
with wave.open("score_raw.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype("<i2").tobytes())
import json, re, subprocess
LUFS = -16
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", "score_raw.wav", "-af", f"loudnorm=I={LUFS}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
m = json.loads(re.findall(r"\{[^{}]*\}", r.stderr)[-1])
af = (f"loudnorm=I={LUFS}:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "score_raw.wav", "-af", af, "-ar", "44100", "score_vo.wav"], check=True)
print(f"score_vo.wav {DUR}s (music only, no voice), input {m['input_i']} LUFS -> {LUFS}")
