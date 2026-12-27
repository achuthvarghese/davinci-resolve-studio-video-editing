# Python compared with Resolve

When to use Python, test results, tools and licences.

## Verdict

*From `clips-and-motion/05-python.md`, section 1. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion05-pythonmd)*

- **Can a polished social video be made only in Python? Yes.** All nine test animations (blur-in words, zoom-through, whip push, paper sticker, pills, letters, counter, 3-D text, Malayalam/Hindi) were made with Python and FFmpeg only, and look clean in the frames we viewed. [tested]
- **Is it easy? The code is short; the design work is not.** Each test is 24-70 lines on top of a 330-line helper module. [tested] There is no canvas to drag things on: position, timing and taste are found by changing numbers and rendering again. With Claude writing the code, the hard part is judging the result. [opinion]
- **Is it worth it?** [opinion]
  - **Yes** for repeated or data-driven pieces: word captions, counters, lists, routes, stickers, the same look across 20 Shorts.
  - **No** for editing real footage: choosing moments, trimming, sound, grading, one-off titles. Resolve is better and stays editable.
  - **Best plan: mix.** Python makes transparent ProRes 4444 pieces; Resolve cuts, grades, mixes sound and exports.
- **"Made only in Python" often hides other tools.** FFmpeg does the encoding even in MoviePy. Some "Python" ball-simulation videos are screen-recorded in OBS and finished in CapCut, as one maker's guide shows. https://pythonic-bounce.beehiiv.com/p/how-to-create-post-and-monetize-bouncing-ball-videos-on-social-media [secondary] Many "code videos" are really JavaScript (section 5).

## Decision table [opinion, based on the evidence below]

*From `clips-and-motion/05-python.md`, section 2. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion05-pythonmd)*

| Job | Python | Resolve | Mix |
|---|---|---|---|
| Choosing moments, trimming, story | | **Yes** | PySceneDetect can mark cuts first |
| Music, voice, sound effects | | **Yes** | Beat times could come from Python |
| Colour grade, skin tones, HDR | | **Yes** | |
| One simple title or lower third | | **Yes** (Text+) | |
| Captions in the same style on many clips | **Yes** (ASS or motionkit) | Works, more handwork | Overlay per clip |
| Counter, ring, chart, map route, list from data | **Yes** | Slow by hand | **Best**: overlay above footage |
| Paper sticker, torn edge, stop-motion wobble | **Yes** | Possible in Fusion | **Best**: overlay |
| Zoom-through or whip between real clips | Only if the whole piece is Python | **Yes** | |
| Whole graphic video with no footage | **Yes** | Yes (Fusion) | Add sound in Resolve |
| Real 3-D objects, lights, shadows | No (Blender instead) | Fusion 3-D | |
| Text behind a person | Possible, slow, licence checks | **Yes, try first** | |
| Text or timing that will change after delivery | Change number, render again | **Yes**, live | |
| 50 versions with different words | **Yes** | Only through scripting | |

## Python against Resolve Studio

*From `clips-and-motion/05-python.md`, section 3. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion05-pythonmd)*

| | Python | Resolve Studio 21 |
|---|---|---|
| Exact, repeatable motion | Excellent | Good (keyframes, expressions) |
| Seeing changes live | Poor: render, look, repeat | Excellent |
| Per-letter animation | Write it yourself | Built in: the follower tool animates individual characters. https://www.blackmagicdesign.com/uk/products/fusion/broadcastgraphics [primary] |
| Ready-made motion graphics | None | Fusion 21 adds Krokodove, "over 70 new motion graphics effects and tools", and MultiText with CSV import. https://www.blackmagicdesign.com/us/support/content/readme/cda0f7a16b79423aa0f99cae5b96e378 [primary] |
| Speed | CPU; see section 4 | Not tested here |
| Malayalam and Hindi | Correct with Raqm or libass [tested] | Still text correct in Text+, and Malayalam in MultiText [tested 27 Dec 2026]. See [Malayalam and Hindi text](../04-text/malayalam-hindi-manglish.md) |
| Cost | Free | Paid licence |

### Resolve's own Python scripting

- **It now needs Studio.** The 21.1 notes say: "Advanced scripting now requires DaVinci Resolve Studio" and "Python 2 is no longer supported." https://www.blackmagicdesign.com/us/support/content/readme/baf7c071c0524fbf8ccc961925c9f443 [primary] Reported again by https://www.pugetsystems.com/blog/2026/09/10/how-davinci-resolve-free-v21-1-scripting-changes-affect-puget-bench/ [secondary]
- **What is left in the free version is reported differently.** One source says the scripting API still works from the free console. https://digitalproduction.com/2026/09/08/resolve-21-1-adds-mcp-and-finally-gets-presets/ [secondary] Another says only Lua stays there. https://davinciresolveclub.com/davinci-resolve-scripting-api.md [secondary]
- **New in 21.1:** add transitions, set fades, speed changes and more Inspector properties, normalise audio, read transcriptions with timing, build multicams; plus a native MCP server for AI assistants. Same Blackmagic page [primary]. Claude and Claude Code are named as supported. https://www.cined.com/davinci-resolve-21-1-released-ai-assistant-integration-via-mcp-individual-hdr-trims-and-python-scripting-moves-to-studio/ [secondary]
- **21.1.1 (6 October 2026)** adds asynchronous calls for scene-cut detection, transcription, Smart Reframe and subtitles. https://digitalproduction.com/2026/10/06/davinci-resolve-21-1-1.md [secondary]
- **It can:** build timelines, import media, insert Fusion titles, import or export Fusion compositions, set zoom, position, crop and opacity. Copy of the 21.0.4 README: https://gist.github.com/X-Raym/2f2bf453fc481b9cca624d7ca0e19de8 [secondary copy of primary; last part not read]
- **It cannot split a clip**, according to the developers of a large Resolve scripting project; they work round it by editing an exported timeline file. https://raw.githubusercontent.com/samuelgursky/davinci-resolve-mcp/main/CHANGELOG.md [secondary]
- **Keyframes:** we saw no general keyframe calls for ordinary clips in the README copy; the same project adds keyframes inside Fusion compositions. Same two links.
- **It is a remote control, not a drawing tool.** It arranges things in Resolve; pictures still come from Fusion or from Python files. [opinion]

## Test results [tested]

*From `clips-and-motion/05-python.md`, section 4. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion05-pythonmd)*

Python 3.9.25 with the same package versions as the Mac: NumPy 2.0.2, Pillow 11.3.0, OpenCV 5.1.0.95, MoviePy 2.2.1, scenedetect 0.6.7.1, imageio-ffmpeg 0.6.0 (it brings FFmpeg 7.0.2 on Linux).
All tests are 1080x1920, 30 fps. Below 1.0 means faster than real time. H.264 encoding is included. Repeat runs varied by up to about 20%.

| # | Test | Render s per video s | Lines | Result and problems found |
|---|---|---|---|---|
| 1 | Word blur-in | 0.65 | 24 | Good |
| 2 | Zoom-through with motion blur | 2.85 | 34 | Good. 8 moments per frame showed visible steps; 16 fixed it and nearly doubled the time |
| 3 | Push with streaks, 15 fps steps | 1.03 | 40 | Good |
| 4 | Paper sticker, 12 fps steps | 1.21 | 70 | Good. First version left loose white specks; fixed |
| 5 | Pills list | 0.53 | 41 | Good |
| 6 | Letter reveal | 0.61 | 31 | Good for Latin letters only |
| 7 | Counter ring | 0.49 | 51 | Good. 87% is a sample number |
| 8 | 3-D text drum | 3.36 | 60 | Good, but it is an illusion: no real light or shadow. Slowest, because each word is drawn 12 times for thickness |
| 9 | Malayalam and Hindi | 0.60 | 38 | Raqm correct, basic layout wrong; see below |

**Same scene, seven ways** (six words rise and fade in; best of two runs, naive version once)

| Approach | No blur | With blur | Lines | Notes |
|---|---|---|---|---|
| FFmpeg + ASS subtitles (libass) | **0.37** | **0.42** | 20 | Fastest. Movement is straight-line only, and font size is measured differently, so words came out smaller |
| Cairo (cairocffi) | 0.43 | none | 21 | Sharp vectors; no blur of its own |
| Skia (skia-python), CPU | 0.52 | 0.56 | 16 | Excellent. On this Linux box it needed a stand-in for a missing graphics library (libEGL) |
| **motionkit** (OpenCV + NumPy) | 0.58 | 0.64 | 11 + helpers | Nothing new to install on the Mac |
| Pillow only | 1.19 | 1.49 | 19 | Simple, about twice as slow |
| MoviePy 2.2.1 compositing | 5.07 | 5.28 | 16 | About 8-9 times slower than motionkit; blur had to be added by hand |
| Naive full-size float layers | 19.9 | 24.0 | 21 | About 35 times slower. This is what careless generated code looks like |

**Transparency:** `prores_ks`, `yuva444p10le`, 16-bit alpha. Alpha written as 0, 32, 64, 128, 191, 255 came back as 0, 32, 64, 129, 192, 255; colours were exact. Sharp and blurred text over white, red and black showed no dark edge. It costs about 2.5-2.9 s per second of video. Not yet imported into Resolve.

**Malayalam and Hindi:** Pillow with Raqm, MoviePy's `TextClip`, and libass all gave correct joined letters. Pillow's basic layout broke both scripts. Never split these scripts letter by letter; reveal whole words or wipe a mask.
Pillow says basic layout does not support advanced features and gives the check `features.check_feature("raqm")`. https://raw.githubusercontent.com/python-pillow/Pillow/main/docs/reference/ImageFont.rst [primary]
The Linux Pillow wheel includes Raqm [tested]; on the Mac it is **missing** [tested 27 Dec 2026], so make Malayalam and Hindi overlays elsewhere, or type still titles in Resolve.

**PySceneDetect:** on the joined demo it found all 8 joins in 2.3 s, plus two false-looking extras that were really the zoom-through and the whip push. Fast effects count as cuts, so review its list.

**Not tested:** movis (its large download did not finish), rembg, MediaPipe, Depth Anything, librosa, PyAV, Blender.

**Import into Resolve:** a transparent overlay from `motion/moving_text.py` works. [tested, Resolve 21.1.1 on a Mac, 27 December 2026] The ProRes 4444 file was read as "Straight" alpha automatically, with no setting changed. Over white, brown and near-black, Resolve's still matched FFmpeg's own composite of the same frame (mean difference 0.33 and 0.42 of 255, at letter edges, from resizing the still). No dark edges; blur and soft shadow correct. Timeline: 1920x1080, 30 fps, DaVinci YRGB, Rec.709 (Scene). The overlay was rendered on Linux.

**On the Mac:** `moving_text.py` and `route_map.py` each made one still correctly. Full renders there are not tested.

### Speed rules that mattered
1. Keep frames as uint8, never full-frame floats.
2. Draw each word or sticker once; then only move, scale, fade or blur that small piece.
3. Do wide blurs at quarter size.
4. Average extra moments (motion blur) only while something moves fast.
5. Pipe frames straight to FFmpeg; do not save PNGs.

## The tools

*From `clips-and-motion/05-python.md`, section 5. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion05-pythonmd)*

Version, date, Python requirement and licence come from each project's PyPI record, `https://pypi.org/pypi/<name>/json` [primary]. "For 3.9" = newest release whose stated requirements and files fit Python 3.9 on a Mac; only the packages listed in section 4 were actually installed.

| Tool | Latest (date) | Python | For 3.9 | Licence | Good at / limits |
|---|---|---|---|---|---|
| MoviePy | 2.2.1 (May 2025) | 3.9+ | 2.2.1 | MIT | Joining, trimming, audio. README: "slower than using ffmpeg directly", and maintainers ask for help. https://raw.githubusercontent.com/Zulko/moviepy/master/README.md [primary] |
| OpenCV (headless) | 5.1.0.95 (Nov 2026) | 3.6+ | same | Apache 2.0; bundled FFmpeg is LGPL. https://raw.githubusercontent.com/opencv/opencv-python/4.x/README.md [primary] | Fast warps, blurs, tracking. Weak at text |
| PySceneDetect | 0.7.4 (Dec 2026) | 3.10+ | 0.6.7.1 | BSD-3 | Finding cuts |
| Pillow | 13.0.0 (Oct 2026) | 3.11+ | 11.3.0 | MIT-CMU | Text and shapes; slow at full-frame work |
| NumPy | 2.5.5 (Nov 2026) | 3.12+ | 2.0.2 | BSD-3 and others | The frame itself |
| skia-python | 144.1 (Oct 2026) | 3.9-3.15 | same | BSD | Best drawing quality and speed; Mac wheels exist. https://raw.githubusercontent.com/kyamagu/skia-python/main/README.md [primary] |
| pycairo | 1.29.2 (Oct 2026) | 3.10+ | no wheel | LGPL-2.1 or MPL-1.1 | Vectors; needs cairo installed. https://raw.githubusercontent.com/pygobject/pycairo/main/README.rst [primary] |
| cairocffi | 1.7.1 (Jun 2024) | 3.8+ | same | BSD | As above; quiet since 2024 |
| PyAV | 19.1.0 (Dec 2026) | 3.12+ | 15.1.0 | BSD-3 | Direct access to frames; more to learn. https://raw.githubusercontent.com/PyAV-Org/PyAV/main/README.md [primary] |
| librosa | 1.1.0 (Dec 2026) | 3.13+ | 0.11.0 | ISC | Beats and onsets |
| beat-this | 1.1.0 (Apr 2026) | 3+ | not checked | MIT | Beat finding |
| madmom | 0.16.1 (Nov 2018) | - | avoid | Parts are CC BY-NC-SA | Old, and marked free for non-commercial use |
| rembg | 2.0.95 (Dec 2026) | 3.12+ | 2.0.61 | MIT code | Cut-outs. **The default model needs a paid licence for commercial use**; each model has its own licence. https://raw.githubusercontent.com/danielgatis/rembg/main/README.md [primary] |
| MediaPipe | 1.5.0 (Dec 2026) | not stated | unclear | Apache 2.0 | Person masks, faces, hands |
| Depth Anything V2 | - | - | not checked | **Small: Apache-2.0. Base, Large, Giant: non-commercial.** https://raw.githubusercontent.com/DepthAnything/Depth-Anything-V2/main/README.md [primary] | Depth maps |
| movis | 0.7.1 (Nov 2023) | 3.9-3.11 | same | MIT | After Effects-style layers and easing; no release for 3 years. https://raw.githubusercontent.com/rezoo/movis/main/README.md [primary] |
| Blender (bpy) | 5.3.1 (Dec 2026) | exactly 3.13 | none | GPL-3.0 | Real 3-D. Use the Blender app, not this environment. An older issue reports Devanagari text not shaped. https://projects.blender.org/blender/blender/issues/105875 [primary] |
| Manim (context only) | 0.22.1 (Oct 2026) | 3.11+ | old 0.19.0 | MIT | Maths explainers. The person decided against it |
| PyMotion | 3.x (Mar 2026) | 3.12+ | none | Source-available, not open source | Many releases in three days; treat with care. https://pypi.org/project/pymotion-studio/ [primary] |
| FFmpeg | - | - | through imageio-ffmpeg | LGPL, or GPL when built with GPL parts. https://raw.githubusercontent.com/FFmpeg/FFmpeg/master/LICENSE.md [primary] | Encoding, filters |
| libass | 0.17.5 (Jun 2026) | - | inside FFmpeg | not checked | Captions; best speed. https://raw.githubusercontent.com/libass/libass/master/README.md [primary] |

- **YouTube money and licences:** these licences cover the software, and we saw none that claims the finished video. What does need checking is **model weights** (rembg, depth) and **fonts**. The tests use only SIL Open Font License fonts. This is not legal advice. [opinion]
- **MoviePy speed, second source:** a rival library's own benchmark has MoviePy 2.2.1 about 3.8 times slower overall and 4.5 times slower with a text overlay. https://www.mintlify.com/francozanardi/movielite/resources/performance-benchmarks [secondary, interested party]
- **MoviePy 2 dropped** ImageMagick and OpenCV and now uses Pillow, so older tutorials fail. https://raw.githubusercontent.com/Zulko/moviepy/master/docs/getting_started/updating_to_v2.rst [primary]

### Often mistaken for Python

| Tool | Language | State and licence |
|---|---|---|
| Remotion | React / JavaScript | Free for individuals and companies of up to 3 people; larger ones pay. https://raw.githubusercontent.com/remotion-dev/remotion/HEAD/LICENSE.md [primary] |
| Motion Canvas | TypeScript | MIT; newest entry in its change log is 3.17.2, December 2024. https://raw.githubusercontent.com/motion-canvas/motion-canvas/main/CHANGELOG.md [primary] |
| Revideo | TypeScript | MIT. https://raw.githubusercontent.com/redotvideo/revideo/main/README.md [primary] |
| HyperFrames | HTML, CSS, JavaScript | Apache 2.0; made for AI agents such as Claude Code; needs Node 22.19+. https://raw.githubusercontent.com/heygen-com/hyperframes/main/README.md [primary] |

If the person later wants the smoothest code-made graphics, HTML-based tools have better layout and preview than plain Python. [opinion] They are separate from the chosen Python setup and were not tested.

## Real examples

*From `clips-and-motion/05-python.md`, section 6. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion05-pythonmd)*

| Example | What it shows |
|---|---|
| 3Blue1Brown source code: https://github.com/3b1b/videos (README opened) [primary] | A major YouTube channel, "almost entirely" made with Manim. The maker demonstrates the process: https://youtu.be/rbu7Zu5X1zI (link not opened) |
| MoviePy gallery: https://raw.githubusercontent.com/Zulko/moviepy/v1.0.3/docs/gallery.rst [primary] | A 60-cover song mix edited in code, with its notebook; piano animations from MIDI. Old, and written for MoviePy 1 |
| Zulko, vector animations: https://zulko.github.io/blog/2014/09/20/vector-animations-with-python [primary] | Loops in about 5-30 lines each; one needed "a few dozens random tries" to look right |
| Zulko, data animations: https://zulko.github.io/blog/2014/11/29/data-animations-with-python-and-moviepy/ [primary] | Any library that gives a picture array can make video |
| MovieLite's own demo, with code: https://raw.githubusercontent.com/francozanardi/movielite/main/README.md [primary] | Logo-style animation made in Python |
| Stack Builders: https://www.stackbuilders.com/insights/python-video-generation/ [secondary] | 10-second logo animation; useful for bulk personal versions |

We did not find a well-documented **polished Instagram-style** video with full pure-Python source. That is a gap, not proof that none exist.

**What code costs in time:** one creator who moved from Resolve to Motion Canvas (not Python) says one minute of video went from about 1 hour to about 4 hours, with better animation and reusable parts. https://www.patreon.com/Lewboski/posts/programming-169544143?l=ru-RU [secondary, one person]

## Recommended set-up for this person [opinion]

*From `clips-and-motion/05-python.md`, section 7. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion05-pythonmd)*

1. Keep the existing virtual environment. **Nothing new is needed**: motionkit uses what is already installed.
2. **motionkit** for animated graphics, **FFmpeg/libass** for plain captions, **PySceneDetect** for finding cuts.
3. Use **MoviePy only for joining, trimming and audio**, not for moving text.
4. Only if quality or speed becomes a limit, consider skia-python: it lists Python 3.9 Mac wheels. Follow the dry-run rule in the skill first.
5. Render transparent pieces, place them above the footage in Resolve Studio, and finish there.
6. First Mac checks: the Raqm check (done, missing), one render (stills done), then one ProRes import into Resolve (done, works).

## Files

*From `clips-and-motion/05-python.md`, section 8. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion05-pythonmd)*

In `motion/`: `motionkit.py`, `moving_text.py` (words from a settings file, added later), `fonts/` with licences, and `examples/` (`t1`-`t9`, `run_all.py`, `test_alpha.py`, four `.json` looks). Also there: `bench_compare.py` (the speed comparison) and `one_script_many_looks.py` (one script, four looks). The joined demo is `python-motion-demo.mp4` in this folder.
Run one with `/path/to/venv/bin/python t1_blur_in.py`; it writes the video to the current folder. `bench_compare.py` skips tools that are not installed.

## Does a script always give the same video?

*From `other-notes/python-made-reels.md`. [Sources and marks](../13-evidence/sources-and-labels.md#other-notespython-made-reelsmd)*

Only if its settings stay the same. `motion/examples/one_script_many_looks.py` gives the same words four looks by changing scene, colours, font, movement and seed. The result is `research/renders/one-script-four-looks.mp4`. A completely new kind of scene needs new code.
