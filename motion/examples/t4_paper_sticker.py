"""4. Paper cut-out: rough white edge, soft shadow, 12-steps-a-second wobble. The subject is an original drawing.

For a photo, replace `subject()` with any RGBA image whose background is already removed."""
import math
import cv2
import numpy as np
from PIL import Image, ImageDraw
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motionkit as mk

SECONDS = 2.6
STEP_FPS = 12


def subject():
    """An original potted plant, drawn at 2x and shrunk for smooth edges."""
    s = 2
    img = Image.new("RGBA", (760 * s, 960 * s))
    d = ImageDraw.Draw(img)
    p = lambda *v: [x * s for x in v]
    d.line(p(380, 640, 380, 250), fill="#2f6b4f", width=20 * s)
    for angle, y, size in ((-62, 500, 230), (58, 440, 240), (-40, 330, 230), (38, 290, 220), (0, 240, 210)):
        leaf = Image.new("RGBA", (300 * s, 300 * s))
        ImageDraw.Draw(leaf).ellipse(p(100, 150 - size // 2, 200, 150 + size // 2), fill="#4fa36f", outline="#2f6b4f", width=6 * s)
        ImageDraw.Draw(leaf).line(p(150, 150 - size // 2 + 20, 150, 150 + size // 2), fill="#2f6b4f", width=5 * s)
        a = math.radians(angle)
        cx, cy = 380 + math.sin(a) * size / 2, y - math.cos(a) * size / 2
        img.alpha_composite(leaf.rotate(-angle, resample=Image.Resampling.BICUBIC), (int((cx - 150) * s), int((cy - 150) * s)))
    d.polygon(p(230, 660, 530, 660, 490, 900, 270, 900), fill="#d9693f")
    d.rounded_rectangle(p(210, 620, 550, 690), 14 * s, fill="#ef8354")
    d.ellipse(p(320, 760, 344, 784), fill="#3a1f16")
    d.ellipse(p(416, 760, 440, 784), fill="#3a1f16")
    d.arc(p(345, 770, 415, 825), 20, 160, fill="#3a1f16", width=8 * s)
    return np.asarray(img.resize((760, 960), Image.Resampling.LANCZOS))


def sticker(rgba, seed):
    """Add a white paper border. A different seed gives a slightly different cut."""
    edge = mk.torn_mask(rgba[..., 3], grow=20, rough=5, seed=seed)
    img = np.dstack([np.full_like(edge, 250), np.full_like(edge, 248), np.full_like(edge, 242), edge])
    return mk.Sprite(mk.over(mk.premultiply(img), mk.premultiply(rgba), 0, 0))


art = subject()
looks = [sticker(art, seed) for seed in (1, 2, 3)]     # three cuts, swapped to look hand-made
shadows = []
for look in looks:                                     # shadow: same shape, dark and soft, made once
    shade = np.zeros_like(look.img)
    shade[..., 3] = look.img[..., 3] // 3
    shadows.append(mk.Sprite(mk.gauss(shade, 12), look.anchor))
background = mk.add_grain(mk.canvas((64, 92, 178)), mk.grain(strength=9))
label = mk.text_sprite("water me", mk.load_font("PlayfairI.ttf", 170, weight=700), "#fff8e8", anchor="mm")


def draw(n, t):
    held = mk.stepped(t, STEP_FPS)
    step = int(round(held * STEP_FPS))
    k = mk.progress(held, 0.1, 0.7)
    y = mk.lerp(-700, 800, mk.out_back(k, 1.3)) if k else -700
    angle = 14 * (1 - k) + 2.5 * math.sin(step * 0.9)
    frame = background.copy()
    i = (step // 2) % 3
    mk.place(frame, shadows[i], mk.W / 2 + 18, y + 26, scale=1.12, angle=angle)
    mk.place(frame, looks[i], mk.W / 2, y, scale=1.12, angle=angle)
    j = mk.progress(held, 1.0, 0.4)
    mk.place(frame, label, mk.W / 2, 1540, scale=mk.out_back(j), angle=-4)
    return frame


if __name__ == "__main__":
    mk.render(draw, SECONDS, "t4_paper_sticker.mp4")
