"""Voiceover + restrained sound mix for a reel. Uses the edge-tts online voice (approved, public post text only).

python audio/vo_reel.py <script.json> --dry                      # make the lines, print each duration (retime the scene to these)
python audio/vo_reel.py <script.json> <silent.mp4> <out-dir> <name>   # mix and write <name>-9x16.mp4 and <name>-4x5-linkedin.mp4

script.json: {"voice": "hi-IN-MadhurNeural", "rate": "+0%", "bed": true,
              "lines": [{"at": 0.2, "text": "...", "rate": "+4%", "pitch": "+6Hz", "voice": "...", "gain": 2}], "sfx": [{"at": 7.9, "type": "ring"|"thud"|"tick"}]}
Voices: hi-IN-MadhurNeural (Hindi, male), en-US-AndrewNeural (English, male, the founders' choice).
The bed is a very soft pad made here (no samples), about 22 dB under the voice. Mixed to -14 LUFS (LinkedIn cut -16).
"""
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

SR = 48000
HERE = Path(__file__).resolve().parent
TTS = HERE.parents[1] / "video" / "tts.py"
CHAIN = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
         "highpass=f=75,equalizer=f=160:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1:g=2,"
         "acompressor=threshold=-20dB:ratio=3:attack=8:release=180:makeup=3,alimiter=limit=0.89")


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        sys.exit(f"failed: {' '.join(map(str, cmd[:3]))}\n{r.stderr[-600:]}")
    return r


def read_wav(p):
    with wave.open(str(p)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(float) / 32768


def speak(cfg, work):
    work.mkdir(parents=True, exist_ok=True)
    out = []
    for i, ln in enumerate(cfg["lines"]):
        voice, rate = ln.get("voice", cfg["voice"]), ln.get("rate", cfg.get("rate", "+0%"))
        key = work / f"line{i:02d}"
        tag = f"{voice}|{rate}|{ln.get('pitch', '+0Hz')}|{ln['text']}"
        wav = key.with_suffix(".wav")
        if not (wav.exists() and key.with_suffix(".txt").exists() and key.with_suffix(".txt").read_text(encoding="utf-8") == tag):
            mp3 = key.with_suffix(".mp3")
            cmd = ["py", str(TTS), voice, rate, ln.get("pitch", "+0Hz"), str(mp3), ln["text"]]
            for attempt in range(3):   # the service sometimes returns no audio; if it keeps failing, reword the line
                if subprocess.run(cmd, capture_output=True).returncode == 0:
                    break
            else:
                sys.exit(f"voice service gave no audio for line {i}: {ln['text']}")
            run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-af", CHAIN, "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", str(wav)])
            key.with_suffix(".txt").write_text(tag, encoding="utf-8")
        out.append(read_wav(wav) * 10 ** (float(ln.get("gain", 0)) / 20))   # per-line loudness, for shouts and asides
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = sys.argv[1:]
    script = Path(args[0]).resolve()
    cfg = json.loads(script.read_text(encoding="utf-8"))
    work = script.parent / "vo"
    clips = speak(cfg, work)
    for ln, c in zip(cfg["lines"], clips):
        print(f"at {ln.get('at', 0):5.2f}  dur {len(c) / SR:5.2f}  {ln['text']}")
    if "--dry" in args:
        return
    video, outdir, name = Path(args[1]), Path(args[2]), args[3]
    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)]).stdout)
    n = int(dur * SR)
    voice = np.zeros(n)
    prev_end = 0.0
    for ln, c in zip(cfg["lines"], clips):
        a = ln["at"]
        if a < prev_end - 0.02:
            sys.exit(f"overlap: line at {a} starts before the previous one ends ({prev_end:.2f})")
        prev_end = a + len(c) / SR
        if prev_end > dur + 0.02:
            sys.exit(f"line at {a} ends at {prev_end:.2f}, after the video ({dur:.2f})")
        i = int(a * SR)
        j = min(n, i + len(c))
        voice[i:j] += c[: j - i]
    mix = voice * 0.9
    t = np.arange(n) / SR
    if cfg.get("bed", True):
        bed = np.zeros(n)
        chords = [[146.8, 220.0, 293.7], [130.8, 196.0, 261.6], [116.5, 174.6, 233.1], [130.8, 196.0, 261.6]]
        for k in range(int(dur // 4) + 1):
            a, b = int(k * 4 * SR), min(n, int((k + 1) * 4 * SR))
            if a >= n:
                break
            x = t[: b - a]
            env = np.minimum(1, x / 1.2) * np.minimum(1, (x[-1] - x) / 1.2)
            bed[a:b] += env * sum(np.sin(2 * np.pi * f * x) for f in chords[k % 4]) / 3
        rms_v = np.sqrt(np.mean(voice[np.abs(voice) > 0.01] ** 2))
        bed *= rms_v * 10 ** (-22 / 20) / max(1e-9, np.sqrt(np.mean(bed ** 2)))
        mix += bed
    rng = np.random.default_rng(3)
    for fx in cfg.get("sfx", []):
        x = np.arange(int(SR * 1.0)) / SR
        if fx["type"] == "ring":
            s = 0.07 * (np.sin(2 * np.pi * 880 * x) + np.sin(2 * np.pi * 1108 * x)) * ((x % 0.5) < 0.28) * np.minimum(1, (1 - x) * 4)
        elif fx["type"] == "thud":
            s = 0.35 * np.sin(2 * np.pi * np.cumsum(45 + 90 * np.exp(-x * 18)) / SR) * np.exp(-x * 9)
        else:
            s = 0.12 * rng.standard_normal(len(x)) * np.exp(-x * 70)
        i = int(fx["at"] * SR)
        j = min(n, i + len(s))
        mix[i:j] += s[: j - i]
    mix[-int(SR * 0.4):] *= np.linspace(1, 0, int(SR * 0.4))
    mix = np.tanh(mix)
    wavp = work / "mix.wav"
    with wave.open(str(wavp), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.stack([mix, mix], axis=1) * 32767).astype("<i2").tobytes())
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(wavp), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = float([l for l in err[err.rfind("Summary"):].splitlines() if l.strip().startswith("I:")][0].split()[1])
    gain = round(-14.0 - lufs, 2)
    outdir.mkdir(parents=True, exist_ok=True)
    tall = outdir / f"{name}-9x16.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(wavp), "-filter_complex", f"[1:a]volume={gain}dB,alimiter=limit=0.79:level=false[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(tall)])
    run(["ffmpeg", "-v", "error", "-y", "-i", str(tall), "-vf", "crop=1080:1350:0:285", "-af", "volume=-2dB", "-c:v", "libx264", "-crf", "20",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(outdir / f"{name}-4x5-linkedin.mp4")])
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(tall), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    print("\n".join(l.strip() for l in err[err.rfind("Summary"):].splitlines() if l.strip().startswith(("I:", "Peak:"))))
    print("wrote", tall)


if __name__ == "__main__":
    main()
