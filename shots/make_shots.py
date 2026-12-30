"""Step 5-6: Build every shot image (SVG -> 1080x1920 PNG) and shots/shotlist.json.

Run from the project root: .venv/bin/python shots/make_shots.py
Every cut starts on a word from audio/word_timings.json. Blink beats (0.1 s) sit
inside their cut, so the slow push-in keeps moving across them. Line 14 pops
0.15 s apart.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "art"))

from lib import write_svg, render_svg, W, H  # noqa: E402
import scenes_phone as P  # noqa: E402
import scenes_call as C  # noqa: E402
import scenes_hall2 as H2  # noqa: E402
import scenes_choice as CH  # noqa: E402

SVG_DIR = os.path.join(ROOT, "shots", "svg")
PNG_DIR = os.path.join(ROOT, "shots", "png")

IMAGES = {
    "s01_1": P.s01_1,
    "s01_2": P.s01_2,
    "s02_1": P.s02_1,
    "s02_2": P.s02_2,
    "s03_1": H2.s03_1,
    "s03_2": H2.s03_2,
    "s03_2_blink": H2.s03_2_blink,
    "s04_1a": P.s04_1a,
    "s04_1": P.s04_1,
    "s04_1_blink": P.s04_1_blink,
    "s04_2": H2.s04_2,
    "s04_2_blink": H2.s04_2_blink,
    "s05_1": P.s05_1,
    "s05_1_blink": P.s05_1_blink,
    "s05_2": P.s05_2,
    "s06_1": P.s06_1,
    "s06_2": P.s06_2,
    "s07_1": P.s07_1,
    "s07_2": P.s07_2,
    "s08_1": C.s08_1,
    "s08_2": C.s08_2,
    "s09_1": C.s09_1,
    "s09_2": C.s09_2,
    "s10_1": C.s10_1,
    "s10_1_blink": C.s10_1_blink,
    "s10_2": H2.s10_2,
    "s10_2_blink": H2.s10_2_blink,
    "s11_1": C.s11_1,
    "s11_1_blink": C.s11_1_blink,
    "s11_2": C.s11_2,
    "s12_1": H2.s12_1,
    "s12_2": H2.s12_2,
    "s13_1": H2.s13_1,
    "s13_2": H2.s13_2,
    "s14_bg": lambda: CH.choice_frame("bg"),
    "s14_a_pop": lambda: CH.choice_frame("a", a_s=1.08),
    "s14_a": lambda: CH.choice_frame("a"),
    "s14_vs_pop": lambda: CH.choice_frame("vs", vs_s=1.16),
    "s14_vs": lambda: CH.choice_frame("vs"),
    "s14_b_pop": lambda: CH.choice_frame("b", b_s=1.08),
    "s14_b": lambda: CH.choice_frame("b"),
    "s14_ban_pop": lambda: CH.choice_frame("final", ban_s=1.08),
    "s14_final": lambda: CH.choice_frame("final"),
    "s14_blink": lambda: CH.choice_frame("final", eyes="closed"),
}

# Each cut starts on a word (audio/word_timings.json). (img, start, end, push, cut_id, line, note)
SEGMENTS = [
    # line 1 (0.20 - 4.58)
    ("s01_1", 0.000, 1.950, "in", "s01_1", 1, "Hook: incoming call card fills the screen, round photo of your face, green and red buttons."),
    ("s01_2", 1.950, 4.580, "in", "s01_2", 1, "Hand gripping the phone, lit from below."),
    # line 2 (4.58 - 9.22)
    ("s02_1", 4.580, 6.880, "in", "s02_1", 2, "Call connects: bedroom from the bed, blanket up to her chin, hair across the pillow."),
    ("s02_2", 6.880, 9.220, "in", "s02_2", 2, "Close-up of her closed eyes on the screen."),
    # line 3 (9.22 - 13.53)
    ("s03_1", 9.220, 11.280, "in", "s03_1", 3, "Wide hallway: you in front of the shut bedroom door, phone raised."),
    ("s03_2", 11.280, 12.450, "in", "s03_2", 3, "The phone's glow on your face."),
    ("s03_2_blink", 12.450, 12.550, "in", "s03_2", 3, "Blink (0.1 s)."),
    ("s03_2", 12.550, 13.530, "in", "s03_2", 3, "Eyes open again."),
    # line 4 (13.53 - 18.12)
    ("s04_1a", 13.530, 14.030, "in", "s04_1a", 4, "On the screen her eyes are still closed."),
    ("s04_1", 14.030, 15.440, "in", "s04_1", 4, "On the beat (\"eyes\"): her eyes snap open, too-wide smile."),
    ("s04_1_blink", 15.440, 15.540, "in", "s04_1", 4, "Half a beat late: she blinks (0.1 s)."),
    ("s04_1", 15.540, 16.390, "in", "s04_1", 4, "Eyes open, still smiling."),
    ("s04_2", 16.390, 17.200, "in", "s04_2", 4, "Your face in the hall: flat, no smile."),
    ("s04_2_blink", 17.200, 17.300, "in", "s04_2", 4, "Blink (0.1 s)."),
    ("s04_2", 17.300, 18.120, "in", "s04_2", 4, "Eyes open, flat."),
    # line 5 (18.12 - 22.18)
    ("s05_1", 18.120, 18.900, "in", "s05_1", 5, "Her lips move on the screen."),
    ("s05_1_blink", 18.900, 19.000, "in", "s05_1", 5, "Blink (0.1 s)."),
    ("s05_1", 19.000, 19.980, "in", "s05_1", 5, "Her lips move on the screen."),
    ("s05_2", 19.980, 22.180, "in", "s05_2", 5, "Her pale hand slides out from under the blanket."),
    # line 6 (22.18 - 26.95)
    ("s06_1", 22.180, 24.600, "in", "s06_1", 6, "Message banner drops from the top: Mum, cream preview."),
    ("s06_2", 24.600, 26.950, "in", "s06_2", 6, "Full message bubble: Thanks for dinner, love. You were so much nicer tonight."),
    # line 7 (26.95 - 30.57)
    ("s07_1", 26.950, 29.150, "in", "s07_1", 7, "Calendar card: Tuesday to Friday blank, small question marks."),
    ("s07_2", 29.150, 30.570, "in", "s07_2", 7, "Blank Tuesday, close."),
    # line 8 (30.57 - 34.42)
    ("s08_1", 30.570, 32.950, "in", "s08_1", 8, "You tap a call to Mum."),
    ("s08_2", 32.950, 34.420, "in", "s08_2", 8, "Call connects: Mum's silhouette avatar, cream bubble WHO IS THIS?"),
    # line 9 (34.42 - 38.20)
    ("s09_1", 34.420, 36.980, "in", "s09_1", 9, "Phone view follows her across the bedroom floor: bare feet on the boards."),
    ("s09_2", 36.980, 38.200, "in", "s09_2", 9, "The brass handle on the screen."),
    # line 10 (38.20 - 42.23)
    ("s10_1", 38.200, 39.500, "in", "s10_1", 10, "Her face fills the screen, eyes open."),
    ("s10_1_blink", 39.500, 39.600, "in", "s10_1", 10, "Blink (0.1 s)."),
    ("s10_1", 39.600, 40.650, "in", "s10_1", 10, "Her eyes open again."),
    ("s10_2", 40.650, 41.500, "in", "s10_2", 10, "Your face in the hall, lit by the screen."),
    ("s10_2_blink", 41.500, 41.600, "in", "s10_2", 10, "Blink (0.1 s)."),
    ("s10_2", 41.600, 42.230, "in", "s10_2", 10, "Eyes open again."),
    # line 11 (42.23 - 45.60)
    ("s11_1", 42.230, 43.250, "in", "s11_1", 11, "Macro on her mouth on the screen."),
    ("s11_1_blink", 43.250, 43.350, "in", "s11_1", 11, "Blink (0.1 s)."),
    ("s11_1", 43.350, 44.230, "in", "s11_1", 11, "Her mouth moves."),
    ("s11_2", 44.230, 45.600, "in", "s11_2", 11, "Cream speech bubble: COME BACK."),
    # line 12 (45.60 - 49.30)
    ("s12_1", 45.600, 47.550, "in", "s12_1", 12, "Bedroom door in the hallway: brass handle, latch clicking shut."),
    ("s12_2", 47.550, 49.300, "in", "s12_2", 12, "The handle turning in the dark."),
    # line 13 (49.30 - 54.23; holds through the 1 s of silence)
    ("s13_1", 49.300, 51.510, "in", "s13_1", 13, "Low angle along the floorboards: your grey socks and a second pair of bare feet."),
    ("s13_2", 51.510, 54.2333, "in", "s13_2", 13, "Closer: the bare feet beside your socks, same ankles."),
    # line 14 (54.23 - 60.00) choice card: tags pop 0.15 s apart (frames 1627..1800)
    ("s14_bg", 54.2333, 54.4667, "none", "s14", 14, "Line 14 starts over the darkened card."),
    ("s14_a_pop", 54.4667, 54.5333, "none", "s14", 14, "Card A pops in."),
    ("s14_a", 54.5333, 54.6000, "none", "s14", 14, "Card A: KNOCK ON THE DOOR."),
    ("s14_vs_pop", 54.6000, 54.6667, "none", "s14", 14, "VS circle pops, 0.15 s after card A."),
    ("s14_vs", 54.6667, 54.7333, "none", "s14", 14, "VS circle settled."),
    ("s14_b_pop", 54.7333, 54.8000, "none", "s14", 14, "Card B pops in, 0.15 s after the VS circle."),
    ("s14_b", 54.8000, 54.8667, "none", "s14", 14, "Card B: RUN DOWNSTAIRS."),
    ("s14_ban_pop", 54.8667, 54.9333, "none", "s14", 14, "YOUR CALL banner pops, 0.15 s after card B."),
    ("s14_final", 54.9333, 57.0000, "none", "s14", 14, "Choice card complete: YOUR CALL: COMMENT A OR B."),
    ("s14_blink", 57.0000, 57.1667, "none", "s14", 14, "You blink once."),
    ("s14_final", 57.1667, 60.0000, "none", "s14", 14, "Hold on the choice card."),
]


def build_cuts():
    cuts, order = {}, []
    for img, start, end, push, cut_id, line, note in SEGMENTS:
        if cut_id not in cuts:
            cuts[cut_id] = {"id": cut_id, "line": line, "start": start, "end": end,
                            "img": f"shots/png/{img}.png", "push": push, "desc": note, "beats": []}
            order.append(cut_id)
        c = cuts[cut_id]
        c["end"] = end
        if not (c["img"] == f"shots/png/{img}.png" and start == c["start"]):
            c["beats"].append({"start": start, "end": end, "img": f"shots/png/{img}.png",
                               "push": push, "note": note})
    for k in order:
        c = cuts[k]
        pushes = [b["push"] for b in c["beats"]] + [c["push"]]
        c["push"] = "none" if k == "s14" else ("in" if "in" in pushes else "none")
        c["dur"] = round(c["end"] - c["start"], 4)
    return [cuts[k] for k in order]


def main():
    os.makedirs(SVG_DIR, exist_ok=True)
    os.makedirs(PNG_DIR, exist_ok=True)
    only = sys.argv[1:] or None
    names = [n for n in IMAGES if (only is None or n in only)]
    for name in names:
        content = IMAGES[name]()
        svg = os.path.join(SVG_DIR, name + ".svg")
        png = os.path.join(PNG_DIR, name + ".png")
        write_svg(svg, content, W, H)
        render_svg(svg, png)
        print("rendered", name, flush=True)

    # validate timeline continuity
    t = 0.0
    for img, start, end, push, cut_id, line, note in SEGMENTS:
        assert abs(start - t) < 1e-6, f"gap/overlap before {img}: {start} != {t}"
        assert end > start, f"empty segment {img}"
        assert img in IMAGES, f"missing image {img}"
        t = end
    assert abs(t - 60.0) < 1e-6, f"timeline ends at {t}, want 60.0"

    cuts = build_cuts()
    data = {
        "episode": "THE NICER ONE - Episode 1: 2:47 AM",
        "w": W, "h": H, "fps": 30, "duration": 60.0,
        "clock_tag": "2:47 AM", "clock_tag_shots": "1-13",
        "note": "Cuts start on words in audio/word_timings.json. push=in means a slow 100%->106% push-in; none = hold.",
        "cuts": cuts,
        "segments": [
            {"img": f"shots/png/{img}.png", "start": start, "end": end, "push": push,
             "cut": cut_id, "line": line, "note": note}
            for img, start, end, push, cut_id, line, note in SEGMENTS
        ],
    }
    with open(os.path.join(ROOT, "shots", "shotlist.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    print(f"wrote shots/shotlist.json: {len(cuts)} cuts, {len(SEGMENTS)} segments, duration {t:.2f}s")

    # optional contact sheets for review
    try:
        from PIL import Image
    except Exception:
        print("PIL not available; skipping contact sheets")
        return
    work = os.path.join(ROOT, "shots", "_work")
    os.makedirs(work, exist_ok=True)
    names = list(IMAGES)
    cols, rows, tw, th = 4, 3, 270, 480
    for si in range(0, len(names), cols * rows):
        chunk = names[si:si + cols * rows]
        sheet = Image.new("RGB", (cols * tw, rows * th), "#000000")
        for i, nm in enumerate(chunk):
            im = Image.open(os.path.join(PNG_DIR, nm + ".png")).convert("RGB").resize((tw, th))
            sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
        out = os.path.join(work, f"sheet_{si // (cols * rows) + 1}.png")
        sheet.save(out)
        print("sheet", out, chunk[0], "..", chunk[-1])


if __name__ == "__main__":
    main()
