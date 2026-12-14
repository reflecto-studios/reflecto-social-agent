"""Stills for checking: python stills.py <times...> (a negative time renders the cover). Writes st_<t>.png and sheet.png."""
import sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
times = [float(x) for x in sys.argv[1:]]
errs, files = [], []
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(Path("trailer.html").resolve().as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
    for t in times:
        pg.evaluate(f"window.__setTime({t})"); f = f"st_{t:05.2f}.png"; pg.screenshot(path=f); files.append(f)
    b.close()
ims = [Image.open(f).resize((360, 640)) for f in files]
cols = min(6, len(ims)); rows = (len(ims) + cols - 1) // cols
sh = Image.new("RGB", (cols * 370, rows * 650), "white")
for i, im in enumerate(ims): sh.paste(im, ((i % cols) * 370, (i // cols) * 650))
sh.save("sheet.png"); print("errors:", errs)
