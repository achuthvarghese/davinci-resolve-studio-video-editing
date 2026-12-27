# Eleven effects from a reel

Cut-outs, guidelines, macro push, block dissolve, smash, crops, curved path, letters, black to white, glyphs and boxes.

## Eleven effects from a reel's "Effects breakdown"

*From `effects-breakdown/effects-breakdown.md`. [Sources and marks](../13-evidence/sources-and-labels.md#effects-breakdowneffects-breakdownmd)*

From a screenshot of a reel, studied 25 December 2026. The list belongs to one short graphic video about a single subject.

**How sure is this?** Only the list of names was seen, not the reel. Most names are clear. Three are my reading:
- **Hard smash**: a hard cut on an impact, where the subject lands too big and settles. "Smash cut" is the standard term nearby.
- **Black to white**: the background flips from black to white and the text reverses. It could also mean black-and-white to colour.
- **Image in a box**: a picture inside a frame, or on a 3D box. The demo shows both.

**What was tested.** All eleven were built in Python and are in `effects-demo.mp4`, with a camera drawn in code. The Resolve steps have not been tried in the app. Steps marked (M) use tools described in a Blackmagic manual or an article listed at the end. The rest is working knowledge of common Fusion tools. Frame counts are for 30 fps and are starting points.

### At a glance

| # | Effect | What the viewer sees | Best use | Effort in Resolve |
|---|---|---|---|---|
| 1 | Cut out subject | Background goes, subject stays | Introduce a person or object | Low, if the outline is clean |
| 2 | Guidelines and crosshairs | Thin lines measure and lock on | "Look at this exact part" | Medium |
| 3 | Macro push in | Fast move into a tiny detail | Link the whole to a detail | Low |
| 4 | Pixel block dissolve | Next shot arrives in squares | Change of place, digital subjects | Medium |
| 5 | Hard smash | Sudden hit, too big, settles | Reveal on a beat | Low |
| 6 | Detailed crops in a row | Three or four close details side by side | Material, food, craft, a place | Low |
| 7 | Curved path | Things travel along a bend | Journey, process, link between ideas | Low |
| 8 | Letters popping | Letters jump in one by one | One or two hero words | Low |
| 9 | Black to white | Whole screen reverses | Turning point, before the answer | Low |
| 10 | Glyph mosaic | Picture made of letters | Code, AI, data, mystery reveal | Medium, or a free add-on |
| 11 | Image in a box | Picture framed, or on a turning cube | Several pictures of one subject | Frame low, cube medium |

### How to make each one

**1. Cut out subject.** Color page > Magic Mask > click the subject > track. Right-click the node area > **Add Alpha Output** and join the mask node's blue output to it. Put the new background on the track below (M, Studio only).
Python: a picture with a transparent background, a grown copy of its shape as the white edge, and a blurred copy as shadow.
*Watch for:* hair, fingers and flicker. Check while playing, not on a still.

**2. Guidelines and crosshairs.** Fusion: thin Rectangle masks on Backgrounds for lines and an Ellipse with a border for the ring. Grow each line over 10-15 frames, 3 frames apart. Attach them to a Tracker if the subject moves.
Python: lines start from the subject's real edges.
*Watch for:* made-up measurements. Use a true fact, such as a height, distance or date, or no number.

**3. Macro push in.** Fusion: Transform, set **Pivot** on the detail, animate Size over 25-35 frames, slow at both ends, motion blur on. Better still, film a real close-up and cut to it at the fastest moment.
Python: multiply the size each frame instead of adding to it, so the speed feels even.
*Watch for:* softness. A 4K clip in a 1080p timeline allows about 2x before it softens.

**4. Pixel block dissolve.** Resolve's manual lists no transition with this name. **Noise Dissolve** is the nearest ready one (M). For squares: make a noise picture, shrink it to a tiny size, enlarge it with nearest-neighbour filtering, then use it as the mask between two clips while its threshold moves. **Mosaic Blur** with Square cells adds the flat-colour stage (M).
Python: each square gets its own swap time, first as one flat colour, then the real picture.
*Watch for:* very small squares, which turn to mush after upload. The demo uses 60 px.

**5. Hard smash.** Hard cut. On the new shot, animate zoom from about 3.5x to 1x in 4 frames, with blur, then a tiny shake for 8-10 frames. One low hit sound on the exact cut.
*Watch for:* repeating it. One per video. The calm second before it does half the work.

**6. Detailed crops in a row.** Duplicate the clip on three tracks, crop each and slide them side by side. Bring them in 5 frames apart and let the pictures drift slowly inside.
*Watch for:* mixed light or zoom. Equal size, equal gap, one detail each.

**7. Curved path.** Fusion: animate a Transform's position with a **Path**. The curve stays fixed and one value, **Displacement**, moves the object along it. **Heading** turns the object with the curve (M). For words, Text+ > Layout > Type: **Path**, then animate **Position on Path** (M).
Python: measure the curve into equal distances first, or speed jumps in the bends.
*Watch for:* full rotation. Leaning about a third of the angle looks calmer.

**8. Letters popping.** Text+ > right-click the text > **Follower**. Animate size in its Modifiers tab: small, slightly too big, normal, over 7 frames. In Timing, set the order and a delay of 1-2 frames (M).
*Watch for:* **Malayalam and Hindi**. Letters join, so pop whole words instead. Do not use this on sentences.

**9. Black to white.** Put a white circle above everything with composite mode **Difference** and grow it from a letter to past the screen edges over 20-25 frames. Text reverses by itself.
*Watch for:* colour pictures under it, which turn negative. Never repeat it quickly: flashing can cause seizures.

**10. Glyph mosaic.** Also called ASCII art. Free add-on: **ASCII Resolve** by skapecreates. Its page does not say if commercial use is allowed or which versions work, so ask before paid work (M).
Python: cut the picture into cells, measure how dark each is, and pick a letter with that much ink. Refresh letters 12 times a second for a live feel.
*Watch for:* busy pictures. A clear shape on a plain background reads best. Reveal the real picture afterwards.

**11. Image in a box.** Frame: crop the clip and add a thin outline just outside it. Cube: **Cube 3D** takes a picture on each of its six sides (M), then Merge 3D, Camera 3D and Renderer 3D.
Python: four corner points per side and a perspective stretch.
*Watch for:* faces on the cube's edges, and spinning without a reason. Each side should show something new.

### Why they work together
They are not eleven separate tricks. One subject leads through all of them:
1. **Meet it**: cut out, guidelines.
2. **Go inside**: macro push, block dissolve.
3. **Wake up**: hard smash.
4. **Explain**: crops, curved path.
5. **Say it**: letters, black to white.
6. **Finish**: glyph mosaic, image in a box.

Eleven in 26 seconds is a demonstration. For a real video pick **two or three**, plus plain shots between them.

### Ideas for your videos (judgement)
- **Travel:** crops in a row for food, fabric or carvings; curved path between stops; macro push on a texture, cut to the wide view.
- **Talking clip:** cut out the speaker once, pop one key word, stay plain otherwise.
- **Tech or AI topic:** guidelines, block dissolve and glyph mosaic belong together.
- **Emotional or slow travel film:** leave out smash, blocks and glyphs.

### Prompts to copy
- "Cut the subject out, drop the background down in half a second, then add a thin white edge and one soft shadow."
- "Push into [detail] for 1.2 seconds, slow at both ends, with motion blur. At the closest point, dissolve to [next shot] in 60-pixel squares, starting from the centre."
- "On the drum hit, hard cut to [subject] on a flat colour. Start 3.5 times too big, settle in 4 frames, tiny shake."
- "Show [subject] as letters picked by darkness for one second, then reveal the real picture from left to right."

### Run or change the demo
`python effects_reel.py demo.mp4` makes the video. `--sheet sheet.jpg` gives quick stills. `--only 5` renders scene 5 again. It needs `motionkit.py` from the `motion` folder. Colours, words, block size and scene lengths are at the top. Full render took 27 seconds on four cloud processors. It has not been run on the Mac.

### Sources
- Transitions, including Noise Dissolve: https://ltbits.github.io/davinci-resolve-manuals/DR18/DR18-RM06-EditingEffectsAndTransitions.pdf (version 18 manual, read in part)
- Mosaic Blur: https://ltbits.github.io/davinci-resolve-manuals/DR18/DR18-RM12-ResolveFXOverview.pdf (version 18 manual, read in part)
- Follower timing: https://www.steakunderwater.com/VFXPedia/__man/Fusion18-6/Fusion18_Manual_files/part990.htm and part991.htm (version 18.6)
- Magic Mask and Alpha Output: https://davinciresolveclub.com/davinci-resolve-magic-mask/
- Path, Displacement, Heading: https://mixinglight.com/color-grading-tutorials/understanding-the-fusion-path-modifier/
- Text on a path: https://tryuncle.com/learn/davinci-resolve/davinci-resolve-fusion-text-follow-a-path
- Cube 3D: https://jayaretv.com/fusion/cube-3d-node/
- ASCII Resolve: https://digitalproduction.com/2026/04/07/ascii-resolve-free-resolve-effect-turns-footage-into-configurable-text-art/
- Smash cut: https://www.studiobinder.com/blog/what-is-a-smash-cut/
