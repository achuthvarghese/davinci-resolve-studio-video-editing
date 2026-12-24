"""Words that move: blur in, rise, pop, fade, drift. One tool, many looks; the settings decide.

    python moving_text.py job.json -o words.mov            transparent, for a track above footage in Resolve
    python moving_text.py job.json -o words.mp4            on a plain colour
    python moving_text.py job.json --still 1.2 -o look.png one moment, to check the design first

job.json needs only "phrases". Everything in DEFAULTS can be changed, and any phrase can override the look:
    {"look": {"enter": "rise"}, "phrases": [
        {"at": 0.2, "until": 2.4, "lines": ["small steps", "*every* day"]},
        {"at": 2.5, "until": 4.0, "lines": ["then *one* leap"], "enter": "slam"}]}
Stars mark the stressed word. Words appear in reading order; give "times" (seconds, one per word)
to match a voice. Letters are never animated one by one, so Malayalam and Hindi stay joined.
"""
import argparse
import json
import random
import sys
from pathlib import Path

import cv2

import motionkit as mk

DEFAULTS = {
    "size": [1080, 1920], "fps": 30,
    "background": [16, 18, 24],                       # used for .mp4 only
    "font": "Inter.ttf", "weight": 700, "text_px": 96, "colour": "#ffffff",
    "stress_font": None, "stress_weight": None, "stress_scale": 1.0, "stress_colour": "#ffd166",
    "x": 0.5, "y": 0.5, "align": "centre", "leading": 1.25,     # x and y are parts of the frame
    "enter": "blur", "leave": "fade",                 # see ENTER and LEAVE
    "enter_s": 0.4, "leave_s": 0.25, "word_gap": 0.12,
    "steps": 0,                                       # 12 = handmade, 0 = smooth
    "drift": 0.0,                                     # pixels a second, upward
    "tilt": 0.0, "seed": 1,                           # random lean per word, up to this many degrees
    "shadow": 0.0,                                    # 0 to 1
}
# What a word looks like at k = 0 (hidden) to 1 (settled): opacity, blur, dy, scale
ENTER = {
    "cut":  lambda k: (1.0, 0, 0, 1),
    "fade": lambda k: (k, 0, 0, 1),
    "blur": lambda k: (k, 0.23 * (1 - mk.out_cubic(k)), 0.25 * (1 - mk.out_cubic(k)), 1),
    "rise": lambda k: (min(1, k * 2), 0, 0.7 * (1 - mk.out_cubic(k)), 1),
    "drop": lambda k: (min(1, k * 2), 0, -0.7 * (1 - mk.out_cubic(k)), 1),
    "pop":  lambda k: (min(1, k * 3), 0, 0, 0.6 + 0.4 * mk.out_back(k)),
    "slam": lambda k: (min(1, k * 2), 0.12 * (1 - mk.out_cubic(k)), 0, 1 + 1.6 * (1 - mk.out_cubic(k))),
}
# The same, for g = 0 (still here) to 1 (gone)
LEAVE = {
    "cut":  lambda g: (1.0, 0, 0, 1),
    "fade": lambda g: (1 - g, 0, 0, 1),
    "blur": lambda g: (1 - g, 0.23 * mk.in_cubic(g), -0.15 * mk.in_cubic(g), 1),
    "rise": lambda g: (1 - g, 0, -0.7 * mk.in_cubic(g), 1),
    "through": lambda g: (1 - mk.in_cubic(g), 0.1 * g, 0, 1 + 3 * mk.in_cubic(g)),
}


def settings(*layers):
    out = dict(DEFAULTS)
    for layer in layers:
        unknown = set(layer) - set(DEFAULTS)
        if unknown:
            sys.exit("Unknown setting: %s. Choose from: %s" % (", ".join(sorted(unknown)), ", ".join(DEFAULTS)))
        out.update(layer)
    if out["enter"] not in ENTER or out["leave"] not in LEAVE:
        sys.exit("enter: %s. leave: %s." % (", ".join(ENTER), ", ".join(LEAVE)))
    return out


def build(phrase, look):
    """Draw each word once and work out where it sits and when it arrives."""
    s = settings(look, {k: v for k, v in phrase.items() if k not in ("at", "until", "lines", "times")})
    w, h = s["size"]
    plain = mk.load_font(s["font"], s["text_px"], s["weight"])
    stress = mk.load_font(s["stress_font"] or s["font"], s["text_px"] * s["stress_scale"], s["stress_weight"] or
                          (None if s["stress_font"] else s["weight"]))
    space, rng, words, count = plain.getlength(" "), random.Random(s["seed"]), [], 0
    top = s["y"] * h - (len(phrase["lines"]) - 1) * s["text_px"] * s["leading"] / 2 + s["text_px"] * 0.35
    for i, line in enumerate(phrase["lines"]):
        parts = [(p.replace("*", ""), "*" in p) for p in line.split()]
        widths = [(stress if hot else plain).getlength(p) for p, hot in parts]
        total = sum(widths) + space * (len(parts) - 1)
        x = s["x"] * w - {"left": 0, "centre": total / 2, "right": total}[s["align"]]
        if x < 0 or x + total > w:
            sys.exit('Too wide for the frame: "%s". Shorten the line or lower text_px.' % line)
        for (text, hot), width in zip(parts, widths):
            sprite = mk.text_sprite(text, stress if hot else plain, s["stress_colour"] if hot else s["colour"])
            # Move the anchor to the middle of the word, so it grows from its own centre.
            lift = s["text_px"] * 0.35
            sprite.anchor = (sprite.anchor[0] + width / 2, sprite.anchor[1] - lift)
            shade = None
            if s["shadow"]:
                pad = int(s["text_px"] * 0.4)
                dark = cv2.copyMakeBorder(sprite.img, pad, pad, pad, pad, cv2.BORDER_CONSTANT)
                dark[..., :3] = 0
                shade = mk.Sprite(mk.gauss(dark, s["text_px"] * 0.1), (sprite.anchor[0] + pad, sprite.anchor[1] + pad))
            at = phrase["times"][count] if "times" in phrase else phrase["at"] + count * s["word_gap"]
            words.append((sprite, shade, x + width / 2, top + i * s["text_px"] * s["leading"] - lift, at,
                          rng.uniform(-s["tilt"], s["tilt"])))
            x, count = x + width + space, count + 1
    if phrase["until"] - s["leave_s"] < words[-1][4] + s["enter_s"]:
        print('Note: "%s" starts leaving before its last word has settled.' % " ".join(phrase["lines"]))
    return s, phrase["until"], words


def paint(frame, phrases, t):
    for s, until, words in phrases:
        now = mk.stepped(t, s["steps"]) if s["steps"] else t
        if now >= until or now < words[0][4]:
            continue
        gone = mk.progress(now, until - s["leave_s"], s["leave_s"]) if s["leave_s"] else 0
        o2, b2, y2, z2 = LEAVE[s["leave"]](gone) if gone else (1, 0, 0, 1)
        cx, cy = s["x"] * s["size"][0], s["y"] * s["size"][1]
        for sprite, shade, x, y, at, lean in words:
            if now < at:
                continue
            k = mk.progress(now, at, s["enter_s"]) if s["enter_s"] else 1
            o1, b1, y1, z1 = ENTER[s["enter"]](k)
            px = s["text_px"]
            # Leaving scales the whole phrase about its middle; arriving scales each word about its own.
            place = dict(x=cx + (x - cx) * z2, y=cy + (y - cy) * z2 + (y1 + y2) * px - s["drift"] * (now - words[0][4]),
                         scale=z1 * z2, angle=lean, blur=(b1 + b2) * px)
            if shade:
                mk.place(frame, shade, opacity=o1 * o2 * s["shadow"], **place)
            mk.place(frame, sprite, opacity=o1 * o2, **place)
    return frame


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("job")
    p.add_argument("-o", "--output", required=True)
    p.add_argument("--still", type=float, help="save one moment as a .png")
    p.add_argument("--overwrite", action="store_true")
    a = p.parse_args()
    out = Path(a.output)
    if out.exists() and not a.overwrite:
        sys.exit("%s exists. Choose another name or add --overwrite." % out)
    if out.suffix not in ((".png",) if a.still is not None else (".mov", ".mp4")):
        sys.exit("Use .png with --still, otherwise .mov (transparent) or .mp4.")
    job = json.loads(Path(a.job).read_text(encoding="utf-8"))
    look = job.get("look", {})
    base = settings(look)
    phrases = [build(x, look) for x in job["phrases"]]
    size, alpha = tuple(base["size"]), out.suffix == ".mov"
    empty = mk.canvas((0, 0, 0, 0) if alpha else tuple(base["background"]), size)

    def draw(n, t):
        return paint(empty.copy(), phrases, t)

    if a.still is not None:
        cv2.imwrite(str(out), cv2.cvtColor(draw(0, a.still), cv2.COLOR_RGB2BGR))
    else:
        mk.render(draw, job.get("seconds") or max(x["until"] for x in job["phrases"]), out, alpha=alpha,
                  fps=base["fps"], size=size)


if __name__ == "__main__":
    main()
