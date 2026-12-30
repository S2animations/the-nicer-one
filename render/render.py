"""Step 6: animate the Episode 1 stills and burn in the captions and clock tag.

- Reads shots/shotlist.json (computed cuts, segments, blink beats) and
  audio/word_timings.json.
- Slow 100% -> 106% push-in runs over each whole cut when the cut push is "in";
  blink beats sit inside their cut, so the move stays smooth. The choice card
  holds still.
- Captions: Anton, uppercase, white with a 10 px black outline, 105 px at 1080
  wide. 1 to 4 words per group, timed to the voice, highlight words in yellow
  #F3BA2A or red #EE594C. Each group pops 85% -> 93% -> 100% over 3 frames
  (0.1 s), centred at 64% of frame height. Bottom 18% and right 12% stay clear.
- Clock tag: black tag top centre with the time in cream, "2:47 AM", on shots
  1 to 13 (lines 1-13). It pops in 85% -> 93% -> 100% over 3 frames at frame 0.
- Line 14 has no burned caption: the choice card carries its own words.
- Frames go as raw RGB to FFmpeg (libx264, 30 fps, yuv420p) -> render/build/video_silent.mp4.
"""
import json
import os
import subprocess

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS, DUR = 1080, 1920, 30, 60.0
N = int(round(DUR * FPS))
FONT = os.path.expanduser("~/Library/Fonts/Anton-Regular.ttf")
BUILD = os.path.join(ROOT, "render", "build")
CAP_SIZE = 105
CAP_CY = round(0.64 * H)          # 1229
MAX_RIGHT = W - round(0.12 * W)   # 950
MAX_BOTTOM = H - round(0.18 * H)  # 1574
COL = {"W": (255, 255, 255), "Y": (0xF3, 0xBA, 0x2A), "R": (0xEE, 0x59, 0x4C)}
TAG_TEXT = "2:47 AM"
TAG_SIZE = 72
TAG_Y = 58

# Caption groups per line: (first word, last word, {highlight word index: "Y" or "R"}).
# Word indices refer to the words of that line in audio/word_timings.json.
GROUPS = {
    1: [(0, 2, {}), (3, 4, {}), (5, 5, {5: "Y"}), (6, 7, {}), (8, 9, {9: "R"})],
    2: [(0, 1, {}), (2, 4, {}), (5, 6, {6: "R"}), (7, 8, {}), (9, 9, {9: "Y"}), (10, 12, {}), (13, 13, {})],
    3: [(0, 3, {}), (4, 5, {}), (6, 8, {8: "Y"}), (9, 11, {})],
    4: [(0, 2, {}), (3, 3, {}), (4, 5, {}), (6, 7, {6: "R", 7: "R"}), (8, 9, {}), (10, 10, {})],
    5: [(0, 1, {}), (2, 3, {}), (4, 5, {}), (6, 8, {}), (9, 9, {9: "R"})],
    6: [(0, 1, {}), (2, 4, {}), (5, 5, {}), (6, 8, {}), (9, 9, {}), (10, 10, {10: "Y"}), (11, 11, {})],
    7: [(0, 1, {}), (2, 2, {}), (3, 3, {}), (4, 5, {}), (6, 6, {}), (7, 7, {7: "R"})],
    8: [(0, 2, {}), (3, 4, {}), (5, 6, {}), (7, 8, {7: "R"}), (9, 9, {})],
    9: [(0, 2, {}), (3, 5, {}), (6, 7, {}), (8, 10, {}), (11, 12, {12: "R"})],
    10: [(0, 2, {}), (3, 4, {4: "R"}), (5, 7, {}), (8, 8, {}), (9, 10, {9: "Y", 10: "Y"})],
    11: [(0, 2, {}), (3, 4, {}), (5, 6, {}), (7, 8, {7: "R", 8: "R"})],
    12: [(0, 1, {}), (2, 2, {}), (3, 4, {}), (5, 5, {}), (6, 8, {8: "R"})],
    13: [(0, 1, {}), (2, 4, {}), (5, 6, {}), (7, 8, {}), (9, 9, {}), (10, 10, {10: "R"}), (11, 11, {})],
    14: [],  # choice card: the card text is the caption for line 14
}
STRIP = ".,!?;:\"'\u201c\u201d\u2018\u2019()[]"

_fonts = {}


def font_at(px):
    if px not in _fonts:
        _fonts[px] = ImageFont.truetype(FONT, px)
    return _fonts[px]


def build_caps(wt):
    caps = []
    for ln in wt["lines"]:
        n = ln["line"]
        words, gs = [(w["word"], w["start"]) for w in ln["words"]], GROUPS[n]
        if not gs:
            continue  # line 14: choice card carries its own text
        covered = sum(i1 - i0 + 1 for i0, i1, _ in gs)
        assert covered == len(words), f"line {n}: groups cover {covered} of {len(words)} words"
        for gi, (i0, i1, hl) in enumerate(gs):
            s = words[i0][1]
            e = words[gs[gi + 1][0]][1] if gi + 1 < len(gs) else min(ln["end"] + 0.35, DUR)
            toks = [(words[i][0].strip(STRIP).upper(), hl.get(i, "W")) for i in range(i0, i1 + 1)]
            assert 1 <= len(toks) <= 4, toks
            caps.append({"line": n, "start": s, "end": e, "toks": toks})
    caps.sort(key=lambda c: c["start"])
    for a, b in zip(caps, caps[1:]):
        assert b["start"] >= a["end"] - 1e-6, f"caption overlap: {a['toks']} / {b['toks']}"
    return caps


def cap_layer(cap, scale):
    fs = round(CAP_SIZE * scale)
    font = font_at(fs)
    sw = max(2, round(10 * scale))
    sp = font.getlength(" ")
    ws = [font.getlength(t) for t, _ in cap["toks"]]
    total = sum(ws) + sp * (len(ws) - 1)
    asc, desc = font.getmetrics()
    pad = sw + 8
    im = Image.new("RGBA", (int(round(total)) + 2 * pad, asc + desc + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = pad
    for (t, c), w in zip(cap["toks"], ws):
        d.text((x, pad + asc), t, font=font, fill=COL[c] + (255,),
               stroke_width=sw, stroke_fill=(0, 0, 0, 255), anchor="ls")
        x += w + sp
    return im, total


def tag_layer(scale=1.0):
    """Black pill top centre with the time in cream."""
    fs = round(TAG_SIZE * scale)
    font = font_at(fs)
    tw = font.getlength(TAG_TEXT)
    asc, desc = font.getmetrics()
    padx, pady = round(38 * scale), round(16 * scale)
    bw, bh = int(round(tw)) + 2 * padx, asc + desc + 2 * pady
    im = Image.new("RGBA", (bw + 8, bh + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, bw + 3, bh + 3), radius=bh // 2, fill=(5, 6, 10, 240),
                        outline=(0xF6, 0xEA, 0xD5, 255), width=max(2, round(4 * scale)))
    d.text((4 + bw / 2, 4 + pady + asc), TAG_TEXT, font=font, fill=(0xF6, 0xEA, 0xD5, 255), anchor="ms")
    return im, (W - im.width) // 2, round(TAG_Y * 1.0)


def main():
    sl = json.load(open(os.path.join(ROOT, "shots", "shotlist.json")))
    wt = json.load(open(os.path.join(ROOT, "audio", "word_timings.json")))
    caps = build_caps(wt)

    # check every caption group fits the safe box (right 12% and bottom 18% clear)
    bad = 0
    for c in caps:
        im, total = cap_layer(c, 1.0)
        ox, oy = (W - im.width) // 2, CAP_CY - im.height // 2
        ok = ox >= 2 and ox + im.width <= MAX_RIGHT and oy + im.height <= MAX_BOTTOM
        print(f'L{c["line"]:2d} {c["start"]:6.2f}-{c["end"]:6.2f}  w={int(total):4d}  '
              f'{" ".join(t for t, _ in c["toks"])}' + ("" if ok else "  <-- OUT OF SAFE BOX"))
        bad += 0 if ok else 1
    if bad:
        raise SystemExit(f"{bad} caption groups are too wide or too tall; fix GROUPS")

    # snap segments to the 30 fps grid; they must cover frames 0..1800 with no gap
    cut_push = {c["id"]: c["push"] for c in sl["cuts"]}
    cut_rng = {c["id"]: (round(c["start"] * FPS), round(c["end"] * FPS)) for c in sl["cuts"]}
    segs, prev = [], 0
    for s in sl["segments"]:
        f0, f1 = round(s["start"] * FPS), round(s["end"] * FPS)
        assert f0 == prev and f1 > f0, (s, prev)
        segs.append((f0, f1, s["img"], s["cut"], s["line"]))
        prev = f1
    assert prev == N, prev

    caprng = []
    for k, c in enumerate(caps):
        f0, f1 = round(c["start"] * FPS), round(c["end"] * FPS)
        assert f1 > f0, c
        caprng.append((f0, f1, k))

    os.makedirs(BUILD, exist_ok=True)
    out = os.path.join(BUILD, "video_silent.mp4")
    log = open(os.path.join(BUILD, "ffmpeg_video.log"), "w")
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an",
           "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p",
           "-r", str(FPS), "-movflags", "+faststart", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=log)

    src_cache = {}

    def get_src(path):
        if path not in src_cache:
            if len(src_cache) >= 4:
                src_cache.pop(next(iter(src_cache)))
            im = Image.open(os.path.join(ROOT, path)).convert("RGB")
            if im.size != (W, H):
                im = im.resize((W, H), Image.LANCZOS)
            src_cache[path] = (im, im.resize((2 * W, 2 * H), Image.LANCZOS))
        return src_cache[path]

    def base_frame(path, cut, i):
        orig, big = get_src(path)
        cf0, cf1 = cut_rng[cut]
        if cut_push[cut] != "in" or cf1 - cf0 <= 1:
            return orig
        z = 1.0 + 0.06 * min(max((i - cf0) / (cf1 - cf0 - 1), 0.0), 1.0)
        bw, bh = big.size
        cw, ch = bw / z, bh / z
        x0, y0 = (bw - cw) / 2, (bh - ch) / 2
        box = (round(x0), round(y0), round(x0) + round(cw), round(y0) + round(ch))
        return big.crop(box).resize((W, H), Image.LANCZOS)

    capcache = {}
    tagcache = {}
    si, ci = 0, 0
    nsegs, ncaps = len(segs), len(caprng)
    for i in range(N):
        while si < nsegs and i >= segs[si][1]:
            si += 1
        f0, f1, img, cut, line = segs[si]
        fr = base_frame(img, cut, i)
        need_tag = line <= 13
        need_cap = False
        while ci < ncaps and i >= caprng[ci][1]:
            ci += 1
        if ci < ncaps and caprng[ci][0] <= i < caprng[ci][1]:
            need_cap = True
        if need_tag or need_cap:
            fr = fr.copy()
        if need_tag:
            sc = (0.85, 0.93, 1.0)[i] if i < 3 else 1.0
            if sc not in tagcache:
                tagcache[sc] = tag_layer(sc)
            im, ox, oy = tagcache[sc]
            fr.paste(im, (ox, oy), im)
        if need_cap:
            cf0, cf1, k = caprng[ci]
            local = i - cf0
            sc = (0.85, 0.93, 1.0)[local] if local < 3 else 1.0
            key = (k, sc)
            if key not in capcache:
                if len(capcache) > 8:
                    capcache.clear()
                im, _ = cap_layer(caps[k], sc)
                capcache[key] = (im, (W - im.width) // 2, CAP_CY - im.height // 2)
            im, ox, oy = capcache[key]
            fr.paste(im, (ox, oy), im)
        proc.stdin.write(fr.tobytes())
        if i % 300 == 0:
            print(f"frame {i}/{N}", flush=True)
    proc.stdin.close()
    rc = proc.wait()
    log.close()
    if rc != 0:
        raise SystemExit(f"ffmpeg failed with exit code {rc}; see {BUILD}/ffmpeg_video.log")
    print(f"wrote {out}  ({os.path.getsize(out) / 1e6:.1f} MB), {N} frames, {len(segs)} segments, {len(caps)} captions")


if __name__ == "__main__":
    main()
