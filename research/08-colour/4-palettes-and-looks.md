# Palettes and looks

Colour by type of video, place and light, and colour for text.

## Choose colour in five steps

*From `colour/4-palettes-and-looks.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour4-palettes-and-looksmd)*

1. **What is this video, and what must stay true?** Skin, food, a product, a brand, a place.
2. **What colours are already there?** Run `colour_tools.py palette` on corrected frames, or look at one frame per shot.
3. **Strengthen the palette that is nearly there.** Do not force one that is not.
4. **Give each colour a job:** base (large and quiet), support, one accent, text.
5. **Test on 10 to 15 seconds** with a face, a bright shot and a dark shot.

The most common colour is rarely the best accent. A good accent is often small: a red boat, an umbrella.

## By type of video

*From `colour/4-palettes-and-looks.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour4-palettes-and-looksmd)*

| Type | Start with | Protect | Usual mistake |
|---|---|---|---|
| Travel film | Neutral correction, moderate contrast, one gentle look, small changes per place | Skin, sky, greens | One heavy LUT on everything |
| Podcast or interview clip | Matched cameras, natural skin, slightly quiet background | The same face across cameras | Loud caption colours |
| Talking head | One correction, a little light on the face | Skin, eyes, teeth | Orange skin, visible vignette |
| Tutorial, screen recording | Leave the screen capture alone, one highlight colour | Interface colours | Grading the screen |
| Explainer, motion graphics | Neutral background, one support, one accent | Readability | Too many strong colours |
| Quote or story video | Nearly one colour, one accent for the key word | Readability | Busy background |
| Product or promo | Accurate first, look second | Product colour | The LUT changes the product |
| Food | Accurate white plate, slightly richer | Freshness, whites | Blue or green cast |
| Family event | Warm neutral, gentle contrast | Skin, white and gold cloth | LED colour casts, clipped whites |
| Documentary | Restrained and steady | Truth of the place | Stylised "poverty yellow" |
| Action and sport | More contrast, clear separation | Detail in shadows | Crushed blacks |
| Music or fashion | Bold look allowed | The intended idea | A look with no idea |

Food: studies on still photos (267 and 222 people) found stronger colour looked fresher and tastier. That was not tested on video.

## By light and place

*From `colour/4-palettes-and-looks.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour4-palettes-and-looksmd)*

| Scene | Do | Avoid |
|---|---|---|
| Golden hour | Keep the warmth, hold skin | Adding more orange |
| Blue hour | Keep blue, let lamps stay warm | Lifting noise |
| Overcast | A little middle contrast and warmth | Inventing sun |
| Harsh noon | Soften highlights, open shadows slightly, ease colour | Extra contrast |
| Night and neon | Dark blacks, control the brightest colours | Turning night grey |
| Indoor mixed light | Balance for faces | One balance for all |
| Forest, Kerala greens | Separate greens by lightness; calm yellow-green first, then shift hue; keep green off skin | One flat neon green |
| Sea and sand | Sand warm-neutral, limit cyan | Painted turquoise |
| Snow | Near-neutral whites, some blue in shadow | Grey snow, clipped snow |
| Fog and mist | Keep blacks soft | Heavy Dehaze |
| Monsoon | Cool-neutral, deep separate greens, soft contrast; umbrellas and lamps as accents | Removing all the gloom |
| City | One main light colour, calm the other signs | Every sign shouting |
| Underwater | Contrast, then a little red | Pushing red until it is noisy |

## Looks

*From `colour/4-palettes-and-looks.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour4-palettes-and-looksmd)*

| Look | Build it | It fails when | Suits |
|---|---|---|---|
| Natural | Correct, small contrast, Color Boost | It is flat because no contrast was added | Almost anything |
| Warm and cool (teal-orange) | Cool the **background** colours, hold skin on its own branch | All shadows go teal, skin goes orange | People outdoors, promos |
| Muted | Less saturation, more density | Skin turns grey | City, documentary |
| Pastel | Lifted blacks, soft contrast, light clean colour | It looks like haze | Bright beaches, mornings |
| Film print | Soft highlight curve, deeper colour, small split tone, fine grain | A film LUT gets the wrong input | Travel, story |
| Bleach bypass | A black and white layer over colour in Hard Light, reduced | Shadows crush, faces look dirty | Tough, serious |
| Rich and dense | ColorSlice density, darker strong colours | Dark areas block up | Forest, food, night |
| Vintage | Faded blacks, warm highlights, less blue | Used on everything | Memory |
| High key | Bright, low contrast | Faces clip | Beauty, products |
| Low key | Dark with clear light | It is only grey | Drama, night |
| Day for night | Darken highlights, cool, less colour, relight parts | Sun or bright sky is visible | Planned shots only |
| Black and white | RGB Mixer: more red lightens skin and darkens sky | Plain desaturation merges everything | Portrait, street |
| One colour kept | Remove other colours | The colour appears elsewhere too | One key moment |

Fade a look in from zero until you notice it, then go back a little.

**Tested on sample colours:** tinting *all* shadows teal cut the colour in a dark skin tone by about half (15 to 7 on the vectorscope scale) while light skin barely lost any. It also coloured neutral greys. Shifting only the blue background hues left every skin tone and grey unchanged. So protect skin, dark skin most of all.

For black and white, a mostly red mix gave light skin 84% and blue sky 57%; a mostly blue mix gave 59% and 84%.

## The six palettes from the first Instagram reference, with fixes

*From `colour/4-palettes-and-looks.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour4-palettes-and-looksmd)*

- Complementary, analogous, triadic, monochromatic: real schemes, see `1-colour-theory.md`.
- Muted and pastel are treatments. They can be combined with any scheme.
- "Tertiary colours are less saturated" is not true. They can be fully strong.

## Planning a whole video

*From `colour/4-palettes-and-looks.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour4-palettes-and-looksmd)*

- Make a **colour script**: one small colour swatch per scene, in order. Pixar does this at film scale (documented).
- Pick one: the same palette all through, a slow change (morning to night), or one new palette per chapter.
- Change palette at a chapter break, not in the middle of a scene.
- Keep skin, black level and captions the same all through. That holds different places together.
- Hold one colour back, then reveal it. WALL-E did this with green (documented).
- Colourists on The Devil Wears Prada 2 kept New York cooler and Italy warmer, and protected key reds and blues (documented, 2026).
- Clothing and props chosen before filming are cheaper than fixing colour later.

## Text and graphics over video

*From `colour/4-palettes-and-looks.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour4-palettes-and-looksmd)*

Contrast needed (W3C, official for web, a good minimum for video): **4.5 to 1** for normal text, 3 to 1 for large. Aim for 4.5 for all captions because phones are small.

| Text colour | On black | On light skin | On brown skin | On blue sky | On green leaves |
|---|---|---|---|---|---|
| White | 21 | 2.0 | 6.0 | 2.2 | 5.0 |
| Yellow | 19.6 | 1.9 | 5.6 | 2.0 | 4.7 |
| Amber | 14.9 | 1.4 | 4.3 | 1.5 | 3.6 |
| Cyan | 16.7 | 1.6 | 4.8 | 1.7 | 4.0 |
| Red | 5.3 | 2.0 | 1.5 | 1.8 | 1.3 |
| Blue | 2.4 | 4.3 | 1.4 | 4.0 | 1.7 |
| Near-black | 1.1 | 9.4 | 3.1 | 8.7 | 3.7 |

Calculated for sample colours. Test your real frame with `colour_tools.py text`.

- White, yellow and cyan all fail over light skin and bright sky without help. Add a dark outline, box, or shaded area.
- White text over pure white needs a black shade of about 54%. Over light grey, about 41%.
- Word-by-word captions: white text, one bright colour for the active word, dark outline. Add a box or weight change so colour is not the only signal.
- Small red or blue letters go soft in uploaded video because colour is stored at lower resolution. Use white text on a red or blue block.
- Dark neutral `#111111` to `#1a1a1a`, light `#f5f5f5`: softer than pure black and white.
- Map routes: one bright line with a contrasting edge over a quiet map. Not green over forest or blue over sea.
- For a series, keep text, neutral and accent fixed. Let only the support colour follow the footage.

## Thumbnails

*From `colour/4-palettes-and-looks.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour4-palettes-and-looksmd)*

- Evidence is mixed. One study of 4,517 posts found more colourful pictures got **fewer** likes. Large YouTube surveys come from companies and do not prove cause.
- Safe rule: separate the subject from the background by brightness, check at phone size, and use YouTube's own test tool.

## Trends (2024 to 2026, not rules)

*From `colour/4-palettes-and-looks.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour4-palettes-and-looksmd)*

- Film-like colour stays popular.
- Some viewers complain about flat, muted films, and about HDR clips that are too bright in feeds.
- Choose what suits the footage. Trends date a video.
