# Storyboards, frames and editing theory: a beginner's guide

For DaVinci Resolve Studio 21 on a Mac. Checked 22 December 2026.

**How to read the labels**
- **[verified: URL]**: the page was opened and says this. For papers it means "this study found it", not "this is a law".
- **[practice: URLs]**: not used here; conventions without an opened source are marked judgement.
- **[arithmetic]**: follows from the numbers.
- **[judgement]**: standard craft knowledge or a recommendation; no source was opened for it.

Pages were read through a summarising tool. Recheck a figure at its source before publishing it. Nothing here was tested in Resolve or on real footage, so menu names marked "check" need a look in the installed version. See also `story.md` (structure, choosing shots), `cuts.md` (cuts, transitions, speed) and `resolve.md`.

---

# Part 1. Storyboards

## 1.1 What a storyboard is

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

## 1.2 What each panel holds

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

## 1.3 Copyable templates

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

## 1.4 Workflow A: from footage you already have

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

## 1.5 Workflow B: an animated or graphics-led video from a script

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

## 1.6 How an AI assistant can make the storyboard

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

# Part 2. Framing: the frame as a picture

## 2.1 Shot sizes

| Code | Name | Shows | Good for | Watch for |
|---|---|---|---|---|
| EWS | Extreme wide | Place; person tiny | Scale, isolation | Unreadable on a phone if brief |
| WS | Wide / long | Whole body and surroundings | Place, movement | Weak for expression |
| MWS | Medium wide | Knees up | Walking, groups | Cutting at joints |
| MS | Medium | Waist up | Talking with hands | Can feel neutral if overused |
| MCU | Medium close-up | Chest up | Interviews, vertical video | Little room for text |
| CU | Close-up | Face or one object | Emotion, detail | Needs context somewhere |
| ECU | Extreme close-up | Eye, hand, texture | Tension, touch | Confusing without a link |
| INSERT | Detail within the scene | Key, screen, label | Making one fact clear | Must match the scene |
| OTS | Over the shoulder | One person past another | Relationship | Screen direction |
| POV | Point of view | What someone sees | Involvement | Show the looker near it |

Names vary by teacher. [judgement]

**Evidence.** In an online study of 136 students, adding close-ups of a *sad* face made people mention the character's feelings more when retelling the story. *Neutral* close-ups did no better than long shots. Close-ups did not make people better at explaining feelings when asked directly. It was one short animated film [verified: https://www.frontiersin.org/articles/10.3389/fpsyg.2017.02349/full].

**Use:** cut closer when there is something to read in the face. A close-up of nothing adds nothing. [judgement]

## 2.2 Angles and camera moves

| Choice | Common use | Caution |
|---|---|---|
| Eye level | Neutral, equal | Safe default |
| High angle | Layout, smallness | "High means weak" is a convention, not a rule |
| Low angle | Height, power | Can distort faces |
| Overhead | Food, hands, maps, patterns | Viewer loses left and right |
| Tilted horizon | Unease | A small tilt looks like a mistake |

| Move | Camera does | Typical job |
|---|---|---|
| Pan / tilt | Turns left–right / up–down from one spot | Follow, connect, reveal |
| Dolly / push in, pull out | Travels nearer or farther | Grow attention; reveal context |
| Truck / tracking | Travels sideways or with the subject | Accompany movement |
| Zoom | Lens or crop magnifies; camera stays | Emphasis |
| Handheld | Small human movement | Presence, urgency |
| Whip pan | Very fast pan | Energy, joining shots |

[judgement] A camera that travels changes how near and far objects line up; a zoom or digital punch-in only enlarges. That is why an added zoom feels flatter than a real push in.

## 2.3 Composition: helpful ideas with honest evidence

| Idea | Plain meaning | What supports it | Use |
|---|---|---|---|
| Rule of thirds | Put key things near lines dividing the frame in three | **Weak.** One study used 679 photos that followed it and 403 that did not, with 727 paintings. Beauty ratings had only a weak link with people's rule-of-thirds ratings (0.17), and none with calculated values. The authors say it plays a minor role, if any [verified: https://uniklinikum-jena.de/anatomie1_media/Inhalte/AmirshahiARTP2014-font-1.pdf] | A quick way to avoid careless centring. Ignore it when centre is clearer |
| Centre framing | Main subject in the middle | Viewers of edited film tend to look at the same places (section 4.6), but "centre is best" was not tested here | Good for symmetry, fast cutting and vertical |
| Headroom | Space above the head | Convention | Enough that the head is not squashed. Eyes near the upper third is a normal starting point. In a close-up, cropping hair is fine; cropping the chin usually is not |
| Lead room / looking room | Space in front of a gaze or movement | Convention | Leave more in front than behind. Reverse it for unease or a surprise from behind |
| Leading lines | Roads, rails, shadows that point | Convention | They should lead to the subject, not out of frame |
| Depth | Foreground, middle, background | Overlap, size and blur show distance; practical reasoning | Include one near object for scale. Do not cover the subject |
| Negative space | Quiet empty area | Convention | Use it for titles, loneliness or calm |

Rows without a URL are [judgement].

## 2.4 Titles, safe areas and vertical video

**Room for titles.** Choose a shot with a calm area that *stays* calm for the whole title. Scrub through every second, since people walk into empty space. Do not cover eyes, hands at work or existing signs. [judgement]

**Safe areas.** These are margins that stop important content sitting too near the edge.

| Standard | Action margin, each side | Text margin, each side |
|---|---|---|
| EBU R 95 (2017), modern European TV | 3.5% | 5% [verified: https://tech.ebu.ch/docs/r/r095.pdf] |
| At 1920×1080 | about 67 px at the sides, 38 px top and bottom | 96 px and 54 px [arithmetic] |
| Resolve's older manual convention | Action = the central 90% | Title = the central 80% [verified, secondary: https://tryuncle.com/learn/davinci-resolve/how-to-show-safe-area-guides-in-davinci-resolve] |

To show guides in Resolve: on the Cut or Edit page, open the Safe Area / Viewer Guides dropdown above the viewer, then choose Action, Title, Center or Extents. The same menu has shape presets including 9:16, but Action and Title do not adapt to that preset. From version 20.1 there are also custom guides and rulers (same third-party page).

TV margins do **not** account for the buttons and captions that phone apps draw over a vertical video. Those change without notice. Keep words and faces away from the top, the bottom and the right edge, then check a private upload on a real phone. [judgement]

**Turning 16:9 into 9:16**
- A full-height vertical crop keeps only **about 32%** of the width: 608 of 1920 pixels. It must then be enlarged 1.78 times to fill 1080×1920. From a 3840×2160 source the crop is 1215 pixels wide, so no enlargement is needed. [arithmetic]
- Choose the method per shot [judgement]:

| Situation | Method |
|---|---|
| One person or object | Crop and follow |
| Two people far apart | Cut between crops, or stack them |
| The whole width is the point (landscape, screen recording) | Keep it wide inside the vertical frame, with a title area |
| Subject crosses the frame | Animate the crop, slightly behind the movement |

- Smart Reframe (Studio) can follow a subject automatically. Treat it as a first draft: check every cut, and check for heads near the edge. [judgement]

## 2.5 Matching composition across a cut

Three legitimate choices [judgement]:
1. **Match** the subject's position, so the eye does not search. Best for fast sequences and phone viewing.
2. **Mirror** it, as in a conversation: one person looks right from the left side, the other looks left from the right side.
3. **Clash** on purpose, for surprise.

Method: look at the last frame of A and the first frame of B. Put a finger where you were looking in A. Is B's subject near it? If not, reposition B, or give B a little longer. Do not enlarge past the limits in `cuts.md`.

---

# Part 3. Frames as units of time

## 3.1 The basic words

| Term | Plain meaning |
|---|---|
| **Frame** | One still picture. Video is many shown quickly |
| **Frame rate (fps)** | How many frames per second |
| **Resolution** | Picture size in pixels, such as 1920×1080. More pixels do not repair blur |
| **Aspect ratio** | Shape: width compared with height. 16:9 wide, 9:16 tall, 1:1 square, 2.39:1 cinema-wide |
| **Shutter speed / angle** | How long each frame collects light. Longer means more motion blur. 180° means half the frame's time: 1/50 s at 25 fps |
| **Timecode** | A frame's address: `hours:minutes:seconds:frames`. `00:01:10:12` is 1 min 10 s and 12 frames |
| **Progressive (p)** | Each frame is one complete picture |
| **Interlaced (i)** | Each frame holds two half-pictures (odd and even lines) taken at different moments. Movement shows comb-like teeth on computers |
| **Constant / variable frame rate** | Frames evenly spaced / spacing changes during recording |
| **Codec** | The method used to compress the video |

Definitions and shutter maths are standard [judgement, arithmetic].

**One word, two meanings: keyframe**

| | Animation keyframe | Compression keyframe |
|---|---|---|
| What it is | A value you set at a time: "size 100% here, 120% there" | A complete picture stored in the file (I-frame) |
| Between them | Software calculates the in-between values | P-frames store changes from earlier frames. B-frames may use earlier and later frames |
| Who sets it | You, in the Inspector or Fusion | The camera or the export settings |
| Why it matters | Controls movement | Affects file size, seeking and smooth editing |

A run from one I-frame to the next is a **GOP** (group of pictures). A long GOP makes small files, but the computer must decode neighbours to show one frame, so scrubbing can stutter. Proxies or "optimised media" help. [judgement]

YouTube asks for a closed GOP of half the frame rate and 2 consecutive B-frames [verified: https://support.google.com/youtube/answer/1722171?hl=en]. That is one I-frame about every 0.5 s: 15 frames at 30 fps. [arithmetic]

## 3.2 Frame counts at common durations

| Duration | 24 | 25 | 30 | 50 | 60 |
|---|---|---|---|---|---|
| One frame lasts | 41.7 ms | 40 ms | 33.3 ms | 20 ms | 16.7 ms |
| 0.5 s | 12 | 12.5 | 15 | 25 | 30 |
| 1 s | 24 | 25 | 30 | 50 | 60 |
| 2 s | 48 | 50 | 60 | 100 | 120 |
| 3 s | 72 | 75 | 90 | 150 | 180 |
| 5 s | 120 | 125 | 150 | 250 | 300 |
| 30 s | 720 | 750 | 900 | 1,500 | 1,800 |
| 60 s | 1,440 | 1,500 | 1,800 | 3,000 | 3,600 |

[arithmetic] Round part-frames to a whole frame. `frames = seconds × fps`; `seconds = frames ÷ fps`. Advice given in frames ("a 12-frame dissolve") means different times at different rates, so think in seconds and then convert.

## 3.3 Choosing a frame rate

YouTube's advice is to upload at the rate you recorded. It lists 24, 25, 30, 48, 50 and 60 as common [verified: https://support.google.com/youtube/answer/1722171?hl=en]. The rest is [judgement].

| Rate | Choose when | Trade-off |
|---|---|---|
| 24 (often really 23.976) | Film look, planned shooting | Fast pans judder; 30 fps phone clips convert unevenly |
| 25 | Most footage is 25 or 50; European-style TV delivery; 50 Hz mains lighting | 30 and 60 fps clips convert unevenly |
| 30 (often 29.97) | Most footage is 30 or 60, as is common on phones | Slightly less "film-like" |
| 50 | Sport, action, 50 fps sources | More frames to store; "live" look |
| 60 | Sport, games, screen recordings | As above |

**Simple rule:** use the rate that *most of the important* footage already has, unless a client requires another. Sixty-fps clips suit a 30 timeline: normal speed takes every second frame, and 50% speed uses every frame. Do not deliver 60 just because the number is bigger.

**Mains flicker:** lights powered by 50 Hz mains, as in India and Europe, can flicker on camera at some shutter speeds. 1/50 or 1/100 s usually helps. In 60 Hz countries use 1/60 or 1/120. [judgement]

**In Resolve:** set the frame rate before importing or creating a timeline. Larry Jordan's article says it cannot be changed after media has been imported, and that later clips at other rates are converted to the project's rate. A reader disputes the claim that the *first imported clip* decides it: the project setting is what matters [verified: https://larryjordan.com/articles/the-importance-of-first-import-into-davinci-resolve/]. Safe practice: set it yourself and do not accept a "change project frame rate?" prompt without reading it. A new timeline can also be given its own settings when created (check: turn off **Use Project Settings**). [judgement]

## 3.4 Conversions and what looks wrong

| Source → timeline | What happens at normal speed | What you see |
|---|---|---|
| 60 → 30, 50 → 25 | Every second frame kept | Clean; motion blur may be short |
| 30 → 60, 25 → 50, 24 → 48 | Every frame shown twice | Even; no smoother than before |
| 30 → 24 | One frame in five dropped | Regular small jump, clearest in pans |
| 24 → 30 | One extra frame for every four | Regular stutter |
| 60 → 24 | On average one of 2.5 kept | Uneven movement |
| 25 → 24, 24 → 25 | About one frame per second dropped or repeated | A tick each second. Alternative: play all frames 4% slower or faster and correct the sound pitch |
| 25 → 30 | One extra for every five | Regular stutter |
| 29.97 → 30, 23.976 → 24 | About one repeat every 33 s, or every 42 s | Usually unnoticed |

[arithmetic] This assumes the default of picking the nearest frame. Frame Blend mixes neighbours (soft ghosts). Optical Flow invents frames (possible warping). Details are in `cuts.md`.

| Symptom | Likely cause | First thing to try |
|---|---|---|
| Regular stutter in pans | Rate mismatch | Change the project plan, or test retime methods on that clip |
| Smearing in dim light | Slow shutter | Cannot be removed fully. Choose another shot |
| Comb teeth on movement | Interlaced source | Deinterlace. YouTube also says to do so before upload [verified: https://support.google.com/youtube/answer/1722171?hl=en] |
| Sound slowly drifts | Variable rate or wrong rate read | Convert a **copy** to constant frame rate, then compare start and end sync |
| Double images | Frame blending | Switch to nearest or optical flow |

Phones often record a variable frame rate. Convert only if you see drift or irregular motion. [judgement]

## 3.5 Drop-frame timecode

"30 fps" American-style video usually runs at 29.97. Counting 30 numbers per second would make the clock fall behind real time. **Drop-frame timecode skips some numbers. It does not delete any pictures.** It skips numbers `00` and `01` at the start of each minute, except every tenth minute [verified: https://cloud.wikis.utexas.edu/wiki/spaces/rtf318/pages/80023009].

- The skipped numbers total 108 an hour. Without them, one hour of timecode is about 3.6 s longer than a real hour. [arithmetic]
- Drop-frame is normally written with a semicolon: `01:00:00;00`.
- It is not used at 24, 25 or true 30 fps.
- For short online videos the choice rarely matters. For TV delivery, follow the specification. Never mix the two in one list of times. [judgement]

## 3.6 Easing and interpolation in plain words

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

# Part 4. Editing theories you can use

## 4.1 Summary: which theory for which problem?

| Problem in the edit | Try |
|---|---|
| Viewer is lost in the space | Continuity (4.2) |
| A face seems to say nothing | Kuleshov (4.3) |
| Shots feel like a list | Montage (4.4), rhythm (4.8) |
| A real moment feels chopped up | Bazin (4.5) |
| Do not know where to cut | Murch, blinks (4.7) |
| Eyes jump around | Eye trace (4.6) |
| Video feels like one long lump | Event segmentation (4.9) |
| Picture is fine but lifeless | Sound (4.10) |
| Talking video drags | Jump cuts (4.12) |
| Tutorial is confusing | Mayer (4.13) |

## 4.2 Continuity editing: space and time stay clear

**Says:** join shots so that viewers feel one continuous place and time. Tools: a view of the place, the 180° line, matched looks, matched action and consistent light and sound.

**Evidence for:** screen-direction and establishing-shot studies show help with tracking positions (listed in `story.md`, section 5). **Against strictness:** the same notes list studies where action mismatches of up to half a second had little effect on smoothness, and where line-crossing disoriented viewers without lowering liking. In another study, 20 adults in Turkey with little film experience watched clips with typical film breaks. They understood them when there was a familiar line of action, not when the images merely resembled natural vision [verified: https://avesis.istanbul.edu.tr/yayin/496006e4-797d-46de-9d33-be103ec3ce62/watching-film-for-the-first-time-how-adult-viewers-interpret-perceptual-discontinuities-in-film].

**Space and time are separate choices** [judgement]:

| | Same time | Time jumps |
|---|---|---|
| **Same place** | Normal scene: match action and sound | Jump cut, dissolve or changed light: make it obvious |
| **New place** | Cross-cutting: let sound or story link them | New scene: give a place cue soon |

**Use:** first make *what is happening* clear, then who and where, then small matches. For travel direction in one journey, keep left-to-right consistent, or show the turn. [judgement]

## 4.3 The Kuleshov effect: neighbours change meaning

**Says:** the same neutral face seems to feel different things depending on the shot beside it.

**Evidence.** The original 1920s material is lost, and it had no modern controls. Results since then are mixed but lean towards a real, moderate effect:

| Study | Result |
|---|---|
| Prince & Hensley, 1992 | Most viewers saw no emotion in the neutral face: did not support it |
| Barratt and colleagues, 2016: 36 people, 24 sequences | Expected emotion chosen more often than others. Eye movements did not differ between emotions as predicted [verified: https://www.lunduniversity.lu.se/lup/publication/ca3d37a0-82b5-487e-a523-188ff1564d0a] |
| Ildirar & Ewing, 2018 | Experienced viewers linked the shots; first-time viewers did not |
| Cao and colleagues, 2024: 59 people rating, 31 in a scanner | Neutral faces rated more negative after fear scenes, more positive after happy ones. In the rating experiment, emotional intensity did not change. Silent clips, Chinese sample |

[verified: https://pmc.ncbi.nlm.nih.gov/articles/PMC11299807/ for the last study and its summary of the first and third]

**Use:** choose a calm, readable face. Place what the person sees before it, or after it, and compare. Hold long enough for the viewer to think. **Limits:** it nudges interpretation; it will not turn a smile into grief. In factual video, never borrow a reaction from another moment to suggest someone felt something. [judgement]

## 4.4 Soviet montage: meaning from collision

**Says:** two shots together can create an idea neither has alone. Eisenstein set out five methods in an essay of 1929 [verified: https://www.torch.ox.ac.uk/sitefiles/eisenstein-the-fourth-dimenson-in-cinema.pdf]. The "On real clips" column is [judgement].

| Method | What decides the cut | His example or idea | On real clips |
|---|---|---|---|
| **Metric** | Fixed length, in ratios. Tension grows by shortening in proportion | Dance and march rhythms | Photos of 2 s, then 1 s, then 0.5 s to a beat |
| **Rhythmic** | Movement *inside* the shot as well as length | Odessa Steps: marching feet, then the rolling pram | Cut as each foot lands or each hand moves |
| **Tonal** | Dominant feeling: light, softness, shape | Fog in the port of Odessa | Group misty, quiet shots; let light get darker |
| **Overtonal** | The total effect of everything in the shots together | Procession in *The General Line* | Combine heat, dust, pace, faces and noise until it feels tiring |
| **Intellectual** | An idea created by comparison | Series of gods in *October*, reduced to a wooden block | New phone, then drawer of old phones: waste |

**For:** Kuleshov-type studies support the basic claim that context changes meaning. **Against:** no study was found here that tests the five categories. They overlap, and viewers may not get an intellectual comparison. Eisenstein himself criticised metres too complex to notice. **Use:** pick one main method per sequence. Show it to someone and ask what it said. If the idea needs explaining, simplify it. Avoid comparisons that mock real people. [judgement]

## 4.5 Bazin and the long take: let the moment live

**Says:** cutting tells viewers what to look at and what it means. A long take with depth lets them choose, and keeps real duration and uncertainty. Bazin's example is the wait in the seal hunt in *Nanook*, shown in one set-up. He did not reject montage; he said it had added to film language at a cost [verified: https://warwick.ac.uk/fac/arts/history/students/modules/hi33y/bibliography/what_is_cinema_volume_i_volume_i_----_the_evolution_of_the_language_of_cinema.pdf].

**For:** it makes sense for proof, skill, waiting and performance. **Against:** freedom is only partial, because staging, light, movement and sound still guide the eye. No direct test of Bazin's claim was opened. A phone screen also makes small background detail hard to explore. [judgement]

**Use:** keep the shot running when (a) the *time taken* is the point, (b) a cut would raise doubt that it really happened, or (c) cause and reaction share one frame. Test: cover the centre of the screen. Is something still developing elsewhere? If nothing develops anywhere, trim it. [judgement]

## 4.6 Eye trace and attention

**Says:** know where people look, and use it at the cut.

**Evidence for:** viewers of the same edited film look at strikingly similar places at the same time. This is called **attentional synchrony**. In a 2015 study by Loschky, Smith and colleagues, this pull was 1.5 to 6 times larger than the difference caused by knowing the story. The authors call it the "tyranny of film" [verified: https://pmc.ncbi.nlm.nih.gov/articles/PMC4659561]. Tim Smith's 2005 thesis argues that cuts are hidden best when attention is already shifting, for example during action or as something leaves the frame [verified, thesis read in part: https://ualresearchonline.arts.ac.uk/id/eprint/21215/2/4ccc9f69-7a51-4735-b9d6-7c8482753c10.pdf].

**Limits:** the 2015 study used one silent 12-second film clip. Looking in the same place does not mean understanding: 91% with context made the key inference, against 71% without. No study opened here shows that matching eye position makes people *like* a video more.

**Use** [judgement]:
- Faces, movement, brightness, contrast and new text usually win. Check for unwanted winners.
- One new thing at a time: do not bring in text on the left while action peaks on the right.
- Fast cutting: keep subjects in nearly the same place. Slow cutting: the eye may explore.
- Give a new title a moment before the next movement.

## 4.7 Murch's Rule of Six and blinks

**Says:** an ideal cut serves six things. If you must give something up, give it up from the bottom: emotion 51%, story 23%, rhythm 10%, eye trace 7%, two-dimensional screen direction 5%, three-dimensional space 4% [verified: https://cloud.wikis.utexas.edu/wiki/spaces/rtf318/pages/80022510/Murch+s+Rule+of+Six, opened for the earlier notes]. He also suggests that blinks mark changes of thought.

**Evidence.** The percentages are one editor's priorities, not measurements. On blinks, a study analysed 14 people. *Viewers'* blinks synchronised during silent Mr Bean stories, but not during scenery videos or an audiobook. They clustered at low-demand moments: the end of an action, the character's absence, repeated scenes. The size was modest: 12.2% agreement between people against 9.6% by chance [verified: https://pmc.ncbi.nlm.nih.gov/articles/PMC2817301].

That supports "viewers take small mental breaks at natural pauses". It does **not** prove that you should cut whenever the person *on screen* blinks.

**Use** [judgement]: play the shot and tap a key when the thought feels complete. Do it three times. If the marks land close together, cut there; if they scatter, the shot has no clear end. When two takes compete, prefer true feeling over matched hand position.

## 4.8 Rhythm and pacing (Pearlman)

**Says:** Karen Pearlman, a dancer turned editor and scholar, treats editing as shaping time, energy and movement, in cycles of tension and release. She describes three layers: *physical* rhythm (movement), *emotional* rhythm (energy passing from shot to shot) and *event* rhythm (the plot's larger rises and falls). Editors' intuition is trained skill, not magic [verified, book review: https://www.sensesofcinema.com/2026/book-reviews/feeling-the-screen-storys-pulse-karen-peralmans-cutting-rhythms-creative-film-editing/].

Working definitions [judgement; the book's own chapter could not be read]:
- **Timing:** which exact frame, and how long this shot lasts.
- **Pacing:** how fast cuts, movement and *new information* arrive over a section. A long shot full of action can feel fast.
- **Trajectory phrasing:** how the energy of one movement is carried, turned or stopped by the next shot.

**Evidence:** the book builds on case studies and practice, not measurements. Shot-length research describes films but does not give an ideal speed (`cuts.md`, section 4).

**Use** [judgement]: draw one line for the video's energy, from calm to intense. If it is flat, change something: shot length, movement, sound level or amount of information. Contrast matters more than speed. Put a pause *before* or *after* the most important moment.

## 4.9 Event segmentation: viewers divide life into chunks

**Says:** people automatically split continuous activity into events. They notice a boundary when something important changes.

**Evidence:** in one film study, changes of *action* drove these boundaries much more than jumps in place or time [verified: https://pmc.ncbi.nlm.nih.gov/articles/PMC3208769, opened for the earlier notes]. A study of 40 viewers found better recall of detail when cuts matched natural breaks [verified: https://pubmed.ncbi.nlm.nih.gov/10790977, opened for the earlier notes]. **Limits:** few films and lab tasks. It does not say how many chunks a video should have.

**Use** [judgement]: list the video as actions, not locations ("arrive, search, find, celebrate"). Put strong breaks between them using sound, a pause, a title or a wide shot. Avoid strong breaks *inside* one action. Use the list for chapters and storyboard scenes.

## 4.10 Sound and image (Chion)

**Says:** sound does not just accompany a picture; it changes what we see, and the picture changes what we hear.

| Term | Meaning |
|---|---|
| **Added value** | Sound gives the image meaning or feeling that seems to belong to the image, and the reverse |
| **Synchresis** | A sound and an event at the same instant fuse together, even when the sound is not the real one |
| **Temporalisation** | Sound makes time feel precise, continuous, or heading towards something |
| **Offscreen sound** | A source we understand to be just outside the frame |
| **Acousmatic sound** | A sound whose cause we do not see |

[verified, edited extract: https://files.commons.gc.cuny.edu/wp-content/blogs.dir/8374/files/2019/08/Chion_Michel_Audio-Vision-edited.pdf]

Two more terms from Chion's work were not in that extract [judgement]: **empathetic** sound shares the scene's emotion; **anempathetic** sound carries on indifferently, like cheerful radio music during bad news.

**Evidence:** these are careful descriptions by a composer and theorist; the pages opened were not experiments. You can test them yourself in a minute.

**Use** [judgement]:
1. **Masking test:** watch without sound, then listen without picture. Note what each adds, and what is missing.
2. Use one offscreen sound to widen a tight shot: sea, traffic, a crowd.
3. Let the next scene's sound begin early to pull viewers forward.

## 4.11 Gestalt: the mind groups things

**Says:** people see patterns, not separate bits.

| Principle | In the frame | Across a cut |
|---|---|---|
| Proximity | Label near its object reads as belonging | Shots close in time seem connected |
| Similarity | Same colour means same group | Repeated framing links two people |
| Continuity | Eye follows a line | Movement seems to carry on |
| Closure | We complete partly hidden shapes | We imagine the skipped step |
| Figure and ground | Subject separates from background | A bright new subject is found faster |

**Evidence:** grouping is long-studied in visual perception. Applying it across film cuts is mostly reasoning by analogy, and no direct test was opened. The table is [judgement].

**Use:** keep labels beside what they name. Give one meaning to each colour. Leave out steps viewers can complete, but never a safety step or a key fact.

## 4.12 Discontinuity and the jump-cut tradition

**Says:** a visible cut can be good. Early trick films, montage cinema, the French New Wave (Godard's *Breathless*, 1960, is the usual example) and online talking videos all use breaks openly. A jump can mean time passing, nervous energy, honesty about editing, or simply "the dull part is gone". [judgement]

**Evidence:** no strong experiment on jump cuts in online video was opened. Claims that they raise retention are unproven here. The film-experience study in 4.2 suggests that a familiar action helps viewers across a break.

| Works | Looks like a mistake |
|---|---|
| Several jumps, forming a pattern | One accidental hop |
| Clear change in pose, size or place | Tiny shift of the head |
| Matches comedy, urgency or passing time | Cuts away a breath that carried feeling |
| Sound is smooth, or breaks on purpose | Click, or clipped first letter |

**Use** [judgement]: for a talking video, remove false starts and repetition, keep meaningful pauses, and make each jump clearly deliberate. Never let a cut change what the person meant (`story.md`, section 7).

## 4.13 Cognitive load: tutorials and explainers (Mayer)

**Says:** working memory is small. Spend it on the lesson, not on decoration or searching.

Mayer's own 2023 summary of experiments. "d" is the size of the learning benefit: roughly 0.2 small, 0.5 medium, 0.8 large.

| Principle | Tests in favour | Median d | In an edit |
|---|---|---|---|
| Coherence: remove extras | 18 of 19 | 0.86 | No unrelated B-roll, jokes over steps, or busy music |
| Signalling: point to what matters | 26 of 28 | 0.70 | One zoom, circle or arrow, used sparingly |
| Spatial contiguity: words near the picture | 9 of 9 | 0.82 | Label the button, not the bottom of the screen |
| Temporal contiguity: say it while showing it | 8 of 8 | 1.31 | Line up voice with the click |
| Segmenting: viewer-paced parts | 7 of 7 | 0.67 | Chapters, and a pause after each step |
| Pre-training: names first | 10 of 10 | 0.78 | Show the three tools before the process |
| Modality: speech with pictures, not text | 18 of 19 | 1.00 | Narrate a busy screen; do not cover it in text |
| Redundancy: do not also print the narration | 8 of 12 | 0.10 | Almost no average effect; see below |

[verified: https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf; the last column is judgement]

**Limits.** This is the theory's author summing up mostly controlled lessons, not YouTube success. Effects are often strongest for beginners. Independent reviews give smaller figures for segmenting (0.35 to 0.42), and some recent replications found no effect [verified: https://pmc.ncbi.nlm.nih.gov/articles/PMC7940870].

**Captions are not banned.** The redundancy result is tiny, and it can weaken or reverse for short text and second-language words. Captions also help people who cannot hear or have the sound off. Use correct, selectable captions, and avoid large *extra* text saying the same thing. [judgement]

**Use** [judgement], for each step: name it → show it large → do it at a followable speed → hold the result for a second → next step.

## 4.14 When theories disagree

Continuity suits *what happened*; collision suits *what it means*. Hold if something is changing; cut if the thought is complete. Guide the eye on phones and in tutorials; let it roam in calm wides. [judgement]

**A practical order for any edit** [judgement]: promise → events in order → storyboard → feeling of each event → main theory for each section → rough timeline → sound → trim by rhythm → check eye position and direction → show someone.

---

# Corrections and additions to the earlier notes

| Earlier note | Change |
|---|---|
| `cuts.md` 1: eye trace is "one editor's argument, not measured" | Shared gaze *has* been measured (4.6). What remains unproven is that matching eye position improves liking |
| `cuts.md` 1: blinks, actors only | Add viewers' blinks, a separate idea with small-study support (4.7) |
| `cuts.md` 5: treat 29.97 as 30 | Fine for choosing slow-motion speed. Not for long running times: about 3.6 s an hour (3.5) |
| `cuts.md` 2: Yale link | The address contains stray characters (`}}`); remove them |
| `story.md` 9: tutorials rely on course watch-time data | Learning experiments are better support for dividing into parts (4.13) |
| `story.md` 5: continuity table | Add the first-time-viewer study: a familiar action helps people across cuts (4.2) |

# Weak spots

- The books by Murch, Pearlman and Chion were not read in full: a course page, a book review and an edited extract were used.
- No direct tests were opened for Eisenstein's five methods, Bazin's claims, jump cuts online, camera angle and power, headroom, lead room or leading lines.
- Speaking rate, title durations, easing times and phone frame-rate behaviour are working knowledge without an opened source.
- Safe-area menu details come from a third-party page. Phone app margins were not checked because they change.
- Not tested: the storyboard method on real clips, and the Resolve steps.

---

# Glossary

Words explained in full above: storyboard documents (1.1), key pose (1.5), shot sizes (2.1), headroom and lead room (2.3), frame, timecode, interlaced, codec and variable frame rate (3.1), drop-frame (3.5), easing (3.6), sound terms (4.10).

| Word | Meaning |
|---|---|
| Assembly | First timeline with everything in order |
| B-roll | Extra shots that show or support what is said |
| Bin | Folder inside Resolve |
| GOP | Compressed frames from one I-frame to the next |
| Handles | Spare frames before and after the used part |
| I-frame | Complete picture in a compressed file |
| In / out point | Chosen start and end of a clip |
| Interpolation | Calculating values or pictures in between |
| Judder | Uneven or stepping motion |
| Jump cut | Visible skip in time within similar framing |
| Keyframe (animation) | A value set at a point in time |
| Keyframe (compression) | Another name for an I-frame |
| Montage | Shots joined to build an idea, feeling or passage of time |
| Motion blur | Smear from movement while a frame is exposed |
| Proxy | Smaller copy used for smooth editing |
| Reframe | Change the crop or shape of a shot |
| 180° line | Imaginary line; staying on one side keeps directions consistent |
