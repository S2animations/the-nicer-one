"""Step 8: mux the silent picture with the sound mix -> render/the-nicer-one-ep1.mp4.

Also writes render/check/ frames (one from the middle of every shot) and
render/check/report.txt with ffprobe facts.

Run from the project root: .venv/bin/python render/final.py
"""
import json
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "render", "build")
CHECK = os.path.join(ROOT, "render", "check")
VIDEO = os.path.join(BUILD, "video_silent.mp4")
AUDIO = os.path.join(ROOT, "audio", "mix.wav")
OUT = os.path.join(ROOT, "render", "the-nicer-one-ep1.mp4")


def run(args):
    p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode != 0:
        raise RuntimeError("command failed: " + " ".join(args[:8]) + "\n" + p.stderr[-1200:])
    return p.stdout + p.stderr


def main():
    for f in (VIDEO, AUDIO):
        if not os.path.exists(f):
            raise SystemExit(f"missing {f}")
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", VIDEO, "-i", AUDIO,
         "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
         "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart",
         "-metadata", "title=THE NICER ONE — Episode 1", OUT])

    info = json.loads(run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", OUT]))
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    a = next(s for s in info["streams"] if s["codec_type"] == "audio")
    dur = float(info["format"]["duration"])
    lines = [
        f"file: render/{os.path.basename(OUT)}  ({os.path.getsize(OUT) / 1e6:.1f} MB)",
        f"video: {v['codec_name']} {v['width']}x{v['height']} {v['r_frame_rate']} fps, "
        f"{v['pix_fmt']}, {v['nb_frames']} frames, {float(v['duration']):.3f} s",
        f"audio: {a['codec_name']} {a['sample_rate']} Hz, {a['channels']} ch, "
        f"{float(a['duration']):.3f} s, {a.get('bit_rate')} bps",
        f"format duration: {dur:.3f} s  (target 58 to 63 s: {'OK' if 58 <= dur <= 63 else 'FAIL'})",
    ]
    ok = 58 <= dur <= 63 and v["width"] == 1080 and v["height"] == 1920 and v["r_frame_rate"] == "30/1"
    lines.append("result: " + ("PASS" if ok else "FAIL"))

    # one frame from the middle of every shot (skip 0.1 s blink inserts)
    os.makedirs(CHECK, exist_ok=True)
    sl = json.load(open(os.path.join(ROOT, "shots", "shotlist.json")))
    seen = set()
    frames = []
    for s in sl["segments"]:
        if s["img"] in seen or (s["end"] - s["start"]) < 0.25:
            continue
        seen.add(s["img"])
        mid = (s["start"] + s["end"]) / 2
        name = f"{len(frames) + 1:02d}_{os.path.basename(s['img'])}_{mid:05.2f}.png"
        run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", f"{mid:.3f}", "-i", OUT,
             "-frames:v", "1", "-vf", "scale=360:640", os.path.join(CHECK, name)])
        frames.append(name)
    lines.append(f"check frames: {len(frames)} (one per shot, 360x640), in render/check/")
    text = "\n".join(lines) + "\n"
    open(os.path.join(CHECK, "report.txt"), "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
