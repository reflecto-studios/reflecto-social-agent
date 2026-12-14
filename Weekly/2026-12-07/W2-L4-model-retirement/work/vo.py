"""Make every voiceover line in vo_script.json: edge-tts (via `py`) -> trimmed, EQ'd, compressed vo/<id>.wav.

Usage (from the video folder): python vo.py [--only L03] [--force]
Only approved, public post text goes to the online voice service (Posting.md, Online services).
Writes each line's duration back into vo_script.json ("dur") so you can set the timings.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
force = "--force" in sys.argv
cfg = json.loads(Path("vo_script.json").read_text(encoding="utf-8"))
Path("vo").mkdir(exist_ok=True)
CHAIN = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
         "aresample=44100,{shift}highpass=f=75,equalizer=f=160:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1:g=2,"
         "acompressor=threshold=-20dB:ratio=3:attack=8:release=180:makeup=3,alimiter=limit=0.89")
for ln in cfg["lines"]:
    if only and ln["id"] != only:
        continue
    out = Path("vo") / f"{ln['id']}.wav"
    if out.exists() and not force:
        print("keep", out, "(--force to remake)")
        continue
    raw = Path("vo") / f"{ln['id']}_raw.mp3"
    r = subprocess.run(["py", str(HERE / "tts.py"), cfg["voice"], ln.get("rate", "-4%"), ln.get("pitch", "+0Hz"), str(raw), ln["text"]], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"{ln['id']}: voice service failed. Is edge-tts installed for `py` and the internet up?\n{r.stderr[-400:]}")
    st = float(ln.get("shift", 0) or 0)
    shift = f"rubberband=pitch={2 ** (st / 12):.4f}:formant=shifted," if st else ""
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(raw), "-af", CHAIN.format(shift=shift), "-ac", "1", "-ar", "44100", str(out)], check=True)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)], capture_output=True, text=True).stdout)
    ln["dur"] = round(d, 3)
    print(f"{ln['id']} {d:5.2f}s  {ln['text']}")
Path("vo_script.json").write_text(json.dumps(cfg, indent=1, ensure_ascii=False), encoding="utf-8")
