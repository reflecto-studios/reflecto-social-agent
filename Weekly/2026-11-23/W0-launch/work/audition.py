import asyncio, edge_tts, subprocess, numpy as np, wave
VOICES = ["en-US-ChristopherNeural", "en-US-GuyNeural", "en-US-AndrewNeural", "en-US-BrianNeural", "en-US-DavisNeural", "en-US-RogerNeural"]
TEXT = "In a world... where AI says yes... to everything."
async def main():
    for v in VOICES:
        try:
            await edge_tts.Communicate(TEXT, v, rate="-12%", pitch="-8Hz").save(f"vo/aud_{v}.mp3")
        except Exception as e:
            print(v, "FAILED", e); continue
        subprocess.run(["ffmpeg","-loglevel","error","-y","-i",f"vo/aud_{v}.mp3","-ac","1","-ar","16000",f"vo/aud_{v}.wav"])
        w = wave.open(f"vo/aud_{v}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float); sr = 16000
        f0s = []
        for i in range(0, len(x) - 1024, 512):
            fr = x[i:i+1024]
            if np.sqrt(np.mean(fr**2)) < 800: continue
            ac = np.correlate(fr, fr, "full")[1023:]
            lo, hi = sr // 300, sr // 60
            k = lo + np.argmax(ac[lo:hi])
            if ac[k] > 0.3 * ac[0]: f0s.append(sr / k)
        print(f"{v:28s} dur {len(x)/sr:4.2f}s  median F0 {np.median(f0s):5.1f} Hz")
asyncio.run(main())
