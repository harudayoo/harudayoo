#!/usr/bin/env python3
"""Draws the tech stack and contact badges as local SVGs in assets/stack.

    pip install fonttools brotli && python3 scripts/stack.py

Run it by hand after editing BADGES. Text becomes outlines, so every badge is
a small file with no font and no outside service. Icons: Simple Icons (CC0).
"""
import html, json, pathlib, re

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
BADGES = json.loads((ROOT / "scripts/stack.json").read_text())  # [label, icon or null, icon colour]
OUT = ROOT / "assets/stack"

font = TTFont(ROOT / "scripts/fonts/hanken.woff2")
if "fvar" in font:
    font = instantiateVariableFont(font, {"wght": 600})
glyphs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm


def slug(label):
    return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")


def light(c):
    v = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]


def readable(c, ground="#06302f", ratio=4.5):
    """Brand colours meant for white paper are lightened until they show on the badge."""
    while (light(c) + .05) / (light(ground) + .05) < ratio:
        c = "#" + "".join(f"{min(255, v + max(4, (255 - v) // 12)):02x}" for v in bytes.fromhex(c[1:]))
    return c


def outline(text, x, y, size):
    k, d = size / upm, []
    for ch in text:
        g = glyphs[cmap[ord(ch)]]  # a KeyError here means the font lacks the character
        pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        d.append(pen.getCommands())
        x += g.width * k
    return "".join(d), x


def badge(label, icon, colour):
    h, x, mark = 30, 11, ""
    if icon:
        path = re.search(r' d="([^"]+)"', (ROOT / f"scripts/icons/{icon}.svg").read_text())[1]
        mark = f'<path transform="translate(10 7) scale(.6667)" fill="{readable(colour)}" d="{path}"/>'
        x = 33
    text, end = outline(label, x, 20, 14)
    w, name = round(end + 11), html.escape(label)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'aria-label="{name}"><title>{name}</title><rect width="{w}" height="{h}" fill="#06302f"/>'
            f'{mark}<path fill="#e6f4ee" d="{text}"/></svg>\n')


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for label, icon, colour in BADGES:
        (OUT / f"{slug(label)}.svg").write_text(badge(label, icon, colour), encoding="utf-8")
