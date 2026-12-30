"""Hallway scenes for THE NICER ONE, Episode 1 (lines 3, 4, 10, 12, 13)."""
from lib import *
from characters import *
from hall import defs as hall_defs, hall_night, bedroom_door, floor_planks, WOOD, WOOD_D, WOOD_L
from hall import BRASS, BRASS_HI, BRASS_SH, DOOR_TEAL, DOOR_TEAL_SH


# ---- line 3: wide shot of the hallway, you in the doorway holding the phone ----
def s03_1():
    uid = "s03_1"
    out = [hall_night(uid, with_lamp=True)]
    # the narrator, back to us, in front of the closed bedroom door, phone raised
    out.append(ellipse(330, 1372, 230, 26, "#0A0C12", None, 0, opacity=0.6))
    out.append(figure_back(cx=330, cy=560, s=1.0, uid=uid + "-fig", who="you", phone=True, glow=True))
    return "".join(out)


# ---- face close-ups in the hallway ---------------------------------------------
def _hall_face(uid, eyes, mouth, brows, cold=0.5, warm=0.0, cy=790, s=3.0):
    out = [rect(0, 0, W, H, "#141C25", stroke=None, sw=None)]
    # hall hints behind the head: ceiling shadow, picture rail, wainscot
    out.append(rect(0, 0, W, 300, "#0D1219", stroke=None, sw=None))
    out.append(rect(0, 1380, W, 22, "#2B2F39", OUTLINE, 5))
    out.append(rect(0, 1402, W, 518, "#10161E", stroke=None, sw=None))
    if warm > 0:
        out.append(lg(f"{uid}-warm", [(0, AMBER, warm), (1, AMBER, 0)], x1=0, y1=0, x2=1, y2=0))
        out.append(rect(0, 0, W, H, f"url(#{uid}-warm)", stroke=None, sw=None))
    if cold > 0:
        out.append(rg(f"{uid}-cold", [(0, PHONE, cold), (0.5, PHONE, cold * 0.35), (1, PHONE, 0)]))
        out.append(ellipse(540, 1960, 980, 900, f"url(#{uid}-cold)", None, 0))
    out.append(g(head(eyes, mouth, brows, 0, 0, s, uid + "-h", who="you", hoodie=True),
                 transform=f"translate(540,{cy})"))
    if cold > 0:
        # cool screen light washing the face from below
        out.append(ellipse(540, cy + 60, 330, 300, PHONE, None, 0, opacity=0.10))
    return "".join(out)


# ---- line 3: the phone's glow on your face ---------------------------------------
def s03_2():
    return _hall_face("s03_2", "open", "neutral", "neutral", cold=0.62, warm=0.0, cy=800, s=3.0)


def s03_2_blink():
    return _hall_face("s03_2_blink", "closed", "neutral", "neutral", cold=0.62, warm=0.0, cy=800, s=3.0)


# ---- line 4: your face, flat, no smile --------------------------------------------
def s04_2():
    return _hall_face("s04_2", "open", "neutral", "neutral", cold=0.22, warm=0.22, cy=800, s=3.0)


def s04_2_blink():
    return _hall_face("s04_2_blink", "closed", "neutral", "neutral", cold=0.22, warm=0.22, cy=800, s=3.0)


# ---- line 10: your face in the hall, lit by the screen -----------------------------
def s10_2():
    return _hall_face("s10_2", "open", "neutral", "worried", cold=0.66, warm=0.12, cy=790, s=3.0)


def s10_2_blink():
    return _hall_face("s10_2_blink", "closed", "neutral", "worried", cold=0.66, warm=0.12, cy=790, s=3.0)


# ---- line 12: the bedroom door in the hallway, the latch clicks shut --------------
def _wall_bg(uid, wall_top="#2C4C4F", wall_bot="#1B3033", floor_y=1590):
    out = [lg(f"{uid}-wall", [(0, wall_top), (1, wall_bot)], x1=0, y1=0, x2=0, y2=1)]
    out.append(rect(0, 0, W, H, f"url(#{uid}-wall)", stroke=None, sw=None))
    # wallpaper diamonds (soft)
    d = []
    for row, yy in enumerate(range(90, 1380, 150)):
        for xx in range(-60 + (70 if row % 2 else 0), W + 80, 140):
            d.append(f'<path d="M {xx},{yy - 40} L {xx + 34},{yy} L {xx},{yy + 40} L {xx - 34},{yy} Z" '
                     f'fill="none" stroke="{TEAL_L}" stroke-width="5" opacity="0.12"/>')
    out.append(g("".join(d), id=f"{uid}-paper"))
    out.append(rect(0, floor_y - 210, W, 24, "#2B2F39", OUTLINE, 5))
    out.append(rect(0, floor_y - 186, W, 186, "#1E2230", stroke=None, sw=None))
    out.append(rect(0, floor_y - 40, W, 40, "#181A22", OUTLINE, 6))
    out.append(rect(0, floor_y, W, H - floor_y, "#232937", stroke=None, sw=None))
    return "".join(out)


def s12_1():
    uid = "s12_1"
    out = [_wall_bg(uid)]
    out.append(g(bedroom_door(uid + "-d", spill=False), transform="translate(-34,-30) scale(1.16)"))
    # latch click marks at the handle (dx+dw-64, dy+560) in local door coords
    hx, hy = 92 + 374 - 64, 350 + 560
    hx, hy = hx * 1.16 - 34, hy * 1.16 - 30
    import math
    marks = ""
    for ang, ln in ((-52, 46), (-74, 58), (-96, 46)):
        a = math.radians(ang)
        x1, y1 = hx + 190 * math.cos(a), hy + 190 * math.sin(a)
        x2, y2 = hx + (190 + ln) * math.cos(a), hy + (190 + ln) * math.sin(a)
        marks += line(x1, y1, x2, y2, CREAM, 13)
    out.append(g(marks, id=f"{uid}-click"))
    return "".join(out)


def s12_2():
    uid = "s12_2"
    out = [rect(0, 0, W, H, "#0A0D14", stroke=None, sw=None)]
    # door in the dark
    out.append(rect(150, 130, 780, 1680, "#22363A", rx=16, stroke=OUTLINE, sw=8))
    out.append(rect(190, 170, 700, 1600, "#1B2D31", rx=10, stroke=OUTLINE, sw=6))
    out.append(rect(214, 206, 652, 600, "#16272B", rx=8, stroke=OUTLINE, sw=5))
    out.append(rect(214, 850, 652, 880, "#16272B", rx=8, stroke=OUTLINE, sw=5))
    # brass plate
    out.append(rect(490, 690, 100, 260, BRASS, rx=22, stroke=OUTLINE, sw=7))
    out.append(rect(506, 706, 22, 228, BRASS_HI, rx=8, stroke=None, sw=None))
    out.append(rect(516, 880, 48, 56, "#1A1408", rx=16, stroke=OUTLINE, sw=5))
    out.append(circle(540, 770, 58, BRASS, OUTLINE, 7))
    out.append(circle(540, 770, 34, BRASS_SH, OUTLINE, 6))
    # lever turned up in the dark
    lever = path("M 540,760 L 250,820 C 214,828 210,884 248,878 L 540,832 Z", BRASS, OUTLINE, 8)
    lever += path("M 258,842 L 520,790", "none", BRASS_HI, 8)
    out.append(g(lever, id=f"{uid}-lever", transform="rotate(-34 540 790)"))
    # thin cold light under the door
    out.append(rect(196, 1786, 688, 10, PHONE, rx=5, stroke=None, sw=None, opacity=0.75))
    out.append(g(f'<defs><radialGradient id="{uid}-halo" cx="0.5" cy="0.5" r="0.5">'
                 f'<stop offset="0" stop-color="{PHONE}" stop-opacity="0.20"/>'
                 f'<stop offset="1" stop-color="{PHONE}" stop-opacity="0"/></radialGradient></defs>'
                 f'<ellipse cx="540" cy="800" rx="420" ry="300" fill="url(#{uid}-halo)"/>', id=f"{uid}-glow"))
    return "".join(out)


# ---- line 13: low angle along the floorboards: your socks, and bare feet ---------
def _sock_glyph():
    b = rect(-38, -142, 76, 146, YOU["SOCK"], stroke=OUTLINE, sw=6)
    b += rect(-2, -140, 38, 142, YOU["SOCK_SH"], stroke=None, sw=None)
    b += path("M -38,-36 Q 0,-28 38,-36", "none", YOU["SOCK_SH"], 4.5)
    b += path("M -52,0 L 52,0 C 58,16 62,30 56,42 C 42,54 -14,56 -44,50 "
              "C -62,44 -64,28 -56,14 C -54,8 -53,4 -52,0 Z", YOU["SOCK"], OUTLINE, 6)
    b += path("M 0,0 L 52,0 C 58,16 62,30 56,42 C 44,52 10,55 -12,54 C 8,40 8,18 0,0 Z",
              YOU["SOCK_SH"], None, 0)
    b += path("M -58,20 Q -6,30 58,20", "none", YOU["SOCK_SH"], 4)
    b += path("M -36,2 L -36,22 M 0,2 L 0,26 M 36,2 L 36,22", "none", YOU["SOCK_SH"], 3.5)
    return b


def _bare_glyph(uid):
    b = rect(-32, -142, 64, 136, HER["FOOT"], stroke=OUTLINE, sw=6)
    b += rect(8, -140, 22, 134, HER["FOOT_SH"], stroke=None, sw=None)
    # top of the foot, toes toward the viewer (same shape as the sock foot)
    b += path("M -52,0 L 52,0 C 58,16 62,30 56,42 C 42,54 -14,56 -44,50 "
              "C -62,44 -64,28 -56,14 C -54,8 -53,4 -52,0 Z", HER["FOOT"], OUTLINE, 6)
    b += path("M -56,16 C -64,28 -62,44 -44,50 C -30,54 0,55 20,53 C -8,46 -36,38 -56,16 Z",
              HER["FOOT_SH"], None, 0)
    for (tx, ty, rx, ry) in ((-44, 48, 9, 8), (-27, 52, 8, 7), (-11, 54, 7.5, 6.5),
                             (4, 54, 7, 6), (18, 53, 6.5, 5.5)):
        b += ellipse(tx, ty, rx, ry, HER["FOOT"], OUTLINE, 4)
    b += path("M -20,22 Q 0,30 22,24", "none", HER["FOOT_SH"], 4)
    return b


def _feet_scene(uid, layout, s, cy):
    """layout: list of (kind, cx, mirror). kind = 'sock' or 'bare'."""
    out = [rect(0, 0, W, H, "#232937", stroke=None, sw=None)]
    vp = (540, 190)
    planks = []
    for bx in range(-1200, 2300, 140):
        planks.append(f'<line x1="{bx}" y1="1920" x2="{vp[0] + (bx - vp[0]) * 0.16:.1f}" y2="0" '
                      f'stroke="#161B26" stroke-width="7"/>')
    for yy in (300, 640, 1060, 1560):
        planks.append(f'<line x1="0" y1="{yy}" x2="{W}" y2="{yy}" stroke="#161B26" stroke-width="5" opacity="0.7"/>')
    out.append(g("".join(planks), id=f"{uid}-planks"))
    # soft dark vignette at the top and bottom corners
    out.append(rect(0, 0, W, 300, NIGHT0, stroke=None, sw=None, opacity=0.55))
    sock = _sock_glyph()
    bare = _bare_glyph(uid + "-bare")
    for i, (kind, cx, mirror) in enumerate(layout):
        bottom = cy + 56 * s
        out.append(ellipse(cx, bottom - 8, 92 * s, 20 * s, "#0E121B", None, 0, opacity=0.55))
        # black jogger leg coming down from above to the ankle
        cuff_y = cy - 142 * s
        w_bot = 122 * 1.0
        leg = path(f"M {cx - 150},-40 L {cx + 150},-40 L {cx + w_bot}, {cuff_y - 34} L {cx - w_bot}, {cuff_y - 34} Z",
                   HER["JOGGERS"], OUTLINE, 6)
        leg += path(f"M {cx + 36},-40 L {cx + 150},-40 L {cx + w_bot}, {cuff_y - 34} L {cx + 30}, {cuff_y - 34} Z",
                    HER["JOGGERS_SH"], None, 0)
        leg += path(f"M {cx - 96},{cuff_y - 250} L {cx - 60},{cuff_y - 250} L {cx - 52},{cuff_y - 60} L {cx - 84},{cuff_y - 60} Z",
                    "#2A2D3C", None, 0)
        out.append(g(leg, id=f"{uid}-leg-{i}"))
        cuff = rect(cx - w_bot - 6, cuff_y - 40, 2 * w_bot + 12, 44, "#262938", rx=12, stroke=OUTLINE, sw=6)
        cuff += "".join(line(cx - w_bot + 4 + k * 24, cuff_y - 32, cx - w_bot + 4 + k * 24, cuff_y - 4, "#40445A", 4)
                        for k in range(1, 10))
        out.append(g(cuff, id=f"{uid}-cuff-{i}"))
        glyph = sock if kind == "sock" else bare
        tf = f"translate({cx},{cy}) scale({-s if mirror else s},{s})"
        out.append(g(glyph, id=f"{uid}-foot-{i}", transform=tf))
    # faint cold sheen on the floor near the bare feet
    out.append(ellipse(760, 1300, 420, 220, PHONE, None, 0, opacity=0.05))
    return "".join(out)


def s13_1():
    return _feet_scene("s13_1", [("sock", 180, False), ("sock", 425, True),
                                 ("bare", 680, False), ("bare", 935, True)], s=2.25, cy=1230)


def s13_2():
    return _feet_scene("s13_2", [("sock", 110, False), ("bare", 430, False), ("bare", 780, True)],
                       s=2.9, cy=1230)
