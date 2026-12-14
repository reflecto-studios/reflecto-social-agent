"""Render a design-system spec to PNGs (+ PDF for carousels and decks) with the brand engine.

Usage (from the agent folder):
  python design-system/engine/render.py <path/to/spec.json> [--only 3]

Writes next to the spec: slide-01.png ..., carousel.pdf or deck.pdf, contact-sheet.png,
and prints a lint report per slide (overflow, text under 24 px, more than one accent).
Exit code 2 when any slide has lint issues, so a check can fail loudly.
"""
import json
import sys
from pathlib import Path

from PIL import Image

Image.init()   # registers the JPEG writer the PDF export needs
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
SIZES = {"carousel": (1080, 1350), "square": (1080, 1080), "story": (1080, 1920), "deck": (1920, 1080), "poster": (1080, 1350)}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    spec_path = Path(sys.argv[1]).resolve()
    only = int(sys.argv[sys.argv.index("--only") + 1]) if "--only" in sys.argv else None
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    out = spec_path.parent
    fmt = spec.get("format", "carousel")
    w, h = SIZES.get(fmt, SIZES["carousel"])
    for s in spec["slides"]:                                     # image paths are relative to the spec
        if s.get("src") and not str(s["src"]).startswith(("http:", "https:", "file:", "data:")):
            s["src_resolved"] = (out / s["src"]).resolve().as_uri()
    mark = (HERE / "mark.svg").read_text(encoding="utf-8").replace("<svg ", '<svg style="height:auto;overflow:visible" ', 1)

    files, problems = [], 0
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
        page.goto((HERE / "template.html").as_uri())
        page.wait_for_load_state("networkidle")
        page.evaluate("document.fonts.ready")
        # load every face the layouts measure with, so fitted text is sized with the real font, not a fallback
        page.evaluate("""Promise.all(['800 100px "Inter Tight"', '700 100px "Inter Tight"', '600 40px "Inter Tight"', '500 30px "Inter Tight"', '400 30px "Inter Tight"',
                         '400 30px "Geist Mono"', '500 30px "Geist Mono"'].map(f => document.fonts.load(f)))""")
        page.evaluate("(m) => window.__setMark(m)", mark)
        for i in range(len(spec["slides"])):
            if only and i + 1 != only:
                continue
            page.evaluate("([s, i]) => window.__render(s, i)", [spec, i])
            page.evaluate("document.fonts.ready")
            page.evaluate("window.__postfit && window.__postfit()")   # refit masthead-style lines with the real fonts
            page.wait_for_function("Array.from(document.images).every(im => im.complete)")
            page.wait_for_timeout(120)
            issues = page.evaluate("window.__lint()")
            f = out / f"slide-{i + 1:02d}.png"
            page.locator("#slide").screenshot(path=str(f))
            files.append(f)
            tag = "OK  " if not issues else "FIX "
            problems += bool(issues)
            print(f"{tag}{f.name}  {spec['slides'][i]['layout']}")
            for it in issues:
                print("      -", it)
        browser.close()

    if not only and files:
        imgs = [Image.open(f).convert("RGB") for f in files]
        if fmt in ("carousel", "deck"):
            pdf = out / f"{fmt}.pdf"
            imgs[0].save(pdf, save_all=True, append_images=imgs[1:], resolution=72, quality=95)
            print("wrote", pdf.name)
        cols = min(5, len(imgs)); rows = -(-len(imgs) // cols)
        tw = 360; th = int(tw * h / w)
        sheet = Image.new("RGB", (cols * tw + (cols + 1) * 12, rows * th + (rows + 1) * 12), (40, 40, 40))
        for k, im in enumerate(imgs):
            sheet.paste(im.resize((tw, th)), (12 + (k % cols) * (tw + 12), 12 + (k // cols) * (th + 12)))
        sheet.save(out / "contact-sheet.png")
        print("wrote contact-sheet.png")
    print(f"{len(files)} slide(s), {problems} with lint issues")
    sys.exit(2 if problems else 0)


if __name__ == "__main__":
    main()
