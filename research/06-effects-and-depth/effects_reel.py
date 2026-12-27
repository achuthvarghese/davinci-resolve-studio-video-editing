"""Eleven effects from a reel's list, each built in plain Python on one drawn camera.

    python effects_reel.py demo.mp4            full video with simple sounds
    python effects_reel.py --sheet sheet.jpg   small preview stills of every scene
    python effects_reel.py demo.mp4 --only 5   render scene 5 again, reuse the rest

Needs motionkit.py and its fonts folder (motion/ in the repository). Put this file beside it,
or set MOTIONKIT to that folder. Everything on screen is drawn here: no outside pictures.
"""
import argparse
import math
import os
import subprocess
import sys
import wave
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
for folder in (os.environ.get("MOTIONKIT"), HERE, HERE.parents[1] / "motion"):
    if folder and (Path(folder) / "motionkit.py").exists():
        sys.path.insert(0, str(folder))
        break
import motionkit as mk
from motionkit import W, H, FPS, clamp, lerp, progress

# ---------------------------------------------------------------- settings
PAPER, INK, ACCENT, WHITE = (208, 215, 216), (18, 22, 24), (255, 79, 31), (250, 250, 248)
LENS_XY = (540, 990)            # where the lens sits on screen
CAM = 0.30                      # normal camera size (1 = the full 3000 px drawing)
WORDS = ("LOOK", "CLOSER")
BLOCK = 60                      # pixel-block size; must divide 1080 and 1920
GLYPHS = " .:-=+*xo5S8#BM"      # sorted by how much ink each one really uses
CELL = (12, 18)                 # letter cell; the width must divide 1080
SCENES = [("Cut out subject", 2.6), ("Guidelines and crosshairs", 2.6), ("Macro push in", 1.8),
          ("Pixel block dissolve", 2.0), ("Hard smash", 1.8), ("Detailed crops in a row", 2.4),
          ("Curved path", 2.8), ("Letters popping", 1.8), ("Black to white", 1.6),
          ("Glyph mosaic", 3.0), ("Image in a box", 4.0)]


# ---------------------------------------------------------------- drawn art
def noise(w, h, cell, seed):
    rng = np.random.default_rng(seed)
    small = rng.normal(0, 1, (max(2, h // cell), max(2, w // cell))).astype(np.float32)
    return cv2.resize(small, (w, h), interpolation=cv2.INTER_CUBIC)


def lens_art(d=1300):
    y, x = np.mgrid[0:d, 0:d].astype(np.float32)
    x, y = (x - d / 2) / (d / 2), (y - d / 2) / (d / 2)
    r, a = np.hypot(x, y), np.arctan2(y, x)
    sheen = 0.5 + 0.5 * np.cos(2 * (a + 2.25))              # brushed-metal light
    v = np.zeros((d, d, 3), np.float32)

    def ring(r0, r1, colour):
        m = np.clip((r - r0) * d / 2, 0, 1) * np.clip((r1 - r) * d / 2, 0, 1)
        v[:] = v * (1 - m[..., None]) + np.asarray(colour, np.float32) * m[..., None] \
            if np.ndim(colour) < 3 else v * (1 - m[..., None]) + colour * m[..., None]
    grey = lambda g: np.repeat(g[..., None], 3, 2)
    ring(-1, 1.0, grey(70 + 150 * sheen))                                          # outer metal
    ring(-1, .955, grey(26 + 46 * (np.sin(a * 150) > 0) * (.4 + .6 * sheen)))      # grip ridges
    ring(-1, .80, grey(110 + 125 * sheen))
    ring(-1, .775, grey(20 + 14 * sheen))                                          # engraved ring
    ring(-1, .585, grey(80 + 120 * sheen[::-1]))
    ring(-1, .565, grey(12 + 60 * np.clip((r - .47) / .1, 0, 1) * (np.sin(r * 420) > 0)))
    glass = np.stack([18 + 50 * r, 24 + 60 * r, 48 + 130 * r], -1)                 # coated glass
    glass += np.stack([95 * np.ones_like(r), 30 * r, 110 * r], -1) * np.exp(-((x + .16) ** 2 + (y + .2) ** 2) / .03)[..., None]
    glass += np.asarray([20, 120, 95]) * np.exp(-((x - .17) ** 2 + (y - .2) ** 2) / .02)[..., None]
    ring(-1, .47, glass)
    blades = np.cos(np.pi / 7) / np.cos((a + .3) % (2 * np.pi / 7) - np.pi / 7)
    hole = np.clip((.20 * blades - r) * d / 2, 0, 1)[..., None]
    edge = np.exp(-((r - .20 * blades) / .006) ** 2)[..., None]
    v[:] = v * (1 - hole) + np.asarray([5, 6, 12]) * hole + edge * np.asarray([90, 110, 150])
    for cx, cy, s, g in ((-.2, -.24, .055, 215), (-.11, -.31, .02, 150), (.2, .25, .03, 90)):
        v += g * np.clip(1.5 - np.hypot(x - cx, (y - cy) * 1.25) / s, 0, 1)[..., None]
    alpha = np.clip((1 - r) * d / 2, 0, 1) * 255
    art = Image.fromarray(np.dstack([np.clip(v, 0, 255), alpha]).astype(np.uint8), "RGBA")
    font = mk.load_font("Inter.ttf", 58, 600)
    chars, colours = "50 mm   1:1.8   HAND DRAWN IN PYTHON", {}
    for i, ch in enumerate(chars):                                                 # text round the ring
        ang = math.radians(-176 + i * 172 / (len(chars) - 1))
        t = Image.new("RGBA", (110, 110))
        ImageDraw.Draw(t).text((55, 55), ch, font=font, fill=ACCENT if i < 5 else (225, 228, 230), anchor="mm")
        t = t.rotate(-math.degrees(ang) - 90, Image.BICUBIC)
        art.alpha_composite(t, (int(d / 2 + math.cos(ang) * .68 * d / 2 - 55), int(d / 2 + math.sin(ang) * .68 * d / 2 - 55)))
    return art


def camera_art():
    """A film camera, 3000 x 2000, transparent background. The lens centre is at 1500, 1150."""
    w, h = 3000, 2000
    img = Image.new("RGBA", (w, h))

    def part(box, radius, top, bottom, texture=None):
        x0, y0, x1, y1 = box
        ramp = np.linspace(0, 1, y1 - y0, dtype=np.float32)[:, None, None]
        c = np.repeat(np.float32(top) * (1 - ramp) + np.float32(bottom) * ramp, x1 - x0, 1)
        if texture is not None:
            c = c + texture[:y1 - y0, :x1 - x0, None]
        mask = Image.new("L", (x1 - x0, y1 - y0))
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, x1 - x0 - 1, y1 - y0 - 1), radius, fill=255)
        img.paste(Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)), (x0, y0), mask)
    brushed = cv2.blur(np.random.default_rng(3).normal(0, 26, (1700, 3000)).astype(np.float32), (91, 1)) * 2
    grain = cv2.GaussianBlur(np.random.default_rng(4).normal(0, 1, (1700, 3000)).astype(np.float32), (0, 0), 5)
    leather = np.clip((grain - np.roll(grain, (4, 4), (0, 1))) * 190, -26, 34)
    # knobs behind the top plate
    for x0, x1, y0 in ((330, 690, 330), (2230, 2480, 372), (2570, 2760, 410)):
        part((x0, y0, x1, 640), 26, (215, 218, 220), (120, 124, 128), brushed)
        d = ImageDraw.Draw(img)
        for x in range(x0 + 14, x1 - 8, 18):
            d.line((x, y0 + 40, x, 560), fill=(70, 74, 78), width=6)
    part((2300, 316, 2412, 380), 20, (255, 110, 60), (210, 60, 20))                # shutter button
    part((1010, 300, 1990, 760), 90, (226, 229, 231), (150, 154, 158), brushed)    # viewfinder hump
    part((100, 520, 2900, 1880), 150, (46, 49, 52), (24, 26, 28), leather)         # body
    part((100, 520, 2900, 800), 130, (232, 235, 237), (152, 156, 160), brushed)    # top plate
    part((100, 700, 2900, 806), 0, (166, 170, 174), (142, 146, 150), brushed)
    part((100, 1740, 2900, 1880), 70, (186, 190, 194), (112, 116, 120), brushed)   # base
    part((1240, 390, 1760, 640), 44, (30, 33, 36), (12, 14, 16))                   # finder window
    part((1275, 420, 1725, 610), 30, (70, 96, 120), (24, 34, 52))
    part((420, 590, 700, 700), 24, (36, 40, 44), (14, 16, 18))
    part((440, 606, 680, 684), 16, (120, 96, 64), (44, 34, 30))
    d = ImageDraw.Draw(img)
    d.polygon([(1300, 440), (1440, 440), (1350, 596), (1290, 596)], fill=(140, 166, 186))
    d.text((2420, 660), "MODEL 11", font=mk.load_font("Inter.ttf", 74, 800), fill=(40, 44, 48), anchor="mm")
    d.rounded_rectangle((320, 960, 470, 1420), 60, fill=(196, 200, 204), outline=(96, 100, 104), width=8)
    d.ellipse((350, 990, 440, 1080), fill=(120, 124, 128))
    d.ellipse((2560, 930, 2660, 1030), fill=ACCENT, outline=(120, 30, 10), width=8)
    shade = Image.new("RGBA", (w, h))                                              # lens shadow on the body
    ImageDraw.Draw(shade).ellipse((900, 610, 2240, 1880), fill=(0, 0, 0, 170))
    shade = Image.fromarray(mk.gauss(np.asarray(shade), 40))
    shade.putalpha(Image.fromarray(np.minimum(np.asarray(shade)[..., 3], np.asarray(img)[..., 3])))
    img.alpha_composite(shade)
    img.alpha_composite(lens_art(), (850, 500))
    return img


def view_art(w=1240, h=2080):
    """The picture the camera 'takes': layered hills at dusk."""
    y = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    stops = np.float32([[34, 52, 92], [122, 112, 150], [246, 160, 112], [255, 206, 140]])
    pos = [0, .30, .50, .62]
    sky = np.dstack([np.interp(y, pos, stops[:, i]) for i in range(3)]).astype(np.float32)
    img = np.repeat(sky, w, 1)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.hypot(xx - w * .62, yy - h * .47)
    img += np.float32([90, 60, 20]) * np.exp(-(r / 300) ** 2)[..., None]
    img = np.where((r < 92)[..., None], np.float32([255, 240, 205]), img)
    far, near = np.float32([206, 134, 128]), np.float32([16, 30, 42])
    rng = np.random.default_rng(12)
    for i in range(6):
        k = i / 5
        x = np.arange(w) / w
        line = sum(np.sin(x * f * 6.28 + rng.uniform(0, 6.28)) / f for f in (1, 2.3, 4.1, 9, 17)) * lerp(.035, .055, k)
        top = (lerp(.53, .86, k) + line) * h
        depth = (yy - top[None]) / (h * .16)
        colour = far * (1 - k) + near * k
        mist = np.clip(depth, 0, 1)[..., None] * np.float32([235, 170, 140]) * (1 - k) * .35
        img = np.where((depth > 0)[..., None], colour * (1 - .15 * np.clip(depth, 0, 1)[..., None]) + mist, img)
    img += np.random.default_rng(1).normal(0, 3, (h, w, 1))
    return np.clip(img, 0, 255).astype(np.uint8)


def opaque(rgb):
    return np.dstack([rgb, np.full(rgb.shape[:2], 255, np.uint8)])


@lru_cache(None)
def art():
    """Draw everything once per process."""
    a, cam = {}, camera_art()
    full = mk.premultiply(np.asarray(cam))
    a["full"] = full
    a["cam"] = [mk.Sprite(full, (1500, 1150))]                  # full, half, quarter: stays smooth when small
    for f in (2, 4, 8):
        a["cam"].append(mk.Sprite(cv2.resize(full, (3000 // f, 2000 // f), interpolation=cv2.INTER_AREA), (1500 / f, 1150 / f)))
    q = a["cam"][2].img                                          # outline and shadow, at quarter size
    pad = cv2.copyMakeBorder(q[..., 3], 60, 60, 60, 60, cv2.BORDER_CONSTANT)
    ring = cv2.GaussianBlur(cv2.dilate(pad, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))), (0, 0), 1.2)
    a["edge"] = mk.Sprite(cv2.merge([ring] * 4), (435, 347.5))
    sh = mk.gauss(pad, 14)
    zero = np.zeros_like(sh)
    a["shadow"] = mk.Sprite(cv2.merge([zero, zero, zero, sh]), (435, 347.5))
    a["view"] = view_art()
    # the 'photo' the camera is cut out of: a table by a sunlit wall
    room = np.full((H, W, 3), (92, 116, 104), np.float32)
    room += np.linspace(26, -26, W, dtype=np.float32)[None, :, None]
    light = np.zeros((H, W), np.uint8)
    for k in range(3):
        x = 60 + k * 230
        cv2.fillConvexPoly(light, np.int32([[x, 420], [x + 190, 360], [x + 390, 1130], [x + 200, 1190]]), 255)
    room += mk.gauss(light, 14)[..., None] * np.float32([.36, .30, .16])
    t = 1235
    wood = np.float32([150, 98, 62]) + (noise(W, H - t, 60, 5) * 6 + cv2.blur(noise(W, H - t, 3, 6), (301, 3)) * 60)[..., None]
    room[t:] = wood * np.linspace(1.05, .55, H - t, dtype=np.float32)[:, None, None]
    room = mk.gauss(np.clip(room, 0, 255).astype(np.uint8), 5)
    cast = mk.canvas((0, 0, 0, 0), (W, H))
    cv2.ellipse(cast, (560, 1225), (470, 42), 0, 0, 360, (0, 0, 0, 190), -1)
    mk.over(room, mk.gauss(cast, 18), 0, 0)
    a["room"] = room
    word = mk.load_font("Anton-Regular.ttf", 420)
    a["letters"] = []
    for text, base in zip(WORDS, (960, 1420)):
        size = 420 * 880 / word.getlength(text)
        f = mk.load_font("Anton-Regular.ttf", min(size, 460))
        x = 540 - f.getlength(text) / 2
        for ch in text:
            adv, cap = f.getlength(ch), -f.getbbox("H", anchor="ls")[1]
            s = mk.text_sprite(ch, f, WHITE)
            s.anchor = (s.anchor[0] + adv / 2, s.anchor[1] - cap / 2)
            a["letters"].append((s, x + adv / 2, base - cap / 2))
            x += adv
    small, tag = mk.load_font("Inter.ttf", 34, 600), mk.load_font("Inter.ttf", 46, 700)
    a["small"] = lambda s, c=INK: mk.text_sprite(s, small, c)
    a["tags"] = []
    for i, (name, _) in enumerate(SCENES):
        num, wide = str(i + 1), tag.getlength(str(i + 1))
        im = Image.new("RGBA", (int(wide + tag.getlength(name) + 100), 92))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, im.width - 1, 91), 14, fill=INK)
        d.text((36, 62), num, font=tag, fill=ACCENT, anchor="ls")
        d.text((36 + wide + 24, 62), name, font=tag, fill=WHITE, anchor="ls")
        a["tags"].append(mk.Sprite.from_pil(im, (0, 0)))
    gf = mk.load_font("Inter.ttf", 19, 900)
    a["glyphs"] = np.stack(sorted((np.asarray(_glyph(g, gf, *CELL)) for g in GLYPHS), key=np.sum))
    crop = lambda x, y: cv2.resize(_on(full[y:y + 1290, x:x + 430], (150, 160, 164)), (300, 900), interpolation=cv2.INTER_AREA)
    a["crops"] = [opaque(crop(*p)) for p in ((290, 250), (1500, 505), (2170, 250))]
    lens = cv2.resize(_on(full[600:1700, 950:2050], INK), (640, 640), interpolation=cv2.INTER_AREA)
    body = mk.canvas(ACCENT, (640, 640))
    mk.place(body, a["cam"][2], 320, 350, .2 * 4)
    a["faces"] = [opaque(a["view"][620:1260, 440:1080]), opaque(lens), opaque(body)]
    return a


def _glyph(g, font, w, h):
    im = Image.new("L", (w, h))
    ImageDraw.Draw(im).text((w / 2, h / 2), g, font=font, fill=255, anchor="mm")
    return im


def _on(rgba, colour):
    return mk.over(mk.canvas(colour, (rgba.shape[1], rgba.shape[0])), rgba, 0, 0)


def camera(f, x, y, scale, **kw):
    level = 0 if scale > .55 else 1 if scale > .26 else 2 if scale > .13 else 3
    return mk.place(f, art()["cam"][level], x, y, scale * 2 ** level, **kw)


# ------------------------------------------------------------------ scenes
def s1(t, d):
    """Background drops away, the subject stays, gets an edge and a shadow."""
    a, f = art(), mk.canvas(PAPER)
    k = mk.in_cubic(progress(t, 1.0, .45))
    e = progress(t, .55, .3)
    lift = mk.out_back(progress(t, 1.35, .4)) if t > 1.35 else 0
    s = CAM * (1 + .05 * lift)
    if k < 1:
        mk.over(f, opaque(a["room"]), 0, k * H)
    if lift:
        mk.place(f, a["shadow"], LENS_XY[0] + 26 * lift, LENS_XY[1] + 34 * lift, s * 4, opacity=.45 * clamp(lift))
    if e:
        mk.place(f, a["edge"], *LENS_XY, s * 4, opacity=e)
    return camera(f, *LENS_XY, s)


def base_camera(f, s=CAM * 1.05, edge=1.0, x=LENS_XY[0], y=LENS_XY[1]):
    a = art()
    if edge > 0:
        mk.place(f, a["shadow"], x + 26, y + 34, s * 4, opacity=.45 * edge)
        mk.place(f, a["edge"], x, y, s * 4, opacity=edge)
    return camera(f, x, y, s)


def s2(t, d):
    """Lines shoot out from the subject's real edges, then a crosshair locks on the lens."""
    a, f = art(), mk.canvas(PAPER)
    out = clamp((d - t) / .2)
    base_camera(f, edge=clamp((d - t) / .25))
    s, (cx, cy) = CAM * 1.05, LENS_XY
    left, right, top, bottom = cx - 1400 * s, cx + 1400 * s, cy - 850 * s, cy + 730 * s
    layer = f.copy()
    for i, (vertical, p) in enumerate(((True, left), (True, right), (False, top), (False, bottom))):
        k = mk.out_expo(progress(t, .1 + i * .1, .5))
        p = int(round(p))
        if vertical and k > 0:
            cv2.line(layer, (p, int(cy - 720 * k)), (p, int(cy + 720 * k)), INK, 2, cv2.LINE_AA)
        elif k > 0:
            cv2.line(layer, (int(cx - 540 * k), p), (int(cx + 540 * k), p), INK, 2, cv2.LINE_AA)
    k = mk.out_cubic(progress(t, .75, .4))
    if k > 0:
        r = int(lerp(520, 212, k))
        cv2.circle(layer, (cx, cy), r, ACCENT, 5, cv2.LINE_AA)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            cv2.line(layer, (cx + dx * (r - 34), cy + dy * (r - 34)), (cx + dx * (r + 60), cy + dy * (r + 60)), ACCENT, 5, cv2.LINE_AA)
        cv2.line(layer, (cx - 26, cy), (cx + 26, cy), ACCENT, 4, cv2.LINE_AA)
        cv2.line(layer, (cx, cy - 26), (cx, cy + 26), ACCENT, 4, cv2.LINE_AA)
    k = mk.out_cubic(progress(t, 1.15, .3))
    if k > 0:                                                    # a true measurement, not decoration
        y = int(bottom + 90)
        cv2.arrowedLine(layer, (cx, y), (int(lerp(cx, left + 6, k)), y), INK, 3, cv2.LINE_AA, tipLength=.05)
        cv2.arrowedLine(layer, (cx, y), (int(lerp(cx, right - 6, k)), y), INK, 3, cv2.LINE_AA, tipLength=.05)
        mk.place(layer, a["small"]("%d px wide" % round((right - left) * k)), cx - 100, y + 62, opacity=k)
    return cv2.addWeighted(layer, out, f, 1 - out, 0)


def macro(k):
    """One frame of the push. Size is multiplied, not added, so the speed feels even."""
    f = mk.canvas(PAPER)
    s = CAM * 1.05 * (1.75 / (CAM * 1.05)) ** k
    return camera(f, *LENS_XY, s)


def s3(t, d):
    p = lambda u: .96 * mk.in_out_cubic(progress(u, .15, 1.2)) + .04 * progress(u, 0, d)
    speed = p(t + .5 / FPS) - p(t)
    return mk.shutter(lambda u: macro(p(u)), t, samples=6) if speed > .004 else macro(p(t))


def view(shift=0.0, zoom=1.0):
    v = art()["view"]
    w, h = W / zoom, H / zoom
    m = np.float32([[zoom, 0, W / 2 - zoom * (620 + shift)], [0, zoom, H / 2 - zoom * 1040]])
    return cv2.warpAffine(v, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


@lru_cache(None)
def block_order():
    gw, gh = W // BLOCK, H // BLOCK
    y, x = np.mgrid[0:gh, 0:gw]
    away = np.hypot(x - gw / 2 + .5, y - LENS_XY[1] / BLOCK + .5)
    return .55 * away / away.max() + .45 * np.random.default_rng(8).random((gh, gw))


def s4(t, d):
    """Each square swaps at its own moment: first one flat colour, then the real picture."""
    old, new = macro(1), view(20 * t / d)
    k = lerp(-.12, 1.0, progress(t, .2, 1.5))
    gw, gh = W // BLOCK, H // BLOCK
    order = block_order() * .88
    flat = cv2.resize(cv2.resize(new, (gw, gh), interpolation=cv2.INTER_AREA), (W, H), interpolation=cv2.INTER_NEAREST)
    big = lambda m: cv2.resize(m.astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST).astype(bool)
    f = old.copy()
    m = big(k > order)
    f[m] = flat[m]
    m = big(k > order + .12)
    f[m] = new[m]
    return f


def s5(t, d):
    """Calm, hard cut on the hit, too big, settle in four frames, short shake."""
    hit = 16 / FPS
    if t < hit - 1e-6:
        return view(20 + 6 * t)
    u = t - hit
    f = mk.canvas(ACCENT)
    n = round(u * FPS)
    s = [1.25, .62, .40, .335][n] if n < 4 else .35 + .012 * math.exp(-u * 5)
    shake = 26 * math.exp(-u * 9)
    x, y = LENS_XY[0] + shake * math.sin(u * 95), LENS_XY[1] + shake * math.cos(u * 71)
    if n < 3:                                                    # zoom blur: average several sizes
        nxt = [.62, .40, .335][n]
        total = np.zeros((H, W, 3), np.uint16)
        for i in range(8):
            total += camera(f.copy(), x, y, lerp(s, nxt, i / 16))
        return (total // 8).astype(np.uint8)
    mk.place(f, art()["shadow"], x + 30, y + 40, s * 4, opacity=.4)
    return camera(f, x, y, s)


def s6(t, d):
    """Three close details, same size and light, arriving one after another."""
    a, f = art(), mk.canvas(PAPER)
    for i, (img, name) in enumerate(zip(a["crops"], ("Dial", "Lens", "Shutter"))):
        k = mk.out_expo(progress(t, .05 + i * .16, .55))
        x, y = 70 + i * 320, 470
        if k <= 0:
            continue
        drift = int(26 * (t / d))
        pic = np.roll(img, 0, 0)[drift:drift + 860]
        off = (1 - k) * (H - y) * (1 if i % 2 == 0 else -1.1)
        mk.over(f, pic, x, y + off)
        mk.place(f, a["small"](name), x, y + 860 + 52 + off, opacity=k)
    return f


@lru_cache(None)
def curve():
    """An S bend, re-measured so equal steps are equal distances."""
    p = np.float64([(-260, 1500), (420, 1620), (860, 1330), (540, 1030), (230, 740), (640, 480), (1380, 560)])
    pts, n = [], len(p)
    pad = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    for i in range(n - 1):
        a, b, c, e = pad[i:i + 4]
        for u in np.linspace(0, 1, 80, endpoint=False):
            pts.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - e) * u ** 2 + (3 * b - a - 3 * c + e) * u ** 3))
    pts = np.array(pts)
    dist = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    even = np.linspace(0, dist[-1], 600)
    return np.stack([np.interp(even, dist, pts[:, 0]), np.interp(even, dist, pts[:, 1])], 1)


def s7(t, d):
    a, f, c = art(), mk.canvas(PAPER), curve()
    drawn = mk.out_cubic(progress(t, 0, .7))
    for i in range(0, int(599 * drawn), 9):                      # dashed guide line
        cv2.line(f, tuple(np.int32(c[i])), tuple(np.int32(c[min(i + 4, 599)])), INK, 4, cv2.LINE_AA)
    lead = progress(t, .25, d - .35)
    lead = lerp(lead, mk.smooth(lead), .5) * 1.12

    def at(k):
        i = clamp(k) * 598
        j = int(i)
        p = lerp(c[j], c[j + 1], i - j)
        q = c[min(j + 12, 599)] - c[max(j - 12, 0)]
        ang = math.degrees(math.atan2(q[1], q[0]))
        ang = (ang + 90) % 180 - 90                              # lean with the line, never upside down
        return p, ang * .35
    for i, img in enumerate((a["faces"][0], a["faces"][1])):
        k = lead - .17 * (2 - i) - .02
        if 0 < k < 1:
            p, ang = at(k)
            card = mk.Sprite(cv2.copyMakeBorder(img, 26, 26, 26, 26, cv2.BORDER_CONSTANT, value=(250, 250, 248, 255)))
            mk.place(f, card, *p, scale=.36, angle=ang)
    if 0 < lead < 1:
        p, ang = at(lead)
        camera(f, *p, .15, angle=ang)
    return f


def letters(t):
    f = mk.canvas((10, 11, 12))
    for i, (s, x, y) in enumerate(art()["letters"]):
        k = progress(t, .15 + i * 2 / FPS, 7 / FPS)
        if k > 0:
            mk.place(f, s, x, y, scale=lerp(.45, 1, mk.out_back(k, 2.4)), opacity=clamp(k * 3))
    return f


def s8(t, d):
    return letters(t)


def s9(t, d):
    """A circle grows out of the first O; everything inside it is reversed."""
    f = letters(9)
    _, x, y = art()["letters"][1]
    r = int(2100 * mk.in_out_cubic(progress(t, .2, .75)))
    m = np.zeros((H, W), np.uint8)
    cv2.circle(m, (int(x), int(y)), r, 255, -1, cv2.LINE_AA)
    return cv2.absdiff(f, cv2.merge([m, m, m]))


def s10(t, d):
    """Cut the picture into cells; each cell's darkness picks a letter. Then let the picture back in."""
    a, (cw, ch) = art(), CELL
    white = (245, 244, 243)
    pic = base_camera(mk.canvas(white), CAM * 1.12, edge=0)
    gw, gh = W // cw, H // ch + 1
    cells = cv2.resize(cv2.copyMakeBorder(pic, 0, gh * ch - H, 0, 0, cv2.BORDER_REPLICATE), (gw, gh), interpolation=cv2.INTER_AREA)
    dark = 1 - cv2.cvtColor(cells, cv2.COLOR_RGB2GRAY).astype(np.float32) / 245
    rng = np.random.default_rng(int(t * 12))                     # letters flicker 12 times a second
    level = np.clip(dark, 0, 1) ** .8 * (len(GLYPHS) - 1)
    idx = np.clip(level + rng.uniform(-.9, .9, dark.shape) * (dark > .05), 0, len(GLYPHS) - 1).astype(int)
    xx = np.arange(gw)[None] / gw + np.random.default_rng(2).random((gh, gw)) * .25
    idx[xx > 1.3 * progress(t, .05, .7)] = 0                     # type on from the left
    ink = a["glyphs"][idx].transpose(0, 2, 1, 3).reshape(gh * ch, gw * cw)[:H]
    colour = cv2.resize((cells * .72).astype(np.uint8), (W, gh * ch), interpolation=cv2.INTER_NEAREST)[:H]
    f = mk.canvas(white)
    m = cv2.merge([ink] * 3)
    f = cv2.add(cv2.multiply(f, 255 - m, scale=1 / 255), cv2.multiply(colour, m, scale=1 / 255))
    show = cv2.resize((xx < 1.3 * progress(t, 1.6, .7)).astype(np.uint8), (W, gh * ch), interpolation=cv2.INTER_NEAREST)[:H].astype(bool)
    f[show] = pic[show]
    return f


def s11(t, d):
    """First reading: a picture in a frame. Second: the same picture on a turning 3D box."""
    a, f = art(), mk.canvas(PAPER)
    size, cx, cy = 620, 540, 960
    k = mk.in_out_cubic(progress(t, .15, .7))
    if t < 1.5:                                                  # full screen shrinks into the box
        full = view(20)
        x0, x1 = lerp(0, cx - size / 2, k), lerp(W, cx + size / 2, k)
        y0, y1 = lerp(0, cy - size / 2, k), lerp(H, cy + size / 2, k)
        x0, x1, y0, y1 = (int(round(v)) for v in (x0, x1, y0, y1))
        f[y0:y1, x0:x1] = full[y0:y1, x0:x1]
        g = mk.out_cubic(progress(t, .7, .3)) - mk.in_cubic(progress(t, 1.3, .2))
        if g > 0:
            q = int(lerp(90, 26, g))
            cv2.rectangle(f, (x0 - q, y0 - q), (x1 + q, y1 + q), INK, 4, cv2.LINE_AA)
        return f
    turn = 210 * mk.in_out_cubic(progress(t, 1.55, 2.0)) + 6 * progress(t, 1.55, d - 1.55)
    tilt = math.radians(-18 * mk.smooth(progress(t, 1.55, .8)))
    cam_z, half = 1900.0, size / 2
    front = cy_face = None
    face0 = cv2.resize(view(20)[cy - 310:cy + 310, cx - 310:cx + 310], (640, 640), interpolation=cv2.INTER_LINEAR)
    faces = [opaque(face0), a["faces"][1], a["faces"][2], opaque(face0)]
    sh = 1 - .28 * mk.smooth(progress(t, 1.55, .5))              # step back so corners stay in frame

    def project(p):
        x, y, z = p
        y, z = y * math.cos(tilt) - z * math.sin(tilt), y * math.sin(tilt) + z * math.cos(tilt)
        k = (cam_z - half) / (cam_z - z) * sh
        return cx + x * k, cy + y * k
    ground = mk.canvas((0, 0, 0, 0), (W, H))
    cv2.ellipse(ground, (cx, int(cy + 395 * sh + 60)), (330, 46), 0, 0, 360, (0, 0, 0, 150), -1)
    mk.over(f, mk.gauss(ground, 24), 0, 0, progress(t, 1.55, .5))

    def quad(corners, img, bright):
        q = [project(p) for p in corners]
        area = (q[1][0] - q[0][0]) * (q[3][1] - q[0][1]) - (q[3][0] - q[0][0]) * (q[1][1] - q[0][1])
        if area > 1:                                             # only sides that face us
            shade = img.copy()
            shade[..., :3] = cv2.convertScaleAbs(img[..., :3], alpha=bright)
            mk.place_quad(f, shade, q)
    top = np.zeros((64, 64, 4), np.uint8)
    top[:] = (*ACCENT, 255)
    ry = math.radians(-turn)

    def spin(x, y, z):
        return x * math.cos(ry) + z * math.sin(ry), y, -x * math.sin(ry) + z * math.cos(ry)
    h = half
    quad([spin(-h, -h, -h), spin(h, -h, -h), spin(h, -h, h), spin(-h, -h, h)], top, 1)
    for i in range(4):
        b = math.radians(90 * i)
        pts = []
        for x, y in ((-h, -h), (h, -h), (h, h), (-h, h)):
            pts.append(spin(x * math.cos(b) + h * math.sin(b), y, -x * math.sin(b) + h * math.cos(b)))
        facing = math.cos(b + ry)
        quad(pts, faces[i], .55 + .45 * clamp(facing))
    return f


DRAW = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]


def frame(i, t):
    f = DRAW[i](t, SCENES[i][1])
    k = mk.out_cubic(progress(t, 0, .2))
    return mk.over(f, art()["tags"][i].img, 70 - 30 * (1 - k), 210, k)


# ------------------------------------------------------------------- sound
def sounds(path, rate=48000):
    """Simple made-up sounds: one for each visible action."""
    total = sum(d for _, d in SCENES)
    out, rng = np.zeros(int(total * rate) + rate), np.random.default_rng(0)

    def add(at, sig, gain):
        i = int(at * rate)
        out[i:i + len(sig)] += sig[:len(out) - i] * gain
    tt = lambda s: np.arange(int(s * rate)) / rate

    def tick(freq=1800, s=.05):
        x = tt(s)
        return np.sin(2 * np.pi * freq * x) * np.exp(-x * 90)

    def whoosh(s, peak=.6):
        x = tt(s) / s
        n = rng.normal(0, 1, len(x))
        n = np.convolve(n, np.ones(24) / 24, "same") * 3
        env = np.where(x < peak, (x / peak) ** 2, ((1 - x) / (1 - peak)) ** 2)
        return n * env

    def thud(s=.6):
        x = tt(s)
        return np.sin(2 * np.pi * (48 * x + 9 * (1 - np.exp(-x * 26)))) * np.exp(-x * 8) + \
            rng.normal(0, .5, len(x)) * np.exp(-x * 60)
    start = np.r_[0, np.cumsum([d for _, d in SCENES])]
    add(start[0] + 1.0, whoosh(.45), .35); add(start[0] + 1.45, thud(.3), .3)
    for i in range(4):
        add(start[1] + .1 + i * .1, tick(1500 + 200 * i), .22)
    add(start[1] + 1.1, tick(2400, .08), .3)
    add(start[2] + .15, whoosh(1.25, .55), .45)
    for i in range(22):
        add(start[3] + .25 + i * .05, tick(rng.uniform(700, 1700), .03), .14)
    add(start[4] + 16 / FPS, thud(.9), .95)
    for i in range(3):
        add(start[5] + .05 + i * .16, whoosh(.3, .3), .28)
    add(start[6] + .3, whoosh(2.2, .5), .16)
    for i in range(10):
        add(start[7] + .17 + i * 2 / FPS, tick(520 + 50 * i, .07), .32)
    add(start[8] + .2, whoosh(.75, .8), .4)
    for i in range(14):
        add(start[9] + .05 + i * .05, tick(3000, .02), .1)
        add(start[9] + 1.6 + i * .05, tick(2200, .02), .1)
    add(start[10] + .15, whoosh(.7, .5), .28); add(start[10] + 1.05, tick(1500, .07), .3)
    add(start[10] + 1.6, whoosh(1.9, .5), .25)
    out = np.tanh(out[:int(total * rate)] * 1.1) * .7
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes((out * 32767).astype("<i2").tobytes())


# ------------------------------------------------------------------ output
def render_scene(job):
    i, path = job
    cv2.setNumThreads(1)
    mk.render(lambda n, t: frame(i, t), SCENES[i][1], path)
    return i


def main():
    p = argparse.ArgumentParser()
    p.add_argument("out", nargs="?", default="effects-demo.mp4")
    p.add_argument("--sheet")
    p.add_argument("--only", type=int, nargs="*")
    p.add_argument("--parts", default="parts", help="folder for the scene files")
    a = p.parse_args()
    if a.sheet:
        rows = []
        for i, (_, d) in enumerate(SCENES):
            rows.append(np.hstack([cv2.resize(frame(i, round(d * q * FPS) / FPS), (216, 384), interpolation=cv2.INTER_AREA)
                                   for q in (.08, .25, .42, .6, .78, .95)]))
        rows.append(np.full_like(rows[0], 128))
        Image.fromarray(np.vstack([np.hstack(rows[r:r + 2]) for r in range(0, 12, 2)])).save(a.sheet, quality=85)
        return
    parts = Path(a.parts)
    parts.mkdir(exist_ok=True)
    files = [parts / ("%02d.mp4" % (i + 1)) for i in range(len(SCENES))]
    jobs = [(i, f) for i, f in enumerate(files) if (not a.only or i + 1 in a.only)]
    with ProcessPoolExecutor(4) as pool:
        list(pool.map(render_scene, jobs))
    sounds(parts / "sound.wav")
    (parts / "list.txt").write_text("".join("file '%s'\n" % f.name for f in files))
    subprocess.run([mk.ffmpeg_path(), "-y", "-loglevel", "error", "-f", "concat", "-i", str(parts / "list.txt"),
                    "-i", str(parts / "sound.wav"), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", a.out], check=True)


if __name__ == "__main__":
    main()
