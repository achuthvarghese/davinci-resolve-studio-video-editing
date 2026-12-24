"""Example: a day title and a kilometre counter as two separate layers.
Run:  python examples/title_layers.py"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from layers import export_layers           # noqa: E402
from route_map import ease, load_font      # noqa: E402

W, H, FPS, SECONDS = 1920, 1080, 30, 5.0
TITLE, SUBTITLE, KM = "Munnar", "Day 1", 130


def draw_text(lines, xy, opacity):
    if opacity <= 0:
        return None
    im = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    d, (x, y) = ImageDraw.Draw(im), xy
    for text, size, colour in lines:
        d.text((x, y), text, font=load_font(size), fill=colour + (round(255 * opacity),))
        y += size * 1.2
    return np.asarray(im)


def fade(t, start, end, length=0.5):
    return ease((t - start) / length) * ease((end - t) / length)


def title(t):
    return draw_text([(SUBTITLE, 46, (255, 179, 71)), (TITLE, 130, (255, 255, 255))],
                     (140, 740 + 30 * (1 - ease((t - 0.2) / 0.6))), fade(t, 0.2, 4.6))


def counter(t):
    return draw_text([(f"{round(KM * ease((t - 1.0) / 2.0))} km", 80, (255, 255, 255))], (1480, 850), fade(t, 1.0, 4.6))


if __name__ == "__main__":
    export_layers(ROOT.parent / "renders" / "title_layers", W, H, FPS, SECONDS, {"title": title, "counter": counter},
                  overwrite="--overwrite" in sys.argv)
