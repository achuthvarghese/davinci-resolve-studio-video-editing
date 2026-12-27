# Transitions

Every way to join two shots, with its needs and its steps in Resolve.

## The full list

Merged on 27 December 2026 from the cuts notes, the travel techniques, the Resolve guides and the eleven effects. Similar joins share one row. A plain cut is still the default; see [cuts](cuts.md).

| Transition | Also called | Use it for | Steps in Resolve |
|---|---|---|---|
| Dissolve | Cross dissolve | Time or place passes | Cmd-T |
| Dip to black or white | Fade | Chapter, ending; memory, flash | Video Transitions |
| Wipe, iris, page, split | Barn Door, Slide | Part of a graphic design | Video Transitions |
| Smooth Cut | Morph cut | Hiding a small jump in a still talking head | 2-6 frames |
| Whip pan | Whip push | Energy, new place | In camera, or Transform with motion blur |
| Zoom-through | Crash Zoom, push, scale-through | Going into something | Adjustment clip, or Recipe 7 |
| Macro push in | Push to a detail | Linking the whole to a detail | [Effect 3](../06-effects-and-depth/effects-breakdown.md) |
| Spin | Rotation | High energy | Transform Angle |
| Object wipe | Mask wipe, Foreground Wipe, invisible cut | A pillar, person or bus reveals the next place | Polygon, or Magic Mask |
| Luma fade | Bright or dark areas first | Soft reveal | Luma matte |
| Light leak | Film burn | Nostalgic join | [Effects, masks and depth](../06-effects-and-depth/effects-masks-and-depth.md) |
| Glitch | Digital break | Tense or digital subject | 3-8 frames |
| Speed-ramp join | Ramp transition | Both shots move the same way | [Speed](speed-and-slow-motion.md) |
| Match move | Match cut with movement | Camera or subject path continues | [Lining shots up](cuts.md) |
| Pixel block dissolve | Squares, mosaic | Change of place, digital subject | [Effect 4](../06-effects-and-depth/effects-breakdown.md) |
| Hard smash | Smash cut with a settle | Reveal on a beat | [Effect 5](../06-effects-and-depth/effects-breakdown.md) |
| Black to white | Reversing screen | Turning point | [Effect 9](../06-effects-and-depth/effects-breakdown.md) |
| Strip build | Next shot arrives in panels | Waterfall reel | [Reference videos](../02-styles/reference-videos.md) |

## Which one and when

### Transitions: handles, catalogue and recipes

*From `editing-craft/cuts.md`, section 3. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftcutsmd)*

#### Handles
- Centred transition of N frames: N/2 spare on each clip. Starting or ending on the cut: N spare on one clip. [arithmetic]
- One second each side is a sound picking habit. It covers a centred transition of up to 2 s. [arithmetic]
- At 200% speed a clip uses twice the source, so its handles need twice as many source frames. [arithmetic]
- Never create handles by exposing a bad frame or slate. Shorten the transition or use a cut. [judgement]

#### Catalogue
Durations are starting points at 24-30 fps. [judgement] unless a source is given.

| Transition | Purpose | Conditions and alignment | Start with | Looks wrong when |
|---|---|---|---|---|
| Dissolve | Passage of time or place [verified: https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part1180.htm] | Calm motion; check the halfway frame | 12-24 f; longer if reflective | Two faces mix, or it hides a poor cut |
| Dip to black | Chapter, ending, pause | Finish the sentence and the sound first | 12-30 f each way | Repeated often, it chops the film up |
| Dip to white | Memory, energy, flash | Counts as a flash if quick; see section 7 | 6-12 f each way | Harsh, repeated |
| Wipe | Visible chapter or place change | Direction agrees with movement or layout | 10-20 f | One-off style |
| Iris | Period or comic feel, focus on a detail | Centre on the subject | 12-24 f | No design reason |
| Smooth / morph cut | Hide a **small** talking-head jump | See below | 2-6 f | Rubber mouth, sliding background |
| Whip pan | Energy, link places | See below | 6-12 f of blur | Speeds or directions differ |
| Zoom / push | Move "through" to next place | Same zoom direction and centre in both; fastest at the join | 8-16 f | Edges show, second half reverses |
| Spin | High energy | Same rotation direction and centre; hide corners | 8-14 f | Used in calm film; causes discomfort |
| Mask / object wipe | Passing object reveals B | Object fully crosses frame; track edge, slight feather | As long as the crossing | Gap, halo, B moves unlike A |
| Luma fade | Bright or dark areas reveal first | Strong tonal separation | 12-24 f | Noisy patches |
| Light leak | Soft, nostalgic join | Peak brightness covers the cut | 10-20 f | Fits neither light nor period |
| Glitch | Digital, tense subject | Short, with matching sound | 3-8 f | Random fashion; flash risk |
| Speed-ramp | Accelerate out, decelerate in | Both shots move the same way; peak speed at the join | 8-20 f each side | Static shots, duplicate frames |
| Match move | Subject or camera path continues | Same direction, screen position, speed | Hard cut, or 2-4 f | Horizon or scale jumps |

**Whip pan recipe.** Same direction and similar speed in both. Cut A about where its blur begins and enter B about where its blur is ending, then adjust by a few frames. Match brightness and colour; a brief dissolve can rescue a slight mismatch. Slower shutter gives more cover. [verified: https://nofilmschool.com/how-to-do-a-whip-pan] Other editors instead splice in a separate whip of about 24 frames, or fake it with movement plus **directional** blur along the travel axis. [verified: https://www.premiumbeat.com/blog/create-seamless-transitons-whip-pan/]

**Smooth/morph cut recipe.** One person, locked camera, static background, steady light, similar head position on both sides, cut in a pause. Hands, body movement, profiles and changing light cause failure; use a cutaway then. Adobe gives **no** frame count. [verified: https://blog.adobe.com/en/publish/2015/06/18/morph-cut-tips-tricks-for-best-results] Resolve's Smooth Cut also morphs with optical flow and is meant for short jump cuts. [verified: https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part1180.htm] Do not use it to make someone appear to say a sentence they did not say. [judgement]

**Easing.** For a move that spans the join, ease **in** on A and **out** on B, so speed peaks at the cut. Easing to a stop at the cut breaks the illusion. [judgement]

## In Resolve

### Adding a transition, step by step

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 4.4. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

A **transition** is a short change from one clip to the next, such as a dissolve. Most need handles on both clips.

1. Click the cut. Press **Cmd-T**.
2. Drag its edge, or press **Cmd-D**, to change the length.
3. Select it and adjust it in the Inspector.
4. Right-click > **Create Transition Preset** to keep it.

Right-click an ordinary dissolve > **Convert to Fusion Cross Dissolve**, then **Open in Fusion Page**, to build your own. Recipe 7 uses this. Transitions work on adjustment clips from 21.1 [N211].

**Common mistake:** clicking **Trim Clips** when Resolve warns about handles. It shortens your shots. Usually use a plain cut or a shorter transition.

### Transition shortcuts and fixes

*From `editing-craft/resolve.md`. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftresolvemd)*

| Goal | Steps |
|---|---|
| Add | Select cut (V). Cmd-T both, Option-T video, Shift-T audio. Press U first to choose the side. Cmd-D changes duration |
| No handles | Dialog offers Trim Clips, Skip Clips or Cancel. Skip, then make handles |
| Reuse | Adjust in Inspector → right-click > **Create Transition Preset**; also Set as Standard Transition |
| Smooth Cut | For a small jump in a still talking head, 2–6 frames. Reject it if mouth or hands melt |
| Zoom or push | Effects > Video Transitions: Crash Zoom, Zoom In/Out, Push, Slide, Camera Shake |
| Whip | Join two pans in the same direction at peak speed; cover the cut with 4–8 frames of directional blur or a Pan transition [unverified recipe] |
| Mask wipe | When an object fills the frame, clip B below, mask A's object edge in Fusion or Magic Mask, keyframe until B fills the frame [unverified recipe]. Quick form: Foreground Wipe |
| Luma | Matte clip on top with a luma composite mode, or a Fusion luma matte [unverified recipe] |
| Customise | Right-click a Fusion transition > open it in Fusion |

21.1 allows transitions on adjustment clips and saved Inspector presets [verified: NS211].

### Moving transitions: whip, zoom-through and spin

*From `travel-styles/resolve.md`, section 2. [Sources and marks](../13-evidence/sources-and-labels.md#travel-stylesresolvemd)*

#### 2.1 First choice: do it in camera
End shot A with a whip; start shot B with a whip in the same direction. Cut in the middle of both blurs, add a whoosh. No effect needed `[J]`.

#### 2.2 Built-in
Effects > Toolbox > Video Transitions > **Fusion Transitions**: Crash Zoom, Zoom In and Out, Camera Shake, Brightness Flash, Glitch, Film Strip. The Motion group only has Barn Door, Push, Slide, Split; no whip is listed [S12]. Set Duration and Alignment in the Inspector. A centred 12-frame transition needs 6 unused frames on each side [S12]. 21.1 also allows transitions on adjustment clips [S13].

#### 2.3 Zoom-through
**Footage:** both shots pushing forward, or a doorway/tunnel/window in A.
1. Effects > **Adjustment Clip** on the track above the cut, 12 frames, 6 each side [S14].
2. Select it > Fusion page: MediaIn1 > **Transform** > **Directional Blur** > MediaOut1. Transform **Edges: Mirror** [S14].
3. Source values: Size 1.0 > 3.0 at the cut > 1.0; Blur Length 0 > 0.15-0.20 > 0. Smooth in Spline (**S**), steepest at the cut [S14].
4. For a real "through" feel: Size 1.0 to 3.0 on the last A frame, then jump to 0.5 on the first B frame and rise to 1.0 `[J]`.
5. Directional Blur **Type** should be Zoom (or Centered), not Linear `[K]`; the source omits this.

#### 2.4 Whip pan (made in post)
Same adjustment clip and nodes; for a pan the Transform's own blur is enough.
1. Transform **Center X**: 0.5 to 1.5 over the A half; jump to -0.5 at the cut; back to 0.5 over the B half. Edges Mirror `[J]`.
2. Transform > **Settings > Motion Blur** on. Defaults: Quality 2, Shutter Angle 100 [S11]. Start Quality 6-8, Shutter 180-270 `[J]`.
3. Keep the travel direction the same through the cut. Vertical = Center Y.

#### 2.5 Spin
Transform **Angle** 0 to 90 over A, jump to -90, back to 0 over B; Size about 1.3-1.5 mid-spin; Mirror; Motion Blur as above `[J]`. Best with circular or top-down drone shots.

| Failure | Fix |
|---|---|
| Black borders | Edges Mirror; raise Size |
| No blur | Motion Blur is off on that node, or the preview switch by the Fusion transport is off [S11] |
| Looks stepped | Raise Quality; smooth the keyframes |
| Odd streak on the jump frame | Move the jump one frame, or lower Shutter Angle there |
| Stutter | Render in Place / render cache; judge on a render |

---

### Masked wipes and layered reveals

*From `travel-styles/resolve.md`, section 3. [Sources and marks](../13-evidence/sources-and-labels.md#travel-stylesresolvemd)*

#### 3.1 Object wipe (pillar, person, bus reveals next place)
**Footage:** an object that covers the frame edge to edge, moving one way, crisp trailing edge. 60 fps is easier to mask; add blur afterwards [S15].

**Fusion polygon (Free)**
1. Shot A (wiping object) on **V2**, shot B on **V1** below, overlapping the pass.
2. Select A at the first frame the back edge appears > Fusion page.
3. Add **Polygon** to MediaIn1's mask input and draw. Source: enable **Invert** and mask frame by frame [S16]. Draw round the area *behind* the object and Invert, so that area turns transparent `[K]`.
4. Polygon auto-keys its shape once keyframed `[K]`. Set first, last and middle, then fix halves in between; 3-5 frame gaps for a straight pole `[J]`.
5. **Soft Edge** 0.002-0.01, matched to the object's blur `[J]`.

**Power window + Magic Mask**
1. Two copies of A on V2 and V3, B on V1. One gets a rough window over everything *ahead of* the back edge; the other gets a Magic Mask of the object [S15].
2. Color page: right-click Node Editor > **Add Alpha Output**; join the node's key (blue) output to it [S17].
3. Only the trailing edge must be clean [S15].

**Fixes:** second shot leaks early = window too small. Hard cut-out look = add softness/motion blur. Object never fills frame = scale A up 10-20% during the pass `[J]`. Hide residue with a whoosh and speed near 200% `[J]`.

#### 3.2 Magic Mask 2 (Studio)
Color page > Magic Mask palette > plus eyedropper click on subject (blue), minus on spill (red) > **Track Forward and Reverse**. Quality **Faster/Better**; **Consistency** steadies edges (default 0); paint brushes fix single frames but do not track [S18]. 21.0 can render the mask as an external matte [S4]. Start on a frame with the whole body visible [S17].

#### 3.3 "Person / building / sky pops in"
**Needs:** tripod or stabilised shot; for a person, ideally an empty plate of the same view.
1. V1 = scene; V2 = same clip, Option-dragged up so frames line up.
2. Isolate the element on V2 (Magic Mask, or a window for buildings) + Alpha Output.
3. V1 must NOT contain the element: use the empty plate, a frozen clean frame, or a flat/graded/blurred background `[J]`. This is the most common mistake.
4. Edit page, V2 Transform: Zoom 0.8 > 1.05 > 1.0 over 8 frames, Opacity 0 > 100 over 3; or Position Y from below `[J]`. Stagger layers 3-6 frames on beats `[J]`.

#### 3.4 Sky replacement
Color page: new node > key the sky > drag **Sky Replacement** (Resolve FX Stylize) onto it. Raise **Sky Opacity** (starts at 0), or right-click node > **Add OFX Input** and connect your own plate to the lower green input. Clean with Shift Edge / Refine. **Sky Position > Match Motion: Track Original Sky** or Track Foreground, then **Auto-Size for Motion** [S19]. Pop: animate Sky Opacity 0 to 1 over 2-4 frames `[J]`.
- Not on Blackmagic's Studio-only list [S1]; some tutorials call it Studio [S19].
- Weak on forward drone moves and on reflections in water [S19]. If a video is presented as a factual record of a place, say the sky was changed `[J]`.

### Recipe 7. Zoom and whip transition

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

**7a. Zoom**

[from source: M `fusion-nodes/modifiers/anim-curves-and-bezier-spline.md`, for the method. Values tested: 28 December 2026, Resolve 21.2.2, generated clips. The sizes come out exactly as in the table.]

```
MediaIn1 ─► Transform1 ─► Dissolve (existing) ─► MediaOut1
MediaIn2 ─► Transform2 ─► Dissolve (existing)
```

1. On the cut add a 12-frame Cross Dissolve. Right-click > **Convert to Fusion Cross Dissolve**, then **Open in Fusion Page**.
2. Insert a Transform after each MediaIn. Keep the existing dissolve node.
3. On each **Size**: right-click > Modify With > **Anim Curves**. Source: Transition. Curve: Easing.

| Node | Offset | Scale | Resulting Size |
|---|---|---|---|
| Transform1 | 1.0 | 1.0 | 1 to 2 |
| Transform2 | 0.5 | 0.5 | 0.5 to 1 |

4. Use matching ease In and Out, so that speed peaks in the middle.
5. On the existing dissolve's own Anim Curves, set **Scale 5, Offset −2**. The pictures then mix for about 2 frames in the middle. Left alone, they show through each other for all 12.
6. Both Transforms: Edges **Mirror**. Settings > Motion Blur on, Quality 6, Shutter Angle 180.

**7b. Whip (slide with blur)**

[tested: 28 December 2026, Resolve 21.2.2, generated clips. The movement is right, but the Edges setting is corrected below]

Replace the dissolve with a Merge: Transform1 to orange, Transform2 to green. On each Center: Modify With > **XY Path**, then put Anim Curves on **X**. Transform1: Offset 0.5, Scale −1. Transform2: Offset 1.5, Scale −1. Edges **Mirror** on Transform1 and **Canvas** on Transform2. With Canvas on both, motion blur leaves a dark stripe at the join. Motion Blur Quality 10, Shutter Angle 270.

**Check:** both pictures travel the same way. Step through frame by frame for gaps. Add a soft whoosh. Save as a transition template.

## Checks

### Dissolves, zooms and whips

*From `editing-craft/fact-check.md`. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftfact-checkmd)*

No strong source with frame counts was found. All counts in `cuts.md` remain [judgement], as does the 24-frame whip example from a single tutorial.
