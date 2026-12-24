"""Same picture made several ways: six words rise and fade in, with or without a blur that clears.

    python bench_compare.py [output folder]
All use the same size, length and H.264 settings. Approaches whose package is missing are skipped.
Each function's own length is counted as its lines of code; helpers in motionkit are not counted."""
import inspect
import subprocess
import sys
import time
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motionkit as mk

SECONDS, BG, INK = 2.6, (244, 240, 232), (29, 29, 31)
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
FONT = str(mk.FONT_DIR / "Anton-Regular.ttf")
font = mk.load_font(FONT, 190)
WORDS = mk.layout_words(["SMALL HABITS", "CHANGE THE", "WHOLE DAY"], font, mk.W / 2, 820, 230)


def k_at(i, t):
    return mk.out_cubic(mk.progress(t, 0.1 + i * 0.16, 0.55))


def pillow_only(path, blur):
    layers = []
    for word, x, y in WORDS:
        layer = Image.new("RGBA", (int(font.getlength(word)) + 160, 420))
        ImageDraw.Draw(layer).text((80, 280), word, font=font, fill=INK, anchor="ls")
        layers.append((layer, int(x) - 80, int(y) - 280))
    base = Image.new("RGBA", (mk.W, mk.H), BG + (255,))

    def draw(n, t):
        frame = base.copy()
        for i, (layer, x, y) in enumerate(layers):
            k = k_at(i, t)
            if k <= 0:
                continue
            part = layer.filter(ImageFilter.GaussianBlur(22 * (1 - k))) if blur and k < 1 else layer.copy()
            part.putalpha(part.getchannel("A").point(lambda v: int(v * k)))
            frame.alpha_composite(part, (max(x, 0), int(y + 60 * (1 - k))), (max(-x, 0), 0))
        return np.asarray(frame.convert("RGB"))
    mk.render(draw, SECONDS, path)


def motionkit_opencv(path, blur):
    base = mk.canvas(BG)
    sprites = [(mk.text_sprite(w, font, INK), x, y) for w, x, y in WORDS]

    def draw(n, t):
        frame = base.copy()
        for i, (s, x, y) in enumerate(sprites):
            k = k_at(i, t)
            mk.place(frame, s, x, y + 60 * (1 - k), opacity=k, blur=22 * (1 - k) if blur else 0)
        return frame
    mk.render(draw, SECONDS, path)


def naive_float(path, blur):
    """The common beginner way: full-size float layers for every word."""
    sprites = []
    for word, x, y in WORDS:
        layer = Image.new("RGBA", (mk.W, mk.H))
        ImageDraw.Draw(layer).text((x, y), word, font=font, fill=INK, anchor="ls")
        sprites.append(np.asarray(layer).astype(np.float64) / 255)

    def draw(n, t):
        frame = np.ones((mk.H, mk.W, 3)) * np.array(BG) / 255
        for i, s in enumerate(sprites):
            k = k_at(i, t)
            if k <= 0:
                continue
            s = np.roll(s, int(60 * (1 - k)), axis=0)
            if blur and k < 1:
                s = cv2.GaussianBlur(s, (0, 0), max(0.1, 22 * (1 - k)))
            a = s[..., 3:] * k
            frame = frame * (1 - a) + s[..., :3] * a
        return (frame * 255).astype(np.uint8)
    mk.render(draw, SECONDS, path)


def moviepy_composite(path, blur):
    from moviepy import ColorClip, CompositeVideoClip, TextClip
    clips = [ColorClip((mk.W, mk.H), BG, duration=SECONDS)]
    for i, (word, x, y) in enumerate(WORDS):
        start = 0.1 + i * 0.16
        clip = TextClip(font=FONT, text=word, font_size=190, color="#1d1d1f", margin=(80, 80), duration=SECONDS - start)
        top = y - 80 - font.getmetrics()[0]
        amount = lambda t: mk.out_cubic(mk.progress(t, 0, 0.55))
        # The mask carries the opacity; blur must be applied to it by hand.
        clip = clip.with_mask(clip.mask.transform(
            lambda get, t: amount(t) * (cv2.GaussianBlur(get(t), (0, 0), 22 * (1 - amount(t)) + 0.1) if blur and amount(t) < 1 else get(t))))
        clips.append(clip.with_start(start).with_position(lambda t, x=x, top=top: (x - 80, top + 60 * (1 - amount(t)))))
    start = time.perf_counter()
    CompositeVideoClip(clips).write_videofile(path, fps=mk.FPS, codec="libx264", preset="medium", audio=False, logger=None,
                                              ffmpeg_params=["-crf", "16", "-pix_fmt", "yuv420p"])
    print("%s: %.2f" % (path, (time.perf_counter() - start) / SECONDS))


def cairo(path, blur):
    import cairocffi
    if blur:
        raise NotImplementedError("cairo has no blur of its own")
    surface = cairocffi.ImageSurface(cairocffi.FORMAT_ARGB32, mk.W, mk.H)
    c = cairocffi.Context(surface)
    c.select_font_face("Anton")           # must be known to fontconfig
    c.set_font_size(190)

    def draw(n, t):
        c.set_source_rgb(*[v / 255 for v in BG])
        c.paint()
        for i, (word, x, y) in enumerate(WORDS):
            k = k_at(i, t)
            c.set_source_rgba(*[v / 255 for v in INK], k)
            c.move_to(x, y + 60 * (1 - k))
            c.show_text(word)
        surface.flush()
        bgra = np.frombuffer(surface.get_data(), np.uint8).reshape(mk.H, mk.W, 4)
        return cv2.cvtColor(bgra, cv2.COLOR_BGRA2RGB)
    mk.render(draw, SECONDS, path)


def skia_cpu(path, blur):
    import skia
    surface = skia.Surface(np.zeros((mk.H, mk.W, 4), np.uint8))
    f = skia.Font(skia.Typeface.MakeFromFile(FONT), 190)

    def draw(n, t):
        c = surface.getCanvas()
        c.clear(skia.Color(*BG))
        for i, (word, x, y) in enumerate(WORDS):
            k = k_at(i, t)
            p = skia.Paint(AntiAlias=True, Color=skia.Color(*INK, int(255 * k)))
            if blur and 0 < k < 1:
                p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(0.1, 22 * (1 - k))))
            c.drawString(word, x, y + 60 * (1 - k), f, p)
        return cv2.cvtColor(surface.toarray(colorType=skia.kRGBA_8888_ColorType), cv2.COLOR_RGBA2RGB)
    mk.render(draw, SECONDS, path)


def ffmpeg_ass(path, blur):
    """No Python frames: Python only writes a subtitle file; libass draws it."""
    head = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\n"
            "Format: Name,Fontname,Fontsize,PrimaryColour,BorderStyle,Outline,Shadow,Alignment\n"
            "Style: A,Anton,%d,&H001F1D1D,1,0,0,1\n[Events]\nFormat: Layer,Start,End,Style,Text\n")
    ascent, descent = font.getmetrics()
    lines = []
    for i, (word, x, y) in enumerate(WORDS):
        s, low = 0.1 + i * 0.16, y + descent
        tags = r"\move(%d,%d,%d,%d,0,550)\fad(550,0)" % (x, low + 60, x, low)
        if blur:
            tags += r"\blur22\t(0,550,0.4,\blur0)"
        lines.append("Dialogue: 0,0:00:%05.2f,0:00:09.00,A,{%s}%s" % (s, tags, word))
    ass = OUT / "bench.ass"
    ass.write_text(head % (ascent + descent) + "\n".join(lines))
    start = time.perf_counter()
    subprocess.run([mk.ffmpeg_path(), "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                    "color=0xF4F0E8:s=1080x1920:r=30:d=%s" % SECONDS, "-vf", "ass=%s:fontsdir=%s" % (ass, mk.FONT_DIR),
                    "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", path], check=True)
    print("%s: %.2f" % (path, (time.perf_counter() - start) / SECONDS))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    print("%-20s %6s %10s %10s" % ("approach", "lines", "no blur", "with blur"))
    rows = []
    for job in (motionkit_opencv, pillow_only, naive_float, moviepy_composite, cairo, skia_cpu, ffmpeg_ass):
        cells = []
        for blur in (False, True):
            best = None
            for _ in range(1 if job is naive_float else 2):    # best of two runs
                start = time.perf_counter()
                try:
                    job(str(OUT / ("b_%s_%s.mp4" % (job.__name__, "blur" if blur else "plain"))), blur)
                except (ImportError, OSError, NotImplementedError) as why:
                    print("   skipped %s: %s" % (job.__name__, why))
                    break
                best = min(best or 1e9, (time.perf_counter() - start) / SECONDS)
            cells.append("%.2f" % best if best else "-")
        rows.append("%-20s %6d %10s %10s" % (job.__name__, len(inspect.getsource(job).splitlines()), *cells))
    print("\nseconds of render per second of video\n" + "\n".join(rows))
