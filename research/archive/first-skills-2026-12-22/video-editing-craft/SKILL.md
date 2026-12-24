---
name: video-editing-craft
description: Choose the editing style, cuts, transitions, effects, colour approach and titles for a video. Use when planning, structuring or reviewing an edit, above all travel videos made from phone footage.
---

# Video editing craft

Decides **what** the edit should do. For **how** to do it in DaVinci Resolve use
`resolve-edit-automation`. For resolution, codecs and export use `video-formats-delivery`.

Lines marked *default* are starting points to adjust by eye, not rules.

## 1. Pick one editing style first

| Style | What holds it together | Use it for | Watch out for |
|---|---|---|---|
| Basic / assembly | Order and trimming | Family clips, first cut | Leaving shots too long |
| Montage | Music, movement, a theme | Trip highlights, passing time | No story: every shot equally loud |
| Narrative | Cause and effect, continuity | A trip told as a story: leave, arrive, problem, payoff | Breaking screen direction |
| Documentary | A voice or interview plus supporting shots (B-roll) | Places, people, food, history | Pictures that contradict the words; changing what a speaker meant |
| Social / short-form | A strong first moment, captions, one idea | Reels, Shorts, TikTok | Slow openings; text under app buttons |
| Effects-led | Compositing, masks, tracking | One or two hero shots | Effects hiding a weak shot |
| Motion graphics | Type and shapes | Maps, place names, intros | Several competing animations |
| VR / 360 | The viewer chooses where to look | Footage from a 180/360 camera only | Fast cuts and camera moves cause discomfort. Normal phone video cannot become real VR |

Colour grading and collaboration are **stages or ways of working**, not styles. They apply to all of them.

If the person has not named a style, propose **montage with a light story** for travel.

## 2. Cuts

| Cut | What it is | Use it when |
|---|---|---|
| Straight | One shot directly to the next | Default, most edits |
| Jump | Same framing, time removed | Removing pauses; showing time skip on purpose |
| Cutaway | Leave the main shot for a related one, then return | Hiding a jump, showing what is being talked about |
| Insert / cut-in | Close detail from inside the same scene | Food, hands, signs, tickets |
| Match | Shape, movement or idea carries across | Linking two places |
| Cut on action | Cut in the middle of a movement | Making the join invisible |
| Cross-cut | Alternate between two events | Two things at once; building tension |
| J-cut | Next shot's sound starts before its picture | Leading into a new place |
| L-cut | Previous sound continues over the next picture | Speech over B-roll |
| Smash | Abrupt change in mood or volume | Comedy, surprise; once per video at most |

Choose a cut in this order: does it feel right, does it move the story on, is the rhythm right,
does the eye land in the right place. Technical continuity comes after those.

## 3. Transitions

1. Use a **straight cut** unless there is a reason not to.
2. **Dissolve**: time or place has changed. **Fade to black**: a chapter or the film ends.
3. **Zoom, whip or spin**: only when both shots already move in the same direction and at a similar speed.
4. **Wipe or stylised**: only if it is part of the video's design, and then reuse the same one.
5. *Default*: no more than two transition types per video, excluding straight cuts.
6. A transition needs spare frames ("handles") on both clips. Leave about 1 second when picking shots.

## 4. Structure and pace (*defaults*)

30–60 second travel video:
- **0–2 s** strongest shot or sound. No logo, no slow fade.
- **2–8 s** where we are: one wide shot and the place name.
- **Middle** groups of wide, medium, close, detail. Change size or angle at each cut.
- **Last 5–8 s** one calmer shot, held longer.

Shot length: fast montage 0.7–1.5 s, normal 2–3 s, scenic or emotional 4–6 s.
Cut on musical phrases, not on every beat. Keep some real sound (waves, street, laughter) under the music.

Choosing shots: reject blurred, shaky, badly exposed and near-duplicate clips first. Then keep
the best of each moment. Prefer faces, movement and clear subjects. For photos: hold 2–3 s with
a slow zoom, and never enlarge a photo so far that it goes soft.

## 5. Effects, and what each is for

| Goal | Tool | Restraint |
|---|---|---|
| Correct | Exposure, white balance, contrast | Always do first |
| Clean | Noise reduction, stabilisation, sharpening | Check edges and faces for smearing |
| Direct attention | Vignette, blur, power window, zoom | Viewer should not notice it |
| Separate subject | Background blur, depth map, text behind person | One or two shots per video |
| Change time | Constant slow motion, speed ramp | Slow motion needs 50/60 fps or more to stay smooth |
| Add information | Titles, maps, lower thirds | On screen long enough to read twice |
| Unify | One look across all shots | Lower the strength before adding another |

## 6. Colour

Work in this order: **colour management, exposure, white balance, contrast, saturation, match shots, skin check, look.**
Correction makes shots accurate and consistent. Grading gives them mood. Never use a look to repair a bad correction.

- **Hue** is the colour, **saturation** its strength, **luminance** its brightness.
- **Complementary** (teal and orange): separates skin from background.
- **Analogous** (neighbouring hues): calm, natural; good for forests, beaches, sunsets.
- **Monochrome plus one accent**: graphic, serious.
- Warm reads as comfort or nostalgia, cool as distance or quiet. This is a convention and varies by culture.
- Use scopes: waveform for exposure, vectorscope for skin and saturation, parade for colour casts.
- Protect skin of every tone. Judge it against the person's real appearance, not a fixed target.

For palettes, contrast measurement and LUT building, also use `shorts-color-depth-grading` if installed.

## 7. Titles and motion

- One or two font families. Size first, then weight, then colour.
- Place name large; date or detail small. Same position and animation all through.
- Entry about 0.2–0.4 s. Then keep still while people read.
- Never cover eyes or mouths. Check readability on the brightest frame behind the text.
- Use fonts licensed for video.

For Malayalam text: choose a font with full Malayalam support, and look at a rendered frame to
confirm that conjuncts and vowel signs are joined correctly. Do not letter-space Malayalam.

For caption styles use `shorts-typography-motion`. To copy the feel of a reference video use
`reference-style-study`. Both were written for an FFmpeg Shorts workflow, so take their
**design rules**, not their render commands, when working in Resolve.

## 8. Sound

Speech first, then natural sound, then music. *Starting levels to adjust by ear*: speech peaks
around -6 dBFS; music about 15–20 dB below speech; final true peak no higher than -1 dBTP.
Add a very short fade at every audio cut to prevent clicks. Use only music the person has the right to use.

## 9. Review before calling it finished

- [ ] Makes sense with the sound off, and with the picture hidden
- [ ] First 2 seconds would stop someone scrolling
- [ ] No accidental black or repeated frames
- [ ] Every transition has a reason
- [ ] Skin looks right in every shot; neighbouring shots match
- [ ] Titles spelled correctly and readable on a phone
- [ ] Speech clear on phone speakers
- [ ] Watched once from start to end without stopping

Describe weaknesses honestly. Never report an edit as good without looking at rendered frames.

## Sources
Cut definitions: StudioBinder (what-is-a-film-cut), Vimeo (guide-to-film-cuts), Adobe (cuts-in-film).
VR and safe-area notes: DaVinci Resolve 21 feature guide and 20.3 manual. Shot lengths, pacing and
music levels are common editing practice, not a published standard. Checked 23 December 2026.
