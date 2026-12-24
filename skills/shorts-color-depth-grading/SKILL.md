---
name: shorts-color-depth-grading
description: Colour theory, grading (LUTs and FFmpeg filters), readable contrast, and depth tricks — person masks, text behind the subject, background blur, depth maps — for the Shorts clipper, on CPU.
---

# Colour, grading and depth for Shorts

Covers the look of the frame: palette, grade, contrast checks and layered depth.
Everything here runs on CPU with FFmpeg plus small ONNX/TFLite models. Items marked
*tested* were rendered and inspected on 18 Dec 2026; *untested* items need a render check.

## Colour rules

1. **Palette roles, not colour lists.** Every style needs: a **base** (footage or flat
   background), a **text** colour, and **one accent** reserved for the stressed word,
   highlight box or key shape. 8 of 16 references used exactly one accent.
2. **Pick the scheme deliberately** (`references/color-theory.md`):
   monochrome + accent (R8: near-grey, red), complementary warm/cool (R3, R14: warm skin,
   cool background), analogous (R6: purples), high-key minimal (R2: white + green).
3. **Contrast is measured, not eyeballed.** `scripts/contrast.py '#fff' VIDEO T X Y W H`
   checks text against the brightest 5 % of the region it sits on. ≥ 4.5:1 for captions,
   ≥ 3:1 for large text (WCAG 2.2 SC 1.4.3). Tested example: white captions over a desk
   at y≈1300 in a reference measured 2.67:1 → needs shadow, box, or a darker grade.
4. **Accent ≠ skin.** Don't pick an accent near skin hues for text placed on faces/bodies.

## Grading

- Build a LUT: `python3 scripts/make_cube_lut.py look.cube --preset teal-orange`
  (presets: neutral, teal-orange, warm-lowkey, clean-bright, mono-accent, vintage; any
  parameter can be overridden). Apply with `lut3d=file=look.cube:interp=tetrahedral`.
  *Tested*: the neutral preset reproduces the input within 1/255; the other presets were
  previewed on a reference frame.
- Or use FFmpeg filters directly (all present in the build): `colorbalance`, `curves`, `eq`,
  `colortemperature`, `selectivecolor`, `vignette`, `noise` (grain), `gblur` (glow layers).
  Recipes in `references/grading-recipes.md`.
- **Grade before text.** Text colours are chosen for the graded frame; the grade must not
  tint the text (apply the LUT to footage only, then overlay text).
- **Match the reference by numbers**: compare your graded clip's `analyze_reference.py`
  output (luma mean, shadow/highlight RGB, saturation) with the reference's.
- Grain and vignette subtle; check them after YouTube's re-encode (effect after upload
  not yet verified).

## Depth tricks

| Trick | How | Status |
|---|---|---|
| Person mask | `scripts/person_mask.py` with MediaPipe selfie segmentation (TFLite, Apache-2.0, from npm) | tested: 120 frames 1080×1920 in ~2.6 s in a cloud sandbox; benchmark on the real server |
| Text behind subject | `scripts/text_behind.sh` (graded footage → behind-text → person cut-out → front text) | tested |
| Background blur ("portrait") | `gblur` on footage, person overlaid with the mask | tested; limitation: only people are kept sharp, so desks/props in front get blurred |
| Depth map (any object, not just people) | Depth Anything V2 **Small** (Apache-2.0, 24.8M params) via ONNX Runtime | untested here (model host blocked in sandbox); Base/Large/Giant are CC-BY-NC-4.0 → **not allowed** for a monetised channel |
| Depth-of-field by depth | blur amount from depth map; text at a depth plane occluded by nearer objects | untested |
| 2.5D parallax zoom | split near/far layers with the mask or depth map, scale at different rates | untested |
| Temporally stable depth | Video Depth Anything (consistent depth for long videos) | untested; license not checked |

Placement rules for text behind a subject (observed in R8, R10, R14 and confirmed in the test):
- Put the hero word where the **head or shoulders cut the lower third of the letters** — the
  word must stay readable with 20–40 % hidden. Never hide the first letter.
- Behind-text is large and heavy (condensed or Black weight); the front layer carries a small
  italic/script word or the caption (R14 "NO" behind + "fees" in front).
- Smooth the mask over time (EMA in `person_mask.py`) and feather 2 px; flicker on edges is
  the most visible failure.
- If the subject moves out of the word area, cut the effect (end the event) rather than
  leaving floating text.

## Workflow

1. Get the style spec (palette, grade numbers) from `reference-style-study`.
2. Make or pick a LUT; grade a test frame; compare numbers with the reference.
3. Check every caption position with `contrast.py`; fix with shadow/box/grade.
4. For hero words: build the mask, render with `text_behind.sh`, look at entry, middle and
   exit frames, and at fast hand/head movement.
