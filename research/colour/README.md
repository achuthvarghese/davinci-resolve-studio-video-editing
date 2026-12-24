# Colour guide

For any kind of video: travel, clips, interviews, explainers, promos and more. Claude reads this when grading. You can read it too.

## Start here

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

| File | What is in it |
|---|---|
| `1-colour-theory.md` | Hue, contrast, schemes, how eyes work, feeling and culture, colour blindness |
| `2-grading-nodes-scopes.md` | Correction and grading, node trees, scopes, every colour tool, matching, phone video fixes, final checks |
| `3-colour-management.md` | Colour management, CST, camera settings, titles, Mac viewing, HDR or SDR, FFmpeg |
| `4-palettes-and-looks.md` | Colour by type of video, place and light, looks, captions, planning |
| `colour/colour_tools.py`, at the top of the repository | Finds the colours in a video, checks levels and text contrast. Reads only |
| `STATUS.md` | What is done and what is left |

## Using the tool

```
/path/to/venv/bin/python colour/colour_tools.py palette clip.mp4
/path/to/venv/bin/python colour/colour_tools.py stats clip.mp4 --at 2,8,15
/path/to/venv/bin/python colour/colour_tools.py text "#ffffff" clip.mp4 0.1,0.7,0.8,0.1
```

Use normal SDR video. HDR and Log need converting first.

## What to trust

Each file marks what is documented and what is judgement, and lists its sources. The grading advice has not been tried on your own clips yet.
