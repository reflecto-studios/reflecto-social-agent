# Builds the acted Hindi script, voices it, and writes the picture timing from the real line lengths.
import json, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
M, F = "hi-IN-MadhurNeural", "hi-IN-SwaraNeural"
# (key, act, gap before in s, voice, rate, pitch, gain dB, text)
L = [
 ("q1", 1, 0.05, F, "+22%", "+10Hz", 0, "भैया, रेट?"),
 ("q2", 1, 0.02, M, "+25%", "+14Hz", 0, "स्टॉक है क्या?!"),
 ("meet", 1, 0.15, M, "+18%", "+6Hz", 2, "मिलिए पिंकू भैया से!"),
 ("noapp", 2, 0.20, M, "+4%", "-6Hz", 0, "ना ऐप, ना सिस्टम!"),
 ("d1", 2, 0.25, M, "+22%", "+6Hz", 0, "रेट? भैया!"),
 ("d2", 2, 0.05, M, "+25%", "+10Hz", 0, "स्टॉक? भैया!"),
 ("d3", 2, 0.05, M, "+28%", "+14Hz", 1, "उधार? भैया!"),
 ("d4", 2, 0.15, M, "+4%", "-8Hz", 0, "पासवर्ड? वो भी भैया।"),
 ("then", 3, 0.25, M, "-10%", "-10Hz", 0, "फिर एक दिन..."),
 ("leave", 3, 0.25, M, "+2%", "-8Hz", 2, "भैया ने छुट्टी ले ली।"),
 ("where", 4, 0.30, F, "+24%", "+16Hz", 2, "पिंकू?! पिंकू कहाँ है?!"),
 ("panic", 4, 0.05, M, "+32%", "+16Hz", 2, "चाबी कहाँ है?!"),
 ("froze", 4, 0.35, M, "-4%", "-12Hz", 0, "पूरी दुकान... जम गई।"),
 ("wed", 5, 0.30, M, "+4%", "-5Hz", 0, "अरे यार, शादी में हूँ!"),
 ("wifi", 5, 0.10, F, "+18%", "+14Hz", 0, "भैया, वाई-फ़ाई?"),
 ("dad", 5, 0.20, M, "-2%", "-12Hz", 2, "बेटा... गाड़ी की चाबी?"),
 ("who", 6, 0.35, M, "+10%", "+6Hz", 2, "सच बताओ, आपका पिंकू कौन है?"),
]
work = HERE / "vo"; script = HERE / "vo.json"
cfg = {"voice": M, "bed": True, "sfx": [], "lines": [{"at": i * 8.0, "voice": v, "rate": r, "pitch": p, "gain": g, "text": t} for i, (_, _, _, v, r, p, g, t) in enumerate(L)]}
script.write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
tool = HERE.parents[3] / "design-system/templates/remotion/audio/vo_reel.py"
out = subprocess.run([sys.executable, str(tool), str(script), "--dry"], capture_output=True, text=True, encoding="utf-8", errors="replace")
if out.returncode:
    sys.exit(out.stdout + out.stderr)
dur = [float(l.split("dur")[1].split()[0]) for l in out.stdout.splitlines() if l.startswith("at ")]
t, at, acts = 0.0, {}, {}
for i, (k, act, gap, *_) in enumerate(L):
    if act not in acts:
        acts[act] = 0.0 if act == 1 else round(t + 0.1, 2)
    t += gap
    at[k] = round(t, 2); cfg["lines"][i]["at"] = at[k]; t += dur[i]
total = round(t + 0.6, 2)
order = [acts[a] for a in sorted(acts)] + [total]
rel = lambda k, act: round((at[k] - acts[act]) * 30)
timing = {"total": total, "acts": order,
          "drawers": [rel(k, 2) for k in ("d1", "d2", "d3", "d4")],
          "stop": rel("froze", 4) + 6,
          "calls": [rel("wed", 5) + 4, rel("wifi", 5)],
          "dad": max(0, rel("dad", 5) - 14), "dadSays": rel("dad", 5)}
cfg["sfx"] = [{"at": round(acts[3] + 0.3, 2), "type": "tick"}, {"at": round(acts[4] + timing["stop"] / 30, 2), "type": "thud"}, {"at": round(acts[5] + 0.05, 2), "type": "ring"}]
script.write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
(HERE.parents[3] / "design-system/templates/remotion/src/scenes/pinku.timing.json").write_text(json.dumps(timing, indent=1), encoding="utf-8")
print(json.dumps(timing))
