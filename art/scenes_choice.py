"""Line 14: the choice card for THE NICER ONE, Episode 1."""
from lib import *
from characters import *

A_CARD = (90, 560, 900, 240)
VS_C = (540, 870, 86)
B_CARD = (90, 980, 900, 240)
BAN = (90, 1330, 900, 200)


def _scaled(content, box, s):
    cx, cy = box[0] + box[2] / 2.0, box[1] + box[3] / 2.0
    return g(content, transform=f"translate({cx},{cy}) scale({s}) translate({-cx},{-cy})")


def _card(x, y, w, h, fill, letter, label, tcol):
    out = rect(x, y + 14, w, h, "#07090E", rx=44, stroke=None, sw=None, opacity=0.6)
    out += rect(x, y, w, h, fill, rx=44, stroke=OUTLINE, sw=8)
    out += rect(x + 12, y + 12, w - 24, 26, "#FFFFFF", rx=13, stroke=None, sw=None, opacity=0.16)
    # letter badge
    out += circle(x + 92, y + h / 2, 62, "#0D0F1C", OUTLINE, 6)
    out += text(x + 92, y + h / 2 + 36, letter, 96, CREAM, font="Anton")
    out += text(x + 190, y + h / 2 + 38, label, 88, tcol, font="Anton", anchor="start")
    return out


def _eyes(uid, kind):
    return g(head(kind, "neutral", "neutral", 0, 0, 1.6, uid + "-h", who="you", hoodie=False),
             transform="translate(540, 330)")


def choice_frame(mode, a_s=1.0, vs_s=1.0, b_s=1.0, ban_s=1.0, eyes="open"):
    uid = "s14"
    out = [rect(0, 0, W, H, "#0A0C12", stroke=None, sw=None)]
    out.append(rg(f"{uid}-glow", [(0, TEAL, 0.35), (0.55, TEAL, 0.10), (1, TEAL, 0)]))
    out.append(ellipse(540, 960, 760, 900, f"url(#{uid}-glow)", None, 0))
    out.append(_eyes(uid, eyes))
    if mode == "bg":
        return "".join(out)
    # order of reveal: a -> vs -> b -> final (banner)
    steps = {"a": 1, "vs": 2, "b": 3, "final": 4}[mode]
    if steps >= 1:
        a = _card(*A_CARD, ORANGE, "A", "KNOCK ON THE DOOR", NIGHT0)
        out.append(_scaled(a, A_CARD, a_s))
    if steps >= 2:
        vs = circle(VS_C[0], VS_C[1], VS_C[2], CREAM, OUTLINE, 8)
        vs += text(VS_C[0], VS_C[1] + 34, "VS", 88, NIGHT0, font="Anton")
        out.append(_scaled(vs, (VS_C[0] - VS_C[2], VS_C[1] - VS_C[2], 2 * VS_C[2], 2 * VS_C[2]), vs_s))
    if steps >= 3:
        b = _card(*B_CARD, BLUE, "B", "RUN DOWNSTAIRS", CREAM)
        out.append(_scaled(b, B_CARD, b_s))
    if steps >= 4:
        ban = rect(BAN[0], BAN[1] + 12, BAN[2], BAN[3], "#07090E", rx=40, stroke=None, sw=None, opacity=0.6)
        ban += rect(BAN[0], BAN[1], BAN[2], BAN[3], CREAM, rx=40, stroke=OUTLINE, sw=8)
        ban += text(540, BAN[1] + 82, "YOUR CALL:", 74, RED, font="Anton")
        ban += text(540, BAN[1] + 172, "COMMENT A OR B \u25bc", 92, NIGHT0, font="Anton")
        out.append(_scaled(ban, BAN, ban_s))
    return "".join(out)
