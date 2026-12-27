# Grading, nodes and scopes

The order of work and every colour tool.

## In plain words

*From `colour/2-grading-nodes-scopes.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour2-grading-nodes-scopesmd)*

- **Colour correction** makes a shot look right: brightness, white balance, contrast, and matching the shots around it.
- **Colour grading** gives it a mood after that. A look cannot repair a bad correction.
- A **node** is one step. The picture goes in on the left, one change is made, and it comes out on the right. A **node tree** is the chain of steps.
- A **scope** is a measuring graph of the picture. Your eyes get used to a colour cast within minutes; a scope does not.
- **Primary** changes affect the whole picture. **Secondary** changes affect one part, such as the sky or a face.

## The order of work

*From `colour/2-grading-nodes-scopes.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour2-grading-nodes-scopesmd)*

1. Convert the camera's colour (see `3-colour-management.md`).
2. Correct each shot: exposure, white balance, contrast, saturation.
3. Match shots in the same scene.
4. Fix parts: skin, sky, greens, bright windows.
5. Add one look for the whole video, weaker than you first want.
6. Finish: grain, glow, vignette if they help. Then check.

Blackmagic says the order is not rigid (D). Changing it is fine when there is a reason.

## Nodes

*From `colour/2-grading-nodes-scopes.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour2-grading-nodes-scopesmd)*

| Type | What it does | Use it for |
|---|---|---|
| Serial | Each node works on the last one's result | Almost everything |
| Parallel | Branches start from the same picture and are blended | Skin, sky and greens at once |
| Layer | Branches stack. The **lowest input wins** where they overlap (D) | Protecting skin from a strong look; blend modes |
| Outside (Option-O) | The opposite of the last selection (D) | Change the background, not the person |
| Splitter/Combiner (Option-Y) | Separates red, green and blue (D) | Fixing noise in one channel |
| Shared | One node reused in many clips | A camera fix used everywhere |

### Four levels, in processing order (D)
**Group Pre-Clip, Clip, Group Post-Clip, Timeline.** A sensible use:
- **Group Pre-Clip:** one group per camera or phone. Conversion and that camera's usual fix.
- **Clip:** correction, matching, local fixes.
- **Group Post-Clip:** the look for a scene or chapter.
- **Timeline:** only for changes that should also affect titles, because titles are already laid on by then.

### A starting tree for one clip (J)
1. Noise reduction, off until needed
2. CST in, only if colour management is off
3. Exposure and contrast
4. White balance
5. Saturation
6. Match to the hero shot
7. Parallel: skin, sky, greens
8. Windows
9. Look, if it is not in Post-Clip
10. CST out, only if colour management is off

One job per node, with a label. Then a problem can be switched off and found.

### What happens inside one node (D, Resolve 18 chart)
Motion blur, noise reduction, effects (Resolve FX), auto colour and Shot Match, shadow and highlight recovery, Midtone Detail, Color Boost, Temp/Tint, HDR wheels, Lift/Gamma/Gain, Contrast/Pivot, custom curves, Log wheels and Offset, saturation, LUT, Hue and Sat curves, Color Warper, RGB Mixer, Soft Clip, blur, sizing.
So an effect runs **before** the wheels on its own node, and a LUT runs **after** them. Use two nodes when the order matters. The chart is from version 18, so newer tools such as ColorSlice are not on it.

## Scopes

*From `colour/2-grading-nodes-scopes.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour2-grading-nodes-scopesmd)*

| Scope | Shows | Read it like this |
|---|---|---|
| Waveform | Brightness, left to right as in the picture | Bottom is black, top is white. A flat line at an edge means lost detail |
| Parade | Red, green and blue side by side | Something neutral should have equal heights. An uneven bottom is a cast in the shadows, an uneven top in the highlights |
| Vectorscope | Direction is hue, distance from centre is strength | Off-centre can mean a cast. Low, Mid and High views show where |
| Histogram | How many pixels at each level | Quick view of clipping |
| CIE chart | Colours against Rec.709 or P3 | Points outside the triangle will not show correctly |

- **Clipping test:** lower Gain or Offset. If the flat line drops but stays flat, the detail is gone.
- **The parade should not always line up.** A sunset, a forest or a neon street really is coloured.
- Teaching guides put shadows about 5 to 10% above black and highlights near 90% (D). Night, fog and snow break that.
- The vectorscope says nothing about brightness. Always read it with the waveform.

### Skin
- Blackmagic calls the skin line "a general guidepost for average skin tone hue" (D). It is not a law.
- A study of 960 people in four groups found redness about the same but yellowness different. So real skin sits near the line, not all on it. In my own check, darker and yellower swatches fell up to about 29 degrees to the yellow side.
- There is no one correct brightness. "Skin at 70%" is an old video habit. Brown and dark skin sit lower. Do not lift them to a target: they turn grey and noisy.
- Set the scene's exposure first. For dark skin keep the shine, the richness and the separation from hair and clothes.
- Check: put a window on a clean patch of forehead or cheek, read the vectorscope, turn the window off (P). Then trust your eye.
- In mixed light, fix the main side of the face and leave a natural difference.

## Tools: which one, when

*From `colour/2-grading-nodes-scopes.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour2-grading-nodes-scopesmd)*

### Whole picture
| Tool | Best for | Watch out |
|---|---|---|
| Offset / printer lights | Moving everything: exposure or a cast through the whole shot | |
| Lift, Gamma, Gain | Shadows, middle, highlights with wide overlap, on normal video | Each also moves its neighbours |
| Log wheels | Narrow control on log footage, before it is converted | On normal video, hard pushes make ugly breaks (D) |
| HDR wheels | Precise zones; contrast that does not change saturation (D) | Set its colour space if colour management is off |
| Contrast + Pivot | Depth. Lower Pivot for dark pictures | |
| Temp / Tint | White balance. The HDR palette's version behaves more like real light (D) | |
| Saturation | All colours equally. 50 is neutral | Loud colours get too loud |
| Color Boost | Weak colours more than strong (D). Kinder to phone video | |
| Midtone Detail | Texture. Slight negative softens over-sharp phone video | Harsh skin when raised |
| Shadows / Highlights | Recovering detail that still exists | Flat, false HDR look |
| RGB Mixer | Black and white mixes, underwater red | Noise |
| Camera Raw | Raw files only | |
| Color Match | Matching with a filmed colour chart | |

### Curves
| Curve | Job |
|---|---|
| Custom | Contrast, faded blacks, colour in shadows or highlights |
| Hue vs Hue | Change one colour: grass away from neon |
| Hue vs Sat | Calm one loud colour |
| Hue vs Lum | Darken or lighten one colour. Small moves: phone video breaks up |
| Lum vs Sat | Remove colour from near-black and near-white |
| Sat vs Sat | Calm only the strongest colours |
| Sat vs Lum | Darken strong colours for a richer look |

### Colour shaping
- **ColorSlice:** richer colour that gets deeper rather than brighter, with density and seven colour ranges. Good for film-like colour (P).
- **Color Warper:** push colours on a web or grid. Good for one hue, weak for overall saturation (P). Includes a chroma-only version since 20.
- **Film Look Creator:** a complete film look. Turn it down with Color Blend. In a CST workflow place it after the input conversion and before the output conversion (P).
- **Split Tone** (20.1): one colour in shadows, another in highlights.

### Selecting a part
- **Try the broadest tool first:** wheels, then curves, then a selection.
- **Power Windows:** shapes, with soft edges and tracking. Best for light on a face or a sky.
- **Magic Mask:** selects people and objects.
- **Depth Map:** selects by distance. Good for haze or background.
- **Qualifier:** selects by colour. It flickers on compressed phone video, so combine it with a soft window.

### Repair and finish (mostly Studio)
| Need | Tool |
|---|---|
| Noise | Temporal NR for still shots, a little Spatial NR for movement; AI NR |
| Brightness drifting in a shot | Color Stabilizer, after highlights are below clipping (D) |
| Flicker | Deflicker, Flicker Addition to create it |
| Haze | Dehaze, gently |
| Bands in skies | Deband on the sky only |
| Colours too strong for the screen | Gamut Limiter, Gamut Mapping |
| One object to one exact colour | Color Compressor inside a selection |
| New light on a scene | Relight |
| Exposure at a glance | False Color |
| Film texture | Film Grain, Halation, Glow, Film Damage |
| Look of a light-based lens filter | ColorTone Diffuser (20.1) |
| Sharpening | Sharpen, AI UltraSharpen (21). Phones already sharpen, so usually none |

### Speed and organisation
- **Auto Color (Option-Shift-C)** gives a neutral start. It is hit or miss (D).
- **Shot Match** is designed to be used after Auto Color on each clip (D). Put it on its own node and finish by hand.
- **Stills and PowerGrades** save a grade for later. **Versions** keep alternatives on one clip.
- **Node layer list** (21) shows nodes as a simple list. **MultiMaster** (21) makes several deliveries from one timeline.

## Matching shots

*From `colour/2-grading-nodes-scopes.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour2-grading-nodes-scopesmd)*

1. Make each shot good by itself.
2. Choose a **hero shot**, usually the wide one, well exposed and typical.
3. Save it as a still, wipe it over the next shot, and compare parades.
4. Match black level, then green, then red and blue, then skin, then background.
5. Compare the same kind of thing: skin with skin, sky with sky. Scopes differ when the framing differs.
6. Watch the cuts play. Then look at one frame from every shot together.

Mistakes: matching each shot only to the one before it, so colours drift; matching after the look; forcing morning and evening to look the same.

## White balance

*From `colour/2-grading-nodes-scopes.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour2-grading-nodes-scopesmd)*

- Use something that should be neutral, and check more than one. "White" walls are often warm.
- **Sunset:** keep the warmth. Only remove unwanted green or magenta.
- **Mixed indoor light:** balance for faces, then reduce the other colour locally by about half.
- **Night and neon:** keep the signs coloured. Fix one face or white object.
- **Underwater:** set contrast first, then bring back a little red. If the red is gone, borrow from green with the RGB Mixer and expect noise.
- **Kerala kasavu cloth:** keep it slightly warm and the gold separate. Do not turn it blue-white.

## Phone video fixes

*From `colour/2-grading-nodes-scopes.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour2-grading-nodes-scopesmd)*

| Problem | Try |
|---|---|
| Sky blown out | Lower Offset to test. If it is flat white, it is gone: add a soft gradient with a slight blue tint, no more |
| Too dark | Raise Offset moderately, watch noise, soften contrast |
| Haze | Lower black point, contrast with a low Pivot, small Dehaze on the distance. Leave some, it shows depth |
| Exposure or colour shifts during a shot | Color Stabilizer, or keyframes, before the look |
| Neon grass | Hue vs Sat down 15 to 30%, Hue vs Hue slightly to yellow |
| Too colourful | Saturation 40 to 47, then Sat vs Sat; bring skin back |
| Backlit face | Soft tracked window or Magic Mask, up by half to one stop. Stop before a halo |
| Over-sharp | Midtone Detail slightly negative |

## LUTs

*From `colour/2-grading-nodes-scopes.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour2-grading-nodes-scopesmd)*

- A LUT is a fixed recipe: this number in, that number out. It cannot see what it was given.
- **Technical** LUTs convert. **Creative** LUTs add a look.
- Give each one the format it expects. Resolve's Film Looks LUTs expect Cineon log (their own file notes), so convert to Cineon Film Log before them.
- Values outside its range are cut off. Put a LUT late.
- 33 points is enough for most. 65 helps only with steep conversions.
- Turn a look down with **Key Output Gain** on its node.

## Finishing and upload

*From `colour/2-grading-nodes-scopes.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour2-grading-nodes-scopesmd)*

- Suggested order (J): noise reduction, grade, halation, glow, output conversion, vignette, sharpening, grain.
- Fine grain survives uploading better than coarse, which can turn to mush (P). Shorts: none or very little.
- YouTube's suggested SDR upload rates: 1080p 8 Mbps, or 12 at 50/60 fps. 4K 35 to 45, or 53 to 68 (D).

## Final checks

*From `colour/2-grading-nodes-scopes.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour2-grading-nodes-scopesmd)*

- [ ] No accidental clipping in any channel
- [ ] Every face looked at
- [ ] One frame per shot viewed together, none stands out
- [ ] Watched once with the sound off
- [ ] Titles still white and readable
- [ ] Skies checked for bands
- [ ] Exported file tagged 1-1-1 for SDR
- [ ] Seen on a phone, indoors and in daylight
- [ ] Uploaded privately and checked after processing

## Other notes on the same subject

### Color page: one-page orientation

*From `editing-craft/guide-resolve-2-sound-deliver-studio-tools.md`, section 3. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-2-sound-deliver-studio-toolsmd)*

The **Color page** changes the light and colour of clips. Another guide teaches grading; this explains only the room.

| Area | Purpose |
|---|---|
| Viewer (centre) | Shows the current shot |
| Gallery (top left) | Saved stills and looks; compare shots or copy a grade |
| Node Editor (top right) | The order of colour steps |
| Thumbnails (middle) | One picture per clip; click to choose |
| Palettes (bottom) | The tools |
| Scopes (bottom right) | Graphs of brightness and colour that do not depend on your screen |

**Main palettes.** *Camera Raw*: settings for raw camera files. *Color Wheels*: shadows, middle and highlights. *HDR*: finer brightness zones. *RGB Mixer*: blends channels. *Motion Effects*: noise reduction (Studio). *Curves*: precise contrast and colour. *ColorSlice* and *Warper*: change chosen colours. *Qualifier*: select by colour. *Window*: select by shape. *Tracker*: make a window follow movement. *Magic Mask*: AI selection of a person or object (Studio). *Blur*, *Key*, *Sizing*: softness, strength of a step, and framing.

**What is a node?** A box holding one colour step. The picture flows left to right, for example: balance → skin → look. Option-S normally adds another (?). You can switch one off or reorder steps without losing the rest.

**Color nodes are not Fusion nodes.**

| | Color page node | Fusion page node |
|---|---|---|
| Holds | A bundle of colour tools | One single job, such as blur, text or merge |
| Used for | Correction and look | Building graphics and effects |
| First node | Exists automatically | You connect MediaIn to MediaOut |

*Common mistakes:* grading on a very bright or warm-tinted (Night Shift) screen, and doing everything in one node so nothing can be undone separately.

Source: MAN `getting-started/introduction-to-davinci-resolve/`, `color/`.

---

### Mixed cameras in one timeline

*From `travel-styles/resolve.md`, section 10. [Sources and marks](../13-evidence/sources-and-labels.md#travel-stylesresolvemd)*

**Project Settings > Color Management:** Color Science DaVinci YRGB Color Managed > **Custom Settings**; timeline **DaVinci Wide Gamut / Intermediate**; Working Luminance **SDR 100**; Output **Rec.709 Gamma 2.4**; Output DRT **DaVinci** [S37]. Then Media Pool > right-click > **Input Color Space**, per camera:

| Source | Setting |
|---|---|
| iPhone HDR (Dolby Vision/HLG) | Rec.2100 HLG, or HLG (Scene) after checking the clip [S37] |
| iPhone Apple Log | Apple Log. Log 2 only if your build lists it [S37] |
| DJI D-Log2 / D-Gamut2 | added in 21.1 [S13] |
| GoPro Log | added in 21.1 [S13] |
| DJI **D-Log M** | **Contested, below** |
| Normal video | Rec.709 |

**D-Log M is not D-Log or D-Log2.** One forum user picked the DJI D-Log input; another says DJI never published D-Log M, so no exact transform exists; a third route uses DJI's own D-Log M to Rec.709 LUT [S38]. No source confirmed a D-Log M entry in 21.1. Safest: that clip as Rec.709 input or bypassed, with DJI's LUT on one node, exposure set *before* the LUT, and test for crushed shadows `[J]`.
**D-Cine** (pocket/action DJI, some Mavic models) is a flat profile; no published transform found. Same approach `[J]`.

- Never stack input LUT + colour management + CST for one conversion; that is the usual cause of harsh contrast [S37]. Washed-out: fix input space first [S37].
- Then match white balance, exposure, saturation in that order; shot match only after inputs are right [S37].
- **Single clip:** Color Space Transform: Rec.2020 / HLG > Rec.709 / Gamma 2.4, Tone Mapping DaVinci, Gamut **Saturation Compression** [S37].
- **Drone:** ND for natural blur; props in frame = crop; micro-jitter = low-strength Translation `[J]`.
- **Action cam:** Inspector > **Lens Correction > Analyze** (Studio) [S10][S1]. In-camera stabilised clips rarely gain from a second pass `[J]`.

---

### Colour nodes

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 6.4. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

- **Brightness/Contrast:** quick gain, contrast, gamma, saturation. Good for matching a graphic.
- **Color Corrector:** separate control of shadows, midtones and highlights.

If edges of a cut-out turn dark or bright after correction, tick **Pre-Divide/Post-Multiply**. Grade the whole film on the Color page, not here.
