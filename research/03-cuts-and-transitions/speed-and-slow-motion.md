# Speed, slow motion, freeze and time-lapse

Ramps, in-between frames, freezes, bursts, time-lapse and hyperlapse.

## Principles

### Slow motion, in-between frames, ramps and blur

*From `editing-craft/cuts.md`, section 5. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftcutsmd)*

#### Slow motion
Slowest speed with only real frames = **timeline fps / source fps**. [arithmetic]

| Source | 24 timeline | 25 | 30 |
|---|---|---|---|
| 30 | 80% | 83% | 100% |
| 50 | 48% | 50% | 60% |
| 60 | 40% | 42% | 50% |
| 120 | 20% | 21% | 25% |
| 240 | 10% | 10.4% | 12.5% |

- Below these values, software must repeat, blend or invent frames.
- Nominal rates: treat 29.97 as 30, 59.94 as 60 and so on. A file already saved as slow motion has been conformed, so check its real capture rate first.
- 60 fps at normal speed on a 24 timeline keeps one frame in 2.5, so the cadence is uneven. On 30 it keeps every second frame, evenly. [arithmetic]
- Slowing needs length: 2 s of action at 25% lasts 8 s. Use the peak only. [arithmetic]

#### In-between frames

| Method | What it does | Choose when | Failure |
|---|---|---|---|
| Nearest | Drops or repeats frames | Exact multiples, deliberate stutter | Judder |
| Frame blend | Dissolves neighbours | Optical flow tears | Ghosting, softness |
| Optical flow | Estimates motion, makes new frames | Simple motion in one direction | Artefacts with crossing motion or unpredictable camera movement |
| Speed Warp / machine learning | Neural version | Hero shot, time to render | Fewer artefacts, still depends on the shot |

[verified: https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part164.htm , https://support.apple.com/guide/final-cut-pro/ver40b00150/mac]

Inspect hands, legs, wheels, water, hair, fences, text and frame edges one frame at a time. Aim no lower than half the real-frame limit unless the test is clean. Never use invented frames as factual evidence. [judgement]

#### Speed ramps
- Place the change on an event (jump, turn, reveal). Ease it; a hard step is a separate, deliberate style. [judgement]
- Start with 6-15 frames of easing for action and 15-30 for scenery. [judgement]
- Fast parts need continuous movement; slow parts need high source fps. [judgement]
- Decide sound separately: natural sound out before the ramp, a designed rise, then real impact sound at normal speed. Do not ramp speech. [judgement]

#### Shutter and blur
- A 180-degree shutter is 1/(2 x capture fps): 1/48 at 24, 1/120 at 60. It is a convention, not a requirement. [arithmetic + judgement]
- Dropping frames for an N-times speed-up divides the effective shutter angle by N, so 4x speed from 180 degrees behaves like 45 and looks choppy. Add motion blur or blend frames. [arithmetic]
- Added blur cannot remove blur already recorded. A stabilised night shot still pulses with blur after the shake is gone. [judgement]

### Panning and shutter (RED)

*From `editing-craft/fact-check.md`. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftfact-checkmd)*

- Starting guide for 24 fps: a full image width should take about **7 seconds**. A 3-second example shows visible judder. High contrast makes it worse [opened, R].
- Swish pans are exempt, and brief fast pans following a subject can work. RED calls it a rough guide and says the eye decides.
- A 180-degree shutter is the usual base; wider looks smoother and smeared, narrower crisper and choppier.
- **Use when selecting:** if a scenic pan crosses the frame in under about 4 seconds, inspect it at full size. Cut around it, use it as a deliberate whip, or deliver at 50/60 fps if the source supports it. The 4 s trigger is [judgement].

## In Resolve

### Speed

*From `travel-styles/resolve.md`, section 1. [Sources and marks](../13-evidence/sources-and-labels.md#travel-stylesresolvemd)*

#### 1.1 Speed ramp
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

#### 1.2 Slow motion: true frames first, invented frames second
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

#### 1.3 Added motion blur after speeding up
**Studio:** Color page > **Motion Effects > Motion Blur**: Motion Est. Type (Better/Faster), Motion Range, amount 0-100; or Resolve FX Motion Blur [S11]. Start 20-35 `[J]`.
**Free:** Fusion MediaIn > **Optical Flow** > **Vector Motion Blur** (vectors to the green input) > MediaOut; adjust Scale [S11]. Keep cuts out of the analysed range; recalculate after retiming [S11].

---

### Speed and retime

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 4.6. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

**Retime** means changing playback speed.

- **Whole clip:** right-click > **Change Clip Speed**. 50% is half speed. Tick **Ripple Sequence** if later clips should move.
- **Speed ramp** (speed changes within one shot): Cmd-R > playhead at the start > speed menu > **Add Speed Point** > add another at the end > drag the **top** handle for speed, the **bottom** handle for position.
- **Smooth it:** open the retime curve and ease the points. In 21, retime uses the same easing tools as other keyframes.
- **Freeze:** Shift-R turns the **whole clip** into the frame under the playhead. To freeze only one moment, split the clip first, or use Freeze Frame in the Cmd-R speed menu.

| Process | Result |
|---|---|
| Nearest | Repeats or drops frames; can stutter |
| Frame Blend | Mixes neighbours; soft |
| Optical Flow | Invents frames from movement; may smear |
| Speed Warp (Studio) | AI version; slow, often cleanest |

**Common mistake:** 25% slow motion from 30 fps footage. There are not enough real frames. `cuts.md` has the limits table.

### Freeze, flash, photo cut-out, bursts

*From `travel-styles/resolve.md`, section 7. [Sources and marks](../13-evidence/sources-and-labels.md#travel-stylesresolvemd)*

#### 7.1 Freeze + shutter
1. Playhead on the frame > Cmd-R > Clip Speed pop-up > **Freeze Frame**; drag the second point for length [S27]. Or split and **Shift-R**, which freezes the whole selected piece [S27].
2. Flash: white **Solid Color** above, 2-4 frames, Opacity 100 > 0; or **Brightness Flash** transition [S12] `[J]`.
3. Shutter sound on the first frozen frame. Hold 12-24 frames `[J]`.
4. **Cut-out:** split so the freeze is its own clip; copy to V3; Magic Mask + Alpha Output on V3. On V1 blur/desaturate. V3: Zoom 1.0 > 1.08, Rotation 2-3° `[J]`.
5. **White sticker outline:** Fusion page, MediaIn > Magic Mask; use a grown copy of the mask on a white Background, merged under the person `[K]`.
6. **Print frame:** white Solid Color slightly larger than the photo behind it, or Video Collage margins.
- Soft freeze: pick a sharper neighbour frame. 21's Motion Deblur is for clips (section 11), so export the still from a deblurred render `[J]`.
- **Shaky freeze edges:** freeze first, mask second; one still needs no tracking.

#### 7.2 Photo and frame bursts (1-3 frame cuts)
1. DaVinci Resolve > **Preferences > User > Editing > Standard still duration**; enter **frames** (default 5 s). Only affects newly added stills [S28].
2. Set 2-3 frames, select 8-15 photos in order, drag to timeline. Reset the preference after.
3. Keep subject size and centre alike; end on a hero shot held 1-2 s `[J]`.
4. One frame is barely readable: 2-3 frames at 24/25, 3-4 at 60 `[J]`.
- **Safety:** flicker can trigger seizures. The usual web rule is no more than three flashes in any second. Avoid alternating black/white or saturated red; use similar-brightness images. (General accessibility guidance, not looked up here.)

---

### Time-lapse and hyperlapse

*From `travel-styles/resolve.md`, section 5. [Sources and marks](../13-evidence/sources-and-labels.md#travel-stylesresolvemd)*

#### 5.1 Stills to clip
1. One folder, one unbroken numbering, one prefix, one format [S21].
2. Media page > Media Storage option menu > **Frame Display Mode > Sequence** > drag into Media Pool as one clip [S21].
3. **Clip Attributes > Video Frame Rate** = timeline rate. 120 photos = 5 s at 24, 4 s at 30 [S21]. Plan 150-300 photos per shot `[J]`.
- Splits into several clips: gap or mixed prefix. Raw stills play slowly: Render in Place `[J]`. From video: Change Clip Speed 800-2000% `[J]`.

#### 5.2 Deflicker (Studio [S1])
Color page, **first node** > Resolve FX Revival > **Deflicker** > **Deflicker Settings: Timelapse**, Detail to Restore 0.350, Blend 1.0. Lamps: **Fluorescent**. Fast footage: Advanced Controls, Temporal NR Frames Either Side 3, Mo. Est. Better, Range Small [S22]. Stubborn: apply twice [S22]. It will not fix large exposure steps; split and match those `[J]`.

#### 5.3 Stabilisation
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

### Effects, speed and movement

*From `editing-craft/resolve.md`. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftresolvemd)*

| Tool | Steps and limits |
|---|---|
| Adjustment clip | Effects > Toolbox > Effects > Adjustment Clip, above the shots. It changes everything below. Drag to the Media Pool to reuse |
| Constant speed | Right-click > **Change Clip Speed**; turn Ripple Sequence on to move later clips |
| Ramp | Cmd-R → playhead at start → speed menu > Add Speed Point → repeat at end → drag the **top** handle to set speed, **bottom** handle to move where it happens → open Retime Speed curve → smooth points |
| Ramp warning | It can change clip length. Sound is muted on variable speed, so lay music or ambience separately |
| Freeze | Shift-R on the frame |
| Nearest / Frame Blend / Optical Flow | Repeats frames / blends frames / invents frames. Speed Warp (Studio) is the slowest and often best; check crossing limbs, water and railings |
| Dynamic Zoom | Off by default. Inspector on → viewer overlay > Dynamic Zoom → set start and end boxes → Swap to reverse → Ease In and Out |
| Stabilization | Inspector: Perspective, Similarity or Translation; adjust Cropping Ratio, Smooth, Strength; press Stabilize again after changes. Camera Lock only for tripod-like shots |
| Keyframes | Inspector diamond; Cmd-[ adds, Option-] deletes, Shift-; and Shift-' move between. Shape them in the Keyframes/Curves area |

Resolve 21 adds multi-clip keyframing, easing on retime curves, Step, Loop, Ping Pong and Reverse behaviours [verified: MAN, 21 guide].
