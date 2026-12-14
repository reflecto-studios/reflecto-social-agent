import sys, subprocess, wave, numpy as np
for f in sys.argv[1:]:
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",f,"-ac","1","-ar","16000",f+".wav"])
    w = wave.open(f+".wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float); sr = 16000
    f0s = []
    for i in range(0, len(x) - 1024, 512):
        fr = x[i:i+1024]
        if np.sqrt(np.mean(fr**2)) < 800: continue
        ac = np.correlate(fr, fr, "full")[1023:]
        lo, hi = sr // 300, sr // 60
        k = lo + np.argmax(ac[lo:hi])
        if ac[k] > 0.3 * ac[0]: f0s.append(sr / k)
    print(f"{f:48s} dur {len(x)/sr:4.2f}s  median F0 {np.median(f0s) if f0s else 0:5.1f} Hz")
