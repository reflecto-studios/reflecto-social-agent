"""W3-N1 "The return trip": a board-game document carousel, own art direction (not the engine).

Run from anywhere:  python build.py
Writes page-NN.html, page-NN.png (1080 x 1350), carousel.pdf, contact-sheet.png, and prints a lint report.
All art is drawn here in SVG. The store is made up.
"""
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

INK, CREAM, PAPER = "#33200f", "#f6e7c4", "#fff8e6"
RED, MUSTARD, TEAL, BRICK, GREEN, BLUE = "#c8432f", "#eba92c", "#1f6f6a", "#8f2f22", "#5d7a35", "#2e5573"
CARD_BOX, CARD_BOX_D, CARD_BOX_L, TAPE = "#c98d4b", "#a86f35", "#e0a966", "#f0d9a6"
LIME = "#d7ff3a"

# number: (cause, short cause for the board, check, short check for the rule card, tile colour, icon)
SQ = {
    1: ("Wrong phone number", "Wrong<br>phone<br>number",
        "Send a one-time code at checkout. No code entered, no order.",
        "One-time code at checkout", RED, "phone"),
    2: ("Address incomplete", "Address<br>half<br>written",
        "Make house number, landmark and pincode compulsory fields.",
        "House, landmark, pincode: compulsory", MUSTARD, "pin"),
    3: ("Wrong size", "Wrong<br>size",
        "Put a size chart in centimetres right beside the size buttons.",
        "Size chart in cm beside the buttons", TEAL, "shirt"),
    4: ("Never confirmed the order", "Never<br>said yes<br>to it",
        "Send a message asking for a yes. No reply? Call before packing.",
        "A yes before it is packed", BLUE, "chat"),
    5: ("Changed their mind", "Changed<br>their<br>mind",
        "Let them cancel with one reply before it ships. A no today costs less.",
        "One-reply cancel before it ships", RED, "uturn"),
    6: ("It took too long", "Took<br>too<br>long",
        "Show the delivery date before they order. Message them if it slips.",
        "Show the date, message if it slips", MUSTARD, "calendar"),
    7: ("Nobody home, no answer", "Nobody<br>at the<br>door",
        "Message on delivery morning and let them pick another day.",
        "Delivery-morning message, new day option", TEAL, "door"),
    8: ("No cash ready", "No<br>cash<br>ready",
        "Put the exact amount in that message, with a pay-online link.",
        "Exact amount and a pay-online link", GREEN, "wallet"),
    9: ("The box arrived crushed", "Box<br>came<br>crushed",
        "Drop-test a packed box from table height before picking packaging.",
        "Drop-test the packing", BRICK, "crush"),
}


def text_on(col):
    return INK if col in (MUSTARD,) else PAPER


# ---------------------------------------------------------------- drawings
def svg(w, h, body, style=""):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="{style}">{body}</svg>'


def at(x, y, w, h, body, z=1, rot=0, extra=""):
    r = f"transform:rotate({rot}deg);" if rot else ""
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};{r}{extra}">{body}</div>'


def parcel(s=1.0, face="tired", shadow=True):
    """The game piece: an isometric cardboard parcel on a red pawn base. Native size 200 x 210."""
    eyes = {
        "tired": f'<path d="M36 112 q9 7 18 0 M68 128 q9 7 18 0" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
                 f'<path d="M50 143 q10 -4 20 6" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>',
        "awake": f'<circle cx="45" cy="112" r="6" fill="{INK}"/><circle cx="77" cy="128" r="6" fill="{INK}"/>'
                 f'<path d="M50 138 q10 14 22 8" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>',
    }[face]
    sh = '<ellipse cx="100" cy="188" rx="84" ry="18" fill="#000" opacity=".2"/>' if shadow else ""
    body = f'''{sh}
    <ellipse cx="100" cy="184" rx="66" ry="17" fill="{BRICK}"/><ellipse cx="100" cy="177" rx="66" ry="17" fill="{RED}"/>
    <g stroke="{INK}" stroke-width="5" stroke-linejoin="round">
      <path d="M22 62 L100 100 L100 184 L22 146 Z" fill="{CARD_BOX}"/>
      <path d="M100 100 L178 62 L178 146 L100 184 Z" fill="{CARD_BOX_D}"/>
      <path d="M22 62 L100 24 L178 62 L100 100 Z" fill="{CARD_BOX_L}"/>
    </g>
    <path d="M51 48 L129 86 L129 116 L117 111 L107 122 L107 96 L43 52 Z" fill="{TAPE}" opacity=".95"/>
    <g transform="translate(118 122) skewY(-26)"><rect width="44" height="30" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>
      <path d="M7 9 h28 M7 17 h20" stroke="{INK}" stroke-width="3"/></g>
    {eyes}'''
    return f'<svg width="{200*s:.0f}" height="{210*s:.0f}" viewBox="0 0 200 210">{body}</svg>'


PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
        5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


def die(n, size=110):
    pips = "".join(f'<circle cx="{60+x*25}" cy="{60+y*25}" r="9.5" fill="{INK}"/>' for x, y in PIPS[n])
    body = (f'<rect x="12" y="16" width="100" height="100" rx="22" fill="#000" opacity=".22"/>'
            f'<rect x="8" y="8" width="104" height="104" rx="22" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>{pips}')
    return f'<svg width="{size}" height="{size}" viewBox="0 0 124 124">{body}</svg>'


def icon(name, size=150):
    """Small drawn scene per cause, 160 x 160."""
    s = f'stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
    cross = lambda x, y: (f'<circle cx="{x}" cy="{y}" r="27" fill="{RED}" {s}/>'
                          f'<path d="M{x-10} {y-10} l20 20 M{x+10} {y-10} l-20 20" stroke="{PAPER}" stroke-width="8" stroke-linecap="round"/>')
    b = {
        "phone": f'<rect x="38" y="10" width="78" height="140" rx="16" fill="{PAPER}" {s}/><path d="M64 24 h26" {s}/>'
                 + "".join(f'<circle cx="{57+i*20}" cy="{52+j*23}" r="6" fill="{INK}"/>' for i in range(3) for j in range(3))
                 + cross(118, 122),
        "pin": f'<path d="M20 76 L70 36 L120 76 V146 H20 Z" fill="{PAPER}" {s}/><rect x="54" y="100" width="32" height="46" fill="{CARD_BOX}" {s}/>'
               f'<path d="M116 12 c-20 0 -33 15 -33 32 c0 22 33 50 33 50 s33 -28 33 -50 c0 -17 -13 -32 -33 -32 z" fill="{RED}" {s}/>'
               f'<path d="M106 35 q2 -11 13 -10 q11 2 7 12 q-3 6 -9 9 v6" stroke="{PAPER}" stroke-width="7" fill="none" stroke-linecap="round"/>'
               f'<circle cx="117" cy="63" r="4.5" fill="{PAPER}"/>',
        "shirt": f'<path d="M50 20 L20 38 L8 74 L36 86 L40 74 V144 H120 V74 L124 86 L152 74 L140 38 L110 20 Q96 40 80 40 Q64 40 50 20 Z" fill="{PAPER}" {s}/>'
                 f'<path d="M55 108 h50 M55 108 l11 -10 M55 108 l11 10 M105 108 l-11 -10 M105 108 l-11 10" {s} fill="none"/>',
        "chat": f'<path d="M14 24 h112 a12 12 0 0 1 12 12 v60 a12 12 0 0 1 -12 12 H62 L30 138 L36 108 H14 a10 10 0 0 1 -10 -10 V34 a10 10 0 0 1 10 -10 z" fill="{PAPER}" {s}/>'
                f'<path d="M26 50 h86 M26 72 h56" {s}/>'
                f'<circle cx="126" cy="118" r="30" fill="{MUSTARD}" {s}/><path d="M117 110 q1 -11 11 -10 q10 2 6 11 q-3 5 -8 7 v5" {s} fill="none"/><circle cx="126" cy="135" r="3.5" fill="{INK}"/>',
        "uturn": f'<path d="M36 146 V70 a44 44 0 0 1 88 0 V104" fill="none" stroke="{INK}" stroke-width="34" stroke-linecap="round"/>'
                 f'<path d="M36 146 V70 a44 44 0 0 1 88 0 V104" fill="none" stroke="{PAPER}" stroke-width="22" stroke-linecap="round"/>'
                 f'<path d="M92 96 h64 l-32 46 z" fill="{PAPER}" {s}/>',
        "calendar": f'<rect x="12" y="28" width="132" height="118" rx="12" fill="{PAPER}" {s}/><path d="M12 62 h132" {s}/><path d="M42 14 v28 M114 14 v28" {s}/>'
                    + "".join(f'<path d="M{28+i*29} {77+j*23} l14 14 m0 -14 l-14 14" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'
                              for j in range(3) for i in range(4) if not (j == 2 and i > 1))
                    + f'<circle cx="122" cy="124" r="30" fill="{CARD_BOX_L}" {s}/><path d="M122 108 v17 l12 8" {s} fill="none"/>',
        "door": f'<rect x="34" y="10" width="88" height="136" fill="{CARD_BOX}" {s}/><rect x="49" y="26" width="58" height="44" {s} fill="none"/>'
                f'<rect x="49" y="86" width="58" height="46" {s} fill="none"/><circle cx="108" cy="78" r="6" fill="{INK}"/><path d="M14 148 h132" {s}/>'
                f'<g transform="rotate(8 80 58)"><rect x="44" y="42" width="72" height="32" rx="5" fill="{PAPER}" {s}/><path d="M57 52 l10 0 l-10 12 l10 0 M77 52 l10 0 l-10 12 l10 0 M97 52 l8 0 l-8 12 l8 0" stroke="{INK}" stroke-width="4" fill="none" stroke-linejoin="round"/></g>',
        "wallet": f'<rect x="10" y="44" width="134" height="100" rx="16" fill="{CARD_BOX}" {s}/><path d="M22 44 L112 18 L122 44" fill="{CARD_BOX_D}" {s}/>'
                  f'<rect x="92" y="76" width="62" height="40" rx="12" fill="{CARD_BOX_L}" {s}/><circle cx="112" cy="96" r="6" fill="{INK}"/>'
                  f'<path d="M34 92 q18 -16 30 0 q8 12 -8 12 q-16 0 -6 -12" {s} fill="none"/>'
                  f'<path d="M36 124 h34" {s} stroke-dasharray="2 12"/>',
        "crush": f'<path d="M18 58 L66 76 L80 66 L142 52 L134 104 L146 138 L84 152 L20 130 L32 96 Z" fill="{CARD_BOX}" {s}/>'
                 f'<path d="M18 58 L62 34 L76 46 L98 30 L142 52 L80 66 L66 76 Z" fill="{CARD_BOX_L}" {s}/>'
                 f'<path d="M80 66 L72 98 L88 108 L84 152 M44 88 l14 16 l-12 8 M118 84 l-12 18 l16 12" {s} fill="none"/>'
                 f'<path d="M22 14 l10 20 M80 6 v16 M140 14 l-12 20" {s}/>',
        "pencil": f'<g transform="rotate(40 80 80)"><rect x="60" y="6" width="40" height="112" fill="{MUSTARD}" {s}/><path d="M60 118 L80 154 L100 118 Z" fill="{TAPE}" {s}/>'
                  f'<path d="M72 140 L80 154 L88 140 Z" fill="{INK}"/><rect x="60" y="6" width="40" height="22" fill="{RED}" {s}/></g>',
    }[name]
    return f'<svg width="{size}" height="{size}" viewBox="0 0 160 160">{b}</svg>'


def store(s=1.0):
    """The made-up shop: awning and door. 200 x 170."""
    st = f'stroke="{INK}" stroke-width="5" stroke-linejoin="round"'
    stripes = "".join(f'<path d="M{20+i*32} 36 h32 v30 q-16 18 -32 0 z" fill="{RED if i%2==0 else PAPER}" {st}/>' for i in range(5))
    body = (f'<rect x="28" y="62" width="144" height="100" fill="{CREAM}" {st}/><rect x="112" y="96" width="42" height="66" fill="{TEAL}" {st}/>'
            f'<rect x="44" y="96" width="52" height="38" fill="{PAPER}" {st}/><rect x="34" y="12" width="132" height="24" rx="6" fill="{MUSTARD}" {st}/>{stripes}')
    return f'<svg width="{200*s:.0f}" height="{170*s:.0f}" viewBox="0 0 200 170">{body}</svg>'


def wood():
    rnd = random.Random(7)
    lines = []
    for i in range(70):
        y = rnd.uniform(0, H)
        a = rnd.uniform(6, 22)
        lines.append(f'<path d="M-20 {y:.0f} C 300 {y-a:.0f}, 700 {y+a:.0f}, 1100 {y+rnd.uniform(-10,10):.0f}" stroke="{rnd.choice(["#4a2a17","#7a4a2a","#3f2312"])}" '
                     f'stroke-width="{rnd.uniform(1.5,6):.1f}" opacity="{rnd.uniform(.25,.6):.2f}" fill="none"/>')
    return svg(W, H, f'<rect width="{W}" height="{H}" fill="#62391f"/>' + "".join(lines), "position:absolute;left:0;top:0")


def board():
    """The cream game board lying on the table, same on every page."""
    rnd = random.Random(11)
    specks = "".join(f'<circle cx="{rnd.uniform(36,1044):.0f}" cy="{rnd.uniform(36,1314):.0f}" r="{rnd.uniform(.8,2.2):.1f}" fill="{CARD_BOX_D}" opacity=".35"/>' for _ in range(900))
    return svg(W, H, f'<rect x="30" y="34" width="1036" height="1298" rx="30" fill="#000" opacity=".3"/>'
                     f'<rect x="22" y="22" width="1036" height="1298" rx="30" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>{specks}'
                     f'<rect x="40" y="40" width="1000" height="1262" rx="18" fill="none" stroke="{RED}" stroke-width="4"/>',
               "position:absolute;left:0;top:0")


def footer(n, total):
    mark = (ROOT / "design-system/engine/mark.svg").read_text(encoding="utf-8").replace("<svg ", '<svg width="34" height="33" ', 1)
    badge = f'<div style="width:52px;height:52px;border-radius:50%;background:{INK};display:flex;align-items:center;justify-content:center">{mark}</div>'
    right = f"{n} / {total}" + ("" if n == total else "  &#8594;")
    return (at(72, 1228, 520, 56, f'<div style="display:flex;gap:16px;align-items:center">{badge}<span class="t" style="font-weight:600;font-size:30px">Reflecto Studios</span></div>', 5)
            + at(708, 1236, 300, 40, f'<div class="m t" style="font-size:28px;text-align:right">{right}</div>', 5))


def text(x, y, w, inner, size, weight=600, color=INK, align="left", lh=1.2, mono=False, z=4, extra=""):
    cls = "t m" if mono else "t"
    return (f'<div class="{cls}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;font-weight:{weight};color:{color};'
            f'text-align:{align};line-height:{lh};z-index:{z};{extra}">{inner}</div>')


# ---------------------------------------------------------------- pages
def page_board():
    out = []
    out.append(text(72, 66, 936, "A MADE-UP STORE &#183; CASH ON DELIVERY", 32, 500, BRICK, "center", mono=True))
    out.append(text(48, 118, 984, "The Return Trip", 134, 800, INK, "center", 1.0, extra="letter-spacing:-0.045em;white-space:nowrap"))
    out.append(text(72, 270, 936, "Why does a parcel come back?", 52, 700, RED, "center", extra="letter-spacing:-0.02em"))

    cw, ch, gx, gy = 216, 244, 28, 36
    x0, y0 = 66, 372
    pos = []
    for row in range(3):
        cols = range(4) if row != 1 else range(3, -1, -1)
        for c in cols:
            pos.append((x0 + c * (cw + gx), y0 + row * (ch + gy)))
    # the winding track under the squares
    cx = [(x + cw / 2, y + ch / 2) for x, y in pos]
    d = (f"M{cx[0][0]} {cx[0][1]} H{cx[3][0]} C {cx[3][0]+104} {cx[3][1]}, {cx[4][0]+104} {cx[4][1]}, {cx[4][0]} {cx[4][1]} "
         f"H{cx[7][0]} C {cx[7][0]-104} {cx[7][1]}, {cx[8][0]-104} {cx[8][1]}, {cx[8][0]} {cx[8][1]} H{cx[11][0]}")
    out.append(svg(W, H, f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="88" stroke-linecap="round"/>'
                         f'<path d="{d}" fill="none" stroke="{CARD_BOX_L}" stroke-width="76" stroke-linecap="round"/>'
                         f'<path d="{d}" fill="none" stroke="{PAPER}" stroke-width="7" stroke-dasharray="4 20" stroke-linecap="round"/>',
                   "position:absolute;left:0;top:0;z-index:1"))

    def tile(i, col, inner, dashed=False):
        x, y = pos[i]
        border = f"5px dashed {INK}" if dashed else f"5px solid {INK}"
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{cw}px;height:{ch}px;box-sizing:border-box;background:{col};'
                   f'border:{border};border-radius:24px;box-shadow:0 9px 0 rgba(51,32,15,.35);z-index:2">{inner}</div>')

    def label(s, col, size=38):
        return (f'<div class="t" style="position:absolute;left:8px;right:8px;bottom:14px;height:130px;display:flex;align-items:center;justify-content:center;text-align:center;'
                f'font-size:{size}px;font-weight:800;line-height:1.04;color:{col};letter-spacing:-0.015em">{s}</div>')

    tile(0, PAPER, at(8, 16, 124, 106, store(0.62)) + label("START<br>order in", INK, 36))
    for n in range(1, 10):
        col = SQ[n][4]
        num = f'<div class="t" style="position:absolute;left:14px;top:8px;font-size:44px;font-weight:800;color:{text_on(col)}">{n}</div>'
        ic = at(78, 12, 92, 92, icon(SQ[n][5], 92))
        tile(n, col, num + ic + label(SQ[n][1], text_on(col)))
    q = ('<div class="t" style="position:absolute;left:14px;top:8px;font-size:44px;font-weight:800">10</div>'
         + at(82, 14, 90, 90, icon("pencil", 90)) + label("your<br>cause<br>here", INK))
    tile(10, PAPER, q, dashed=True)
    tile(11, INK, at(52, 6, 104, 109, parcel(0.52, "tired", False))
         + label("BACK<br>again.<br>No sale.", PAPER, 34))
    out.append(at(176, 340, 110, 116, parcel(0.55, "awake"), 6))
    # dice and a card on the table edge
    out.append(at(668, 1208, 84, 84, die(5, 84), 5, rot=-12))
    out.append(at(752, 1222, 70, 70, die(2, 70), 5, rot=14))
    return "".join(out)


def page_zoom(kicker, title, nums, hop):
    out = [text(78, 74, 900, kicker, 30, 500, BRICK, mono=True),
           text(74, 118, 800, title, 100, 800, INK, lh=1.0, extra="letter-spacing:-0.04em;white-space:nowrap")]
    ys = [282, 594, 906]
    # track running down behind the tiles
    d = "M206 320 C 320 380, 100 420, 206 520 S 320 720, 206 830 S 100 1010, 206 1080"
    out.append(svg(W, H, f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="66" stroke-linecap="round"/>'
                         f'<path d="{d}" fill="none" stroke="{CARD_BOX_L}" stroke-width="54" stroke-linecap="round"/>'
                         f'<path d="{d}" fill="none" stroke="{PAPER}" stroke-width="6" stroke-dasharray="4 18" stroke-linecap="round"/>',
                   "position:absolute;left:0;top:0;z-index:1"))
    for k, (n, y) in enumerate(zip(nums, ys)):
        cause, _, check, _, col, ic = SQ[n]
        tile = (f'<div class="t" style="position:absolute;left:18px;top:8px;font-size:62px;font-weight:800;color:{text_on(col)}">{n}</div>'
                + (at(28, 82, 148, 148, icon(ic, 148)) if k == hop else at(47, 76, 170, 170, icon(ic, 170))))
        out.append(f'<div style="position:absolute;left:74px;top:{y}px;width:264px;height:276px;box-sizing:border-box;background:{col};border:6px solid {INK};'
                   f'border-radius:30px;box-shadow:0 11px 0 rgba(51,32,15,.35);z-index:2">{tile}</div>')
        out.append(f'<div style="position:absolute;left:374px;top:{y}px;width:634px;height:276px;z-index:3;display:flex;flex-direction:column">'
                   f'<div class="t cause" style="height:100px;display:flex;align-items:center;font-size:{48 if len(cause)<27 else 46}px;font-weight:800;line-height:1.02;letter-spacing:-0.025em">{cause}</div>'
                   f'<div style="flex:1;background:{PAPER};border:4px solid {INK};border-radius:22px;box-shadow:8px 9px 0 rgba(51,32,15,.22);padding:14px 26px 0;position:relative">'
                   f'<div class="t m" style="font-size:28px;font-weight:500;color:{TEAL};letter-spacing:.1em">&#10003; THE CHECK</div>'
                   f'<div class="t" style="margin-top:6px;font-size:34px;font-weight:500;line-height:1.22">{check}</div></div></div>')
    # the parcel hopping onto one square
    out.append(at(232, ys[hop] + 158, 118, 124, parcel(0.59, "tired"), 6))
    out.append(at(850, 62, 100, 100, die(nums[-1] if nums[-1] <= 6 else nums[-1] - 6, 100), 5, rot=12))
    return "".join(out)


def page_rules():
    out = [text(78, 74, 900, "THE RULE CARD &#183; KEEP THIS ONE", 30, 500, BRICK, mono=True),
           text(74, 118, 940, "Nine checks", 100, 800, INK, lh=1.0, extra="letter-spacing:-0.04em")]
    out.append(f'<div style="position:absolute;left:74px;top:258px;width:932px;height:940px;box-sizing:border-box;background:{PAPER};border:6px solid {INK};border-radius:36px;'
               f'box-shadow:12px 14px 0 rgba(51,32,15,.28);z-index:1"></div>')
    y = 280
    heads = {1: "AT CHECKOUT", 4: "BEFORE AND AFTER IT SHIPS", 7: "AT THE DOOR"}
    for n in range(1, 10):
        if n in heads:
            out.append(text(114, y + 8, 800, heads[n], 28, 500, BRICK, mono=True, extra="letter-spacing:.1em"))
            y += 52
        col = SQ[n][4]
        out.append(f'<div class="t" style="position:absolute;left:112px;top:{y+6}px;width:62px;height:62px;border-radius:16px;background:{col};border:4px solid {INK};box-sizing:border-box;'
                   f'display:flex;align-items:center;justify-content:center;font-size:32px;font-weight:800;color:{text_on(col)};z-index:3">{n}</div>')
        out.append(text(200, y + 16, 790, SQ[n][3], 36, 600, extra="white-space:nowrap"))
        y += 83
    out.append(at(838, 70, 150, 158, parcel(0.75, "awake"), 6))
    return "".join(out)


def page_blank():
    out = [text(78, 74, 900, "SQUARE 10 OF 10", 30, 500, BRICK, mono=True),
           text(74, 118, 940, "This one is yours.", 100, 800, INK, lh=1.0, extra="letter-spacing:-0.04em")]
    out.append(f'<div style="position:absolute;left:110px;top:284px;width:860px;height:700px;box-sizing:border-box;background:{PAPER};border:9px dashed {INK};border-radius:56px;'
               f'box-shadow:0 16px 0 rgba(51,32,15,.25);z-index:1"></div>')
    out.append(text(160, 326, 300, "10", 120, 800, RED, lh=1.0))
    out.append(at(772, 322, 160, 160, icon("pencil", 160), 3))
    out.append(text(160, 484, 760, "your cause here", 92, 800, INK, "center", 1.0, extra="letter-spacing:-0.035em"))
    for i, lab in enumerate(["Cause", "The check that catches it"]):
        y = 650 + i * 150
        out.append(text(170, y, 700, lab.upper(), 30, 500, TEAL, mono=True, extra="letter-spacing:.1em"))
        out.append(at(170, y + 96, 740, 8, svg(740, 8, f'<path d="M0 4 H740" stroke="{INK}" stroke-width="5" stroke-dasharray="3 14" stroke-linecap="round"/>'), 3))
    out.append(text(110, 1040, 640, "Why do your parcels come back? Write it in the comments.", 44, 600, lh=1.2))
    out.append(at(800, 1006, 200, 210, parcel(1.0, "awake"), 6))
    return "".join(out)


def page_tag():
    out = [text(78, 76, 920, "PLAYER TWO", 30, 500, BRICK, mono=True),
           text(74, 128, 940, "Send this to the D2C friend who should play it.", 78, 800, INK, lh=1.02, extra="letter-spacing:-0.04em")]
    out.append(text(78, 362, 900, "Let them fill square 10, then compare checks.", 40, 500))
    # a fanned hand of cards
    def card(x, y, rot, col, head, ic, z):
        inner = (f'<div style="width:270px;height:368px;box-sizing:border-box;background:{PAPER};border:6px solid {INK};border-radius:28px;box-shadow:0 12px 0 rgba(51,32,15,.3);padding:14px">'
                 f'<div style="height:100%;box-sizing:border-box;background:{col};border-radius:16px;position:relative">'
                 f'<div style="position:absolute;left:36px;top:40px">{icon(ic, 150)}</div>'
                 f'<div class="t" style="position:absolute;left:8px;right:8px;bottom:38px;text-align:center;font-size:44px;font-weight:800;color:{text_on(col)}">{head}</div></div></div>')
        return at(x, y, 270, 368, inner, z, rot)

    out.append(card(150, 528, -13, TEAL, "Check 3", "shirt", 2))
    out.append(card(405, 494, 0, MUSTARD, "Check 6", "calendar", 3))
    out.append(card(660, 528, 13, RED, "Check 1", "phone", 4))
    out.append(svg(W, H, f'<path d="M760 1040 C 640 930, 450 1120, 300 1040" fill="none" stroke="{INK}" stroke-width="8" stroke-dasharray="4 22" stroke-linecap="round"/>'
                         f'<path d="M326 1026 L292 1037 L312 1067" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
                   "position:absolute;left:0;top:0;z-index:1"))
    out.append(at(82, 942, 220, 187, store(1.1), 3))
    out.append(at(764, 946, 190, 200, parcel(0.95, "awake"), 6))
    out.append(at(470, 946, 110, 110, die(6, 110), 5, rot=-10))
    out.append(text(72, 1136, 480, "Gulmohar Goods, a made-up store", 28, 500, INK))
    return "".join(out)


PAGES = [
    page_board(),
    page_zoom("SQUARES 1 TO 3", "At checkout", [1, 2, 3], 0),
    page_zoom("SQUARES 4 TO 6", "Then, the wait", [4, 5, 6], 1),
    page_zoom("SQUARES 7 TO 9", "At the door", [7, 8, 9], 2),
    page_rules(),
    page_blank(),
    page_tag(),
]

HEAD = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700;800&family=Geist+Mono:wght@400;500&display=block" rel="stylesheet">
<style>html,body{{margin:0;padding:0}} #slide{{position:relative;width:{W}px;height:{H}px;overflow:hidden}}
.t{{font-family:'Inter Tight';color:{INK};}} .t[style*="color"]{{}} .m{{font-family:'Geist Mono'}} svg{{display:block}}</style></head><body>'''

LINT = """() => {
  const out = [], S = document.querySelector('#slide').getBoundingClientRect();
  const boxes = [];
  const walker = document.createTreeWalker(document.querySelector('#slide'), NodeFilter.SHOW_TEXT);
  let n;
  while ((n = walker.nextNode())) {
    if (!n.textContent.trim()) continue;
    const el = n.parentElement, fs = parseFloat(getComputedStyle(el).fontSize);
    const r = document.createRange(); r.selectNodeContents(n);
    for (const b of r.getClientRects()) boxes.push({b, el, s: n.textContent.trim().slice(0, 30)});
    if (fs < 28) out.push('small ' + fs + ' ' + n.textContent.trim().slice(0, 30));
  }
  for (const {b, s} of boxes)
    if (b.left < S.left + 40 || b.right > S.right - 40 || b.top < S.top + 40 || b.bottom > S.bottom - 40) out.push('edge: ' + s);
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
    const a = boxes[i].b, c = boxes[j].b;
    if (boxes[i].el === boxes[j].el) continue;
    const x = Math.min(a.right, c.right) - Math.max(a.left, c.left), y = Math.min(a.bottom, c.bottom) - Math.max(a.top, c.top);
    if (x > 4 && y > a.height * 0.18) out.push('overlap: ' + boxes[i].s + ' / ' + boxes[j].s);
  }
  for (const el of document.querySelectorAll('.t'))
    if (el.scrollWidth > el.clientWidth + 2 && el.clientWidth) out.push('overflow-x: ' + el.textContent.slice(0, 30));
  for (const el of document.querySelectorAll('div'))
    if (el.style.flexDirection === 'column') for (const c of el.querySelectorAll('div'))
      if (c.scrollHeight > c.clientHeight + 2 && c.clientHeight) out.push('overflow-y: ' + c.textContent.slice(0, 30));
  for (const el of document.querySelectorAll('.cause'))
    if (el.scrollHeight > el.clientHeight || el.clientHeight < 1 || el.getClientRects()[0].height < 1) out.push('cause wraps: ' + el.textContent);
  for (const el of document.querySelectorAll('.cause')) { const r = document.createRange(); r.selectNodeContents(el);
    if (r.getBoundingClientRect().height > 80) out.push('cause on two lines: ' + el.textContent); }
  if (!document.fonts.check('800 40px "Inter Tight"') || !document.fonts.check('500 30px "Geist Mono"')) out.push('font not loaded');
  return out;
}"""


def main():
    files, bad = [], 0
    total = len(PAGES)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for i, body in enumerate(PAGES, 1):
            src = HERE / f"page-{i:02d}.html"
            src.write_text(HEAD + f'<div id="slide">{wood()}{board()}{body}{footer(i, total)}</div></body></html>', encoding="utf-8")
            page.goto(src.as_uri())
            page.wait_for_load_state("networkidle")
            page.evaluate("Promise.all(['800 100px \"Inter Tight\"','700 40px \"Inter Tight\"','600 40px \"Inter Tight\"','500 30px \"Inter Tight\"','500 30px \"Geist Mono\"'].map(f => document.fonts.load(f)))")
            page.evaluate("document.fonts.ready")
            issues = page.evaluate(LINT)
            png = HERE / f"page-{i:02d}.png"
            page.locator("#slide").screenshot(path=str(png))
            files.append(png)
            bad += bool(issues)
            print("OK " if not issues else "FIX", png.name, issues or "")
        browser.close()
    imgs = [Image.open(f).convert("RGB") for f in files]
    imgs[0].save(HERE / "carousel.pdf", save_all=True, append_images=imgs[1:], resolution=72, quality=95)
    cols = 4
    rows = math.ceil(len(imgs) / cols)
    tw, th = 360, 450
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * 12, rows * th + (rows + 1) * 12), (40, 40, 40))
    for k, im in enumerate(imgs):
        sheet.paste(im.resize((tw, th), Image.LANCZOS), (12 + (k % cols) * (tw + 12), 12 + (k // cols) * (th + 12)))
    sheet.save(HERE / "contact-sheet.png")
    print(len(files), "pages,", bad, "with issues")
    sys.exit(2 if bad else 0)


if __name__ == "__main__":
    main()
