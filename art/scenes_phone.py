"""Phone-screen scenes for THE NICER ONE, Episode 1 (lines 1-7).

Every scene returns the inner SVG for a 1080x1920 frame. The phone screen sits
inside a dark rounded frame (#0D0F1C). No app names, no real logos.
"""
from lib import *
from characters import *
from hall import BRASS, BRASS_HI, BRASS_SH, DOOR_TEAL, DOOR_TEAL_SH

SCREEN = (44, 170, 992, 1620)  # x, y, w, h of the lit screen inside the frame
SCR_RX = 72


def screen_shell(uid, content, bg="#0E1220"):
    x, y, w, h = SCREEN
    out = rect(0, 0, W, H, NIGHT0, stroke=None, sw=None)
    out += rect(x - 12, y - 12, w + 24, h + 24, "#0D0F1C", rx=SCR_RX + 12, stroke=OUTLINE, sw=6)
    out += rect(x, y, w, h, bg, rx=SCR_RX, stroke=None, sw=None)
    cid = f"{uid}-scrclip"
    out += f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{SCR_RX}"/></clipPath></defs>'
    out += g(content, clip_path=f"url(#{cid})")
    out += rect(x, y, w, h, "none", rx=SCR_RX, stroke=OUTLINE, sw=6)
    return out


def glyph_phone(cx, cy, s=1.0, rot=0, fill=CREAM):
    body = path("M -34,-4 Q 0,-40 34,-4", "none", fill, 15)
    body += rect(-50, -18, 30, 38, fill, rx=10, stroke=None, sw=None)
    body += rect(20, -18, 30, 38, fill, rx=10, stroke=None, sw=None)
    return g(body, transform=f"translate({cx},{cy}) rotate({rot}) scale({s})")


def call_ui(uid, label="YOU", timer="00:04"):
    out = rect(90, 216, 330, 84, "#0D0F1C", rx=42, stroke=None, sw=None, opacity=0.82)
    out += circle(136, 258, 14, ALERT, None, 0)
    out += text(166, 271, label, 40, CREAM, weight=700, anchor="start")
    out += rect(680, 216, 300, 84, "#0D0F1C", rx=42, stroke=None, sw=None, opacity=0.82)
    out += text(830, 271, timer, 40, PHONE, weight=600)
    # bottom call bar
    out += circle(540, 1692, 48, ALERT, OUTLINE, 5)
    out += line(518, 1675, 562, 1709, CREAM, 9) + line(562, 1675, 518, 1709, CREAM, 9)
    out += circle(310, 1692, 44, "#232838", OUTLINE, 5) + path("M 292,1684 L 306,1692 L 322,1678", "none", CREAM, 7)
    out += circle(770, 1692, 44, "#232838", OUTLINE, 5) + circle(770, 1692, 13, CREAM, None, 0)
    return out


def avatar_face(cx, cy, r, uid, who="you", eyes="open", mouth="neutral", brows="neutral",
                bg=TEAL, ring=OUTLINE, rsw=6):
    cid = f"{uid}-avclip"
    inner = rect(cx - r, cy - r, 2 * r, 2 * r, bg, stroke=None, sw=None)
    inner += circle(cx, cy + r * 0.05, r * 1.0, "#2C4C4F", None, 0)
    inner += head(eyes, mouth, brows, cx, cy + r * 0.20, r / 200.0, uid + "-av", who=who, hoodie=True)
    out = f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
    out += g(inner, clip_path=f"url(#{cid})")
    if ring:
        out += circle(cx, cy, r, "none", ring, rsw)
    return out


def mum_avatar(cx, cy, r, uid="mum", bg=TEAL_L, ring=OUTLINE, rsw=6):
    cid = f"{uid}-mclip"
    inner = rect(cx - r, cy - r, 2 * r, 2 * r, bg, stroke=None, sw=None)
    inner += circle(cx, cy, r * 0.95, "#55807F", None, 0)
    # shoulders
    inner += path(f"M {cx - r * 0.98},{cy + r * 1.05} C {cx - r * 0.92},{cy + r * 0.46} "
                  f"{cx - r * 0.42},{cy + r * 0.34} {cx},{cy + r * 0.34} "
                  f"C {cx + r * 0.42},{cy + r * 0.34} {cx + r * 0.92},{cy + r * 0.46} "
                  f"{cx + r * 0.98},{cy + r * 1.05} Z", "#17212B", None, 0)
    # neck
    inner += rect(cx - r * 0.13, cy + r * 0.08, r * 0.26, r * 0.34, "#17212B", stroke=None, sw=None)
    # short bob hair
    inner += path(f"M {cx - r * 0.43},{cy + r * 0.30} C {cx - r * 0.54},{cy - r * 0.10} "
                  f"{cx - r * 0.38},{cy - r * 0.50} {cx},{cy - r * 0.50} "
                  f"C {cx + r * 0.38},{cy - r * 0.50} {cx + r * 0.54},{cy - r * 0.10} "
                  f"{cx + r * 0.43},{cy + r * 0.30} C {cx + r * 0.30},{cy + r * 0.42} "
                  f"{cx + r * 0.28},{cy + r * 0.20} {cx + r * 0.27},{cy + r * 0.04} "
                  f"L {cx - r * 0.27},{cy + r * 0.04} C {cx - r * 0.28},{cy + r * 0.20} "
                  f"{cx - r * 0.30},{cy + r * 0.42} {cx - r * 0.43},{cy + r * 0.30} Z", "#141C26", None, 0)
    # face silhouette (soft, no features)
    inner += ellipse(cx, cy - r * 0.10, r * 0.26, r * 0.32, "#243441", None, 0)
    out = f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
    out += g(inner, clip_path=f"url(#{cid})")
    if ring:
        out += circle(cx, cy, r, "none", ring, rsw)
    return out


# ---- line 1: incoming call card ---------------------------------------------
def s01_1():
    uid = "s01_1"
    c = []
    c.append(rect(0, 0, W, H, NIGHT0, stroke=None, sw=None))
    # screen glow behind
    c.append(rect(40, 166, 1000, 1628, "#1A2233", rx=84, stroke=None, sw=None))
    c.append(rect(44, 170, 992, 1620, "none", rx=SCR_RX, stroke=None, sw=None))
    inner = rect(44, 170, 992, 1620, "#141A2A", stroke=None, sw=None)
    # soft light pool behind the photo
    inner += ellipse(540, 860, 470, 470, "#1D2740", None, 0)
    inner += text(540, 306, "Incoming call", 46, PHONE, weight=600, opacity=0.8)
    inner += text(540, 524, "You", 190, CREAM, font="Anton")
    inner += text(540, 600, "mobile", 42, PHONE, weight=500, opacity=0.7)
    # ringing arcs around the photo
    for rr, op in ((352, 0.22), (420, 0.13), (492, 0.07)):
        inner += circle(540, 920, rr, "none", PHONE, 8, opacity=op)
    inner += avatar_face(540, 920, 280, uid, who="you", eyes="open", mouth="neutral", brows="raised",
                         bg=TEAL, ring=CREAM, rsw=10)
    # buttons
    inner += circle(330, 1560, 92, "#232838", OUTLINE, 6)
    inner += circle(330, 1560, 80, ALERT, OUTLINE, 5)
    inner += glyph_phone(330, 1560, 1.5, 100, CREAM)
    inner += circle(750, 1560, 92, "#232838", OUTLINE, 6)
    inner += circle(750, 1560, 80, "#3E9C5A", OUTLINE, 5)
    inner += glyph_phone(750, 1560, 1.5, -100, CREAM)
    inner += text(330, 1700, "Decline", 40, PHONE, weight=500, opacity=0.8)
    inner += text(750, 1700, "Accept", 40, PHONE, weight=500, opacity=0.8)
    c.append(screen_shell(uid, inner, bg="#141A2A"))
    return "".join(c)


# ---- line 1: hand gripping the phone, lit from below -------------------------
def s01_2():
    uid = "s01_2"
    D = [rg(f"{uid}-glow", [(0, PHONE, 0.75), (0.4, PHONE, 0.28), (1, PHONE, 0)]),
         lg(f"{uid}-screen", [(0, "#EAF4FC"), (1, "#9CC0DA")], x1=0, y1=0, x2=0, y2=1)]
    out = [f"<defs>{''.join(D)}</defs>"]
    out.append(rect(0, 0, W, H, "#0A0C12", stroke=None, sw=None))
    # cold light rising from the screen
    out.append(ellipse(520, 740, 640, 800, f"url(#{uid}-glow)", None, 0))
    # phone, tilted, screen facing us
    ph = rect(-160, -320, 320, 640, "#0D0F1C", rx=44, stroke=OUTLINE, sw=8)
    ph += rect(-138, -292, 276, 564, f"url(#{uid}-screen)", rx=26, stroke=None, sw=None)
    ph += rect(-96, -256, 192, 64, "#E6F1FA", rx=20, stroke=None, sw=None, opacity=0.6)
    ph += circle(0, -150, 78, "#FFFFFF", None, 0, opacity=0.38)
    ph += rect(-70, 200, 140, 34, "#E6F1FA", rx=17, stroke=None, sw=None, opacity=0.5)
    out.append(g(ph, transform="translate(520, 700) rotate(-6)"))
    skin, skin_sh = YOU["SKIN"], YOU["SKIN_SH"]
    hood = YOU["HOODIE"]
    # oversized hoodie cuff and forearm coming from the bottom right
    sleeve = path("M 600,1920 C 616,1700 660,1520 760,1400 L 1024,1490 C 980,1650 976,1800 1004,1920 Z",
                  hood, OUTLINE, 7)
    sleeve += path("M 760,1400 L 1024,1490 C 1010,1540 994,1600 982,1660 C 940,1560 860,1480 760,1440 Z",
                   YOU["HOODIE_SH"], None, 0)
    sleeve += f'<g transform="translate(856,1436) rotate(18)">' + \
              rect(-180, -40, 360, 80, YOU["HOODIE_SH"], rx=26, stroke=OUTLINE, sw=6) + \
              "".join(line(-150 + k * 36, -30, -150 + k * 36, 30, YOU["HOODIE_HI"], 5) for k in range(9)) + '</g>'
    out.append(g(sleeve, id=f"{uid}-sleeve"))
    # palm behind the lower half of the phone
    hand = path("M 600,1190 C 566,1070 606,960 686,930 C 786,900 870,962 890,1082 "
                "C 912,1220 866,1380 780,1446 C 700,1490 628,1400 600,1190 Z", skin, OUTLINE, 7)
    hand += path("M 742,950 C 820,980 876,1050 890,1082 C 912,1220 866,1380 780,1446 "
                 "C 820,1340 846,1180 810,1020 Z", skin_sh, None, 0)
    hand += path("M 648,1020 C 690,986 750,980 800,1006", "none", skin_sh, 6)
    out.append(g(hand, id=f"{uid}-palm"))
    # four fingers wrapping the right edge of the phone
    for i, y in enumerate((548, 648, 748, 846)):
        f = rect(636, y, 216, 80, skin, rx=40, stroke=OUTLINE, sw=7)
        f += rect(760, y + 10, 78, 60, skin_sh, rx=30, stroke=None, sw=None)
        f += path(f"M 668,{y + 60} Q 716,{y + 44} 752,{y + 58}", "none", skin_sh, 5)
        out.append(g(f, transform=f"rotate({-7 - i * 2} 636 {y + 40})", id=f"{uid}-finger-{i}"))
    # thumb on the lower left of the phone
    th = rect(-124, -46, 248, 92, skin, rx=46, stroke=OUTLINE, sw=7)
    th += ellipse(104, 0, 36, 46, skin, OUTLINE, 6)
    th += path("M -96,18 Q -20,40 60,18", "none", skin_sh, 5)
    th += rect(-130, 10, 250, 40, skin_sh, rx=20, stroke=None, sw=None, opacity=0.35)
    out.append(g(th, transform="translate(474,1066) rotate(-26)", id=f"{uid}-thumb"))
    # light catching the edges
    out.append(path("M 600,1210 C 580,1100 612,996 680,956", "none", "#FFFFFF", 6, opacity=0.25))
    out.append(path("M 646,590 C 630,640 628,700 640,760", "none", "#FFFFFF", 5, opacity=0.22))
    return "".join(out)


# ---- line 2: the call connects, bedroom from the bed -------------------------
def _bed_feed(uid, eyes, mouth, brows, head_scale, head_xy, rot, blanket_y, timer, spread=True):
    c = []
    c.append(rect(44, 170, 992, 1620, "#1B2233", stroke=None, sw=None))
    # wall shadow band
    c.append(rect(44, 170, 992, 190, "#141A28", stroke=None, sw=None))
    # headboard
    c.append(rect(110, 430, 860, 430, "#2B3245", rx=26, stroke=OUTLINE, sw=6))
    c.append(rect(146, 466, 788, 358, "#222A3B", rx=16, stroke=OUTLINE, sw=5))
    # pillow
    c.append(path("M 180,700 C 190,610 320,560 540,560 C 760,560 890,610 900,700 "
                  "C 910,800 760,830 540,830 C 320,830 170,800 180,700 Z", "#9FB0C4", OUTLINE, 6))
    c.append(path("M 200,700 C 230,770 360,800 540,800 C 740,800 870,760 886,706 "
                  "C 850,790 720,830 540,830 C 340,830 210,800 200,700 Z", "#7E90A8", None, 0))
    # hair spread on the pillow
    if spread:
        c.append(path("M 330,560 C 270,590 240,660 260,720 C 300,690 330,640 370,610 Z",
                      HER["HAIR"], OUTLINE, 6))
        c.append(path("M 750,560 C 810,590 840,660 820,720 C 780,690 750,640 710,610 Z",
                      HER["HAIR"], OUTLINE, 6))
        c.append(path("M 420,520 C 470,490 610,490 660,520 C 620,556 460,556 420,520 Z",
                      HER["HAIR"], OUTLINE, 6))
    hx, hy = head_xy
    c.append(g(head(eyes, mouth, brows, 0, 0, head_scale, uid + "-h", who="her", hoodie=False),
               transform=f"translate({hx},{hy}) rotate({rot})"))
    # blanket pulled up to her chin
    by = blanket_y
    c.append(path(f"M 44,{by + 40} C 180,{by - 40} 340,{by - 6} 540,{by} C 740,{by + 6} 900,{by - 44} 1036,{by + 30} "
                  f"L 1036,1790 L 44,1790 Z", "#437374", OUTLINE, 7))
    c.append(path(f"M 760,{by + 4} C 860,{by - 14} 960,{by - 6} 1036,{by + 30} L 1036,1790 L 820,1790 "
                  f"C 830,1400 810,900 760,{by + 4} Z", "#2F5556", None, 0))
    # cream blanket rim
    c.append(path(f"M 44,{by + 40} C 180,{by - 40} 340,{by - 6} 540,{by} C 740,{by + 6} 900,{by - 44} 1036,{by + 30}",
                  "none", CREAM, 12))
    c.append(path(f"M 120,{by + 250} C 300,{by + 200} 420,{by + 300} 620,{by + 250} C 760,{by + 216} 900,{by + 260} 1000,{by + 300}",
                  "none", "#5E9091", 8))
    c.append(path(f"M 160,{by + 520} C 360,{by + 470} 520,{by + 580} 760,{by + 520}", "none", "#5E9091", 8))
    c.append(path(f"M 220,{by + 800} C 420,{by + 750} 640,{by + 850} 900,{by + 790}", "none", "#2F5556", 9))
    # her hand holding the blanket edge (sleeve pulled over the hand)
    c.append(g(ellipse(0, 0, 84, 58, HER["HOODIE"], OUTLINE, 7) +
               path("M -58,-8 Q 0,26 58,-8", "none", HER["HOODIE_SH"], 6) +
               path("M -70,18 Q 0,46 70,18", "none", HER["HOODIE_SH"], 5) +
               rect(-60, -74, 120, 46, HER["HOODIE_SH"], rx=18, stroke=OUTLINE, sw=6),
               id=f"{uid}-hand", transform=f"translate(700,{by - 8}) rotate(-12)"))
    c.append(call_ui(uid, "YOU", timer))
    return screen_shell(uid, "".join(c), bg="#1B2233")


def s02_1():
    return _bed_feed("s02_1", "closed", "neutral", "neutral", 1.55, (540, 560), -14, 726, "00:03")


def s02_2():
    uid = "s02_2"
    c = []
    c.append(rect(44, 170, 992, 1620, "#1B2233", stroke=None, sw=None))
    # pillow around the huge closed eyes
    c.append(ellipse(540, 900, 720, 520, "#9FB0C4", OUTLINE, 7))
    c.append(path("M 120,1180 C 340,1300 760,1300 980,1160 L 980,1440 L 120,1440 Z", "#7E90A8", None, 0))
    # dark hair around the face
    c.append(circle(540, 940, 520, HER["HAIR"], OUTLINE, 8))
    # face close-up: eyes closed
    c.append(g(head("closed", "neutral", "neutral", 0, 0, 3.4, uid + "-h", who="her", hoodie=False),
               transform="translate(540, 926)"))
    c.append(path("M 300,440 C 420,380 660,380 780,440", "none", HER["HAIR"], 60))
    c.append(call_ui(uid, "YOU", "00:05"))
    return screen_shell(uid, "".join(c), bg="#1B2233")


# ---- line 4: eyes snap open, too-wide smile (on screen) ----------------------
def s04_1a():
    return _bed_feed("s04_1a", "closed", "neutral", "neutral", 1.8, (540, 500), 0, 790, "00:07", spread=False)


def s04_1():
    return _bed_feed("s04_1", "wide", "too_wide", "raised", 1.8, (540, 500), 0, 790, "00:08", spread=False)


def s04_1_blink():
    return _bed_feed("s04_1_blink", "closed", "too_wide", "raised", 1.8, (540, 500), 0, 790, "00:08", spread=False)


# ---- line 5: her lips move (on screen) ---------------------------------------
def _lips_macro(uid, eyes="open"):
    c = []
    c.append(rect(44, 170, 992, 1620, "#1A2132", stroke=None, sw=None))
    c.append(ellipse(540, 760, 760, 620, "#2A3448", None, 0))
    # her hair framing the close-up
    c.append(circle(540, 660, 560, HER["HAIR"], OUTLINE, 8))
    c.append(g(head(eyes, "o", "raised", 0, 0, 3.0, uid + "-h", who="her", hoodie=False),
               transform="translate(540, 808)"))
    c.append(call_ui(uid, "YOU", "00:11"))
    return screen_shell(uid, "".join(c), bg="#1A2132")


def s05_1():
    return _lips_macro("s05_1", "open")


def s05_1_blink():
    return _lips_macro("s05_1_blink", "closed")


# ---- line 5: her pale hand slides out from under the blanket ------------------
def s05_2():
    uid = "s05_2"
    c = []
    # sheet
    c.append(rect(44, 170, 992, 1620, "#9FB0C4", stroke=None, sw=None))
    c.append(path("M 44,170 L 620,170 C 640,520 560,780 420,1010 C 300,1200 150,1330 44,1380 Z",
                  "#7E90A8", None, 0))
    # blanket fold across the left
    c.append(path("M 44,170 L 760,170 C 740,360 600,560 420,700 C 280,806 140,880 44,900 Z",
                  "#437374", OUTLINE, 7))
    c.append(path("M 44,240 C 200,214 380,240 560,330 C 420,420 220,470 44,500 Z", "#2F5556", None, 0))
    c.append(path("M 44,900 C 140,880 280,806 420,700 C 600,560 740,360 760,170", "none", CREAM, 14))
    c.append(path("M 150,760 C 320,640 480,500 560,380", "none", "#5E9091", 8))
    # creases on the sheet
    c.append(path("M 560,1020 C 660,990 760,1000 860,1040", "none", "#8DA3B9", 7))
    c.append(path("M 480,1200 C 640,1160 800,1170 980,1220", "none", "#8DA3B9", 7))
    # her arm: hoodie sleeve, hand hidden in the cuff, sliding out to the right
    arm = [path("M 470,640 C 560,610 680,640 780,730 C 830,776 850,840 820,884 C 790,924 720,916 660,880 "
                "C 580,832 500,790 430,770 Z", HER["HOODIE"], OUTLINE, 8),
           path("M 470,700 C 560,724 640,770 720,830 C 760,860 790,880 820,884 C 790,924 720,916 660,880 "
                "C 580,832 500,790 430,770 Z", HER["HOODIE_SH"], None, 0),
           path("M 520,660 C 600,656 690,698 760,762", "none", HER["HOODIE_HI"], 8)]
    # ribbed cuff
    cuff = rect(-56, -58, 112, 116, HER["HOODIE_SH"], rx=30, stroke=OUTLINE, sw=7)
    cuff += "".join(line(-34 + i * 17, -50, -34 + i * 17, 50, HER["HOODIE_HI"], 5) for i in range(5))
    arm.append(g(cuff, transform="translate(824, 812) rotate(38)"))
    # sleeve-over-hand tip
    tip = ellipse(0, 0, 62, 74, HER["HOODIE"], OUTLINE, 7)
    tip += path("M -40,-16 Q 0,14 40,-16", "none", HER["HOODIE_SH"], 6)
    tip += path("M -46,14 Q 0,40 46,14", "none", OUTLINE, 5, opacity=0.5)
    arm.append(g(tip, transform="translate(926, 902) rotate(28)"))
    c.append(g("".join(arm), id=f"{uid}-arm"))
    c.append(call_ui(uid, "YOU", "00:13"))
    return screen_shell(uid, "".join(c), bg="#9FB0C4")


# ---- line 6: Mum's text --------------------------------------------------------
def s06_1():
    uid = "s06_1"
    c = []
    c.append(rect(44, 170, 992, 1620, "#0E1220", stroke=None, sw=None))
    c.append(ellipse(540, 1050, 560, 520, "#18203A", None, 0))
    # lock-screen clock
    c.append(text(540, 830, "2:47", 210, CREAM, font="Anton"))
    c.append(text(540, 900, "AM", 54, PHONE, weight=600, opacity=0.75))
    # message banner drops from the top
    ban = rect(78, 244, 924, 224, "#2A3040", rx=44, stroke=OUTLINE, sw=6)
    ban += rect(86, 252, 908, 208, "#303748", rx=38, stroke=None, sw=None)
    ban += mum_avatar(186, 356, 62, uid + "-mum", bg=TEAL_L)
    ban += text(276, 336, "Mum", 52, CREAM, weight=700, anchor="start")
    ban += text(960, 336, "now", 36, PHONE, weight=500, anchor="end", opacity=0.65)
    ban += text(276, 404, "Thanks for dinner, love.", 40, CREAM, weight=500, anchor="start", opacity=0.92)
    ban += text(276, 452, "You were so\u2026", 40, PHONE, weight=500, anchor="start", opacity=0.8)
    c.append(g(ban, id=f"{uid}-banner"))
    c.append(text(540, 1240, "1 new message", 40, PHONE, weight=500, opacity=0.55))
    c.append(circle(540, 1640, 10, CREAM, None, 0, opacity=0.5))
    return screen_shell(uid, "".join(c), bg="#0E1220")


def s06_2():
    uid = "s06_2"
    c = []
    c.append(rect(44, 170, 992, 1620, "#121622", stroke=None, sw=None))
    # header
    c.append(path("M 112,264 L 88,290 L 112,316", "none", CREAM, 9))
    c.append(mum_avatar(178, 290, 40, uid + "-mumh", bg=TEAL_L))
    c.append(text(240, 306, "Mum", 54, CREAM, weight=700, anchor="start"))
    c.append(line(44, 372, 1036, 372, "#262D3E", 5))
    # message bubble (cream)
    b = path("M 124,470 L 860,470 C 900,470 920,496 920,530 L 920,880 C 920,916 896,940 860,940 "
             "L 760,940 L 700,1010 L 716,940 L 124,940 C 90,940 70,916 70,880 L 70,530 "
             "C 70,496 90,470 124,470 Z", CREAM, OUTLINE, 6)
    b += text(130, 596, "Thanks for dinner,", 62, NIGHT0, weight=700, anchor="start")
    b += text(130, 690, "love. You were so", 62, NIGHT0, weight=700, anchor="start")
    b += text(130, 784, "much nicer tonight.", 62, NIGHT0, weight=700, anchor="start")
    c.append(g(b, id=f"{uid}-bubble"))
    c.append(text(100, 1070, "Mum  \u00b7  2:47 AM", 38, PHONE, weight=500, anchor="start", opacity=0.65))
    # reply field at the bottom (no app icon)
    c.append(rect(96, 1596, 720, 88, "#232838", rx=44, stroke=OUTLINE, sw=4))
    c.append(text(138, 1652, "Message", 40, PHONE, weight=500, anchor="start", opacity=0.5))
    c.append(circle(908, 1640, 50, TEAL, OUTLINE, 5))
    c.append(path("M 884,1640 L 932,1640 M 912,1620 L 932,1640 L 912,1660", "none", CREAM, 8))
    return screen_shell(uid, "".join(c), bg="#121622")


# ---- line 7: calendar card, Tuesday to Friday blank ---------------------------
def s07_1():
    uid = "s07_1"
    c = []
    c.append(rect(44, 170, 992, 1620, "#121622", stroke=None, sw=None))
    c.append(text(100, 356, "This week", 68, CREAM, weight=700, anchor="start"))
    c.append(text(100, 420, "No entries.", 40, PHONE, weight=500, anchor="start", opacity=0.6))
    days = ("TUE", "WED", "THU", "FRI")
    for i, d in enumerate(days):
        cx = 84 + i * 226
        c.append(text(cx + 105, 560, d, 44, PHONE, weight=700, opacity=0.85))
        cell = rect(cx, 600, 210, 420, "#1E2536", rx=30, stroke=OUTLINE, sw=5)
        cell += rect(cx + 14, 614, 182, 60, "#262E43", rx=18, stroke=None, sw=None)
        cell += text(cx + 105, 900, "?", 190, "#8794AE", font="Anton")
        c.append(g(cell, id=f"{uid}-cell-{i}"))
        c.append(text(cx + 105, 1090, "?", 60, "#5D6A84", font="Anton"))
    # small red pin marking the week
    c.append(circle(960, 350, 16, ALERT, OUTLINE, 4))
    return screen_shell(uid, "".join(c), bg="#121622")


def s07_2():
    uid = "s07_2"
    c = []
    c.append(rect(44, 170, 992, 1620, "#121622", stroke=None, sw=None))
    # huge blank Tuesday tile
    c.append(rect(116, 470, 848, 960, "#1E2536", rx=64, stroke=OUTLINE, sw=8))
    c.append(rect(150, 504, 780, 116, "#262E43", rx=32, stroke=None, sw=None))
    c.append(text(540, 590, "TUE", 80, PHONE, weight=800))
    c.append(text(540, 1250, "?", 620, "#8794AE", font="Anton"))
    c.append(text(540, 1600, "Nothing. Since Tuesday.", 46, PHONE, weight=500, opacity=0.6))
    return screen_shell(uid, "".join(c), bg="#121622")
