"""Build the narrator and doppelganger expression sheets (1080x1920 PNG) from layered SVG."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from characters import head, figure_full, figure_back
from profile import figure_profile

HERE = os.path.dirname(os.path.abspath(__file__))
TW, TH = 512, 446
COLS = [20, 548]
ROWS = [150, 608, 1066]

SHEETS = {
    "you": dict(
        file="narrator_sheet", pill="THE NICER ONE  ·  EPISODE 1  ·  SHEET 01",
        title="YOU (NARRATOR) — EXPRESSION SHEET",
        sub="flat 2D vector · 6px outline #0C0E14 · layer swaps: eyes / mouth / brows",
        halo="#tile-glow-teal",
        tiles=[
            ("NEUTRAL", dict(eyes="open", mouth="neutral", brows="neutral")),
            ("WIDE-EYED / O", dict(eyes="wide", mouth="o", brows="raised")),
            ("SMILE", dict(eyes="open", mouth="smile", brows="neutral")),
            ("LOOKING LEFT", dict(eyes="left", mouth="neutral", brows="neutral")),
            ("LOOKING RIGHT", dict(eyes="right", mouth="neutral", brows="neutral")),
            ("BLINK / CLOSED", dict(eyes="closed", mouth="neutral", brows="neutral")),
        ],
        panels=[
            ("BACK VIEW", "wavy hair · claw clip · phone", "back"),
            ("PROFILE", "hoodie · phone glow", "prof"),
            ("FULL BODY", "grey hoodie · black joggers · grey socks", "full"),
        ],
    ),
    "her": dict(
        file="doppel_sheet", pill="THE NICER ONE  ·  EPISODE 1  ·  SHEET 02",
        title="THE DOPPELGANGER (HER) — EXPRESSION SHEET",
        sub="same face, hair and hoodie · barefoot · sleeves over hands · cool phone-blue skin",
        halo="#tile-glow-blue",
        tiles=[
            ("NEUTRAL (WRONG BLUE)", dict(eyes="open", mouth="neutral", brows="neutral")),
            ("WIDE-EYED / O", dict(eyes="wide", mouth="o", brows="raised")),
            ("SMILE", dict(eyes="open", mouth="smile", brows="neutral")),
            ("SMILE — TOO WIDE", dict(eyes="open", mouth="too_wide", brows="neutral")),
            ("LOOKING LEFT", dict(eyes="left", mouth="neutral", brows="neutral")),
            ("BLINK — HALF A BEAT LATE", dict(eyes="closed", mouth="smile", brows="neutral")),
        ],
        panels=[
            ("BACK VIEW", "bare heels · sleeves over hands", "back"),
            ("PROFILE", "sleeve over the hand", "prof"),
            ("FULL BODY", "barefoot · same ankles", "full"),
        ],
    ),
}


def pill(x, y, label, size=21, pad=14, h=34, fill=RED, color=CREAM, font="Anton", anchor="start"):
    cw = 0.60 if font == "Anton" else 0.62
    w = int(len(label) * size * cw + pad * 2)
    if anchor == "middle":
        x = x - w / 2
    out = rect(x, y, w, h, fill, rx=h / 2, stroke=None, sw=None)
    out += text(x + w / 2, y + h / 2 + size * 0.34, label, size=size, fill=color, font=font)
    return out, w


def tile_bg(x, y, w, h, uid):
    cid = f"{uid}-clip"
    clip = f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22"/></clipPath></defs>'
    bg = rect(x, y, w, h, NIGHT1, rx=22, stroke=OUTLINE, sw=6)
    bg += rect(x + 7, y + 7, w - 14, h - 14, "none", rx=17, stroke=NIGHT3, sw=3)
    return clip + bg, cid


def build(who):
    S = SHEETS[who]
    out, defs = [], []
    defs.append(lg("sheet-bg", [(0, "#12141D"), (1, "#0C0E15")], x1=0, y1=0, x2=0, y2=1))
    defs.append(rg("tile-glow-teal", [(0, TEAL_L, 0.38), (0.6, TEAL, 0.12), (1, TEAL, 0)]))
    defs.append(rg("tile-glow-blue", [(0, PHONE, 0.30), (0.55, "#6E8FB5", 0.14), (1, "#4463C0", 0)]))
    out.append(f"<defs>{''.join(defs)}</defs>")
    out.append(rect(0, 0, W, H, "url(#sheet-bg)", stroke=None, sw=None))
    # faint wallpaper diamonds (teal wall nod)
    out.append(g("".join(f'<path d="M {x} 0 L {x+90} 90 M {x+90} 0 L {x} 90" stroke="{TEAL_L}" '
                         f'stroke-width="2" fill="none" opacity="0.05"/>' for x in range(-180, W + 180, 90)),
                 id="bg-diamonds"))
    p, _ = pill(W / 2, 18, S["pill"], size=20, h=36, anchor="middle")
    out.append(g(p, id="sheet-pill"))
    out.append(text(W / 2, 108, S["title"], size=50, fill=CREAM, font="Anton"))
    out.append(text(W / 2, 134, S["sub"], size=17, fill=TEAL_L, weight=600))

    for i, (name, kw) in enumerate(S["tiles"]):
        tx, ty = COLS[i % 2], ROWS[i // 2]
        uid = f"{who}-t{i+1}"
        bg, cid = tile_bg(tx, ty, TW, TH, uid)
        content = bg + f'<circle cx="{tx + 256}" cy="{ty + 222}" r="190" fill="url(#{S["halo"]})"/>'
        content += head(cx=tx + 256, cy=ty + 200, s=0.78, uid=uid, who=who, **kw)
        out.append(g(content, id=f"{uid}-tile", clip_path=f"url(#{cid})"))
        out.append(rect(tx, ty, TW, TH, "none", rx=22, stroke=OUTLINE, sw=6, id=f"{uid}-frame"))
        lp, _ = pill(tx + 16, ty + 12, f"{i+1:02d}  {name}", size=21, pad=14, h=34)
        out.append(g(lp, id=f"{uid}-label"))
        layers = "eyes:" + kw["eyes"] + "  ·  mouth:" + kw["mouth"] + "  ·  brows:" + kw["brows"]
        out.append(text(tx + 20, ty + 70, layers, size=15, fill=TEAL_L, weight=600, anchor="start"))

    py, ph = 1520, 370
    bw, bxs = 336, [20, 372, 724]
    for j, (name, sub, kind) in enumerate(S["panels"]):
        px = bxs[j]
        uid = f"{who}-p{j+1}"
        bg, cid = tile_bg(px, py, bw, ph, uid)
        if kind == "back":
            fig = figure_back(cx=px + 168, cy=py + 60, s=0.29, uid=uid, who=who)
            halo_y = 130
        elif kind == "prof":
            fig = figure_profile(cx=px + 140, cy=py + 150, s=0.50, uid=uid, who=who, eyes="open",
                                 mouth="smile" if who == "her" else "neutral")
            halo_y = 170
        else:
            fig = figure_full(cx=px + 168, cy=py + 76, s=0.285, uid=uid, who=who,
                              mouth="smile" if who == "her" else "neutral")
            halo_y = 220
        halo = f'<circle cx="{px + 168}" cy="{py + halo_y}" r="150" fill="url(#{S["halo"]})"/>'
        out.append(g(bg + halo + fig, id=f"{uid}-panel", clip_path=f"url(#{cid})"))
        out.append(rect(px, py, bw, ph, "none", rx=22, stroke=OUTLINE, sw=6, id=f"{uid}-frame"))
        lp, _ = pill(px + 14, py + 12, name, size=20, pad=12, h=32)
        out.append(g(lp, id=f"{uid}-panel-label"))
        out.append(text(px + bw / 2, py + ph - 9, sub, size=12.5, fill=TEAL_L, weight=600, anchor="middle"))

    out.append(text(W / 2, 1908, "THE NICER ONE  ·  original characters and art  ·  palette #0F1119 #437374 #CFE3F2 #E9A54B",
                    size=15, fill="#6E7F8F", weight=600))
    return "".join(out)


def main():
    who = sys.argv[1] if len(sys.argv) > 1 else None
    os.makedirs(os.path.join(HERE, "_preview"), exist_ok=True)
    for w in ([who] if who else ["you", "her"]):
        svg_path = os.path.join(HERE, SHEETS[w]["file"] + ".svg")
        png_path = os.path.join(HERE, SHEETS[w]["file"] + ".png")
        write_svg(svg_path, build(w))
        render_svg(svg_path, png_path)
        render_svg(svg_path, os.path.join(HERE, "_preview", SHEETS[w]["file"] + "_half.png"), width=540)
        print("wrote", png_path)


if __name__ == "__main__":
    main()
