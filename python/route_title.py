"""Animated travel route with a place name, on a transparent background.

Edit the settings below, then run from the repository folder:
    /path/to/venv/bin/python python/route_title.py
It writes a ProRes 4444 file with transparency. Place it above footage in Resolve.
The route is decorative, not real map coordinates."""
import math
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

PLACE = "Munnar"
SUBTITLE = "Day 1"
WIDTH, HEIGHT, FPS = 1920, 1080, 30      # vertical video: 1080, 1920
ACCENT = (255, 179, 71)
# Points as fractions of the frame: (0, 0) is top left, (1, 1) is bottom right.
POINTS = [(0.15, 0.75), (0.29, 0.55), (0.43, 0.66), (0.57, 0.43), (0.74, 0.48)]
FONTS = [("/System/Library/Fonts/HelveticaNeue.ttc", 1),   # Mac, bold face
         ("/System/Library/Fonts/Helvetica.ttc", 1),
         ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 0)]
OUTPUT = Path(__file__).resolve().parent.parent / "renders" / "route_title_python.mov"

# Timing in seconds.
DRAW_START, DRAW_TIME, TEXT_TIME, HOLD, FADE = 0.3, 2.0, 0.8, 1.4, 0.5
TOTAL = DRAW_START + DRAW_TIME + TEXT_TIME + HOLD + FADE

SS = 2                                   # draw at 2x, then shrink: smooth edges
UNIT = min(WIDTH, HEIGHT) / 1080 * SS    # sizes below are for a 1080 frame


def ease(t):
    """Slow start, fast middle, slow stop."""
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def smooth_curve(points, steps=150):
    """A smooth line through every point (Catmull-Rom), evenly spaced by distance."""
    p = np.array(points, float) * [WIDTH * SS, HEIGHT * SS]
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    t = np.linspace(0, 1, steps, endpoint=False)[:, None]
    parts = [0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2
                    + (3 * b - a - 3 * c + d) * t**3)
             for a, b, c, d in zip(p, p[1:], p[2:], p[3:])]
    line = np.vstack(parts + [p[-2:-1]])
    dist = np.r_[0, np.cumsum(np.hypot(*np.diff(line, axis=0).T))]
    even = np.linspace(0, dist[-1], len(line))
    return np.c_[np.interp(even, dist, line[:, 0]), np.interp(even, dist, line[:, 1])]


def load_font(size):
    for path, index in FONTS:
        if Path(path).exists():
            return ImageFont.truetype(path, int(size), index=index)
    sys.exit("No font found. Add a font path to FONTS.")


def dot(draw, xy, radius, color):
    r = radius * UNIT
    draw.ellipse([xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r], fill=color)


def make_words(end, top):
    """The two lines of text on their own layer, above the route."""
    layer = Image.new("RGBA", (WIDTH * SS, HEIGHT * SS))
    d = ImageDraw.Draw(layer)
    big, small = load_font(104 * UNIT), load_font(42 * UNIT)
    w = max(d.textlength(PLACE, big), d.textlength(SUBTITLE, small))
    margin = 60 * UNIT
    x = min(max(end[0] - w / 2, margin), WIDTH * SS - margin - w)
    y = top - 45 * UNIT
    edge = dict(fill="white", stroke_width=int(3 * UNIT), stroke_fill=(0, 0, 0, 150))
    d.text((x, y), PLACE, font=big, anchor="ls", **edge)
    d.text((x, y - 112 * UNIT), SUBTITLE, font=small, anchor="ls", **edge)
    return layer


def with_opacity(img, amount):
    if amount >= 1:
        return img
    out = img.copy()
    out.putalpha(img.getchannel("A").point(lambda v: int(v * amount)))
    return out


def main():
    curve = smooth_curve(POINTS)
    end = curve[-1]
    words = make_words(end, curve[:, 1].min())
    OUTPUT.parent.mkdir(exist_ok=True)
    ffmpeg = subprocess.Popen(
        [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error",
         "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS), "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv",
         "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le",
         "-alpha_bits", "16", "-vendor", "apl0",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(OUTPUT)],
        stdin=subprocess.PIPE)

    for n in range(round(TOTAL * FPS)):
        t = n / FPS
        frame = Image.new("RGBA", (WIDTH * SS, HEIGHT * SS))
        d = ImageDraw.Draw(frame)
        tip = int(ease((t - DRAW_START) / DRAW_TIME) * (len(curve) - 1))
        if tip > 0:
            d.line([tuple(p) for p in curve[:tip + 1]], fill=ACCENT, width=int(12 * UNIT), joint="curve")
            for p in curve[:tip + 1]:                # round joints: no nicks on the edges
                dot(d, p, 6, ACCENT)
        dot(d, curve[0], 17, "white")
        k = (t - DRAW_START - DRAW_TIME) / TEXT_TIME
        if k < 0:
            dot(d, curve[tip], 17, "white")          # stays on the tip of the line
        else:
            k = min(k, 1.0)
            # A sine wave that shrinks: the end dot bounces and settles.
            dot(d, end, 23 * (1 + 0.6 * math.exp(-5 * k) * math.sin(14 * k)), ACCENT)
            shift = int((1 - ease(k)) * 40 * UNIT)
            moved = Image.new("RGBA", frame.size)
            moved.paste(words, (0, shift))
            frame.alpha_composite(with_opacity(moved, ease(k)))
        frame = frame.resize((WIDTH, HEIGHT), Image.Resampling.BOX)
        appear = min((t + 1 / FPS) / DRAW_START, 1.0)
        leave = min((TOTAL - t) / FADE, 1.0)
        ffmpeg.stdin.write(with_opacity(frame, appear * leave).tobytes())

    ffmpeg.stdin.close()
    if ffmpeg.wait():
        sys.exit("FFmpeg failed.")
    print(f"Saved {OUTPUT} ({round(TOTAL * FPS)} frames)")


if __name__ == "__main__":
    main()
