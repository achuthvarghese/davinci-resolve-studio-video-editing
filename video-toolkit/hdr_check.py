"""Say what kind of picture and sound a video file really holds: SDR, HLG, HDR10, Dolby Vision, stereo or more.

    python video-toolkit/hdr_check.py clip.mov

For an iPhone original before editing, or an HDR export before uploading. Reads the file's labels only.
It cannot tell whether the grade looks right. Changes nothing."""
import argparse
import re
import subprocess
import sys
from pathlib import Path

from _common import FFMPEG, stop


def read(log):
    """Turn FFmpeg's description of a file into plain facts."""
    v = next((l for l in log.splitlines() if "Video:" in l and "attached pic" not in l), "")
    dovi = re.search(r"profile: (\d+).*?compatibility id: (\d+)", log)
    f = dict(codec=(re.search(r"Video: (\w+)", v) or [0, None])[1],
             ten_bit=bool(re.search(r"p1[02][lb]e|p010|p210|p410", v)),
             transfer="HLG" if "arib-std-b67" in v else "PQ" if "smpte2084" in v else "SDR",
             wide="bt2020" in v,
             dolby=f"{dovi[1]}.{dovi[2]}" if dovi else None,
             ambient=bool(re.search("ambient viewing", log, re.I)),
             mastering=bool(re.search("mastering display|content light", log, re.I)),
             sound=[])
    for line in log.splitlines():
        if "Audio:" in line:
            kind = re.search(r"Audio: (\w+)", line)[1]
            layout = re.search(r"Hz, ([^,]+)", line)
            f["sound"].append((kind, layout[1].strip() if layout else "?"))
    return f


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("video", type=Path)
    a = p.parse_args()
    if not a.video.is_file():
        stop(f"file not found: {a.video}")
    # One frame is decoded, because some HDR labels are stored inside the frames and not in the file's header.
    log = subprocess.run([FFMPEG, "-hide_banner", "-nostdin", "-i", str(a.video), "-map", "0:v:0", "-frames:v", "1",
                          "-vf", "showinfo", "-f", "null", "-"], capture_output=True).stderr.decode("utf-8", "replace")
    f = read(log)
    if not f["codec"]:
        stop("there is no picture in this file.")
    kind = f"Dolby Vision {f['dolby']}" if f["dolby"] else {"HLG": "HLG HDR", "PQ": "HDR10 or other PQ HDR", "SDR": "SDR"}[f["transfer"]]
    print(f"Picture  {kind}, {f['codec']}, {'10-bit or more' if f['ten_bit'] else '8-bit'}")
    for i, (codec, layout) in enumerate(f["sound"], 1):
        print(f"Sound {i}  {codec}, {layout}")
    if not f["sound"]:
        print("Sound    none")

    bad = []
    if f["transfer"] != "SDR":
        if not f["ten_bit"]:
            bad.append("HDR needs 10-bit. This will show bands in skies.")
        if not f["wide"]:
            bad.append("HDR without the Rec.2020 colour label. Colours will be wrong.")
        if f["transfer"] == "PQ" and not f["dolby"] and not f["mastering"]:
            bad.append("PQ without mastering information. YouTube will assume values for it.")
        if f["transfer"] == "HLG" and not f["ambient"]:
            bad.append("No ambient-light label found. Apple says HLG without it can look too bright on its devices: check on the iPhone.")
    elif f["ten_bit"] and f["wide"]:
        bad.append("Rec.2020 colour but no HDR label: this may be Log footage or a badly labelled export.")
    for b in bad:
        print("LOOK     " + b)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
