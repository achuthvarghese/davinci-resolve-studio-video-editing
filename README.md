# DaVinci Resolve Studio video editing with Claude

Skills, prompts and small tools that help Claude plan, edit, grade, caption, animate and export video with DaVinci Resolve Studio.
They cover many kinds of video: travel films, Shorts and Reels, talking heads, explainers, documentaries and more.

| Branch | What is in it |
|---|---|
| [`main`](https://github.com/achuthvarghese/davinci-resolve-studio-video-editing/tree/main) | Skills, plugin files, tools and this documentation |
| [`research`](https://github.com/achuthvarghese/davinci-resolve-studio-video-editing/tree/research) | Everything on `main`, plus the full guides, sources, keywords and test renders in [`research/`](https://github.com/achuthvarghese/davinci-resolve-studio-video-editing/tree/research/research) |

## Install

**Claude Code, as a plugin (recommended).** The skills and tools stay together.

```
claude plugin marketplace add achuthvarghese/davinci-resolve-studio-video-editing
claude plugin install davinci-resolve-video-editing@resolve-video-editing
```

**Claude Code, skills only.** Copy the folders you want from `skills/` to `~/.claude/skills/`.

**Claude app.** Zip one skill folder and upload it in the skills settings. Each skill is uploaded separately.

**Python tools.** Use Python 3.9 or newer in a virtual environment:

```
/path/to/venv/bin/python -m pip install -r requirements.txt
```

FFmpeg comes with the `imageio-ffmpeg` package. The scripts inside the two older Shorts skills and `reference-style-study` need `ffmpeg` and `ffprobe` installed on the computer.

**Connect Claude to Resolve.** In Resolve, choose File > Setup AI Assistants. The steps are in `skills/resolve-edit-automation/SKILL.md`, section 2.

## Keep a copy on your computer

```
git clone -b research https://github.com/achuthvarghese/davinci-resolve-studio-video-editing.git
```

`git pull` brings in new changes. To send yours: `git add -A`, `git commit -m "What changed"`, `git push`. Put private files in `private/`, which is never uploaded. Videos, photos and sound files are ignored in every folder; use `git add -f FILE` to publish one on purpose.

## Skills

| Skill | Use it to |
|---|---|
| [`video-editing-craft`](skills/video-editing-craft/SKILL.md) | Plan and judge any edit: purpose, style, storyboard, story, cuts, pace, sound |
| [`camera-footage-prep`](skills/camera-footage-prep/SKILL.md) | Copy, identify and prepare Insta360 ONE RS and iPhone files, with the colour input for each |
| [`resolve-edit-automation`](skills/resolve-edit-automation/SKILL.md) | Do it in Resolve, by hand or through Claude, and see what can be scripted |
| [`video-colour-grading`](skills/video-colour-grading/SKILL.md) | Correct, match and grade; palettes, colour management, nodes, scopes |
| [`clip-style-library`](skills/clip-style-library/SKILL.md) | Choose a style for clips, Shorts, explainers, mixed media and animation |
| [`shorts-typography-motion`](skills/shorts-typography-motion/SKILL.md) | Pick fonts, style captions and move text, in English, Malayalam, Hindi or Manglish |
| [`natural-voice-sound`](skills/natural-voice-sound/SKILL.md) | Make narration, recorded or AI-made, sound human: voice choice, timing, mix, room |
| [`python-motion-graphics`](skills/python-motion-graphics/SKILL.md) | Make overlays, maps and counters with Python, and check footage |
| [`video-formats-delivery`](skills/video-formats-delivery/SKILL.md) | Choose resolution, frame rate, codec, bitrate, HDR and export settings |
| [`shorts-color-depth-grading`](skills/shorts-color-depth-grading/SKILL.md) | Older skill: LUT, contrast, person-mask and text-behind-person scripts |
| [`reference-style-study`](skills/reference-style-study/SKILL.md) | Older skill: measure a reference video and write a style spec |

### Prompts to start with
- "Look at these clips and tell me which style suits them and why. Make a 10 second test before the full edit."
- "These are Insta360 and iPhone clips. Tell me what each file is and what to do before importing."
- "Explain this Resolve page to me in plain words."
- "Correct and match these shots, then add one gentle look. Protect skin."
- "Give me three openings for this clip from different moments."
- "Make a transparent overlay where these words blur in, matched to the voice."
- "This narration sounds AI-generated. Find out why, then fix it."
- "Check this export before I upload it to YouTube Shorts."

## Tools

| Path | What it does |
|---|---|
| `motion/moving_text.py` | Words that blur, rise, pop, slam or fly past, from a small settings file |
| `motion/motionkit.py` | Building blocks for other Python animations |
| `motion/examples/` | Short examples, four settings files, a speed comparison, and one script with four looks |
| `python/route_title.py` | A decorative travel route with a place name |
| `video-toolkit/` | Real route map, render checker, loudness fixer, voice checker, HDR checker, 3D-feeling stereo and separate transparent layers. See its [README](video-toolkit/README.md) |
| `colour/colour_tools.py` | Finds the colours in a picture and checks whether captions are readable |

Try one, from the repository folder:

```
/path/to/venv/bin/python motion/moving_text.py motion/examples/narration_blur.json --still 1.2 -o renders/look.png
/path/to/venv/bin/python video-toolkit/route_map.py video-toolkit/examples/kerala.json --still 7 -o renders/map.png
```

## What has been tested
- Written for DaVinci Resolve Studio 21.1.1 and 21.2.2 on macOS, in December 2026. Menus and scripting change between versions.
- The guidance comes from published sources and measured reference videos. **It has not been tried on real footage yet**, and many Resolve steps have not been tried in the app. What was tested, on generated clips, is listed in [feature coverage](https://github.com/achuthvarghese/davinci-resolve-studio-video-editing/blob/research/research/10-resolve/feature-coverage.md).
- The Insta360 ONE RS and iPhone advice comes from makers' pages and reviews. No file from these cameras has been tested.
- On a Mac, `python/route_title.py` ran in full, and `moving_text.py` and `route_map.py` made one test still each. The other tools ran in Linux only.
- Malayalam and Hindi text needs Pillow with Raqm. Check with `features.check("raqm")`; it was missing on the Mac tested. Resolve's own Text+ joined still Malayalam and Hindi text correctly.
- A transparent overlay from `moving_text.py` imported into Resolve 21.1.1 with clean edges and no setting changes.
- `voice_check.py` ran in Linux on one synthetic narration. It has not been tried on a human recording, and not on the Mac.
- Each skill marks what is documented, tested or judgement.

## Credits
Fonts in `motion/fonts/` are under the SIL Open Font License; the licence files are beside them. Map data is from Natural Earth, public domain.
Ideas taken from other repositories are listed in [`video-toolkit/CREDITS.md`](video-toolkit/CREDITS.md).

This is an independent project, not connected to Blackmagic Design. DaVinci Resolve is a trademark of Blackmagic Design.
