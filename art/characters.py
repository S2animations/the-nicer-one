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
        # almond eye with a heavy lid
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
    # back hair: dark and wavy
    A.append(g(path("M 0,-168 C -80,-168 -132,-112 -134,-36 C -138,-10 -152,10 -136,34 "
                    "C -150,58 -128,86 -108,98 C -114,126 -84,146 -60,138 C -52,160 -22,160 -8,146 "
                    "C 8,162 40,158 50,138 C 78,144 102,126 98,100 C 124,88 142,58 130,34 "
                    "C 148,12 136,-10 134,-36 C 132,-112 80,-168 0,-168 Z", P["HAIR"], OUTLINE, 6),
               id=f"{uid}-hair-back"))
    if hoodie:
        # oversized grey hoodie: shoulders, hood lump and drawstrings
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
    # neck
    A.append(g(path("M -36,86 L -46,168 L 0,248 L 46,168 L 36,86 Z", P["SKIN"], OUTLINE, 6) +
               path("M -38,96 L -43,140 Q 0,164 43,140 L 38,96 Z", P["SKIN_SH"], None, 0),
               id=f"{uid}-neck"))
    ear = ellipse(-96, 16, 14, 22, P["SKIN"], OUTLINE, 6) + path("M -98,8 Q -88,16 -96,26", "none", P["SKIN_SH"], 4)
    A.append(g(ear + f'<g transform="scale(-1,1)">{ear}</g>', id=f"{uid}-ears"))
    # face: flat fill + one darker shadow shape
    face = path("M 0,-122 C -54,-122 -92,-84 -94,-24 C -96,30 -80,78 -40,104 "
                "C -22,116 22,116 40,104 C 80,78 96,30 94,-24 C 92,-84 54,-122 0,-122 Z",
                P["SKIN"], OUTLINE, 6)
    face += path("M 94,-40 C 96,14 82,76 40,104 C 54,68 62,22 60,-12 C 58,-46 46,-80 22,-108 "
                 "C 66,-98 92,-74 94,-40 Z", P["SKIN_SH"], None, 0)
    if P["IS_HER"]:
        # cool phone-blue hollows under the eyes
        face += ellipse(-42, 12, 32, 17, P["SKIN_SH"], None, 0, opacity=0.55)
        face += ellipse(42, 12, 32, 17, P["SKIN_SH"], None, 0, opacity=0.55)
    face += ellipse(-60, 32, 15, 8, P["BLUSH"], None, 0, opacity=0.6)
    face += ellipse(60, 32, 15, 8, P["BLUSH"], None, 0, opacity=0.6)
    face += circle(-9, 10, 2.2, P["SKIN_SH"], None, 0) + circle(0, 14, 2.2, P["SKIN_SH"], None, 0)
    face += circle(9, 10, 2.2, P["SKIN_SH"], None, 0)
    A.append(g(face, id=f"{uid}-face"))
    # front hair: wavy, side-swept, with claw clip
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


# ---- feet -------------------------------------------------------------------
def foot(fill, fill_sh, uid, side=-1, bare=False):
    """One foot seen from the front. side=-1 is the viewer's left foot."""
    t = ""
    bottom = path("M -52,0 L 52,0 C 58,16 62,30 56,42 C 42,54 -14,56 -44,50 "
                  "C -62,44 -64,28 -56,14 C -54,8 -53,4 -52,0 Z", fill, OUTLINE, 6)
    bottom += path("M -56,16 C -64,28 -62,44 -44,50 C -30,54 0,55 20,53 C -8,46 -36,38 -56,16 Z",
                   fill_sh, None, 0)
    if bare:
        for i, (tx, ty, rx, ry) in enumerate([(-44, 48, 9, 8), (-27, 52, 8, 7), (-11, 54, 7.5, 6.5),
                                              (4, 54, 7, 6), (18, 53, 6.5, 5.5)]):
            bottom += ellipse(tx, ty, rx, ry, fill, OUTLINE, 4)
        bottom += path("M -20,22 Q 0,30 22,24", "none", fill_sh, 4)
        ankle = path("M -30,-26 L 30,-26 L 34,-2 L -34,-2 Z", fill, None, 0)
        bottom += ankle
    else:
        bottom += path("M -52,4 L -34,4 L -34,16 L -54,16 Z", fill_sh, None, 0)
        bottom += path("M 54,12 C 58,22 60,30 56,40", "none", fill_sh, 5)
        bottom += path("M -36,0 L -36,14 M 0,0 L 0,12 M 36,0 L 36,14", "none", fill_sh, 3.5)
    return f'<g transform="translate(0,0) scale({-side * (1 if side == 1 else 1)},1)">{bottom}</g>' if False else bottom


def _foot_pair(P, uid):
    L = foot(P["FOOT"], P["FOOT_SH"], f"{uid}-fl", bare=P["IS_HER"])
    R = foot(P["FOOT"], P["FOOT_SH"], f"{uid}-fr", bare=P["IS_HER"])
    Lg = g(L, id=f"{uid}-foot-l", transform="translate(-84,826)")
    Rg = g(f'<g transform="scale(-1,1)">{R}</g>', id=f"{uid}-foot-r", transform="translate(84,826)")
    return g(Lg + Rg, id=f"{uid}-feet")


# ---- full body (front) ------------------------------------------------------
def figure_full(cx=0, cy=0, s=1.0, uid="full", who="you", eyes="open", mouth="neutral",
                brows="neutral", glow=True, phone=False):
    P = pal(who)
    A, D = [], []
    if glow:
        D.append(rg(f"{uid}-glow", [(0, PHONE, 0.8), (0.45, PHONE, 0.3), (1, PHONE, 0)]))
    if phone:
        D.append(lg(f"{uid}-screen", [(0, "#EAF4FC"), (1, "#A9C9DF")], x1=0, y1=0, x2=0, y2=1))

    if glow and phone:
        A.append(circle(0, 300, 330, f"url(#{uid}-glow)", None, 0))
    A.append(ellipse(0, 884, 160, 14, "#0A0C12", None, 0, opacity=0.6))

    # black joggers, tapered with cuffs
    jog = path("M -140,430 L 140,430 C 146,520 140,640 130,744 L 122,806 L 30,806 "
               "C 30,744 26,664 16,576 L 0,546 L -16,576 C -26,664 -30,744 -30,806 "
               "L -122,806 L -130,744 C -140,640 -146,520 -140,430 Z", P["JOGGERS"], OUTLINE, 6)
    jog += path("M 140,430 C 146,520 140,640 130,744 L 122,806 L 86,806 "
                "C 96,700 96,560 88,430 Z", P["JOGGERS_SH"], None, 0)
    jog += path("M -118,520 C -124,610 -118,720 -110,796 C -118,720 -114,610 -106,520 Z",
                "#2A2D3C", None, 0)
    jog += line(0, 512, 0, 546, OUTLINE, 4.5)
    jog += path("M -122,526 Q -100,544 -74,550 M 122,526 Q 100,544 74,550", "none", "#33374A", 4)
    jog += path("M -74,540 Q -70,620 -72,740 M 74,540 Q 70,620 72,740", "none", "#2A2D3C", 4)
    A.append(g(jog, id=f"{uid}-joggers"))
    cuffs = path("M -124,800 L -28,800 L -30,826 L -122,826 Z", "#262938", OUTLINE, 5)
    cuffs += path("M 28,800 L 124,800 L 122,826 L 30,826 Z", "#262938", OUTLINE, 5)
    cuffs += line(-116, 813, -36, 813, "#40445A", 3) + line(36, 813, 116, 813, "#40445A", 3)
    A.append(g(cuffs, id=f"{uid}-cuffs"))

    # grey socks (you) or bare feet (her) — same ankles
    if P["IS_HER"]:
        socks = ""
    else:
        sock = (path("M -52,0 L 52,0 C 58,16 62,30 56,42 C 42,54 -14,56 -44,50 "
                     "C -62,44 -64,28 -56,14 C -54,8 -53,4 -52,0 Z", P["SOCK"], OUTLINE, 6) +
                path("M 0,0 L 52,0 C 58,16 62,30 56,42 C 44,52 10,55 -12,54 C 8,40 8,18 0,0 Z",
                     P["SOCK_SH"], None, 0) +
                path("M -58,20 Q -6,30 58,20", "none", P["SOCK_SH"], 4) +
                path("M -36,2 L -36,22 M 0,2 L 0,26 M 36,2 L 36,22", "none", P["SOCK_SH"], 3.5))
        socks = g(g(f'<g transform="translate(-84,826)">{sock}</g>', id=f"{uid}-sock-l") +
                  g(f'<g transform="translate(84,826) scale(-1,1)">{sock}</g>', id=f"{uid}-sock-r"),
                  id=f"{uid}-socks")
    if socks:
        A.append(socks)
    if who == "her":
        A.append(_foot_pair(P, uid))

    # sleeves (oversized, drop shoulders)
    sl = path("M -154,176 C -200,190 -234,238 -244,306 C -248,352 -244,398 -238,436 "
              "L -170,440 C -172,398 -174,348 -174,300 C -174,252 -166,212 -146,188 Z",
              P["HOODIE"], OUTLINE, 6)
    sl += path("M -200,224 C -222,254 -234,290 -238,328 C -242,364 -240,402 -236,432 "
               "L -220,433 C -224,396 -224,352 -218,316 C -212,274 -194,240 -178,214 Z",
               P["HOODIE_HI"], None, 0)
    sr = path("M 154,176 C 200,190 234,238 244,306 C 248,352 244,398 238,436 "
              "L 170,440 C 172,398 174,348 174,300 C 174,252 166,212 146,188 Z",
              P["HOODIE"], OUTLINE, 6)
    sr += path("M 200,210 C 224,244 240,286 244,330 C 246,366 244,402 238,436 "
               "L 216,437 C 224,396 226,344 220,296 C 214,254 200,224 182,204 Z",
               P["HOODIE_SH"], None, 0)
    A.append(g(sl + sr, id=f"{uid}-sleeves"))

    def rib_cuff(x0, y0, x1, y1, iid):
        cw = rect(x0, y0, x1 - x0, 24, P["HOODIE_SH"], rx=8, stroke=OUTLINE, sw=5)
        cw += "".join(line(x, y0 + 5, x, y1 - 3, P["HOODIE_HI"], 3.5) for x in range(x0 + 12, x1 - 8, 12))
        return g(cw, id=iid)
    A.append(rib_cuff(-244, 426, -168, 450, f"{uid}-cuff-l"))
    A.append(rib_cuff(168, 426, 244, 450, f"{uid}-cuff-r"))

    # hoodie body (oversized, hoodie hem at the hips)
    body = path("M -58,156 L -166,180 C -182,200 -190,236 -192,290 C -194,350 -188,440 -180,500 "
                "C -110,522 110,522 180,500 C 188,440 194,350 192,290 C 190,236 182,200 166,180 "
                "L 58,156 Z", P["HOODIE"], OUTLINE, 6)
    body += path("M 192,260 C 194,340 188,440 180,500 C 152,508 126,513 96,515 "
                 "C 132,446 146,332 122,194 C 158,208 188,228 192,260 Z", P["HOODIE_SH"], None, 0)
    body += path("M -176,214 C -186,288 -186,390 -178,474 C -172,394 -166,296 -152,226 Z",
                 P["HOODIE_HI"], None, 0)
    # kangaroo pocket
    body += path("M -110,396 C -64,386 64,386 110,396 L 124,478 C 62,494 -62,494 -124,478 Z",
                 P["HOODIE_SH"], OUTLINE, 5)
    body += path("M -88,396 L -74,478 M 88,396 L 74,478", "none", OUTLINE, 4.5, opacity=0.55)
    # hem band
    body += path("M -182,474 C -112,494 112,494 182,474 L 180,500 C 110,522 -110,522 -180,500 Z",
                 P["HOODIE_SH"], OUTLINE, 5)
    body += "".join(line(x, 482 + 9 * (1 - (x / 185.0) ** 2), x, 499 + 11 * (1 - (x / 185.0) ** 2),
                         P["HOODIE_HI"], 3.5) for x in range(-154, 158, 28))
    # collar V and drawstrings
    body += path("M -58,160 L -92,176 L -18,300 L 0,262 Z", P["HOODIE_HI"], OUTLINE, 5)
    body += path("M 58,160 L 92,176 L 18,300 L 0,262 Z", P["HOODIE_HI"], OUTLINE, 5)
    body += line(-22, 300, -26, 372, P["DRAW"], 6) + line(22, 300, 26, 372, P["DRAW"], 6)
    body += rect(-32, 368, 12, 22, OUTLINE, rx=4, stroke=None, sw=None)
    body += rect(20, 368, 12, 22, OUTLINE, rx=4, stroke=None, sw=None)
    A.append(g(body, id=f"{uid}-hoodie-body"))

    # hands: your hands, or her sleeves pulled over her hands
    for sx, iid in ((-1, "l"), (1, "r")):
        if who == "her":
            m = ellipse(sx * 204, 474, 30, 38, P["HOODIE"], OUTLINE, 6)
            m += path(f"M {sx*204-22},{470} Q {sx*204},{484} {sx*204+22},{470}", "none", P["HOODIE_SH"], 5)
            m += path(f"M {sx*204-10},{492} Q {sx*204},{498} {sx*204+10},{492}", "none", OUTLINE, 4, opacity=0.45)
            A.append(g(m, id=f"{uid}-sleeve-hand-{iid}"))
        else:
            m = ellipse(sx * 205, 468, 21, 28, P["SKIN"], OUTLINE, 6)
            m += ellipse(sx * 205 - sx * 17, 462, 8, 14, P["SKIN"], OUTLINE, 4.5)
            m += path(f"M {sx*205-10},472 Q {sx*205},484 {sx*205+10},476", "none", P["SKIN_SH"], 4)
            if phone and sx == 1:
                D.append(lg(f"{uid}-screen", [(0, "#EAF4FC"), (1, "#A9C9DF")], x1=0, y1=0, x2=0, y2=1))
                ph = rect(-27, -50, 54, 100, "#0D0F1C", rx=11, stroke=OUTLINE, sw=6)
                ph += rect(-19, -40, 38, 72, f"url(#{uid}-screen)", rx=5, stroke=None, sw=None)
                A.append(g(ph, id=f"{uid}-phone-full", transform="translate(212,470) rotate(9)"))
                A.append(g(m, id=f"{uid}-hand-{iid}", transform="translate(6,-10)"))
            else:
                A.append(g(m, id=f"{uid}-hand-{iid}"))

    A.append(head(eyes, mouth, brows, 0, 0, 1.0, uid, who=who, hoodie=False))
    inner = (f"<defs>{''.join(D)}</defs>" if D else "") + "".join(A)
    return g(inner, id=f"{uid}-figure-full", transform=f"translate({cx},{cy}) scale({s})")


# ---- back view --------------------------------------------------------------
def figure_back(cx=0, cy=0, s=1.0, uid="back", who="you", phone=True, glow=True):
    P = pal(who)
    A, D = [], []
    if glow:
        D.append(rg(f"{uid}-glow", [(0, PHONE, 0.78), (0.45, PHONE, 0.3), (1, PHONE, 0)]))
    if phone:
        D.append(lg(f"{uid}-screen", [(0, "#EAF4FC"), (1, "#A9C9DF")], x1=0, y1=0, x2=0, y2=1))
    A.append(ellipse(-96, 6, 13, 22, P["SKIN"], OUTLINE, 6) + ellipse(96, 6, 13, 22, P["SKIN"], OUTLINE, 6))
    # joggers from behind
    A.append(g(path("M -122,330 L 122,330 C 130,420 132,560 126,804 L 18,804 L 0,486 L -18,804 L -126,804 "
                    "C -132,560 -130,420 -122,330 Z", P["JOGGERS"], OUTLINE, 6) +
               path("M 122,330 L 82,330 C 88,440 88,600 84,804 L 126,804 C 132,560 130,420 122,330 Z",
                    P["JOGGERS_SH"], None, 0) +
               line(0, 380, 0, 486, OUTLINE, 5) +
               path("M -74,360 Q -52,384 -30,392 M 74,360 Q 52,384 30,392", "none", OUTLINE, 5),
               id=f"{uid}-joggers"))
    # socks / bare ankles before the hoodie hem
    sock = (path("M -52,0 L 52,0 L 58,36 C 52,50 20,56 -10,54 C -40,52 -64,46 -62,30 Z",
                 P["SOCK"], OUTLINE, 6) +
            path("M 0,0 L 52,0 L 58,36 C 50,48 22,54 -4,54 C 14,36 10,16 0,0 Z", P["SOCK_SH"], None, 0) +
            path("M 40,18 C 46,30 44,44 34,52", "none", P["SOCK_SH"], 4))
    if who == "her":
        sock = (path("M -52,0 L 52,0 L 58,36 C 52,50 20,56 -10,54 C -40,52 -64,46 -62,30 Z",
                     P["FOOT"], OUTLINE, 6) +
                path("M 0,0 L 52,0 L 58,36 C 50,48 22,54 -4,54 C 14,36 10,16 0,0 Z", P["FOOT_SH"], None, 0) +
                path("M -58,46 Q -2,58 54,46", "none", P["FOOT_SH"], 4))
    A.append(g(g(f'<g transform="translate(-72,804)">{sock}</g>', id=f"{uid}-sock-l") +
               g(f'<g transform="translate(72,804)">{sock}</g>', id=f"{uid}-sock-r"), id=f"{uid}-socks-back"))
    # oversized hoodie from behind: hood lump, no logo
    body = path("M -208,372 C -204,240 -150,156 -58,128 L -36,110 L 36,110 L 58,128 "
                "C 150,156 204,240 208,372 L 208,486 L -208,486 Z", P["HOODIE"], OUTLINE, 6)
    body += path("M 208,372 C 204,240 150,156 58,128 L 40,132 C 104,164 152,250 160,372 L 160,486 "
                 "L 208,486 Z", P["HOODIE_SH"], None, 0)
    body += path("M -208,474 L 208,474 L 208,500 L -208,500 Z", P["HOODIE_SH"], OUTLINE, 6)
    body += "".join(line(x, 480, x, 498, P["HOODIE_HI"], 3.5) for x in range(-190, 200, 26))
    A.append(g(body, id=f"{uid}-hoodie-back"))
    A.append(g(path("M -118,156 C -110,104 -54,86 0,86 C 54,86 110,104 118,156 "
                    "C 92,198 56,212 0,212 C -56,212 -92,198 -118,156 Z", P["HOODIE_SH"], OUTLINE, 6) +
               path("M -88,152 C -80,120 -44,108 0,108 C 44,108 80,120 88,152 "
                    "C 66,178 40,188 0,188 C -40,188 -66,178 -88,152 Z", P["HOODIE_HI"], OUTLINE, 5) +
               path("M -60,152 C -44,140 -20,160 0,148 C 20,160 44,140 60,152", "none", OUTLINE, 4, opacity=0.5),
               id=f"{uid}-hood-down"))
    if phone:
        arm = path("M 138,170 C 188,192 218,250 232,302 L 180,320 C 166,272 146,228 116,198 Z",
                   P["HOODIE"], OUTLINE, 6)
        fore = path("M 190,314 C 220,326 246,316 258,292 L 276,242 L 228,228 L 212,280 Z",
                    P["HOODIE_SH"], OUTLINE, 6)
        hand = ellipse(246, 252, 22, 27, P["HOODIE"] if who == "her" else P["SKIN"], OUTLINE, 6)
        phone_svg = g(rect(-27, -52, 54, 104, "#0D0F1C", rx=11, stroke=OUTLINE, sw=6) +
                      rect(-19, -42, 38, 76, f"url(#{uid}-screen)", rx=5, stroke=None, sw=None) +
                      circle(0, 42, 5, None, OUTLINE, 3.5),
                      id=f"{uid}-phone", transform="translate(252,234) rotate(10)")
        fingers = "" if who == "her" else "".join(
            ellipse(222, y, 8, 12, P["SKIN"], OUTLINE, 4.5) for y in (226, 242, 258, 273))
        A.append(g(arm + fore + hand + phone_svg + fingers, id=f"{uid}-phone-arm"))
        if glow:
            A.append(circle(252, 234, 124, f"url(#{uid}-glow)", None, 0))
    # wavy hair from behind with the claw clip
    A.append(g(path("M 0,-160 C -78,-160 -124,-104 -124,-34 C -128,-8 -140,10 -126,34 "
                    "C -136,58 -116,84 -96,96 C -98,122 -70,138 -48,132 C -40,152 -14,154 0,140 "
                    "C 14,154 40,152 48,132 C 70,138 98,122 96,96 C 116,84 136,58 126,34 "
                    "C 140,10 128,-8 124,-34 C 124,-104 78,-160 0,-160 Z", P["HAIR"], OUTLINE, 6) +
               path("M -62,-116 C -34,-140 10,-146 44,-128", "none", P["HAIR_HI"], 7) +
               path("M -92,-42 C -98,-10 -92,22 -80,48", "none", P["HAIR_HI"], 6) +
               path("M 76,-100 C 96,-80 104,-50 100,-24", "none", P["HAIR_HI"], 5) +
               path("M -8,-146 C -18,-84 -22,-12 -10,58", "none", P["HAIR_SH"], 5),
               id=f"{uid}-hair-back-head"))
    A.append(claw_clip(uid, x=46, y=-112, rot=-18))
    inner = (f"<defs>{''.join(D)}</defs>" if D else "") + "".join(A)
    return g(inner, id=f"{uid}-figure-back", transform=f"translate({cx},{cy}) scale({s})")
