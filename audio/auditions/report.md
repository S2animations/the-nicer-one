# Step 4 — Voice audition

Kokoro 0.9.4, `lang_code="a"`, speed 1.1, 24 kHz mono.
Pitch = median of voiced frames, librosa.pyin (70–450 Hz, frame 2048, hop 256).
Target: young woman, conversational, hushed urgency. Median pitch near 225 Hz, about 165 wpm.

Lines used:

1. At 2:47 AM, your phone rings. The caller is you.
2. You answer. She's lying in your bed, pulling the blanket up to her chin.

| Voice | Line | Duration | Median pitch | p90 pitch | Rate |
| --- | --- | ---: | ---: | ---: | ---: |
| af_heart | 1 | 3.92 s | 195.7 Hz | 260.2 Hz | 153 wpm |
| af_heart | 2 | 4.20 s | 202.0 Hz | 244.2 Hz | 200 wpm |
| **af_heart** | **1 + 2** | **8.12 s** | **197.4 Hz** | **251.3 Hz** | — |
| af_bella | 1 | 4.38 s | 192.4 Hz | 249.5 Hz | 137 wpm |
| af_bella | 2 | 4.53 s | 202.6 Hz | 238.2 Hz | 186 wpm |
| **af_bella** | **1 + 2** | **8.90 s** | **198.0 Hz** | **241.9 Hz** | — |
| af_heart,af_sky (blend) | 1 | 3.95 s | 174.4 Hz | 235.5 Hz | 152 wpm |
| af_heart,af_sky (blend) | 2 | 4.22 s | 189.6 Hz | 224.8 Hz | 199 wpm |
| **af_heart,af_sky (blend)** | **1 + 2** | **8.18 s** | **182.6 Hz** | **226.1 Hz** | — |

Listening file: `audio/auditions/ep1_audition.mp3` (Heart → Bella → Heart + Sky; each voice reads line 1, then line 2).
WAV files: `audio/auditions/<voice>_<line>.wav`.
Rebuild: `source .venv/bin/activate && python audio/audition.py`.

Status: audition record from Step 4. Waiting for the user's pick before the full 14 lines.
