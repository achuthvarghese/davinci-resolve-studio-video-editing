# 3D and realism

Words that make 3D look real, 3D materials, Fusion 3D and the forest film.

## Eleven words that make 3D look real

*From `realism-words/realism-words.md`. [Sources and marks](../13-evidence/sources-and-labels.md#realism-wordsrealism-wordsmd)*

From the reel by ali.builds.things (instagram.com/reel/DhVKMwOzeMP, 47 seconds), checked 24 December 2026.

**The idea:** "make it realistic" tells an AI almost nothing. Name the exact effect, say where it goes, and say what must not change.

**What is confirmed.** The caption says there are twelve words and that the race, cars and rocks were made with Opus 5.6 and Blender, with an AI voice. The person who shared it listed eleven words. The twelfth is unknown. The reel itself was not watched for these notes, so its exact prompts are not here. The prompts below are our own.

**Our test.** `realism-words-demo.mp4` adds the eleven words one at a time to one scene, built in Blender 5.3.1 with Python. The Resolve steps come from manuals and tutorials and have not been tried in the app.

### What each word does

| # | Word | Plain meaning | Without it |
|---|---|---|---|
| 1 | Procedural noise | Maths makes uneven colour, so nothing is one flat shade | Looks like plastic toys |
| 2 | Normal mapping | Tells light the surface has cracks and bumps, without changing the shape | Surfaces look smooth |
| 3 | Roughness map | Decides which parts are shiny and which are dull | Everything has the same shine |
| 4 | Ambient occlusion | Darkens creases and places where things touch | Objects look slightly detached |
| 5 | Soft directional shadows | One main light with soft-edged shadows, all falling the same way | Objects float |
| 6 | Subsurface scattering | Light goes into skin, wax, leaves or cloth and comes out again | Skin and cloth look like painted board |
| 7 | Planar reflection | A flat surface such as water or a wet road mirrors the scene | Water looks like blue paper |
| 8 | Fresnel rim light | Edges turned away from the camera catch light | Subject sinks into the background |
| 9 | Water caustics | Bright, wavy light lines that water throws on the floor | Water has no depth |
| 10 | Volumetric fog | Air with thickness, so far things fade and light beams show | No sense of distance |
| 11 | Emissive bloom | Lights really glow, and the glow spreads past their edges | Lamps look like stickers |

In our test, shadows, normal mapping, fog and reflection changed the picture most. Ambient occlusion was the hardest to notice.

### Where you can use each one

| Word | On normal footage in Resolve | In Fusion (titles, 3D) | In Blender |
|---|---|---|---|
| Procedural noise | Fast Noise over a flat background, low opacity | Fast Noise | Noise Texture into Base Color |
| Normal mapping | Not possible on a filmed surface | Create Bump Map, Bump Map | Bump or Normal Map node |
| Roughness map | Not possible | Specular settings on Blinn or Cook Torrance | Noise into Roughness |
| Ambient occlusion | Paint a soft dark contact shadow under added text or objects | Ambient Occlusion node | Built into Cycles; AO node for more |
| Soft directional shadows | Relight cannot cast shadows. Use a blurred, offset dark copy for text | Shadow node, or a 3D light | Sun light; its Angle sets softness |
| Subsurface scattering | Not possible. A warm, gentle lift on backlit skin or leaves is the nearest | No direct tool found | Subsurface on Principled; Translucent for thin cloth |
| Planar reflection | Flipped copy, blurred and faded, under text or a product | Reflect node | Low Roughness; light probe plane in EEVEE |
| Fresnel rim light | Relight with a light behind the subject, plus Magic Mask | Reflect node, By Angle; Falloff | Layer Weight into Emission |
| Water caustics | Overlay a caustics clip with Screen or Add, masked to the floor | Fast Noise shaped into lines | Voronoi pattern (cheap) or Shadow Caustics (real) |
| Volumetric fog | **Cinematic Haze**: finds depth and adds haze, rays and drifting air | Fog 3D, Volume Fog | Box with Volume Scatter |
| Emissive bloom | **Glow**, limited to real lights | Soft Glow | Emission plus Glare set to Bloom |

"Not possible" means there is no true version, because the footage has no 3D information.

### Best three to try on your travel videos
1. **Cinematic Haze** for hills, forest roads and morning light. Turn on the depth preview, set the near and far limits, add a little density, then lower the strength. It arrived in Resolve 20.2.
2. **Glow** on real lamps and signs at night. Keep the threshold high so skin and sky do not glow.
3. **Relight as a rim light** on a person in front of a dark background. Put the light behind them and limit it with Magic Mask. It cannot make true shadows, so keep it weak.

Push an effect too far first, then pull it back until you only notice it when it is switched off.

### Things that trip people up
- **Bump is not shape.** The outline stays smooth, so close-ups and silhouettes need real geometry.
- **Fusion's Ambient Occlusion** needs a picture with depth and normals, plus the camera that made it. It does nothing useful on ordinary video.
- **Fusion's Volume Fog** needs a World Position pass from a 3D render. Use Cinematic Haze on footage.
- **Real caustics are limited in Blender.** Shadow Caustics works only for light bent through smooth objects, inside their shadow, and ignores reflections and fog. A moving pattern is usually enough. Our demo uses the pattern.
- **Thin cloth is not skin.** For a flag, the Translucent shader does the job. Our demo uses it. Keep subsurface scattering for thick, soft things.
- **Fog hides contrast.** Add it late and lightly.
- **Bloom needs very bright light.** Raise Emission first, otherwise the whole picture goes hazy.

### Prompts to copy

Use one at a time and compare each result with the last. Start with: *"Keep the camera, layout and objects exactly the same. Change only this:"*

1. **Procedural noise:** "Replace the flat ground and rock colours with layered procedural noise: large soft patches, then fine grain. Stay in the same colour family."
2. **Normal mapping:** "Add dry cracks and small bumps to ground and rock with a normal or bump map. Do not change the geometry."
3. **Roughness map:** "Make rock and sand almost fully rough, tyres dull, paint shiny with dusty dull patches, and chrome nearly mirror smooth."
4. **Ambient occlusion:** "Darken creases, wheel arches and every place an object meets the ground. No dark halos on open surfaces."
5. **Soft directional shadows:** "Use one low warm sun from behind left. All shadows fall the same way, sharp near the object and softer further away."
6. **Subsurface scattering:** "Let sunlight pass through the flag from behind so it glows and shows the folds."
7. **Planar reflection:** "Make the pool mirror the car and rocks, slightly broken by small ripples. Stronger at a low angle, clearer when looking down."
8. **Fresnel rim light:** "Add a thin cool rim only on edges turning away from the camera, so the car separates from the background."
9. **Water caustics:** "Put thin, bright, wavy light lines on the pool floor, moving slowly. Only under water."
10. **Volumetric fog:** "Add thin warm fog that gets thicker with distance and shows the sun's direction. The car stays clear."
11. **Emissive bloom:** "Make headlights and signs real light sources with a small glow. Nothing else glows."

The same habit works for video edits: "thin warm haze on the far hills only" gets a better result than "make it cinematic".

### Is Blender worth adding?
Only if you want 3D shots such as product scenes, 3D maps or title worlds. It is free and runs on Apple Silicon Macs with macOS 13 or newer (checked for version 5.2; Intel Macs are not supported). Use the Blender app, which has its own Python. The `bpy` package needs Python 3.13, so it must not go in the shared 3.9.6 environment. For normal travel edits, Resolve alone covers fog, glow and rim light.

### Run the demo again
1. With the Blender app installed: `blender -b -P realism_words.py -- OUTPUT_FOLDER`
2. Then, with the shared Python: `python words_reel.py OUTPUT_FOLDER demo.mp4`. It finds the fonts in `motion/fonts/`.

Both ran in a cloud workspace, not on this Mac. The first was run through the `bpy` package, not the Blender app.

### Sources
- Reel caption: instagram.com/reel/DhVKMwOzeMP
- Relight, its limits: davinciresolveclub.com/davinci-resolve-relight
- Cinematic Haze controls: Blackmagic, DaVinci Resolve 20.2 New Features Guide
- Glow and haze advice: mixinglight.com/color-grading-tutorials/glow-effects-cinematic-haze-resolve-20
- Fusion tool names: Blackmagic, Fusion GPU Accelerated Tools
- Reflect node: steakunderwater.com, Resolve 18.6 manual, part 2232
- Ambient Occlusion and Volume Fog nodes: jayaretv.com/fusion
- Caustics limits: irendering.net/blender-cycles-caustics-subsurface-scattering-random-walk
- Blender Bloom: docs.blender.org, Glare node
- Blender on Mac: renderahouse.com/blog/blender-system-requirements

Blender node choices without a source above come from our own test, except Shadow Caustics and the EEVEE light probe plane, which we did not run.

## 3D materials

*From `realism-words/more-terms.md`, section 4. [Sources and marks](../13-evidence/sources-and-labels.md#realism-wordsmore-termsmd)*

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

## 3D in Fusion

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 6.9. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

Fusion's 3D is a small film set. Flat pictures stand in space and a camera films them.

| Node | Role |
|---|---|
| Image Plane 3D | A picture on a board |
| Text 3D | Solid letters; Extrusion Depth makes them thick |
| Shape 3D | Cube, sphere, cylinder |
| Camera 3D | The camera: position, angle of view |
| Merge 3D | The room where everything meets |
| Renderer 3D | Takes the photograph: turns 3D back into 2D |

```
picture ──► ImagePlane3D1 ─┐
Text3D1 ───────────────────┼─► Merge3D1 ──► Renderer3D1 ──► MediaOut1
Camera3D1 ─────────────────┘
```

Rules: 3D nodes cannot connect directly to a normal Merge; **Renderer 3D must stand between**. In the Renderer, choose your Camera. If you use lights, turn lighting on in the Renderer.

**Camera Tracker** works out how the real camera moved, so 3D text can stand on a street. It needs a camera that travels, not only turns.

## Sunset forest drive: a 3D film made only with code

*From `forest-drive-demo/forest-drive.md`. [Sources and marks](../13-evidence/sources-and-labels.md#forest-drive-demoforest-drivemd)*

Made on 25 December 2026. Every tree, the road, the car and the sound are built in code. No downloaded models, no footage and no video generator.

### What it shows
- 17 seconds, 1920 x 816, 412 frames at 24 fps, in four shots: a drive-by, tracking beside the car, the front with headlights, and a rise over the forest.
- It looks like good animation, not real footage. It was rendered smaller and enlarged, so fine branches are soft.
- A full render took about 1 hour 45 minutes in a cloud workspace. It has not been run on the Mac.

### How it is made
1. `forest.py` builds and renders the scene with Blender's Python package (bpy 5.3.1, which needs Python 3.13): `python forest.py SHOT OUTDIR [frames] [samples] [percent]`, where SHOT is 1 to 4.
2. `finish.py` grades and finishes the frames.
3. `sound.py` makes the sound with maths.
4. `assemble.py` joins the shots and the sound.

`sunset-forest-drive.mp4` is the version to watch and `preview.jpg` shows stills. The larger master file (69 MB) is kept only on the Mac.
