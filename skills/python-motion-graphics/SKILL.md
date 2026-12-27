---
name: "python-motion-graphics"
description: "Make animated overlays and analyse footage with Python for DaVinci Resolve. Use for moving text, maps, counters, lists, paper stickers, maths-based motion, cut detection, render checks or batch video jobs."
---

# Python motion graphics for DaVinci Resolve

Python makes the pieces; Resolve is where they are edited together. Let the video's style (`clip-style-library` or, for travel,
`video-editing-craft`) decide whether an animation is needed at all.

## 1. Python or Resolve?

| Job | Use |
|---|---|
| Choosing moments, trimming, sound, grade, one title, text that may change later | **Resolve** |
| Words behind a person, tracked text, real 3D words with light | **Resolve / Fusion** |
| Captions in one style over many clips, words timed to a voice | **Python** |
| Counter, chart, list, map, sticker, many versions from data | **Python overlay above footage** |
| Whole graphic video with no footage | Python picture, sound finished in Resolve |

A polished video can be made only with Python and FFmpeg. The code is short; judging position, timing and taste takes the work, because
there is no live preview. It is worth it for repeated or exact graphics, not for editing real footage. "Made only in Python" clips often also use
Blender or JavaScript tools (Remotion, Motion Canvas), so do not promise the same result from this set-up.

## 2. Environment rules

Tools and paths below are relative to the root of this repository (`${CLAUDE_PLUGIN_ROOT}` when installed as a plugin).

1. **Use the virtual environment the person already has.** Ask where it is once; do not create another one without asking.
2. Call it by full path: `/path/to/venv/bin/python`. Never install into the system Python.
3. The tools are written for **Python 3.9** or newer. The environment may be shared with other software: never upgrade, downgrade or remove a package already there.
4. Before installing, save `pip freeze --all`, then run `pip install --dry-run --only-binary=:all: -c <that file> <package>`. Stop and ask if it
   would change an existing package. Afterwards run `pip check`.
5. Install only what the present task needs. The tools below need only `requirements.txt`.
6. Work in the person's own project folder. Output goes in `renders/`. Never overwrite source footage.
7. This needs commands to run on the Mac itself. If the session cannot do that, say so.

Versions used and tested, 22 December 2026: Pillow 11.3.0, NumPy 2.0.2, imageio-ffmpeg 0.6.0, opencv-python-headless 5.1.0.95 (no preview windows),
scenedetect 0.6.7.1, moviepy 2.2.1 (1.x examples do not work). Do not assume a system FFmpeg; use `imageio_ffmpeg.get_ffmpeg_exe()`.
**Manim is not used here**: the current version needs Python 3.11 or newer. MoviePy is for joining, trimming and audio only: it was about 8 times slower than
`motionkit` at moving text.

## 3. Tools in this repository

| Tool | Makes |
|---|---|
| `motion/moving_text.py` | Words that blur in, rise, drop, pop, slam, fade or fly past, from a small settings file |
| `motion/motionkit.py` | Building blocks for anything else: easing, text, blur, torn edges, stepped time, paper grain, motion blur, frame output |
| `motion/examples/` | Nine short examples: blur-in, zoom-through, pushed scene, paper sticker, pills, letters, counter ring, 3D-looking text, Indian scripts |
| `python/route_title.py` | A decorative route with a place name |
| `video-toolkit/route_map.py` | A real map with stops or a GPX track |
| `video-toolkit/layers.py` | Each graphic as its own transparent file for Resolve |
| `video-toolkit/check_render.py` | Checks a finished file and saves a contact sheet |
| `video-toolkit/fix_loudness.py` | Brings a finished clip to about -14 LUFS |

On the `research` branch, `research/06-effects-and-depth/effects_reel.py` builds eleven effects with `motionkit` (set `MOTIONKIT` to the `motion` folder), and `research/12-python-and-tools/repositories.md` lists the outside tools checked.
If a tool is missing, get it from https://github.com/achuthvarghese/davinci-resolve-studio-video-editing.

**Moving text**: copy a `.json` from `motion/examples/`, then
`python motion/moving_text.py job.json --still 1.2 -o renders/look.png` to check the design, and
`python motion/moving_text.py job.json -o renders/words.mov` for the transparent overlay.
Stars mark the stressed word; `"times"` matches words to a voice; any phrase can override the look.
It ships with Inter, Anton, Playfair Italic and Noto Malayalam/Devanagari; other fonts by path.

**Alpha warning**: `motionkit` sprites and frames are premultiplied. Its own output converts them. Before passing one to `layers.py`, which expects
normal alpha, call `motionkit.unpremultiply(frame)`.

## 4. Never the same result twice

A script repeats exactly what its settings say, so change the settings to suit the video. The person does not want every video to look alike.
1. Take colours from the footage, fonts from its mood, speed from its pace. Do not ship example colours or text.
2. Change at least three of these from the last video, unless it is a series: material, typeface, entrance, exit, layout, pace, texture.
3. Keep words, colours, fonts, timing, layout and random seed as settings at the top, never buried in drawing code.
4. If settings cannot give the right idea, write a new scene from `motionkit` blocks instead of bending an old one.
5. For an important title, show two or three clearly different stills and recommend one.

## 5. The maths, in plain words

| Idea | On screen | Formula (k runs from 0 to 1) | motionkit |
|---|---|---|---|
| Interpolation | Move from A to B | `A + (B - A) * k` | `lerp` |
| Ease both ends | Start and stop gently | `k*k*(3 - 2*k)` | `smooth` |
| Ease out | Arrive fast, settle softly | `1 - (1 - k)**3` | `out_cubic` |
| Ease in | Start softly, leave fast | `k**3` | `in_cubic` |
| Overshoot | Slightly too far, then back | cubic with a bump | `out_back` |
| Spring | Bounce that settles | `1 - exp(-6*k)*cos(5*pi*k)` | `spring` |
| Stepped time | Handmade, stop-motion feel | `floor(t*12)/12` | `stepped` |
| Sine | Float, sway, pulse | `size * sin(2*pi*speed*t)` | - |
| Circle | Orbit, dial | `x = r*cos(a)`, `y = r*sin(a)` | - |
| Smooth curve | A path through chosen points | Catmull-Rom or Bezier | - |
| Noise | Natural drifting motion | Smooth random values | - |
| Parallax | Near things move more | `shift = camera_move / distance` | - |
| Motion blur | Fast moves look smooth | average several moments in one frame | `shutter` |

Teach these only as far as the video needs. Changing one number and rendering again teaches more than the formula.

## 6. Making an overlay

1. Match the timeline's size and frame rate. For stepped work use a 24 fps timeline: 12 and 8 divide evenly.
2. Draw each word or object once, then only move, scale, fade or blur that small picture. Keep frames as uint8. Do wide blurs at quarter size.
3. Draw curves at twice the size and shrink them; use round joints.
4. Transparent output is **ProRes 4444**. H.264 and ProRes 422 lose transparency:
   `-c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le -alpha_bits 16 -vendor apl0`
5. In Resolve, place it on a track above the footage. Tested: it needs no setting changes. If the background is black, check Clip Attributes > Alpha mode. These files use Straight alpha;
   if edges still look dark, try Premultiplied.
6. **Malayalam and Hindi**: Pillow needs Raqm. Check once with `features.check("raqm")`. Without it the letters are wrong. Animate whole words, never letters.
7. For motion that must stay editable inside Resolve, build it in Fusion instead.

## 7. Analysing footage

- **Cuts**: PySceneDetect. Fast zooms and whip moves are counted as cuts, so review its list.
- **Choosing shots**: OpenCV for sharpness, brightness and movement. It cannot judge meaning; view stills as well.
- **Masks and depth**: try Resolve's Magic Mask first. If a model is ever needed, check the licence of its weights: rembg's default model and the larger
  Depth Anything V2 models are not free for commercial use.

## 8. Before calling it finished

- [ ] Stills viewed from entry, middle and exit, and zoomed in on the edges
- [ ] Placed over real footage, bright and dark
- [ ] Text does not touch other shapes
- [ ] Each phrase is still and sharp long enough to read
- [ ] Malayalam or Hindi letters joined, checked in the final file
- [ ] `video-toolkit/check_render.py FILE --for overlay` passes, and its contact sheet was viewed
- [ ] Suits this video, and is not a copy of the last one

## Tested
- On this Mac, 22 December 2026: the packages import, and `route_title.py` renders with working transparency.
- In a Linux container with Python 3.9.25 and matching packages: `moving_text.py` in four looks including Malayalam, all nine examples, and transparency.
  Text took about 0.4-1 second per second of video; zoom-through and 3D-looking text about 3.
- On this Mac, 27 December 2026: `moving_text.py` (one English still) and `route_map.py` (one still) ran and looked right.
  **Raqm is missing there**, so do not use Python for Malayalam or Hindi text on this Mac until that is fixed. Still titles can be typed in Resolve's Text+.
- In Resolve 21.1.1, 27 December 2026: a `moving_text.py` overlay (ProRes 4444, rendered on Linux) imported as Straight alpha by itself, with clean edges, blur and shadow over white, brown and near-black.
- **Not yet tested**: full renders with `motion/` and `video-toolkit/` on this Mac, and cut detection on this Mac.

Details and sources: `research/12-python-and-tools/python-and-resolve.md` on the `research` branch of this repository.