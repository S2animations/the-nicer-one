# Art — Step 2

Flat 2D vector cartoon drawn as layered SVG, rasterised to 1080 × 1920 PNG with
`rsvg-convert`. Ink `#0C0E14`, 6 px at 1080 wide. Flat fills with one darker
shadow shape per form. Gradients only for light glows (phone screen, hall lamp,
light under the bedroom door).

Palette (from the brief): night `#0F1119 #181A22 #1E2230 #2B2F39`, teal
`#437374 #618E8D`, phone light `#CFE3F2`, amber `#E9A54B → #F6D08A`, cream
`#F6EAD5`, yellow `#F3BA2A`, red `#B5332E`, alert red `#EE594C`, orange
`#E27329`, blue `#4463C0`.

## Files

- `lib.py` — SVG helpers, palette, `rsvg-convert` wrapper.
- `characters.py` — the narrator ("you") and the doppelganger ("her"):
  - `head(eyes, mouth, brows, who=...)` — front face, layered. Eyes: `open`,
    `closed`, `wide`, `left`, `right`. Mouth: `neutral`, `o`, `smile`,
    `too_wide`. Brows: `neutral`, `raised`, `worried`. Expressions are layer swaps.
  - `figure_full`, `figure_back` — full-body front and back views.
  - "You": dark wavy hair in a claw clip, oversized grey hoodie, black joggers,
    grey socks.
  - "Her": same face, hair, clip and hoodie, but barefoot, sleeves pulled over
    her hands, too-wide smile, skin shaded in the cool phone blue `#B4C7DC`.
- `profile.py` — profile view holding the phone, and the `phone_frame` prop
  (dark rounded frame `#0D0F1C`).
- `hall.py` — the hallway at night: teal wallpaper, wainscot, floorboards,
  runner rug, bedroom door with brass handle and cold light under it,
  staircase, amber hall lamp. Pieces (`bedroom_door`, `stairs`, `runner_rug`,
  `floor_planks`) are reused by the shot drawings.
- `make_sheets.py` — builds `art/narrator_sheet.png` and `art/doppel_sheet.png`.

Generated `*.svg` and `*.png` in `art/` are not committed (see `.gitignore`).
Rebuild:

```bash
source .venv/bin/activate
python art/make_sheets.py      # narrator_sheet.png + doppel_sheet.png
python art/hall.py             # hall.png
```

Half-size previews land in `art/_preview/` (local only).
