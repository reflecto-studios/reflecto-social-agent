"""W3-N9 "The wrong file reached the client": office-desk carousel. Own SVG art; client, files and names are made up. python build.py"""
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

FONTS = "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=Gochi+Hand&family=Inter+Tight:wght@600&display=block"
FACES = ['700 60px "IBM Plex Sans"', '400 30px "IBM Plex Sans"', '400 40px "Gochi Hand"', '600 30px "Inter Tight"']
F, HW = "IBM Plex Sans", "Gochi Hand"
INK, BLUE, RED, GREEN = "#22282b", "#1f4f8b", "#b5382a", "#217a4b"
MANILA, MANILA_D = "#e9c682", "#d3ab63"

DEFS = """<defs>
<filter id="felt" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="2" seed="5"/>
<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.5 -0.15"/></filter>
<filter id="drop" x="-30%" y="-30%" width="170%" height="180%"><feDropShadow dx="8" dy="11" stdDeviation="9" flood-color="#06181a" flood-opacity=".42"/></filter>
<radialGradient id="lamp" cx=".2" cy=".05" r="1.2"><stop offset="0" stop-color="#fff2cf" stop-opacity=".2"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></radialGradient>
</defs>"""


def desk():
    stitch = '<rect x="26" y="26" width="1028" height="1208" rx="20" fill="none" stroke="#8fb3bd" stroke-width="3" stroke-dasharray="12 10" opacity=".45"/>'
    return (DEFS + '<rect width="1080" height="1350" fill="#31606c"/><rect width="1080" height="1350" filter="url(#felt)"/>' + stitch
            + '<circle cx="1000" cy="1180" r="92" fill="none" stroke="#5b3a1e" stroke-width="11" opacity=".28"/>'
            + '<circle cx="1008" cy="1188" r="92" fill="none" stroke="#5b3a1e" stroke-width="4" opacity=".2" stroke-dasharray="150 60"/>')


def paper(x, y, w, h, rot=0, fill="#fbfaf5", inner=""):
    return G(x + w / 2, y + h / 2, f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="4" fill="{fill}" filter="url(#drop)"/>{inner}', rot)


def sticky(cx, cy, lines, rot, fill="#ffe45e", w=330, size=44):
    h = 70 + len(lines) * (size + 8)
    body = (f'<path d="M{-w/2} {-h/2} H{w/2} V{h/2-26} L{w/2-30} {h/2} H{-w/2} Z" fill="{fill}" filter="url(#drop)"/>'
            f'<path d="M{w/2} {h/2-26} L{w/2-30} {h/2} V{h/2-26} Z" fill="#000" opacity=".16"/>'
            + "".join(T(0, -h / 2 + 35 + size * .8 + i * (size + 8), l, size, HW, 400, INK, "middle") for i, l in enumerate(lines)))
    return G(cx, cy, body, rot)


def clip(x, y, rot=0):
    return G(x, y, '<path d="M0 20 V-34 a15 15 0 0 1 30 0 V44 a23 23 0 0 1 -46 0 V-18" fill="none" stroke="#c9d2d6" stroke-width="7" stroke-linecap="round"/>', rot)


def foot(n):
    return brand(56, 1270, "#f3f1e8") + T(1024, 1309, f"{n} / 7" + ("" if n == 7 else "  →"), 30, F, 600, "#f3f1e8", "end")


def head(lines, sub=None):
    n = len(lines)
    inner = "".join(T(-440, -38 * n + 62 + i * 72 - (22 if sub else 4), l, 64, F, 700, INK) for i, l in enumerate(lines))
    h = 80 + 72 * n + (44 if sub else 0)
    if sub:
        inner += T(-440, h / 2 - 30, sub, 32, F, 400, "#4a5356")
    return paper(60, 62, 960, h, -.6, inner=inner) + clip(930, 76, 8)


# ---- the family tree
NODES = {  # key: (x, y, label, parent)
    "q": (540, 375, "quote", None),
    "v2": (290, 590, "quote_v2", "q"), "new": (790, 590, "quote_new", "q"),
    "fin": (155, 815, "final", "v2"), "f2": (420, 815, "final_v2", "v2"), "n1": (660, 815, "new (1)", "new"), "use": (915, 815, "FINAL_use_this", "new"),
    "f2n": (420, 1040, "final_v2_new", "f2"), "use2": (915, 1040, "use_this_2", "use"),
}
PATH = ["q", "v2", "f2", "f2n"]


def node(key, glow=False, dim=False):
    x, y, label, _ = NODES[key]
    w = len(label) * 16.6 + 30
    icon = (f'<path d="M-58 -84 H30 L58 -56 V66 H-58 Z" fill="{"#fff3a6" if glow else "#fbfaf5"}" filter="url(#drop)"/><path d="M30 -84 V-56 H58 Z" fill="#c9cfc8"/>'
            + f'<rect x="-42" y="-44" width="84" height="88" fill="none" stroke="{GREEN}" stroke-width="5"/>'
            + f'<rect x="-42" y="-44" width="84" height="22" fill="{GREEN}"/>'
            + "".join(f'<path d="M-42 {v} H42" stroke="{GREEN}" stroke-width="3"/>' for v in (0, 22)) + f'<path d="M-14 -22 V44 M14 -22 V44" stroke="{GREEN}" stroke-width="3"/>')
    lab = (f'<rect x="{-w/2}" y="76" width="{w}" height="46" rx="8" fill="{"#ffe45e" if glow else "#fbfaf5"}" filter="url(#drop)"/>'
           + T(0, 108, label, 29, F, 600, INK, "middle"))
    return f'<g transform="translate({x} {y})" opacity="{.34 if dim else 1}">{icon}{lab}</g>'


def link(key, glow=False, dim=False):
    x, y, _, parent = NODES[key]
    px, py = NODES[parent][:2]
    d = f"M{px} {py+120} V{py+132} H{x} V{y-86}"
    if glow:
        return f'<path d="{d}" fill="none" stroke="#ffe45e" stroke-width="30" opacity=".45"/><path d="{d}" fill="none" stroke="#ffe45e" stroke-width="12"/>'
    return f'<path d="{d}" fill="none" stroke="#e8efe9" stroke-width="6" opacity="{.25 if dim else .85}"/>'


def tree(keys, path=()):
    hi = set(path)
    out = "".join(link(k, k in hi, bool(hi) and k not in hi) for k in keys if NODES[k][3])
    return out + "".join(node(k, k in hi, bool(hi) and k not in hi) for k in keys)


def p1():
    o = [desk()]
    o.append(f'<path d="M60 120 V84 q0-22 22-22 H430 l40 58 Z" fill="{MANILA_D}" filter="url(#drop)"/>')
    o.append(paper(60, 118, 960, 1092, 0, MANILA))
    o.append(T(90, 104, "CLIENT FILE (made up)", 28, F, 600, INK))
    o.append(T(100, 230, "The wrong file", 100, F, 700, INK, extra='letter-spacing="-2"'))
    o.append(T(100, 340, "reached the client.", 100, F, 700, INK, extra='letter-spacing="-2"'))
    mail = (T(-370, -240, "From: the client", 32, F, 600, "#4a5356") + T(-370, -194, "Re: your quotation", 32, F, 400, "#4a5356")
            + '<path d="M-370 -162 H370" stroke="#c9ccc6" stroke-width="3"/>'
            + T(-370, -86, "Thank you for this.", 52, F, 500, INK)
            + T(-370, 6, "These are last", 76, F, 700, INK) + T(-370, 94, "month’s prices.", 76, F, 700, RED)
            + T(-370, 190, "Which one do we go by?", 52, F, 500, INK))
    o.append(paper(120, 420, 840, 590, 1.1, inner=mail))
    o.append(clip(900, 445, 10))
    o.append(sticky(790, 1090, ["which one did", "we send??"], -4, w=360, size=50))
    return "".join(o) + '<rect width="1080" height="1350" fill="url(#lamp)"/>' + foot(1)


def p2():
    o = [desk(), head(["It started as one file."], "A made-up team, one quotation.")]
    shift = f'<g transform="translate(0 40)">{tree(["q", "v2", "new"])}</g>'
    o.append(shift)
    o.append(sticky(290, 920, ["a copy,", "to be safe"], -4, w=320))
    o.append(sticky(790, 935, ["another copy,", "for a discount"], 3, "#ffb8c9", w=350))
    o.append(T(540, 1170, "Both were sensible on the day.", 40, F, 500, "#f3f1e8", "middle"))
    return "".join(o) + '<rect width="1080" height="1350" fill="url(#lamp)"/>' + foot(2)


def p3():
    o = [desk(), head(["Then it had children."]), tree(list(NODES))]
    o.append(sticky(175, 1060, ["9 files.", "1 quotation."], -5, w=270, size=46))
    o.append(sticky(668, 1070, ["which is", "newest?"], 4, "#ffb8c9", w=240, size=46))
    return "".join(o) + '<rect width="1080" height="1350" fill="url(#lamp)"/>' + foot(3)


def p4():
    o = [desk(), head(["One branch went out."]), tree(list(NODES), PATH)]
    o.append(sticky(170, 1052, ["this one", "went to", "the client"], -4, w=270, size=48))
    o.append('<path d="M318 1036 q20 -12 36 -4 m0 0 l-22 -14 m22 14 l-22 14" fill="none" stroke="#ffe45e" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(o) + '<rect width="1080" height="1350" fill="url(#lamp)"/>' + foot(4)


def p5():
    o = [desk(), head(["Nobody did", "anything strange."])]
    o.append(sticky(330, 445, ["Copied it,", "to be safe."], -5, w=470, size=58))
    o.append(sticky(740, 635, ["Sent it on chat for", "one quick change."], 4, "#ffb8c9", w=520, size=54))
    o.append(sticky(375, 845, ["Saved it again,", "on a laptop."], -2, "#bfe6f2", w=480, size=58))
    note = (T(0, -30, "Every copy was right on the day", 42, F, 500, INK, "middle")
            + T(0, 34, "it was made. Then the prices moved.", 42, F, 700, RED, "middle"))
    o.append(paper(100, 1015, 880, 180, .8, inner=note))
    return "".join(o) + '<rect width="1080" height="1350" fill="url(#lamp)"/>' + foot(5)


def p6():
    o = [desk(), head(["One source of truth."], "What it looks like on a normal Tuesday.")]
    o.append(f'<path d="M100 340 V312 q0-18 18-18 H410 l34 46 Z" fill="{MANILA_D}" filter="url(#drop)"/>')
    o.append(paper(100, 338, 880, 860, 0, MANILA))
    sheet = (T(0, -82, "Quotation", 56, F, 700, INK, "middle") + T(0, -30, "the current one", 34, F, 400, "#4a5356", "middle")
             + f'<rect x="-150" y="6" width="300" height="104" fill="none" stroke="{GREEN}" stroke-width="6"/><rect x="-150" y="6" width="300" height="28" fill="{GREEN}"/>'
             + f'<path d="M-150 60 H150 M-150 85 H150 M-50 34 V110 M50 34 V110" stroke="{GREEN}" stroke-width="3"/>')
    o.append(paper(330, 375, 420, 300, -1, inner=sheet))
    rows = [("One place", "Everyone opens it from there."), ("One owner", "One person changes the prices."),
            ("History, not copies", "Old versions live inside the file."), ("A dated PDF", "That is what the client gets.")]
    for i, (a, b) in enumerate(rows):
        inner = (f'<circle cx="-350" cy="0" r="27" fill="{GREEN}"/><path d="M-363 0 l9 10 l18 -20" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
                 + T(-296, -9, a, 38, F, 700, INK) + T(-296, 37, b, 32, F, 400, "#4a5356"))
        o.append(paper(140, 710 + i * 118, 800, 104, (-.5, .5)[i % 2], inner=inner))
    return "".join(o) + '<rect width="1080" height="1350" fill="url(#lamp)"/>' + foot(6)


def p7():
    o = [desk()]
    lines = "".join(f'<path d="M-440 {y} H440" stroke="#a9c3df" stroke-width="2"/>' for y in range(-300, 500, 60))
    margin = '<path d="M-352 -520 V520" stroke="#e58a80" stroke-width="3"/>'
    rings = "".join(f'<rect x="{-400+i*72}" y="-548" width="16" height="56" rx="8" fill="#c9d2d6"/>' for i in range(12))
    body = lines + margin + rings + T(-320, -415, "Before the next send", 66, F, 700, INK)
    items = [["Open it from the one place,", "not from a chat."], ["Read the date on the", "price list."],
             ["Make the PDF from that", "file, then send it."], ["Move old copies to Archive.", "Delete nothing."]]
    for i, two in enumerate(items):
        y = -300 + i * 180
        body += f'<rect x="-320" y="{y-6}" width="48" height="48" rx="6" fill="none" stroke="{INK}" stroke-width="5"/>'
        body += "".join(T(-244, y + 32 + k * 60, l, 44, F, 500, INK) for k, l in enumerate(two))
    body += T(0, 456, "Two people, two different files?", 46, HW, 400, BLUE, "middle") + T(0, 512, "Fix that first.", 46, HW, 400, RED, "middle")
    o.append(paper(70, 90, 940, 1120, -.5, inner=body))
    o.append(G(1010, 700, '<rect x="-16" y="-240" width="32" height="420" rx="14" fill="#c8432f" filter="url(#drop)"/><path d="M-16 180 L0 240 L16 180 Z" fill="#e8d5b0"/><rect x="-16" y="-240" width="32" height="60" rx="14" fill="#2b2f33"/>', 7))
    return "".join(o) + '<rect width="1080" height="1350" fill="url(#lamp)"/>' + foot(7)


PAGES = [p1(), p2(), p3(), p4(), p5(), p6(), p7()]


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
