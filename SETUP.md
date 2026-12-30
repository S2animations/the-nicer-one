# THE NICER ONE — Setup

## Step 1: Set up (2026-12-30)

| Tool | Found | Action |
| --- | --- | --- |
| Node | v22.24.0 | OK (22+) |
| FFmpeg | 6.0 (preinstalled) | OK |
| Python | 3.9.6 system | Too old for Kokoro 0.9.4. Created a Python 3.12.16 venv in `.venv/` with `uv`. |
| librsvg (`rsvg-convert`) | 2.63.5 (preinstalled, Homebrew) | OK |
| espeak-ng | 1.52.0 (preinstalled, Homebrew) | OK |
| PyTorch (CPU) | Not installed | `torch 2.6.0` CPU wheel from `https://download.pytorch.org/whl/cpu` into `.venv/`. |
| Kokoro | Not installed | `kokoro 0.9.4`, `soundfile`, `librosa 1.0.1`, `pillow` into `.venv/`. |
| Fonts | Anton + Inter already in `~/Library/Fonts` | OK; `fc-cache -f` run. |
| GitHub repo | `S2animations/the-nicer-one` did not exist | Created (public). |

Folders: `art/`, `audio/`, `shots/`, `render/`, `series/`.

Notes:
- Activate the Python env with `source .venv/bin/activate` (Python 3.12.16).
- The macOS terminal has no GitHub credentials, so commits go to GitHub through the connected GitHub app tools.
- Kokoro model: `hexgrad/Kokoro-82M` from the local Hugging Face cache.
