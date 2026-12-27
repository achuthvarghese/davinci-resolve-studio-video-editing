---
name: "video-colour-grading"
description: "Correct, match and grade colour, choose palettes and looks, and set up colour management, CST, nodes and scopes for any kind of video. Use for every colour decision in DaVinci Resolve or FFmpeg, not only travel."
---

# Video colour and grading

For travel films, clips, interviews, explainers, promos, events and documentary. Mainly DaVinci Resolve Studio 21 on a Mac.
Full detail and sources are in `research/08-colour/` on the `research` branch of this repository
(https://github.com/achuthvarghese/davinci-resolve-studio-video-editing/tree/research/research). Read the matching file when a job needs more than this page.
Explain terms in plain words: the person may be new to grading.

Related: `video-editing-craft` chooses the overall style. `resolve-edit-automation` covers driving Resolve. `clip-style-library` covers clip styles.
`shorts-color-depth-grading` keeps the FFmpeg LUT and depth scripts for the Shorts clipper; where the two differ on colour, follow this page.

Marks: **D** documented, **T** tested on sample images, unmarked = practice or judgement. Numbers are starting points. Not yet tried on the person's own clips.

## 1. Decide before touching a control

1. **Purpose:** what kind of video, who watches, what must stay true (skin, food, product, brand, place).
2. **Look at real frames** from every clip, and their colour tags: HDR, Log or SDR.
3. **Name the colours already there.** `colour/colour_tools.py palette` and `stats` in this repository do this for SDR frames.
4. **Write one line:** correction needs, palette, look, what is protected, and why it suits these clips.
5. **Test on 10 to 15 seconds** with a face, a bright shot and a dark shot. Look at rendered frames, then do the rest.

Never reuse the last video's look by habit. A reference is an example, not a template.

## 2. Order of work

**Convert, correct, match, fix parts, look, finish, check.**
A look cannot repair a bad correction. Get lightness right first, then colour strength, then hue.

## 3. Colour management

| Footage | Setup |
|---|---|
| Mixed phones, drone, cameras | Color science DaVinci YRGB Color Managed, Automatic off, preset Custom. Timeline DaVinci WG / Intermediate. Working luminance SDR 100. Input and Output DRT DaVinci. Output Rec.709 (Scene) |
| Quick, well-tagged files | Color Managed, Automatic, SDR |
| One camera, or node control | DaVinci YRGB. First node CST camera to DaVinci WG / Intermediate with no mapping; last node CST to Rec.709, tone mapping DaVinci, gamut mapping Saturation Compression |
| SDR clips with many graphics | DaVinci YRGB, Rec.709 (Scene) |

- Never convert twice. Check Input Color Space on every clip.
- iPhone HDR: Rec.2020 / Rec.2100 HLG. Apple Log: Rec.2020 / Apple Log. Apple Log 2: colour space "Apple Log 2", gamma Apple Log (menu name reported by users; never use Rec.2020).
- Insta360 ONE RS: Standard or Vivid is Rec.709. Its LOG has **no confirmed input setting**: use Insta360's own LUT once, and do not assume it is Resolve's "Insta360 I-Log". File checks and the full input table: `camera-footage-prep`.
- Samsung Log has its own entry. DJI D-Log M has none: use DJI's LUT. Other Android HDR may be PQ or HLG: read the tags.
- Do not change an existing project's colour science without asking: it changes every grade in it.
- **Deliver SDR** unless HDR is asked for. HDR is a second, separate master.
- **HDR master from iPhone clips:** output Rec.2100 HLG. BT.2408 levels on HLG: titles and white 75%, grey card 38%, light skin 55 to 65, medium 45 to 60, dark 25 to 45.
  These are indicative ranges, not targets to force skin to. Save the space above 75% for sun, lamps and glints. Export steps are in `video-formats-delivery`, section 8.
- White titles can turn grey under colour management. Export a test frame and sample it. Fixes: disable tone mapping for Fusion conversions, or add graphics after conversion.
- An export looking lighter in QuickTime is Apple's display gamma, not a bad grade. Confirm tags are 1-1-1. Never add a correction LUT for it.

## 4. Nodes

- Levels run **Group Pre-Clip, Clip, Group Post-Clip, Timeline** (D). Camera fix in Pre-Clip, matching in Clip, scene look in Post-Clip.
- **A Timeline grade also changes titles** (D). Put looks in Post-Clip instead.
- One job per node, labelled. Usual order: noise reduction, CST in, exposure and contrast, white balance, saturation, match, parallel secondaries (skin, sky, greens), windows, look, CST out. No CST nodes when the project is colour managed.
- Parallel blends branches. In a Layer mixer the lowest input wins (D): use it to protect skin from a look.
- Inside a node, effects run before the wheels and a LUT runs after them (D). Give every CST and LUT its own node.
- Key Output Gain fades a node or look.

## 5. Scopes

- **Waveform:** brightness and clipping. **Parade:** casts and single-channel clipping. **Vectorscope:** hue and strength. **CIE:** colours outside Rec.709.
- A flat line at the edge that stays flat when lowered is lost detail. Do not promise to recover it.
- The parade should line up only where the scene is neutral. Sunset, forest and neon are really coloured.
- **Skin:** the skin line is a guide to average hue (D). Measured skin varies, mainly in yellowness. There is no single correct brightness: never lift brown or dark skin to a 70% target. Check a clean cheek patch, then judge by eye.

## 6. Which tool

| Need | Use |
|---|---|
| Whole shot too dark, light or tinted | Offset, Temp/Tint |
| Depth | Contrast with Pivot |
| Shadows, middle, highlights | Lift, Gamma, Gain; HDR wheels for exact zones |
| Log footage before conversion | Offset and Log wheels |
| Richer colour, phone video | Color Boost; ColorSlice for deeper colour |
| One colour wrong | Hue vs Hue, Hue vs Sat; small Hue vs Lum |
| Only the loudest colours | Sat vs Sat |
| Tint in near-black or near-white | Lum vs Sat |
| A place in the frame | Soft tracked window |
| A person | Magic Mask |
| Distance, haze | Depth Map, gentle Dehaze |
| Exposure drifting in a shot | Color Stabilizer after highlights are below clipping |
| Sky bands | Deband on the sky only |
| Complete film look | Film Look Creator, reduced with Color Blend |

Broad tools first, then curves, then selections. Colour selections flicker on compressed phone video.

**LUTs** do not know their input. Convert to the format each expects. Resolve's Film Looks LUTs expect Cineon log.

## 7. Matching

Make each shot good alone. Pick a typical, well-exposed **hero shot**. Wipe its still over each shot. Match blacks, green, red and blue, then skin, then background.
Always match to the hero, not to the previous shot. Match before the look. Do not make morning and evening identical.
Auto Color then Shot Match can give a start (D); finish by hand. View one frame per shot together.

## 8. Palettes

Strengthen what is nearly there. Similar colours for the world, a contrasting colour for the subject, a quiet background: this fits the research better than strict wheel schemes.

| Palette | Suits | Avoid when |
|---|---|---|
| Complementary, warm and cool | People outdoors, promos | Skin goes orange |
| Analogous | Sunset, forest, sea | Everything is equally light |
| Monochromatic | Mist, mountains, memory | Food, markets |
| Neutral plus one accent | Clips, quotes, products, captions | Several accents compete |
| Triadic | Festivals, painted streets, explainers | Calm or serious scenes |
| Muted | City, documentary, interviews | Footage is already flat |
| Pastel | Bright beach, morning, beauty | Low light |
| Neutral, natural | Anything where truth matters | It has no contrast |

- Give colours jobs: base, support, one accent, text. The accent is often small in frame.
- On screens, blue's opposite is yellow and red's is cyan. Use these pairs for casts.
- One main palette per video, or change it at chapter breaks. Keep skin, blacks and captions constant.
- Colours have associations, not guaranteed feelings. Do not claim a grade will make viewers feel something.
- Never add a yellow "poor country" filter. Grade places truthfully. Keep kasavu cloth warm white with clear gold.

## 9. By video type

| Type | Colour approach |
|---|---|
| Travel | Neutral base, one gentle look, small change per place |
| Podcast, interview clip | Match cameras, natural skin, quiet background |
| Talking head | Correct once, slight light on the face |
| Tutorial | Do not grade screen recordings |
| Explainer, graphics | Neutral background, one support, one accent |
| Product, food | Accurate first. White plate or packaging must be right |
| Event | Warm neutral, watch LED casts and white cloth |
| Documentary | Restrained and consistent |
| Action, music | Stronger contrast or a bold look, with a reason |

**Light:** keep sunset warm; keep blue hour blue; leave fog soft; keep night dark; balance mixed indoor light for faces; separate forest greens by lightness and calm yellow-green first; keep snow near neutral; let monsoon stay cool with bright umbrellas and lamps as accents.

## 10. Looks

- Bring a look up until noticed, then reduce it.
- **Warm and cool:** shift the background hues, not all shadows. Tinting all shadows teal halved the colour in a dark skin sample (T).
- **Film:** soft highlights, deeper colour, small split tone, fine grain. **Muted:** less saturation, more density.
- **Bleach bypass:** black and white over colour in Hard Light, reduced. **Black and white:** RGB Mixer; more red lightens skin and darkens sky (T).
- **Day for night:** only when no sun or bright sky is visible.

## 11. Phone video

Blown sky: test with Offset; if gone, add only a soft, faint gradient. Neon grass: Hue vs Sat down 15 to 30%, slightly to yellow. Too colourful: Saturation 40 to 47.
Over-sharp: Midtone Detail slightly negative, no added sharpening. Backlit face: tracked soft window, half to one stop, stop before a halo. Too dark: Offset, and watch noise.

## 12. Text over video

- Aim for 4.5:1 contrast for every caption, measured on the worst frame (`colour_tools.py text`).
- White, yellow and cyan fail over light skin and bright sky. Add a dark outline or box. White over pure white needs about 54% black.
- Active word: one bright colour plus a box or weight change. No red text on blue. Small red or blue text goes soft: use a coloured block with white text.
- Do not rely on red against green.

## 13. FFmpeg HDR to SDR (T, on a converted photo)

```
-vf "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=709,tonemap=mobius:desat=0,zscale=t=709:m=709:r=limited:d=error_diffusion,format=yuv420p" -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv
```
`npl` works like exposure. Changing tags alone does not convert and looks washed out. Check tags with ffprobe before and after.

## 14. Before calling it finished

- [ ] No accidental clipping; every face checked
- [ ] One frame per shot viewed together; none stands out
- [ ] Titles white and readable; skies free of bands
- [ ] File tagged 1-1-1 for SDR
- [ ] Watched once without sound, and on a phone
- [ ] Weaknesses said plainly

If a finished, approved grade teaches something reusable, offer to add it here.