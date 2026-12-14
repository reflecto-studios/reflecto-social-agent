"""R7 soundtrack from the SFX Kit (github.com/wyzowl/sfx-kit, CC0; used files are copied to audio/sfx/).
Every sound is placed so that its own sync point lands on the moment in src/scenes/R7.tsx.
python audio/sfx_r7.py <out.wav> [--kit <path to a kit clone>]     # --kit refreshes audio/sfx/ from the clone
"""
import json, shutil, subprocess, sys, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
LIB = HERE / "sfx"
SR = 48000
DUR = 24.8
E = []   # (moment in seconds, sound id, gain dB)

def add(t, sid, db=0.0): E.append((t, sid, db))
def typing(text, start, cps, db=-7.0):
    for i, ch in enumerate(text):
        add(start + i / cps, "keyboard-space-soft" if ch == " " else "keyboard-letter-soft", db)

# opening line and icons
add(0.08, "pop-small-in", -3); add(0.40, "pop-small-in", -3)
add(0.84, "whoosh-fast-soft", -5)
add(1.04, "impact-light-firm", -4); add(1.22, "pop-medium-in", -5)
# whips
add(2.04, "whoosh-medium-medium", -2); add(2.90, "whoosh-medium-soft", -2); add(11.28, "whoosh-medium-medium", -3)
add(13.83, "whoosh-fast-soft", -3); add(14.92, "whoosh-fast-soft", -3)
typing("We build the", 1.98, 17)
# board card
add(2.98, "appear-flip-quick", -4); add(3.0, "data-progress-long", -10)
for t in (3.30, 3.58, 3.86): add(t, "writing-pen-tick", -3)
add(3.40, "pop-small-in", -6)
# dark act and pills
add(4.34, "reverse-whoosh-short-soft", -5); add(4.36, "bass-808-short", -8)
add(4.75, "swish-medium", -6); add(5.55, "swipe-fast-soft", -5); add(6.0, "click-button-medium", -5)
typing("Websites", 6.0, 9, -5)
add(7.55, "swipe-fast-soft", -5); add(8.10, "whoosh-medium-soft", -4)
# flash to one word
add(8.86, "reverse-whoosh-medium-soft", -3); add(9.04, "boom-hit-soft", -5); add(9.20, "pop-medium-in", -3)
typing("Built by the people you talk to.", 9.82, 30, -10)
# slab and its words
add(11.62, "pop-small-in", -4); add(11.92, "pop-small-in", -5); add(12.36, "pop-medium-in", -4)
add(12.72, "whoosh-fast-soft", -6)
add(14.02, "click-tap-medium", -4); add(14.77, "click-tap-medium", -4); add(15.14, "click-tap-medium", -3)
# stacked limits
add(15.72, "reverse-whoosh-short-soft", -5); add(15.76, "boom-hit-soft", -7)
for t in (16.40, 17.0, 17.55): add(t, "click-toggle-on-medium", -3)
add(18.28, "whoosh-medium-medium", -4)
# giant typing, then the pull back
typing("Two projects at a time.", 18.46, 19, -2)
add(19.50, "move-zoom-out", -5)
# sign-off
add(20.20, "riser-1s-soft", -4); add(20.24, "boom-hit-soft", -6)
add(20.62, "sting-warm-short", -4)
typing("Built for you, not rented.", 22.12, 30, -10)
typing("We build yours.", 23.36, 20, -5)
add(24.12, "notification-success-soft", -5)

# thriller layer: heavy hits on the act changes, risers into the two flashes
for t_, db_ in [(2.04, -7), (4.34, -5), (11.28, -8), (15.76, -6), (18.46, -9)]:
    add(t_, "cinematic-drum-big", db_)
add(9.04, "cinematic-slam-big", -6); add(20.24, "cinematic-slam-big", -5)
add(8.84, "riser-2s-soft", -6); add(15.70, "riser-1s-soft", -7)

def main():
    kit = Path(sys.argv[sys.argv.index("--kit") + 1]) if "--kit" in sys.argv else None
    ids = sorted({e[1] for e in E})
    LIB.mkdir(exist_ok=True)
    meta_file = LIB / "sync.json"
    if kit:
        data = json.loads((kit / "sounds.json").read_text(encoding="utf-8"))
        items = data["sounds"] if isinstance(data, dict) else data
        items = list(items.values()) if isinstance(items, dict) else items
        by = {s["id"]: s for s in items}
        missing = [i for i in ids if i not in by]
        if missing: sys.exit(f"not in the kit: {missing}")
        for i in ids: shutil.copyfile(kit / by[i]["file"], LIB / f"{i}.wav")
        shutil.copyfile(kit / "LICENSE", LIB / "LICENSE")
        meta_file.write_text(json.dumps({i: by[i]["sync"]["at"] for i in ids}, indent=1), encoding="utf-8")
    sync = json.loads(meta_file.read_text(encoding="utf-8"))
    clips = {}
    for i in ids:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(LIB / f"{i}.wav"), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
        clips[i] = np.frombuffer(raw, dtype="<f4").reshape(-1, 2).astype(float)
    n = int(SR * DUR)
    mix = np.zeros((n, 2))
    for t, sid, db in E:
        c = clips[sid] * 10 ** (db / 20)
        a = int(round((t - sync[sid]) * SR))
        if a < 0: c, a = c[-a:], 0
        b = min(n, a + len(c))
        if b > a: mix[a:b] += c[: b - a]
    mix[-int(SR * 0.3):] *= np.linspace(1, 0, int(SR * 0.3))[:, None]
    peak = np.max(np.abs(mix))
    mix *= min(1.0 / peak * 0.7, 4.0)
    with wave.open(sys.argv[1], "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes())
    print(f"{len(E)} placements, {len(ids)} sounds")

main()
