"""Render an HTML file to a PNG at a fixed size with system Chrome.

Usage: python shot.py <page.html> <out.png> <width> <height> [--time T]
With --time, calls window.__setTime(T) before the screenshot (video stills).
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

page_path, out, w, h = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
t = float(sys.argv[sys.argv.index("--time") + 1]) if "--time" in sys.argv else None

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome")
    page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
    page.goto(Path(page_path).resolve().as_uri())
    page.evaluate("document.fonts.ready")
    page.wait_for_load_state("networkidle")
    if t is not None:
        page.evaluate(f"window.__setTime({t})")
    page.wait_for_timeout(200)
    page.screenshot(path=out, type="png")
    browser.close()
print("wrote", out)
