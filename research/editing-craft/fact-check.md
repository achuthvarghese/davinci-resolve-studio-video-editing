# Fact-check and second pass: video editing craft

Checked 22 December 2026. Covers `styles.md`, `story.md`, `cuts.md`, `sound.md` and `draft-video-editing-craft-skill.md`. `resolve.md` was not reviewed.

**How far to trust this.** 30 page fetches were used, the full allowance. Pages were read through a tool that summarises and sometimes serves a stored copy, so figures are reliable but exact wording is not guaranteed. "Confirmed" means the source says it, not that following it makes a better video. Nothing was tested on real footage.

**Tags:** [opened] = page read in this pass. [title only] = seen in search results, not read. [judgement] = no source.

## 1. Claims re-checked

| # | Claim (file) | Verdict | What the source says |
|---|---|---|---|
| 1 | 24 films: mean shot 5.5 s, median 3.1, most common 1.5 (styles, cuts) | **Confirmed** | Exact match [A] |
| 2 | Median scene 57.5 s, 6 shots (styles) | **Confirmed** | Means are 81 s and 11 shots; the most common scene is a single shot [A] |
| 3 | Mean shot fell from about 10 s (1950) to 4 s (2010) (cuts) | **Confirmed** | [A]. The other paper says about 10 s in the 1930s-40s and under 4 s after 2000 [B]. Compatible |
| 4 | 160 films, shortest average 2.2 s, *Rocky IV* (styles) | **Confirmed** | English-language films, 1935-2010 [B] |
| 5 | Shorter shots hold more motion, "strongest in action, not reliable in drama or animation" (styles) | **Partly wrong** | Action was numerically highest, but its difference from comedy and adventure was **not reliable**. There was no link at all before 1960 [B] |
| 6 | No evidence for shrinking attention spans or higher profits (cuts) | **Confirmed** | [A] |
| 7 | Missed cuts: action 32%, within scene 25%, gaze 11%, between scenes 9% (styles, cuts) | **Confirmed** | 32.4, 25.1, 10.9, 9.4%. Seven viewers, 15 action cuts. They were **asked to look for cuts**, so this is not ordinary viewing [C] |
| 8 | Repeating or dropping up to 0.5 s of action hardly hurts smoothness (styles, story) | **Confirmed** | Three experiments. Smoothness fell in some cases, such as when viewers noticed a change [D] |
| 9 | Crossing the 180-degree line disorients but does not change liking (story) | **Confirmed** | The setting was people talking. It does not cover sport or chases [E] |
| 10 | "Two small studies found no angle effect", so 30 degrees is not a threshold (story) | **Overstated** | The animation study tested preferred **timing**, not whether a cut looks like a jump. Any angle change (even 10 degrees) altered timing compared with none; its size did not matter [F]. The EEG study was not re-opened |
| 11 | Murch weights 51/23/10/7/5/4; sacrifice from the bottom up (all) | **Confirmed** | On a university course page, not the book itself [G] |
| 12 | Flash limits: over three flashes in a second **and** over 25% of the screen; 20 cd/m2 change; saturated red; 360/334 ms (cuts) | **Confirmed** | Both conditions must hold. Sequences over 5 s "might" be a risk [H] |
| 13 | HDR flash limits (missing from cuts) | **Incomplete** | The 20 cd/m2 test applies to SDR and HDR when the darker image is below 160 cd/m2. For HDR above that, a contrast ratio test applies [H] |
| 14 | "3-4 frame" light/dark cutting can break the limit (cuts) | **Needs precision** | More than six changes a second: 3 frames or fewer at 24 fps; 4 or fewer at 25 or 30 fps [arithmetic] |
| 15 | 10 LU speech over music, 15 LU over ambience; pleasing upper limits 15 and 20 (sound) | **Confirmed** | 22 listeners, German TV commentary, 9-second items. Non-experts wanted 4 LU more than experts [I] |
| 16 | EBU streaming "-23 by default, -20 to -16 interim" (sound) | **Confirmed, condition missing** | The range applies only to broadcasters who raise the level without metadata to manage playback [J]. It does not set a target for social video |
| 17 | YouTube "intro" = share still watching after 30 s (styles, story) | **Confirmed** | The page gives no 3, 5 or 8 s rule [K] |
| 18 | Late top moments: consider moving them earlier. Spikes can mean unclear (story) | **Confirmed** | [K] |
| 19 | PBS: hiding a join under B-roll is generally not transparent enough (story) | **Confirmed, soften** | "Generally" not sufficient. For joins between separate remarks PBS says to "strongly consider" a flash, wipe or other camera [L]. It is guidance for PBS producers, not a rule for all video |
| 20 | PBS: no built sentences, swapped answers or added dramatic pauses (story) | **Confirmed** | [L]. The pause rule concerns silence added after a question |
| 21 | NPR page could not be read (story, limits) | **Out of date** | A current NPR training page was readable. See section 2 |
| 22 | 548 music videos: shot 4.76 s, bar 2.30 s (styles) | **Confirmed** | [M] |
| 23 | Beat-length shots: hip-hop 73%, country 47% (styles) | **Confirmed** | 72.6 and 47.1%. Bar-length: 12.6 and 29.4% [M] |
| 24 | "Alignment scores were low (0.1-0.36)" (styles) | **Clarify** | These are shot-change **signal intensities** at bar lines, **not** the percentage of cuts on the beat. Do not present them as percentages. Only two genres were re-checked [M] |
| 25 | Slowest clean speed = timeline fps / source fps (cuts, styles) | **Confirmed** | [arithmetic]. The table is correct: 60 fps gives 40% on 24 and 50% on 30 |
| 26 | Beat length = fps x 60 / BPM (sound) | **Confirmed** | [arithmetic]. The table is correct |

**Tally: 26 checked. 19 confirmed as written or with a small scope note; 7 need correcting (5, 10, 13, 14, 16, 21, 24).** No headline number was wrong. The errors were in what was concluded from numbers.

**Important but not re-opened (budget):** Apple Podcasts -16 LKFS, EBU R 128 v5, ATSC A/85, YouTube playback at -14, WCAG flash and background-audio pages, Cornell spatial study, 2023 EEG angle study, Google ABCD, edX video study, Channel 4 and Ofcom pages, Resolve ducker values. Their status is unchanged from the original files.

## 2. New evidence for weak spots

### Cutting on action: start with a straight match
- 39 people adjusted cuts in eight film clips. Average preference was **less than one frame from a straight cut** for every cut type. The authors call the straight cut a reasonable rule of thumb, with a tolerance window around it [opened, N].
- An older animation study (8 and 9 people) found a preference for **dropping** about 180 ms, roughly four frames, not repeating action. Results varied greatly between people. Moving to a wider shot needed a larger gap [opened, F].
- **Use:** continue from the same phase of the movement. Then compare versions that drop 2 and 4 frames, especially when cutting wider. Do not teach a compulsory overlap. The newer, larger study leads.

### Where attention goes (Tim Smith)
- Viewers' attention can be moved by motion starting, a look, a pointing gesture, an off-screen sound or a change of speaker. In one example, attention moved to a speaker's expected location about 200 ms after speech began [opened, O].
- Continuity can hold when what the viewer expects is matched within a few frames after the cut [opened, O].
- **Use:** give the viewer a reason to look elsewhere, then cut and place the answer there. This supports look, sound or movement as cut triggers. It gives no frame count for J-cuts.

### Blinks (Nakano)
- 14 viewers watching silent *Mr. Bean* clips blinked together at lower-attention moments: an action ending, the main character absent, a long shot, or a similar scene repeated. Blinks were **not explicitly tied to scene breaks**. Scenery and an audio story showed no significant synchrony [opened, P].
- The effect was modest: about 12% peak overlap between viewers against about 10% by chance.
- **Use:** do not place vital information just as an action finishes. This concerns the **viewer's** blinks and does not prove Murch's advice about the actor's blinks.

### Pace and memory (Lang)
- As camera changes **within the same scene** increased from slow to very fast, arousal and memory rose [opened abstract, Q]. The authors suggest attention can rise without a large increase in load.
- **Use:** changing angle on the same subject is a low-risk way to refresh a talk or demonstration. It does not support rapid jumps between unrelated scenes. The often-repeated limit for fast, exciting material was not confirmed here.

### Panning and shutter (RED)
- Starting guide for 24 fps: a full image width should take about **7 seconds**. A 3-second example shows visible judder. High contrast makes it worse [opened, R].
- Swish pans are exempt, and brief fast pans following a subject can work. RED calls it a rough guide and says the eye decides.
- A 180-degree shutter is the usual base; wider looks smoother and smeared, narrower crisper and choppier.
- **Use when selecting:** if a scenic pan crosses the frame in under about 4 seconds, inspect it at full size. Cut around it, use it as a deliberate whip, or deliver at 50/60 fps if the source supports it. The 4 s trigger is [judgement].

### Wedding and event
- White in Revery (Kristine and Calen Rhome): group clips by part of the day, mark favourites, find the strongest moment, and open with it even if it is not first in time. They use the first 30 seconds to set the tone and build outward [opened, S]. One team's method.
- They cite films of 3-6 minutes, with a possible 10-minute upgrade. This is an example of what one team sells, not an ideal length.

### Sport
- ESPN editor Sean Quintana: start each highlight with a 3-4 s isolated shot to set it up, let the play run, add an isolated shot of about 2 s, then return quickly to live action [opened, T].
- CBS editor Fred McGraw marks the music beats and fits pictures to them [opened, T]. The article is from 2007 and covers broadcast packages.
- TGR ski editor Justin Fann sorts by day and type (action, non-action, scenic) and watches everything at least twice [opened, U].
- **Use:** set-up, complete action, reaction. This upgrades the "attempt" structure from judgement to practice from one named editor.
- A study titled "Slow motion increased perceived intent" [title only: https://pmc.ncbi.nlm.nih.gov/articles/PMC4995977] suggests slowed fouls or collisions may look more deliberate. Show real speed too.

### Vlog and YouTube
- Hayden Hillier-Smith, former Logan Paul editor: begin from the feeling the footage can create, move between emotional states, start with high energy, give effects a reason, and treat a retention dip as a clue, not a fact. He does not chase a retention percentage and rates sound above picture [opened, V]. One editor's opinion.

### Photo hold times
- One blogger timed Ken Burns films. *The Civil War*: two sections averaged **11.9 s** per image, and one ranged 6-19 s. *Prohibition*: average 11.7 s, range 7-17 s [opened, W]. Small hand count; moving clips were mixed in.
- **Use:** narrated photo films can hold far longer than 3-8 s when the voice keeps adding meaning. A music slideshow is a different job. No measured standard was found for family slideshows.

### Platform guidance
- TikTok **advert** guidance: state the proposition in the first 3 s, prioritise the hook in the first 6 s, use 9:16, at least 720p, sound, captions, and the safe zone [opened, X]. It gives no overall length on that page.
- The page also suggests 5-10 words **per second** on screen. That is too fast for comfortable reading; do not adopt it. [judgement]
- YouTube's opened page has only the 30-second intro measure. Shorts may now run up to three minutes [title only: https://support.google.com/youtube/answer/15424877?hl=en]. That is a limit, not a recommendation.
- No official Instagram figure was opened.

### Speech edits (NPR)
- Tidying stumbles is normally fine. Keep pauses that show emotion, reluctance or inability to answer. Moving or combining questions is allowed if meaning and context survive [opened, Y].
- NPR does not tidy presidential remarks. Its test: nobody interviewed should be surprised by what they hear themselves saying.

### Music under speech and fades
- 12 TV documentaries: most commentary-over-music gaps measured **10-15 LU**. German broadcasters ask for at least 7 LU generally and 16-23 LU for voice over another voice. BBC advice: lower the music by a further 4 dB [opened, Z].
- NPR training: avoid vocals and busy music under speech; let music play alone for 5-10 s to give breathing space; fade it out before an important event; shorten by whole bars [opened, AA].
- The researchers name attack, hold and release as needing future work [opened, I, Z]. NPR gives no fade length. **No proven ducking or fade time was found.**

### Dissolves, zooms and whips
No strong source with frame counts was found. All counts in `cuts.md` remain [judgement], as does the 24-frame whip example from a single tutorial.

## 3. Contradictions resolved

| Conflict | Resolution |
|---|---|
| Travel shots: draft 2-4 s; cuts 1-3 s plus scenic 4-7 s; draft montage 0.7-1.5 s | Use 1-4 s for most shots and 4-7 s for views. Under 1.5 s is a short burst, not the average |
| Photos: draft 2-3 s; styles 3-4 and 5-8 s; Burns about 12 s | Separate by job: burst 0.5-1.5 s; simple photo 3-4 s; detailed 5-8 s; narrated 6-15 s while the voice adds meaning |
| Openings: 2 s (draft), 5-15 s (story), 30 s (YouTube), 3/6 s (TikTok adverts) | Different contexts. Feed: understandable at once. Adverts: proposition by 3 s. Long YouTube: promise confirmed early, substance well before 30 s. Private film: no limit |
| Chronological event order (styles) or strongest moment first (wedding editors) | Highlight film may open on a peak. The full record stays in order |
| J/L offset: 0.3-1 s (cuts); 6-15 frames for speech, 1-2 s for ambience (sound) | Speech 0.2-0.6 s; place sound 1-2 s. Then follow the phrase. All default |
| Music gap: 15-20 dB (draft); 10-15 LU (study); 15 LU start (sound) | Start at 15 LU. 10 is the lower end for clean speech and sparse music; 20 for difficult listening |
| "Speech, then natural sound, then music" (draft) or music/place leading (sound) | Name the lead for each section. Speech leads whenever someone is saying something that matters |
| B-roll hides jumps (draft) or must not (story) | Fine for removing stumbles in one answer. Where separate statements are joined and meaning matters, signal the join |
| Exact action match (cuts) or mismatch is acceptable (styles, story) | Aim for a straight match; accept a small mismatch for the better performance |
| Cut on beat: sport editor and music videos do; other advice says do not | Fit to beats in music-led sections, with varied multiples. Never cut off the action, result or sentence to hit one |
| Reject technical faults first (draft) or protect rare moments (story) | Meaning first, technical quality as tie-breaker |

## 4. Changes to the draft skill

**C** = change, **R** = remove, **D** = keep, but label as default only.

| Section | Rule now | Action | Replacement wording |
|---|---|---|---|
| 1 | Goes from viewing clips to a recipe | C | "First decide what carries the video: speech, event, action, process, place, song or photos. Check the clips can support it. Then write one sentence: after this, the viewer will know, feel or do ___." |
| 1 table | Scenic trip: 2-4 s, "cut on phrases" | D | "Most shots 1-4 s, views 4-7 s, varied. Change on musical phrases or when the movement completes." |
| 1 table | Vlog: "B-roll over jumps" | C | "B-roll that shows what is being said; leave honest jump cuts where no relevant picture exists." |
| 1 table | Food, craft, people, history = documentary, slower | C | Split into: teaching a process; food or craft portrait; observational; narrated; interview-led. "Mix slow detail with real-time work." |
| 1 table | Family event: moments in order | C | "Full record: in order. Highlight: may open on the strongest moment, then return to order. Use only genuine reactions to that moment." |
| 1 table | Action: short shots, speed changes, strong beat | C | "Set-up (about 3-4 s), complete action at real speed, then reaction or one slow repeat. Never hide the result. Speed effects are optional." |
| 1 table | Podcast: tighten pauses | C | "Clips: remove dead air. Keep pauses that show emotion, doubt or reluctance. Long conversations keep more natural rhythm." |
| 1 table | Promotion: motion graphics, music-led | C | "Show people using it, brand early, one true claim, one clear action. For adverts only." Add a separate property row |
| 1 table | Mostly photos: 2-3 s, slow zoom | C | "Simple photo 3-4 s, detailed 5-8 s, narrated 6-15 s while the voice adds meaning. Some stay still. Move only towards, or out to, something meaningful." |
| 1 styles | Montage risk: "No story" | C | "No theme or energy curve. A montage does not need a plot." |
| 2 | Cutaway "hiding a jump" | C | "Showing what is discussed, or tidying one answer. Do not disguise separate statements as one where the meaning or the claim matters." |
| 2 | Match cut, one row | C | Split into graphic, sound and eyeline match |
| 2 | Cut on action: "making the join invisible" | C | "Makes the join less noticeable. Continue from the same phase; then try dropping 2-4 frames. A small mismatch is acceptable for a better performance." |
| 2 | Smash: "once per video at most" | D | "Default: use rarely; repetition weakens the surprise." |
| 2 | Cut order, uncredited | C | "Walter Murch's priority list: emotion, story, rhythm, eye position, screen direction, spatial continuity. Give up the last first. The percentages are his opinion, not measurements." |
| 3 | Dissolve and fade meanings | D | "Convention: dissolve suggests time or place passing; fade to black suggests an ending." |
| 3 | Zoom, whip, spin need matching speed | C | "Whips: same direction and similar speed in both shots. Added zooms or spins can work on still shots if both halves share direction and centre, and speed peaks at the join." |
| 3 | No more than two transition types | D | "Restraint default, no evidence behind the number." |
| 3 | About 1 s handles | C | "Centred transition of N frames: N/2 spare on each side. One second is a handy habit. Sped-up clips need proportionally more source." |
| 4 | 0-2 s strongest shot, no logo, no slow fade | C | "Feed default: something understandable and interesting at once. Do not spend the only payoff there. Adverts should show the brand early. Private and reflective films may open slowly." |
| 4 | "Groups of wide, medium, close, detail" | C | "A menu, not an order. Include a change or reaction." |
| 4 | "Change size or angle at each cut" | C | "Make the change clear, or make the jump deliberate. Keep direction consistent in conversations, sport and travel." |
| 4 | Fast montage 0.7-1.5 s; normal 2-3; scenic 4-6 | D | "Defaults, not research. 0.7-1.5 s suits a short burst. Mix many short shots with a few long ones and judge by median and spread." |
| 4 | "Not on every beat" | D | Add: "In music videos beat-length shots are common. Vary the multiples; never cut off an action or thought." |
| 4 | Reject blurred and shaky first | C | "Keep irreplaceable moments and useful sound first. Then reject faults and near-duplicates, keeping one alternate." |
| 5 | Slow motion needs 50/60 fps | C | "Slowest clean speed = timeline fps / source fps. 60 fps gives 40% on 24, 50% on 30. Below that, frames are invented." Add: "Also show real speed for fouls, crashes or anything judged." |
| 5 | "Viewer should not notice it"; "one or two shots per video" | D | "Restraint default. Remove the effect; if nothing is lost, leave it off." |
| 5 | Titles "long enough to read twice" | D | "Default. Test on a phone with someone who has not seen the text." |
| 7 | Entry 0.2-0.4 s | D | Label as unsourced here |
| 8 | "Speech first, then natural sound, then music" | C | "Name what leads each section. When meaningful speech is present, it leads." |
| 8 | Music 15-20 **dB** below speech | C | "Start 15 **LU** below speech, measured as loudness, not peaks. About 10 can suit clean speech and sparse music; 20 suits tutorials, older or non-native listeners and noisy speech. Avoid vocals and busy tunes. If unsure, lower it by 4 dB." |
| 8 | Speech peaks around -6 dBFS | C | "Headroom only; peaks do not set loudness. For web, about -14 LUFS integrated with true peak at or below -1 dBTP is a convention, not a published platform rule. Broadcast and podcasts follow their written specification." |
| 8 | Missing fades and ducking | C | Add: "Ducking times have no proven values. Set by ear; check that music does not pump between words." |
| 9 | Makes sense with sound off **and** picture hidden | R | "The carrier works alone: speech makes sense by ear, or action makes sense by eye. Feed clips are understandable without sound." |
| 9 | First 2 seconds would stop someone scrolling | C | "The opening suits where it is watched and keeps the title's promise. For feed clips, it is clear at once." |
| 9 | Missing checks | C | Add: "No more than three flashes in any second and no strobing red. Scenic pans do not judder. Speakers would agree the edit says what they meant. Reordered or stand-in material is disclosed where it matters. The result of every action is visible." |
| Sources | "Checked 23 December 2026" | C | "Checked 22 December 2026." |
| Sources | "Not a published standard" for music levels | C | "No universal standard. A 22-listener TV study recommends at least 10 LU over music and 15 LU over ambience." |

Unaffected here: colour section 6 (outside this check), J/L definitions, font licensing and Malayalam advice.

## 5. What stays unsupported
- Exact frame counts for dissolves, dips, whips, zooms and speed ramps.
- Ducking attack, hold and release; music fade lengths.
- Ideal shot length for travel, vlog, wedding, food or property.
- Ideal video length, and any universal hook time.
- Hold times for family photo slideshows.
- Stabilisation crop limits and motion-sickness limits for flat video.
- Whether findings from films or German TV apply to phones, Malayalam speech or social feeds.
- Whether any recipe performs better with viewers.

For these, use the default, preview it, and change it if the footage asks for something else.

## Sources opened in this pass
A https://pmc.ncbi.nlm.nih.gov/articles/PMC5849648 (last sixth unread) · B https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803 · C https://bop.unibe.ch/JEMR/article/download/2264/3460/8488 · D https://experts.illinois.edu/en/publications/action-mismatches-across-movie-edits-minimally-impact-perceived-s/ (abstract) · E https://pure.hud.ac.uk/en/publications/exploring-the-effects-of-violating-the-180-degree-rule-on-film-vi/ (abstract) · F https://experimental.psychologie.uni-mainz.de/files/2024/06/2009hecht-kalkofen.pdf · G https://cloud.wikis.utexas.edu/wiki/spaces/rtf318/pages/80022510/Murch+s+Rule+of+Six · H https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1702-3-202311-I!!PDF-E.pdf · I https://salford-repository.worktribe.com/OutputFile/1488623 · J https://knowledgehub.ebu.ch/files/live/sites/tech/files/shared/r/r128s2v2_0.pdf · K https://support.google.com/youtube/answer/9314415?hl=en · L https://www.pbs.org/standards/blogs/standards-memos/handling-quotations · M https://ar5iv.labs.arxiv.org/html/2108.00970 · N https://lup.lub.lu.se/record/cbd7788c-4320-4a5c-b0e6-e7a55742b782 (abstract) · O https://ualresearchonline.arts.ac.uk/id/eprint/21187/2/6679.pdf · P https://pmc.ncbi.nlm.nih.gov/articles/PMC2817301 · Q https://scholars.cityu.edu.hk/en/publications/the-effects-of-edits-on-arousal-attention-and-memory-for-televisi/ (abstract) · R https://www.reddigitalcinema.com/red-101/camera-panning-speed · S https://wpengine.fm.co/musicbed/filmmaking/editing/white-in-reverys-survival-guide-for-editing-wedding-films/ · T https://tvtechnology.com/news/sports-editors-make-big-league-plays · U https://tetongravity.com/story/culture/btl-tgr-editor-justin-fann · V https://podcast.creatorscience.com/hayden-hillier-smith/ · W https://charlienelsonmedia.blogspot.com/2020/02/how-long-should-picture-be-held-in.html · X https://ads.tiktok.com/help/article/creative-best-practices · Y https://www.npr.org/sections/npr-training/2025/05/29/g-s1-65686/how-to-decide-what-to-cut-or-not-in-an-interview · Z https://salford-repository.worktribe.com/OutputFile/1489990 · AA https://www.npr.org/sections/npr-training/2025/05/31/g-s1-67187/score-best-practices-for-using-music-in-audio-storytelling

Opened but no use: a RED support page (no figures) and a Whitelines snowboard page (introduction only).
