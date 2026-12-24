# Sound and music in video editing: research findings

> First research notes. Corrections are in `fact-check.md` and the three `guide-` files; where they differ, those are right.
Checked 22 Dec 2026. Target: DaVinci Resolve Studio 21.x on a Mac.

**Labels.** [verified: URL] = the page was opened and says this (read through a summarising fetch tool, not line by line). [practice: URLs] = practitioners' advice. [judgement] = editing reasoning, not sourced; adjust by ear. Nothing here has been tested on real footage.

## 1. Decide what leads
At any moment one layer leads; everything else makes room for it. [judgement]

| Layer | Job | Typical mistake |
|---|---|---|
| Speech | Meaning | Masked by music, or over-cleaned |
| Natural sound (waves, engine, footsteps, market) | Proof of place, texture | Deleted because music was added |
| Ambience / room tone | Hides cuts, joins shots | Drops to digital zero between clips |
| Effects | Weight, direction, attention | A whoosh on every cut |
| Music | Emotion, momentum, structure | Wall-to-wall |
| Silence / near-silence | Emphasis, breath, reset | Accidental, so it feels like a fault |

| Video | Leads | Support | Avoid |
|---|---|---|---|
| Travel, no narration | Music and natural sound take turns | Place ambience under every scene | Muting all camera sound |
| Travel, narrated | Narration | Natural sound in the gaps | Lyrics under narration |
| Documentary | Speech, then actuality | Sparse music, room tone | Music telling viewers what to feel in every scene |
| Interview | Speech | Room tone; music at opening, chapter breaks, end | Rhythmic music under the full answer |
| Tutorial | Speech | Real clicks/tool sounds; little or no music | Music during hard steps |
| Event | Speeches, applause, music | Crowd bed across cuts | Cutting applause dead |
| Promo | Music or voice, chosen first | Designed effects on a few key moments | Everything loud all the time |
| Clips / Shorts | First spoken words | Light bed, few effects | Slow music intro; meaning that needs sound |

All [judgement]. Avoiding constant music is also [practice: https://www.premiumbeat.com/blog/how-to-edit-a-film-to-music-without-it-becoming-a-music-video].

## 2. Order of work
1. Listen to everything raw; mark noise, level jumps, clipping and unusable words. Check whether another mic has the word.
2. Lock the speech edit. Match takes with clip gain or Level Matcher.
3. Isolate voice **only where noise masks words**.
4. Even out level (Dialogue Leveler), then EQ, then compression only if still needed.
5. Lay room tone / ambience, then natural sound, music and effects.
6. Balance by ear, then measure loudness and true peak **last**, on the bus being exported.

[practice: https://davinciresolveclub.com/voice-isolation-vs-dialogue-leveler.md (third-party guide based on the 21.1 manual)]

Order is not universal: iZotope's article uses filter > de-ess > noise reduction > compression > tone EQ [practice: https://www.izotope.com/en/learn/mixing-audio-for-video-part-3-tools-of-the-trade]. Common ground: remove rumble/noise **before** compression, because compression raises quiet noise. [judgement]
If the story is music-driven, choose music before the fine cut; if speech-driven, cut speech first. [judgement]

## 3. Dialogue clean-up: cautious starting values

| Step | Start | Stop when | Evidence |
|---|---|---|---|
| High-pass | 60–90 Hz; a little higher for thin phone audio | Voice loses body | [practice: iZotope link above]; phone note [judgement] |
| Voice Isolation | Lowest amount that uncovers words. 70–80 is reported as Blackmagic's natural-sounding range; do not start at 100 | Watery/robotic tone, clipped word ends | [practice: davinciresolveclub link above] |
| Presence / mud EQ | Cut 1–3 dB around 200–400 Hz if boomy; lift 1–2 dB around 2–4 kHz if dull | Harsh on phone speaker | [judgement] |
| De-ess | Work in 3–8 kHz, a few dB only on "s" | Lisping | Range [practice: iZotope]; amount [judgement] |
| Compression | 3:1, 20 ms attack, 150 ms release, at most ~6 dB reduction | Breaths/noise pump | [practice: iZotope] |
| Limiter | Safety only, ceiling at or below -1 dBTP | It works constantly | [judgement] |

- Compare with bypass **at matched volume**; louder always seems better. [judgement]
- Use different settings per location, not one for the whole film. Turn off Lift Soft Dialogue if breaths surge. [practice: davinciresolveclub link above]
- Do not stack Voice Isolation, a denoiser and a gate by default. [judgement]
- Keep some natural background: total removal makes cuts and faces feel detached. [judgement]
- Do not use voice isolation on singing, crowds or places whose sound *is* the content. [judgement]

## 4. Phone audio

| Problem | What to do | Limit |
|---|---|---|
| Wind gusts | High-pass, isolation, another take, narration, or music | Best prevented; gusts are listed as not fixable in post [verified: https://rode.com/blog/all/what-sound-can-and-can-t-you-fix-in-post] |
| Clipping | De-clip lightly, shorten, replace, subtitle | Lost waveform does not return; lowering gain does not repair it [verified: same RODE page] |
| Steady hiss/hum | EQ or denoiser usually helps | Sudden traffic, clatter or chat is much harder [verified: same RODE page] |
| Distant, echoing voice | Mild isolation; do not over-brighten; subtitle | Mic distance cannot be undone. Next time put the phone/mic near the mouth [judgement] |
| Auto gain (noise swells in pauses) | Split at swells, clip gain, steady ambience bed; compress less | Compression repeats the fault [judgement] |
| Variable frame rate (VFR): stutter or drift | **Diagnose**: check sync at start and end. If drift grows, make a constant-rate *copy* (e.g. ProRes 422) and relink; never replace the original | Resolve users report VFR trouble and success with converting [practice: https://forum.blackmagicdesign.com/viewtopic.php?p=1138018]. That thread is about stutter; drift advice is [judgement] |

A constant offset is a sync error, not drift: slip the audio. Transcode only when there is a symptom. [judgement]
**iPhone spatial audio:** Resolve 21.2.1 fixed clips importing as four mono tracks, and muting of tracks holding them. On 21.1.1, check Clip Attributes and listen to every channel. [verified: https://www.mixonline.com/technology/news-products/davinci-resolve-21-update-extends-audio-features]

## 5. Levels and loudness

| Unit | Meaning | Use |
|---|---|---|
| dBFS (sample peak) | Highest stored sample | Editing headroom |
| dBTP (true peak) | Estimated peak between samples after playback/encoding | Final ceiling |
| LUFS = LKFS | Loudness over time; "integrated" = whole programme | Final delivery |
| LU | A difference in loudness; 1 LU = 1 dB of gain | Speech-to-music gap |

"-14 dB" with no unit is meaningless. Two files with equal peaks can differ greatly in loudness.

| Destination | What is **published** | Status |
|---|---|---|
| YouTube | Help describes Stable volume and Voice boost but gives **no LUFS number** [verified: https://support.google.com/youtube/answer/16619284?hl=en] | -14 LUFS playback is **measured** with Stats for Nerds [practice: https://productionadvice.co.uk/youtube-music/] |
| Instagram, TikTok, Facebook | No official LUFS figure found | Treat any quoted number as third-party |
| Apple Podcasts | -16 LKFS ±1 dB, true peak ≤ -1 dBFS [verified: https://podcasters.apple.com/support/audio-requirements] | Official |
| EBU R 128 v5 | -23.0 LUFS (±1.0 LU where exact is impractical, e.g. live), ≤ -1 dBTP in production [verified: https://tech-qual.ebu.ch/files/live/sites/tech/files/shared/r/r128v5_0.pdf] | European broadcast |
| EBU streaming supplement v2 | -23 by default; -20 to -16 as an interim range [verified: https://knowledgehub.ebu.ch/files/live/sites/tech/files/shared/r/r128s2v2_0.pdf] | Broadcasters' streams, not social rules |
| ATSC A/85:2026 | -24 LKFS when nothing else is agreed, about ±2 dB, below -2 dBTP; long-form measured on dialogue, short-form on full mix [verified: https://www.atsc.org/wp-content/uploads/2026/07/A85-2026-07.pdf] | US TV. Streaming annex exists but was not readable |
| AES TD1008 | -18 LUFS speech/mixed, -16 music [practice: https://productionadvice.co.uk/td1008/] | Recommendation for audio streaming; secondary source |

**What to export** [judgement]
- YouTube, Shorts, Reels, TikTok, Facebook: one master around **-14 LUFS integrated, true peak ≤ -1 dBTP**. This is a practical convention, **not a platform rule**.
- If reaching -14 needs heavy limiting, accept -16 to -18. A quiet travel film may stay quieter.
- Podcast version: -16 ±1. Broadcast: follow the client's written spec.
- Never add gain to an already loud file to "beat" normalization.
- Working level: speech peaks roughly -10 to -6 dBFS. One Resolve trainer mixes to -4 dB peaks and -14 LKFS for social [practice: https://larryjordan.com/articles/optimizing-dialog-for-quality-and-levels-in-davinci-resolve/].

## 6. Music under speech
- TV listening study, 22 normal-hearing people: at least **10 LU** between commentary and music, at least **15 LU** between commentary and ambience; upper "pleasing" limits 15 and 20. Non-experts wanted about 4 LU **more** separation than experts. Preferences varied widely. [verified: https://salford-repository.worktribe.com/OutputFile/1488623]
- Voice over another voice (translation, crowd speech): at least **20 LU**. Listeners aged 57–75 had a median preference of 24 LU, versus 14.7 for engineers; only 12 analysed. [verified: https://salford-repository.worktribe.com/OutputFile/1486952]
- WCAG 1.4.7: background at least **20 dB** below speech, or absent, or can be turned off. It is **AAA** and covers prerecorded **audio-only** speech, so for video it is a useful goal, not a legal/AA requirement. One- to two-second sounds are excepted. [verified: https://www.w3.org/WAI/WCAG22/Understanding/low-or-no-background-audio]
- BBC-linked audibility project: many problems start at recording, not only with music; viewers noticed when background was lowered. No dB figure in the account opened. [verified: https://ips.org.uk/2011/03/vlvs-audibility-of-speech-on-television-project/]

**Rule** [judgement built on the above]: start music **15 LU** below speech. Use 20 for tutorials, older or non-native listeners, accents, noisy recordings or lyrics. Go nearer 10 only for sparse instrumental music and clean speech. Editors know the words already, so if unsure, lower it. Loudness gap alone is not enough: dense music at 1–4 kHz still masks consonants, so choose sparser music before adding EQ.

**Ducking**

| Setting | Resolve Ducker value shown | Gentler narration start [judgement] |
|---|---|---|
| Duck amount | 2.7 dB; 2–5 suggested | Set the base level first, then duck 3–6 |
| Lookahead | 15 ms | 50–200 ms if available |
| Rise (attack) | 10 ms | 100–300 ms |
| Hold | 150 ms | 300–800 ms, to bridge breaths |
| Recovery (release) | 750 ms | 800–1500 ms |

Resolve column [verified: https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_19_New_Features_Guide.pdf]. A third-party guide says the four timings are screenshot examples, not stated defaults: read the plugin itself. The voice-over-voice study names attack/release as needing more research, so treat **no timing value as proven**. For few speech sections, hand keyframes sound more intentional. [judgement]

## 7. Choosing music
[judgement] Write one sentence first: "The viewer should feel ___, moving from ___ to ___."
1. **Function**: carry, support, contrast, or none?
2. **Energy shape**: does it build where the film builds? Shape matters more than genre.
3. **Density**: speech needs few lead melodies and no lyrics.
4. **Tempo** as feel, not law: about 60–80 calm, 80–110 walking/warm, 110–130 energetic, above that urgent. Half-time and double-time change the feel without changing BPM.
5. **Edit points**: clear phrases, a break, a real ending.
6. **Place**: avoid stock "ethnic" shorthand; use local recorded sound, or music with a real connection.
7. **Rights** checked before cutting to it.

Test three different candidates against the same 20–30 seconds. Do not judge a track alone.

## 8. Editing to music
Maths: **frames per beat = fps x 60 / BPM**; a 4/4 bar = 4 beats; a common phrase = 4 or 8 bars (listen, do not assume).

| BPM | 24 fps beat / bar | 25 fps | 30 fps |
|---|---|---|---|
| 80 | 18 / 72 | 18.75 / 75 | 22.5 / 90 |
| 100 | 14.4 / 57.6 | 15 / 60 | 18 / 72 |
| 120 | 12 / 48 | 12.5 / 50 | 15 / 60 |
| 128 | 11.25 / 45 | 11.72 / 46.88 | 14.06 / 56.25 |

For 23.976 and 29.97 use the exact rate. Calculate beat *n* from the first downbeat (offset + n x frames per beat), then round **once**. Adding rounded beats drifts. Live or older music changes tempo: tap markers by ear.

**Hierarchy**: phrase starts for scene changes; downbeats for important shots; ordinary beats for occasional accents. [judgement]
**Vary it**: equal shot lengths become predictable; vary length and use secondary beats [practice: https://nofilmschool.com/2014/09/larry-jordan-teaches-us-how-create-video-montage-set-music]. Reserve exact hits for key moments; a few frames before or after can feel more organic [practice: PremiumBeat link, section 1].
**Do not cut on the beat when** an action is unfinished, someone is mid-thought, a face is still changing, the viewer needs reading time, or the last three cuts already hit. An action *inside* a shot landing on the beat is often better than a cut. [judgement]

**Shortening music** [judgement]
1. Keep the real opening and **real ending**; remove whole phrases from the middle.
2. Join at matching downbeats with the same chord and similar density.
3. Start with a 10–50 ms crossfade on a drum hit, longer on sustained sound. Hide a weak join under speech or a strong natural sound.
4. Place the ending first: align the final hit with the last image, then build backwards.
5. Let reverb ring. A long fade in mid-phrase is the last choice.
6. Listen across the join with eyes closed.

## 9. Cuts, effects, silence [judgement unless marked]
- **J-cut**: next sound first, to lead into a place or answer. **L-cut**: current sound continues, for reactions or cutaways. Start at 6–15 frames for speech, 1–2 s for ambience.
- **Every audio cut**: fade 2–10 ms to stop clicks; crossfade ambience 0.25–2 s. Do not fade the first consonant or cut the last breath.
- **Room tone**: take 5–20 s of clean pause from the *same* location; avoid obvious loops.
- **Effects**: add in the order real source, weight, transition. Match distance, size and room. If an effect is noticed before the picture, lower it. Keep recreated sound honest in documentary: do not invent an event.
- **Silence**: remove music 0.5–2 s before an important line or reveal. Usually keep faint ambience; absolute zero sounds like a fault.
- **Never** make jokes or meaning depend only on stereo side or deep bass.

**Playback check**: headphones for clicks/noise; phone speaker at low volume for words; mono for disappearing sound; then once in a noisy room. If bass vanishes on a phone, add audible upper harmonics or another sound, not more bass. Ask someone who has not read the script to repeat key lines.

**Accessibility**: captions for prerecorded video are WCAG 1.2.2, **Level A**; include speaker identity and meaningful non-speech sound, not only words, and do not cover important picture. [verified: https://www.w3.org/WAI/WCAG21/Understanding/captions-prerecorded.html] Write "[thunder nearby]", not "[sound]". Correct automatic captions by hand, especially names and Malayalam/English mixing. A sound-off viewer should still understand the point. [judgement]

## 10. Music rights in plain words (not legal advice)
- A track normally has **two** works: the composition and the recording. [verified: https://www.copyright.gov/circs/circ56a.pdf] So using an original recording generally needs both permissions; making your own **cover** avoids the old recording, not the songwriter's rights. [judgement; the circular does not discuss video sync]
- **Claim is not a strike.** A Content ID claim may block, monetise or track; a strike follows a valid removal request. [verified: https://support.google.com/youtube/answer/7002106?hl=en]
- **YouTube Audio Library**: standard-licence tracks need no credit; Creative Commons tracks do. Partner Program members may monetise. YouTube says downloaded library tracks will not be claimed. The page is silent on use elsewhere, so do not assume it for Reels/TikTok. [verified: https://support.google.com/youtube/answer/3376882?hl=en]
- "Free" or "royalty-free" can still be claimed. Music safe in a Short may not be safe in a longer video. [verified: https://support.google.com/youtube/answer/15577610]
- **Creative Commons**: read the exact licence. **ND cannot be synced to video**; give credit and name the licence. [verified: https://creativecommons.org/about/arts-culture/arts-culture-resources/legalmusicforvideos/] NC is unsafe for monetised or client work; SA may affect how the video is licensed. [judgement]
- **TikTok**: businesses must use the Commercial Music Library for commercial activity, including organic posts and branded content. [verified: https://ads.tiktok.com/help/article?aid=10005905]
- **Meta**: guidance allows no fixed "safe seconds"; more full-length music raises the risk of muting/blocking. Its Sound Collection is for Facebook and Instagram. [verified: https://about.instagram.com/blog/announcements/updates-and-guidelines-for-including-music-in-video (2020; check current terms)]
- **Paid licensing services**: check platforms, client/ads use, territory, term, whether published videos stay covered after cancelling, and claim clearance. [judgement]
- Keep a record: title, artist, source URL, licence text/PDF, date, account, permitted platforms, credit line. Music added inside an app is licensed for that app's rules, not for a file exported elsewhere. [judgement]

## 11. Resolve tools

| Tool | Introduced / documented | Edition | Use and caution |
|---|---|---|---|
| Voice Isolation | 18.1 [a] | Studio [b] | Section 3 |
| Dialogue Leveler | 18.1 [a] | Free and Studio [b] | Level riding; not noise removal |
| Dialogue Separator | 19 guide [c] | Studio [b] | Separate dialogue/background/ambience levels. Guide: mono only; split stereo to dual mono |
| Music Remixer | 19 guide [c] | Studio [b] | Vocals, drums, bass, guitar, other. Lower vocals under speech; does not change rights |
| Ducker | 19 guide [c] | Not marked Studio; unconfirmed | On the **music** track; choose dialogue as Source |
| IntelliTrack panning | 19 [c] | Studio [c] | Automatic pan; rarely needed for phone video |
| Music Editor | 20 [d] | Studio [b] | Set target length, compare up to four versions. 21.1 improved repetition and choices [e] |
| Detect / Show Music Beats | 20 [d] | Studio [b] | Right-click audio clip; snap to markers. 4/4 and 3/4 only: verify the downbeat |
| Dialogue Matcher | 20 [d] | Studio [b] | Capture profile from a good clip, apply to another: tone, level, room |
| Audio Assistant | 20 [f] | Studio [b] | Rough mix only. Users report reordered tracks and incomplete undo: **duplicate the timeline first** [g] |
| Remove silences, checkerboard dialogue, 6-band clip EQ, Level Matcher, Chain FX | 20 [f] | Not marked on page | Review every removed pause |
| Speech Generator | 21 [h] | Studio [b] | Disclose synthetic voice; use a real person's voice only with consent |
| Folder tracks, sub-frame audio keyframes | 21 [h] | Not marked | Organisation, precise fades |
| Normalize audio by script | 21.1 [e] | Scripting needs Studio [e] | Clip matching, not a finished mix |

[verified] sources: [a] https://www.blackmagicdesign.com/media/partial/release/20221111-01 · [b] https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf · [c] 19 guide, section 6 · [d] https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf · [e] https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/ · [f] https://www.blackmagicdesign.com/us/support/content/readme/a6e2bbb59c294d728d131fa21d18676b · [g] user reports, https://forum.blackmagicdesign.com/viewtopic.php?p=1140172 · [h] https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf

**Track layout** [judgement]: A1 Speech A, A2 Speech B/voice-over, A3 Natural sound, A4 Ambience, A5 Effects, A6 Music A, A7 Music B. Put Voice Isolation on a clip or speech track, never on Main.

**Loudness check** [practice: https://davinciresolveclub.com/davinci-resolve-audio-levels-lufs.md]
1. Fairlight: meter the same Main bus that will be exported. Project default target is reported as -23, so change it for social work.
2. Turn on Lock Metering to Transport; reset; play the **whole** programme without jumping.
3. Read Integrated and maximum True Peak.
4. Adjust bus gain; use the limiter only for stray peaks. On Deliver, *Normalize to Standard* scales level; *Optimize to Standard* brings loudness into range under a peak ceiling.
5. Export, re-import the file to a clean bus and measure again.

**Clip versus programme**: Normalize Audio Levels makes clips a consistent starting point. Normalizing all layers to the same loudness destroys the speech/music balance.

## 12. Corrections to the current drafts
1. **"Music 15–20 dB below speech"**: keep as a cautious start, but state it in **LU**, measured on each layer, not on peaks. Evidence supports 10–15 for pleasing commentary/music, 15–20 for ambience, 20 as an accessibility goal. "Not a published standard" is no longer quite right: published studies exist, though no universal standard does.
2. **"Speech peaks around -6 dBFS"**: valid as headroom, but it does not set loudness. Add an integrated target and explain dBFS/dBTP/LUFS.
3. **"Speech first, then natural sound, then music"**: true for speech-led work only; music or natural sound may lead a travel sequence.
4. **Normalize Audio Levels**: say it evens clips and is not the final loudness step.
5. **Script table, Normalize audio (21.1)**: confirmed.
6. **"Later versions... not needed for a first video"**: qualify. 21.2.1 fixes iPhone spatial-audio import, Music Editor on very short clips, and ripple-deleting silence with overlapping transitions (Mix link, section 4). Back up before updating.
7. **Subtitles from speech**: add "Studio".
8. Add missing topics: room tone, clean-up order, VFR diagnosis, mono/phone check, captions for non-speech sound, music record keeping.
9. "Fairlight EQ and automation cannot be scripted" was **not checked** here.

## 13. Popular claims that did not hold up
- "YouTube officially requires -14 LUFS." No number on the help page opened; -14 is a consistent measurement.
- "Instagram/TikTok publish -14 (or another value)." No official figure found; absence of evidence, not proof.
- "WCAG requires 20 dB in all videos." It is AAA and audio-only.
- "Music must always be 20 dB down." Listeners' preferences vary; 10–15 LU was acceptable for music in one study.
- "Under 10/15/30 seconds is legal." The platform pages opened give no such safe length.
- "Giving credit makes it legal." Credit fulfils a licence that asks for it; it does not create one. [judgement]
- "A claim is a strike." Different processes.
- "Every cut should hit the beat." Practitioners advise against it.
- "AI can repair any phone recording." Clipping and gusts remain largely unrecoverable.
- "One-click Audio Assistant finishes the mix." Blackmagic calls it a finished mix; user reports disagree.

## 14. Weak spots
- Ducking times, tempo feel, fade lengths and most creative rules are judgement. Phone distance and auto-gain advice has no source here.
- Speech/background studies used TV material and small groups, not phone speakers or Malayalam speech.
- Not readable: current Fairlight manual (fetch failed); A/85 streaming annex, and most Fairlight pages of the 20 and 21 guides (text cut off); Netflix specification (redirect not followed). Instagram's page dates from 2020. TikTok's page does not address off-platform use.
