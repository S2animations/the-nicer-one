"""Generate all 14 lines of THE NICER ONE, Episode 1 with af_heart.

Outputs:
  audio/lines/line01.wav ... line14.wav   (24 kHz mono, Kokoro speed 1.1)
  audio/voice_full.wav                    (all lines placed on the episode timeline)
  audio/timings.json                      (line starts, word + token timings on the timeline)
  audio/word_timings.json, audio/token_timings.json, audio/voice_report.md

Rules: word timings come from the Kokoro tokens (start_ts, end_ts), offset to
where the line starts. There is exactly 1.0 s of total silence before line 14.
"""
import json
import os
import re
import shutil
import warnings

warnings.filterwarnings("ignore")

import numpy as np
import soundfile as sf

from tts_common import make_pipeline

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "audio", "lines")
os.makedirs(OUT, exist_ok=True)

VOICE = "af_heart"
SPEED = 1.1
SR = 24000

LINES = [
    "At 2:47 AM, your phone rings. The caller is you.",
    "You answer. She's lying in your bed, pulling the blanket up to her chin.",
    "You're not in bed. You're standing in the hallway, holding the phone.",
    "Then her eyes open. She's smiling. Too wide. You're not smiling.",
    '"You\'re awake," she whispers. "Good. I need the bed back."',
    'Mum texts: "Thanks for dinner, love. You were so much nicer tonight."',
    "You don't remember dinner. Or anything since Tuesday.",
    'You call Mum. She answers, then asks, "Who is this?"',
    "On the screen, she gets out of bed and walks to your door.",
    "She stops and looks straight into the camera. Straight at you.",
    'She mouths two words you can read: "Come back."',
    "Then your bedroom door clicks shut. From the inside.",
    "Look down. Beside your socks, there's a second pair of bare feet.",
    "Your call. Comment A or B!",
]

LEAD_IN = 0.20        # s before line 1 (frame 1 already shows the hook)
GAP = 0.45            # s between lines 1..13
PRE14_SILENCE = 1.00  # s of total silence before line 14
TARGET_TOTAL = 60.0   # s; tail after line 14 is solved from this


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def synth_line(pipe, text):
    chunks, tokens = [], []
    for res in pipe(text, voice=VOICE, speed=SPEED, split_pattern=r"\n+"):
        a = res.audio.detach().cpu().numpy().reshape(-1)
        off = sum(len(c) for c in chunks) / SR
        chunks.append(a)
        for t in (res.tokens or []):
            st, en = t.start_ts, t.end_ts
            tokens.append({
                "text": t.text,
                "whitespace": bool(t.whitespace),
                "start": None if st is None else round(st + off, 4),
                "end": None if en is None else round(en + off, 4),
            })
    return np.concatenate(chunks).astype(np.float32), tokens


def align_words(text, tokens):
    """Map the original words to token timings. Returns (words, leftovers)."""
    orig = text.split()
    words = []
    ti = 0
    for w in orig:
        target = norm(w)
        if not target:
            words.append({"word": w, "start": None, "end": None})
            continue
        acc, start, end = "", None, None
        while ti < len(tokens):
            t = tokens[ti]
            tn = norm(t["text"] or "")
            if tn == "" and start is None:
                ti += 1
                continue
            if start is None:
                start = t["start"]
            end = t["end"]
            acc += tn
            ti += 1
            if acc == target:
                break
            if not target.startswith(acc):
                raise RuntimeError(f"alignment mismatch at word {w!r}: acc={acc!r}, token={t['text']!r}")
        if acc != target:
            raise RuntimeError(f"alignment failed at word {w!r}: got {acc!r}, want {target!r}")
        words.append({"word": w, "start": start, "end": end})
    leftovers = tokens[ti:]
    return words, leftovers


def fill_empty_timings(words):
    for i, w in enumerate(words):
        if w["start"] is not None:
            continue
        prev = next((x for x in reversed(words[:i]) if x["end"] is not None), None)
        nxt = next((x for x in words[i + 1:] if x["start"] is not None), None)
        if prev and nxt:
            mid = (prev["end"] + nxt["start"]) / 2
            w["start"] = w["end"] = round(mid, 4)
        elif prev:
            w["start"] = w["end"] = prev["end"]
        elif nxt:
            w["start"] = w["end"] = nxt["start"]


def main():
    pipe = make_pipeline("a")
    raw = []
    for i, text in enumerate(LINES, 1):
        y, tokens = synth_line(pipe, text)
        dur = len(y) / SR
        missing = [t for t in tokens if t["start"] is None or t["end"] is None]
        if missing:
            raise RuntimeError(f"line {i}: {len(missing)} tokens without timings")
        words, leftovers = align_words(text, tokens)
        fill_empty_timings(words)
        raw.append({"line": i, "text": text, "audio": y, "dur": dur, "tokens": tokens,
                    "words": words, "leftovers": [t["text"] for t in leftovers]})
        print(f"line {i:2d}  dur={dur:5.2f}s  words={len(words):2d}  tokens={len(tokens):2d}  "
              f"leftover={[t['text'] for t in leftovers]}", flush=True)

    speech = sum(r["dur"] for r in raw)
    tail = TARGET_TOTAL - (LEAD_IN + speech + GAP * 12 + PRE14_SILENCE)
    tail = round(min(4.2, max(2.2, tail)), 2)
    total = round(LEAD_IN + speech + GAP * 12 + PRE14_SILENCE + tail, 3)

    t = LEAD_IN
    lines_out = []
    full = np.zeros(int(round(total * SR)), dtype=np.float32)
    for r in raw:
        start = round(t, 3)
        dur = r["dur"]
        s0 = int(round(start * SR))
        full[s0:s0 + len(r["audio"])] += r["audio"]
        words = [{"word": w["word"], "start": round(start + w["start"], 3),
                  "end": round(start + w["end"], 3)} for w in r["words"]]
        tokens = [{"text": tk["text"], "start": round(start + tk["start"], 3),
                   "end": round(start + tk["end"], 3)} for tk in r["tokens"]]
        lines_out.append({
            "line": r["line"], "text": r["text"], "start": start, "end": round(start + dur, 3),
            "dur": round(dur, 3), "file": f"audio/lines/line{r['line']:02d}.wav",
            "words": words, "tokens": tokens,
        })
        sf.write(os.path.join(OUT, f"line{r['line']:02d}.wav"), r["audio"], SR)
        t = start + dur + (PRE14_SILENCE if r["line"] == 13 else GAP)

    sf.write(os.path.join(ROOT, "audio", "voice_full.wav"), full, SR)
    words_total = sum(len(l["words"]) for l in lines_out)
    data = {
        "voice": VOICE, "speed": SPEED, "sr": SR, "lead_in": LEAD_IN, "gap": GAP,
        "pre14_silence": PRE14_SILENCE, "tail": tail, "total": total,
        "speech_total": round(speech, 3), "words_total": words_total,
        "wpm_overall": round(words_total / speech * 60, 1),
        "timing_source": "kokoro tokens start_ts/end_ts",
        "note": "All times are seconds on the 60 s episode timeline. 1.000 s of total silence before line 14.",
        "lines": lines_out,
    }
    with open(os.path.join(ROOT, "audio", "timings.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    words_doc = {k: v for k, v in data.items() if k != "lines"}
    words_doc["lines"] = [{k: v for k, v in l.items() if k != "tokens"} for l in data["lines"]]
    tokens_doc = {"note": data["note"],
                  "lines": [{"line": l["line"], "start": l["start"], "tokens": l["tokens"]} for l in data["lines"]]}
    for name, obj in (("word_timings.json", words_doc), ("token_timings.json", tokens_doc)):
        with open(os.path.join(ROOT, "audio", name), "w", encoding="utf-8") as f:
            json.dump(obj, f, separators=(",", ":"))

    # voice report (committed; WAVs are local)
    rows = "\n".join(
        f"| {l['line']} | {l['start']:.2f} s | {l['end']:.2f} s | {l['dur']:.2f} s | {len(l['words'])} |"
        for l in lines_out
    )
    md = f"""# Voice report — Episode 1

Voice: `{VOICE}` (picked by the user in Step 4). Kokoro 0.9.4, `lang_code="a"`, speed {SPEED}, 24 kHz mono.
Word timings from Kokoro tokens (`start_ts`, `end_ts`), offset to each line start. No fallback was needed.

- Speech total: {speech:.2f} s. Overall rate: {data['wpm_overall']} wpm. Words: {words_total}.
- Lead-in: {LEAD_IN:.2f} s. Gap between lines: {GAP:.2f} s. Silence before line 14: {PRE14_SILENCE:.2f} s.
- Tail after line 14: {tail:.2f} s. Episode total: {total:.2f} s.

| Line | Start | End | Duration | Words |
| ---: | ---: | ---: | ---: | ---: |
{rows}

Files: `audio/timings.json`, `audio/word_timings.json`, `audio/token_timings.json`.
Rebuild: `.venv/bin/python audio/generate.py`.
"""
    with open(os.path.join(ROOT, "audio", "voice_report.md"), "w", encoding="utf-8") as f:
        f.write(md)

    print(f"\nspeech={speech:.2f}s  tail={tail:.2f}s  total={total:.2f}s  "
          f"wpm_overall={data['wpm_overall']}", flush=True)
    for l in lines_out:
        print(f"line {l['line']:2d}  {l['start']:6.2f} -> {l['end']:6.2f}  ({l['dur']:.2f}s)", flush=True)
    l13, l14 = lines_out[12], lines_out[13]
    print(f"silence before line 14: {l14['start'] - l13['end']:.3f}s", flush=True)
    print("wrote audio/timings.json, word_timings.json, token_timings.json, voice_full.wav, lines/line01..14.wav")


if __name__ == "__main__":
    main()
