"""Render trailer.html frame by frame (pure function of time) to frames/f_0000.png ...

Usage: python render.py [fps] [duration] [poster_time]
Frame 0 is replaced by the settled poster frame (poster_time), per the brag-slim deliver step.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

fps = int(sys.argv[1]) if len(sys.argv) > 1 else 30
dur = float(sys.argv[2]) if len(sys.argv) > 2 else 35.0
poster_t = float(sys.argv[3]) if len(sys.argv) > 3 else 2.8
out = Path("frames"); out.mkdir(exist_ok=True)
total = round(fps * dur)

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    pg.goto(Path("trailer.html").resolve().as_uri())
    pg.wait_for_load_state("networkidle")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(300)
    # guard: the brand fonts come from Google Fonts; stop rather than render fallback type
    for _ in range(3):
        if pg.evaluate("['Bricolage Grotesque', 'Geist'].every(n => [...document.fonts].some(f => f.family.replace(/\"/g, '') === n && f.status === 'loaded'))"):
            break
        pg.reload(); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    else:
        raise SystemExit("brand fonts did not load")
    for i in range(total):
        t = poster_t if i == 0 else i / fps
        pg.evaluate(f"window.__setTime({t})")
        pg.screenshot(path=str(out / f"f_{i:04d}.png"), type="png")
        if i % 60 == 0:
            print("frame", i, flush=True)
    b.close()
print("done", total)
