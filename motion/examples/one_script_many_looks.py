"""One script, several looks. Same words each time; only the LOOKS settings change.

    python one_script_many_looks.py output.mp4
Needs Pillow, NumPy and imageio-ffmpeg. Every look is drawn by code: no footage, no AI."""
import math
import shutil
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

WORDS = ["Munnar", "Day 1"]
W, H, FPS, SECONDS = 540, 960, 30, 4.0
FONTS = Path(__file__).resolve().parent.parent / "fonts"

LOOKS = [
    dict(scene="paper", colors=["#f4f0e8", "#e4572e", "#1d1d1f"], font="Inter.ttf", size=112, motion="blur", seed=1),
    dict(scene="rays", colors=["#ffd23f", "#ff5a36", "#111111"], font="Anton-Regular.ttf", size=165, motion="slam", seed=2),
    dict(scene="hills", colors=["#f7b267", "#5b3a6b", "#fff4e0"], font="PlayfairI.ttf", size=118, motion="type", seed=3),
    dict(scene="hills", colors=["#0b1d3a", "#0e4d45", "#d8f3ff"], font="Inter.ttf", size=100, motion="slam", seed=8),
]


def clamp(k):
    return max(0.0, min(1.0, k))


def out_cubic(k):
    return 1 - (1 - clamp(k)) ** 3


def rgb(color):
    return np.array([int(color[i:i + 2], 16) for i in (1, 3, 5)], float)


def mix(a, b, k):
    return tuple(int(v) for v in rgb(a) * (1 - k) + rgb(b) * k)


def circle(img, x, y, r, color):
    """Drawn at 4x and shrunk, so the edge is smooth."""
    mask = Image.new("L", (W * 4, H * 4))
    ImageDraw.Draw(mask).ellipse([4 * (x - r), 4 * (y - r), 4 * (x + r), 4 * (y + r)], fill=255)
    img.paste(color, (0, 0, W, H), mask.resize((W, H), Image.Resampling.BOX))


def paper(look, t):
    """Plain page with a circle that grows in."""
    base, accent, _ = look["colors"]
    img = Image.new("RGB", (W, H), base)
    r = 150 * out_cubic(t / 0.9)
    circle(img, W * .70, H * .27, r, accent)
    return img


def rays(look, t):
    """Turning sunburst."""
    base, accent, _ = look["colors"]
    img = Image.new("RGB", (W * 2, H * 2), base)
    d = ImageDraw.Draw(img)
    for i in range(12):
        a = i * math.pi / 6 + t * 0.35
        d.polygon([(W, H)] + [(W + 2400 * math.cos(b), H + 2400 * math.sin(b)) for b in (a, a + math.pi / 12)], fill=accent)
    return img.resize((W, H), Image.Resampling.BOX)


def hills(look, t):
    """Sky, sun or moon, and five ridges that slide at different speeds."""
    sky, ground, light = look["colors"]
    fade = np.linspace(0, 0.55, H)[:, None, None]
    column = rgb(sky) * (1 - fade) + rgb(light) * fade
    img = Image.fromarray(np.broadcast_to(column, (H, W, 3)).astype(np.uint8).copy())
    circle(img, W * .62, H * (0.54 - 0.09 * out_cubic(t / SECONDS)), 62, light)
    d = ImageDraw.Draw(img)
    rng = np.random.default_rng(look["seed"])          # a new seed gives new mountains
    xs = np.arange(0, W + 6, 6)
    for i in range(5):
        shift = t * 10 * (i + 1)
        waves = sum(rng.uniform(12, 42) / (j + 1) * np.sin((xs + shift) * rng.uniform(.006, .012) * (j + 1) + rng.uniform(0, 6))
                    for j in range(4))
        ridge = H * (0.55 + 0.09 * i) + waves
        d.polygon(list(zip(xs, ridge)) + [(W, H), (0, H)], fill=mix(sky, ground, 0.35 + 0.16 * i))
    return img


def words(img, look, t):
    color, motion = look["colors"][2], look["motion"]
    big = ImageFont.truetype(str(FONTS / look["font"]), look["size"])
    small = ImageFont.truetype(str(FONTS / look["font"]), look["size"] // 3)
    y = H * (0.20 if look["scene"] == "hills" else 0.52)
    for i, (text, font) in enumerate(zip(WORDS, (big, small))):
        k = clamp((t - 0.4 - 0.5 * i) / 0.6)
        if k <= 0:
            continue
        at = (W / 2, y + i * look["size"] * 0.85)
        layer = Image.new("RGBA", (W, H))
        if motion == "type":                           # letters appear one by one
            left = at[0] - font.getlength(text) / 2
            text = text[:max(1, math.ceil(len(text) * k))]
            ImageDraw.Draw(layer).text((left, at[1]), text, font=font, fill=color, anchor="lm")
        else:
            ImageDraw.Draw(layer).text(at, text, font=font, fill=color, anchor="mm")
        if motion == "blur" and k < 1:                 # soft and low, then sharp
            e = out_cubic(k)
            layer = layer.filter(ImageFilter.GaussianBlur(16 * (1 - e)))
            layer.putalpha(layer.getchannel("A").point(lambda v: int(v * e)))
            layer = layer.transform((W, H), Image.Transform.AFFINE, (1, 0, 0, 0, 1, -40 * (1 - e)))
        if motion == "slam" and k < 1:                 # lands from very large
            s = 1 / (1 + 2.2 * (1 - out_cubic(k)))
            layer = layer.transform((W, H), Image.Transform.AFFINE,
                                    (s, 0, at[0] * (1 - s), 0, s, at[1] * (1 - s)), Image.Resampling.BILINEAR)
        img.paste(layer, (0, 0), layer)
    return img


def main():
    out = sys.argv[1]
    scenes = dict(paper=paper, rays=rays, hills=hills)
    pipe = subprocess.Popen(
        [shutil.which("ffmpeg") or imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W * len(LOOKS)}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17",
         "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for n in range(round(SECONDS * FPS)):
        sheet = Image.new("RGB", (W * len(LOOKS), H))
        for i, look in enumerate(LOOKS):
            sheet.paste(words(scenes[look["scene"]](look, n / FPS), look, n / FPS), (i * W, 0))
        pipe.stdin.write(sheet.tobytes())
    pipe.stdin.close()
    if pipe.wait():
        sys.exit("FFmpeg failed.")
    print("Saved", out)


if __name__ == "__main__":
    main()
