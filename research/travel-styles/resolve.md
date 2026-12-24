# Travel-video techniques in DaVinci Resolve Studio 21 (installed: 21.1.1, macOS)

Researched 2026-12-22 from web sources only. Nothing was tested in Resolve.

**Evidence tags**
- `[S#]` = stated by that source (list at the end, with the version it covers).
- `[K]` = general Resolve knowledge, NOT confirmed in a source this session. Check the label in the app first.
- `[J]` = judgement: a starting value or taste call.
- "Studio" / "Free" = edition. Studio list is Blackmagic's own [S1].

**Limits of this research.** The 21 Reference Manual (about 4,400 pages) could not be read directly. Where a third-party page cites the 21.1 manual, that is second-hand. Older manual pages (18.x) were used where labels are likely unchanged. Three Blackmagic forum threads on 21.0.3 retiming would not load. Most trainer material is video and was not watched.

---

## 1. Speed

### 1.1 Speed ramp
**Footage:** continuous movement (walk, vehicle, drone push). 50/60/120 fps if any part goes slow. Leave handles.

1. Edit page: select clip, **Cmd-R** (Clip > Retime Controls) [S2][S3].
2. Playhead at the start of the change > small arrow by the percentage under the clip (Clip Speed pop-up) > **Add Speed Point**. Repeat at the end. Two points minimum [S2].
3. Set the middle segment: pop-up > **Change Speed**, or drag the point's **top handle** (changes speed and length). The **bottom handle** moves which source frame sits at the point, without changing speed [S2][S3].
4. Ease it: open **Keyframes tab > Keyframe Curves > Retime Speed** (or **Retime Frame**). Select the point, make it Bezier, pull the handles [S3].
5. Inspector > Video > **Retime and Scaling** > Retime Process (see 1.2).

- **Selection mode (A)** overwrites the neighbour when the clip changes length; **Trim mode (T)** ripples [S2][S3].
- **Speed Ramp presets** in the pop-up replace existing speed changes with five steps from 10% to 90%; try on a copy [S3].
- **Starting values:** slow part 20-50%, whip into a cut 300-600% [S2]. Ramp length 8-15 frames; fast-slow-fast 400 / 40 / 400% `[J]`.

**What changed in 21**
- 21.0: retime uses the same four-point Bezier as other keyframes, can be edited over several clips, and keyframes support subframes [S4].
- 21.0.3: "legacy speed mode retime curve option" and configurable keyframe ease actions, assignable to keys [S5][S6].
- What the modes do, from two small third-party articles only: the new default works out speed and frame curves together; **Legacy** behaves like 18-20, each point independent [S6][S7]. Try default first; go Legacy if the start or end of the ramp misbehaves [S7]. Do not mix both in one sequence [S6].
- **Where Legacy is: sources disagree.** One says the clip's speed menu [S6]; one, about the iPad, says the three-dot menu at the top of the Curve Editor [S7]. Check both places.
- **Where the curve is: sources disagree.** A 21.0.2 guide still says right-click > **Retime Curve** [S2]; a 21.1 guide says that is the old workflow [S3].

| Failure | Fix |
|---|---|
| Speed dips or overshoots | Pull handles sideways (time), not up/down [S6]; or Legacy mode |
| Later shots slide off the music | Use A not T, or ramp before cutting to music |
| Zoom/position keyframes drift | Retime first, transform after [S2] |
| Clip sound vanishes | Often muted with variable speed. The 21.1 manual reportedly contradicts itself here [S3]. Detach sound and use whooshes/ambience |

### 1.2 Slow motion: true frames first, invented frames second
**Rule:** lowest clean speed = timeline fps ÷ source fps.

| Source | 24p | 25p | 30p |
|---|---|---|---|
| 50 fps | 48% | 50% | 60% |
| 60 fps | 40% | 41.7% | 50% |
| 120 fps | 20% | 20.8% | 25% |

(Arithmetic. For 59.94/119.88 into 23.976/29.97 the 24p/30p columns still hold.)

**Method A, conform the whole clip (no invented frames):** Media Pool > right-click > **Clip Attributes > Video > Video Frame Rate** > set to timeline rate. 50 fps set to 25 plays at half speed. Only video duration changes, so sync sound breaks [S8]. Do this before editing the clip `[J]`.

**Method B, one section only:** right-click > **Change Clip Speed**, or 1.1, using the table.

**Set timeline fps before importing.** It locks once media is in the pool; otherwise create a new timeline with Use Project Settings off [S8]. Phone clips may be variable frame rate: check in MediaInfo and transcode to constant if sync drifts [S8].

**Optical Flow / Speed Warp**
1. Inspector > Video > Retime and Scaling > **Retime Process: Optical Flow**. Motion Estimation is grey until you do [S9].
2. **Motion Estimation:** Standard Faster/Better, Enhanced Faster/Better, or **Speed Warp**; on Mac choose **AI Speed Warp Metal** [S9][S10].
3. Leave the project default alone, or every mismatched clip gets Speed Warp [S9].

- Optical Flow = Free. Speed Warp = **Studio** [S1][S9]. Blackmagic claims Metal is up to 2x faster [S4]; one benchmark set at 50% had a 3.7 fps median [S9]. Render in Place.
- **Works:** one clear subject, plain background, short shutter. **Breaks:** crossing legs, wheels, water, leaves, crowds, rolling-shutter shake `[J]`.
- **Smeared edges:** Enhanced Better, then Frame Blend [S9], or use a less extreme speed.
- Try 50% of the clean limit; go lower only after checking `[J]`.

### 1.3 Added motion blur after speeding up
**Studio:** Color page > **Motion Effects > Motion Blur**: Motion Est. Type (Better/Faster), Motion Range, amount 0-100; or Resolve FX Motion Blur [S11]. Start 20-35 `[J]`.
**Free:** Fusion MediaIn > **Optical Flow** > **Vector Motion Blur** (vectors to the green input) > MediaOut; adjust Scale [S11]. Keep cuts out of the analysed range; recalculate after retiming [S11].

---

## 2. Moving transitions

### 2.1 First choice: do it in camera
End shot A with a whip; start shot B with a whip in the same direction. Cut in the middle of both blurs, add a whoosh. No effect needed `[J]`.

### 2.2 Built-in
Effects > Toolbox > Video Transitions > **Fusion Transitions**: Crash Zoom, Zoom In and Out, Camera Shake, Brightness Flash, Glitch, Film Strip. The Motion group only has Barn Door, Push, Slide, Split; no whip is listed [S12]. Set Duration and Alignment in the Inspector. A centred 12-frame transition needs 6 unused frames on each side [S12]. 21.1 also allows transitions on adjustment clips [S13].

### 2.3 Zoom-through
**Footage:** both shots pushing forward, or a doorway/tunnel/window in A.
1. Effects > **Adjustment Clip** on the track above the cut, 12 frames, 6 each side [S14].
2. Select it > Fusion page: MediaIn1 > **Transform** > **Directional Blur** > MediaOut1. Transform **Edges: Mirror** [S14].
3. Source values: Size 1.0 > 3.0 at the cut > 1.0; Blur Length 0 > 0.15-0.20 > 0. Smooth in Spline (**S**), steepest at the cut [S14].
4. For a real "through" feel: Size 1.0 to 3.0 on the last A frame, then jump to 0.5 on the first B frame and rise to 1.0 `[J]`.
5. Directional Blur **Type** should be Zoom (or Centered), not Linear `[K]`; the source omits this.

### 2.4 Whip pan (made in post)
Same adjustment clip and nodes; for a pan the Transform's own blur is enough.
1. Transform **Center X**: 0.5 to 1.5 over the A half; jump to -0.5 at the cut; back to 0.5 over the B half. Edges Mirror `[J]`.
2. Transform > **Settings > Motion Blur** on. Defaults: Quality 2, Shutter Angle 100 [S11]. Start Quality 6-8, Shutter 180-270 `[J]`.
3. Keep the travel direction the same through the cut. Vertical = Center Y.

### 2.5 Spin
Transform **Angle** 0 to 90 over A, jump to -90, back to 0 over B; Size about 1.3-1.5 mid-spin; Mirror; Motion Blur as above `[J]`. Best with circular or top-down drone shots.

| Failure | Fix |
|---|---|
| Black borders | Edges Mirror; raise Size |
| No blur | Motion Blur is off on that node, or the preview switch by the Fusion transport is off [S11] |
| Looks stepped | Raise Quality; smooth the keyframes |
| Odd streak on the jump frame | Move the jump one frame, or lower Shutter Angle there |
| Stutter | Render in Place / render cache; judge on a render |

---

## 3. Masked wipes and layered reveals

### 3.1 Object wipe (pillar, person, bus reveals next place)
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

### 3.2 Magic Mask 2 (Studio)
Color page > Magic Mask palette > plus eyedropper click on subject (blue), minus on spill (red) > **Track Forward and Reverse**. Quality **Faster/Better**; **Consistency** steadies edges (default 0); paint brushes fix single frames but do not track [S18]. 21.0 can render the mask as an external matte [S4]. Start on a frame with the whole body visible [S17].

### 3.3 "Person / building / sky pops in"
**Needs:** tripod or stabilised shot; for a person, ideally an empty plate of the same view.
1. V1 = scene; V2 = same clip, Option-dragged up so frames line up.
2. Isolate the element on V2 (Magic Mask, or a window for buildings) + Alpha Output.
3. V1 must NOT contain the element: use the empty plate, a frozen clean frame, or a flat/graded/blurred background `[J]`. This is the most common mistake.
4. Edit page, V2 Transform: Zoom 0.8 > 1.05 > 1.0 over 8 frames, Opacity 0 > 100 over 3; or Position Y from below `[J]`. Stagger layers 3-6 frames on beats `[J]`.

### 3.4 Sky replacement
Color page: new node > key the sky > drag **Sky Replacement** (Resolve FX Stylize) onto it. Raise **Sky Opacity** (starts at 0), or right-click node > **Add OFX Input** and connect your own plate to the lower green input. Clean with Shift Edge / Refine. **Sky Position > Match Motion: Track Original Sky** or Track Foreground, then **Auto-Size for Motion** [S19]. Pop: animate Sky Opacity 0 to 1 over 2-4 frames `[J]`.
- Not on Blackmagic's Studio-only list [S1]; some tutorials call it Studio [S19].
- Weak on forward drone moves and on reflections in water [S19]. If a video is presented as a factual record of a place, say the sky was changed `[J]`.

### 3.5 Text behind subject
1. Trim first. V1 shot, V2 **Text+**, V3 = Option-drag copy of V1 (same start frame) [S17].
2. Color page on V3: Magic Mask > track > Add Alpha Output > connect key output [S17].
3. Large, broad letters; subject covers 15-35% of the word; still readable `[J]`.

| Failure | Fix [S17] |
|---|---|
| Text vanishes | V3 has no Alpha Output |
| Double outline | V1/V3 offset; redo the copy |
| Person looks pasted on | Give V1 and V3 the same grade |
| Flickering hair | Better, retrack, then Consistency |

**Free:** tracked Curve window instead of Magic Mask; or no mask, title Composite Mode **Darken** (dark subject, bright sky) / **Lighten** [S17].

---

## 4. Match cuts and lining shots up
No dedicated "onion skin" button for the Edit page was found. Two ways:

**Overlay (Edit page)**
1. B on V2 above the last frame of A. Inspector > Composite > **Opacity 50%**, or **Composite Mode: Difference** (perfect overlap goes black) `[K]`.
2. Match with Zoom, Position, Rotation. Aim for the same centre, size and horizon.
3. Restore Opacity 100 / Normal, then move B down to the cut.

**Viewer wipe (Color page):** on A right-click viewer > Grab Still; go to B, select the still, **Image Wipe** (Cmd-W). Modes include **Mix** and **Difference**; Option-W inverts (18.6 manual) [S20].

**Starting values:** scale change under about 120% on HD delivery from 4K; cut on 1 frame, no dissolve `[J]`. Shape, screen direction and brightness matter more than subject `[J]`. Fix: jump felt = match eye position first, then size; mismatched light = match exposure before judging.

---

## 5. Time-lapse and hyperlapse

### 5.1 Stills to clip
1. One folder, one unbroken numbering, one prefix, one format [S21].
2. Media page > Media Storage option menu > **Frame Display Mode > Sequence** > drag into Media Pool as one clip [S21].
3. **Clip Attributes > Video Frame Rate** = timeline rate. 120 photos = 5 s at 24, 4 s at 30 [S21]. Plan 150-300 photos per shot `[J]`.
- Splits into several clips: gap or mixed prefix. Raw stills play slowly: Render in Place `[J]`. From video: Change Clip Speed 800-2000% `[J]`.

### 5.2 Deflicker (Studio [S1])
Color page, **first node** > Resolve FX Revival > **Deflicker** > **Deflicker Settings: Timelapse**, Detail to Restore 0.350, Blend 1.0. Lamps: **Fluorescent**. Fast footage: Advanced Controls, Temporal NR Frames Either Side 3, Mo. Est. Better, Range Small [S22]. Stubborn: apply twice [S22]. It will not fix large exposure steps; split and match those `[J]`.

### 5.3 Stabilisation
Edit page > Inspector > Video > **Stabilization** > choose Mode > **Stabilize** [S23].

| Mode | Use |
|---|---|
| Translation | pan/tilt shake only |
| Similarity | adds rotation and zoom; good first try `[J]` |
| Perspective | strongest, but may bend faces and edges |
| Camera Gyro | only compatible Blackmagic cameras with gyro data |

- **Cropping Ratio** 1.0 = none, lower = stronger and tighter; **Smooth** lower keeps more movement; changing either means clicking Stabilize again. **Strength** 0-1 is live. **Camera Lock** = tripod look [S23].
- Start: walk = Similarity, Crop 0.8, Smooth 0.3, Strength 0.8 `[J]`. Hyperlapse = conform to a clip and Render in Place first, then Translation or Similarity, Smooth 0.6 `[J]`.
- **Hyperlapse on one landmark:** Fusion **Tracker** > track a building detail > **Match Move**, BG Only, reference Start [S23].
- **Jelly look:** simpler mode, lower Strength. **Too tight:** raise Cropping Ratio. **Render still shaky:** Deliver > "Disable sizing and blanking output" off [S23]. Stabilise before speed changes `[J]`.

---

## 6. Beats and music (Studio detection)
1. Edit/Cut page: right-click the **music clip** > **Detect Music Beats** (20 New Features Guide) [S24]. Blackmagic's 21 Studio list and one tutorial say **Show Music Beats** [S1][S25]; it is the same feature.
2. Beat lines appear on the clip. **N** = snapping. Trim cuts to them.
- Made for beat-driven 4/4 or 3/4 music [S24]; loose or ambient music needs hand marking. It does not choose shots [S26].
- **Beat lines are not timeline markers.** No source showed a one-click conversion; treat as unverified.
- **By hand (Free):** play, tap **M**. Clip selected = clip marker; nothing selected = timeline marker [S26].
- **Music Editor (Studio)** changes song *length*, not cuts: Inspector > Audio > Music Editor > **Target Length** > Adjust, or **Live Trim**; four versions offered [S24]. 21.1 improved its choices [S13]. Use first, detect beats after `[J]`.
- Frames per beat = fps × 60 ÷ BPM. 120 BPM: 12 frames at 24, 12.5 at 25, 15 at 30. Rounding is per beat from the start; do not add up rounded steps.
- Cut on 2nd or 4th beat for places, every beat for bursts, and break the pattern every 8 beats `[J]`.

---

## 7. Freeze, flash, photo cut-out, bursts

### 7.1 Freeze + shutter
1. Playhead on the frame > Cmd-R > Clip Speed pop-up > **Freeze Frame**; drag the second point for length [S27]. Or split and **Shift-R**, which freezes the whole selected piece [S27].
2. Flash: white **Solid Color** above, 2-4 frames, Opacity 100 > 0; or **Brightness Flash** transition [S12] `[J]`.
3. Shutter sound on the first frozen frame. Hold 12-24 frames `[J]`.
4. **Cut-out:** split so the freeze is its own clip; copy to V3; Magic Mask + Alpha Output on V3. On V1 blur/desaturate. V3: Zoom 1.0 > 1.08, Rotation 2-3° `[J]`.
5. **White sticker outline:** Fusion page, MediaIn > Magic Mask; use a grown copy of the mask on a white Background, merged under the person `[K]`.
6. **Print frame:** white Solid Color slightly larger than the photo behind it, or Video Collage margins.
- Soft freeze: pick a sharper neighbour frame. 21's Motion Deblur is for clips (section 11), so export the still from a deblurred render `[J]`.
- **Shaky freeze edges:** freeze first, mask second; one still needs no tracking.

### 7.2 Photo and frame bursts (1-3 frame cuts)
1. DaVinci Resolve > **Preferences > User > Editing > Standard still duration**; enter **frames** (default 5 s). Only affects newly added stills [S28].
2. Set 2-3 frames, select 8-15 photos in order, drag to timeline. Reset the preference after.
3. Keep subject size and centre alike; end on a hero shot held 1-2 s `[J]`.
4. One frame is barely readable: 2-3 frames at 24/25, 3-4 at 60 `[J]`.
- **Safety:** flicker can trigger seizures. The usual web rule is no more than three flashes in any second. Avoid alternating black/white or saturated red; use similar-brightness images. (General accessibility guidance, not looked up here.)

---

## 8. 3D photo moves and maps

### 8.1 Layered photo (cleanest)
1. Split photo into subject, midground, background; fill the hole behind the subject in a photo editor.
2. Fusion: each layer > **Image Plane 3D** (green MaterialInput) > **Merge 3D**; add **Camera 3D** > **Renderer 3D** > MediaOut. Node inputs per 18 manual [S29]; the chain is `[K]`.
3. Transform tab: background Z -2, mid -1, subject 0; scale far layers up to fill. Camera X ±0.1 and Z push 5-10% over 3-5 s `[J]`.

### 8.2 Depth-map photo (fast)
Photo > **Depth Map** node (Studio [S1]; Blackmagic says up to 6x faster in 21 [S4]). Photo to **Image Plane 3D**, **Subdivision Level** raised to 200+ `[J]`; then **Displace 3D**: SceneInput = plane, green Input = depth image; use Channel, **Scale**, **Bias** [S29]. Camera 3D and Renderer 3D as above. Scale 0.05-0.2; tiny camera moves `[J]`.
- **Stretched edges:** lower Scale, blur the map slightly, move camera less. **Inside-out:** invert the map. No written, sourced full recipe was found; this is assembled from node documentation.

### 8.3 Plain option
Inspector > **Dynamic Zoom**, or Zoom 1.00 > 1.08 with Ease In and Out. Fine for most photos `[J]`.

### 8.4 Travel map route
1. Map still at 2x timeline size on the timeline > Fusion page (18.5 tutorial) [S30].
2. MediaIn > **Paint** > **Polyline Stroke** > click the route; drag for curves. Brush Controls: colour, size; **Spacing 2** = dotted [S30].
3. **Write On** (the source transcript mis-hears "Ride On"): End = 0 at first frame, 1 at last [S30]. Ease; 1.5-3 s per leg `[J]`.
4. Leading dot/plane: second stroke with Start following just behind End, Brush = Image/clip [S30].
5. Zoom with a Transform **after** Paint so line and map move together `[J]`.
- **Fixes:** strokes shift = Transform placed before Paint. Whole line shows = Write On not keyed. Edits hard = one stroke per leg.
- **Copyright:** check the map's licence and keep the required credit, e.g. "© OpenStreetMap contributors". Google Maps/Earth have their own rules. (Not checked here.)

---

## 9. Film look, light, layout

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

## 10. Mixed cameras in one timeline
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

## 11. AI tools for travel clips (all Studio [S1])

**IntelliSearch.** DaVinci Resolve > **Extras Download Manager** > Faster/Better model. Media Pool > **AI Clip Analysis** > Analyze for IntelliSearch (optional Identify Faces). Magnifier > Visual / Transcript / Metadata; All or Selected Bins; Full Clips or Segments; **Add as SmartBin** [S39]. Plain searches: "beach sunset", "train window", "street food" `[J]`. Check results; it may miss or mislabel. Face search on strangers: leave off unless needed `[J]`.

**AI Motion Deblur.** Extras model > Media Pool right-click > **AI Tools > Remove Motion Blur** > Mode **Standard**/Extreme, In/Out only, source resolution > **Render**. Makes a new clip; up to 60 s per second of footage. Good: slow pans, mild shake, subject central, higher fps. Bad: fast movement across the frame [S39]. Use before Speed Warp or a freeze `[J]`.

**UltraSharpen.** Resolve FX, one control: **Sharpen Amount**; for slightly soft or low-resolution clips [S39]. Start low, view at 100%, before grain `[J]`. It cannot rescue missed focus.

**CineFocus.** Resolve FX on a Color node; click the viewer to focus. Tabs Depth / Focus / Aperture / Result; Focus Distance is keyframeable; **Track Focus to Point**; Bokeh Quality [S39]. Mild aperture; check hair, leaves, glass `[J]`. Rack focus 12-20 frames `[J]`.

Needs 16 GB memory on Apple Silicon for advanced AI tools; macOS 15+ [S4].

---

## 12. Sound

**Order:** clean > level > ambience > effects > music > duck.

- **Wind.** Fairlight EQ high-pass, raised until rumble drops but voice keeps body; or **Dialogue Processor > De-Rumble** (40-235 Hz) [S40]. Start 80-100 Hz speech, 150+ ambience `[J]`. Gusts: **Voice Isolation** (Studio), 70-80; lower if words break [S40][S41]. Words fully covered cannot be recovered [S40]. Voice Isolation strips ambience, so put clean ambience back underneath `[J]`.
- **Noise order:** noise reduction first in the chain [S41].
- **Ambience bed.** One 10-30 s recording per place, own track, fades 12+ frames; start it 6-12 frames before the picture cut (J-cut) `[J]`. About -30 to -24 dBFS under music, up to -18 alone `[J]`.
- **Whoosh:** loudest point on the cut, not its start; 8-15 frames, about -18 to -12 dBFS `[J]`. **Riser:** ends on the drop; 1-2 beats of silence before is stronger than more volume `[J]`. Home-made: filtered noise with a volume swell, or reversed cymbal `[J]`.
- **Ducker (Free).** Mixer > music track > Track FX > **Ducker** > **Source** = voice track. Duck Level default 2.7 dB, suggested 2-5 [S42]; travel voiceover often wants 6-10 `[J]`. Lookahead 15 ms, Rise 10, Hold 150, Recovery 750 are the manual's *screenshot* values, not advice [S42]. Pumping: more Hold/Recovery. First word lost: more Lookahead [S42].
- Older route: compressor side-chain, Send on voice, Listen on music [S43].

---

## Sources (version covered)
- S1 Blackmagic, Studio 21 Features list (21): https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf
- S2 TryUncle, speed ramp (21.0.2): https://tryuncle.com/learn/davinci-resolve/how-to-speed-ramp-in-davinci-resolve
- S3 DaVinci Resolve Club, clip speed (cites 21.1 manual): https://davinciresolveclub.com/change-clip-speed-davinci-resolve/
- S4 Blackmagic, About Resolve Studio 21 (21.0): https://www.blackmagicdesign.com/support/content/readme/2cda7ec076ea4b25aaa007fc68a5cbfc
- S5 RedShark, 21.0.3 notes: https://www.redsharknews.com/davinci-resolve-21.0.3-whats-new
- S6 note.com editor blog, retime ease (21.0.3): https://note.com/videolife/n/n7489cfc98815?hl=en
- S7 Exlima, Legacy Speed Mode (iPad, 21.0.3): https://exlima.net/davinci-resolve-ipad-update-legacy-speed-mode-retime-curve-explained/
- S8 DRC, frame rate (21.x; page version not stated): https://davinciresolveclub.com/davinci-resolve-frame-rate/
- S9 DRC, Speed Warp (21.1): https://davinciresolveclub.com/davinci-resolve-speed-warp/
- S10 Official manual mirror, Retime and Scaling / Lens Correction (18.6): https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part1257.htm (curves: part1274.htm)
- S11 DRC, motion blur (version not stated): https://davinciresolveclub.com/davinci-resolve-motion-blur/
- S12 DRC, transitions (version not stated): https://davinciresolveclub.com/davinci-resolve-transitions/
- S13 Blackmagic, About Resolve Studio 21.1: https://www.blackmagicdesign.com/us/support/content/readme/baf7c071c0524fbf8ccc961925c9f443
- S14 Cutsio, zoom transition (version not stated): https://cutsio.com/blog/zoom-transition-tutorial-in-davinci-resolve-smooth-zoom-blur-transition
- S15 Mimi and Mason, mask transition, caption text seen in search result only (version and app not stated): https://www.tiktok.com/@_mimiandmason/video/7299849375713414405
- S16 bysumex, Fusion mask transition (version not stated): https://medium.com/@bysumex/tutorials-how-to-make-a-mask-transition-in-davini-resolve-with-fusion-1a44e0bdf34e
- S17 DRC, text behind person (21.1): https://davinciresolveclub.com/davinci-resolve-text-behind-person/
- S18, S24 Blackmagic, 20 New Features Guide (20.0): https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf
- S19 DRC, replace sky (21.1): https://davinciresolveclub.com/replace-sky-davinci-resolve/
- S20 Official manual mirror, wipes (18.6): https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part2642.htm
- S21 DRC, image sequence (version not stated): https://davinciresolveclub.com/import-image-sequence-davinci-resolve/
- S22 TourBox, flicker (version not stated): https://www.tourboxtech.com/en/news/how-to-remove-flicker-in-davinci-resolve.html
- S23 DRC, stabilise (version not stated): https://davinciresolveclub.com/davinci-resolve-stabilize-video/
- S25 JayAreTV, Beat Detector (version not stated; updated March 2026): https://jayaretv.com/edit/davinci-resolve-ai-beat-detector-explained/
- S26 DRC, beat detection (21.1): https://davinciresolveclub.com/davinci-resolve-beat-detection/
- S27 DRC, freeze frame (21.1): https://davinciresolveclub.com/freeze-frame-davinci-resolve/
- S28 davinciresolve21.com, still duration (21.1; not a Blackmagic site): https://davinciresolve21.com/blog/davinci-resolve-photo-album-change-photo-duration
- S29 Official manual extract, Fusion 3D nodes (18): https://ltbits.github.io/davinci-resolve-manuals/DR18/DR18-RM09-FusionPageEffects.pdf
- S30 Transcript notes of Joris Hermans map tutorial (18.5): https://readray.ai/en/notes/map-animation-20260119/davinci-resolve-animated-travel-map
- S31 DRC, Film Look Creator (21.1): https://davinciresolveclub.com/davinci-resolve-film-look-creator/
- S32 RedShark, 21.1.1 notes: https://www.redsharknews.com/davinci-resolve-21-1-1-whats-new
- S33 DRC, light leaks (version not stated): https://davinciresolveclub.com/davinci-resolve-light-leaks/
- S34 DRC, aspect ratio (21): https://davinciresolveclub.com/change-aspect-ratio-davinci-resolve/
- S35 DRC, split screen (21.1): https://davinciresolveclub.com/davinci-resolve-split-screen/
- S36 Larry Jordan, Smart Reframe (19): https://larryjordan.com/articles/convert-horizontal-video-to-vertical-video-in-davinci-resolve-19/
- S37 DRC, iPhone HDR to SDR (version not stated): https://davinciresolveclub.com/iphone-hdr-to-sdr-davinci-resolve/
- S38 Blackmagic forum, DJI Air 3 D-Log M (user posts, pre-21.1): https://forum.blackmagicdesign.com/viewtopic.php?p=1154428
- S39 Blackmagic, 21 New Features Guide (21.0): https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf
- S40 DRC, background noise (version not stated): https://davinciresolveclub.com/remove-background-noise-davinci-resolve/
- S41 DRC, audio effects (version not stated): https://davinciresolveclub.com/davinci-resolve-audio-effects/
- S42 DRC, ducking (21.1): https://davinciresolveclub.com/davinci-resolve-audio-ducking/
- S43 Boris FX, ducking (version not stated): https://borisfx.com/blog/davinci-resolve-audio-ducking-tutorial-in-5-steps/

DRC = davinciresolveclub.com, an independent site. Its pages carry a "Download" button to an unrelated domain (streamly.surf): do not use it. Get Resolve only from Blackmagic or the App Store.
