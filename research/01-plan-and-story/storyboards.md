# Storyboards

From an idea or a folder of clips to a row of pictures you can approve before cutting.

## What a storyboard is

*From `editing-craft/guide-storyboards-frames-theory.md`, section 1.1. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-storyboards-frames-theorymd)*

A storyboard is a row of pictures showing a video in order, like a comic strip with timing and sound notes. It can be made from drawings, photos or stills taken from your clips. It does not need good drawing: boxes, stick figures and arrows are enough. [judgement]

| Document | Form | Question it answers | Use it when |
|---|---|---|---|
| Script | Words | What is said and what happens? | There is narration or dialogue |
| Mood board | Loose collection of images, type, colour | What should it *feel* like? | Style is undecided. It has no order or timing |
| Shot list | Table | What must be filmed? | Before a shoot |
| Storyboard | Pictures in order | What will the viewer see, shot by shot? | Order, framing or graphics matter |
| Paper edit | Transcript lines in a new order, with timecodes | Which spoken words, in what order? | Interviews and talking videos |
| Style frame | One fully finished image | What will the final design look like? | Before animating many scenes |
| Animatic | Storyboard pictures timed on a timeline with rough sound | Does the timing work? | Before expensive animation, or for a fast check |

A shot list is written and technical, quick to change; a storyboard is visual and shows creative intent. A project can use both [verified: https://www.studiobinder.com/blog/shot-list-vs-storyboard/]. The other rows are standard usage [judgement].

**When to skip it.** For a 15-second clip from one continuous speech, a three-line plan is enough. Storyboard when there are many clips, several places, narration, graphics, or someone who must approve the plan. [judgement]

## What each panel holds

*From `editing-craft/guide-storyboards-frames-theory.md`, section 1.2. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-storyboards-frames-theorymd)*

| Field | Write | Example |
|---|---|---|
| Panel number | Scene and shot | 2-03 |
| Picture | The key moment, in the final shape (16:9, 9:16…) | Drawing or still |
| Source | File name and in–out time | `C014`, 00:12–00:16 |
| Shot size and angle | Short code (Part 2) | CU, low angle |
| Movement | Arrow plus word | Pan right; person exits left |
| Duration | Seconds, and frames if needed | 3.0 s / 75 f |
| Action | One visible event | Lid opens, steam rises |
| Dialogue / narration | Exact words | "Now we wait." |
| Sound | Natural sound, effect, music | Lid clink; music stops |
| On-screen text | Exact words and position | "Day 2", lower left |
| Transition out | Cut unless there is a reason | Cut on movement |
| Purpose | Why this shot exists | Shows the result |

**Arrows.** They can show movement of the camera, a person or an object. Camera arrows are thicker and sit on the edges of the panel; subject arrows sit close to the subject. Boards are numbered by scene, then shot. Keep notes short [verified: https://vpl.ca/guide/storyboarding-conventions].

**Useful drawing conventions** [judgement]:
- Pan or tilt: arrow along the frame edge. Name the start and end views.
- Push in: draw a smaller rectangle inside the panel, with arrows from the outer corners to it. Pull out: reverse the arrows.
- One shot with a big change needs two or three panels: start, middle, end. Label them 4A, 4B, 4C so nobody mistakes them for three shots.

## Copyable templates

*From `editing-craft/guide-storyboards-frames-theory.md`, section 1.3. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-storyboards-frames-theorymd)*

**Table form (one row per shot)**

```
PROJECT:            PROMISE (after this, the viewer will...):
SHAPE:   FRAME RATE:   TARGET LENGTH:   VERSION / DATE:

| # | Still or sketch | Source in-out | Size/angle/move | Start | Sec | Frames | We see | We hear | Text | Out | Why |
|---|-----------------|---------------|-----------------|-------|-----|--------|--------|---------|------|-----|-----|
| 1 |                 |               |                 | 0:00  |     |        |        |         |      | cut |     |
```

**Card form (easier on a phone)**

```
PANEL 1        0:00-0:03 (3.0 s = __ frames)
+-----------------------------+
|                             |
|       still or sketch       |
|                             |
+-----------------------------+
SOURCE:      SIZE / ANGLE / MOVE:
SEE:
HEAR:        (voice / natural sound / music)
TEXT:        (exact words + position)
OUT:         (cut / dissolve / ...)
WHY:
STATUS:      have it / GAP / needs permission
```

## Workflow A: from footage you already have

*From `editing-craft/guide-storyboards-frames-theory.md`, section 1.4. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-storyboards-frames-theorymd)*

The aim is to find a video in the clips, not to force them into a plan they cannot support. All steps are [judgement].

1. **Write the promise.** "After this, the viewer will know, feel or do ___." Note the shape, length and where it will be shown.
2. **Watch everything once, with sound.** Write first reactions. Do not cut.
3. **Make a contact sheet**: a page of small stills with file name and time under each. Take start, middle and end of every clip, plus extra stills where the action changes. One thumbnail can hide shake, blur or the best moment.
4. **Mark each still**: *must*, *maybe*, *no*. For each *must*, write its job: where, who, what, change, reaction, result, or breathing space.
5. **Transcribe speech** and mark the lines that matter. If speech leads, order the words first and add pictures second.
6. **Put the musts in order.** Read only the pictures from left to right. Can someone else tell what happens?
7. **Test each join.** Look at the two stills either side. Is the change clear? Is direction consistent? Are they near-duplicates?
8. **Find the gaps.** Typical ones: no view of the place, no face, no result, no sound. Fill each honestly: another clip, a photo, a map, a title, a line of narration, or leave it out. Do not present another day's shot as the missing event.
9. **Give each panel a time.** Play the real action with a stopwatch; do not guess from a still. Add up the total. Too long? Remove a whole panel before trimming all of them.
10. **Add sound and text rows.** Mark where natural sound should be heard alone.
11. **Get approval.** Ask three questions: Is the order right? Is anything missing or private? Is any text wrong? Save the approved version with a number.
12. **Build the timeline** (next section), then *watch it moving*. The board cannot prove rhythm, performance or sound. Change the board when the footage disagrees.

### Turning the board into a Resolve timeline

[judgement for the method; check the menu names in your version]

1. Create the project. Set timeline frame rate and resolution **first** (Part 3).
2. Import clips. Make bins such as `01 Selects`, `02 Sound`, `03 Titles`, `04 Board`.
3. Create a timeline named `Assembly v1`.
4. Open each source, press **I** and **O** at the times on the board, and add the shots in panel order. Leave spare frames outside each in and out point for transitions.
5. For each GAP, insert a plain title such as "GAP: wide view of room, 3 s". Timing survives, and nobody forgets it.
6. Add a marker at the start of each panel. Put the panel number in its name and the purpose in its note.
7. Lay narration or main speech, then natural sound, then rough music.
8. Watch without stopping. Note problems. Duplicate the timeline before changing the order.

A script can add clips and markers. Two traps are already recorded in `resolve.md`: marker positions count from the timeline's start, while clip placement uses the timeline's own start timecode; and "clip added" must be checked by reading the timeline back.

### Filled example A (invented): a potter's second attempt, 16:9, 25 fps, 30 s

Promise: the viewer will feel how failure leads to the finished bowl.

| # | Source in–out | Size, angle, move | Start | Sec | Frames | We see | We hear | Text | Out | Why |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | C07 00:41–00:44 | ECU, static | 0:00 | 3 | 75 | Wet hands steady the clay | Wheel hum | None | Cut on hand lift | Hook: touch and motion |
| 2 | C01 00:05–00:09 | WS, eye level | 0:03 | 4 | 100 | Small workshop, potter at wheel | Hum, room | "Second try" in the empty wall, right | Cut | Place and person |
| 3 | C09 01:10–01:12 | CU, eye level | 0:07 | 2 | 50 | Face, concentrating, looks down | Hum | None | Cut after look | Prepares the next view |
| 4 | C07 02:20–02:24 | MCU, high angle | 0:09 | 4 | 100 | Wall of the bowl rises | "The first one fell." | None | Cut on wobble | Rising tension |
| 5 | C03 03:02–03:04 | CU | 0:13 | 2 | 50 | First bowl collapses | Wet slap; music stops | "Yesterday" | Hard cut | Failure, honestly labelled |
| 6 | C03 03:05–03:08 | CU | 0:15 | 3 | 75 | Potter laughs, shakes head | Laugh, no music | None | Cut | Reaction from the same clip |
| 7 | C08 00:30–00:35 | MS, slow push in | 0:18 | 5 | 125 | Second bowl holds its shape | Music returns | None | Cut | Change |
| 8 | GAP | CU | 0:23 | 2 | 50 | Kiln door closes. *Not filmed* | Door sound | "Fired overnight" on plain background | Cut | Bridges time |
| 9 | C12 00:02–00:07 | CU to MS, tilt up | 0:25 | 5 | 125 | Finished bowl, then potter holding it | Bowl set on wood; music ends | None | End | Pays off the promise |

Total 30 s, 750 frames. The gap is solved with words. Panel 5 is labelled because it happened on another day.

## Workflow B: an animated or graphics-led video from a script

*From `editing-craft/guide-storyboards-frames-theory.md`, section 1.5. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-storyboards-frames-theorymd)*

Here nothing exists yet, so timing and design must be tested before the expensive work. [judgement for the steps]

1. **Write for the ear.** Short sentences. One idea in each.
2. **Split into beats.** A beat is one idea the viewer should take in. Start a new beat when the picture must change to stay true to the words.
3. **Estimate time.** About **2.5 words per second** (150 words a minute) is a common planning figure for clear English narration. `seconds = words ÷ 2.5 + pauses`. Slow down for numbers, new terms and emotion. [judgement]
   - 75 words ≈ 30 s; 150 words ≈ 60 s, before pauses. [arithmetic]
   - Word counts do not transfer between languages. In languages with long joined words, such as Malayalam, read the script aloud and time it.
4. **Choose the picture job for each beat**: show the thing, compare, count, locate on a map, show a process, or show a person reacting. If the picture only repeats the words, try again.
5. **Sketch key poses.** A key pose is an important still position: start, main change, end. Software or later drawings fill the moves between them. Two or three per beat is usually enough.
6. **Check carry-over.** What stays on screen from panel to panel? Keeping one object alive makes changes easier to follow than redrawing everything.
7. **Make one style frame**, on the hardest or most typical panel. Approve type, colour and texture there. (Colour and animation style are covered in other guides.)
8. **Build the animatic.** Record a rough voice. Put one still per panel on the Resolve timeline and trim each to the voice. Add only essential effects. Watch it at phone size.
9. **Fix the timing now.** Can each text be read twice at a relaxed pace? Is there a moment to look before the next idea arrives?
10. **Get approval on the animatic**, then animate panel by panel, replacing stills and leaving cut points alone. Replace the rough voice with the final one *before* detailed animation, because its timing will differ.

### Filled example B (invented): "Why does bread rise?", 9:16, 30 fps, 22 s

42 words ÷ 2.5 = 16.8 s of speech, leaving 5.2 s for pauses and holds. [arithmetic]

| # | Narration (words) | Start | Sec | Frames | Key poses | Text | Sound | Carry-over / out |
|---|---|---|---|---|---|---|---|---|
| 1 | Why does bread rise? (4) | 0:00.0 | 2.5 | 75 | Flat dough → tall loaf in one stretch | "Why does bread rise?" | Soft stretch | Loaf stays; push in |
| 2 | Yeast feeds on sugar in the dough, (7) | 0:02.5 | 3.5 | 105 | Inside view; yeast dot → sugar cube nears → is eaten | "Yeast" label | Small bite | Yeast stays |
| 3 | and gives off gas. (4) | 0:06.0 | 2.5 | 75 | Yeast → bubble appears → floats | "Gas" on bubble | Pop | Bubble stays |
| 4 | Stretchy gluten traps the bubbles, (5) | 0:08.5 | 2.5 | 75 | Loose strands → closed net | "Gluten" | Elastic | Net and bubbles stay |
| 5 | so the dough swells. (4) | 0:11.0 | 2.0 | 60 | Pull out: dough at half height → full height | None | Rising tone | Dough outline stays |
| 6 | In the oven, heat expands the gas, (7) | 0:13.0 | 3.0 | 90 | Oven frame arrives → bubbles grow | None | Oven hum | Same dough |
| 7 | then sets the walls. (4) | 0:16.0 | 2.0 | 60 | Soft lines → firm lines | None | Hum stops | Same shape |
| 8 | Those holes are what make bread light. (7) | 0:18.0 | 4.0 | 120 | Slice opens → holes → still hold | "Air makes it light" | Crust crack | Hold, end |

Total 22 s, 660 frames. The style frame would be panel 4, because net, bubble and label must all be readable together.

## How an AI assistant can make the storyboard

*From `editing-craft/guide-storyboards-frames-theory.md`, section 1.6. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-storyboards-frames-theorymd)*

The assistant should build from **real stills**, not invented pictures, when footage exists. [judgement]

1. **Inventory**: file, duration, real frame rate, size, rotation, sound, capture time. Never change originals.
2. **Extract stills** at start, middle and end, then about one every 1–2 s and at detected scene changes. Avoid the very first and last frames. Use each frame's real time, not `frame number ÷ frame rate`, if the file has a variable frame rate.
3. **Label** each still with file and timecode. Combine them into contact sheets of about 12–20, large enough to read faces.
4. **Describe only what is visible.** Keep three columns: *seen or heard*, *guessed*, *unknown*. Do not guess names, relationships or places.
5. **Check motion.** View a burst of neighbouring frames before calling a shot sharp, steady or complete.
6. **Propose two orders**, each citing file and timecode. Recommend one.
7. **Fill the template.** Calculate start times and frame counts by program, and check that they add up.
8. **Mark gaps.** A sketch or generated image may stand in for a missing shot only when labelled **PLACEHOLDER**, never as evidence of an event.
9. **Show a one-page board and ask for approval.** Then build the timeline, export a still from each panel, and compare it with the board.
10. **Say what stills cannot show**: rhythm, voice, performance and sound still need playback.

The Python environment described for this project already includes OpenCV, Pillow and scene detection, so steps 2 and 3 need no new software. No script has been written or tested for this guide.

---
