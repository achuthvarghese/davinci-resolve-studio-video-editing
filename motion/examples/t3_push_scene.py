"""3. One scene pushes the other off screen, streaked sideways, updating only 15 times a second."""
import cv2
import numpy as np
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motionkit as mk

SECONDS = 2.0
START, LENGTH, STEP_FPS = 0.55, 0.6, 15


def scene(top, bottom, disc, word, ink):
    """A simple original picture: colour gradient, disc, hills and one word."""
    ramp = np.linspace(0, 1, mk.H)[:, None, None]
    img = np.broadcast_to(np.array(top) * (1 - ramp) + np.array(bottom) * ramp, (mk.H, mk.W, 3)).astype(np.uint8).copy()
    cv2.circle(img, (mk.W // 2, 760), 260, disc, -1, cv2.LINE_AA)
    xs = np.arange(mk.W + 1)
    for level, dark in ((1180, 0.72), (1360, 0.5)):
        ys = level + 70 * np.sin(xs / 170 + level) + 25 * np.sin(xs / 61)
        hill = np.vstack([np.c_[xs, ys], [[mk.W, mk.H], [0, mk.H]]]).astype(np.int32)
        cv2.fillPoly(img, [hill], tuple(int(c * dark) for c in bottom), cv2.LINE_AA)
    mk.place(img, mk.text_sprite(word, mk.load_font("Anton-Regular.ttf", 250), ink, anchor="mm"), mk.W / 2, 1610)
    return img


a = scene((255, 196, 120), (238, 98, 82), (255, 238, 196), "DAY", "#fff4dc")
b = scene((28, 32, 84), (74, 60, 140), (226, 228, 255), "NIGHT", "#e2e4ff")
strip = np.hstack([a, b])                 # both scenes side by side: the camera slides along
noise = mk.grain(strength=5)


def draw(n, t):
    held = mk.stepped(t, STEP_FPS)
    ease = lambda s: mk.in_out_cubic(mk.progress(s, START, LENGTH))
    x = round(ease(held) * mk.W)
    speed = (ease(held + 1 / STEP_FPS) - ease(held - 1 / STEP_FPS)) / 2 * mk.W
    frame = mk.direction_blur(strip[:, x:x + mk.W], speed * 0.9)
    return mk.add_grain(frame, noise)


if __name__ == "__main__":
    mk.render(draw, SECONDS, "t3_push_scene.mp4")
