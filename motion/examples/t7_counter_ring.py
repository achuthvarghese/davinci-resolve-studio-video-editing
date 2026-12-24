"""7. A ring fills while the number counts up. Digits have equal widths, so the number does not shake."""
import cv2
import numpy as np
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motionkit as mk

SECONDS = 2.6
TARGET, RADIUS, THICK = 87, 330, 58
CENTER = (mk.W // 2, 860)
BG, TRACK, FILL = (12, 34, 44), (34, 66, 78), (72, 224, 190)

font = mk.load_font("Inter.ttf", 260, weight=800)
digits = [mk.text_sprite(str(d), font, "white", anchor="ms") for d in range(10)]
cell = max(font.getlength(str(d)) for d in range(10))
percent = mk.text_sprite("%", mk.load_font("Inter.ttf", 130, weight=700), "#48e0be", anchor="ls")
caption = mk.text_sprite("of viewers decide early", mk.load_font("Inter.ttf", 66, weight=500), "#a9c7cf", anchor="ms")
demo = mk.text_sprite("(sample number)", mk.load_font("Inter.ttf", 44, weight=400), "#6f929c", anchor="ms")

SHIFT = 4                                 # OpenCV can place points at 1/16 of a pixel
background = mk.canvas(BG)
cv2.circle(background, CENTER, RADIUS, TRACK, THICK, cv2.LINE_AA)


def arc(img, k):
    if k <= 0:
        return
    a = np.radians(np.linspace(-90, -90 + 360 * k, max(2, int(240 * k))))
    pts = np.c_[CENTER[0] + RADIUS * np.cos(a), CENTER[1] + RADIUS * np.sin(a)]
    fixed = np.round(pts * 2 ** SHIFT).astype(np.int32)
    cv2.polylines(img, [fixed], False, FILL, THICK, cv2.LINE_AA, SHIFT)
    for p in (fixed[0], fixed[-1]):       # round ends
        cv2.circle(img, tuple(int(v) for v in p), int(THICK / 2 * 2 ** SHIFT), FILL, -1, cv2.LINE_AA, SHIFT)


def draw(n, t):
    k = mk.in_out_cubic(mk.progress(t, 0.2, 1.7))
    frame = background.copy()
    arc(frame, k * TARGET / 100)
    text = str(round(k * TARGET))
    pop = 1 + 0.08 * np.sin(np.pi * mk.progress(t, 1.8, 0.35))
    x = CENTER[0] - 55 - cell * (len(text) - 1) / 2
    for ch in text:
        mk.place(frame, digits[int(ch)], x, CENTER[1] + 95, scale=pop)
        x += cell
    mk.place(frame, percent, x - cell / 2 + 6, CENTER[1] + 95)
    mk.place(frame, caption, mk.W / 2, 1400, opacity=mk.progress(t, 0.3, 0.4))
    mk.place(frame, demo, mk.W / 2, 1480, opacity=mk.progress(t, 0.3, 0.4))
    return frame


if __name__ == "__main__":
    mk.render(draw, SECONDS, "t7_counter_ring.mp4")
