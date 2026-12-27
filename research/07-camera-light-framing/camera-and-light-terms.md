# Camera and light words, and how to ask for them

Terms, prompts to copy and words people mix up.

## More terms like the eleven

*From `realism-words/more-terms.md`. [Sources and marks](../13-evidence/sources-and-labels.md#realism-wordsmore-termsmd)*

Follows `realism-words.md`. Researched 24 December 2026. 50 terms in six groups, chosen because they name one visible thing you can ask for. Terms your other guides already teach well (match cut, J and L cuts, speed ramp, whip pan, glitch, halftone) are left out or only pointed to.

**See them move:** `more-terms-demo.mp4` shows the 20 terms marked ▶.

**How to read the Resolve column:** steps come from manuals and tutorials and have not been tried in the app. "Shoot it" means it must be done with the camera.

### Start with these eight
For travel videos: **golden hour, blue hour, parallax (truck), rack focus, foreground framing, invisible cut**. For titles and animation: **easing, stagger**.

### Sources
- Camera, focus and framing terms, prompt advice: runway.com/resources/ai-camera-prompts
- One move per shot, avoiding "no": kompozy.io/guides/ai-video-camera-controls-and-motion-prompting
- Lighting terms: studiobinder.com/blog/film-lighting-terms
- Rendering terms: nhance-school.com/tools/glossary; material terms: three.js MeshPhysicalMaterial page
- CineFocus: larryjordan.com article on Resolve 21 depth tools; Blackmagic, DaVinci Resolve 21 New Features Guide
- Haze and Light Rays: Blackmagic, DaVinci Resolve 20.2 New Features Guide
- Cuts: nofilmschool.com/editor-glossary; Adobe, "What is an invisible cut in film?"
- Halation, bloom and flare: vsco.co/learn/halation-vs-bloom-vs-lens-flare
- Hit stop: gamineai.com, combat effects article. It gives 2 to 4 frames (light) and 6 to 10 (heavy) at 60 fps; the 24 fps numbers are our conversion.
- Animation words and stagger: your own `06-animation-styles.md`

Suggested uses, prompts and Blender settings without a source above are our own advice.

## Camera and lens

*From `realism-words/more-terms.md`, section 2. [Sources and marks](../13-evidence/sources-and-labels.md#realism-wordsmore-termsmd)*

| Term | What you see | Use it for | In Resolve |
|---|---|---|---|
| ▶ Shallow depth of field | Subject sharp, background soft | Faces, food, details | CineFocus: set depth, focus, aperture |
| ▶ Rack focus | Focus moves from one thing to another | Guiding the eye without a cut | CineFocus: keyframe Focus Distance |
| ▶ Anamorphic bokeh | Blurred lights become tall ovals | Night city, film feel | CineFocus is said to include anamorphic lens shapes; check the lens settings |
| Halation | Reddish glow around bright edges, from film | Warm film look | Halation, or Film Look Creator |
| Chromatic aberration | Thin colour fringes near edges | Old lens, unease | Very small amounts; also a CineFocus option |
| ▶ Dolly zoom | Subject stays the same size, background stretches or closes in | Shock, realisation; once per video | Move the camera while zooming; or move closer and animate Zoom outward |
| ▶ Truck (parallax) | Camera slides sideways, near things pass faster | Depth in landscapes and streets | Shoot it; for photos, separate layers and move each at a different speed |
| ▶ Crane or drone rise | Camera lifts and the place opens up | Opening, ending | Shoot it |
| Push-in / pull-back | Camera moves closer / away | Focus or tension / reveal or goodbye | Dynamic Zoom only enlarges; it adds no parallax |
| Orbit / arc | Camera circles the subject | Monuments, products | Shoot it |
| ▶ Dutch angle | Tilted horizon | Unease, energy; use rarely | Rotation Angle plus a small zoom |
| Locked-off shot | Camera fully still | Calm, symmetry, comedy | Tripod, or Stabilizer with Camera Lock |

## Light

*From `realism-words/more-terms.md`, section 1. [Sources and marks](../13-evidence/sources-and-labels.md#realism-wordsmore-termsmd)*

| Term | What you see | Use it for | In Resolve |
|---|---|---|---|
| ▶ Golden hour | Low, warm sun, long shadows | Beauty, arrival, endings | Shoot it. A grade warms colour but cannot move shadows |
| ▶ Blue hour | Deep blue sky, lamps just on | Towns, calm, night opening | Shoot it, then keep the blue when balancing |
| ▶ Practical light | A lamp, sign or fire inside the picture lights the scene | Cafes, streets, cabins | Raise the lamp a little with a window, small Glow |
| Motivated light | Added light that seems to come from something in the scene | Fixing dark faces believably | Relight from the same side as the window or lamp |
| ▶ Silhouette | Dark shape on a bright background | Mystery, scale, sunsets | Expose for the sky; lower shadows |
| ▶ God rays | Visible beams through mist, trees or windows | Forests, temples, morning | Light Rays, or the rays inside Cinematic Haze |
| Key, fill and back light | Main light, softer shadow light, light from behind | Interviews, products | Best on set; Relight for small help |
| Low key / high key | Mostly dark with contrast / mostly bright and soft | Drama / cheerful or clean | Curves and exposure |
| Rembrandt light | Small triangle of light on the darker cheek | Serious portraits | Shoot it |
| Global illumination | Light bounces and carries colour between surfaces | Believable 3D rooms | 3D only; Blender Cycles does it |

## Terms people mix up

*From `realism-words/more-terms.md`. [Sources and marks](../13-evidence/sources-and-labels.md#realism-wordsmore-termsmd)*

| These | Difference |
|---|---|
| Zoom / dolly | A zoom enlarges. A dolly moves, so near things grow faster than far things |
| Pan / truck | A pan turns on the spot. A truck slides |
| Bloom / halation / flare | Soft glow / red-orange film glow at bright edges / streaks and ghosts inside a lens |
| Normal map / displacement | Changes only the light / changes the real shape and outline |
| God rays / fog | Fog is the air. Rays are light made visible by it |
| Bokeh / depth of field | How the blur looks / how much is sharp |
| Time-lapse / hyperlapse | Camera still or barely moving / camera travels |

## How to write a prompt with these

*From `realism-words/more-terms.md`. [Sources and marks](../13-evidence/sources-and-labels.md#realism-wordsmore-termsmd)*

**Subject + one camera move with speed + light + lens + what stays the same.**

- One main move per shot. Runway's guide and others warn that stacked moves blend badly.
- Give a speed: "slow", or "over five seconds".
- Say what you want, not what you don't. "Locked tripod shot, camera completely still" works better than "no camera movement".
- Mood words such as "cinematic" can follow, but should not replace the exact words.

### Copy and change
1. **Travel opening:** "A hill road at golden hour. Slow crane up over five seconds from the roadside grass to the full valley. Thin mist, soft god rays from the left. Deep focus."
2. **Night street:** "A tea stall at blue hour, lit only by its own lamps. Slow truck right with blurred people close to camera. Shallow depth of field, oval anamorphic bokeh."
3. **Rack focus:** "Locked tripod shot. A cup in front is sharp for one second, then focus moves slowly to the person at the window."
4. **Title graphic:** "Four lines slide up 40 pixels, 4 frames apart, fast at first and settling softly. No bounce."
5. **3D product:** "Red car paint with clear coat, HDRI sunset lighting, slow arc from the front corner to the side. Keep the car's shape and colour the same."
6. **Asking Claude for a Resolve edit:** "On clip 3, blur the background a little with CineFocus and move focus from the flower to the temple between 1 and 2 seconds."

## What the test showed

*From `realism-words/more-terms.md`. [Sources and marks](../13-evidence/sources-and-labels.md#realism-wordsmore-termsmd)*

- **Changed the picture most:** golden hour, blue hour, silhouette, god rays, shallow depth of field.
- **Easy to miss:** clear coat on a car this size. It needs something bright to reflect.
- **Displacement** needed far more mesh detail than normal mapping. Too much of it broke the ground into pieces, so start very low.
- **God rays** need gaps that let light through and some mist. Too much mist hides the subject.

The demo was made in a cloud workspace with Blender 5.3.1 and Python, not on this Mac.

## Make the demo again

*From `realism-words/more-terms.md`. [Sources and marks](../13-evidence/sources-and-labels.md#realism-wordsmore-termsmd)*

1. `blender -b -P look_terms.py -- PICTURES_FOLDER all 16 1080` (keep `realism_words.py` in the same folder)
2. `python terms_reel.py PICTURES_FOLDER demo.mp4` with the shared Python. It finds the fonts in `motion/fonts/`.

## Shots, movement, lens, light and composition: advice

*From `cinematic-terms/shot_camera_light_terms.md`, sections 1 to 5. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsshot_camera_light_termsmd)*

The terms themselves are in the [full term list](../13-evidence/glossary.md#full-term-list).

### Shot sizes and angles

**In short.** A wide shot can become a tighter one by cropping, within the spare resolution. A tight shot cannot become wider, and a crop never changes the camera's viewpoint. Film coverage wide and close, from the right height.

**Advice and working**

- [A] A UHD clip (3840 wide) on a 1080p timeline can be cropped 2x without going below one source pixel per output pixel. That turns a waist-up shot into roughly a face shot. On a UHD timeline the same crop softens.
- [A] A full-height 9:16 crop from UHD is about 1215 x 2160, which is enough for a 1080 x 1920 Short. From 1080p it is only about 608 x 1080.
- [J] A cropped close-up from a wide lens keeps the far-camera look. A real close-up on a 13 to 16 mm lens makes noses and hands larger. The two are not the same picture.

**Not known**

- Shot-size borders vary by teacher; no single standard exists in the pages read.
- Master shot, coverage, cutaway, A-roll and reaction are marked [C]. Glossaries for them were found (for example nofilmschool.com/editor-glossary) but not opened.

### Camera movement

**In short.** Resolve can add turning, zooming, tilting and steadiness to a flat clip. It cannot add the shifting of near against far objects that comes from a moving camera. The exception is 360 footage, where pan, tilt, roll and zoom can all be chosen afterwards.

**Advice and working**

- [A] Fake dolly zoom from 4K into a 1080p timeline: Zoom can go from 2.0 to 1.0 without upscaling, so the camera may walk from distance D to D/2. The needed zoom is proportional to distance.
- [J] Do not stabilise twice. FlowState, iPhone Action mode and Resolve stabilisation each crop or warp. Choose one main stage.
- [J] For a whip pan join, film both whips in the same direction and at similar speed.

**Not known**

- Crash-zoom frame counts are judgement. Definitions of pedestal and reveal rest on convention.
- The exact full-manual page for stabilisation and Dynamic Zoom could not be opened. The third-party guide was used.

### Lens and image

**In short.** Real blur, highlight detail and motion blur are decided when filming. Resolve Studio is strong at adding texture (grain, halation, glow, vignette) and at a believable imitation of shallow focus. It is weak at restoring clipped light, smeared movement or missed focus.

**Advice and working**

- [A] Shutter: 1/1000 s at 24 fps is only about an 8.6-degree shutter. Phones and action cameras do this in sun, so walking looks crisp and steppy.
- [J] CineFocus limits: an AI-generated depth map is estimated per frame, so check hair, fingers, glass and railings. Keep Aperture Size small, set focus on the eyes, and grain after it.
- [J] Safe order on the Color page: noise reduction > colour conversion and balance > relight or focus > look > glow and halation > grain. Vignette before grain.
- [J] Use one lens fault at a time. Flare, fringe, vignette, grain and weave together look like a preset.

**Not known**

- RED's shutter-angle and rolling-shutter lessons, ASC and StudioBinder anamorphic pages and Zeiss's bokeh page were found, but the shared page limit ran out before they could be read. These basics are therefore marked [C], [A] or [Notes].
- Deband's edition and the exact menu wording of Output Blanking were not confirmed.

### Light and mood

**In short.** The direction, softness and shadow shape of light must be filmed. Resolve can change brightness, colour and contrast by area, and Relight can add a modest false light, but it cannot create true shadows.

**Advice and working**

- [J] If one side of a face must be darker, film near a window and turn away from the white wall. That does more than Relight.
- [J] For a believable added light: name its source, match its colour, keep it weak, and check the ground. Missing shadows on the floor expose it.

**Not known**

- Relight's "cannot make true shadows" limit comes from the existing notes, which cite a third-party guide.
- Light Rays and Glow have no Studio mark in the old Resolve 17 manual, and are absent from the parts of the 21.1 list reported to us. They are probably free, but this was not confirmed.

### Composition and continuity

**In short.** Composition is partly recoverable if you film a little wide. Continuity is not: filming both directions, a neutral shot and clean entrances and exits protects the edit better than any effect.

**Advice and working**

- [J] Travel routine: one wide, one medium, two details, one face or back view, one movement, ten seconds of still sound. It covers most missing cuts later.
- [J] Leave about 10 to 15 percent extra space round people. It pays for stabilising, straightening and vertical versions.

**Not known**

- The Yale and MIT glossaries were found but could not be read. Columbia's list confirmed names only, not definitions.
- The rule of thirds has weak evidence as a beauty rule; see the study in the existing framing note.

## Which shots suit the ONE RS and the iPhones

*From `cinematic-terms/shot_camera_light_terms.md`, section 6. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsshot_camera_light_termsmd)*

**In short.** Use the Insta360 wide lens for steady wide action, the 360 lens for impossible viewpoints and later framing, the iPhone 13 mini as a simple second angle, and the iPhone 17 Pro for faces, detail, long-lens views and heavy grading. None gives strong natural background blur in ordinary wide shots.

**What the sources say**

- "ONE RS wide" can mean two lenses. The **4K Boost** is 16 mm equivalent, F2.4, 1/2-inch sensor; UHD to 60 fps, 1080p to 200 fps, and 6016 x 2560 at 24/25 fps in a 2.35:1 mode. The **1-inch wide** is 14.4 mm equivalent, F3.2; 5312 x 2988 to 30 fps, UHD to 60 fps [I360](https://www.insta360.com/product/insta360-oners). Check which one is owned.
- ONE RS **360 lens**: 7.2 mm equivalent, F2.0, 5760 x 2880 to 30 fps, 3840 x 1920 to 50 fps, 3008 x 1504 at 100 fps; Bullet Time and TimeShift modes [I360](https://www.insta360.com/product/insta360-oners). The separate **1-inch 360 lens** is another product, not measured here.
- Insta360 lists FlowState and Horizon Lock for the wide lenses, and Horizon Lock for the 360 lens [I360](https://www.insta360.com/product/insta360-oners).
- **iPhone 13 mini**: main f/1.6 with sensor-shift stabilisation; ultra wide f/2.4, 120 degrees; Dolby Vision to 4K60; slow motion 1080p at 120/240; Cinematic mode only 1080p30. No macro is listed [A13](https://support.apple.com/en-ie/111873).
- **iPhone 17 Pro**: 13 mm f/2.2, 24 mm f/1.78, 100 mm f/2.8, with sensor-crop views at 48 mm and 200 mm. 4K120 on the main camera; Cinematic mode to 4K30; Action mode to 2.8K60; macro video; Apple Log 2; ProRes RAW and genlock through compatible apps or hardware [A17](https://www.apple.com/qa/iphone-17-pro/specs/).
- 17 Pro **open gate** exists through Final Cut Camera 2.0: it uses the full sensor, above DCI 4K, for reframing and stabilising [FCC](https://www.apple.com/newsroom/2025/09/apple-announces-final-cut-camera-2-0/). Apple's main specification page does not mention it [A17](https://www.apple.com/qa/iphone-17-pro/specs/).
- ProRes at 4K120 needs external recording [A17](https://www.apple.com/qa/iphone-17-pro/specs/).
- Bullet Time needs the 360 lens and a stick [BT](https://onlinemanual.insta360.com/oner/en-us/editing/bullettime). That page is for the ONE R, the earlier model; the ONE RS page also lists the mode [I360](https://www.insta360.com/product/insta360-oners).

| Term or job | ONE RS wide | ONE RS 360 | iPhone 13 mini | iPhone 17 Pro |
|---|---|---|---|---|
| Establishing, wide | Excellent; watch bowed edges | Good for planet or big sky; softer | Good | Excellent |
| Faces, close-up | Avoid very near faces | Weak | Good on main lens, step back | Best: 48 or 100 mm |
| Macro, insert | Weak | No | Weak; crop | Best |
| Telephoto compression | No | No | No | 100 or 200 mm |
| POV, vehicle mount | Best | Best if direction is unknown | Avoid strong engine vibration | Avoid strong engine vibration |
| Tracking, handheld walk | Excellent | Excellent | Good | Excellent; Action mode in good light |
| Invisible stick, tiny planet, late pan/tilt | No | Only choice | No | No |
| Bullet time | No | Yes | No | No |
| Hyperlapse | TimeShift | TimeShift | Film steadily, speed later | Film steadily, speed later |
| Slow motion | 1080p120, or 200 on 4K Boost | 3K sphere at 100; soft crop | 1080p120/240 | 4K120 |
| Shallow focus, rack focus | Imitate, lightly | Not advised | Cinematic mode at 1080p30, or CineFocus | Real at 100 mm or near; Cinematic mode; CineFocus |
| Low light | 1-inch better than 4K Boost | Weak | Main lens only | Main lens first |
| Strong grading | Flat or log profile if offered; test | Light grade | Light grade | Log or ProRes RAW |
| Vertical from wide | Good from UHD or larger | Good for subject following | Good from 4K | Best with open gate |

The table's ratings are [J], based on the listed specifications.

**Advice and working**

- [A] **360 detail is limited.** 5760 pixels round 360 degrees is 16 pixels per degree. A 90-degree view holds about 1440 source pixels across; matching the centre exactly would give about 1830. Treat it as roughly 1080p at best. A 45-degree close view holds about 720 pixels. Move the camera closer instead of zooming later.
- [A] **Approximate horizontal views** from the equivalent focal lengths, using a 36 mm width: 13 mm 108 degrees; 14.4 mm 103; 16 mm 97; 24 mm 74; 48 mm 41; 100 mm 20; 200 mm 10. Stabilisation and video modes narrow these.
- [A] **Why little blur:** a 1/2-inch sensor has a diagonal near 8 mm, so 16 mm equivalent at F2.4 behaves like about f/13 on full frame. Nearly everything beyond half a metre looks sharp. The 1-inch lens behaves like about f/9.
- [J] Best 13 mini plus 17 Pro match: same frame rate, locked exposure and white balance, then convert each camera's colour separately. The 13 mini lists no ProRes or Log.
- [J] Stabilise and stitch Insta360 files before Resolve. Export 360 clips either reframed, for speed, or as a full 2:1 sphere, for Fusion.

**Not known**

- The wide module actually owned is unknown.
- Lens focus distances, readout speed (rolling shutter) and measured dynamic range were not found for these cameras in the pages read.
- Insta360's stitching-distance guide was found but not opened. General advice [C]: keep people and objects off the side seam and not too near.
