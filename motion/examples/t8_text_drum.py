"""8. A 3-D looking column of words turning like a drum, with thickness. Our own small camera, no 3-D software."""
import math
import numpy as np
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motionkit as mk

SECONDS = 3.0
WORDS = ["WAKE", "WALK", "WRITE", "READ", "REST", "REPEAT"]
FACES, RADIUS, ROW = 12, 560, 285         # faces round the drum, drum size, height of one face
CAMERA, FOCAL, YAW = 2300, 1750, -20      # distance, lens, sideways turn in degrees
COLORS = ["#ffd166", "#ef476f", "#f8f4e3"]

font = mk.load_font("Anton-Regular.ttf", 280)
background = mk.canvas((24, 16, 44))
faces = []
for i in range(FACES):
    sprite = mk.text_sprite(WORDS[i % len(WORDS)], font, COLORS[i % 3], pad=6, anchor="mm")
    dark = sprite.img.copy()
    dark[..., :3] = dark[..., :3] // 3    # the sides of the letters
    faces.append((sprite, dark))


def project(points, turn):
    """3-D points -> screen. Sway around the upright axis, then simple perspective."""
    a = math.radians(turn)
    x = points[:, 0] * math.cos(a) + points[:, 2] * math.sin(a)
    z = -points[:, 0] * math.sin(a) + points[:, 2] * math.cos(a)
    scale = FOCAL / (CAMERA - z)
    x = x - RADIUS * math.sin(a)          # follow the front word, so the column stays centred
    return np.c_[mk.W / 2 + x * scale, mk.H / 2 + points[:, 1] * scale]


def quad(sprite, angle, radius, turn):
    """The four corners of one flat word standing on the drum."""
    c, s = math.cos(angle), math.sin(angle)
    ax, ay = sprite.anchor
    corners = [(-ax, -ay), (sprite.w - ax, -ay), (sprite.w - ax, sprite.h - ay), (-ax, sprite.h - ay)]
    return project(np.array([(x, radius * s + y * c, radius * c - y * s) for x, y in corners]), turn)


def draw(n, t):
    frame = background.copy()
    spin = 2 * math.pi / FACES * (0.4 + 4 * mk.in_out_cubic(mk.progress(t, 0.0, SECONDS)))
    turn = YAW + 38 * mk.smooth(mk.progress(t, 0, SECONDS))
    order = sorted(range(FACES), key=lambda i: math.cos(i * 2 * math.pi / FACES - spin))
    for i in order:                       # far to near
        angle = i * 2 * math.pi / FACES - spin
        front = math.cos(angle)
        if front < 0.12:                  # facing away
            continue
        sprite, dark = faces[i]
        for depth in range(44, 0, -4):    # thickness: dark copies slightly behind
            mk.place_quad(frame, dark, quad(sprite, angle, RADIUS - depth, turn))
        lit = sprite.img.copy()           # words turning away get darker
        lit[..., :3] = mk.cv2.convertScaleAbs(lit[..., :3], alpha=0.35 + 0.65 * front)
        mk.place_quad(frame, lit, quad(sprite, angle, RADIUS, turn))
    return frame


if __name__ == "__main__":
    mk.render(draw, SECONDS, "t8_text_drum.mp4")
