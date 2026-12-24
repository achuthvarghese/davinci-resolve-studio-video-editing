"""1. Words arrive one after another: blurred, low and faint, then sharp and settled."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motionkit as mk

SECONDS = 2.6
LINES = ["Small habits", "change the", "whole day"]
WORD_GAP, WORD_TIME = 0.16, 0.55          # seconds between words, seconds each word takes
PAPER, INK, ACCENT = (244, 240, 232), "#1d1d1f", "#e4572e"

font = mk.load_font("Inter.ttf", 158, weight=800)
background = mk.canvas(PAPER)             # static layer: drawn once
words = [(mk.text_sprite(w, font, ACCENT if w == "change" else INK), x, y)
         for w, x, y in mk.layout_words(LINES, font, mk.W / 2, 820, 190)]


def draw(n, t):
    frame = background.copy()
    for i, (sprite, x, y) in enumerate(words):
        k = mk.out_cubic(mk.progress(t, 0.1 + i * WORD_GAP, WORD_TIME))
        mk.place(frame, sprite, x, y + 60 * (1 - k), opacity=k, blur=22 * (1 - k))
    return frame


if __name__ == "__main__":
    mk.render(draw, SECONDS, "t1_blur_in.mp4")
