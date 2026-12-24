"""motionkit: small helpers for making motion graphics with plain Python.

Needs NumPy, Pillow, opencv-python(-headless) and FFmpeg (found through
imageio-ffmpeg, or a system copy). Works on Python 3.9 and newer.

How it works
  * A frame is a NumPy uint8 array, height x width x 3 (RGB), or x 4 when the
    background is transparent.
  * A "sprite" is a small RGBA uint8 image (a word, a sticker) that is drawn
    ONCE and then placed on every frame. Its colour is PREMULTIPLIED by its
    alpha, so blurring and scaling never make dark edges.
  * `render()` calls your draw(n, t) function for each frame and pipes the
    result straight into FFmpeg. No image files are written.
"""
import math
import shutil
import subprocess
import time
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, features

W, H, FPS = 1080, 1920, 30
FONT_DIR = Path(__file__).resolve().parent / "fonts"


# ------------------------------------------------------------------ timing
def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))


def lerp(a, b, k):
    return a + (b - a) * k


def progress(t, start, duration):
    """0 before start, 1 after start+duration, straight line between."""
    return clamp((t - start) / duration)


def stepped(t, fps):
    """Hold time so motion updates only `fps` times a second (12 or 15 looks hand-made)."""
    return math.floor(t * fps + 1e-6) / fps


def smooth(k):
    return k * k * (3 - 2 * k)


def in_cubic(k):
    return k ** 3


def out_cubic(k):
    return 1 - (1 - k) ** 3


def in_out_cubic(k):
    return 4 * k ** 3 if k < 0.5 else 1 - (-2 * k + 2) ** 3 / 2


def out_expo(k):
    return 1.0 if k >= 1 else 1 - 2 ** (-10 * k)


def in_expo(k):
    return 0.0 if k <= 0 else 2 ** (10 * k - 10)


def out_back(k, overshoot=1.7):
    """Goes slightly too far, then settles."""
    return 1 + (overshoot + 1) * (k - 1) ** 3 + overshoot * (k - 1) ** 2


def spring(k, bounces=2.5, damping=6.0):
    return 1.0 if k >= 1 else 1 - math.exp(-damping * k) * math.cos(2 * math.pi * bounces * k)


# -------------------------------------------------------------------- text
def load_font(name, size, weight=None, shaped=True):
    """`weight` is for variable fonts. shaped=True uses Raqm, needed for Malayalam and Hindi."""
    use_raqm = shaped and features.check("raqm")
    if shaped and not use_raqm:
        print("motionkit: Raqm is missing; Malayalam/Hindi will be WRONG. Use a system-text tool instead.")
    engine = ImageFont.Layout.RAQM if use_raqm else ImageFont.Layout.BASIC
    path = Path(name)
    font = ImageFont.truetype(str(path if path.exists() else FONT_DIR / name), int(size), layout_engine=engine)
    if weight is not None:
        axes = font.get_variation_axes()
        # Keep every other axis (width, optical size) at its default.
        font.set_variation_by_axes([clamp(weight, a["minimum"], a["maximum"])
                                    if a["name"] in (b"Weight", "Weight") else a["default"] for a in axes])
    return font


class Sprite:
    """Premultiplied RGBA picture plus the anchor point it is placed by."""

    def __init__(self, img, anchor=None):
        self.img = np.ascontiguousarray(img)
        h, w = self.img.shape[:2]
        self.w, self.h = w, h
        self.anchor = anchor or (w / 2, h / 2)

    @classmethod
    def from_pil(cls, pil, anchor=None):
        return cls(premultiply(np.asarray(pil.convert("RGBA"))), anchor)


def text_sprite(text, font, color="white", pad=24, stroke=0, stroke_color="black", anchor="ls"):
    """A word or line. By default it is placed by its left end on the baseline."""
    x0, y0, x1, y1 = font.getbbox(text, anchor=anchor, stroke_width=stroke)
    ox, oy = pad - math.floor(x0), pad - math.floor(y0)
    img = Image.new("RGBA", (math.ceil(x1) + ox + pad, math.ceil(y1) + oy + pad))
    ImageDraw.Draw(img).text((ox, oy), text, font=font, fill=color, anchor=anchor,
                             stroke_width=stroke, stroke_fill=stroke_color)
    return Sprite.from_pil(img, (ox, oy))


def layout_words(lines, font, center_x, first_baseline, line_height):
    """Positions for each word: [(word, x, baseline_y)], every line centred."""
    out, space = [], font.getlength(" ")
    for i, line in enumerate(lines):
        words = line.split()
        widths = [font.getlength(w) for w in words]
        x = center_x - (sum(widths) + space * (len(words) - 1)) / 2
        for word, width in zip(words, widths):
            out.append((word, x, first_baseline + i * line_height))
            x += width + space
    return out


# ----------------------------------------------------------------- drawing
def premultiply(rgba):
    a = rgba[..., 3:4].astype(np.uint16)
    out = rgba.copy()
    out[..., :3] = (rgba[..., :3] * a + 127) // 255
    return out


def unpremultiply(rgba):
    """Back to ordinary (straight) alpha, which FFmpeg expects. Skips the empty part of the frame."""
    out = rgba.copy()
    x, y, w, h = cv2.boundingRect(rgba[..., 3])
    if w:
        part = rgba[y:y + h, x:x + w]
        out[y:y + h, x:x + w, :3] = cv2.divide(part[..., :3], cv2.cvtColor(part[..., 3], cv2.COLOR_GRAY2BGR), scale=255)
    return out


def canvas(color=(0, 0, 0), size=(W, H)):
    """One full frame. A 4-number colour (premultiplied) makes a transparent-capable frame."""
    return np.full((size[1], size[0], len(color)), color, np.uint8)


def over(dst, src, x, y, opacity=1.0):
    """Paste a premultiplied RGBA array on `dst` in place, at whole-pixel x, y. Clips at the edges."""
    x, y = int(round(x)), int(round(y))
    h, w = src.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, dst.shape[1]), min(y + h, dst.shape[0])
    if x0 >= x1 or y0 >= y1 or opacity <= 0:
        return dst
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]
    if opacity < 1:
        s = cv2.convertScaleAbs(s, alpha=opacity)
    d = dst[y0:y1, x0:x1]
    keep = cv2.cvtColor(255 - s[..., 3], cv2.COLOR_GRAY2BGR if d.shape[2] == 3 else cv2.COLOR_GRAY2BGRA)
    top = s[..., :3] if d.shape[2] == 3 else s
    cv2.add(cv2.multiply(d, keep, scale=1 / 255), top, dst=d)
    return dst


def place(dst, sprite, x, y, scale=1.0, angle=0.0, opacity=1.0, blur=0.0, squash=1.0):
    """Draw a sprite with its anchor at x, y (fractions allowed, so slow motion does not jitter)."""
    if opacity <= 0 or scale <= 0:
        return dst
    a = math.radians(angle)
    c, s = math.cos(a) * scale, math.sin(a) * scale
    m = np.array([[c * squash, -s, 0], [s * squash, c, 0]], np.float64)
    m[:, 2] = np.array([x, y]) - m[:, :2] @ np.array(sprite.anchor)
    corners = np.array([[0, 0, 1], [sprite.w, 0, 1], [0, sprite.h, 1], [sprite.w, sprite.h, 1]]) @ m.T
    pad = int(blur * 3) + 2
    x0, y0 = np.floor(corners.min(0)).astype(int) - pad
    x1, y1 = np.ceil(corners.max(0)).astype(int) + pad
    # Only compute the part that can be seen.
    x0, y0 = max(x0, -pad), max(y0, -pad)
    x1, y1 = min(x1, dst.shape[1] + pad), min(y1, dst.shape[0] + pad)
    if x1 <= x0 or y1 <= y0:
        return dst
    m[:, 2] -= (x0, y0)
    flags = cv2.INTER_AREA if scale < 0.5 else cv2.INTER_LINEAR
    patch = cv2.warpAffine(sprite.img, m, (int(x1 - x0), int(y1 - y0)), flags=flags)
    if blur > 0.3:
        patch = gauss(patch, blur)
    return over(dst, patch, x0, y0, opacity)


def place_quad(dst, img, quad):
    """Stretch a premultiplied RGBA array on to 4 screen points (tl, tr, br, bl): 3-D looking planes."""
    h, w = img.shape[:2]
    q = np.asarray(quad, np.float32)
    x0, y0 = np.maximum(np.floor(q.min(0)).astype(int) - 1, 0)
    x1, y1 = np.minimum(np.ceil(q.max(0)).astype(int) + 1, (dst.shape[1], dst.shape[0]))
    if x1 <= x0 or y1 <= y0:
        return dst
    m = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q - np.float32([x0, y0]))
    return over(dst, cv2.warpPerspective(img, m, (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_LINEAR), x0, y0)


# -------------------------------------------------------------------- blur
def gauss(img, sigma):
    """Gaussian blur. Wide blurs are done at quarter size: far faster, and the eye cannot tell."""
    if sigma < 0.3:
        return img
    if sigma < 8:
        return cv2.GaussianBlur(img, (0, 0), sigma)
    h, w = img.shape[:2]
    small = cv2.resize(img, (max(1, w // 4), max(1, h // 4)), interpolation=cv2.INTER_AREA)
    return cv2.resize(cv2.GaussianBlur(small, (0, 0), sigma / 4), (w, h), interpolation=cv2.INTER_LINEAR)


def direction_blur(img, length, angle=0.0):
    """Streak along one direction. 0 = sideways, 90 = up and down. Length is in pixels."""
    n = int(length) | 1
    if n < 3:
        return img
    if angle % 180 == 0:
        return cv2.blur(img, (n, 1))
    if angle % 180 == 90:
        return cv2.blur(img, (1, n))
    kernel = np.zeros((n, n), np.float32)
    a, c = math.radians(angle), n // 2
    cv2.line(kernel, (round(c - c * math.cos(a)), round(c - c * math.sin(a))),
             (round(c + c * math.cos(a)), round(c + c * math.sin(a))), 1, 1)
    return cv2.filter2D(img, -1, kernel / kernel.sum())


def shutter(draw, t, samples=8, open_for=0.5, fps=FPS):
    """True motion blur: average several moments inside one frame (open_for 0.5 = 180-degree shutter)."""
    total = None
    for i in range(samples):
        f = draw(t + open_for * i / samples / fps)
        total = f.astype(np.uint16) if total is None else cv2.add(total, f, dtype=cv2.CV_16U)
    return cv2.convertScaleAbs(total, alpha=1 / samples)


# ---------------------------------------------------------------- textures
def grain(size=(W, H), strength=6, seed=1):
    """Paper-like noise around 0 (int16). Make it once, then add_grain() each frame."""
    rng = np.random.default_rng(seed)
    fine = rng.normal(0, strength, (size[1], size[0])).astype(np.float32)
    coarse = cv2.resize(rng.normal(0, strength, (size[1] // 8, size[0] // 8)).astype(np.float32), size,
                        interpolation=cv2.INTER_CUBIC)
    g = np.clip(fine * 0.6 + coarse * 0.6, -127, 127).astype(np.int16)
    return cv2.merge([g, g, g])


def add_grain(frame, noise):
    return cv2.add(frame, noise, dtype=cv2.CV_8U)


def torn_mask(mask, grow=22, rough=9, seed=1, detail=14):
    """Grow a cut-out shape and make its edge uneven, like scissors and torn paper."""
    h, w = mask.shape
    rng = np.random.default_rng(seed)
    noise = cv2.resize(rng.normal(0, 1, (max(2, h // detail), max(2, w // detail))).astype(np.float32), (w, h),
                       interpolation=cv2.INTER_CUBIC)
    noise += 0.5 * cv2.GaussianBlur(rng.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 1.5)
    distance = cv2.distanceTransform(255 - cv2.threshold(mask, 127, 255, cv2.THRESH_BINARY)[1], cv2.DIST_L2, 5)
    edge = grow + rough * noise - distance          # above 0 = inside the paper
    out = np.clip(edge * 255 + 127, 0, 255).astype(np.uint8)
    # Drop loose specks: keep the biggest piece only.
    count, labels, stats, _ = cv2.connectedComponentsWithStats((out > 0).astype(np.uint8))
    if count > 2:
        out[labels != 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))] = 0
    return out


# ------------------------------------------------------------------ output
def ffmpeg_path():
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        return shutil.which("ffmpeg") or "ffmpeg"


class FramePipe:
    """with FramePipe("out.mp4") as p: p.write(frame).  alpha=True gives ProRes 4444 .mov with transparency."""

    def __init__(self, path, size=(W, H), fps=FPS, alpha=False, crf=16, preset="medium"):
        self.alpha, self.shape = alpha, (size[1], size[0], 4 if alpha else 3)
        if alpha:
            codec = ["-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le",
                     "-alpha_bits", "16", "-vendor", "apl0"]
        else:
            codec = ["-c:v", "libx264", "-crf", str(crf), "-preset", preset, "-pix_fmt", "yuv420p",
                     "-movflags", "+faststart"]
        self.proc = subprocess.Popen(
            [ffmpeg_path(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba" if alpha else "rgb24",
             "-s", "%dx%d" % size, "-r", str(fps), "-i", "-",
             "-vf", "scale=out_color_matrix=bt709:out_range=tv", *codec,
             "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(path)],
            stdin=subprocess.PIPE)

    def write(self, frame):
        if frame.shape != self.shape or frame.dtype != np.uint8:
            raise ValueError("frame is %s %s, expected %s uint8" % (frame.shape, frame.dtype, self.shape))
        self.proc.stdin.write(unpremultiply(frame) if self.alpha else np.ascontiguousarray(frame))

    def __enter__(self):
        return self

    def __exit__(self, kind, value, trace):
        self.proc.stdin.close()
        if self.proc.wait() and kind is None:
            raise RuntimeError("FFmpeg failed")


def render(draw, seconds, path, alpha=False, fps=FPS, **options):
    """Render draw(n, t) for `seconds`. Prints and returns render seconds per second of video."""
    count, start = round(seconds * fps), time.perf_counter()
    with FramePipe(path, fps=fps, alpha=alpha, **options) as pipe:
        for n in range(count):
            pipe.write(draw(n, n / fps))
    speed = (time.perf_counter() - start) / seconds
    print("%s: %d frames, %.2f s of render per second of video" % (Path(path).name, count, speed))
    return speed
