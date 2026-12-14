"""Render a poster template to PNG with the brand mark injected.

Usage (from anywhere inside the agent folder):
  python design-system/templates/posters/build_poster.py <poster.src.html> <out.png> [width height]
Copy a template into your post folder first and edit its copy; the mark is found automatically.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _find_mark import inject  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

src, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
w, h = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1080, 1350)
built = src.with_name(src.name.replace(".src.html", ".html") if ".src.html" in src.name else src.stem + ".built.html")
built.write_text(inject(src.read_text(encoding="utf-8")), encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    pg = b.new_page(viewport={"width": w, "height": h})
    pg.goto(built.as_uri())
    pg.wait_for_load_state("networkidle")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(250)
    pg.screenshot(path=str(out))
    b.close()
print("wrote", out)
