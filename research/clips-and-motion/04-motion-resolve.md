# 04 Text animation and motion graphics: craft + DaVinci Resolve Studio 21 / Fusion

Researched 2026-12-22. **Status: PARTIAL.** 15 sources opened, target was 20+. The shared page-fetch budget ran out part-way, so sections 1b, 2, 5, 6 and 7 rest mostly on unverified craft knowledge. Section 8 lists what to fetch next.

**How to read the labels**
- `[primary]` / `[secondary]` / `[opinion]` + URL key (S1–S15, list at end) = taken from a page that was opened. Pages were read through an extraction tool, so re-check exact wording before quoting.
- `[calc]` = computed here from a sourced or stated curve.
- `[U]` = **unverified**: the agent's own working knowledge, no source opened. Treat as a starting value and test it in Resolve. Do not present it as a sourced fact.
- Everything in a table column headed `[U]` is unverified.

---

## 0. Decisions first
1. Build each look once as a Fusion title with exposed controls, then place it by script with `InsertFusionTitleIntoTimeline(name)`. That call exists in the official API [primary] S4. Changing the text and values afterwards means getting the item's comp (`GetFusionCompByIndex`/`GetFusionCompByName`, S4) and calling `SetInput` on its tools (S5).
2. For a whole hand-built comp, use `TimelineItem.ImportFusionComp(path)` [primary] S4. This is safer than creating every node by script.
3. Animate by script by assigning `BezierSpline()` to a number input, then setting values at frames. Points (positions) need `Path` instead [primary] S5.
4. Timeline-item `SetProperty` gives zoom, pan, rotation, crop, opacity etc. (S4). The API text read shows **no call for putting keyframes on those properties**; do animated moves in Fusion. (Text was read to 100,000 of 114,485 characters, so this absence is not proven.)
5. Resolve must be 21.1 Studio for the built-in MCP server [secondary] S10. External scripting needs Studio [secondary] S10.
6. Starting motion values: enter 6–10 frames at 30 fps with a decelerate curve, leave in about 85% of that time with an accelerate curve. Basis: Google's 225 ms in / 195 ms out [primary] S7, stretched for video [U].

---

## 1. Principles with numbers

### 1a. Sourced numbers (interface guidance, not video guidance)
Google's figures are for app screens that people see repeatedly. No opened source gives equivalent figures for video titles. Use them for *shape* and *relative* timing.

| Item | Value | Source |
|---|---|---|
| Standard (starts and ends on screen) | `cubic-bezier(.4,0,.2,1)` | [primary] S7 |
| Decelerate (enter) | `cubic-bezier(0,0,.2,1)` | [primary] S7 |
| Accelerate (exit) | `cubic-bezier(.4,0,1,1)` | [primary] S7 |
| Sharp | `cubic-bezier(.4,0,.6,1)` | [primary] S7 |
| Newer "emphasized" enter | `cubic-bezier(.05,.7,.1,1)` | [primary] S6 |
| Newer "emphasized" exit | `cubic-bezier(.3,0,.8,.15)` | [primary] S6 |
| Newer standard | `cubic-bezier(.2,0,0,1)` | [primary] S6 |
| Enter / exit duration (mobile) | 225 ms / 195 ms | [primary] S7 |
| Full-screen move | up to 375 ms; over 400 ms may feel slow | [primary] S7 |
| Duration scale | 50–1000 ms (short 50–200, medium 250–400, long 450–600, extra long 700–1000) | [primary] S6 |
| Spring, spatial (position/size) | damping 0.9; stiffness 1400 fast, 700 default, 300 slow | [primary] S6 |
| Spring, effects (colour/opacity) | damping 1.0; stiffness 3800 / 1600 / 800 | [primary] S6 |
| Bigger area or longer travel | longer duration | [primary] S6, S7 |

S7 is Material 1 and is no longer maintained; it points to Material 3. The two versions differ in curves: S6 is the newer.

**Milliseconds to frames** [calc] (`frames = ms × fps / 1000`)

| ms | 24 fps | 30 fps | 60 fps |
|---|---|---|---|
| 100 | 2.4 | 3 | 6 |
| 195 | 4.7 | 5.9 | 11.7 |
| 225 | 5.4 | 6.8 | 13.5 |
| 300 | 7.2 | 9 | 18 |
| 375 | 9 | 11.3 | 22.5 |
| 400 | 9.6 | 12 | 24 |
| 500 | 12 | 15 | 30 |

**Progress (%) at each eighth of the move** [calc]. Type these in as keyframes when a curve cannot be entered directly; over 8 frames they are the per-frame values.

| Curve | 0 | 1/8 | 2/8 | 3/8 | 4/8 | 5/8 | 6/8 | 7/8 | 1 |
|---|---|---|---|---|---|---|---|---|---|
| Decelerate `.0,0,.2,1` | 0 | 36 | 58 | 73 | 84 | 91 | 96 | 99 | 100 |
| Emphasized enter `.05,.7,.1,1` | 0 | 68 | 83 | 91 | 95 | 98 | 99 | 100 | 100 |
| Standard `.4,0,.2,1` | 0 | 4 | 24 | 56 | 78 | 89 | 96 | 99 | 100 |
| Accelerate `.4,0,1,1` | 0 | 3 | 10 | 20 | 32 | 47 | 63 | 81 | 100 |
| Emphasized exit `.3,0,.8,.15` | 0 | 1 | 4 | 8 | 15 | 26 | 41 | 63 | 100 |
| "Back-out" pop `.34,1.56,.64,1` (convention [U]) | 0 | 49 | 82 | 101 | 109 | 109 | 106 | 102 | 100 |

Note: with the emphasized enter, about two thirds of the travel happens in the first eighth. Over 8 frames that is one big jump, so add motion blur or use the plain decelerate curve.

**Overshoot from spring damping** [calc], first peak = `exp(-πζ/√(1-ζ²))`: ζ 0.9 → 0.15%; 0.8 → 1.5%; 0.7 → 4.6%; 0.6 → 9.5%; 0.5 → 16%; 0.4 → 25%. So Google's spatial setting (0.9) has practically no visible bounce; a social-video "pop" needs about 0.6–0.7.

### 1b. Conventions [U] — no source opened
| Principle | Starting value |
|---|---|
| Pop / small element in | 5–8 f @30 (4–6 @24, 10–16 @60) |
| Title in | 10–18 f @30 |
| Overshoot | 4–10% scale; under 3% for calm or premium looks |
| Stagger, letters | 1–2 f; words 2–4 f; list rows 3–6 f; keep the total under ~20 f |
| Anticipation | 2–4 f opposite, 3–8% of the travel; skip on fast captions |
| Follow-through | secondary part lands 2–4 f after the main part |
| Motion blur | shutter 180° = blur over half the frame interval; at 24 fps that equals 1/48 s |
| On twos | each drawing held 2 frames at 24 fps = 12 poses/s; hold camera moves on ones or they judder |
| Parallax | far 0.2–0.4×, mid 1×, near 1.5–2× of base travel |
| Hold time | read the text aloud at normal speed twice; floor ~1 s |
| Hierarchy | one element moving strongly at a time; the most important lands last or alone |
| Continuity | next scene continues the exit direction, speed or shape of the last |

Accessibility: WCAG has a three-flash criterion (2.3.1) and one on interaction-triggered motion (2.3.3) — titles seen in search results, **pages not opened (snippet only)**. Practical rule [U]: never flash more than three times a second over a large area.

---

## 2. Technique catalogue
All values are for 30 fps and are **[U] conventions**. The "Says / use on" and "Mistake" columns are craft judgement [U]. Build paths are in section 3 under the same number.

| # | Technique | Says / use on | Key values | Common mistake |
|---|---|---|---|---|
| 1 | Pop | energy, emphasis; talking-head clips | scale 80→106→100, 6–8 f | starting at 0%, big bounce on every word |
| 2 | Blur-in | calm, premium; quotes, travel openers | blur 12→0 px, opacity 0→100, 10–14 f | blur outlasts the fade, reads as focus error |
| 3 | Typewriter | process, message, data | 1–2 f per letter, hard on/off | long sentences; easing the typing |
| 4 | Per-letter stagger | playful or cinematic title | 8–12 f each, 1–2 f delay | using it on body text |
| 5 | Mask / line reveal | clean, editorial | rise 100% of line height, 10–14 f, decelerate | mask clips descenders (g, y) or tall vowel signs |
| 6 | Tracking in | cinematic, slow | small change over 60–120 f, near linear | visible stepping; breaks joined scripts |
| 7 | Scale-through / zoom-through | change of topic | 8–12 f, accelerate then decelerate, strong blur | centre does not match across the cut |
| 8 | Whip push | speed, new place | 6–10 f, cut at peak speed | directions disagree across the cut |
| 9 | Match move | text belongs to the scene | full shot | drift or no light/blur match |
| 10 | Text behind subject | depth, hero word | hold ≥1 s | word unreadable; mask edge flickers |
| 11 | Planar / camera-tracked text | place names on walls, ground | full shot | tracking on a moving or blank surface |
| 12 | Strike-through | "not this, that" | line 5–8 f, replacement 3 f later | strike before the viewer has read the word |
| 13 | Scribble / write-on | human, informal | 10–20 f, optionally on twos | perfectly even stroke speed |
| 14 | Highlighter | key phrase in a quote | wipe 8–12 f, multiply under text | covers the text; low contrast |
| 15 | Counter | scale, results | 20–40 f, decelerate, 8–15 f hold | width jitter from non-tabular figures |
| 16 | Pills / list build | steps, features | 4–6 f stagger, timed to speech | all shown at once |
| 17 | Callout line | names a detail | dot 3 f, line 6–10 f, label 6 f | line crosses the face |
| 18 | Map / route line | travel leg | 30–75 f, ease both ends | line faster than the eye; invented route |
| 19 | Chart build | evidence | axes first, bars 12–18 f, 2–3 f stagger | truncated axis, bouncing data |
| 20 | UI / browser mock-up | "here is the page" | window in 10–14 f | fake content presented as real |
| 21 | Cursor zoom | tutorials | zoom to 130–200%, 12–20 f, click at landing | zooming on every click |
| 22 | Paper cut-out, stepped | handmade, story | pose held 2–3 f, ±1–2° jitter | stepping the camera too |
| 23 | Torn paper | history, scrapbook | 8–12 f, soft shadow | same tear twice in a row |
| 24 | 3D text column | big statement | slow turn, 60 f+ | unlit flat 3D |
| 25 | Glitch | tech, error, tension | 3–6 f bursts, 1–2 f offsets | long duration; flashing |
| 26 | Liquid / morph | brand, playful | 12–20 f | muddy middle shapes |
| 27 | Light glow | night, tech | glow 10–20% above text, slow pulse | clips to white after export |
| 28 | Parallax photo / 2.5D | stills with story | 2–6% move over the whole shot | stretched edges behind subject |
| 29 | Logo reveal | sign-off | 20–45 f, hold ≥1 s | longer than its value |
| 30 | Lower third | who / where | in 10–14, hold 3–5 s, out 8–10 | sits under app buttons in vertical video |
| 31 | Progress bar | retention, steps | linear over clip | eased, so it lies about time |

**Match to footage** [U]: talking-head clip → 1, 3, 12, 14, 16, 30. Travel → 2, 5, 6, 10, 11, 18, 28. Explainer → 15, 17, 19, 20, 21, 31. Story/history → 13, 22, 23. Pick one entrance family and one accent per video.

**Malayalam and other joined scripts** [U]: avoid per-letter stagger and tracking changes, because vowel signs and conjuncts can separate. Animate by word or line. Text+ has a transform level of Characters, Words or Lines [primary] S14. Test the font first.

---

## 3. Build paths in Resolve

### 3a. Confirmed building blocks
- **Text+**: tabs Text, Layout, Transform, Shading. Has Size, Tracking, Line Spacing and a **Write On** range; layout types Point, Frame, Circle, **Path** with *Position on Path*; transform level Characters / Words / Lines; up to 8 shading elements with fill, outline, border, softness and glow. Manual kerning can be animated. [primary] S14 (v18.6 manual, third-party mirror)
- **Follower** modifier: animate values in its *Modifiers* tab (nothing changes until a keyframe exists); *Timing* tab has Range and Order (left to right, right to left, inside out, outside in, and others); spaces count as characters. [primary] S13 (v18.6 mirror). The exact delay controls are on the next page, not opened.
- **Anim Curves** modifier: Source set to *Duration* makes an animation stretch when the title's length changes on the Edit page; has Easing including Bounce Out, Scale, Time Scale; works with a Path's *Displacement*. [primary] S15 (v18.6 mirror)
- **BezierSpline** modifier: added by keyframing a number or right-click; shaped in the Spline Editor. [primary] S15

### 3b. Path per technique
Node and modifier names not listed in 3a or 4 are **[U]**: common Fusion names from working knowledge. Confirm in the Effects library before writing them into a script. "Script" key: **A** = Text+/Merge/Transform and keyframes, reachable with `AddTool`, `SetInput`, `BezierSpline` (method [primary] S5; each tool's ID [U]). **B** = load a saved title or `.comp` ([primary] S4), then change inputs. **C** = needs a person or an analysis step in the interface; no API call for it was seen in S4.

| # | Build [U unless in 3a] | Script |
|---|---|---|
| 1 Pop | Text+ → Transform *Size* spline 0.8/1.06/1.0; or Anim Curves on Size | A |
| 2 Blur-in | Text+ → Blur, Merge *Blend* spline; per letter: Follower on softness + opacity | A / B |
| 3 Typewriter | Text+ Write On end 0→1, **linear** | A |
| 4 Stagger | Follower on StyledText; keyframe offset + opacity, set order | B |
| 5 Line reveal | Text+ → Transform (move up) → Merge with a Rectangle mask on the merge, one per line | A |
| 6 Tracking in | Text+ *Tracking* spline | A |
| 7 Zoom-through | Transform *Size* on each clip, motion blur on, cut at peak | A |
| 8 Whip push | Transform *Center* via Path, motion blur, mirrored edges | A |
| 9 Match move | Tracker (point) → position to Merge/Transform | C, then B |
| 10 Text behind | MediaIn ×2: background → Merge ← Text+; second copy masked by Magic Mask merged on top | C, then B |
| 11 Tracked text | Planar Tracker → Planar Transform; or Camera Tracker → Camera3D + Text3D → Merge3D → Renderer3D | C |
| 12 Strike | Rectangle mask on a Background, *Width* spline; or paint/polygon write-on | A |
| 13 Scribble | Polygon mask, border only, *Write On* length spline | B |
| 14 Highlighter | Background + Rectangle mask, multiply merge **below** text | A |
| 15 Counter | Text+ StyledText expression on `time`, e.g. `Text(floor(...))` | A/B |
| 16 List build | one Text+ + rounded Rectangle per row, macro'd; or MultiText | B |
| 17 Callout | ellipse dot, polygon write-on line, Text+ label; one shared start control | B |
| 18 Route | Polygon write-on over a map plate; marker following the same path | B |
| 19 Chart | sRectangle shapes → sMerge → sRender; or rows from CSV in MultiText | B |
| 20 UI mock-up | screenshot + rounded mask + shadow; or Lottie / OGraf file | A / B |
| 21 Cursor zoom | Transform with *Pivot* at the target, Size and Center splines | A |
| 22 Cut-out | mask, shadow, then stepped keys (hold) or an expression rounding `time` | B |
| 23 Torn paper | paper-edge image as luma mask; Displace for edge variation | B |
| 24 3D column | Text3D → Merge3D (+ Camera3D, light) → Renderer3D | A / B |
| 25 Glitch | channel split + small Transform offsets, Displace with noise | B |
| 26 Liquid | blur + threshold on alpha (metaball look); Displace with noise | B |
| 27 Glow | Soft Glow / Glow on text branch only | A |
| 28 2.5D | cut layers on Image Plane 3D cards at different Z + Camera3D; or Displace with a depth map | C, then B |
| 29 Logo | alpha logo, mask reveal, light sweep mask | B |
| 30 Lower third | shape + 2 Text+, Anim Curves with Source Duration, macro | B |
| 31 Progress | Rectangle *Width* expression `time / comp length` | A |

Edit-page alternatives with no Fusion comp: MultiText, animated subtitle templates (below), and the clip Inspector's zoom and position keys.

### 3c. Scripting facts
**Resolve API** (public copy of the official README, dated 24 Jul 2026, v21.0.4) [primary via mirror] S4:
`InsertFusionTitleIntoTimeline(name)`, `InsertTitleIntoTimeline`, `InsertFusionGeneratorIntoTimeline`, `InsertFusionCompositionIntoTimeline()`, `CreateFusionClip([items])`, `AddFusionComp()`, `ImportFusionComp(path)`, `ExportFusionComp(path, index)`, `GetFusionCompByIndex/ByName`, `GetFusionCompNameList`, `LoadFusionCompByName`, `RenameFusionCompByName`, `DeleteFusionCompByName`, `SetFusionOutputCache(value)`, and `Resolve.Fusion()` to reach Fusion scripting.
- `InsertFusionTitle…` takes a name but no track or time in the text read. `AppendToTimeline` clip info does take `trackIndex` and `recordFrame`. Working order [U]: move the playhead with `SetCurrentTimecode`, insert, then check where it landed.
- `KeyframeMode` constants (all / color / sizing) exist but the API text read ties no title-animation function to them.
- Resolve can run with `-nogui` and still accept scripts.
- **21.1** adds 20 calls: transitions, fades, speed changes, multicam, audio normalising, Inspector properties, presets [secondary] S3, S10. Python 2 support was removed [secondary] S10, S12, although the 21.0.4 text still lists it. The 21.1 README itself was **not** read.

**Fusion scripting** (Fusion 8 guide; an old edition, the only one opened) [primary] S5:
```lua
-- method from S5; tool/input names must exist in your comp
local mg = comp:AddTool("Merge", -32768, -32768)  -- auto-places and connects if possible
mg.Blend = BezierSpline({})     -- number inputs
mg.Blend[1] = 0                 -- key at frame 1
mg.Blend[10] = 1
-- also: tool:SetInput("Angle", 20, 5)   -- value, time
-- spline:SetKeyFrames({[0]={0, RH={3,0}}, [10]={1, LH={4,1}}}, true)
```
- Points use `Path`, not BezierSpline. Connect with `input:ConnectTo(output)`. `comp:Paste(settings_table)` pastes nodes from a settings table. `comp:Lock()` / `Unlock()` stops dialogs while building. `comp:GetToolList(selected, type)` finds tools.
- `SetExpression`: **not found in the part of the guide read.** It is widely used as `input:SetExpression("...")` [U]; test in the console.
- Adding a Follower by script: no source opened. Recommended route [U]: save a working Text+ with Follower as a `.setting` or `.comp` and load it.

**Bezier curve → Fusion handles** [U method]: for `cubic-bezier(x1,y1,x2,y2)`, duration D, change V, right handle = (x1·D, y1·V) and left handle = ((1−x2)·D, end value reached at y2·V). S5's sample shows handles as absolute (frame, value) pairs such as `{12.67, 2.0}` with value 2.0 at frame 0; verify whether your version reads them as absolute before relying on it.

**MCP (21.1, Studio only)**: File > Setup AI Assistants; supports Claude, Claude Code and ChatGPT Codex. Reporting says Blackmagic does not document permissions, logging or safeguards for destructive actions [secondary] S10. Whether it can edit Fusion nodes: **no evidence found.** Work on a duplicated timeline.

### 3d. New features by version
| Version | Feature | Source |
|---|---|---|
| 20.0 | **MultiText**: many text layers in one title; Point, Text Box and Circle text; wrap/clip to box | [primary] S2 |
| 20.0 | Animated subtitles, e.g. Word Highlight template on the subtitle track (**Studio**) | [primary] S2 |
| 20.0 | Keyframe Editor and Curve Editor on the Edit page; ease in/out buttons | [primary] S2 |
| 20.0 | Vector Warp / Vector Transform / Vector Denoise (Studio); deep-image tools (Studio) | [primary] S2 |
| 20.0 | Magic Mask v2: click-based, paint touch-up (Studio) | [primary] S2 |
| 20.0 | Default start frame for Fusion comps in Project Settings; affects scripts that assume frame 0 | [primary] S2; script warning [U] |
| 21.0 | Krokodove toolset built in, also as Edit effects | [primary] S1 |
| 21.0 | Improved Macro Editor, publishes to Edit effects | [primary] S1; [secondary] S11 |
| 21.0 | Fusion animation driven by Fairlight audio | [primary] S1 |
| 21.0 | Lottie and OGraf (HTML graphics) support | [primary] S1 |
| 21.0 | Emoji/colour fonts, font browser, spell check; MultiText pivot, align, **CSV import** | [primary] S1 |
| 21.0 | Fusion effects, generators and text keyframable in the Edit Keyframe Editor | [primary] S1 |
| 21.0 | Keyframe loop, ping-pong, reverse, stretch; 4-point bezier retime | [secondary] S11 |
| 21.0 | Multi-Inspector, nudge spline keys, SpeedWarp node | [primary] S1 |
| 21.1 | 25+ more Krokodove shape/3D tools; OpenPBR material; animated OGraf clips with frame/ease/scale controls | [secondary] S9, S10, S12 |
| 21.1 | Macro Editor loads and saves multi-template DRFX bundles, thumbnails, category choice | [secondary] S9, S10 |
| 21.1 | Import external camera tracks; tracker trim and reference frame | [secondary] S9, S10 |
| 21.1 | Fairlight Animator high/low-pass filters; Inspector presets | [secondary] S10 |

S1 was read as a **contents list with page numbers** (Fusion section pp. 108–144), not the full descriptions.
**Conflict:** Krokodove count is "over 70 new graphics" in S1 and S9, but "over 100" motion tools in S8 and S11. Do not quote a number.
Dates: 21.0 final, article 2 June 2026 (S11); 21.1, articles 7–8 Sept 2026 (S10, S12).

---

## 4. Reusable templates
1. Build and test the comp. Name every node plainly. [U]
2. Drive in/out with Anim Curves, Source = Duration. The manual states timing holds when a Title-template macro changes length on the Edit page. [primary] S15
3. Select the nodes (leave out MediaOut) → create macro. [U] In 21.0+ use the Macro Editor with its inspector view and publish to Edit effects. [secondary] S11
4. Expose only: text lines, font, size, main colour, accent colour, position, in speed, out speed, overshoot amount, side (left/right). Hide the rest. [opinion/U]
5. Save as `.setting`; in 21.1 bundle several as `.drfx` from the Macro Editor. [secondary] S9, S10
6. Restart Resolve if the title does not show. [U]

**Mac folders [U]: not confirmed by an opened page.** Expected user location:
`~/Library/Application Support/Blackmagic Design/DaVinci Resolve/Fusion/Templates/Edit/Titles/` with sibling folders `Generators`, `Transitions`, `Effects`; macros in `…/Fusion/Macros/`. Check in Resolve by right-clicking a user template or using the Macro Editor's save path. Do not hard-code before checking.

**Free template packs [U, no licence page opened]:** there is no single rule. For each pack save the licence text, the source link and the date beside the file. Check four things: commercial use, client work, redistribution (usually refused even when use is free), and separately licensed fonts/images inside. No licence stated = do not use. Our own macros avoid the problem.

---

## 5. Sound sync
**No opened source gives a frame offset. All of this is [U] convention.**
- The *loudest point* of the sound, not the file start, goes on the visual event. Find the peak in the waveform and align that.
- Pop / click: peak on the first frame the element is clearly visible (about frame 2–3 of a pop), never earlier than the first visible frame.
- Whoosh: starts with the move, peaks at top speed (the cut in a whip or zoom-through), tail ends as the element settles.
- Impact: on the landing frame, at the overshoot peak for bouncy moves.
- Riser: ends on the cut; leave 1–2 frames of quiet before a hard hit.
- If unsure, late by one frame is less disturbing than early.
- Do not sound every word. One sound per idea; keep it below speech.
- In 21.0+ the reverse also works: animation can be driven by Fairlight audio [primary] S1.

## 6. Efficiency
Confirmed: the API can set a clip's Fusion output cache to auto, on or off, `SetFusionOutputCache` [primary] S4. No opened source gives performance thresholds; the rest is [U]:
- Heavy: Magic Mask, optical-flow tools, 3D renderer with high-quality supersampling, motion blur with many samples, large blurs, particles, oversized stills.
- Work order: finish the cut → cache tracked/masked background → animate text with motion blur off → turn blur on last.
- Scale huge stills to about 1.5× the output before Fusion. Put masks and crops early.
- Pre-render when a shot is approved and still not smooth after caching, when it is reused more than twice, or before the final export if a node has crashed. Use an intermediate with alpha (ProRes 4444) for overlays.
- Try an Edit-page title or MultiText first; a Fusion comp per caption on a long video is the usual cause of slow timelines.
- Python-made overlays suit data-driven batches; Fusion suits looks a person will adjust later.

## 7. Is the motion good? Frame-based check [U / opinion]
Export the move as stills (every frame from 3 before to 10 after) and check:
1. **First visible frame**: is it deliberate, or a stray sliver or full-opacity flash?
2. **Spacing**: gaps between positions shrink on entry and grow on exit. Equal gaps = linear.
3. **Biggest single-frame jump**: over ~15% of frame width with no motion blur will strobe.
4. **Overshoot**: one peak, one settle; back within 0.5% by the planned frame.
5. **Last frame**: truly still; no one-pixel creep or softness on resting text.
6. **Readable frames**: count frames where text is still, sharp and unblocked. Must cover the hold time.
7. **Competition**: only one strong mover in each frame.
8. **Edges**: mask flicker, clipped descenders or vowel signs, transparent borders in moves.
9. **Across the cut**: last frame of A beside first frame of B — same direction, similar speed, focus point near the same place.
10. **Contrast** on the brightest and busiest background frame.
11. **Sound**: peak within ±1 frame of the event.
12. **Phone test**: full speed, small size, once. Can a new viewer repeat the message?
13. **Removal test**: turn the animation off. If nothing is lost, make it simpler.

---

## 8. Gaps and next fetches
Not opened when the fetch budget ran out, in priority order:
1. DaVinci Resolve 20 Fusion Visual Effects book: https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Fusion-Visual-Effects.pdf
2. Template folders, manual pages: https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part1637.htm and `part1638.htm`; Motion Array install help: https://help.motionarray.com/hc/en-us/articles/9332545334941
3. Follower delay controls: https://www.steakunderwater.com/VFXPedia/__man/Fusion18-6/Fusion18_Manual_files/part990.htm ; Anim Curves: `Resolve18-6/…/part2564.htm`, `part2565.htm`; expressions: `part1853.htm`
4. Macro Editor walk-through: https://jayaretv.com/fusion/macro-editor/
5. Full text of the 21.0 guide pp. 108–144, a 21.1 guide (none located), and the 21.1 scripting README installed on the Mac under Help > Documentation > Developer [location U].
6. No page opened for: Disney's principles, Apple motion guidance, School of Motion, named Adobe/Motion Array authors, We Suck Less, W3C, 180° shutter, sound placement, pack licences.

Failed for other reasons: cgchannel.com 21.1 article (site disallows automated reading); manual page part2355 (site error).

**Best way to close most gaps:** check on the user's Mac. The installed README, the Effects library names and the template folder are the authority for their exact version.

## Sources opened (15)
- S1 [primary] Resolve 21 New Features Guide (contents list and part of text): https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf
- S2 [primary] Resolve 20 New Features Guide (to p. 76): https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf
- S3 [secondary] CineD, 21.1 (cut off before Fusion section): https://www.cined.com/davinci-resolve-21-1-released-ai-assistant-integration-via-mcp-individual-hdr-trims-and-python-scripting-moves-to-studio/
- S4 [primary, public copy] Scripting API README 21.0.4 (first 100,000 characters): https://gist.github.com/X-Raym/2f2bf453fc481b9cca624d7ca0e19de8
- S5 [primary, old version] Fusion 8 Scripting Guide (first part): https://documents.blackmagicdesign.com/UserManuals/Fusion8_Scripting_Guide.pdf
- S6 [primary] Material Components Android, Motion: https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md
- S7 [primary, superseded] Material 1 duration and easing: https://m1.material.io/motion/duration-easing.html
- S8 [secondary] CineD, 21.0 final (cut off before Fusion section): https://www.cined.com/davinci-resolve-21-final-release-now-available-new-photo-page-expanded-ai-toolset-krokodove-in-fusion-and-wide-raw-support/
- S9 [secondary] ProVideo Coalition, 21.1: https://www.provideocoalition.com/davinci-resolve-21-1-is-a-huge-update/amp/
- S10 [secondary] Digital Production, 21.1: https://digitalproduction.com/2026/09/08/resolve-21-1-adds-mcp-and-finally-gets-presets/
- S11 [secondary] Newsshooter, 21.0 final: https://www.newsshooter.com/2026/06/02/davinci-resolve-21-final-release/
- S12 [secondary] Newsshooter, 21.1: https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/
- S13 [primary, third-party mirror, v18.6] Fusion manual, Follower: https://www.steakunderwater.com/VFXPedia/__man/Fusion18-6/Fusion18_Manual_files/part989.htm
- S14 [primary, mirror, v18.6] Text+: https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part2352.htm
- S15 [primary, mirror, v18.6] Anim Curves with Path; BezierSpline: https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part2566.htm
