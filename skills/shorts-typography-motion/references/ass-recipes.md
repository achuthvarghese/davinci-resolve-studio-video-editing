# ASS recipes for libass (1080×1920)

Header used for every test:

```
[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
```

Colours are `&HAABBGGRR` (alpha 00 = opaque, FF = invisible; blue-green-red order).
`#f8d33f` → `&H003FD3F8`. Times inside `\t(t1,t2,…)` are ms from the event start.
Style line format:
`Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding`

All recipes below were rendered and inspected on 18 Dec 2026 unless marked otherwise.

## pop (overshoot) — tested
```
{\pos(560,930)\fscx60\fscy60\alpha&HFF&\t(0,220,0.6,\fscx104\fscy104\alpha&H00&)\t(220,330,\fscx100\fscy100)}stay
```

## blur_in — tested
```
{\pos(540,700)\fscx118\fscy118\blur18\alpha&HFF&\t(0,450,0.5,\fscx100\fscy100\blur0\alpha&H00&)}FOCUS
```

## karaoke (word fill) — tested
Style: `SecondaryColour` = colour before the word is spoken, `PrimaryColour` = after.
`\kf<centiseconds>` per word, durations from ASR word timings.
```
{\pos(540,800)\kf40}word {\kf40}by {\kf40}word {\kf60}fill
```

## stress word inside a caption — tested
Switch style mid-line with `\r<Style>` and bump scale:
```
{\pos(540,1340)\fad(80,0)}when you {\rCapHi\t(0,150,\fscx112\fscy112)\t(150,260,\fscx100\fscy100)}stress{\rCap} a word
```

## box (highlight behind word) — tested
`BorderStyle 3` draws an opaque box in `OutlineColour`; `Outline` = padding.
```
Style: Box,Inter Black,90,&H00FFFFFF,&H00FFFFFF,&H001A7789,&H00000000,1,0,0,0,100,100,0,0,3,14,0,5,0,0,0,1
```

## strike (correction) — tested
```
{\pos(540,850)\s1}Favourite
```
Follow with a new event for the replacement word.

## typewriter — tested
One override block per character; letters keep their final positions (no reflow).
```python
"".join("{\\alpha&HFF&\\t(%d,%d,\\alpha&H00&)}%s" % (i*60, i*60+1, ch) for i, ch in enumerate(word))
```

## tracking tighten — tested
```
{\pos(540,1150)\fs150\fsp40\t(0,800,0.5,\fsp-6)}TRACKING
```

## tilt (perspective) — tested
`\frx` / `\fry` rotate around `\org` with perspective. Good for a 3D-ish lean or turn;
it is not a 3D scene (no camera, no depth sorting).
```
{\pos(540,420)\fry-35\frx10\org(540,420)\t(0,1500,\fry25)}3D TILT
```

## ellipse_wipe (scribble circle) — tested
A drawing (`\p1`) outlined (`\bord6`, fill transparent `\1a&HFF&`), revealed left→right by
animating an inverse clip. It wipes; it does not trace the stroke path.
```
{\pos(0,0)\bord6\1a&HFF&\3c&H0066FF&\iclip(0,1050,1080,1250)\t(0,900,\iclip(1080,1050,1080,1250))\p1}m 180 1150 b 180 1060 900 1040 920 1150 b 940 1250 220 1260 190 1160
```

## glow — tested
Same text twice: lower layer blurred and semi-transparent, upper layer sharp.
```
Dialogue: 1,…,Glow,,0,0,0,,{\pos(540,1500)\blur16\alpha&H60&}glow
Dialogue: 2,…,Glow,,0,0,0,,{\pos(540,1500)}glow
```

## reflection — FAILED
`\fscy-100` (negative scale) rendered nothing in this libass build. Alternative (untested):
render the word on a transparent layer, then in FFmpeg `vflip`, `gblur`, fade with a
gradient mask, and overlay below the original.

## Notes
- `\fad(in,out)` for simple fades; `\move(x1,y1,x2,y2,t1,t2)` for slides (not exercised in tests).
- Keep animated captions on their own `Layer` above hero text so they never sit behind it.
