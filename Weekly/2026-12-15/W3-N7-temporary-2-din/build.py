"""W3-N7 "Temporary, 2 din": a plaster wall patched for years. Own SVG art; wall and dates are made up. python build.py"""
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

FONTS = "https://fonts.googleapis.com/css2?family=Kalam:wght@400;700&family=Inter+Tight:wght@600&display=block"
FACES = ['700 60px Kalam', '400 40px Kalam', '600 30px "Inter Tight"']
INK, MARKER = "#2a2622", "#1d3f8f"

DEFS = """<defs>
<filter id="plaster" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency="0.012 0.016" numOctaves="6" seed="4" result="n"/>
  <feDiffuseLighting in="n" surfaceScale="7" lighting-color="#e9e1d2" diffuseConstant="1.12"><feDistantLight azimuth="225" elevation="52"/></feDiffuseLighting>
</filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="2" seed="9"/>
  <feColorMatrix values="0 0 0 0 0.25  0 0 0 0 0.2  0 0 0 0 0.15  0 0 0 0.55 -0.22"/></filter>
<filter id="rough" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="4" seed="2" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="22" xChannelSelector="R" yChannelSelector="G" result="d"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="5" seed="12" result="m"/>
  <feDiffuseLighting in="m" surfaceScale="3" lighting-color="#fff" result="l"><feDistantLight azimuth="225" elevation="55"/></feDiffuseLighting>
  <feComposite in="l" in2="d" operator="arithmetic" k1="1.2" result="s"/><feComposite in="s" in2="d" operator="in"/>
</filter>
<filter id="drop" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="6" dy="9" stdDeviation="6" flood-color="#3b2d1c" flood-opacity=".38"/></filter>
<radialGradient id="light" cx="0.25" cy="0.15" r="1.1"><stop offset="0" stop-color="#fff4da" stop-opacity=".22"/><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#241708" stop-opacity=".36"/></radialGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f7fd1"/><stop offset="1" stop-color="#bfe4f7"/></linearGradient>
</defs>"""


def wall():
    return (DEFS + '<rect width="1080" height="1350" filter="url(#plaster)"/><rect width="1080" height="1350" filter="url(#grain)" opacity=".7"/>')


def blob(cx, cy, w, h, col, seed, op=1.0):
    """A trowelled patch of newer plaster."""
    r = random.Random(seed)
    pts = []
    for k in range(14):
        a = k / 14 * math.tau
        ca, sa = math.cos(a), math.sin(a)
        sx = math.copysign(abs(ca) ** 0.55, ca)
        sy = math.copysign(abs(sa) ** 0.55, sa)
        j = r.uniform(.9, 1.1)
        pts.append((cx + sx * w / 2 * j, cy + sy * h / 2 * j))
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    d = "M%.0f %.0f" % mid(pts[-1], pts[0])
    for k, p in enumerate(pts):
        m = mid(p, pts[(k + 1) % len(pts)])
        d += " Q%.0f %.0f %.0f %.0f" % (p[0], p[1], m[0], m[1])
    return f'<g filter="url(#drop)" opacity="{op}"><path d="{d}Z" fill="{col}" filter="url(#rough)"/></g>'


def tape(x, y, rot, w=130):
    edge = f"M0 4 L{w} 0 l-7 11 l8 10 l-7 12 l5 11 L4 46 l7 -12 l-9 -10 l8 -11 z"
    return G(x, y, G(-w / 2, -22, f'<path d="{edge}" fill="#e8d79a" opacity=".82"/><path d="M14 14 H{w-16} M20 31 H{w-24}" stroke="#c9b46f" stroke-width="2" opacity=".7"/>'), rot)


def tag(cx, cy, date, lines, rot, w=470):
    h = 112 + 50 * len(lines)
    body = (f'<g filter="url(#drop)"><path d="M{-w/2} {-h/2} L{w/2} {-h/2+4} L{w/2-3} {h/2} L{-w/2+4} {h/2-3} Z" fill="#fbf6e6"/></g>'
            + T(0, -h / 2 + 66, date, 52, "Kalam", 700, "#b3261e", "middle")
            + "".join(T(0, -h / 2 + 128 + i * 50, l, 41, "Kalam", 400, MARKER, "middle") for i, l in enumerate(lines))
            + tape(0, -h / 2 - 2, -3))
    return G(cx, cy, body, rot)


def crack(x, y, seed, n=14):
    r = random.Random(seed)
    pts, px, py = [(x, y)], x, y
    for _ in range(n):
        px += r.uniform(14, 40)
        py += r.uniform(-30, 46)
        pts.append((px, py))
    d = "M" + " L".join("%.0f %.0f" % p for p in pts)
    bx, by = pts[n // 2]
    return (f'<path d="{d}" fill="none" stroke="#4a3a28" stroke-width="7" stroke-linejoin="bevel" stroke-linecap="round"/>'
            f'<path d="M{bx:.0f} {by:.0f} l-18 34 l8 26 l-22 30" fill="none" stroke="#4a3a28" stroke-width="4"/>')


# patch: centre, size, colour, tag date, tag lines, tilt
P = [
    (540, 645, 620, 390, "#d9cbb0", "12 March 2023", ["temporary, 2 din"], -3),
    (285, 375, 490, 300, "#c9c3b6", "June 2023", ["coupon code,", "added by hand"], 2.5),
    (790, 990, 500, 290, "#e2d3c0", "November 2023", ["new form. old one", "still gets mail"], -2),
    (800, 385, 480, 300, "#bfb3a0", "April 2024", ["Meena copies the", "orders every evening"], -3.5),
    (285, 990, 490, 290, "#d2bfa4", "January 2025", ["DO NOT TOUCH.", "nobody knows why"], 3),
]
LINES = {2: ["It held. So we did it again."], 3: ["Nobody removed the first one."], 4: ["Now a person is part of the patch."],
         5: ["The new rule is: do not touch."], 6: ["Every new job starts by", "looking for a free spot."]}


def patch(i, with_tag=True):
    cx, cy, w, h, col, date, lines, rot = P[i]
    out = blob(cx, cy, w, h, col, 30 + i)
    if with_tag:
        out += tag(cx + (0 if i else 0), cy, date, lines, rot, 450 if i else 490)
    return out


def foot(n):
    return (f'<rect x="0" y="1246" width="1080" height="104" fill="#2d241a" opacity=".86"/>' + brand(56, 1270, "#f4ecdc")
            + T(1024, 1309, f"{n} / 7" + ("" if n == 7 else "  →"), 30, weight=600, color="#f4ecdc", anchor="end"))


def scrawl(lines, y=130, size=62):
    return "".join(T(540, y + i * 70, l, size, "Kalam", 700, INK, "middle") for i, l in enumerate(lines))


def cover():
    out = wall() + crack(150, 560, 5, 30)
    out += blob(540, 860, 660, 440, "#d9cbb0", 30)
    out += tag(540, 860, "12 March 2023", ["temporary, 2 din"], -3, 480)
    out += G(540, 250, T(0, 0, "Temporary,", 150, "Kalam", 700, INK, "middle") + T(0, 160, "2 din.", 150, "Kalam", 700, "#b3261e", "middle"), -2)
    out += T(540, 545, "A made-up wall. One quick patch.", 44, "Kalam", 400, INK, "middle")
    out += T(540, 1185, "Swipe for the years after.", 44, "Kalam", 700, INK, "middle")
    return out + '<rect width="1080" height="1350" fill="url(#light)"/>' + foot(1)


def mid(n):
    out = wall() + crack(60, 700, 8, 9) + crack(700, 620, 15, 9)
    for i in range(min(n, 5)):
        out += patch(i)
    if n == 6:
        fills = [(540, 250, 420, 130, "#cabaa0"), (90, 640, 240, 300, "#c6bfb1"), (1000, 660, 250, 330, "#d6c3a6"), (540, 1150, 520, 160, "#c2b7a3"),
                 (120, 1140, 300, 200, "#e0d3bd"), (970, 1150, 290, 190, "#c9bba3"), (100, 180, 280, 190, "#d8ceba"), (990, 180, 270, 200, "#cdbfa6")]
        out = wall()
        for k, (x, y, w, h, c) in enumerate(fills):
            out += blob(x, y, w, h, c, 60 + k)
        for i in range(5):
            out += patch(i)
        out += blob(555, 806, 470, 180, "#ece2cf", 77) + tag(552, 810, "August 2025", ["patch for the patch"], 2, 420)
        out += f'<g filter="url(#drop)">{G(540, 152, "<rect x=\'-430\' y=\'-104\' width=\'860\' height=\'196\' fill=\'#fbf6e6\'/>", -1)}</g>' + tape(130, 66, -38) + tape(950, 66, 38)
    out += scrawl(LINES[n], 128 if len(LINES[n]) == 1 else 124)
    return out + '<rect width="1080" height="1350" fill="url(#light)"/>' + foot(n)


def reveal():
    out = wall()
    for i in range(1, 5):
        out += patch(i)
    hole = ("M215 505 L320 470 L385 500 L455 462 L545 490 L615 466 L700 498 L800 478 L862 545 L835 625 L905 690 L850 750 L878 845 "
            "L780 868 L712 842 L630 884 L545 852 L455 882 L380 846 L278 866 L245 776 L178 715 L238 645 L188 578 Z")
    cloud = lambda x, y, s: G(x, y, f'<g transform="scale({s})" fill="#fff"><ellipse cx="0" cy="0" rx="90" ry="34"/><circle cx="-25" cy="-20" r="38"/><circle cx="30" cy="-28" r="48"/></g>')
    birds = '<path d="M620 570 q18 -20 36 0 q18 -20 36 0 M725 625 q12 -15 25 0 q12 -15 25 0 M560 640 q9 -11 18 0 q9 -11 18 0" fill="none" stroke="#17324f" stroke-width="6" stroke-linecap="round"/>'
    out += (f'<clipPath id="h"><path d="{hole}"/></clipPath><g clip-path="url(#h)"><rect x="150" y="440" width="780" height="460" fill="url(#sky)"/>'
            f'{cloud(350, 610, 1.1)}{cloud(330, 830, 0.9)}{cloud(800, 700, 0.8)}{birds}'
            f'<path d="{hole}" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="44" transform="translate(9 14)"/></g>'
            f'<path d="{hole}" fill="none" stroke="#f5efe2" stroke-width="13" stroke-linejoin="round"/>'
            f'<path d="{hole}" fill="none" stroke="#3b2d1c" stroke-width="4" stroke-linejoin="round" transform="translate(3 4)"/>')
    # the first patch, peeled off and hanging from the edge
    # rotated tag lines share one rotate(0) group so the lint skips their bounding boxes
    out += G(600, 762, blob(0, 0, 420, 215, "#d9cbb0", 30) + tag(0, 4, "12 March 2023", ["temporary, 2 din"], 0, 360), 14)
    out += scrawl(["There was never a wall."], 135, 72)
    out += f'<g filter="url(#drop)">{G(540, 1176, "<rect x=\'-470\' y=\'-58\' width=\'940\' height=\'122\' fill=\'#fbf6e6\'/>", -0.8)}</g>' + tape(100, 1122, -35) + tape(980, 1122, 35)
    out += T(540, 1170, "When a patch is holding up a patch,", 40, "Kalam", 700, INK, "middle")
    out += T(540, 1220, "it is time to price a rebuild.", 40, "Kalam", 700, "#b3261e", "middle")
    return out + '<rect width="1080" height="1350" fill="url(#light)"/>' + foot(7)


PAGES = [cover(), mid(2), mid(3), mid(4), mid(5), mid(6), reveal()]


# ---------------------------------------------------------------- render
LINT = """() => {
  const out = [], S = document.querySelector('svg#slide').getBoundingClientRect(), b = [];
  for (const t of document.querySelectorAll('svg#slide text')) {
    const fs = parseFloat(t.getAttribute('font-size')), r = t.getBoundingClientRect(), s = t.textContent.slice(0, 28);
    if (fs < 28) out.push('small ' + fs + ' ' + s);
    if (r.left < 30 || r.right > S.width - 30 || r.top < 20 || r.bottom > S.height - 20) out.push('edge: ' + s);
    b.push({r, s, fs, p: t.parentElement});
  }
  for (let i = 0; i < b.length; i++) for (let j = i + 1; j < b.length; j++) {
    const a = b[i].r, c = b[j].r;
    if (b[i].p === b[j].p && b[i].p.getAttribute('transform')?.includes('rotate(0)')) continue;  // lines of one tag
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
