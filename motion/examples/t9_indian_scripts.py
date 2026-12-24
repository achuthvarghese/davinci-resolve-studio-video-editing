"""9. Malayalam and Hindi, with correct shaping (Raqm) and without, revealed safely.

Never split these scripts letter by letter: joined shapes break apart. Reveal whole words, or wipe a mask."""
import cv2
import numpy as np
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motionkit as mk

SECONDS = 3.0
ROWS = [("Malayalam", "NotoMal.ttf", "ക്ഷേത്രം കൊച്ചി"), ("Hindi", "NotoDeva.ttf", "हिन्दी में शक्ति")]

background = mk.canvas((250, 244, 230))
small = mk.load_font("Inter.ttf", 46, weight=600)
sprites = []
y = 420
for name, file, text in ROWS:
    mk.place(background, mk.text_sprite(name, mk.load_font("Inter.ttf", 64, weight=800), "#1d1d1f"), 90, y)
    for shaped, note, color in ((True, "shaped with Raqm: correct", "#0b6e4f"), (False, "basic layout: WRONG", "#c1272d")):
        font = mk.load_font(file, 92, weight=700, shaped=shaped)
        y += 200
        sprites.append((mk.text_sprite(text, font, color, pad=40), 90, y))
        mk.place(background, mk.text_sprite(note, small, color), 90, y + 90)
        y += 100
    y += 180


def draw(n, t):
    frame = background.copy()
    for i, (sprite, x, base) in enumerate(sprites):
        k = mk.in_out_cubic(mk.progress(t, 0.15 + i * 0.4, 0.8))
        # Soft-edged wipe: the word is drawn whole, only its visibility moves.
        ramp = np.clip((k * (sprite.w + 120) - np.arange(sprite.w)) / 120, 0, 1).astype(np.float32)
        part = cv2.multiply(sprite.img, np.dstack([np.tile(ramp, (sprite.h, 1))] * 4), dtype=cv2.CV_8U)
        mk.over(frame, part, x - sprite.anchor[0], base - sprite.anchor[1])
    return frame


if __name__ == "__main__":
    mk.render(draw, SECONDS, "t9_indian_scripts.mp4")
