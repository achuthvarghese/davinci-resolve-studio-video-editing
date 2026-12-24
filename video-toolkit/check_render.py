"""Check a finished video and make a contact sheet to look at.

    python check_render.py renders/clip.mp4 --for shorts
    python check_render.py renders/title.mov --for overlay --seconds 5 --fps 30 --size 1920x1080

--for: youtube, shorts, reels, overlay (transparent layer for Resolve), or any (default).
Writes NAME.check.png beside the video. Exit code 1 means something needs fixing.
The video itself is never changed."""
import argparse
import re
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

from _common import FFMPEG, probe, run

# Working targets, not official limits: check the platform's current rules before relying on them.
VERTICAL = {"shorts": 180, "reels": 180}


def grab(path, t, w, h):
    raw = subprocess.run([FFMPEG, "-v", "error", "-nostdin", "-ss", f"{t:.3f}", "-i", str(path), "-frames:v", "1",
                          "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgba", "-"],
                         stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 4) if len(raw) == w * h * 4 else None


def contact_sheet(path, info, out, count=9):
    """Evenly spaced frames, first and last included. Transparent areas show as a checkerboard."""
    long = 480
    k = long / max(info["width"], info["height"])
    w, h = max(2, round(info["width"] * k)), max(2, round(info["height"] * k))
    yy, xx = np.mgrid[:h, :w]
    board = np.where(((yy // 16 + xx // 16) % 2)[..., None], 150, 95).astype(np.uint8).repeat(3, 2)
    last = max(0.0, info["seconds"] - 1.5 / max(info["fps"], 1))
    tiles, see_through = [], False
    for t in np.linspace(0, last, count):
        f = grab(path, t, w, h)
        if f is None:
            tile = np.zeros((h, w, 3), np.uint8)
            cv2.putText(tile, "no frame", (10, h // 2), 0, 0.7, (255, 80, 80), 2, cv2.LINE_AA)
        else:
            a = f[..., 3:].astype(np.uint16)
            see_through |= bool(a.min() < 250)
            tile = ((f[..., :3] * a + board * (255 - a)) // 255).astype(np.uint8)
        for colour, thick in (((0, 0, 0), 4), ((255, 255, 255), 1)):
            cv2.putText(tile, f"{t:.2f}s", (8, 22), 0, 0.6, colour, thick, cv2.LINE_AA)
        tiles.append(cv2.copyMakeBorder(tile, 3, 3, 3, 3, cv2.BORDER_CONSTANT, value=(20, 20, 20)))
    cols = 3 if w >= h else 5
    while len(tiles) % cols:
        tiles.append(np.full_like(tiles[0], 20))
    sheet = np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)])
    cv2.imwrite(str(out), sheet[..., ::-1])
    return see_through


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("video", type=Path)
    p.add_argument("--for", dest="purpose", default="any", choices=["any", "youtube", "shorts", "reels", "overlay"])
    p.add_argument("--seconds", type=float, help="length it should be")
    p.add_argument("--fps", type=float)
    p.add_argument("--size", help="for example 1080x1920")
    a = p.parse_args()

    i = probe(a.video)
    if not i["video"]:
        sys.exit("Stopped: there is no picture in this file.")
    rows = []

    def row(state, what, text):
        rows.append(state)
        print(f"{state:5} {what:13} {text}")

    def want(ok, what, text, bad="FIX"):
        row("ok" if ok else bad, what, text)

    # One full decode: proves every frame reads, and finds black gaps and loudness.
    # Black is looked for only in ordinary videos; an overlay is mostly empty.
    args = ["-i", a.video, "-map", "0:v:0"]
    if a.purpose != "overlay":
        args += ["-vf", "blackdetect=d=0.4:pix_th=0.06"]
    if i["audio"]:
        args += ["-map", "0:a:0", "-af", "ebur128=peak=true"]
    log = run(args + ["-f", "null", "-"])
    frames = int((re.findall(r"frame=\s*(\d+)", log) or [0])[-1])

    row("info", "file", f"{i['video']}, {i['pixels']}, {frames} frames, {i['seconds']:.2f} s")
    if a.size:
        want(f"{i['width']}x{i['height']}" == a.size.lower(), "size", f"{i['width']}x{i['height']} (asked {a.size})")
    elif a.purpose in VERTICAL:
        want(abs(i["width"] / i["height"] - 9 / 16) < 0.01, "size", f"{i['width']}x{i['height']} (should be 9:16)")
    else:
        row("info", "size", f"{i['width']}x{i['height']}")
    if a.fps:
        want(abs(i["fps"] - a.fps) < 0.02, "frame rate", f"{i['fps']:g} (asked {a.fps:g})")
    else:
        row("info", "frame rate", f"{i['fps']:g}")
    if a.seconds:
        want(abs(i["seconds"] - a.seconds) <= 1.5 / max(i["fps"], 1), "length", f"{i['seconds']:.2f} s (asked {a.seconds:g})")
    elif a.purpose in VERTICAL:
        want(i["seconds"] <= VERTICAL[a.purpose], "length", f"{i['seconds']:.1f} s (target up to {VERTICAL[a.purpose]} s)", "LOOK")
    if i["hdr"] and a.purpose != "overlay":
        row("LOOK", "colour", "HDR file. Make sure that is intended for this upload.")

    if i["audio"]:
        summary = log[log.rfind("Summary:"):]
        lufs = float(re.search(r"I:\s*(-?[\d.]+|-inf)", summary)[1])
        peak = float(re.search(r"Peak:\s*(-?[\d.]+|-inf)", summary)[1])
        if lufs <= -69:
            row("LOOK", "sound", "the sound track is silent")
        else:
            want(-16 <= lufs <= -12, "loudness", f"{lufs:.1f} LUFS (aim near -14)", "LOOK")
            want(peak <= -0.5, "sound peak", f"{peak:.1f} dBTP (aim -1 or lower)", "LOOK")
    elif a.purpose != "overlay":
        row("LOOK", "sound", "no sound track")
    for start, end in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log):
        row("LOOK", "black picture", f"{float(start):.2f} s to {float(end):.2f} s")

    sheet = a.video.with_name(a.video.stem + ".check.png")
    see_through = contact_sheet(a.video, i, sheet)
    if a.purpose == "overlay":
        want(i["alpha"] and see_through, "transparency",
             "present" if i["alpha"] and see_through else
             "the file can hold it, but every frame is solid" if i["alpha"] else "none in this file (use ProRes 4444)")
    print(f"\nContact sheet to look at: {sheet}")
    print("Needs fixing." if "FIX" in rows else "Format is fine; look at the sheet and the LOOK lines." if "LOOK" in rows
          else "Format is fine; look at the sheet.")
    sys.exit(1 if "FIX" in rows else 0)


if __name__ == "__main__":
    main()
