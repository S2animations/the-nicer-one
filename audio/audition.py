"""Step 4: Kokoro voice audition for THE NICER ONE, lines 1 and 2, three ways.

Voices: af_heart | af_bella | af_heart,af_sky (blend)
lang_code="a", speed 1.1, 24 kHz mono.
Pitch = median of voiced frames (librosa.pyin, 70-450 Hz).
Writes audio/auditions/*.wav, auditions.json, report.md and ep1_audition.mp3.
"""
import json
import os
import subprocess
import warnings

warnings.filterwarnings("ignore")

import librosa
import numpy as np
import soundfile as sf

from tts_common import make_pipeline

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "audio", "auditions")
os.makedirs(OUT, exist_ok=True)

SPEED = 1.1
SR = 24000

LINES = [
    ("line01", "At 2:47 AM, your phone rings. The caller is you."),
    ("line02", "You answer. She's lying in your bed, pulling the blanket up to her chin."),
]
VOICES = [
    ("af_heart", "af_heart", "af_heart"),
    ("af_bella", "af_bella", "af_bella"),
    ("af_heart_af_sky", "af_heart,af_sky", "af_heart,af_sky (blend)"),
]


def synth(pipe, text, voice):
    chunks = []
    for res in pipe(text, voice=voice, speed=SPEED, split_pattern=r"\n+"):
        if res.audio is None:
            continue
        a = res.audio.detach().cpu().numpy() if hasattr(res.audio, "detach") else np.asarray(res.audio)
        chunks.append(a.reshape(-1))
    if not chunks:
        raise RuntimeError(f"no audio for voice={voice}")
    return np.concatenate(chunks).astype(np.float32)


def voiced_f0(y, sr=SR):
    f0, voiced, _ = librosa.pyin(
        y.astype(np.float32), fmin=70, fmax=450, sr=sr, frame_length=2048, hop_length=256
    )
    return f0[voiced & ~np.isnan(f0)]


def write_report(report):
    rows = []
    for v in report["voices"]:
        for ln in v["lines"]:
            rows.append(
                f"| {v['label']} | {ln['id'][-1]} | {ln['duration_s']:.2f} s | "
                f"{ln['median_pitch_hz']:.1f} Hz | {ln['p90_pitch_hz']:.1f} Hz | {ln['wpm']:.0f} wpm |"
            )
        rows.append(
            f"| **{v['label']}** | **1 + 2** | **{sum(l['duration_s'] for l in v['lines']):.2f} s** | "
            f"**{v['combined_median_pitch_hz']:.1f} Hz** | **{v['combined_p90_pitch_hz']:.1f} Hz** | — |"
        )
    table = "\n".join(rows)
    md = f"""# Step 4 — Voice audition

Kokoro 0.9.4, `lang_code="a"`, speed {SPEED}, 24 kHz mono.
Pitch = median of voiced frames, librosa.pyin (70–450 Hz, frame 2048, hop 256).
Target: young woman, conversational, hushed urgency. Median pitch near 225 Hz, about 165 wpm.

Lines used:

1. At 2:47 AM, your phone rings. The caller is you.
2. You answer. She's lying in your bed, pulling the blanket up to her chin.

| Voice | Line | Duration | Median pitch | p90 pitch | Rate |
| --- | --- | ---: | ---: | ---: | ---: |
{table}

Listening file: `audio/auditions/ep1_audition.mp3` (Heart → Bella → Heart + Sky; each voice reads line 1, then line 2).
WAV files: `audio/auditions/<voice>_<line>.wav`.
Rebuild: `source .venv/bin/activate && python audio/audition.py`.

Status: audition record from Step 4. Waiting for the user's pick before the full 14 lines.
"""
    with open(os.path.join(OUT, "report.md"), "w", encoding="utf-8") as f:
        f.write(md)


def main():
    pipe = make_pipeline("a")
    report = {"speed": SPEED, "sr": SR, "lines": dict(LINES), "voices": []}
    wavs = []
    for slug, voice, label in VOICES:
        entry = {"slug": slug, "voice": voice, "label": label, "lines": []}
        all_f0 = []
        for lid, text in LINES:
            y = synth(pipe, text, voice)
            path = os.path.join(OUT, f"{slug}_{lid}.wav")
            sf.write(path, y, SR)
            wavs.append(path)
            dur = len(y) / SR
            words = len(text.split())
            vals = voiced_f0(y)
            med = float(np.median(vals)) if vals.size else None
            p90 = float(np.percentile(vals, 90)) if vals.size else None
            entry["lines"].append({
                "id": lid,
                "text": text,
                "file": os.path.relpath(path, ROOT),
                "duration_s": round(dur, 3),
                "words": words,
                "wpm": round(words / dur * 60, 1),
                "median_pitch_hz": round(med, 1) if med else None,
                "p90_pitch_hz": round(p90, 1) if p90 else None,
                "voiced_frames": int(vals.size),
            })
            if vals.size:
                all_f0.append(vals)
            print(
                f"{slug:16s} {lid}  dur={dur:5.2f}s  median={med:6.1f} Hz  "
                f"p90={p90:6.1f} Hz  wpm={words / dur * 60:5.1f}",
                flush=True,
            )
        joined = np.concatenate(all_f0) if all_f0 else np.array([])
        entry["combined_median_pitch_hz"] = round(float(np.median(joined)), 1) if joined.size else None
        entry["combined_p90_pitch_hz"] = round(float(np.percentile(joined, 90)), 1) if joined.size else None
        report["voices"].append(entry)
        print(f"== {slug}: combined median {entry['combined_median_pitch_hz']} Hz", flush=True)

    with open(os.path.join(OUT, "auditions.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    write_report(report)

    # listening montage: Heart -> Bella -> Heart + Sky, each reads line 1 then line 2
    gap_path = os.path.join(OUT, "_gap.wav")
    sf.write(gap_path, np.zeros(int(SR * 0.45), dtype=np.float32), SR)
    list_path = os.path.join(OUT, "_concat.txt")
    with open(list_path, "w", encoding="utf-8") as f:
        for i, path in enumerate(wavs):
            if i:
                f.write(f"file '{gap_path}'\n")
            f.write(f"file '{path}'\n")
    mp3_path = os.path.join(OUT, "ep1_audition.mp3")
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", list_path,
         "-codec:a", "libmp3lame", "-q:a", "3", mp3_path],
        check=True,
    )
    for tmp in (gap_path, list_path):
        os.remove(tmp)
    print("wrote", os.path.join(OUT, "report.md"))
    print("wrote", mp3_path)


if __name__ == "__main__":
    main()
