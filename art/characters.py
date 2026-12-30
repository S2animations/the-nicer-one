"""THE NICER ONE — characters.

Narrator ("you") and the doppelganger ("her").
Same face, hair and hoodie. She is barefoot, her sleeves cover her hands,
her smile is a little too wide and her skin is shaded with the cool phone blue.

Layers: eyes (open, closed, wide, left, right), mouth (neutral, o, smile, too_wide),
brows (neutral, raised, worried). Expressions are layer swaps.
"""
from lib import *

# ---- palettes ---------------------------------------------------------------
COMMON = dict(
    HAIR="#1E1C2A", HAIR_SH="#13121C", JOGGERS="#1A1C26", JOGGERS_SH="#101219",
    SOCK="#B9BDC6", SOCK_SH="#8E939D", CLIP="#D9A441", CLIP_SH="#A9772A",
    DRAW="#EDE7DA", BROW="#16151F", MOUTH_IN="#2B1117", TONGUE="#B5484A",
    TEETH="#F6EAD5", CREASE="#000000",
)
YOU = dict(COMMON, SKIN="#E9B795", SKIN_SH="#C99175", BLUSH="#D99379",
           HAIR_HI="#3E3A56", HOODIE="#8B909B", HOODIE_SH="#696E79", HOODIE_HI="#A3A8B2",
           IRIS="#5B3B2C", FOOT="#E9B795", FOOT_SH="#C99175", IS_HER=False)
HER = dict(COMMON, SKIN="#B4C7DC", SKIN_SH="#8DA5BF", BLUSH="#93A9C6",
           HAIR_HI="#3B4C72", HOODIE="#7F8899", HOODIE_SH="#5E6779", HOODIE_HI="#97A1B2",
           IRIS="#3F5170", FOOT="#B4C7DC", FOOT_SH="#8DA5BF", IS_HER=True)


def pal(who):
    return HER if who == "her" else YOU


# ---- eyes -------------------------------------------------------------------
def _eye(kind, P, uid, gaze=0.0):
    cid = f"{uid}-clip"
    if kind == "closed":
        out = path("M -34,-2 C -24,16 -2,21 14,17 C 24,14 31,6 36,-2", "none", OUTLINE, 9)
        out += line(-34, -1, -45, 3, OUTLINE, 7)
        out += line(-27, 9, -35, 17, OUTLINE, 5.5)
        out += path("M -25,-15 Q 2,-23 27,-13", "none", P["SKIN_SH"], 4.5)
        return out
    if kind == "wide":
        sclera = ("M -33,2 C -28,-18 -14,-28 0,-28 C 15,-28 28,-17 32,0 "
                  "C 28,14 15,21 0,21 C -15,21 -28,13 -33,2 Z")
        gx, gy, ir, pr, hr = gaze, 0.0, 10.5, 4.8, 3.4
    else:
        sclera = ("M -33,1 C -27,-11 -13,-19 0,-19 C 15,-19 27,-10 32,0 "
                  "C 27,11 15,17 0,17 C -14,17 -27,11 -33,1 Z")
        gx, gy, ir, pr, hr = gaze, 1.5, 12.0, 6.0, 4.0
    out = f'<defs><clipPath id="{cid}"><path d="{sclera}"/></clipPath></defs>'
    out += path(sclera, CREAM, OUTLINE, 5)
    iris = (circle(gx, gy, ir, P["IRIS"], OUTLINE, 3) +
            circle(gx, gy, pr, OUTLINE, None, 0) +
            circle(gx - hr * 0.95, gy - hr * 0.85, hr, CREAM, None, 0) +
            circle(gx + hr * 1.15, gy + hr * 1.05, hr * 0.45, CREAM, None, 0))
    out += g(iris, clip_path=f"url(#{cid})")
    if kind == "wide":
        out += path("M -34,2 C -28,-18 -14,-29 0,-29 C 15,-29 29,-18 34,0", "none", OUTLINE, 9)
        out += line(-33, 0, -45, -7, OUTLINE, 7)
        out += line(-27, -8, -37, -17, OUTLINE, 6)
        out += path("M -26,-40 Q 0,-51 26,-40", "none", P["SKIN_SH"], 4.5)
    else:
        out += path("M -35,1 C -27,-11 -13,-20 0,-20 C 15,-20 29,-11 34,0 L 31,0 "
                    "C 25,-8 13,-12 0,-12 C -11,-12 -22,-7 -28,2 Z", P["SKIN"], None, 0)
        out += path("M -31,2 C -23,-7 -12,-12 0,-12 C 13,-12 24,-8 30,0", "none", OUTLINE, 9)
        out += line(-33, 0, -45, -7, OUTLINE, 7.5)
        out += line(-24, -5, -33, -16, OUTLINE, 5.5)
        out += path("M -24,-28 C -12,-36 12,-36 25,-28", "none", P["SKIN_SH"], 4.5)
    return out


def eyes_layer(kind, P, uid="ch"):
    if kind in ("closed", "wide"):
        eye = _eye(kind, P, f"{uid}-e{kind}")
        L = g(eye, id=f"{uid}-eye-{kind}-l", transform="translate(-42,-8)")
        R = g(eye, id=f"{uid}-eye-{kind}-r", transform="translate(42,-8) scale(-1,1)")
        return g(L + R, id=f"{uid}-eyes-{kind}")
    look = {"open": 0, "left": -1, "right": 1}[kind]
    eyeL = _eye("open", P, f"{uid}-eop-l", look * 9)
    eyeR = _eye("open", P, f"{uid}-eop-r", -look * 9)
    L = g(eyeL, id=f"{uid}-eye-open-l", transform="translate(-42,-8)")
    R = g(eyeR, id=f"{uid}-eye-open-r", transform="translate(42,-8) scale(-1,1)")
    name = {"open": "open", "left": "looking-left", "right": "looking-right"}[kind]
    return g(L + R, id=f"{uid}-eyes-{name}")


# ---- brows ------------------------------------------------------------------
def brows_layer(kind, P, uid="ch"):
    L = {
        "neutral": "M -72,-46 Q -46,-58 -18,-52",
        "raised": "M -72,-60 Q -46,-80 -18,-70",
        "worried": "M -74,-42 Q -48,-46 -17,-64",
    }[kind]
    R = {
        "neutral": "M 72,-46 Q 46,-58 18,-52",
        "raised": "M 72,-60 Q 46,-80 18,-70",
        "worried": "M 74,-42 Q 48,-46 17,-64",
    }[kind]
    return g(path(L, "none", P["BROW"], 12) + path(R, "none", P["BROW"], 12), id=f"{uid}-brows-{kind}")


# ---- mouth ------------------------------------------------------------------
def mouth_layer(kind, P, uid="ch"):
    if kind == "neutral":
        out = path("M -22,58 Q 0,63 22,58", "none", OUTLINE, 7)
        out += path("M -8,69 Q 0,72 8,69", "none", P["SKIN_SH"], 4)
    elif kind == "o":
        out = ellipse(0, 64, 13, 17, P["MOUTH_IN"], OUTLINE, 6)
        out += ellipse(0, 72, 7, 5, "#8E3B3F", None, 0)
        out += path("M -8,51 Q 0,48 8,51", "none", P["SKIN_SH"], 4)
    elif kind == "smile":
        out = path("M -34,56 Q 0,88 34,56 Q 0,64 -34,56 Z", P["MOUTH_IN"], OUTLINE, 6)
        out += path("M -26,60 Q 0,78 26,60 L 24,64 Q 0,80 -24,64 Z", P["TEETH"], None, 0)
        out += path("M -38,54 Q -42,50 -42,44", "none", OUTLINE, 5)
        out += path("M 38,54 Q 42,50 42,44", "none", OUTLINE, 5)
    elif kind == "too_wide":
        out = path("M -64,48 Q 0,84 64,48 Q 44,124 0,124 Q -44,124 -64,48 Z", P["MOUTH_IN"], OUTLINE, 7)
        out += path("M -52,58 Q 0,86 52,58 L 47,73 Q 0,97 -47,73 Z", P["TEETH"], None, 0)
        out += "".join(line(x, 64 + (1 - (x / 56.0) ** 2) * 14, x, 74 + (1 - (x / 52.0) ** 2) * 16, P["MOUTH_IN"], 3)
                       for x in (-32, -16, 0, 16, 32))
        out += path("M -28,102 Q 0,90 28,102 Q 17,118 0,118 Q -17,118 -28,102 Z", P["TONGUE"], None, 0)
        out += path("M -64,48 Q -76,42 -78,30", "none", OUTLINE, 6.5)
        out += path("M 64,48 Q 76,42 78,30", "none", OUTLINE, 6.5)
        out += path("M -76,60 Q -78,82 -58,94", "none", P["SKIN_SH"], 5)
        out += path("M 76,60 Q 78,82 58,94", "none", P["SKIN_SH"], 5)
    else:
        raise ValueError(kind)
    return g(out, id=f"{uid}-mouth-{kind.replace('_', '-')}")


# ---- claw clip --------------------------------------------------------------
def claw_clip(uid, x=104, y=-58, rot=24):
    body = rect(-32, -13, 64, 26, COMMON["CLIP"], rx=11, stroke=OUTLINE, sw=5.5)
    body += path("M -24,-3 L 24,-3", "none", COMMON["CLIP_SH"], 4)
    body += path("M -20,12 C -16,30 -6,34 0,34 C 6,34 16,30 20,12 Z", COMMON["CLIP"], OUTLINE, 5)
    teeth = "".join(line(tx, 6, tx - 2, 20, OUTLINE, 3.5) for tx in (-12, 0, 12))
    return g(body + teeth, id=f"{uid}-claw-clip", transform=f"translate({x},{y}) rotate({rot})")


# ---- head (front) -----------------------------------------------------------
def head(eyes="open", mouth="neutral", brows="neutral", cx=0, cy=0, s=1.0, uid="ch",
         who="you", hoodie=True, clip=True):
    P = pal(who)
    A = []
    A.append(g(path("M 0,-168 C -80,-168 -132,-112 -134,-36 C -138,-10 -152,10 -136,34 "
                    "C -150,58 -128,86 -108,98 C -114,126 -84,146 -60,138 C -52,160 -22,160 -8,146 "
                    "C 8,162 40,158 50,138 C 78,144 102,126 98,100 C 124,88 142,58 130,34 "
                    "C 148,12 136,-10 134,-36 C 132,-112 80,-168 0,-168 Z", P["HAIR"], OUTLINE, 6),
               id=f"{uid}-hair-back"))
    if hoodie:
        A.append(g(ellipse(0, 162, 136, 46, P["HOODIE_SH"], OUTLINE, 6), id=f"{uid}-hood-lump"))
        body = path("M -232,372 C -228,256 -172,188 -60,162 L 60,162 C 172,188 228,256 232,372 Z",
                    P["HOODIE"], OUTLINE, 6)
        body += path("M 232,372 C 228,256 172,188 60,162 L 42,166 C 118,196 170,264 184,372 Z",
                     P["HOODIE_SH"], None, 0)
        body += path("M -60,166 C -30,196 -8,224 0,262 L -16,268 C -26,234 -48,204 -78,174 Z",
                     P["HOODIE_HI"], OUTLINE, 5)
        body += path("M 60,166 C 30,196 8,224 0,262 L 16,268 C 26,234 48,204 78,174 Z",
                     P["HOODIE_HI"], OUTLINE, 5)
        body += line(-6, 262, -8, 330, P["DRAW"], 6) + line(6, 262, 8, 330, P["DRAW"], 6)
        body += line(-8, 330, -8, 350, OUTLINE, 6) + line(8, 330, 8, 350, OUTLINE, 6)
        A.append(g(body, id=f"{uid}-hoodie"))
    A.append(g(path("M -36,86 L -46,168 L 0,248 L 46,168 L 36,86 Z", P["SKIN"], OUTLINE, 6) +
               path("M -38,96 L -43,140 Q 0,164 43,140 L 38,96 Z", P["SKIN_SH"], None, 0),
               id=f"{uid}-neck"))
    ear = ellipse(-96, 16, 14, 22, P["SKIN"], OUTLINE, 6) + path("M -98,8 Q -88,16 -96,26", "none", P["SKIN_SH"], 4)
    A.append(g(ear + f'<g transform="scale(-1,1)">{ear}</g>', id=f"{uid}-ears"))
    face = path("M 0,-122 C -54,-122 -92,-84 -94,-24 C -96,30 -80,78 -40,104 "
                "C -22,116 22,116 40,104 C 80,78 96,30 94,-24 C 92,-84 54,-122 0,-122 Z",
                P["SKIN"], OUTLINE, 6)
    face += path("M 94,-40 C 96,14 82,76 40,104 C 54,68 62,22 60,-12 C 58,-46 46,-80 22,-108 "
                 "C 66,-98 92,-74 94,-40 Z", P["SKIN_SH"], None, 0)
    if P["IS_HER"]:
        face += ellipse(-42, 12, 32, 17, P["SKIN_SH"], None, 0, opacity=0.55)
        face += ellipse(42, 12, 32, 17, P["SKIN_SH"], None, 0, opacity=0.55)
    face += ellipse(-60, 32, 15, 8, P["BLUSH"], None, 0, opacity=0.6)
    face += ellipse(60, 32, 15, 8, P["BLUSH"], None, 0, opacity=0.6)
    face += circle(-9, 10, 2.2, P["SKIN_SH"], None, 0) + circle(0, 14, 2.2, P["SKIN_SH"], None, 0)
    face += circle(9, 10, 2.2, P["SKIN_SH"], None, 0)
    A.append(g(face, id=f"{uid}-face"))
    A.append(g(path("M -116,-18 C -124,-98 -76,-162 0,-162 C 76,-162 124,-98 116,-18 "
                    "C 108,-46 96,-64 78,-76 C 60,-90 38,-92 18,-102 C -6,-114 -38,-112 -62,-98 "
                    "C -84,-84 -100,-72 -110,-48 C -113,-38 -115,-28 -116,-18 Z", P["HAIR"], OUTLINE, 6) +
               path("M -62,-126 C -34,-146 4,-152 38,-142", "none", P["HAIR_HI"], 7) +
               path("M -98,-48 C -106,-80 -98,-110 -82,-126", "none", P["HAIR_HI"], 6) +
               path("M 86,-108 C 100,-92 106,-74 106,-56", "none", P["HAIR_HI"], 5) +
               path("M -20,-150 C -40,-120 -56,-96 -70,-72", "none", P["HAIR_SH"], 5) +
               path("M 44,-140 C 60,-116 72,-100 84,-80", "none", P["HAIR_SH"], 5),
               id=f"{uid}-hair-front"))
    if clip:
        A.append(claw_clip(uid, x=104, y=-58, rot=24))
    A.append(brows_layer(brows, P, uid))
    A.append(eyes_layer(eyes, P, uid))
    A.append(g(path("M 3,-4 Q 10,12 4,20 Q -2,25 -9,21", "none", OUTLINE, 5) +
               path("M -4,22 Q 1,25 5,22", "none", P["SKIN_SH"], 3.5), id=f"{uid}-nose"))
    A.append(mouth_layer(mouth, P, uid))
    return g("".join(A), id=f"{uid}-head", transform=f"translate({cx},{cy}) scale({s})")
