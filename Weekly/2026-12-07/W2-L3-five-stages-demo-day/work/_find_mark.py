"""Shared helper: find the brand mark (design-system/engine/mark.svg) from anywhere inside the agent folder."""
from pathlib import Path


def mark_svg(start=None):
    for base in [Path(start or Path.cwd()).resolve(), Path(__file__).resolve().parent]:
        for d in [base, *base.parents]:
            p = d / "design-system" / "engine" / "mark.svg"
            if p.exists():
                return p.read_text(encoding="utf-8")
    raise SystemExit("mark.svg not found: run this inside the Reflecto_Social_Agent folder tree")


def inject(html, style='width:100%;height:auto;overflow:visible'):
    svg = mark_svg()
    return html.replace("<!--MARK_BIG-->", svg.replace("<svg ", f'<svg style="{style}" ', 1))
