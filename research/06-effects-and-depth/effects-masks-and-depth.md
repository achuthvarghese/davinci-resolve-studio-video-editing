# Effects, masks and depth

Limits on enlarging, adjustment clips, masks, tracking, particles, film look, light and layouts.

## Find an effect

Merged on 27 December 2026. Each effect has one home, listed here.

| Effect | Also called | Where |
|---|---|---|
| Cut out a subject | Mask, sticker, Magic Mask | [Effect 1](effects-breakdown.md), [masked reveals](../03-cuts-and-transitions/transitions.md) |
| Text behind a person | Depth word | [Text animations](../04-text/text-animations.md) |
| Person or building pops in | Layered reveal | [Transitions](../03-cuts-and-transitions/transitions.md), 3.3 |
| Sky replacement | - | [Transitions](../03-cuts-and-transitions/transitions.md), 3.4 |
| Guidelines and crosshairs | Lock-on lines | [Effect 2](effects-breakdown.md) |
| Close details in a row | Split screen, Video Collage | [Effect 6](effects-breakdown.md), and below |
| Picture in a frame or on a cube | Image in a box, picture-in-picture | [Effect 11](effects-breakdown.md), and Recipe 8 below |
| Screen replacement | Tracked label | Recipe 6 below |
| Background blur, focus change | Shallow depth of field, rack focus, CineFocus | [Camera and light terms](../07-camera-light-framing/camera-and-light-terms.md), [AI tools](../10-resolve/versions-studio-and-ai-tools.md) |
| Relight, haze, light rays | God rays, fog | [Camera and light terms](../07-camera-light-framing/camera-and-light-terms.md), [AI tools](../10-resolve/versions-studio-and-ai-tools.md) |
| Film look | Grain, halation, letterbox, light leaks | Below |
| Freeze, shutter, bursts | - | [Speed](../03-cuts-and-transitions/speed-and-slow-motion.md) |
| Stabilise, enlarge, tracking, particles | - | Below |
| Glyph mosaic, block dissolve, black to white | - | [The eleven effects](effects-breakdown.md) |

Ready scripts for person masks, text behind a person and background blur: `skills/shorts-color-depth-grading/scripts/`.

## Effects and limits

*From `editing-craft/cuts.md`, section 6. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftcutsmd)*

### Enlargement before upscaling begins [arithmetic]

| Source width | 1920 timeline | 3840 timeline | Full-height 9:16 crop to 1080x1920 |
|---|---|---|---|
| 1920x1080 | 1.0x | already 2x upscaled | already 1.78x upscaled |
| 2560x1440 | 1.33x | already 1.5x upscaled | already 1.33x upscaled |
| 3840x2160 | 2.0x | 1.0x | 1.12x spare |
| 5312x2988 | 2.77x | 1.38x | 1.56x spare |

These are pixel limits, not quality promises: noise, focus, compression and lens softness arrive sooner. Multiply punch-in by stabiliser crop. For 1080p on a 1080p timeline, treat 10-15% as a cautious limit and check at full size. [judgement]

| Effect | Use | Conditions | Stop when |
|---|---|---|---|
| Stabilise | Small unwanted shake | Sharp frames, visible fixed background, spare edge | Crop hurts framing, background wobbles, faces bend. Try position-only before warp; try less strength first |
| Split screen | Compare, simultaneous events | Clear dividers; matched scale; one sound source leads | More than 2-3 moving panels on a phone |
| Picture-in-picture | Speaker plus screen or reaction | Keep off key content and app buttons | Viewer must read and watch a face together |
| Text behind subject | One place or title moment | Clear edge, slow subject, large short word, enough letters visible | Hair flickers, word unreadable |
| Background blur | Reduce clutter | Clean mask; blur grows with distance | Cut-out halo, sharp gaps between arms |
| Photo parallax | Bring one still to life | Clear foreground, repaired background, small move | Stretched faces, invented detail in evidence photos |
| Mask / tracking | Hide, reveal, isolate | Track through occlusion; feather to match focus | Edge slides |
| Grain, dust, flare | Unify or suggest a period | Low strength, movement matches scene | Seen before the subject |

All [judgement].

**Restraint test:** mute the effect. If meaning, clarity and feeling are unchanged, leave it off. One hero effect per section is a safer default than one on every shot. [judgement]

## Effects and adjustment clips

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 4.9. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

An **effect** (Resolve FX) changes the look of a clip: blur, glow, shake. Drag it onto the clip and adjust it in Inspector > Effects.

An **adjustment clip** is an empty clear sheet laid over other clips. Any effect on it changes everything below, for as long as it lasts.

1. Effects Library > Toolbox > Effects > **Adjustment Clip**.
2. Drag it above several shots.
3. Add the effect to the sheet.

It accepts Inspector transforms, Resolve FX, Fusion effects and grades.

**Common mistake:** leaving titles below the sheet, so they are affected too. Put titles above it.

## Blur, glow and shadow

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 6.3. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

- **Blur:** softens. Blur Size is the strength. Lock X/Y off allows blur in one direction.
- **Directional Blur:** streaks along an angle.
- **Glow:** makes bright parts bleed light. Raise Threshold so that only bright areas glow; then set Glow Size.
- **Shadow:** a drop shadow made from alpha. Set Offset, Softness and Colour. Needs a picture with transparent areas. Common mistake: shadowing a full-frame clip, where the shadow has nowhere to appear.

## Masks

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 6.5. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

A **mask** is a stencil: white areas are affected, black are not. Attach it to a node's **blue** input.

| Mask | Best for |
|---|---|
| Rectangle | Bars, screens, crops. Corner Radius rounds corners |
| Ellipse | Spotlights, faces |
| Polygon | Any shape; click points, click the first to close |
| B-Spline | Smooth organic shapes with fewer points |
| Magic Mask (Studio) | People and objects, found by clicking |

- **Soft Edge** feathers the border. **Invert** flips it. **Solid** off with **Border Width** gives an outline.
- Chain masks to combine them; choose Add or Subtract under Paint Mode.
- **A polygon animates itself.** Moving its points on another frame records a keyframe. That is **rotoscoping**: redrawing a mask as the subject moves.

**Magic Mask steps:** connect the clip to its orange input > view it > choose a clear frame > click the subject (blue point) > Option-click anything to remove > track forward and back > clean edges in the Matte tab. It is a node, not a mask shape, but its output may go into any blue input. Check hair, fingers and people crossing.

**Common mistake:** masking a Transform when you wanted to cut out the picture. Put the mask on the MediaIn or the Merge.

## Tracking

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 6.6. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

**Tracking** follows something in the shot so that a graphic can stick to it.

**Tracker** follows one or more points.

1. Add it after MediaIn. Place the crosshair on a sharp, high-contrast detail.
2. Track forward (and back if you started in the middle).
3. Use the data in one of two ways:
   - Another node: right-click its **Center** > **Connect To > Tracker1: Offset Position**.
   - Inside the Tracker: Operation tab > **Match Move**; connect the graphic to green.

Studio uses **IntelliTrack**, an AI point tracker, by default. One point gives position; two or more can give rotation and size.

**Planar Tracker** follows a flat surface: sign, wall, phone, table.

1. Go to the frame where the surface is largest and squarest. Click **Set** for Reference Time.
2. Draw a shape **inside** the surface.
3. Motion Type **Perspective**, Tracker **Point**.
4. Track to the end and to the start.
5. Set Operation to **Steady** and play. The surface should stand still.
6. Set Operation to **Corner Pin** to attach a picture.

If it slips, try **Hybrid Point/Area** and mask anything passing in front.

**Create Planar Transform** makes a separate node carrying the movement. Use it to move a mask or paint with the surface.

**Common mistake:** changing the reference frame after tracking. It deletes the track.

## Displace and Fast Noise

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 6.7. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

**Fast Noise** makes cloudy moving patterns: fog, smoke, water. **Seethe Rate** makes it move by itself.

**Displace** pushes pixels around using a second picture as a map: main picture to orange, Fast Noise to green. Small values give heat haze or water; large ones tear the picture. Start near zero.

## Particles

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 6.8. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

A **particle system** creates many small moving things: snow, dust, sparks. The minimum is two nodes:

```
pEmitter1 ──► pRender1 ──► Merge1 (green)
```

**pEmitter** gives birth to them: Number, Lifespan, Velocity, Style, Region. **pRender** turns them into a picture; it starts in 3D, so set Output Mode to **2D** for a simple overlay. Forces such as pTurbulence sit between them.

**Common mistake:** jumping around the timeline. Particles depend on earlier frames, so play from the start.

## Recipe 6. Screen replacement and tracked label

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

**6a. Replace a phone or television screen**

[from source: M `fusion-nodes/tracking-nodes/planar-tracker-node-steady-mode.md`; same method in P18, Tracker Nodes]

```
MediaIn1 (shot) ──────►(O) PlanarTracker1 ─► MediaOut1
MediaIn2 (new screen) ►(Corner Pin 1) PlanarTracker1
```

1. Track the screen as in 6.6, with Motion Type Perspective.
2. Operation > **Corner Pin**. Connect MediaIn2 to the Corner Pin 1 input.
3. On the reference frame, drag the four corners onto the screen.
4. Merge Mode: **FG over BG**.
5. Finger crossing the screen: place the original hand on top with another Merge and mask, as in recipe 2.

**Check:** zoom to 200% and watch one corner. Slightly soften or darken the new picture to match.

**6b. Label that follows an object**

[built from documented tools, untested. A script could add the Tracker but could not start the tracking on 28 December 2026, so 6a and 6b need a person]

```
MediaIn1 ─► Tracker1                (side branch, supplies movement only)
MediaIn1 ─►(O) Merge1 ─► MediaOut1
Text1 ───►(G) Merge1
```

Track a clear detail. Right-click **Merge1 Center > Connect To > Tracker1: Offset Position**. Move the label off the object with the **Tracker Offset** button above the viewer, or by moving Text1's own Center.

## Recipe 8. Picture-in-picture with shadow

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

[tested: 28 December 2026, Resolve 21.2.2, generated clips. Values work as written]

A **picture-in-picture** is a small video over a larger one.

```
MediaIn1 (main) ─────────────────────────►(O) Merge1 ─► MediaOut1
MediaIn2 (small) ─► Transform1 ─► Shadow1 ─►(G) Merge1
   ▲(B) Rectangle1
```

1. Stack both clips on the timeline and make a **Fusion clip**, so both have the same size.
2. Rectangle1 on MediaIn2: Width 1, Height 1, Corner Radius 0.08.
3. Transform1: Size 0.30, Center 0.81, 0.80. Edges **Canvas**.
4. Shadow1 **after** Transform1, so there is empty space for it: Softness 0.02, dark colour, alpha 0.5, Shadow Offset 0.51, 0.48 (down and right; 0.5, 0.5 is no offset).
5. Entrance: Transform1 Size 0 to 0.30 over 10 frames, smoothed.

For a plain box, the Edit page is quicker: V2, Zoom 0.30, change Position.

---

## Film look, light, layout

*From `travel-styles/resolve.md`, section 9. [Sources and marks](../13-evidence/sources-and-labels.md#travel-stylesresolvemd)*

### 9.1 Film Look Creator (Studio)
1. Fix exposure and white balance. Separate node after that; Color page > Effects > drag **Film Look Creator** on [S31].
2. Colour managed: leave input/output at timeline. Unmanaged: set **Color Space Overrides** [S31].
3. Preset **Default No Effects** (base look only) or **Clean Slate** (nothing). Blend sliders: Film Look, Color, Effects [S31]. 21.0 added an Aurora preset and contrast roll-off [S4].

| Control | Start `[J]` | Note |
|---|---|---|
| Film Look Blend | 50-70% | lower first if too strong |
| Halation | low; Highlights Only on | separate Halation FX gives more control [S31] |
| Grain | fine, just visible at 100% | denoise first [S31]; heavy grain breaks up in Reels compression |
| Gate Weave | very low | off for stabilised or titled shots |
| Flicker | 0-low | memory/archive scenes |
| Film Gate | inserts only | needs a full frame [S31] |

- 21.1.1 fixed Halation controls in Film Look Creator [S32], so 21.1.0 advice may not apply.
- Odd glow at edges: image does not fill the frame. Whole edit: adjustment clip on top, titles above it `[J]`. Lashes go soft: Image Defocus 1.000 [S31].
- Free: film LUT + blurred highlights in Screen + grain overlay `[J]`. Film Grain, Halation, Analog Damage FX are Studio [S1]. **Film Damage** is not on that list.

### 9.2 Light leaks and film burns
1. Leak clip on V2 centred on the cut, 1-2 s. Inspector > Composite Mode **Screen** (or **Add**, hotter) [S33].
2. Opacity 0 > 80-100 at the cut > 0. As a wash: about 50 [S33]. Film burn clips: same method, 8-16 frames, peak on the cut `[J]`.
3. No stock: Fusion **Fast Noise**, low Detail, high Contrast, low Brightness, Seethe Rate above 0, Two Color black/orange, soft Ellipse mask; set Screen [S33].
- Grey veil: lower the leak's Lift to true black [S33]. **Burn Away** is a built-in transition; cache it [S12]. One leak per scene change `[J]`.

### 9.3 Letterbox
**Timeline > Output Blanking > 2.39.** File stays 16:9. Deliver: "Disable sizing and blanking output" off [S34]. It covers titles too `[K]`. To slide bars in, use black Solid Colors or keyframed Crop on an adjustment clip instead `[J]`.

### 9.4 16:9 or 4:3 inside 9:16
1. Duplicate timeline > right-click > **Timelines > Timeline Settings** > custom settings > 1080 × 1920; mismatched: **Scale entire image to fit** [S34].
2. Background: copy on V1, Zoom to fill, Gaussian Blur, darken 20-30%; or plain black/cream `[J]`.
3. 4:3: at 1080 wide = 810 high. Get it by cropping 12.5% off each side of 16:9, then scaling up 1.33x. 16:9 = 1080 × 608.
4. Place slightly above centre, text in the spare area `[J]`.

### 9.5 Split screen: Video Collage
1. One clip per track, stacked. Resolve FX Transform > **Video Collage** on top clip > Workflow **Create Tile** > Preview Layout on [S35].
2. **Columns/Rows:** 1×2 or 1×3 for 9:16; 2×2 for four; Rounding, Margins, Spacing (all 0 = flush). Frame with **Resize Content** Pan/Tilt/Zoom [S35].
3. Copy > others: **Paste Attributes > Plugins** > choose each clip's **Active Tile** [S35].
- All in tile 1: set Active Tile. Fix the layout before pasting. Slow: Timeline Proxy Resolution Half [S35]. Edition: absent from the Studio-only list [S1], though a forum post reportedly said Studio [S35].
- Bring panels in 3-6 frames apart, on beats; one moving panel at a time reads best `[J]`.

### 9.6 16:9 to 9:16
Do 9.4 step 1 with **Scale full frame with crop**. Select clips > Inspector > Video > **Smart Reframe** (Studio) > Object of Interest: **Reference Point** on subject > **Reframe** [S34][S36]. Correct with Position X.
- Needs separate clips, not one finished movie [S36]. Do not change Project Settings; that affects every timeline [S36]. Wide landscapes: use 9.4 or 9.5 instead `[J]`. 1080p sources go soft; 4K does not.

---

## Which tool for which effect

*From `cinematic-terms/colour_effects_delivery.md`. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termscolour_effects_deliverymd)*

**In short.** Use the Color page for masks and light, Fusion for tracking and layers, and the Edit page for simple boxes and overlays. Most AI tools need Studio. The project already has Studio.

**What the sources say**

- Magic Mask v2 needs only **clicks**, handles people and objects together, and has a paint tool for fixes. It is weak on soft, see-through edges. (D) — [manual, Magic Mask v2](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/magic-mask/magic-mask-v2-tracking.md), [limits](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/magic-mask/magic-mask-v2-and-magic-mask-v1-legacy-version.md)
- Object Removal works best on a small object moving across a steady background. Grey areas mean it found nothing to fill with. (D) — [manual, Object Removal](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-fx/resolve-fx-revival/denoising-object-removal-and-patch-replacement.md)
- Sky Replacement does **not** select the sky. You select it with a qualifier, window or Magic Mask, then add the effect. (D) — [manual, Sky Replacement](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-fx/resolve-fx-stylize/scanlines-and-sky-replacement.md)
- Blackmagic says match move is handled better in Fusion than with the Match Move effect. (D) — [manual, Match Move](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-fx/resolve-fx-transform/match-move-a-tracker-control-in-the-match-move-filter.md)
- Picture in Picture on the Color page needs **Add Alpha Output**, or the background is black. On Edit or Cut it is simply dropped on the upper clip. (D) — [21 guide, PiP](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-21/color-and-keyframing/resolve-fx-and-resolve-fx-video-collage-updated.md)
- Tested here (T): masks, Text+, Ultra Keyer on clean generated green, Depth Map, glow and 3D text worked. Particles showed nothing. Relight and Motion Trails gave no still when added in Fusion by script. Optical Flow, Speed Warp, Super Scale and stabilise ran, but quality was not judged. Trackers were not tried.

**Quick chooser**

| Job | First choice | Backup |
|---|---|---|
| Words behind a person | Magic Mask with Alpha Output, person copied on the track above the text | Fusion Magic Mask or rotoscoped mask |
| Remove a small thing | Object Removal | Patch Replacer, or clean plate in Fusion Paint |
| Remove a tripod or drone shadow in 360 | Patch in Fusion with LatLong Patcher and Paint | Reframe to avoid it |
| New phone screen | Fusion Planar Tracker, Corner Pin | Surface Tracker |
| New sky | Selection, then Sky Replacement | Soft gradient on the old sky |
| Photo with depth | Fusion image planes with Camera 3D | Depth Map with small moves |
| Several videos at once | Video Collage | Edit page Zoom, Position and Crop |

**Advice and working**

- 8-bit compressed clips give noisy keys. Prefer Magic Mask or a window with feathering to a colour key (J).
- Track and clean up **before** creative blur and grain. Add grain last so patches blend (C).

**Not known**

- No effect was tested on real footage, so no quality claim is made.
- Edge quality of Magic Mask on the ONE RS lens is unknown.
