"""2. Fly through one word into the next. Motion blur comes from averaging moments inside a frame."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motionkit as mk

SECONDS = 2.4
CUT = 1.15                                # the moment word one passes the camera
NIGHT, LIME = (16, 18, 32), (214, 255, 92)

# Draw big: the word is enlarged on screen, and a small original would look soft.
font = mk.load_font("Anton-Regular.ttf", 640)
first = mk.text_sprite("GO", font, "#d6ff5c", anchor="mm")
small = mk.load_font("Anton-Regular.ttf", 400)
second = mk.text_sprite("FURTHER", small, "#101220", anchor="mm")
dark, light = mk.canvas(NIGHT), mk.canvas(LIME)


def moment(t):
    if t < CUT:
        k = mk.in_expo(mk.progress(t, 0.45, CUT - 0.45))
        frame = dark.copy()
        mk.place(frame, first, mk.W / 2, mk.H / 2, scale=0.9 + 0.05 * t + 11 * k, angle=-7 * k)
    else:
        k = mk.out_expo(mk.progress(t, CUT, 0.7))
        frame = light.copy()
        mk.place(frame, second, mk.W / 2, mk.H / 2, scale=mk.lerp(0.12, 0.74, k), angle=5 * (1 - k))
    return frame


def draw(n, t):
    fast = 0.75 < t < 1.55                # average moments only where it moves quickly
    return mk.shutter(moment, t, samples=16, open_for=0.7) if fast else moment(t)


if __name__ == "__main__":
    mk.render(draw, SECONDS, "t2_zoom_through.mp4")
