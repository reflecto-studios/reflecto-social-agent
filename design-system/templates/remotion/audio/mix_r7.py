"""Music under the effects, then master to -14 LUFS and mux onto the silent render.
python audio/mix_r7.py <music.mp3> <start s> <sfx.wav> <silent.mp4> <out.mp4>
"""
import re, subprocess, sys
from pathlib import Path
music, start, sfx, video, out = sys.argv[1:6]
tmp = str(Path(sfx).with_name("mix.wav"))
def lufs(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
seg = str(Path(sfx).with_name("music_seg.wav"))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", start, "-t", "24.8", "-i", music, "-ar", "48000", seg], check=True)
gain = -15.5 - lufs(seg)                       # music sits just under the effects
vol = "volume='if(lt(t,1.75),0.45,if(lt(t,1.9),0.45+(t-1.75)*3.67,if(between(t,18.42,20.15),0.4,1)))':eval=frame"
graph = (f"[0:a]volume={gain:.2f}dB,{vol},afade=t=in:d=0.05,afade=t=out:st=23.4:d=1.4[m];[1:a]volume=2.0[s];"
         "[m][s]amix=inputs=2:duration=longest:normalize=0[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", seg, "-i", sfx, "-filter_complex", graph, "-map", "[a]", "-ar", "48000", tmp], check=True)
g = -14.0 - lufs(tmp)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", tmp, "-filter_complex", f"[1:a]volume={g:.2f}dB,alimiter=limit=0.7:level=false:attack=3[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", "24.8", "-movflags", "+faststart", out], check=True)
e = subprocess.run(["ffmpeg", "-hide_banner", "-i", out, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
print(Path(out).name, "I", re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1], "peak", re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1])
