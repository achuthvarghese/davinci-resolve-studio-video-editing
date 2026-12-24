"""5. A list of rounded pills builds up; earlier ones move up to make room."""
from PIL import Image, ImageDraw
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motionkit as mk

SECONDS = 3.0
ITEMS = [("Plan the shot", "#ffb347"), ("Film it twice", "#ff7f6b"), ("Cut on motion", "#7bd389"), ("Fix the sound", "#6ec5ff")]
GAP, HEIGHT = 0.45, 190                   # seconds between pills, distance between rows

font = mk.load_font("Inter.ttf", 84, weight=700)
background = mk.canvas((22, 22, 26))


def pill(number, text, color):
    s, w, h = 2, int(font.getlength(text)) + 250, 150
    img = Image.new("RGBA", (w * s, h * s))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w * s - 1, h * s - 1], h * s / 2, fill=color)
    d.ellipse([20 * s, 20 * s, 130 * s, 130 * s], fill="#16161a")
    img = img.resize((w, h), Image.Resampling.LANCZOS)
    d = ImageDraw.Draw(img)
    d.text((75, 75), str(number), font=font, fill=color, anchor="mm")
    d.text((170, 75), text, font=font, fill="#16161a", anchor="lm")
    return mk.Sprite.from_pil(img)


pills = [pill(i + 1, *item) for i, item in enumerate(ITEMS)]


def draw(n, t):
    frame = background.copy()
    # How many rows exist now (smooth, not whole numbers): this keeps the group centred.
    rows = sum(mk.out_cubic(mk.progress(t, 0.15 + i * GAP, 0.45)) for i in range(len(pills)))
    top = mk.H / 2 - (rows - 1) * HEIGHT / 2
    for i, p in enumerate(pills):
        k = mk.progress(t, 0.15 + i * GAP, 0.6)
        mk.place(frame, p, mk.W / 2, top + i * HEIGHT, scale=mk.lerp(0.55, 1, mk.spring(k)), opacity=min(1, k * 5))
    return frame


if __name__ == "__main__":
    mk.render(draw, SECONDS, "t5_pills.mp4")
