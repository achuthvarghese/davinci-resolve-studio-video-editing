---
name: reference-style-study
description: Study reference videos (Instagram/TikTok/Shorts downloads) and turn them into a measured style spec — typography, motion, colour, grade, depth tricks, pacing and loudness — for the Shorts clipper to reproduce with original assets.
---

# Reference style study

Use this when someone hands over reference clips ("make it look like these") and the
clipper needs a concrete, reproducible style. The output is a **style spec** (YAML, see
`references/style-spec-template.yaml`), never a copy of the reference.

## Ground rules

- **Measure, don't guess.** Every colour, loudness or pace number in a spec comes from a
  script run on the file. Anything judged by eye is labelled `observed` (not `measured`).
- **Never copy the reference's assets.** Do not reuse its logos, watermarks, handles,
  characters (film/cartoon stills, brand products), 3D renders or exact layouts. Extract the
  *principles* (hierarchy, rhythm, palette roles) and rebuild with original, licensed assets.
- **Fonts seen in a reference are not licensed to us.** Identify them, then map to an
  OFL-licensed equivalent (see the `shorts-typography-motion` skill, `references/fonts.md`).
- **Exclude platform end cards.** Instagram downloads end with a ~3–5 s grey/black card with
  the IG logo and @handle. It is not part of the design; the scripts skip the last 4.5 s.
- **Deduplicate first.** Users often attach the same clip twice under different names.
  Compare video-stream hashes (`ffmpeg -i f -map 0:v -f md5 -`), not file hashes.

## Workflow

1. **Inventory**: `ffprobe` each file (duration, size, fps, audio). Note non-9:16 refs
   (landscape tutorials) — their *style* still applies, their layout does not.
2. **Dedupe** by video-stream MD5.
3. **Contact sheets**: `scripts/contact_sheet.sh <video> <out.jpg>` → 24 frames with
   timestamps on an 8×3 grid. Read every sheet. Then pull full-size key frames
   (`ffmpeg -ss T -i f -frames:v 1 -vf scale=-2:640 k.jpg`) wherever something needs
   a closer look (depth/occlusion, font details, edges).
4. **Measure**: `python3 scripts/analyze_reference.py <index.txt>` where each line is
   `LABEL PATH DURATION`. Outputs per video: mean/p5/p95 luma, mean saturation, average
   shadow and highlight RGB (tint of the grade), 6-colour palette with shares,
   scene changes per 10 s, integrated loudness (LUFS) and loudness range (LRA).
5. **Sample accent colours** from text/graphics: `python3 scripts/sample_color.py VIDEO T x y w h`
   with a tight crop around the element. Whole-frame sampling picks up skin, shirts, lamps
   and the IG logo — always crop.
6. **Write the spec** per reference and a combined "house style" spec. For each item say
   `measured` / `observed`, and list what is **out of scope** for the ffmpeg+libass pipeline
   (true 3D camera moves, 3D props, particle FX).
7. **Hand-off**: typography → `shorts-typography-motion`; colour/grade/depth →
   `shorts-color-depth-grading`.

## What to look for (checklist)

- **Type**: families (sans/serif/script/condensed/blackletter), weights, case, tracking,
  size ratio between lead-in and hero words, how many families per frame.
- **Hierarchy**: which single word is stressed and how (size, weight, colour, italic serif,
  box, underline, scribble).
- **Motion**: entry/exit per word (cut, pop+overshoot, blur-in, typewriter, slide, mask wipe,
  tracking tighten, strike-through, 3D tilt), timing relative to speech/beat.
- **Layout**: where text sits vs face and vs platform UI safe zones; text behind subject?
- **Colour**: base (light/dark/flat colour), single accent, monochrome + accent, palette roles.
- **Grade**: key (low/high), contrast, shadow/highlight tint, saturation, grain, vignette, glow.
- **Depth**: occlusion (text behind person), depth-of-field blur, parallax, reflections.
- **Pace**: scene changes/10 s (note: smooth motion-graphic transitions don't register as cuts).
- **Audio**: music vs voice, SFX vocabulary (whoosh, pop, typing, riser, hit), loudness.

## Findings from the first 16 references (Dec 2026)

Summarised in `references/style-catalog.md`. Headline patterns:
1. **Two-family contrast**: heavy/condensed sans for structure + one italic serif or script
   word for emotion (≈10 of 16).
2. **One accent colour** on a neutral or near-monochrome base (blue, green, red, orange or
   yellow — one per video).
3. **Size-contrast stacks**: small lead-in words above/below a word 3–5× larger.
4. **Text behind the subject** (person segmentation) in 4 refs.
5. Downloaded files all measured **≈ −14 LUFS integrated, LRA 1–3 LU** (one SFX demo: 16 LU).
   This may reflect Instagram processing rather than the creators' masters.
