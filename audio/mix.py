"""Step 7: build the Episode 1 sound mix with FFmpeg only (no downloads, no music).

- Voice: audio/voice_full.wav (af_heart, 24 kHz mono, already on the 60 s timeline).
- One faint low drone (50 Hz + 100 Hz, slow beat) under lines 1 to 13. It fades
  out at the end of line 13 (53.225 s), so the 1 s before line 14 and the whole
  choice card stay silent between effects.
- Sound effects, each synthesised by FFmpeg (lavfi sources, no audio files):
    line 1   double phone ring (two trills) + a low phone buzz
    line 6   soft text ping (two rising tones)
    line 8   dialling tone (350 + 440 Hz) while the call rings out
    line 9   floorboard creak (slow falling, wobbling tone)
    line 12  latch click, then a lower click when the door shuts
    line 13  soft bare feet on wood (low thumps)
- Final mix normalised to about -16 LUFS (FFmpeg loudnorm, 48 kHz stereo AAC-ready WAV).

Run from the project root: .venv/bin/python audio/mix.py
"""
import json
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO = os.path.join(ROOT, "audio")
BUILD = os.path.join(AUDIO, "build")
SFX = os.path.join(BUILD, "sfx")
SR = 48000
TOTAL = 60.0
LUFS_TARGET = -16.0

DRONE_END = 53.225   # end of line 13; the drone is off from here on


def run(args):
    p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode != 0:
        raise RuntimeError("ffmpeg failed: " + " ".join(args[:6]) + "\n" + p.stderr[-800:])
    return p


def synth(name, expr, dur, gain=1.0):
    """Render a mono lavfi expression to audio/build/sfx/<name>.wav."""
    out = os.path.join(SFX, name + ".wav")
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "lavfi",
         "-i", f"aevalsrc={expr}:s={SR}:d={dur}:c=mono",
         "-af", f"volume={gain}", "-c:a", "pcm_s16le", out])
    return out


def fade_expr(base, dur, fade_in=0.01, fade_out=0.04):
    t = "t"
    return (f"({base})*min(1\\,{t}/{fade_in})*min(1\\,({dur}-{t})/{fade_out})")


def build_sfx():
    os.makedirs(SFX, exist_ok=True)
    sfx = []
    T = "t"

    # ---- line 1: double phone ring (two trills) --------------------------------
    # one trill: 660 + 880 Hz with a 22 Hz tremolo, 0.42 s
    trill = f"min(1\\,t/0.008)*min(1\\,(0.42-t)/0.03)*(0.42*sin(2*PI*660*t)+0.34*sin(2*PI*880*t))*(0.62+0.38*sin(2*PI*22*t))"
    ring = synth("ring_trill", trill.replace("t", f"mod({T}\\,0.42)"), 0.42, gain=0.55)
    # double ring: trill, 0.14 s gap, trill. Then a second double ring 1.0 s later.
    ring_times = [0.00, 0.56, 1.30, 1.86]
    for k, ts in enumerate(ring_times):
        sfx.append((ring, ts, 0.0))
    # buzz (phone vibrating on the hall table) under "your phone rings"
    buzz = synth("buzz", "(0.30*sin(2*PI*150*t)+0.16*sin(2*PI*300*t)+0.08*sin(2*PI*450*t))"
                        "*(0.55+0.45*sin(2*PI*32*t))", 0.62, gain=0.55)
    sfx.append((buzz, 2.16, -3.0))

    # ---- line 6: soft text ping (rising two-note) ------------------------------
    ping1 = synth("ping1", "sin(2*PI*988*t)*exp(-9*t)*min(1\\,t/0.004)", 0.22, gain=0.34)
    ping2 = synth("ping2", "sin(2*PI*1319*t)*exp(-8*t)*min(1\\,t/0.004)", 0.30, gain=0.30)
    sfx.append((ping1, 22.28, 0.0))
    sfx.append((ping2, 22.38, 0.0))

    # ---- line 8: dialling tone (350 + 440 Hz) ----------------------------------
    dial = synth("dial", "(0.20*sin(2*PI*350*t)+0.20*sin(2*PI*440*t))", 1.15, gain=0.30)
    sfx.append((dial, 30.60, 0.0))

    # ---- line 9: floorboard creak ----------------------------------------------
    # a slow falling pitch with a wobble: phase = integral of f(t)
    creak_f = "(165 - 45*t + 14*sin(2*PI*7*t))"
    creak = synth("creak", "sin(2*PI*({f})*t)*(0.55+0.45*sin(2*PI*11*t))*min(1\\,t/0.06)*min(1\\,(0.68-t)/0.10)".format(f=creak_f),
                  0.68, gain=0.27)
    sfx.append((creak, 35.36, 0.0))
    creak2 = synth("creak2", "sin(2*PI*({f})*t)*(0.55+0.45*sin(2*PI*9*t))*min(1\\,t/0.05)*min(1\\,(0.42-t)/0.10)".format(f="(128 - 30*t + 9*sin(2*PI*6*t))"),
                   0.42, gain=0.20)
    sfx.append((creak2, 36.52, 0.0))

    # ---- line 12: latch click + door shut click ---------------------------------
    click1 = synth("click1", "(0.55*sin(2*PI*1900*t)+0.35*sin(2*PI*3100*t))*exp(-90*t)", 0.09, gain=0.55)
    click2 = synth("click2", "(0.50*sin(2*PI*1050*t)+0.35*sin(2*PI*1750*t)+0.15*sin(2*PI*220*t))*exp(-55*t)", 0.16, gain=0.50)
    sfx.append((click1, 46.68, 0.0))
    sfx.append((click2, 46.96, 0.0))

    # ---- line 13: soft bare feet on wood ---------------------------------------
    foot = synth("foot", "(0.55*sin(2*PI*(92 - 28*t)*t)+0.22*sin(2*PI*(46 - 10*t)*t))*exp(-32*t)*min(1\\,t/0.006)",
                 0.22, gain=0.34)
    for ts in (51.62, 52.10, 52.58, 53.02):
        sfx.append((foot, ts, 0.0))

    # ---- drone: 50 Hz + 100 Hz, very quiet, 0 .. end of line 13 ----------------
    drone = synth("drone", "(0.50*sin(2*PI*50*t)+0.22*sin(2*PI*100*t)+0.08*sin(2*PI*150*t))"
                           "*(0.80+0.20*sin(2*PI*0.17*t))"
                           f"*min(1\\,t/0.25)*min(1\\,({DRONE_END}-t)/0.20)",
                  DRONE_END, gain=0.055)
    sfx.append((drone, 0.0, 0.0))
    return sfx


def main():
    os.makedirs(BUILD, exist_ok=True)
    sfx = build_sfx()

    voice = os.path.join(AUDIO, "voice_full.wav")
    if not os.path.exists(voice):
        raise SystemExit("audio/voice_full.wav is missing; run audio/generate.py first")

    inputs = ["-i", voice]
    chains, labels = [], []
    for i, (path, ts, gdb) in enumerate(sfx):
        inputs += ["-i", path]
        chains.append(f"[{i + 1}:a]volume={gdb}dB,adelay={int(round(ts * 1000))}:all=1[s{i}]")
        labels.append(f"[s{i}]")
    # voice to 48 kHz, a touch of headroom; effects summed softly under it
    chains.append(f"[0:a]aresample={SR},pan=stereo|c0=c0|c1=c0,volume=-1.5dB[v]")
    chains.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:dropout_transition=0,"
                  f"pan=stereo|c0=c0|c1=c0[fx]")
    chains.append("[v][fx]amix=inputs=2:normalize=0:dropout_transition=0,"
                  f"apad=whole_dur={TOTAL},atrim=0:{TOTAL}[mix]")
    raw = os.path.join(BUILD, "mix_raw.wav")
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"] + inputs +
        ["-filter_complex", ";".join(chains), "-map", "[mix]", "-ar", str(SR), "-ac", "2",
         "-c:a", "pcm_s16le", raw])

    # two-pass loudnorm to -16 LUFS, true peak -1.5 dBTP
    p = run(["ffmpeg", "-hide_banner", "-i", raw, "-af",
             "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"])
    js = json.loads(p.stderr[p.stderr.rindex("{"):p.stderr.rindex("}") + 1])
    out = os.path.join(AUDIO, "mix.wav")
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", raw, "-af",
         "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={input_i}:measured_TP={input_tp}:"
         "measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}:"
         "linear=true:print_format=summary".format(**js),
         "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", out])

    # measure the result (ebur128) and keep a small report
    p = run(["ffmpeg", "-hide_banner", "-nostats", "-i", out, "-af", "ebur128=peak=true", "-f", "null", "-"])
    tail = p.stderr[p.stderr.rindex("Summary:"):] if "Summary:" in p.stderr else p.stderr[-600:]
    I = re.search(r"I:\s+(-?[\d.]+) LUFS", tail)
    TP = re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail)
    report = f"""# Sound report — Episode 1

Voice: `af_heart` (audio/voice_full.wav), lines 1 to 13 quiet, line 14 slightly brighter.
Drone: one faint low tone (50 Hz + 100 Hz, slow beat), 0.00 s to {DRONE_END:.3f} s (end of line 13).
Off for {TOTAL - DRONE_END:.2f} s: silent before line 14, then the choice card has no drone.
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
Measured: I = {I.group(1) if I else '?'} LUFS, true peak = {TP.group(1) if TP else '?'} dBFS. Length {TOTAL:.2f} s.

Files: `audio/mix.wav` (local, rebuilt), `render/build/sfx_report.txt`.
Rebuild: `.venv/bin/python audio/mix.py`.
"""
    with open(os.path.join(BUILD, "sfx_report.txt"), "w", encoding="utf-8") as f:
        f.write(report)
    with open(os.path.join(AUDIO, "sound_report.md"), "w", encoding="utf-8") as f:
        f.write(report)
    print(report)
    print("wrote", out)


if __name__ == "__main__":
    main()
