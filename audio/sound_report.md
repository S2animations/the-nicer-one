# Sound report — Episode 1

Voice: `af_heart` (audio/voice_full.wav), all 14 lines at the same level (-1.5 dB headroom).
Drone: one faint low tone (50 Hz + 100 Hz, slow beat), 0.00 s to 53.225 s (end of line 13).
Off for 6.77 s: silent before line 14, then the choice card has no drone.
No music.

| Time (s) | Effect | How |
| ---: | --- | --- |
| 0.00, 0.56, 1.30, 1.86 | Double phone ring (two trills) | FFmpeg `aevalsrc`, 660 + 880 Hz, 22 Hz tremolo |
| 2.16 | Phone buzz | FFmpeg `aevalsrc`, 150/300/450 Hz, 32 Hz tremolo |
| 22.28, 22.38 | Soft text ping | FFmpeg `aevalsrc`, 988 Hz then 1319 Hz, fast decay |
| 30.60 | Dialling tone | FFmpeg `aevalsrc`, 350 + 440 Hz, 1.15 s |
| 35.36, 36.52 | Floorboard creak | FFmpeg `aevalsrc`, falling wobbling tone |
| 46.68, 46.96 | Latch click, then door shut click | FFmpeg `aevalsrc`, fast decaying tones |
| 51.62, 52.10, 52.58, 53.02 | Soft bare feet on wood | FFmpeg `aevalsrc`, low falling thumps |

Mix: FFmpeg amix, 48 kHz stereo. Normalised with FFmpeg loudnorm (I = -16 LUFS, TP = -1.5 dBTP).
Measured: I = -16.1 LUFS, true peak = -1.5 dBFS. Length 60.00 s.

Files: `audio/mix.wav` (local, rebuilt), `render/build/sfx_report.txt`.
Rebuild: `.venv/bin/python audio/mix.py`.
