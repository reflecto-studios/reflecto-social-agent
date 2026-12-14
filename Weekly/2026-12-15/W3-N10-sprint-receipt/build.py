"""W3-N10: a thermal-printer receipt for one made-up sprint week. Own SVG art. python build.py"""
import math
import random
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

Image.init()
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
W, H = 1080, 1350
MARK = (ROOT / "design-system/engine/mark.svg").read_text(encoding="utf-8")


def T(x, y, s, size, font="Inter Tight", weight=600, color="#222", anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}" '
            f'text-anchor="{anchor}" {extra}>{s}</text>')


def G(x, y, inner, rot=0, extra=""):
    return f'<g transform="translate({x} {y}) rotate({rot})" {extra}>{inner}</g>'


def brand(x, y, color, disc="#17120f"):
    mark = MARK.replace("<svg ", '<svg x="10" y="10" width="34" height="33" ', 1)
    return f'<g transform="translate({x} {y})"><circle cx="27" cy="27" r="27" fill="{disc}"/>{mark}{T(68, 37, "Reflecto Studios", 30, weight=600, color=color)}</g>'

FONTS = "https://fonts.googleapis.com/css2?family=Courier+Prime:wght@400;700&family=Inter+Tight:wght@600&display=block"
FACES = ['700 40px "Courier Prime"', '400 30px "Courier Prime"', '600 30px "Inter Tight"']
INK, F = "#24242a", "Courier Prime"
ITEMS = [(5, "STANDUP", "2h 30"), (4, '"QUICK" CALL', "6h 00"), (1, "MEETING TO PLAN MEETING", "1h 30"), (1, "ESTIMATE OF ESTIMATE", "4h 00"),
         (9, "TICKET RENAMED", "5h 00"), (31, "CARD MOVED ON BOARD", "6h 00"), (1, "\"WORKS ON MY LAPTOP\"", "7h 00"), (1, "REFACTOR, UNREQUESTED", "8h 00")]


def mins(s):
    h, m = s.split("h ")
    return int(h) * 60 + int(m)


assert sum(mins(i[2]) for i in ITEMS) == 40 * 60


def counter():
    """Speckled terrazzo counter."""
    r = random.Random(3)
    chips = []
    for _ in range(1100):
        x, y, s = r.uniform(0, W), r.uniform(0, H), r.uniform(4, 17)
        pts = " ".join(f"{x + s * r.uniform(.4, 1.2) * math.cos(k * 1.26):.0f},{y + s * r.uniform(.4, 1.2) * math.sin(k * 1.26):.0f}" for k in range(5))
        chips.append(f'<polygon points="{pts}" fill="{r.choice(["#24504f", "#d8735a", "#e9e4d8", "#1d3a3b", "#4f8583", "#c9a35c"])}" opacity="{r.uniform(.45, .85):.2f}"/>')
    return f'<rect width="{W}" height="{H}" fill="#356866"/>' + "".join(chips)


def paper():
    x0, x1, y1 = 150, 930, 1232
    zig = "".join(f" L{x1 - 20 * k - 10} {y1 + 18} L{x1 - 20 * k - 20} {y1}" for k in range(39))
    d = f"M{x0} 66 H{x1} V{y1}{zig} Z"
    return (f'<path d="{d}" transform="translate(14 16)" fill="#0d2322" opacity=".45"/><path d="{d}" fill="#fbfaf6"/>'
            f'<linearGradient id="curl" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".09"/><stop offset=".14" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset=".84" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".11"/></linearGradient>'
            f'<path d="{d}" fill="url(#curl)"/>')


def dash(y):
    return f'<path d="M190 {y} H890" stroke="{INK}" stroke-width="3" stroke-dasharray="12 9"/>'


def receipt():
    o = [counter(), paper()]
    # printer mouth
    o.append('<rect x="70" y="-30" width="940" height="100" rx="26" fill="#1b1d21"/><rect x="124" y="50" width="832" height="18" rx="9" fill="#05060a"/>'
             '<circle cx="962" cy="28" r="10" fill="#4ade80"/><rect x="100" y="14" width="120" height="14" rx="7" fill="#33363d"/>')
    mid = lambda y, s, z, w=700: T(540, y, s, z, F, w, INK, "middle")
    o += [mid(132, "THE SPRINT COUNTER", 52), mid(174, "one made-up week, MON to FRI", 30, 400), dash(204)]
    o += [T(190, 244, "QTY  ITEM", 30, F, 700, INK), T(890, 244, "HOURS", 30, F, 700, INK, "end")]
    for i, (q, name, h) in enumerate(ITEMS):
        y = 298 + i * 52
        o.append(T(190, y, f"{q:>2}", 32, F, 400, INK, extra='xml:space="preserve"') + T(266, y, name.replace('"', "&quot;"), 32, F, 400, INK) + T(890, y, h, 32, F, 700, INK, "end"))
    o += [dash(694), T(190, 752, "TOTAL", 50, F, 700, INK), T(890, 752, "40h 00", 50, F, 700, INK, "end"), dash(786)]
    o += [mid(852, "FEATURES SHIPPED:", 52),
          '<rect x="190" y="878" width="700" height="170" fill="#24242a"/>',
          T(540, 948, "1 &quot;COMING SOON&quot;", 58, F, 700, "#fbfaf6", "middle"),
          T(540, 1018, "BADGE", 58, F, 700, "#fbfaf6", "middle")]
    o.append(mid(1094, "NO EXCHANGE. NO REFUND.", 34))
    r = random.Random(8)
    x, bars = 300, []
    while x < 780:
        w = r.choice([3, 3, 5, 8])
        bars.append(f'<rect x="{x}" y="1116" width="{w}" height="62" fill="{INK}"/>')
        x += w + r.choice([3, 4, 6])
    o += bars + [mid(1214, "see you next sprint", 30, 400)]
    o.append('<rect x="36" y="1265" width="326" height="68" rx="34" fill="#fbfaf6"/>' + brand(43, 1272, INK))
    return "".join(o)


PAGES = [receipt()]


# ---------------------------------------------------------------- render
LINT = """() => {
  const out = [], S = document.querySelector('svg#slide').getBoundingClientRect(), b = [];
  for (const t of document.querySelectorAll('svg#slide text')) {
    const fs = parseFloat(t.getAttribute('font-size')), r = t.getBoundingClientRect(), s = t.textContent.slice(0, 28);
    if (fs < 28) out.push('small ' + fs + ' ' + s);
    if (r.left < 30 || r.right > S.width - 30 || r.top < 20 || r.bottom > S.height - 20) out.push('edge: ' + s);
    b.push({r, s, fs});
  }
  for (let i = 0; i < b.length; i++) for (let j = i + 1; j < b.length; j++) {
    const a = b[i].r, c = b[j].r;
    const x = Math.min(a.right, c.right) - Math.max(a.left, c.left), y = Math.min(a.bottom, c.bottom) - Math.max(a.top, c.top);
    if (x > 6 && y > Math.min(a.height, c.height) * 0.45) out.push('overlap: ' + b[i].s + ' / ' + b[j].s);
  }
  return out;
}"""


def main():
    head = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><link href="{FONTS}" rel="stylesheet">'
            '<style>html,body{margin:0;padding:0}svg{display:block}text{white-space:pre}</style></head><body>')
    single = len(PAGES) == 1
    files, bad = [], 0
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for i, body in enumerate(PAGES, 1):
            stem = "poster" if single else f"page-{i:02d}"
            src = HERE / f"{stem}.html"
            src.write_text(head + f'<svg id="slide" xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{body}</svg></body></html>', encoding="utf-8")
            page.goto(src.as_uri())
            page.wait_for_load_state("networkidle")
            page.evaluate("(f) => Promise.all(f.map(x => document.fonts.load(x)))", FACES)
            page.evaluate("document.fonts.ready")
            missing = page.evaluate("(f) => f.filter(x => !document.fonts.check(x))", FACES)
            issues = page.evaluate(LINT) + [f"font not loaded: {m}" for m in missing]
            png = HERE / f"{stem}.png"
            page.locator("#slide").screenshot(path=str(png))
            files.append(png)
            bad += bool(issues)
            print("OK " if not issues else "FIX", png.name, issues or "")
        browser.close()
    if not single:
        imgs = [Image.open(f).convert("RGB") for f in files]
        imgs[0].save(HERE / "carousel.pdf", save_all=True, append_images=imgs[1:], resolution=72, quality=95)
        cols, tw, th = 4, 360, 450
        rows = math.ceil(len(imgs) / cols)
        sheet = Image.new("RGB", (cols * tw + (cols + 1) * 12, rows * th + (rows + 1) * 12), (40, 40, 40))
        for k, im in enumerate(imgs):
            sheet.paste(im.resize((tw, th), Image.LANCZOS), (12 + (k % cols) * (tw + 12), 12 + (k // cols) * (th + 12)))
        sheet.save(HERE / "contact-sheet.png")
    print(len(files), "pages,", bad, "with issues")
    sys.exit(2 if bad else 0)


if __name__ == "__main__":
    main()
