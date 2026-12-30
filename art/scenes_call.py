"""Phone-screen scenes for THE NICER ONE, Episode 1 (lines 8-11)."""
from lib import *
from characters import *
from hall import BRASS, BRASS_HI, BRASS_SH, DOOR_TEAL, DOOR_TEAL_SH, WOOD_D
from scenes_phone import (screen_shell, call_ui, glyph_phone, avatar_face, mum_avatar, SCREEN)


# ---- line 8: you tap a call to Mum ---------------------------------------------
def s08_1():
    uid = "s08_1"
    c = []
    c.append(rect(44, 170, 992, 1620, "#121622", stroke=None, sw=None))
    c.append(ellipse(540, 760, 520, 480, "#18203A", None, 0))
    c.append(path("M 112,264 L 88,290 L 112,316", "none", CREAM, 9))
    c.append(text(120, 306, "Contacts", 46, CREAM, weight=600, anchor="start", opacity=0.8))
    c.append(mum_avatar(540, 700, 178, uid + "-mum", bg=TEAL_L, ring=CREAM, rsw=8))
    c.append(text(540, 1010, "Mum", 160, CREAM, font="Anton"))
    c.append(text(540, 1080, "mobile", 44, PHONE, weight=500, opacity=0.7))
    # tap ripples around the green call button
    c.append(circle(540, 1380, 168, "none", "#3E9C5A", 8, opacity=0.20))
    c.append(circle(540, 1380, 128, "none", "#3E9C5A", 9, opacity=0.45))
    c.append(circle(540, 1380, 98, "#3E9C5A", OUTLINE, 6))
    c.append(glyph_phone(540, 1380, 1.6, -100, CREAM))
    c.append(text(540, 1548, "Tap to call", 42, PHONE, weight=500, opacity=0.75))
    return screen_shell(uid, "".join(c), bg="#121622")


# ---- line 8: the call connects, Mum asks "Who is this?" -------------------------
def s08_2():
    uid = "s08_2"
    c = []
    c.append(rect(44, 170, 992, 1620, "#121622", stroke=None, sw=None))
    c.append(ellipse(540, 520, 560, 440, "#1A2440", None, 0))
    c.append(mum_avatar(540, 410, 126, uid + "-mum", bg=TEAL_L, ring=CREAM, rsw=8))
    c.append(text(540, 630, "Mum", 104, CREAM, font="Anton"))
    c.append(circle(468, 686, 10, "#3E9C5A", None, 0))
    c.append(text(496, 700, "Connected  00:02", 40, PHONE, weight=500, anchor="start", opacity=0.8))
    # cream speech bubble (sits above the 64% caption line)
    bubble = path("M 170,760 L 910,760 C 950,760 972,786 972,822 L 972,1000 C 972,1036 948,1060 910,1060 "
                  "L 460,1060 L 380,1146 L 404,1060 L 170,1060 C 132,1060 108,1036 108,1000 L 108,822 "
                  "C 108,786 132,760 170,760 Z", CREAM, OUTLINE, 6)
    bubble += text(540, 890, "WHO IS", 138, NIGHT0, font="Anton")
    bubble += text(540, 1020, "THIS?", 138, NIGHT0, font="Anton")
    c.append(g(bubble, id=f"{uid}-bubble"))
    # end-call button
    c.append(circle(540, 1600, 66, ALERT, OUTLINE, 5))
    c.append(glyph_phone(540, 1600, 1.2, 100, CREAM))
    return screen_shell(uid, "".join(c), bg="#121622")


# ---- line 9: the phone view follows her across the bedroom floor ---------------
def s09_1():
    uid = "s09_1"
    c = []
    # floor
    c.append(rect(44, 170, 992, 1620, "#232937", stroke=None, sw=None))
    vp = (540, 430)
    planks = []
    for bx in range(-900, 2100, 150):
        planks.append(f'<line x1="{bx}" y1="1790" x2="{vp[0] + (bx - vp[0]) * 0.30:.1f}" y2="560" '
                      f'stroke="#161B26" stroke-width="6"/>')
    for yy in (860, 1080, 1340, 1640):
        planks.append(f'<line x1="44" y1="{yy}" x2="1036" y2="{yy}" stroke="#161B26" stroke-width="4" opacity="0.7"/>')
    cid = f"{uid}-floorclip"
    c.append(f'<defs><clipPath id="{cid}"><rect x="44" y="170" width="992" height="1620"/></clipPath></defs>')
    c.append(g("".join(planks), clip_path=f"url(#{cid})"))
    # blanket corner at the top (she has just left the bed)
    c.append(path("M 44,170 L 1036,170 L 1036,420 C 860,470 700,430 540,460 C 380,490 200,450 44,500 Z",
                  "#437374", OUTLINE, 7))
    c.append(path("M 44,484 C 200,436 380,474 540,446 C 700,418 860,456 1036,408", "none", CREAM, 14))
    c.append(path("M 120,300 C 300,270 420,300 560,280 C 700,262 840,286 960,262", "none", "#5E9091", 8))
    # her legs from behind, black joggers, bare feet walking
    c.append(ellipse(540, 1400, 300, 70, "#0E121B", None, 0, opacity=0.55))
    legs = path("M 400,440 L 510,440 C 500,560 486,720 478,880 L 392,880 C 398,720 400,560 400,440 Z",
                HER["JOGGERS"], OUTLINE, 7)
    legs += path("M 574,440 L 684,440 C 690,560 696,700 700,850 L 614,850 C 606,700 586,560 574,440 Z",
                 HER["JOGGERS"], OUTLINE, 7)
    legs += path("M 400,440 L 446,440 C 440,600 428,760 420,880 L 392,880 C 398,720 400,560 400,440 Z",
                 HER["JOGGERS_SH"], None, 0)
    legs += path("M 574,440 L 620,440 C 630,600 642,740 648,850 L 614,850 C 606,700 586,560 574,440 Z",
                 HER["JOGGERS_SH"], None, 0)
    # cuffs
    legs += rect(386, 862, 98, 36, "#262938", rx=10, stroke=OUTLINE, sw=6)
    legs += rect(606, 832, 102, 36, "#262938", rx=10, stroke=OUTLINE, sw=6)
    legs += line(398, 880, 472, 880, "#40445A", 4) + line(618, 850, 696, 850, "#40445A", 4)
    c.append(g(legs, id=f"{uid}-legs"))
    # back heel (left, planted) and front foot (right, raised heel)
    fl = path("M 402,898 L 468,898 C 476,950 474,1000 456,1026 C 430,1052 388,1044 372,1010 "
              "C 360,982 376,940 402,898 Z", HER["FOOT"], OUTLINE, 7)
    fl += path("M 402,898 L 430,898 C 430,960 420,1010 404,1038 C 384,1040 366,1000 372,958 Z",
               HER["FOOT_SH"], None, 0)
    fl += path("M 380,930 C 392,958 420,966 456,952", "none", HER["FOOT_SH"], 5)
    c.append(g(fl, id=f"{uid}-foot-l", transform="translate(420,1010) scale(1.4) translate(-420,-960)"))
    fr = path("M 622,886 L 686,886 C 700,916 704,950 694,978 C 676,1010 620,1012 600,978 "
              "C 586,952 598,920 622,886 Z", HER["FOOT"], OUTLINE, 7)
    fr += path("M 622,886 L 652,886 C 654,930 642,972 622,1000 C 602,996 588,962 598,928 Z",
               HER["FOOT_SH"], None, 0)
    fr += path("M 606,922 C 622,952 654,958 692,940", "none", HER["FOOT_SH"], 5)
    c.append(g(fr, id=f"{uid}-foot-r", transform="translate(644,990) scale(1.4) rotate(-8 644 940) translate(-644,-940)"))
    c.append(call_ui(uid, "YOU", "00:16"))
    return screen_shell(uid, "".join(c), bg="#232937")


# ---- line 9: the brass handle on the screen -------------------------------------
def s09_2():
    uid = "s09_2"
    c = []
    c.append(rect(44, 170, 992, 1620, DOOR_TEAL, stroke=None, sw=None))
    # door panel grooves
    c.append(rect(150, 330, 780, 1160, DOOR_TEAL_SH, rx=20, stroke=OUTLINE, sw=7))
    c.append(path("M 176,1456 L 176,356 L 904,356", "none", "#4B7778", 8))
    c.append(rect(860, 340, 90, 1150, DOOR_TEAL_SH, stroke=None, sw=None, opacity=0.7))
    # brass rose and lever handle, large
    c.append(circle(540, 780, 150, BRASS, OUTLINE, 9))
    c.append(circle(540, 780, 104, BRASS_SH, OUTLINE, 7))
    c.append(circle(540, 780, 78, BRASS, OUTLINE, 6))
    c.append(path("M 540,760 L 250,820 C 214,828 210,884 248,878 L 540,832 Z", BRASS, OUTLINE, 8))
    c.append(path("M 258,842 L 520,790", "none", BRASS_HI, 8))
    c.append(circle(510, 790, 16, BRASS_HI, None, 0, opacity=0.7))
    # cool phone light across the brass
    c.append(ellipse(360, 720, 250, 190, PHONE, None, 0, opacity=0.12))
    c.append(call_ui(uid, "YOU", "00:18"))
    return screen_shell(uid, "".join(c), bg=DOOR_TEAL)


# ---- line 10: her face fills the screen -----------------------------------------
def _face_fill(uid, eyes):
    c = []
    c.append(rect(44, 170, 992, 1620, "#1A2132", stroke=None, sw=None))
    c.append(ellipse(540, 820, 620, 560, "#263047", None, 0))
    c.append(g(head(eyes, "smile", "neutral", 0, 0, 2.6, uid + "-h", who="her", hoodie=True),
               transform="translate(540, 800)"))
    c.append(call_ui(uid, "YOU", "00:20"))
    return screen_shell(uid, "".join(c), bg="#1A2132")


def s10_1():
    return _face_fill("s10_1", "open")


def s10_1_blink():
    return _face_fill("s10_1_blink", "closed")


# ---- line 11: macro on her mouth, speech bubble "COME BACK" ---------------------
def _mouth_macro(uid, bubble, eyes="open"):
    c = []
    c.append(rect(44, 170, 992, 1620, "#1A2132", stroke=None, sw=None))
    c.append(ellipse(540, 900, 760, 640, "#263047", None, 0))
    c.append(circle(540, 700, 640, HER["HAIR"], OUTLINE, 8))
    c.append(g(head(eyes, "o", "neutral", 0, 0, 4.4, uid + "-h", who="her", hoodie=False),
               transform="translate(540, 698)"))
    if bubble:
        b = path("M 220,300 L 860,300 C 902,300 926,326 926,362 L 926,520 C 926,556 902,580 860,580 "
                 "L 610,580 L 540,676 L 552,580 L 220,580 C 178,580 154,556 154,520 L 154,362 "
                 "C 154,326 178,300 220,300 Z", CREAM, OUTLINE, 7)
        b += text(540, 500, "COME BACK", 132, NIGHT0, font="Anton")
        c.append(g(b, id=f"{uid}-bubble"))
    return c


def s11_1():
    uid = "s11_1"
    c = _mouth_macro(uid, False)
    c.append(call_ui(uid, "YOU", "00:23"))
    return screen_shell(uid, "".join(c), bg="#1A2132")


def s11_1_blink():
    uid = "s11_1_blink"
    c = _mouth_macro(uid, False, eyes="closed")
    c.append(call_ui(uid, "YOU", "00:23"))
    return screen_shell(uid, "".join(c), bg="#1A2132")


def s11_2():
    uid = "s11_2"
    c = _mouth_macro(uid, True)
    c.append(call_ui(uid, "YOU", "00:24"))
    return screen_shell(uid, "".join(c), bg="#1A2132")
