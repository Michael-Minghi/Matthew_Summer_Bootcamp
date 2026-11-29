"""The drawing kit for the bootcamp's figures: small SVG primitives in one visual style.

The style follows the default skin of diagram-design (github.com/cathrynlavery/diagram-design,
Cathryn Lavery, MIT licence), the diagram tool Michael uses for his PhD plan:

- warm paper with a faint dot grid, near-black ink, one burnt-tangerine accent for the
  ONE focal element of a figure;
- serif titles and captions, sans names, small upper-case mono labels;
- right-angled connectors with rounded turns, everything on a 4 px grid;
- at most about 12 nodes (or 12 bars) per figure, a legend, and a title and description
  that screen readers can read.

The SVGs are written with the standard library only, so the Git hook and GitHub can
redraw them anywhere. Fonts fall back to the system's when Geist and Instrument Serif
aren't installed, so text widths are estimated generously (text_w).

Used by tools/planner.py (the plan's figures) and tools/draw_figures.py (the docs' figures).
"""

from __future__ import annotations

import html
import math
from typing import Iterable, List, Optional, Sequence, Tuple

# ---------------------------------------------------------------- the palette

PAPER, PAPER_2, WHITE = "#f5f5f5", "#ececec", "#ffffff"
INK, MUTED, SOFT, ACCENT = "#2d3142", "#4f5d75", "#5a6580", "#bf4520"

SANS = "'Geist', 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'Geist Mono', ui-monospace, 'SF Mono', Consolas, Menlo, monospace"
SERIF = "'Instrument Serif', Georgia, 'Times New Roman', serif"


def ink(alpha: float) -> str:
    return "rgba(45,49,66,{})".format(alpha)


def muted(alpha: float) -> str:
    return "rgba(79,93,117,{})".format(alpha)


def accent(alpha: float) -> str:
    return "rgba(191,69,32,{})".format(alpha)


# Box treatments: fill, stroke, stroke width, dash
TREATMENT = {
    "plain": (WHITE, INK, 1.0, None),          # an ordinary step
    "focal": (accent(0.08), ACCENT, 1.2, None),  # the one thing the figure is about
    "store": (ink(0.05), MUTED, 1.0, None),     # a place where things are kept
    "input": (muted(0.10), SOFT, 1.0, None),    # where something comes from
    "quiet": (WHITE, ink(0.25), 1.0, None),     # context
    "optional": (ink(0.02), ink(0.20), 1.0, "4,3"),
}

# ---------------------------------------------------------------- primitives


def num(value: float) -> str:
    value = round(float(value), 2)
    return str(int(value)) if value == int(value) else str(value)


def attrs(**pairs) -> str:
    out = []
    for key, value in pairs.items():
        if value is None:
            continue
        if isinstance(value, (int, float)):
            value = num(value)
        out.append('{}="{}"'.format(key.rstrip("_").replace("_", "-"), value))
    return " ".join(out)


def rect(x, y, w, h, fill="none", stroke=None, sw=None, rx=None, dash=None, title=None) -> str:
    body = "<rect {}/>".format(attrs(x=x, y=y, width=w, height=h, rx=rx, fill=fill, stroke=stroke,
                                     stroke_width=sw, stroke_dasharray=dash))
    if title:  # a hover tooltip when the SVG is opened on its own
        body = "<g><title>{}</title>{}</g>".format(html.escape(title), body)
    return body


def circle(cx, cy, r, fill, stroke=None, sw=None) -> str:
    return "<circle {}/>".format(attrs(cx=cx, cy=cy, r=r, fill=fill, stroke=stroke, stroke_width=sw))


def line(x1, y1, x2, y2, stroke, sw=1.0, dash=None, marker=None) -> str:
    return "<line {}/>".format(attrs(x1=x1, y1=y1, x2=x2, y2=y2, stroke=stroke, stroke_width=sw,
                                     stroke_dasharray=dash,
                                     marker_end="url(#{})".format(marker) if marker else None))


def text(x, y, content, size=12, fill=INK, font=SANS, weight=None, anchor=None, track=None,
         italic=False) -> str:
    return "<text {}>{}</text>".format(
        attrs(x=x, y=y, fill=fill, font_size=size, font_family=font, font_weight=weight,
              font_style="italic" if italic else None, text_anchor=anchor,
              letter_spacing="{}em".format(track) if track else None),
        html.escape(str(content), quote=False))


def text_w(content: str, size: float, mono: bool = False, track: float = 0.0) -> float:
    """A generous width estimate: 0.60 em a character in sans, 0.62 em in mono."""
    return len(str(content)) * size * ((0.62 if mono else 0.60) + track)


def grid4(value: float) -> float:
    return 4 * math.ceil(value / 4)


def eyebrow(x, y, content, fill=MUTED, size=8, anchor=None, track=0.18) -> str:
    """A small upper-case mono label: group names, column heads."""
    return text(x, y, str(content).upper(), size, fill, MONO, 500, anchor, track)


def tag(x, y, content, colour=MUTED, right_edge=False) -> str:
    """A small rectangular type tag (rx=2, not a pill); x is its left edge, or its right edge."""
    w = grid4(text_w(content, 7.5, True, 0.08) + 8)
    x = x - w if right_edge else x
    return rect(x, y, w, 12, "none", colour, 0.8, 2) + text(
        x + w / 2, y + 8.5, str(content).upper(), 7.5, colour, MONO, 500, "middle", 0.08)


def route(points: Sequence[Tuple[float, float]], r: float = 8) -> str:
    """An orthogonal polyline with rounded turns (radius r), as an SVG path."""
    def sign(v):
        return (v > 0) - (v < 0)

    d = ["M{},{}".format(num(points[0][0]), num(points[0][1]))]
    for i in range(1, len(points) - 1):
        (x0, y0), (x1, y1), (x2, y2) = points[i - 1], points[i], points[i + 1]
        len_in = abs(x1 - x0) + abs(y1 - y0)
        len_out = abs(x2 - x1) + abs(y2 - y1)
        rr = min(r, len_in / 2, len_out / 2)
        ax, ay = x1 - sign(x1 - x0) * rr, y1 - sign(y1 - y0) * rr
        bx, by = x1 + sign(x2 - x1) * rr, y1 + sign(y2 - y1) * rr
        d.append("L{},{}".format(num(ax), num(ay)))
        d.append("Q{},{} {},{}".format(num(x1), num(y1), num(bx), num(by)))
    d.append("L{},{}".format(num(points[-1][0]), num(points[-1][1])))
    return " ".join(d)


def connector(points, stroke=MUTED, sw=1.0, dash=None, marker="arrow") -> str:
    """A connector from points[0] to points[-1]: straight, or orthogonal with rounded turns."""
    if len(points) == 2:
        (x1, y1), (x2, y2) = points
        return line(x1, y1, x2, y2, stroke, sw, dash, marker)
    return "<path {}/>".format(attrs(d=route(points), fill="none", stroke=stroke, stroke_width=sw,
                                     stroke_dasharray=dash,
                                     marker_end="url(#{})".format(marker) if marker else None))


def arrow_label(cx, cy, content, fill=SOFT) -> str:
    """A small masked label sitting on a connector."""
    w = grid4(text_w(content, 8, True, 0.06) + 8)
    return rect(cx - w / 2, cy - 6, w, 12, PAPER, rx=2) + text(
        cx, cy + 3, str(content).upper(), 8, fill, MONO, None, "middle", 0.06)


def node(x, y, w, h, name, sub=None, kind="plain", tag_text=None, name_size=12) -> str:
    """A box: paper mask, styled box, an optional tag, a name and a mono sub-label."""
    fill, stroke, sw, dash = TREATMENT[kind]
    out = [rect(x, y, w, h, PAPER, rx=6), rect(x, y, w, h, fill, stroke, sw, 6, dash)]
    if tag_text:
        out.append(tag(x + 8, y + 6, tag_text, ACCENT if kind == "focal" else MUTED))
    top = y + (18 if tag_text else 0)
    block = name_size + (13 if sub else 0)
    name_y = top + (y + h - top - block) / 2 + name_size - 2
    out.append(text(x + w / 2, name_y, name, name_size, ACCENT if kind == "focal" else INK, SANS,
                    600, "middle"))
    if sub:
        out.append(text(x + w / 2, name_y + 14, sub, 9, MUTED, MONO, None, "middle"))
    return "\n".join(out)


def glyph(state: str, cx, cy, r=4.5, colour=INK) -> str:
    """Task state told apart by SHAPE, not colour: done ●, doing ◐, open ○."""
    if state == "done":
        return circle(cx, cy, r, colour)
    ring = circle(cx, cy, r, WHITE, colour, 1.1)
    if state == "doing":
        return ring + '<path d="M{0},{1} A{2},{2} 0 0 0 {0},{3} Z" fill="{4}"/>'.format(
            num(cx), num(cy - r), num(r), num(cy + r), colour)
    return ring


# ---------------------------------------------------------------- legend and page

SWATCHES = {
    "box": lambda x, cy, fill, stroke, dash=None: rect(x, cy - 6, 16, 12, fill, stroke, 1, 3, dash),
    "bar": lambda x, cy, fill, stroke: rect(x, cy - 5, 16, 10, fill, stroke, 1, 3),
    "line": lambda x, cy, stroke, dash=None, marker="arrow": line(x, cy, x + 16, cy, stroke, 1, dash,
                                                                  marker),
    "glyph": lambda x, cy, state, colour=INK: glyph(state, x + 8, cy, 4.5, colour),
    "band": lambda x, cy: rect(x, cy - 6, 16, 12, ink(0.05), None, None, 2),
}


def legend(y, x0, x1, items: Iterable, notes: Sequence[str] = ()) -> Tuple[str, float]:
    """The bottom strip: a hairline, LEGEND, swatch + label pairs, then italic notes."""
    out = [line(x0, y, x1, y, ink(0.10), 0.8), eyebrow(x0, y + 16, "Legend")]
    x, cy = x0, y + 36
    for swatch, label in items:
        width = 24 + text_w(label, 9) + 24
        if x + width > x1 and x > x0:
            x, cy = x0, cy + 22
        out.append(SWATCHES[swatch[0]](x, cy, *swatch[1:]))
        out.append(text(x + 24, cy + 3, label, 9, MUTED))
        x += width
    for note in notes:
        cy += 22
        out.append(text(x0, cy + 4, note, 13, MUTED, SERIF, italic=True))
    return "\n".join(out), cy + 20


DEFS = (
    '<marker id="arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">'
    '<polygon points="0 0, 8 3, 0 6" fill="{muted}"/></marker>\n'
    '<marker id="arrow-accent" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">'
    '<polygon points="0 0, 8 3, 0 6" fill="{accent}"/></marker>\n'
    '<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">'
    '<circle cx="1" cy="1" r="0.9" fill="{dot}"/></pattern>'
).format(muted=MUTED, accent=ACCENT, dot=ink(0.10))


def svg_document(slug: str, title: str, desc: str, width: float, height: float, body: str) -> str:
    """A complete, self-contained SVG with an accessible title and description."""
    return (
        '<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" '
        'role="img" aria-labelledby="{s}-title {s}-desc">\n'
        '<title id="{s}-title">{t}</title>\n<desc id="{s}-desc">{d}</desc>\n'
        '<defs>\n{defs}\n</defs>\n'
        '<rect width="100%" height="100%" rx="10" fill="{paper}"/>\n'
        '<rect width="100%" height="100%" rx="10" fill="url(#dots)" opacity="0.55"/>\n'
        '{body}\n</svg>\n'
    ).format(w=num(width), h=num(height), s=slug, t=html.escape(title), d=html.escape(desc),
             defs=DEFS, paper=PAPER, body=body)


def heading(x, y, title, kicker=None) -> List[str]:
    """A figure's own heading: an optional eyebrow, then the serif title."""
    out = []
    if kicker:
        out.append(eyebrow(x, y, kicker))
        y += 26
    out.append(text(x, y, title, 22, INK, SERIF))
    return out


def wrap(content: str, size: float, width: float, mono: bool = False) -> List[str]:
    """Split text into lines that fit `width` (by the generous estimate)."""
    words, lines, current = str(content).split(), [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if current and text_w(trial, size, mono) > width:
            lines.append(current)
            current = word
        else:
            current = trial
    if current:
        lines.append(current)
    return lines


def optional(value: Optional[str], default: str = "") -> str:
    return value if value else default
