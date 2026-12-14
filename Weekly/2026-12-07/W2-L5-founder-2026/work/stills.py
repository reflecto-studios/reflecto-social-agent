import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
times = [float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    pg = b.new_page(viewport={"width":1080,"height":1920})
    pg.goto(Path("trailer.html").resolve().as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    for i, t in enumerate(times):
        pg.evaluate(f"window.__setTime({t})")
        pg.screenshot(path=f"st_{i:02d}.png")
    print("errors:", errs)
    b.close()
