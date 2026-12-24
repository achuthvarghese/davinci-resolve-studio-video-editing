# Grading recipes (FFmpeg)

All filters below exist in the tested FFmpeg build. Chains marked *tested* were rendered
and inspected on 18 Dec 2026.

## LUT route (preferred: one filter, reusable, consistent)
```
python3 scripts/make_cube_lut.py teal.cube --preset teal-orange
ffmpeg -i in.mp4 -vf "lut3d=file=teal.cube:interp=tetrahedral" …
```
Presets and the reference they approximate (by eye; compare numbers after grading):

| Preset | Target look | Refs |
|---|---|---|
| teal-orange | cool shadows, warm highlights, +contrast | R3, R14, R16 |
| warm-lowkey | dark, warm practicals | R3, R10 |
| clean-bright | high-key, slightly lifted | R2, R6, R13 |
| mono-accent | greyscale except one hue band (default red, `keep_hue=0`) | R8 |
| vintage | faded blacks, lower saturation, warm highlights | R12 |

## Filter-chain route — tested
Cool shadows / warm highlights, gentle S-curve, +8 % saturation, vignette, grain:
```
colorbalance=rs=-0.06:gs=-0.01:bs=0.08:rh=0.06:gh=0.02:bh=-0.05,
curves=master='0/0.03 0.25/0.2 0.75/0.8 1/0.97',
eq=saturation=1.08,
vignette=angle=PI/5,
noise=alls=6:allf=t
```
Order matters: colour → contrast → saturation → vignette → grain (grain last so it isn't graded).

## Other building blocks (untested in this project)
- `colortemperature=temperature=5600` — overall white balance shift.
- `selectivecolor=reds='0 0 0 0.1'` — push one colour range.
- Glow: `split[a][b];[b]gblur=sigma=20,…[g];[a][g]blend=all_mode=screen` — check strength by eye.
- Film fade: `curves=all='0/0.06 1/0.97'` lifts blacks like the vintage preset.
- Background flip on beat (R1): solid `color=` sources cut together with ASS words on top.

## Matching a reference by numbers
Run `analyze_reference.py` on the reference and on your graded output; adjust until
luma mean, shadow RGB, highlight RGB and mean saturation are close. Report remaining
differences rather than calling it matched.
