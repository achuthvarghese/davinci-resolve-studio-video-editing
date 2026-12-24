# More terms like the eleven

Follows `realism-words.md`. Researched 24 December 2026. 50 terms in six groups, chosen because they name one visible thing you can ask for. Terms your other guides already teach well (match cut, J and L cuts, speed ramp, whip pan, glitch, halftone) are left out or only pointed to.

**See them move:** `more-terms-demo.mp4` shows the 20 terms marked ▶.

**How to read the Resolve column:** steps come from manuals and tutorials and have not been tried in the app. "Shoot it" means it must be done with the camera.

## Start with these eight
For travel videos: **golden hour, blue hour, parallax (truck), rack focus, foreground framing, invisible cut**. For titles and animation: **easing, stagger**.

## 1. Light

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

## 2. Camera and lens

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

## 3. Picture layout

| Term | What you see | Use it for |
|---|---|---|
| Foreground framing | Something close, often blurred, at the edge | Instant depth |
| Frame within a frame | A door, window or arch around the subject | Focus, looking into a place |
| Leading lines | Roads, rails or walls point to the subject | Guiding the eye |
| Negative space | Small subject, large empty area | Scale, loneliness, room for a title |

## 4. 3D materials

| Term | What you see | Use it for | In Blender |
|---|---|---|---|
| ▶ Clear coat | Glossy layer over duller paint | Cars, lacquer, wet stone | Principled, Coat |
| ▶ Displacement | Surface shape really moves, unlike a normal map | Close-up ground, brick, bark | Displacement node, with enough mesh detail |
| Anisotropy | Highlights stretch in one direction | Brushed metal, hair | Principled, Anisotropic |
| Iridescence | Colour changes with viewing angle | Soap bubbles, oil, shells | Principled, Thin Film |
| Sheen | Soft light edge on cloth | Velvet, wool | Principled, Sheen |
| Transmission | Light passes through clear material | Glass, water, ice | Principled, Transmission |
| HDRI lighting | A 360-degree photo lights the scene | Quick natural light and reflections | Environment Texture in World |
| Cel shading | Light and shadow in flat bands | Cartoon look | Shader to RGB (EEVEE), or toon shader |

## 5. Motion and animation

| Term | What you see | Use it for | Good start |
|---|---|---|---|
| ▶ Easing | Starts and stops softly | Every title and graphic | Fast in, slow settle |
| ▶ Anticipation and overshoot | Pulls back, goes too far, settles | Playful pop-ups | Small; skip on serious topics |
| ▶ Squash and stretch | Shape bends with speed and impact | Characters, stickers | Keep the same total size |
| ▶ Stagger | Items arrive one after another | Lists, captions | 2 to 6 frames apart |
| Follow-through | Loose parts stop later than the body | Flags, hair, tags | Same move, a few frames late |
| ▶ Motion blur | Fast things smear | Smooth fast graphics | 180-degree shutter |
| Smear frame | One stretched drawing between two poses | Snappy cartoon moves | 1 frame |
| ▶ Hit stop | Freeze for a moment on impact, then shake | Game clips, beat drops | About 1 to 2 frames at 24 fps for light, 3 to 4 for heavy |
| Particles | Many small bits: dust, sparks, snow | Life in the air | Few and slow |
| Dissolve with glowing edge | Object burns or fades away along a noise pattern | Logo and title exits | Fast Noise as the mask |

## 6. Editing and joining shots

| Term | What happens | Use it for |
|---|---|---|
| Invisible cut | A wall, person or fast pan hides the cut, so it feels like one shot | Moving from place to place |
| Smash cut | Sudden jump, often quiet to loud | Surprise, comedy |
| Cross-cutting | Two actions shown in turns, as if at the same time | Journeys, races |
| Cutting on action | Cut in the middle of a movement | Hiding a change of angle |
| Hyperlapse | Time-lapse while the camera travels a long way | Streets, long walks |
| Light wrap | Background light spills on the edge of a cut-out person | Making a green-screen or sticker subject belong |

## Terms people mix up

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
- **Changed the picture most:** golden hour, blue hour, silhouette, god rays, shallow depth of field.
- **Easy to miss:** clear coat on a car this size. It needs something bright to reflect.
- **Displacement** needed far more mesh detail than normal mapping. Too much of it broke the ground into pieces, so start very low.
- **God rays** need gaps that let light through and some mist. Too much mist hides the subject.

The demo was made in a cloud workspace with Blender 5.3.1 and Python, not on this Mac.

## Make the demo again
1. `blender -b -P look_terms.py -- PICTURES_FOLDER all 16 1080` (keep `realism_words.py` in the same folder)
2. `python terms_reel.py PICTURES_FOLDER demo.mp4` with the shared Python. It finds the fonts in `motion/fonts/`.

## Sources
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
