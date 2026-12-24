"""6. Letters rise out of a hidden line, one after another. Latin text only: see t9 for Indian scripts."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motionkit as mk

SECONDS = 2.4
LINES = ["MADE", "WITH", "MATHS"]
STAGGER, TIME = 0.05, 0.6
BASE, STEP = 800, 330

font = mk.load_font("Anton-Regular.ttf", 330)
background = mk.canvas((240, 72, 52))
letters = []
for row, word in enumerate(LINES):
    left = mk.W / 2 - font.getlength(word) / 2
    for i, ch in enumerate(word):
        # Measuring the text up to and including this letter keeps the font's own spacing (kerning).
        x = left + font.getlength(word[:i + 1]) - font.getlength(ch)
        letters.append((mk.text_sprite(ch, font, "#fff3dd", pad=6), x, BASE + row * STEP))


def draw(n, t):
    frame = background.copy()
    for i, (sprite, x, base) in enumerate(letters):
        k = mk.out_expo(mk.progress(t, 0.1 + i * STAGGER, TIME))
        if k > 0:
            window = frame[base - 310:base + 8]          # a view: anything outside it is cut off
            mk.place(window, sprite, x, 310 + 330 * (1 - k), angle=9 * (1 - k))
    return frame


if __name__ == "__main__":
    mk.render(draw, SECONDS, "t6_letters.mp4")
