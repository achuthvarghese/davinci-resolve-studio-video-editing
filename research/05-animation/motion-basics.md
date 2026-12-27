# Motion basics

Keyframes, easing, timing and checks for any moving graphic.

## Motion graphics from zero

*From `clips-and-motion/06-animation-styles.md`, section 1. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion06-animation-stylesmd)*

**What it is:** animated graphic design, i.e. text, shapes and graphics moving to carry a message. [secondary] https://www.wyzowl.com/types-of-animation ; https://www.studiobinder.com/blog/types-of-animation-styles/

| Word | Plain meaning | Practical use [craft] |
|---|---|---|
| Keyframe | A marked moment: "be here now". The computer fills the frames between marks. [secondary] https://www.studiobinder.com/blog/types-of-animation-styles/ | Two marks make a move; the curve between them gives character |
| Timing | How many frames an action takes; sets speed, weight and mood (see Disney list) | Heavy = longer. Small = shorter |
| Easing ("slow in, slow out") | More frames near start and end, fewer in the middle (Disney list) | Entering: fast then settle. Leaving: slow then fast. Curves in 04 §1a |
| Anticipation | Small preparation before the action (Disney list) | A tiny backward pull; skip on captions |
| Overshoot | Goes slightly past the mark and settles; related to follow-through | Playful objects only; not serious topics |
| Overlap / stagger | Parts move at different rates (Disney list) | Items start 2-6 frames apart, not all together |
| Hold | Nothing moves, so the viewer can read. A "moving hold" keeps a tiny life | Usually longer than the move |
| Arc | Natural motion curves; machines go straight (Disney list) | Curve the path of thrown or drifting paper |
| Staging | Direct attention to what matters (Disney list) | One strong mover at a time |
| Boil | Outlines change slightly each drawing, so a still picture feels alive | 2-4 alternating drawings |

**Disney's 12 principles:** squash and stretch; anticipation; staging; straight-ahead / pose-to-pose; follow-through and overlap; slow in/slow out; arcs; secondary action; timing; exaggeration; solid drawing; appeal. From Johnston and Thomas, *The Illusion of Life* (1981). [secondary] https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation For text and photos the useful six are staging, timing, slow in/out, anticipation, overlap, arcs [craft].

**Frame rate and "on twos".** On ones = 24 new drawings/s, for fast detailed action; on twos = 12, the common default; on threes = 8, for slower scenes and often anime. They can be mixed. [secondary] https://www.idtech.com/blog/what-does-animating-on-ones-twos-and-threes-mean *Into the Spider-Verse* animation supervisor Josh Beveridge: "we're animating on twos", linked to a crisper pop-art look. [primary quote in press] https://gizmodo.com/how-spider-man-into-the-spider-verses-technical-wizard-1831179866
- 24 fps timeline divides cleanly into 12, 8, 6, 4. A 30 fps timeline divides into 15, 10, 6, 5; 12 or 8 fps there gives uneven holds (arithmetic). Use a 24 fps timeline for stepped work [craft].

**Motion blur.** 180° shutter is the usual cinema setting: about 1/48 s at 24 fps. Smaller angles look stuttered; larger ones smeared. [primary] https://www.reddigitalcinema.com/red-101/shutter-angle-tutorial Real stop motion has no natural blur; Joey Korenman's lesson adds only a very small amount. [primary] https://www.schoolofmotion.com/blog/stop-motion-after-effects So: smooth graphics = 180° blur; stepped paper = none or nearly none [craft].

**Motion comfort.** Movement, size change and parallax can cause dizziness, nausea and headache in people with vestibular disorders. Colour and opacity changes are not counted as motion; the page does not mention blur. Written for web interaction, editor's draft. [primary] https://w3c.github.io/wcag/understanding/animation-from-interactions.html Therefore a fade is the gentlest entrance; avoid constant full-screen zoom and parallax [craft].

---

## Decisions first

*From `clips-and-motion/04-motion-resolve.md`, section 0. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion04-motion-resolvemd)*

1. Build each look once as a Fusion title with exposed controls, then place it by script with `InsertFusionTitleIntoTimeline(name)`. That call exists in the official API [primary] S4. Changing the text and values afterwards means getting the item's comp (`GetFusionCompByIndex`/`GetFusionCompByName`, S4) and calling `SetInput` on its tools (S5).
2. For a whole hand-built comp, use `TimelineItem.ImportFusionComp(path)` [primary] S4. This is safer than creating every node by script.
3. Animate by script by assigning `BezierSpline()` to a number input, then setting values at frames. Points (positions) need `Path` instead [primary] S5.
4. Timeline-item `SetProperty` gives zoom, pan, rotation, crop, opacity etc. (S4). The API text read shows **no call for putting keyframes on those properties**; do animated moves in Fusion. (Text was read to 100,000 of 114,485 characters, so this absence is not proven.)
5. Resolve must be 21.1 Studio for the built-in MCP server [secondary] S10. External scripting needs Studio [secondary] S10.
6. Starting motion values: enter 6–10 frames at 30 fps with a decelerate curve, leave in about 85% of that time with an accelerate curve. Basis: Google's 225 ms in / 195 ms out [primary] S7, stretched for video [U].

---

## Principles with numbers

*From `clips-and-motion/04-motion-resolve.md`, section 1. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion04-motion-resolvemd)*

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

## Motion and animation

*From `realism-words/more-terms.md`, section 5. [Sources and marks](../13-evidence/sources-and-labels.md#realism-wordsmore-termsmd)*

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

## Easing and interpolation in plain words

*From `editing-craft/guide-storyboards-frames-theory.md`, section 3.6. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-storyboards-frames-theorymd)*

**Interpolation** means working out the values between two keyframes. **Easing** describes how the speed changes on the way.

| Type | Everyday picture | Use |
|---|---|---|
| Linear | A lift that starts and stops instantly | Clocks, constant scrolling, looping motion |
| Ease out of the start (slow start) | A train leaving | Something leaving the screen |
| Ease into the end (slow stop) | A car parking | Something arriving, such as titles |
| Both | A person crossing a room | Most camera moves on photos and maps |
| Hold / step | A light switch | Sudden change, stop-motion feel |
| Overshoot | A spring settling | Playful graphics; use sparingly |

[judgement] **Naming trap:** programs disagree about "ease in" and "ease out". Look at the curve. A steep curve means fast, a flat one slow.

Starting times [judgement]: small label 0.2–0.4 s; title 0.4–0.8 s; slow move across a photo 3–6 s. Then test by eye.

---

## Keyframes

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 4.7. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

A **keyframe** is a pin saying "at this moment, this value". Give two pins and Resolve fills in the movement.

1. Playhead at the start. Set Zoom to 1.00. Click the **diamond** beside it; it turns orange.
2. Move 3 seconds later. Set Zoom to 1.10 [start]. A second keyframe appears.
3. Open **Keyframes**. Select both and choose **ease in and out**.

**Easing** makes movement start and stop gently, like a car, rather than like a switch.

New in 21: edit keyframes on several clips together; keyframe Fusion titles and effects directly here; **Step** (jump), **Loop**, **Ping Pong** (back and forth), **Reverse** and a **Shape Box** for stretching a group.

**Common mistake:** changing a value with the playhead in the wrong place, which adds an unwanted third keyframe. Use the small arrows beside the diamond to land exactly on an existing one.

## Keyframes and Spline editor

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 6.10. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

Click the diamond beside a value in the Inspector. Two editors help:

- **Keyframes editor:** when things happen, shown as bars. Drag to re-time.
- **Spline editor:** how they happen, shown as curves. Steep is fast, flat is still.

In Spline: tick the value on the left > select points > **Shift-S** smooth, **Shift-L** straight, **T** for easing numbers, comma and full stop to nudge (21). Both editors can open in their own window in 21.

**Common mistake:** a smoothed curve that swings past the final value. Shorten the handles.

## Modifiers and expressions

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 6.11. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

A **modifier** drives a value automatically. Right-click the value > **Modify With**.

| Modifier | Effect |
|---|---|
| Shake / Perturb | Random movement |
| Anim Curves | Animates across the clip's length and stretches with it |
| Keyframe Stretcher | Keeps start and end animation when a title changes length |
| XY Path | Splits position into separate X and Y |
| Fairlight Animator (21) | Moves with sound level |

An **expression** is a small formula. Double-click a value, or right-click > **Expression**, then type:

- `sin(time/20)/2+.5` pulses smoothly between 0 and 1.
- `Point(Text1.Center.X, Text1.Center.Y-.1)` keeps something just below Text1.

Drag the **+** beside an expression onto another value to link them. This is called pick whipping.

## Is the motion good? Frame-based check [U / opinion]

*From `clips-and-motion/04-motion-resolve.md`, section 7. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion04-motion-resolvemd)*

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

## Six words worth knowing

*From `clips-and-motion/README.md`. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motionreadmemd)*

- **Keyframe**: "be here at this moment". The computer fills in between.
- **Easing**: starting or stopping gently instead of like a machine.
- **Hold**: standing still so people can read. Usually longer than the move.
- **Mask**: a cut-out shape that decides what is visible.
- **Hierarchy**: making the most important word look the most important.
- **Hook**: the first second or two that gives a reason to stay.
