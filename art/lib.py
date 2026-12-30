"""Shared SVG drawing helpers for THE NICER ONE (flat 2D vector cartoon)."""
import html
import os
import subprocess

W, H = 1080, 1920
OUTLINE = "#0C0E14"
SW = 6

# Palette
NIGHT0 = "#0F1119"
NIGHT1 = "#181A22"
NIGHT2 = "#1E2230"
NIGHT3 = "#2B2F39"
TEAL = "#437374"
TEAL_L = "#618E8D"
PHONE = "#CFE3F2"
AMBER = "#E9A54B"
AMBER_L = "#F6D08A"
CREAM = "#F6EAD5"
YELLOW = "#F3BA2A"
RED = "#B5332E"
ALERT = "#EE594C"
ORANGE = "#E27329"
BLUE = "#4463C0"


def esc(s):
    return html.escape(str(s), quote=True)


def _fmt(v):
    if isinstance(v, float):
        t = f"{v:.3f}".rstrip("0").rstrip(".")
        return t if t not in ("-0", "") else "0"
    return str(v)


def _style(**kw):
    out = []
    for k, v in kw.items():
        if v is None:
            continue
        if k.endswith("_"):
            k = k[:-1]
        k = k.replace("_", "-")
        out.append(f'{k}="{esc(_fmt(v))}"')
    return (" " + " ".join(out)) if out else ""


def tag(name, content=None, **kw):
    a = _style(**kw)
    if content is None:
        return f"<{name}{a}/>"
    return f"<{name}{a}>{content}</{name}>"


def g(content, id=None, transform=None, **kw):
    if not isinstance(content, str):
        content = "".join(content)
    return tag("g", content, id=id, transform=transform, **kw)


def path(d, fill="none", stroke=OUTLINE, sw=SW, **kw):
    return tag("path", d=d, fill=fill, stroke=stroke, stroke_width=sw, stroke_linejoin="round", **kw)


def rect(x, y, w, h, fill, rx=None, stroke=OUTLINE, sw=SW, **kw):
    return tag("rect", x=x, y=y, width=w, height=h, rx=rx, fill=fill, stroke=stroke, stroke_width=sw, **kw)


def circle(cx, cy, r, fill, stroke=OUTLINE, sw=SW, **kw):
    return tag("circle", cx=cx, cy=cy, r=r, fill=fill, stroke=stroke, stroke_width=sw, **kw)


def ellipse(cx, cy, rx, ry, fill, stroke=OUTLINE, sw=SW, **kw):
    return tag("ellipse", cx=cx, cy=cy, rx=rx, ry=ry, fill=fill, stroke=stroke, stroke_width=sw, **kw)


def line(x1, y1, x2, y2, stroke=OUTLINE, sw=SW, cap="round", **kw):
    return tag("line", x1=x1, y1=y1, x2=x2, y2=y2, stroke=stroke, stroke_width=sw, stroke_linecap=cap, **kw)


def polygon(points, fill="none", stroke=OUTLINE, sw=SW, **kw):
    pts = " ".join(f"{_fmt(float(px))},{_fmt(float(py))}" for px, py in points)
    return tag("polygon", points=pts, fill=fill, stroke=stroke, stroke_width=sw, stroke_linejoin="round", **kw)


def polyline(points, stroke=OUTLINE, sw=SW, **kw):
    pts = " ".join(f"{_fmt(float(px))},{_fmt(float(py))}" for px, py in points)
    return tag("polyline", points=pts, fill="none", stroke=stroke, stroke_width=sw,
               stroke_linecap="round", stroke_linejoin="round", **kw)


def text(x, y, s, size=40, fill=CREAM, font="Inter", weight=None, anchor="middle",
         stroke=None, sw=None, ls=None, **kw):
    return tag("text", esc(s), x=x, y=y, fill=fill, font_family=font, font_size=size,
               font_weight=weight, text_anchor=anchor, letter_spacing=ls,
               stroke=stroke, stroke_width=sw,
               paint_order=("stroke" if stroke else None), **kw)


def lg(id, stops, x1=0, y1=0, x2=0, y2=1, units="objectBoundingBox", extra=""):
    s = ""
    for st in stops:
        o, c = st[0], st[1]
        a = st[2] if len(st) > 2 else None
        s += f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a is not None else "") + '/>'
    return (f'<linearGradient id="{id}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'gradientUnits="{units}" {extra}>{s}</linearGradient>')


def rg(id, stops, cx=0.5, cy=0.5, r=0.5, fx=None, fy=None, units="objectBoundingBox", extra=""):
    s = ""
    for st in stops:
        o, c = st[0], st[1]
        a = st[2] if len(st) > 2 else None
        s += f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a is not None else "") + '/>'
    f = ""
    if fx is not None:
        f += f' fx="{fx}"'
    if fy is not None:
        f += f' fy="{fy}"'
    return (f'<radialGradient id="{id}" cx="{cx}" cy="{cy}" r="{r}"{f} '
            f'gradientUnits="{units}" {extra}>{s}</radialGradient>')


def svg_doc(content, w=W, h=H, viewbox=None):
    vb = viewbox or f"0 0 {w} {h}"
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="{vb}">\n{content}\n</svg>\n')


def write_svg(svg_path, content, w=W, h=H, viewbox=None):
    os.makedirs(os.path.dirname(os.path.abspath(svg_path)), exist_ok=True)
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_doc(content, w, h, viewbox))


def render_svg(svg_path, png_path, width=None, height=None):
    os.makedirs(os.path.dirname(os.path.abspath(png_path)), exist_ok=True)
    cmd = ["rsvg-convert", svg_path, "-o", png_path]
    if width:
        cmd += ["-w", str(width)]
    if height:
        cmd += ["-h", str(height)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"rsvg-convert failed for {svg_path}: {r.stderr}")
    return png_path
