"""W3-N8 "Pinku on leave": org chart poster. Pinku face and palette redrawn from design-system/templates/remotion/src/scenes/Pinku.tsx. Made up. python build.py"""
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

FONTS = "https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700;800&display=block"
FACES = ['800 80px "Inter Tight"', '600 30px "Inter Tight"']
INK = "#17120f"
P = {"wall": "#f4a62a", "floor": "#b5542d", "cream": "#fff3df", "teal": "#1f8a83", "pink": "#e8607a", "blue": "#3e5c9a"}
L = f'stroke="{INK}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"'


def pinku():
    """Pinku, 500 x 640 box, head centre (250, 210). Same paths as Pinku.tsx."""
    buttons = "".join(f'<circle cx="268" cy="{y}" r="9" fill="{INK}"/>' for y in (400, 450, 500))
    return (f'<path d="M70 640c0-170 70-290 180-290s180 120 180 290z" fill="{P["teal"]}" {L}/><path d="M250 352v180" fill="none" {L}/>{buttons}'
            f'<ellipse cx="104" cy="228" rx="30" ry="44" fill="#c9805a" {L}/><ellipse cx="396" cy="228" rx="30" ry="44" fill="#c9805a" {L}/>'
            f'<rect x="112" y="70" width="276" height="300" rx="126" fill="#d8906a" {L}/>'
            f'<path d="M112 190c-14-112 66-168 138-168s160 40 138 168c-30-58-66-76-138-76s-112 18-138 76z" fill="{INK}"/>'
            f'<rect x="146" y="176" width="84" height="64" rx="26" fill="{P["cream"]}" {L}/><rect x="270" y="176" width="84" height="64" rx="26" fill="{P["cream"]}" {L}/>'
            f'<path d="M230 200h40" {L}/><circle cx="190" cy="210" r="11" fill="{INK}"/><circle cx="310" cy="210" r="11" fill="{INK}"/>'
            f'<path d="M250 232q-16 34 8 40" fill="none" {L}/>'
            f'<path d="M250 292c-28-26-80-20-106 16 36 8 74 8 106-4 32 12 70 12 106 4-26-36-78-42-106-16z" fill="{INK}"/>'
            f'<path d="M214 326q36 30 72 0" fill="none" {L}/>')


BOXES = [("Billing", "the rate"), ("Stock", "his count"), ("Delivery", "the address"),
         ("Accounts", "who paid"), ("Shop Wi-Fi", "the password"), ("Owner", "the keys")]


def poster():
    o = [f'<rect width="1080" height="1350" fill="{P["wall"]}"/>', f'<rect y="1248" width="1080" height="102" fill="{P["floor"]}" {L}/>']
    o.append(G(540, 92, f'<rect x="-430" y="-58" width="860" height="112" fill="{INK}"/>' + T(0, 20, "The shop org chart", 74, weight=800, color=P["cream"], anchor="middle", extra='letter-spacing="-2"'), -1))
    ys = [690, 862, 1034]
    # every line runs to Pinku
    for i in range(6):
        row, right = i % 3, i >= 3
        y = ys[row] + 68
        gx = 480 + row * 24
        if right:
            gx = 1080 - gx
        o.append(f'<path d="M{624 if right else 456} {y} H{gx} V612" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
                 f'<path d="M{gx-12} 632 L{gx} 608 L{gx+12} 632 Z" fill="{INK}" {L.replace("8", "4")}/>')
    for i, (role, wait) in enumerate(BOXES):
        row, right = i % 3, i >= 3
        x, y = (624 if right else 32), ys[row]
        o.append(f'<rect x="{x}" y="{y}" width="424" height="140" rx="22" fill="#c9c4bb" {L}/>'
                 + T(x + 26, y + 56, role, 46, weight=800, color="#4d4a46")
                 + T(x + 22, y + 108, f"waiting for {wait}", 33, weight=700, color="#4d4a46"))
    # the one box that matters
    o.append(f'<rect x="230" y="178" width="620" height="430" rx="34" fill="{P["cream"]}" {L}/>')
    o.append(f'<clipPath id="c"><path d="M234 522V212q0-30 30-30H816q30 0 30 30V522Z"/></clipPath><g clip-path="url(#c)">'
             f'<rect x="234" y="182" width="612" height="340" fill="{P["pink"]}"/>' + G(540 - 250 * .62, 188, pinku(), 0).replace('rotate(0)', 'rotate(0) scale(.62)') + '</g>')
    o.append(f'<path d="M230 522h620" {L}/>' + T(540, 580, "Pinku bhaiya (made up)", 46, weight=800, color=INK, anchor="middle"))
    red = "#b9231c"
    o.append(G(810, 430, f'<rect x="-226" y="-76" width="452" height="152" rx="18" fill="{P["cream"]}" fill-opacity=".92" stroke="{red}" stroke-width="12"/>'
                         f'<rect x="-208" y="-58" width="416" height="116" rx="10" fill="none" stroke="{red}" stroke-width="4"/>'
                         + T(0, 20, "ON LEAVE TODAY", 48, weight=800, color=red, anchor="middle"), -13))
    o.append(T(540, 1222, "Nothing is broken. Everybody is waiting.", 40, weight=800, color=INK, anchor="middle"))
    o.append(brand(56, 1272, P["cream"], INK))
    o.append(T(1024, 1309, "A made-up shop", 30, weight=600, color=P["cream"], anchor="end"))
    return "".join(o)


PAGES = [poster()]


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
