# THE NICER ONE

A 3-part vertical horror motion comic series for Reels and TikTok.
Format: 1080 × 1920, 30 fps, 58–63 s per episode. Free tools only.
Flat 2D layered SVG art, Kokoro voice, FFmpeg sound and FFmpeg render.

One night, three episodes: 2:47 AM (Ep 1), 4:19 AM (Ep 2), 7:41 AM (Ep 3).

## Step 1 — Set up

| Tool | Status | Version |
| --- | --- | --- |
| Node.js | found | v22.24.0 |
| Python | system 3.9.6; project venv 3.12.16 | 3.12.16 |
| FFmpeg | found | 6.0 |
| librsvg (`rsvg-convert`) | found (preinstalled, Homebrew) | 2.63.5 |
| espeak-ng | found (preinstalled, Homebrew) | 1.52.0 |
| PyTorch (CPU) | installed in `.venv` | 2.6.0 |
| Kokoro | installed in `.venv` | 0.9.4 |
| soundfile, librosa, pillow | installed in `.venv` | see `SETUP.md` |
| Anton + Inter | found in `~/Library/Fonts` | Anton-Regular.ttf, Inter-Variable.ttf |

- `fc-cache -f` was run. `fc-match Anton` and `fc-match Inter` both resolve.
- Project folders: `art/`, `audio/`, `shots/`, `render/`, `series/`.
- Python environment: `the-nicer-one/.venv/bin/python` (not committed).
- Full setup notes: `SETUP.md`.

## Step 3 — Script

`series/episode-01-script.md`: 14 lines, word for word from the brief (147 words).

## Step 4 — Voice

Kokoro, `lang_code="a"`, speed 1.1, 24 kHz mono. Audition of lines 1 and 2:

| Voice | Line 1 median pitch | Line 2 median pitch | Combined |
| --- | ---: | ---: | ---: |
| `af_heart` | 195.7 Hz | 202.0 Hz | 197.4 Hz |
| `af_bella` | 192.4 Hz | 202.6 Hz | 198.0 Hz |
| `af_heart,af_sky` | 174.4 Hz | 189.6 Hz | 182.6 Hz |

Pitch = median of voiced frames (librosa.pyin, 70–450 Hz). Target: near 225 Hz, about 165 wpm.
Files: `audio/auditions/report.md`, `auditions.json`, listening file `ep1_audition.mp3` (local).
Rebuild: `.venv/bin/python audio/audition.py`.

Pick: `af_heart`. All 14 lines are built by `audio/generate.py` (Kokoro tokens for word
timings, 1.0 s of silence before line 14, 60.00 s total, 177 wpm). Report in
`audio/voice_report.md`. Timings (generated): `audio/timings.json`, `audio/word_timings.json`,
`audio/token_timings.json`.

## Step 5 — Shots

`shots/make_shots.py` renders 44 still drawings on a 60.00 s timeline: 28 cuts,
52 segments (cuts, blink beats and the choice card pops). Every cut starts on a word.
Scene code: `art/scenes_phone.py`, `art/scenes_call.py`,
`art/scenes_hall2.py`, `art/scenes_choice.py`. Shot list (generated): `shots/shotlist.json`.

| Line | Cut starts (s) |
| ---: | --- |
| 1 | 0.00, 1.95 |
| 2 | 4.58, 6.88 |
| 3 | 9.22, 11.28 |
| 4 | 13.53, 14.03, 16.39 |
| 5 | 18.12, 19.98 |
| 6 | 22.18, 24.60 |
| 7 | 26.95, 29.15 |
| 8 | 30.57, 32.95 |
| 9 | 34.42, 36.98 |
| 10 | 38.20, 40.65 |
| 11 | 42.23, 44.23 |
| 12 | 45.60, 47.55 |
| 13 | 49.30, 51.51 |
| 14 | choice card: pops at 54.47–54.93 (0.15 s apart), blink at 57.00 |

Rebuild: `.venv/bin/python shots/make_shots.py`.

## Step 6 — Animation and captions

`render/render.py` builds `render/build/video_silent.mp4` (silent; sound comes in Step 7).

- Hard cuts, slow 100% → 106% push-in on every cut of lines 1 to 13, the choice card holds.
- Blinks (0.1 s closed eyes) inside the cut: 12.45, 15.44, 17.20, 18.90, 39.50, 41.50,
  43.25 s, and once on the choice card at 57.00 s. Her eyes snap open at 14.03 s, on "eyes".
- Choice card tags pop 0.15 s apart: card A, VS, card B, banner.
- Captions: Anton, uppercase, white with a 10 px black outline, 105 px. 1–4 words per
group, timed to the voice, highlight words in yellow #F3BA2A or red #EE594C. Each group
pops 85% → 93% → 100% over 3 frames. Centred at 64% height; the bottom 18% and right
12% stay clear. 71 caption groups. Line 14 has no burned caption (the card is the text).
- Clock tag: black tag top centre, cream "2:47 AM", on shots 1 to 13 only.

Rebuild: `.venv/bin/python render/render.py`.
