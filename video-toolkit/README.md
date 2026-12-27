# Video toolkit

Seven small Python tools for the jobs around a Resolve edit. They need Python 3.9 or newer and
the packages in `requirements.txt` (NumPy, Pillow, OpenCV, imageio-ffmpeg). No accounts, no internet.
They never change a source file and will not replace an existing output unless you add `--overwrite`
(the checker's own `NAME.check.png` is refreshed each time).

Run from the repository folder. `PY` below means the Python in your virtual environment, such as `/path/to/venv/bin/python`.

| Tool | Use it when | Command |
|---|---|---|
| `route_map.py` | A travel video needs a real map with the route drawing itself | `PY video-toolkit/route_map.py video-toolkit/examples/kerala.json -o renders/kerala_map.mov` |
| `check_render.py` | Any export or overlay is finished, before using or uploading it | `PY video-toolkit/check_render.py renders/clip.mp4 --for shorts` |
| `fix_loudness.py` | A finished clip is too quiet or too loud | `PY video-toolkit/fix_loudness.py renders/clip.mp4` |
| `voice_check.py` | A narration sounds artificial, flat, harsh or dull | `PY video-toolkit/voice_check.py voice.wav` |
| `hdr_check.py` | You need to know if a file is SDR, HLG, HDR10 or Dolby Vision, before editing or uploading | `PY video-toolkit/hdr_check.py clip.mov` |
| `space_audio.py` | Rain, footsteps or a passing car should feel around the listener on headphones | `PY video-toolkit/space_audio.py scene.json -o renders/space.wav` |
| `layers.py` | An animation has several parts that should stay separate in Resolve | `PY video-toolkit/examples/title_layers.py` |

## Route map
Copy `examples/kerala.json` and change it.

- `stops`: name, `at` as **[longitude, latitude]** (Google Maps shows latitude first), and `label`: right, left, up or down.
- `size`: `[1080, 1920]` for vertical. `fps`: match the timeline.
- `fly`, `zoom_in`, `seconds` on a stop: arrive by plane, move the camera in after arriving, and how long that leg takes.
  `examples/multi_country.json` uses all three. The flight line is a drawn arc, **not the real flight path**.
- A place may appear twice (out and back). It is labelled once, and the two lines bend apart.
- `states`: false hides state lines, which is cleaner for trips across several countries.
- `gpx`: a recorded track file, for the real path. Without it the line is a gentle curve, **not the real road**.
- `transparent`: true leaves the sea empty, to lay over footage.
- `wide_at` and `wide_degrees`: where the opening shot looks and how much it shows. `padding`: space around the route.
- `colours`, `timing`, `font`, `highlight` (one three-letter country code, or a list): see `DEFAULTS` at the top of the script.
  Give only the ones you change. For Malayalam names, set `font` to a Malayalam font file.

Check the design first with `--still 9 -o renders/look.png`. The map suits a state-sized trip or larger. For a trip within
one city the coastline is too simple. India's outline follows the Indian government's view of the borders, as drawn by
Natural Earth.

## Checker
`--for youtube`, `shorts`, `reels` or `overlay`. Add `--size 1920x1080 --fps 30 --seconds 5` to test against what was asked.
It decodes the whole file, then reports `ok`, `LOOK` (your judgement) or `FIX` (wrong), and saves a contact sheet.
Always look at the sheet: the tool cannot tell whether a design is good. The length and loudness numbers are working
targets, not official platform limits.

## Loudness
Aims at -14 LUFS with peaks under -1 dBTP; `--measure` only reports. The picture is copied untouched. If a few loud peaks
make a clean gain impossible it says so; lower those peaks in Fairlight first.

## Voice
Give it the voice **without music**. It measures pitch movement, pause lengths, the highest sound present, how dead the gaps are,
harsh "s" and level, then lists what to fix. The limits are working values. It cannot hear wrong stress or a missing breath, so also listen.
What to do about each result is in `skills/natural-voice-sound`.

## HDR check
Reads labels only: codec, bit depth, HDR type, Dolby Vision profile and each sound track. `LOOK` lines name what is missing. It cannot judge the grade.

## 3D-feeling sound
Write a small scene file: which sounds, from what angle, moving or still, near or far. The format is at the top of the script. Keep speech at `"place": "centre"`.
The output is normal stereo, not Dolby Atmos. Left, right and movement work best; front against behind is weak. It prints how much a mono listener loses.

## Layers in Resolve
Every layer is full frame and the same length. Put them all at the same start time, one track above another. `layers.json`
says when each is visible.

## Tested
22 December 2026, in a Linux container with Python 3.9.25 and the Mac's versions of the four packages. Checked: the Kerala map and a multi-country map with a flight,
vertical and transparent stills, a GPX track, Malayalam names, separate layers, quiet and spiky sound, and refusing to overwrite.
`voice_check.py` was added on 28 December 2026 and tested in Linux with Python 3.13, on one synthetic narration, plain tones, silence and a missing file.
`hdr_check.py` and `space_audio.py` were added on 27 December 2026 and tested in Linux with Python 3.13: made-up SDR, HLG and HDR10 files, and noise placed left, right, front and behind.
The Dolby Vision line was tested on a written example of FFmpeg's text, not on a real file. Nobody has listened to the 3D sound yet.
**Not yet tested**: running on the Mac itself, and import into Resolve.

See `CREDITS.md` for where the ideas and map data come from.
