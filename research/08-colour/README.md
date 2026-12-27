# Colour

Start here for any colour question.

## About the colour guide

*From `colour/README.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colourreadmemd)*

For any kind of video: travel, clips, interviews, explainers, promos and more. Claude reads this when grading. You can read it too.

## Start here

*From `colour/README.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colourreadmemd)*

| Word | Meaning |
|---|---|
| Correction | Making a shot look right |
| Grading | Giving it a mood |
| Look | The finished style of colour |
| Node | One step of colour work |
| Node tree | The steps joined together |
| Scope | A measuring graph of the picture |
| Colour space, gamut | Which colours a file can hold |
| Gamma | How numbers become brightness |
| Colour management | Translating every camera into one shared colour language |
| CST | One translation, done by one effect on one node |
| SDR, HDR | Normal video, and video with much brighter highlights |
| Log | A flat recording that keeps detail for grading |
| LUT | A fixed colour recipe |
| Cast | An unwanted tint |
| Clipping | Detail lost to pure white or black |
| Primary, secondary | Changing the whole picture, or one part |

**In one line:** translate the camera's colour, correct each shot, match them, fix the parts that bother you, add one gentle look, then check on a phone.

## Files

*From `colour/README.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colourreadmemd)*

| File | What is in it |
|---|---|
| `1-colour-theory.md` | Hue, contrast, schemes, how eyes work, feeling and culture, colour blindness |
| `2-grading-nodes-scopes.md` | Correction and grading, node trees, scopes, every colour tool, matching, phone video fixes, final checks |
| `3-colour-management.md` | Colour management, CST, camera settings, titles, Mac viewing, HDR or SDR, FFmpeg |
| `4-palettes-and-looks.md` | Colour by type of video, place and light, looks, captions, planning |
| `colour/colour_tools.py`, at the top of the repository | Finds the colours in a video, checks levels and text contrast. Reads only |
| `STATUS.md` | What is done and what is left |

## Using the tool

*From `colour/README.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colourreadmemd)*

```
/path/to/venv/bin/python colour/colour_tools.py palette clip.mp4
/path/to/venv/bin/python colour/colour_tools.py stats clip.mp4 --at 2,8,15
/path/to/venv/bin/python colour/colour_tools.py text "#ffffff" clip.mp4 0.1,0.7,0.8,0.1
```

Use normal SDR video. HDR and Log need converting first.

## What to trust

*From `colour/README.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colourreadmemd)*

Each file marks what is documented and what is judgement, and lists its sources. The grading advice has not been tried on your own clips yet.

## Research status, 23 December 2026

*From `colour/STATUS.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colourstatusmd)*

Saved so the work can continue if it is cut off. The guide files in this folder hold the findings. All of them are written.

### Done
- Four research reports finished (theory, grading, colour management, colour by video type). Their findings go straight into the guide files.
- Checked against the Resolve 18 manual text and Resolve 21.1.1 on this Mac (read only, nothing changed):
  - Order of levels: RCM input conversion, Fusion, group pre-clip, edit-page effects, clip, group post-clip, track compositing, timeline grade, subtitles, output conversion.
    So a **timeline-level look also changes titles**. Subtitles come after it.
  - Order inside one node: noise reduction, Resolve FX, Midtone Detail, Color Boost, Temp/Tint, HDR wheels, Lift/Gamma/Gain, Contrast, custom curves, Log wheels and Offset, saturation, LUT, Hue/Sat curves, Color Warper, RGB Mixer, Soft Clip.
    So a CST (a Resolve FX) on the same node runs **before** that node's wheels. Give it its own node.
  - Parallel mixer blends overlapping corrections. In a layer mixer the lowest input wins.
  - CST uses the same maths as colour management and does not clip like a LUT. Tone mapping "DaVinci" suits mixed cameras. Colour management can be off.
  - Shot Match is designed to be used after Auto Color (the A button) on each clip. Color Stabilizer needs clips without clipped highlights.
  - Fusion tone mapping can be turned off: the setting `disableFusionToneMapping` exists in 21.1.1.
  - The open project uses plain DaVinci YRGB, Rec.709 (Scene) timeline and output.
- Changes since Resolve 18: ColorSlice and Film Look Creator (19), Magic Mask v2, Depth Map v2, Chroma Warp, ACES 2, Samsung Log (20), Split Tone (20.1), BT.2408 for HDR conversion (20.2), node layer list, MultiMaster, AI UltraSharpen (21).
- Apple Log: Rec.2020 + Apple Log. Apple Log 2: colour space "Apple Log 2" or "Apple Wide Gamut" + gamma Apple Log. Sources disagree on the name, so read the menu.
- Resolve's Film Looks LUTs expect Cineon log input (their own file header, reported on the Blackmagic forum for the Fujifilm one).
- Skin study (Xiao 2017, 960 people): redness is about the same across four groups and yellowness differs, so skin does not sit on one exact hue line.
- Emotion review (Jonauskaite and Mohr 2025, 132 articles, 42,266 people): light colours link to positive feelings, dark to negative. These are associations, not proof that a colour makes viewers feel something.
- `colour_tools.py` written and tested on three photos: main colours, small strong accents, levels, and text contrast.

- Methods tested on sample images: protecting skin from a teal look, black and white mixing, HDR to SDR conversion, text contrast.

- The `video-colour-grading` skill is saved to the Claude account (23 December).

### Left to do
- Try the guide on real clips, in Resolve.
- Check in Resolve: the Apple Log 2 menu name, and white titles in a colour-managed export.
