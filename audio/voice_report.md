# Voice report — Episode 1

Voice: `af_heart` (picked by the user in Step 4). Kokoro 0.9.4, `lang_code="a"`, speed 1.1, 24 kHz mono.
Word timings from Kokoro tokens (`start_ts`, `end_ts`), offset to each line start. No fallback was needed.

- Speech total: 49.80 s. Overall rate: 177.1 wpm. Words: 147.
- Lead-in: 0.20 s. Gap between lines: 0.45 s. Silence before line 14: 1.00 s.
- Tail after line 14: 3.60 s. Episode total: 60.00 s.

| Line | Start | End | Duration | Words |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0.20 s | 4.12 s | 3.92 s | 10 |
| 2 | 4.58 s | 8.78 s | 4.20 s | 14 |
| 3 | 9.22 s | 13.07 s | 3.85 s | 12 |
| 4 | 13.53 s | 17.68 s | 4.15 s | 11 |
| 5 | 18.12 s | 21.73 s | 3.60 s | 10 |
| 6 | 22.18 s | 26.50 s | 4.33 s | 12 |
| 7 | 26.95 s | 30.12 s | 3.17 s | 8 |
| 8 | 30.57 s | 33.98 s | 3.40 s | 10 |
| 9 | 34.42 s | 37.75 s | 3.33 s | 13 |
| 10 | 38.20 s | 41.77 s | 3.58 s | 11 |
| 11 | 42.23 s | 45.15 s | 2.92 s | 9 |
| 12 | 45.60 s | 48.85 s | 3.25 s | 9 |
| 13 | 49.30 s | 53.23 s | 3.92 s | 12 |
| 14 | 54.23 s | 56.40 s | 2.17 s | 6 |

Files: `audio/timings.json`, `audio/word_timings.json`, `audio/token_timings.json`.
Rebuild: `.venv/bin/python audio/generate.py`.
