"""THE NICER ONE — the hallway set at night (and its reusable pieces).

Narrow two-storey hallway: teal wallpaper, wainscoting, wooden floorboards,
a runner rug, the bedroom door with a brass handle (cool phone light under it),
the staircase going up on the right, and one warm amber hall lamp.
"""
from lib import *

BRASS = "#C89A45"
BRASS_HI = "#EBC56F"
BRASS_SH = "#8E6A2A"
DOOR_TEAL = "#3B6163"
DOOR_TEAL_SH = "#2E4F51"
WOOD = "#232733"
WOOD_D = "#181A22"
WOOD_L = "#2E3442"
WALL_T = "#437374"
WALL_M = "#2C4C4F"
WALL_B = "#1B3033"


def defs(uid="hall"):
    out = ""
    out += lg(f"{uid}-wall", [(0, WALL_T), (0.45, WALL_M), (1, WALL_B)], x1=0, y1=340, x2=0, y2=1310,
              units="userSpaceOnUse")
    out += lg(f"{uid}-floor", [(0, "#1C202B"), (0.5, "#252A36"), (1, "#2B2F39")], x1=0, y1=1340, x2=0, y2=1920,
              units="userSpaceOnUse")
    out += rg(f"{uid}-lamp", [(0, "#F6D08A", 0.95), (0.25, "#E9A54B", 0.55), (0.6, "#E9A54B", 0.18),
                              (1, "#E9A54B", 0)])
    out += rg(f"{uid}-lamp-core", [(0, "#F6D08A", 0.95), (0.5, "#E9A54B", 0.35), (1, "#E9A54B", 0)])
    out += lg(f"{uid}-door-spill", [(0, PHONE, 0.8), (0.5, PHONE, 0.3), (1, PHONE, 0)], x1=0, y1=0, x2=0, y2=1,
              units="objectBoundingBox")
    out += lg(f"{uid}-door-gap", [(0, "#EAF4FC"), (1, "#A9C9DF")], x1=0, y1=0, x2=1, y2=0)
    out += rg(f"{uid}-door-halo", [(0, PHONE, 0.35), (1, PHONE, 0)])
    return out


def floor_planks(x0, y0, x1, y1, uid="hall", vp=(540, 900)):
    """Perspective floorboards in the rect (x0,y0)-(x1,y1)."""
    out = rect(x0, y0, x1 - x0, y1 - y0, f"url(#{uid}-floor)", stroke=None, sw=None)
    cid = f"{uid}-floorclip"
    clip = f'<defs><clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/></clipPath></defs>'
    lines = []
    for bx in range(-1200, x1 + 1300, 132):
        # line from bottom point (bx, y1) to the vanishing point, clipped by the floor rect
        dx, dy = vp[0] - bx, vp[1] - y1
        t = (y0 - y1) / dy if dy else 0
        tx = bx + dx * t
        lines.append(f'<line x1="{bx}" y1="{y1}" x2="{tx:.1f}" y2="{y0}" stroke="#141821" stroke-width="4" opacity="0.85"/>')
    for yy in (y0 + 70, y0 + 190, y0 + 360):
        lines.append(f'<line x1="{x0}" y1="{yy}" x2="{x1}" y2="{yy}" stroke="#141821" stroke-width="3" opacity="0.6"/>')
    return out + clip + g("".join(lines), clip_path=f"url(#{cid})")


def runner_rug(uid="hall", top_y=1372, bot_y=1920, top_x=(436, 648), bot_x=(286, 772)):
    """Teal runner with cream pattern and a red border, in perspective."""
    def poly(tt, bb, inset=0.0, fill="none", stroke=None, sw=5, extra=""):
        lx = top_x[0] + (bot_x[0] - top_x[0]) * 0 + inset
        # inset in fraction of half width, growing with y
        pts = []
        for (y, xa, xb) in ((top_y, top_x[0] + inset, top_x[1] - inset), (bot_y, bot_x[0] + inset, bot_x[1] - inset)):
            pts += [(xa, y), (xb, y)]
        return polygon(pts, fill, stroke, sw, **({"opacity": 1} if extra == "" else {}))
    out = polygon([(top_x[0], top_y), (top_x[1], top_y), (bot_x[1], bot_y), (bot_x[0], bot_y)],
                  RED, OUTLINE, 6)
    # cream inner field
    def lerp_y(y, ya, yb):
        return ya + (yb - ya) * (y - top_y) / float(bot_y - top_y)
    def band(d, fill, stroke=OUTLINE, sw=5):
        # d = list of (y_frac, half_width_frac) -> symmetric trapezoid
        ptsL, ptsR = [], []
        for (yf, hwf) in d:
            y = top_y + (bot_y - top_y) * yf
            cx = (top_x[0] + top_x[1]) / 2 + ((bot_x[0] + bot_x[1]) / 2 - (top_x[0] + top_x[1]) / 2) * yf
            hw_top = (top_x[1] - top_x[0]) / 2
            hw_bot = (bot_x[1] - bot_x[0]) / 2
            hw = hw_top + (hw_bot - hw_top) * yf
            ptsL.append((cx - hw * hwf, y))
            ptsR.append((cx + hw * hwf, y))
        return polygon(ptsL + ptsR[::-1], fill, stroke, sw)
    out += band([(0.0, 0.80), (1.0, 0.78)], CREAM, None, 0)
    out += band([(0.02, 0.72), (0.98, 0.70)], TEAL, None, 0)
    # diamonds down the middle
    for k in range(5):
        yf = 0.12 + k * 0.185
        y = top_y + (bot_y - top_y) * yf
        cx = 542 + (529 - 542) * yf
        s = 10 + 26 * yf
        out += polygon([(cx, y - s * 1.25), (cx + s, y), (cx, y + s * 1.25), (cx - s, y)],
                       CREAM if k % 2 == 0 else YELLOW, None, 0)
        out += polygon([(cx, y - s * 0.55), (cx + s * 0.42, y), (cx, y + s * 0.55), (cx - s * 0.42, y)],
                       RED, None, 0)
    # side dashes in cream
    for k in range(8):
        yf = 0.06 + k * 0.125
        y = top_y + (bot_y - top_y) * yf
        cx = 542 + (529 - 542) * yf
        hw = 88 + (243 - 88) * yf
        s = 6 + 10 * yf
        for sx in (-1, 1):
            out += polygon([(cx + sx * hw * 0.80, y - s), (cx + sx * hw * 0.80 + sx * s * 0.7, y),
                            (cx + sx * hw * 0.80, y + s), (cx + sx * hw * 0.80 - sx * s * 0.7, y)],
                           CREAM, None, 0, opacity=0.85)
    out += polygon([(top_x[0], top_y), (top_x[1], top_y), (bot_x[1], bot_y), (bot_x[0], bot_y)],
                   "none", OUTLINE, 6)
    return g(out, id=f"{uid}-rug")


def bedroom_door(uid="hall", spill=True):
    """Bedroom door on the left wall: frame, two panels, brass handle, light under the door."""
    out = ""
    x, y, w, h = 64, 316, 430, 1000
    # warm wall + cold door halo
    out += g(circle(x + w / 2, y + h * 0.5, 430, f"url(#{uid}-door-halo)", None, 0), id=f"{uid}-door-halo-g")
    out += rect(x, y, w, h, WOOD_D, rx=6, stroke=OUTLINE, sw=6)
    dx, dy, dw, dh = x + 28, y + 34, w - 56, h - 34
    out += rect(dx, dy, dw, dh, DOOR_TEAL, stroke=OUTLINE, sw=6)
    # darker shadow side of the door
    out += rect(dx + dw - 52, dy + 3, 49, dh - 6, DOOR_TEAL_SH, stroke=None, sw=None)
    # recessed panels
    for (py, ph) in ((dy + 38, 396), (dy + 482, dh - 520)):
        out += rect(dx + 40, py, dw - 132, ph, DOOR_TEAL_SH, rx=6, stroke=OUTLINE, sw=5)
        out += path(f"M {dx+52},{py+ph-14} L {dx+52},{py+14} L {dx+dw-160},{py+14}", "none", "#4B7778", 4)
    # brass handle: plate, lever, keyhole
    hxp, hyp = dx + dw - 64, dy + 560
    out += g(rect(hxp - 20, hyp - 56, 40, 112, BRASS, rx=10, stroke=OUTLINE, sw=5) +
             rect(hxp - 12, hyp - 48, 10, 96, BRASS_HI, rx=4, stroke=None, sw=None) +
             rect(hxp - 8, hyp + 10, 16, 22, "#1A1408", rx=7, stroke=OUTLINE, sw=4) +
             circle(hxp, hyp - 18, 19, BRASS, OUTLINE, 5) +
             circle(hxp, hyp - 18, 8, BRASS_SH, OUTLINE, 4) +
             path(f"M {hxp},{hyp-18} L {hxp-96},{hyp-6} C {hxp-112},{hyp-4} {hxp-112},{hyp+16} {hxp-94},{hyp+14} "
                  f"L {hxp},{hyp+6} Z", BRASS, OUTLINE, 5.5) +
             path(f"M {hxp-92},{hyp-2} L {hxp-20},{hyp-12}", "none", BRASS_HI, 4),
             id=f"{uid}-handle")
    # door frame edge highlight
    out += line(dx + 1, dy + 4, dx + 1, dy + dh - 4, "#4B7778", 4)
    if spill:
        # cool phone light under the door and on the floor
        out += rect(dx + 4, dy + dh - 9, dw - 8, 9, f"url(#{uid}-door-gap)", rx=4, stroke=None, sw=None)
        spill_pts = [(dx + 4, dy + dh), (dx + dw - 4, dy + dh), (dx + dw + 160, dy + dh + 190),
                     (dx - 40, dy + dh + 150)]
        out += polygon(spill_pts, f"url(#{uid}-door-spill)", None, 0)
    return g(out, id=f"{uid}-bedroom-door")


def stairs(uid="hall"):
    """Staircase on the right: steps going up to the right, banister and newel post."""
    out = ""
    # upper wall above the handrail, then the shadowed stairwell
    out += polygon([(656, 150), (1084, 150), (1084, 404), (676, 1006), (656, 1004)], "#22403F", OUTLINE, 5)
    out += polygon([(676, 1300), (1084, 1300), (1084, 426), (676, 1028)], "#0F1119", OUTLINE, 0)
    # wooden stringer board under the rail
    out += polygon([(676, 1030), (1084, 420), (1084, 474), (676, 1084)], "#3E2F22", OUTLINE, 6)
    out += line(676, 1042, 1084, 432, "#5A4430", 4)
    steps = 8
    x0, y0, run, rise = 676, 1300, 50, 84
    for i in range(steps):
        x = x0 + i * run
        top = y0 - (i + 1) * rise
        # riser
        out += rect(x, top + 20, run, rise - 20, WOOD_D, stroke=OUTLINE, sw=5)
        # tread
        out += rect(x - 6, top, run + 12, 22, WOOD_L, rx=4, stroke=OUTLINE, sw=5)
        out += line(x - 2, top + 6, x + run + 4, top + 6, "#3D4558", 4)
    # top landing slab
    out += rect(x0 + steps * run - 4, y0 - (steps + 1) * rise, 1084 - (x0 + steps * run - 4), 24, WOOD_L,
                rx=4, stroke=OUTLINE, sw=5)
    # wall above the stair stringer was drawn first; steps sit below the rail
    # handrail + balusters
    rail = [(x0, y0 - 84 - 196), (1080, y0 - (steps * 84) - 196 - 20)]
    for i in range(steps):
        x = x0 + i * run + run / 2
        top = y0 - (i + 1) * rise
        ry = y0 - 84 - 196 + (rail[1][1] - rail[0][1]) * (x - x0) / (1080 - x0)
        out += line(x, ry + 14, x, top - 2, "#3E2F22", 9)
    out += polygon([(x0 - 30, rail[0][1] - 12), (1084, rail[1][1] - 12), (1084, rail[1][1] + 16),
                    (x0 - 30, rail[0][1] + 16)], "#4A3626", OUTLINE, 6)
    out += line(x0 - 20, rail[0][1] - 4, 1080, rail[1][1] - 4, "#6B5138", 4)
    # newel post
    out += rect(x0 - 44, y0 - 84 - 196 - 24, 44, 330, "#4A3626", rx=6, stroke=OUTLINE, sw=6)
    out += rect(x0 - 50, y0 - 84 - 196 - 44, 56, 30, "#6B5138", rx=8, stroke=OUTLINE, sw=6)
    out += circle(x0 - 22, y0 - 84 - 196 - 66, 20, "#6B5138", OUTLINE, 6)
    out += rect(x0 - 42, 1330 - 84, 58, 30, "#3E2F22", rx=4, stroke=OUTLINE, sw=6)
    return g(out, id=f"{uid}-stairs")


def lamp(uid="hall", x=640, y=236):
    """Amber wall sconce with glow."""
    out = circle(x, y + 16, 430, f"url(#{uid}-lamp)", None, 0)
    out += circle(x, y + 16, 150, f"url(#{uid}-lamp-core)", None, 0)
    out += rect(x - 20, y + 44, 40, 64, WOOD_D, rx=8, stroke=OUTLINE, sw=5)
    # shade: warm glowing glass half-dome
    out += path(f"M {x-66},{y+36} C {x-64},{y-42} {x-30},{y-62} {x},{y-62} C {x+30},{y-62} {x+64},{y-42} "
                f"{x+66},{y+36} Z", AMBER_L, OUTLINE, 6)
    out += path(f"M {x-46},{y+30} C {x-44},{y-24} {x-22},{y-44} {x},{y-44} C {x+22},{y-44} {x+44},{y-24} "
                f"{x+46},{y+30} Z", "#FFF1CF", None, 0)
    out += line(x, y - 62, x, y - 84, OUTLINE, 6)
    out += rect(x - 74, y + 30, 148, 16, BRASS, rx=7, stroke=OUTLINE, sw=5)
    return g(out, id=f"{uid}-lamp", opacity=1)


def hall_night(uid="hall", with_lamp=True):
    """Full 1080x1920 hallway set, night. Returns SVG content (with its own defs)."""
    out = []
    out.append(f"<defs>{defs(uid)}</defs>")
    # ceiling + beams
    out.append(rect(0, 0, W, 150, "#0F1119", stroke=None, sw=None))
    out.append(line(0, 150, W, 150, OUTLINE, 6))
    out.append(rect(0, 96, W, 22, "#181A22", stroke=None, sw=None))
    # wall
    out.append(rect(0, 150, W, 1160, f"url(#{uid}-wall)", stroke=None, sw=None))
    # subtle wallpaper motif (teal diamonds, flat, low contrast)
    motif = []
    for row, yy in enumerate(range(214, 1010, 104)):
        for xx in range(-40 + (52 if row % 2 else 0), W + 60, 104):
            motif.append(f'<path d="M {xx},{yy-30} L {xx+26},{yy} L {xx},{yy+30} L {xx-26},{yy} Z" '
                         f'fill="none" stroke="{TEAL_L}" stroke-width="4" opacity="0.13"/>')
    out.append(g("".join(motif), id=f"{uid}-wallpaper"))
    # picture rail + wainscot
    out.append(rect(0, 1002, W, 20, "#2B2F39", stroke=OUTLINE, sw=5))
    out.append(rect(0, 1022, W, 296, "#1E2230", stroke=None, sw=None))
    panels = []
    for px in range(36, W, 262):
        panels.append(rect(px, 1052, 226, 226, "#232838", rx=6, stroke="#2B2F39", sw=6))
        panels.append(path(f"M {px+14},1264 L {px+14},1066 L {px+212},1066", "none", "#2B2F39", 4))
    out.append(g("".join(panels), id=f"{uid}-wainscot-panels"))
    out.append(rect(0, 1318, W, 40, "#181A22", stroke=OUTLINE, sw=6))
    # lamp glow on wall (drawn after stairs so it is not covered)
    if with_lamp:
        out.append(g(lamp(uid, x=278, y=236), id=f"{uid}-lamp-wrap"))
    # door
    out.append(bedroom_door(uid))
    # stairs
    out.append(stairs(uid))
    # floor
    out.append(floor_planks(0, 1358, W, H, uid))
    # wall-floor shadow line
    out.append(rect(0, 1358, W, 26, "#0F1119", stroke=None, sw=None, opacity=0.7))
    # rug
    out.append(runner_rug(uid))
    # soft dark vignette at the bottom corners
    out.append(g(f'<defs><linearGradient id="{uid}-vig" x1="0" y1="0" x2="0" y2="1">'
                 f'<stop offset="0" stop-color="#0F1119" stop-opacity="0"/>'
                 f'<stop offset="1" stop-color="#0F1119" stop-opacity="0.55"/></linearGradient></defs>'
                 f'<rect x="0" y="1560" width="{W}" height="360" fill="url(#{uid}-vig)"/>', id=f"{uid}-vignette"))
    return "".join(out)


if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    c = hall_night("hall")
    here = os.path.dirname(os.path.abspath(__file__))
    write_svg(os.path.join(here, "hall.svg"), c)
    render_svg(os.path.join(here, "hall.svg"), os.path.join(here, "hall.png"))
    print("ok")
