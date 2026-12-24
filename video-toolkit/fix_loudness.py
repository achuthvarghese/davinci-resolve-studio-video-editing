"""Measure or fix the loudness of a finished video or sound file.

    python fix_loudness.py renders/clip.mp4 --measure
    python fix_loudness.py renders/clip.mp4                 # writes renders/clip.loud.mp4

Default target: -14 LUFS with peaks under -1 dBTP. The picture is copied untouched.
It measures first, then applies one steady gain where possible, and measures the result."""
import argparse
import json
from pathlib import Path

from _common import new_file, probe, run, stop


def measure(path, lufs, peak):
    log = run(["-i", path, "-map", "0:a:0", "-af", f"loudnorm=I={lufs}:TP={peak}:LRA=11:print_format=json", "-f", "null", "-"])
    return json.loads(log[log.rindex("{"):log.rindex("}") + 1])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", type=Path)
    p.add_argument("-o", "--output", type=Path)
    p.add_argument("--lufs", type=float, default=-14)
    p.add_argument("--peak", type=float, default=-1)
    p.add_argument("--measure", action="store_true", help="only report, write nothing")
    p.add_argument("--overwrite", action="store_true")
    a = p.parse_args()

    i = probe(a.file)
    if not i["audio"]:
        stop("this file has no sound.")
    m = measure(a.file, a.lufs, a.peak)
    if m["input_i"] == "-inf" or float(m["input_i"]) <= -69:
        stop("the sound is silent, so there is nothing to level.")
    print(f"Now: {float(m['input_i']):.1f} LUFS, peak {float(m['input_tp']):.1f} dBTP")
    if a.measure:
        return
    out = new_file(a.output or a.file.with_name(f"{a.file.stem}.loud{a.file.suffix}"), a.overwrite)
    if out.resolve() == a.file.resolve():
        stop("the output must not be the original file.")
    ext = out.suffix.lower()
    codec = (["-c:a", "pcm_s24le"] if ext in (".mov", ".wav") else ["-c:a", "libmp3lame", "-b:a", "320k"] if ext == ".mp3"
             else ["-c:a", "aac", "-b:a", "320k"])
    # A range target at or above the measured one lets FFmpeg use one steady gain, with no pumping.
    lra = min(50, max(11, float(m["input_lra"]) + 0.1))
    peak = a.peak if codec[1] == "pcm_s24le" else a.peak - 0.5      # AAC and MP3 can add a little peak
    log = run(["-y", "-i", a.file, "-map", "0:v?", "-map", "0:a:0", "-c:v", "copy", "-af",
               f"loudnorm=I={a.lufs}:TP={peak}:LRA={lra}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
               f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:"
               "linear=true:print_format=json", "-ar", "48000", *codec, out])
    kind = json.loads(log[log.rindex("{"):log.rindex("}") + 1])["normalization_type"]
    after = measure(out, a.lufs, a.peak)
    print(f"After: {float(after['input_i']):.1f} LUFS, peak {float(after['input_tp']):.1f} dBTP\nSaved: {out}")
    if kind != "linear":
        print("LOOK: one steady gain would have clipped, so FFmpeg varied the level over time. Listen for pumping.\n"
              "For a cleaner result, lower the loudest peaks in Fairlight first.")
    if abs(float(after["input_i"]) - a.lufs) > 1 or float(after["input_tp"]) > a.peak + 0.1:
        stop("the saved file missed the target. Check it before using it.")


if __name__ == "__main__":
    main()
