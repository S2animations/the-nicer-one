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
