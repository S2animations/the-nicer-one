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

## Step 2 — Art style

Flat 2D vector cartoon drawn as layered SVG, rasterised to 1080 × 1920 PNG
with `rsvg-convert`. Ink `#0C0E14`, 6 px at 1080 wide. Flat fills, one darker
shadow shape per form. Gradients only for light glows: the phone screen, the
hall lamp and the light under the bedroom door.

Committed art sources (Python, draws layered SVG):

- `art/lib.py` — SVG helpers, palette, `rsvg-convert` wrapper.
- `art/characters.py` — the narrator ("you") and the doppelganger ("her").
  Layered face: eyes (open, closed, wide, looking left / right), mouth
  (neutral, o, smile, too wide), brows (neutral, raised, worried). She is
  barefoot, with sleeves over her hands, a too-wide smile and cool phone-blue
  skin. Views: front close-up, full body, back view, profile.
- `art/hall.py` — the hallway at night: teal wallpaper, wainscot, floorboards,
  runner rug, bedroom door with brass handle and cold light under it,
  staircase, amber hall lamp.
- `art/make_sheets.py` — builds `art/narrator_sheet.png` and
  `art/doppel_sheet.png` (both 1080 × 1920).
- `art/README.md` — art notes and rebuild commands.

Generated art files (`art/*.svg`, `art/*.png`) are not committed; rebuild them
from the scripts. Half-size previews go to `art/_preview/` (local only).
