# Frames and frame rates

What a frame is, choosing a rate, conversions and timecode.

## The basic words

*From `editing-craft/guide-storyboards-frames-theory.md`, section 3.1. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-storyboards-frames-theorymd)*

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

## Frame counts at common durations

*From `editing-craft/guide-storyboards-frames-theory.md`, section 3.2. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-storyboards-frames-theorymd)*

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

## Choosing a frame rate

*From `editing-craft/guide-storyboards-frames-theory.md`, section 3.3. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-storyboards-frames-theorymd)*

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

## Conversions and what looks wrong

*From `editing-craft/guide-storyboards-frames-theory.md`, section 3.4. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-storyboards-frames-theorymd)*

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

## Drop-frame timecode

*From `editing-craft/guide-storyboards-frames-theory.md`, section 3.5. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-storyboards-frames-theorymd)*

"30 fps" American-style video usually runs at 29.97. Counting 30 numbers per second would make the clock fall behind real time. **Drop-frame timecode skips some numbers. It does not delete any pictures.** It skips numbers `00` and `01` at the start of each minute, except every tenth minute [verified: https://cloud.wikis.utexas.edu/wiki/spaces/rtf318/pages/80023009].

- The skipped numbers total 108 an hour. Without them, one hour of timecode is about 3.6 s longer than a real hour. [arithmetic]
- Drop-frame is normally written with a semicolon: `01:00:00;00`.
- It is not used at 24, 25 or true 30 fps.
- For short online videos the choice rarely matters. For TV delivery, follow the specification. Never mix the two in one list of times. [judgement]
