"""Scene timing from the voice lengths. Usage: python timing.py <on-screen words per line...> [--gap 0.5] [--tail 1.6]
Each slot holds its voice line plus a gap, and at least long enough to read its on-screen words (0.3 s a word after the reveal).
Writes timing.json: at (scene starts), vo (voice starts), dur (voice lengths), end (total seconds)."""
import json, sys
a = sys.argv[1:]
def opt(k, d):
    if k in a:
        i = a.index(k); v = float(a[i + 1]); del a[i:i + 2]; return v
    return d
gap, tail = opt("--gap", 0.5), opt("--tail", 1.6)
words = [int(x) for x in a]
lines = json.load(open("vo_script.json", encoding="utf-8"))["lines"]
assert len(words) == len(lines), "one word count per voice line"
at, vo, t = [], [], 0.0
for i, (ln, n) in enumerate(zip(lines, words)):
    lead = 0.15 if i == 0 else 0.2
    at.append(round(t, 3)); vo.append(round(t + lead, 3))
    reveal = min(0.6, 0.08 * n)
    slot = max(lead + ln["dur"] + gap, 0.15 + reveal + 0.3 * n + 0.15)
    if i == len(lines) - 1: slot = max(lead + ln["dur"] + tail, slot)
    t += slot
T = {"at": at, "vo": vo, "dur": [ln["dur"] for ln in lines], "end": round(t, 2)}
json.dump(T, open("timing.json", "w"), indent=1)
print(T)
