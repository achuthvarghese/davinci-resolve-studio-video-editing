---
name: "video-editing-craft"
description: "Plan and judge any video edit: purpose, style, storyboard, story, shot choice, cuts, pacing, transitions, framing, titles and sound. Use when planning, structuring or reviewing an edit of any kind, travel or not."
---

# Video editing craft

Decides **what** the edit should do. Other skills, if installed:
`resolve-edit-automation` (how, in Resolve), `video-colour-grading` (all colour), `clip-style-library` (Shorts, talking heads, explainers, quotes, promos),
`video-formats-delivery` (export), `python-motion-graphics` (animated overlays), `reference-style-study` (measuring a reference).

Full detail and sources: `research/` (start with README.md) on the `research` branch of this repository
(https://github.com/achuthvarghese/davinci-resolve-studio-video-editing/tree/research/research), sorted by topic: `01-plan-and-story`, `02-styles`, `03-cuts-and-transitions`, `07-camera-light-framing`, `09-sound`. Read the matching file when a job needs more than this page.

The person is new to editing. Explain each term in one plain sentence the first time. They cannot list what they do not know, so suggest options.

**D** = default to adjust by eye, not a rule. Nothing here has been tried on the person's own clips yet.

## 1. Decide before cutting

1. **What did the person ask for?** That wins. Treat a video as travel only when they say so or the clips clearly show it.
2. **Look at every clip**: subject, speech, movement, light, shape, frame rate, usable sound. Look at frames; do not judge from file names.
3. **What carries it?** Speech, event, action, process, place, song or photos. Check that the clips can support it.
4. **Write the promise**: "After this, the viewer will know, feel or do ___." If the purpose is still unclear, ask that one question.
5. **Choose one main style** (section 2) and at most one accent.
6. **Write a style brief**: promise, viewer and place shown, style, length, shape, pace, transitions, titles, colour, sound, and why it fits *these* clips.
   Offer one recommendation, plus one alternative if the footage supports it.
7. **Storyboard** (section 3), get approval, then **test 10 to 15 seconds** before the full edit.

Never reuse the last video's style by habit. References are examples for the kind of video they were given for, not templates.
When an approved edit teaches something reusable, offer to add it here. If the person did not make the video being clipped, ask whether they have the right to use it.

## 2. Styles by kind of video (D)

| Kind | Built on | Pace and cuts | Titles | Sound leads with |
|---|---|---|---|---|
| Vlog | A person and a small problem or goal | Speech sets it; pictures that show what is said; honest jump cuts | Place, day | Speech |
| Interview-led documentary | Order the words first | Let answers breathe; J- and L-cuts | Name, role | Speech |
| Narrated documentary | Script, then pictures | Each picture adds to the line | Plain facts | Narration |
| Observational | Real moments in long takes | Few cuts; keep start, change and result | Very few | Real sound |
| Teaching a process, recipe | Steps and the result | Cut per step; show the hands and the outcome | Labels, step numbers | Speech |
| Food or craft portrait | Maker, material, skill | Slow detail mixed with real-time work | Few | Natural sound |
| Event or wedding, full record | Order of the day | Complete key moments | Date, names | Real voices |
| Event or wedding, highlight | May open on the strongest moment, then return to order | Group by part of day; genuine reactions only | Few | Vows, speech, then music |
| Sport, action | Set-up (3-4 s), whole action at real speed, reaction | Slow repeat after, not instead. Never hide the result | Score, name | Impact, crowd, beat |
| Podcast or long talk | Questions and ideas | Remove dead air; keep pauses that show feeling or doubt | Topic, names | Speech |
| Tutorial, explainer, essay | One idea at a time | Change picture when the idea changes | Short, next to the thing | Speech |
| Advert, promo | One true claim, one action | Brand early, people using it | Short | Music or voice |
| Property | Path through the space | Steady, logical room order | Facts | Music |
| Music video | Song structure | Multiples of beats, varied | Few | Song |
| Photo film | Theme or voice | Simple photo 3-4 s, detailed 5-8 s, narrated 6-15 s; some stay still; never enlarge until soft | Date, place | Voice or music |

For clips and Shorts choose from `clip-style-library`. VR and 360 need footage from a suitable camera, and slow, gentle cutting; normal phone video cannot become real VR.

### Only when it is a travel video

| The clips are mostly | Choose |
|---|---|
| Long stable wides | Cinematic landscape, trek, or voice-over essay |
| Many short action clips | Beat-cut montage, festival film, camera-roll dump |
| Planned moves at 60 fps or more | Speed-ramp style |
| Good natural sound | Ambient, food and market, walking tour |
| Talking and problems | Narrative vlog, people portrait |
| Friends, loose handheld | Diary or mini-vlog |
| Known places and facts | Places list, map explainer |
| Mostly photos | Collage, photo motion, freeze-frame |
| Vehicle and stops | Road trip, motorbike |
| One huge moment | Trailer: build, then drop |
| Few weak clips | 15 to 20 s diary; do not stretch it |

- Default order: hook, where we are, arrival, details and people, escalation, peak, breath, ending.
- Montage, reel, trailer: choose music first. Vlog, documentary, essay: speech or scene first.
- Two patterns from the person's references: wide footage turned 90 degrees to fill a vertical frame, a shot about every 0.7 s; and a calm opening of about 3 s, then a rapid burst.
- All 27 travel styles: `research/02-styles/travel-styles.md` and `reference-videos.md` on the `research` branch.

## 3. Storyboard first

A storyboard is the video as a row of still pictures with notes, so the order can be fixed before cutting.
Each panel: number, picture, file and time, shot size, movement, action, speech, sound, text, length, join to the next.

**From existing footage**
1. List the files. Take stills at start, middle, end and every 1 to 2 s; label each with file and time.
2. Mark must, maybe, no. Give each must a job: where, who, what, change, reaction, result, breath.
3. If speech leads, order the words first, then add pictures.
4. Put the musts in order. Can the story be read from the pictures alone?
5. Check each join, then find gaps: no place, no face, no result, no sound. Fill honestly with a clip, photo, map, title or line of voice.
   Never present another moment as the missing one. Label any sketch PLACEHOLDER.
6. Time each panel from the real action; check that the total adds up. Too long: remove whole panels first.
7. Show one page and ask: right order? anything missing or private? text correct?
8. Build it, watch it moving, and change the board where the footage disagrees. Stills cannot show rhythm, voice or sound.

**In Resolve**: no storyboard page was found. Two parts do the job: Media Pool > Thumbnail view > sort **Custom** (since 20, D), where pictures drag into any order,
and a `01_BOARD` timeline of stills trimmed to their planned length, with titles such as "GAP: wide view, 3 s" and a rough voice. Then duplicate it and swap stills for clips. The parts were tested, not the whole method.

**Animated or graphics-led**: script, split into ideas, one picture per idea, time the voice (about 2.5 words a second, D), key poses, one finished style frame,
then an animatic (the still panels timed to the voice) before animating.

## 4. Story and structure

- **Shapes**: in order (journey, process); problem to solution; question to answer; before and after; theme (montage); start at the peak then go back; circle back to the first image.
- **Order of work**: view all, selects, rough assembly, rough cut, fine cut, lock picture, then sound, colour, titles, export.
- **Opening** depends on where it is seen. Feed clip: clear and interesting at once. Advert: claim in about 3 s. Long YouTube video: confirm the title's promise early,
  with real substance well before 30 s. Private or reflective film: may open slowly. Do not spend the only payoff in the opening.
- **Scene**: wide, medium, close and detail are a menu, not an order. Include a change or a reaction.
- **Montage** needs a theme or an energy curve, not a plot.
- **Ending**: result, last look back, answer, or the first image changed. Stop when the promise is kept.
- **Length**: as long as each panel adds something. There is no proven ideal length.
- **Choosing shots**: keep irreplaceable moments and useful sound first. Then reject faults and near-duplicates, keeping one alternate.
- **Honesty**: never build a sentence from fragments, move an answer to another question, or invent a pause. B-roll may tidy one answer. When separate statements are joined and
  meaning matters, show the join. Test: would the speaker agree that this is what they meant?

## 5. Cuts

| Cut | What it is | Use |
|---|---|---|
| Straight | One shot to the next | Default |
| On action | Cut during a movement | Less noticeable join. Continue the same phase, then try dropping 2-4 frames |
| Graphic match | Similar shape, place or colour | Linking places or ideas |
| Sound match | Similar or continuing sound | Linking scenes |
| Eyeline | A look, then what is seen | Point of view, curiosity |
| Cutaway / insert | Something related / a detail of the same scene | Showing what is discussed; hands, signs, food |
| Reaction | A face responding | Meaning and feeling |
| Jump | Same framing, time removed | Energy, removing pauses, on purpose |
| Cross-cut | Between two events | Same time, tension |
| J-cut / L-cut | Next sound early / last sound continues | Speech 0.2-0.6 s, place sound 1-2 s (D) |
| Smash | Sudden contrast | Comedy or shock, rarely |
| Hidden | Join under darkness, blur or an object | Feels like one take |
| Fast montage | Burst of short shots | Energy, time passing |

**Where to cut**: when the thought, look or movement completes, or something makes the viewer want the next picture. Walter Murch's priority, highest first: emotion, story, rhythm,
eye position, screen direction, space. Give up the last first. It is his opinion, not a measurement.
Keep the subject near the same part of the frame in fast cutting. Keep direction consistent in conversation, sport and journeys.
A good performance beats a perfect match.

**Pace (D, not research)**: burst 0.7-1.5 s; most shots 1-4 s; views and emotion 4-7 s. Mix many short with a few long, and vary the pace. A shot must last long enough to be understood.
In music-led parts cut on varied multiples of the beat. Never cut off an action, result or sentence to hit a beat.
Beat length in frames = fps x 60 / BPM.

## 6. Transitions, speed and effects

| Transition | Use | Needs |
|---|---|---|
| Dissolve | Time or place passes | Spare frames on both clips |
| Fade to black | Chapter or film ends | A real pause |
| Dip to white, light leak, glitch | Memory, flash, digital theme | A reason in the content |
| Whip pan | Energy, change of place | Same direction, similar speed in both shots |
| Zoom, push, spin | Energy, going into something | Shared centre and direction; fastest at the join |
| Object or mask wipe | Hidden or playful join | Something crosses the full frame |
| Morph, Smooth Cut | Tiny tidy in a still talking head | Nearly the same pose; reject if the face melts |
| Wipe, shape, page | Part of a graphic design | Reuse the same one |
| Macro push in | Link the whole to a detail | Sharp source; cut at the fastest moment |
| Pixel block dissolve | Digital subject, change of place | Large squares, about 60 px |
| Hard smash | Reveal on a beat | Calm before it; once per video |

- Use a straight cut unless there is a reason. D: at most two other types in a video.
- A centred transition of N frames needs N/2 spare frames on each side.
- **Slow motion**: slowest clean speed = timeline fps / source fps. 60 fps gives 50% on 30 and 40% on 24. Below that, frames are invented: check limbs, water and railings.
  Show real speed too for crashes, fouls or anything judged.
- **Ramp**: slow at the interesting moment, fast through the dull part, eased between.
- **Pans** that cross the frame in under about 4 s may judder at 24 fps. Cut around them or use them as whips.
- Digital zoom is limited by source size. 4K on a 1080 timeline allows about 200%; 1080 on 1080 starts softening at once.
- Blur, depth, split screen, text behind a person: only when they show something. Remove the effect; if nothing is lost, leave it off.
- Check noise reduction, sharpening and stabilisation for smeared faces and edges.
- **Safety**: never more than three flashes in any second, and no strobing red. Rapid light-dark cutting counts as flashing.

## 7. Framing and frames

- **Shot sizes**: wide shows place, medium shows action, close shows feeling, detail shows evidence.
- Leave room in the direction someone looks or moves. Rule of thirds is a helpful start with weak evidence.
- Leave quiet space where a title will go. For vertical, reframe each shot; do not just crop the centre.
- A **frame** is one still; **frame rate** is how many are shown each second. Use the rate most clips were shot at.
- A **keyframe** marks a value at a moment, such as size 100% here and 120% there; the computer fills in between. **Easing** makes it start and stop gently.

## 8. Titles

- One or two font families. Size first, then weight, then colour. Same position and movement throughout.
- Keep still while people read. D: long enough to read twice; test on a phone.
- Never cover eyes, mouths or the action. Check the brightest frame behind the text. Use fonts licensed for video.
- Tutorials: put words beside what they describe, and do not make people read one thing while hearing another.
- Malayalam: use a font with full support, check joined letters on a rendered frame, and do not letter-space it.

For caption and moving-text styles use `clip-style-library` or `shorts-typography-motion`. In Resolve take their design rules, not their render commands.

## 9. Sound

1. Name what leads each section. When meaningful speech is present, it leads.
2. Order: choose takes, clean speech, balance speech, natural sound, effects, music, then final loudness.
3. **Music under speech**: start 15 LU lower, measured as loudness (LU), not peaks. About 10 can suit clean speech and sparse music; 20 suits tutorials and difficult listening. Avoid vocals and busy tunes.
4. **Final level for web**: about -14 LUFS, true peak at or below -1 dBTP. This is a convention; YouTube, Instagram and TikTok pages found give no number.
5. Lowering music for speech (ducking): set by ear, and check that it does not pump between words. No proven times exist.
6. Shorten music by whole bars and use its real ending. Let it play alone sometimes. Silence is a tool.
7. Keep 3 to 5 real sounds even in a music-led film. Add a tiny fade at each audio cut to prevent clicks.
8. A narration that sounds robotic, flat or pasted on: use the `natural-voice-sound` skill before mixing further.
9. Listen on a phone speaker. Use only music the person has the right to use; credit alone is not permission.

## 10. Colour

Use `video-colour-grading`; it holds the palettes. If it is missing: correct exposure and white balance, match shots, protect real skin tones, then add one gentle look that strengthens
the colours already in the footage (opposites, neighbours, one hue, one accent, muted or pastel). One main palette per video; take title colours from it.

## 11. Review

- [ ] Keeps the promise, and the style still suits this footage
- [ ] The carrier works alone: speech by ear, or action by eye. Feed clips are clear without sound
- [ ] Opening suits where it is watched
- [ ] Every result is visible; each transition has a reason
- [ ] Speakers would agree with how they are shown; reordered or stand-in material is disclosed where it matters
- [ ] No black, repeated or juddering frames; flash rule met
- [ ] Skin looks right and neighbouring shots match
- [ ] Titles correct and readable on a phone; speech clear on phone speakers
- [ ] Watched start to end without stopping, then again the next day if possible

Say what is weak. Never call an edit good without looking at rendered frames. Ask the person one specific question, such as "Where did you get bored?"

## Evidence
Researched 22-23 December 2026; 26 main claims were re-checked at source. Well supported: flash limits, slow-motion and beat arithmetic, film shot-length statistics, small mismatches being tolerated,
speech-to-music separation (one 22-listener study). Not supported by any study found: ideal shot or video length by genre, transition frame counts, ducking times, photo holds. Treat those as D.