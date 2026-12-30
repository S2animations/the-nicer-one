"""THE NICER ONE — profile view and phone prop (split from characters.py)."""
from lib import *
from characters import *


# ---- profile (facing right) -------------------------------------------------
def _profile_eye(kind, P, uid):
    if kind == "closed":
        out = path("M 28,-40 C 40,-30 56,-30 64,-40", "none", OUTLINE, 9)
        out += line(63, -42, 73, -48, OUTLINE, 6.5)
        out += path("M 34,-58 Q 48,-64 60,-56", "none", P["SKIN_SH"], 4.5)
        return out
    if kind == "wide":
        sclera = "M 28,-40 C 38,-58 58,-58 64,-40 C 58,-30 38,-28 28,-40 Z"
        gx, gy, ir, pr, hr = 51, -42, 8.4, 3.8, 2.8
    else:
        sclera = "M 29,-40 C 39,-51 57,-52 64,-40 C 57,-32 39,-31 29,-40 Z"
        gx, gy, ir, pr, hr = 51, -40, 8.6, 4.0, 2.8
        if kind == "left":
            gx, gy = 45, -40
    cid = f"{uid}-pclip"
    out = f'<defs><clipPath id="{cid}"><path d="{sclera}"/></clipPath></defs>'
    out += path(sclera, CREAM, OUTLINE, 5)
    out += g(circle(gx, gy, ir, P["IRIS"], OUTLINE, 2.5) + circle(gx, gy, pr, OUTLINE, None, 0) +
             circle(gx - hr, gy - hr * 0.8, hr, CREAM, None, 0), clip_path=f"url(#{cid})")
    if kind == "wide":
        out += path("M 27,-41 C 38,-60 59,-60 66,-41", "none", OUTLINE, 9)
        out += line(64, -45, 74, -51, OUTLINE, 6.5)
        out += path("M 36,-66 Q 50,-72 62,-64", "none", P["SKIN_SH"], 4.5)
    else:
        out += path("M 31,-40 C 39,-48 53,-49 61,-39", "none", OUTLINE, 8.5)
        out += line(63, -43, 73, -49, OUTLINE, 6.5)
        out += path("M 34,-60 Q 48,-66 60,-58", "none", P["SKIN_SH"], 4.5)
    return out


def figure_profile(cx=0, cy=0, s=1.0, uid="prof", who="you", facing="right", eyes="open",
                   mouth="neutral", brows="neutral", phone=True, glow=True, phone_y=40):
    P = pal(who)
    A, D = [], []
    if glow:
        D.append(rg(f"{uid}-glow", [(0, PHONE, 0.85), (0.42, PHONE, 0.34), (1, PHONE, 0)]))
        D.append(lg(f"{uid}-screen", [(0, "#EAF4FC"), (1, "#A9C9DF")], x1=0, y1=0, x2=0, y2=1))
    if glow and phone:
        A.append(circle(128, phone_y, 250, f"url(#{uid}-glow)", None, 0))
    # wavy hair behind
    A.append(g(path("M 30,-104 C 44,-116 36,-142 8,-150 C -40,-162 -92,-130 -98,-70 "
                    "C -102,-28 -98,32 -84,84 C -80,100 -62,104 -50,94 C -60,60 -66,20 -62,-8 "
                    "C -58,-32 -46,-52 -28,-64 C -12,-74 2,-86 8,-98 C 14,-108 22,-110 30,-104 Z",
                    P["HAIR"], OUTLINE, 6) +
               path("M -66,-118 C -42,-140 -12,-146 10,-140", "none", P["HAIR_HI"], 7) +
               path("M -92,-44 C -96,-12 -92,22 -82,50", "none", P["HAIR_HI"], 6),
               id=f"{uid}-hair-profile"))
    # oversized hoodie torso + down hood
    A.append(g(path("M -200,360 C -194,250 -142,172 -62,128 C -30,112 30,110 58,128 "
                    "C 104,154 138,236 146,360 Z", P["HOODIE"], OUTLINE, 6) +
               path("M 146,360 C 138,236 104,154 58,128 L 44,134 C 90,164 120,248 126,360 Z",
                    P["HOODIE_SH"], None, 0) +
               path("M -74,132 C -40,148 8,150 46,136 L 52,152 C 12,168 -44,166 -82,146 Z",
                    P["HOODIE_HI"], OUTLINE, 6) +
               path("M -150,160 C -112,124 -56,112 -24,124 C -58,146 -96,172 -118,208 Z",
                    P["HOODIE_SH"], OUTLINE, 6),
               id=f"{uid}-hoodie-profile"))
    # neck
    A.append(g(path("M -26,78 L -40,128 C -16,146 22,150 46,142 L 44,88 Z", P["SKIN"], OUTLINE, 6) +
               path("M -24,86 L -34,116 Q -4,132 24,128 L 40,100 Z", P["SKIN_SH"], None, 0),
               id=f"{uid}-neck-profile"))
    # head in profile
    face = path("M 30,-104 C 56,-98 72,-80 72,-56 C 72,-44 66,-36 66,-24 C 66,-14 70,-6 78,2 "
                "C 86,10 96,18 94,26 C 92,32 82,32 72,28 C 68,34 76,38 80,42 C 82,46 78,48 74,50 "
                "C 80,52 84,58 80,66 C 76,76 70,84 56,88 C 34,96 6,96 -16,88 C -44,78 -62,50 -68,20 "
                "C -74,-24 -72,-70 -48,-96 C -28,-116 2,-118 30,-104 Z", P["SKIN"], OUTLINE, 6)
    face += path("M 30,-102 C 54,-96 70,-78 71,-56 C 60,-74 40,-84 18,-80 C 2,-76 -10,-64 -18,-50 "
                 "C -34,-70 -46,-86 -48,-94 C -28,-114 2,-116 30,-102 Z", P["SKIN_SH"], None, 0)
    face += path("M -62,48 C -46,72 -18,90 22,92 C -6,86 -30,66 -44,42 Z", P["SKIN_SH"], None, 0)
    face += ellipse(40, 14, 12, 7.5, P["BLUSH"], None, 0, opacity=0.65)
    face += path("M 80,24 Q 86,27 90,23", "none", OUTLINE, 4)
    A.append(g(face, id=f"{uid}-face-profile"))
    A.append(g(ellipse(-14, 2, 13, 19, P["SKIN"], OUTLINE, 6) +
               path("M -18,-8 Q -6,-2 -12,12", "none", P["SKIN_SH"], 4), id=f"{uid}-ear-profile"))
    bmap = {"neutral": "M 24,-64 Q 46,-74 66,-64", "raised": "M 24,-70 Q 46,-86 66,-72",
            "worried": "M 22,-56 Q 42,-62 62,-74"}
    A.append(g(path(bmap[brows], "none", P["BROW"], 10), id=f"{uid}-brows-{brows}"))
    A.append(g(_profile_eye(eyes, P, uid), id=f"{uid}-eyes-{eyes}"))
    if mouth == "neutral":
        m = path("M 66,46 Q 76,50 84,44", "none", OUTLINE, 6.5)
    elif mouth == "o":
        m = ellipse(75, 46, 7, 8.5, P["MOUTH_IN"], OUTLINE, 5.5)
        m += ellipse(75, 50, 3.8, 2.8, "#8E3B3F", None, 0)
    elif mouth == "smile":
        m = path("M 60,44 Q 74,58 88,44 Q 74,48 60,44 Z", P["MOUTH_IN"], OUTLINE, 5.5)
        m += path("M 64,46 Q 74,52 84,46 L 82,50 Q 74,54 66,50 Z", P["TEETH"], None, 0)
    else:  # too_wide
        m = path("M 52,42 Q 72,62 92,40 Q 84,74 68,74 Q 56,72 52,42 Z", P["MOUTH_IN"], OUTLINE, 6.5)
        m += path("M 56,46 Q 72,58 88,44 L 86,52 Q 72,64 58,54 Z", P["TEETH"], None, 0)
        m += path("M 50,42 Q 44,36 46,28", "none", OUTLINE, 5.5)
    A.append(g(m, id=f"{uid}-mouth-{mouth.replace('_', '-')}"))
    A.append(claw_clip(uid, x=-58, y=-92, rot=-28))
    if phone:
        # upper arm and forearm raised, holding the phone in front of the face
        arm = path("M -10,360 C 2,270 18,180 44,104 L 104,120 C 98,190 100,266 108,360 Z",
                   P["HOODIE"], OUTLINE, 6)
        arm += path("M 44,104 L 104,120 L 102,136 L 42,122 Z", P["HOODIE_SH"], OUTLINE, 5)
        fore = path("M 64,118 C 76,92 100,80 126,84 L 132,130 C 112,136 96,142 84,152 Z",
                    P["HOODIE"], OUTLINE, 6)
        A.append(g(arm + fore, id=f"{uid}-arm"))
        ph = rect(-28, -50, 56, 100, "#0D0F1C", rx=12, stroke=OUTLINE, sw=6)
        ph += rect(-20, -40, 40, 74, f"url(#{uid}-screen)", rx=5, stroke=None, sw=None)
        A.append(g(ph, id=f"{uid}-phone-profile", transform=f"translate(138,{phone_y}) rotate(4)"))
        if who == "her":
            hand = ellipse(100, 112, 26, 20, P["HOODIE"], OUTLINE, 6, transform="rotate(-24 100 112)")
        else:
            hand = ellipse(104, 108, 22, 20, P["SKIN"], OUTLINE, 6, transform="rotate(-24 104 108)")
            hand += "".join(ellipse(118 + i * 7, 98 - i * 2, 7, 11, P["SKIN"], OUTLINE, 4.5,
                                    transform=f"rotate(20 {118 + i * 7} {98 - i * 2})") for i in range(4))
        A.append(g(hand, id=f"{uid}-hand-profile"))
    inner = (f"<defs>{''.join(D)}</defs>" if D else "") + "".join(A)
    wrap = "" if facing == "right" else "scale(-1,1)"
    tf = f"translate({cx},{cy}) scale({s}) {wrap}".strip()
    return g(inner, id=f"{uid}-figure-profile", transform=tf)


# ---- phone / caller-card props (shared) --------------------------------------
def phone_frame(x, y, w, h, uid, screen_fill="#0D0F1C", rx=None):
    rx = rx if rx is not None else round(w * 0.13)
    frame = rect(x - 16, y - 16, w + 32, h + 32, "#0D0F1C", rx=rx + 14, stroke=OUTLINE, sw=6)
    frame += rect(x, y, w, h, screen_fill, rx=rx, stroke=None, sw=None)
    return frame
