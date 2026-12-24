#!/usr/bin/env python3
"""Small colour helpers for planning and checking a grade. Reads files, never changes them.

  python colour_tools.py palette  IMAGE_OR_VIDEO [--at 1,3,5] [--k 6]   base/support/accent colours
  python colour_tools.py stats    IMAGE_OR_VIDEO [--at 1,3,5]           black, white, cast, saturation
  python colour_tools.py contrast FG BG [BG2 ...]                       text contrast, hex colours
  python colour_tools.py text     FG IMAGE_OR_VIDEO x,y,w,h [--at 1]    text contrast on the real frame

Use graded or normalised SDR (Rec.709) material. HDR and Log files must be converted first.
Needs numpy and opencv-python-headless.
"""
import argparse
import sys

import cv2
import numpy as np

LUMA = np.array([0.2126, 0.7152, 0.0722])


def frames(path, times):
    """RGB float frames (0-1), long side at most 480 px."""
    image = cv2.imread(path)
    if image is not None:
        found = [image]
    else:
        clip = cv2.VideoCapture(path)
        if not clip.isOpened():
            sys.exit("Cannot open " + path)
        fps = clip.get(cv2.CAP_PROP_FPS) or 25
        length = clip.get(cv2.CAP_PROP_FRAME_COUNT) / fps
        found = []
        for t in times or [length * f for f in (0.1, 0.3, 0.5, 0.7, 0.9)]:
            clip.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
            ok, frame = clip.read()
            if ok:
                found.append(frame)
        if not found:
            sys.exit("No frames could be read from " + path)
    out = []
    for f in found:
        scale = min(1.0, 480 / max(f.shape[:2]))
        small = cv2.resize(f, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
        out.append(cv2.cvtColor(small, cv2.COLOR_BGR2RGB) / 255.0)
    return out


def to_linear(c):
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def to_oklab(rgb):
    lin = to_linear(np.asarray(rgb, float))
    lms = lin @ np.array([[0.4122214708, 0.2119034982, 0.0883024619],
                          [0.5363325363, 0.6806995451, 0.2817188376],
                          [0.0514459929, 0.1073969566, 0.6299787005]])
    return np.cbrt(lms) @ np.array([[0.2104542553, 1.9779984951, 0.0259040371],
                                    [0.7936177850, -2.4285922050, 0.7827717662],
                                    [-0.0040720468, 0.4505937099, -0.8086757660]])


def to_hex(rgb):
    return "#%02x%02x%02x" % tuple(int(round(v * 255)) for v in np.clip(rgb, 0, 1))


def from_hex(text):
    t = text.lstrip("#")
    if len(t) != 6:
        sys.exit("Use six-digit hex colours, for example #ffd600")
    return np.array([int(t[i:i + 2], 16) / 255 for i in (0, 2, 4)])


def contrast(a, b):
    la, lb = (float(to_linear(np.asarray(c)) @ LUMA) for c in (a, b))
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def clusters(pixels, k):
    """k-means in OKLab. Returns (mean RGB, share of pixels), largest first."""
    k = min(k, len(pixels))
    lab = to_oklab(pixels).astype(np.float32)
    cv2.setRNGSeed(1)
    stop = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 60, 1e-4)
    _, label, _ = cv2.kmeans(lab, k, None, stop, 4, cv2.KMEANS_PP_CENTERS)
    label = label.ravel()
    groups = [(pixels[label == i].mean(0), float((label == i).mean())) for i in range(k) if (label == i).any()]
    return sorted(groups, key=lambda g: -g[1])


def palette(args):
    px = np.concatenate([f.reshape(-1, 3) for f in frames(args.file, args.at)])
    rng = np.random.default_rng(1)
    if len(px) > 60000:
        px = px[rng.choice(len(px), 60000, replace=False)]
    print("Main colours (share of frame):")
    for c, share in clusters(px, args.k):
        L, a, b = to_oklab(c)
        print("  %s  %4.0f%%  lightness %.2f  strength %.2f  hue %3.0f" %
              (to_hex(c), share * 100, L, np.hypot(a, b), np.degrees(np.arctan2(b, a)) % 360))
    # Second pass: strong colours that cover little of the frame are missed above.
    lab = to_oklab(px)
    strength = np.hypot(lab[:, 1], lab[:, 2])
    strong = px[strength > max(0.10, np.percentile(strength, 95))]
    print("Accent candidates (strongest colours, share of frame):")
    if len(strong) < 30:
        print("  none: this footage has no strong colour, choose an accent by hand")
        return
    for c, share in clusters(strong, 3):
        print("  %s  %4.1f%%" % (to_hex(c), share * 100 * len(strong) / len(px)))
    print("Skin is not removed: skip any candidate that is a face or hand.")


def stats(args):
    for i, f in enumerate(frames(args.file, args.at), 1):
        px = f.reshape(-1, 3)
        y = px @ LUMA
        dark = px[y <= np.percentile(y, 2)].mean(0)
        light = px[y >= np.percentile(y, 98)].mean(0)
        sat = px.max(1) - px.min(1)
        clip = (px >= 0.996).any(1).mean() * 100
        crush = (px <= 0.004).all(1).mean() * 100
        print("frame %d  black %2.0f%%  middle %2.0f%%  white %2.0f%%  colour spread %2.0f%%  clipped %.1f%%  crushed %.1f%%" %
              (i, np.percentile(y, 1) * 100, np.median(y) * 100, np.percentile(y, 99) * 100, sat.mean() * 100, clip, crush))
        print("         darkest R/G/B %s   brightest R/G/B %s" %
              ("/".join("%.0f" % (v * 100) for v in dark), "/".join("%.0f" % (v * 100) for v in light)))
    print("Uneven R/G/B is a cast only if that area should be neutral. Look at the picture too.")


def verdict(ratio):
    return "good" if ratio >= 4.5 else "large bold text only" if ratio >= 3 else "fails: add a box, outline or darker area"


def contrast_cmd(args):
    fg = from_hex(args.fg)
    for b in args.bg:
        r = contrast(fg, from_hex(b))
        print("%s on %s  %.2f:1  %s" % (args.fg, b, r, verdict(r)))


def text_cmd(args):
    fg = from_hex(args.fg)
    x, y, w, h = [float(v) for v in args.box.split(",")]
    worst = None
    for f in frames(args.file, args.at):
        H, W = f.shape[:2]
        area = f[int(y * H):int((y + h) * H), int(x * W):int((x + w) * W)].reshape(-1, 3)
        if not len(area):
            sys.exit("The box is empty. Give x,y,w,h as fractions of the frame, for example 0.1,0.7,0.8,0.1")
        lum = to_linear(area) @ LUMA
        lf = float(to_linear(fg) @ LUMA)
        ratios = (np.maximum(lum, lf) + 0.05) / (np.minimum(lum, lf) + 0.05)
        r = float(np.percentile(ratios, 5))
        worst = r if worst is None else min(worst, r)
    print("Worst 5%% of the area behind the text: %.2f:1  %s" % (worst, verdict(worst)))


def times(text):
    return [float(v) for v in text.split(",")]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    for name, func in (("palette", palette), ("stats", stats)):
        q = s.add_parser(name)
        q.add_argument("file")
        q.add_argument("--at", type=times)
        q.add_argument("--k", type=int, default=6)
        q.set_defaults(func=func)
    q = s.add_parser("contrast")
    q.add_argument("fg")
    q.add_argument("bg", nargs="+")
    q.set_defaults(func=contrast_cmd)
    q = s.add_parser("text")
    q.add_argument("fg")
    q.add_argument("file")
    q.add_argument("box", help="x,y,w,h as fractions of the frame")
    q.add_argument("--at", type=times)
    q.set_defaults(func=text_cmd)
    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
