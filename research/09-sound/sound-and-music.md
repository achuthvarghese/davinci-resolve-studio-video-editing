# Sound and music

Speech, music, effects and rights.

## Decide and plan

### Decide what leads

*From `editing-craft/sound.md`, section 1. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftsoundmd)*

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

### Order of work

*From `editing-craft/sound.md`, section 2. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftsoundmd)*

1. Listen to everything raw; mark noise, level jumps, clipping and unusable words. Check whether another mic has the word.
2. Lock the speech edit. Match takes with clip gain or Level Matcher.
3. Isolate voice **only where noise masks words**.
4. Even out level (Dialogue Leveler), then EQ, then compression only if still needed.
5. Lay room tone / ambience, then natural sound, music and effects.
6. Balance by ear, then measure loudness and true peak **last**, on the bus being exported.

[practice: https://davinciresolveclub.com/voice-isolation-vs-dialogue-leveler.md (third-party guide based on the 21.1 manual)]

Order is not universal: iZotope's article uses filter > de-ess > noise reduction > compression > tone EQ [practice: https://www.izotope.com/en/learn/mixing-audio-for-video-part-3-tools-of-the-trade]. Common ground: remove rumble/noise **before** compression, because compression raises quiet noise. [judgement]
If the story is music-driven, choose music before the fine cut; if speech-driven, cut speech first. [judgement]

## Speech

### Dialogue clean-up: cautious starting values

*From `editing-craft/sound.md`, section 3. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftsoundmd)*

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

### Phone audio

*From `editing-craft/sound.md`, section 4. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftsoundmd)*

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

### Speech edits (NPR)

*From `editing-craft/fact-check.md`. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftfact-checkmd)*

- Tidying stumbles is normally fine. Keep pauses that show emotion, reluctance or inability to answer. Moving or combining questions is allowed if meaning and context survive [opened, Y].
- NPR does not tidy presidential remarks. Its test: nobody interviewed should be surprised by what they hear themselves saying.

### Speech for phones [craft]

*From `clips-and-motion/02-hooks-retention.md`. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion02-hooks-retentionmd)*

- Repair noise and echo first; then gentle high-pass, reduce muddiness, moderate compression, control harsh "s", limit.
- Check on a phone speaker at low volume, in mono, and with captions off. If a word is missed, lower music before raising voice.
- Leave short breaths and sentence pauses. Crossfade speech edits by a few milliseconds and lay room tone under gaps.

## Music

### Music under speech

*From `editing-craft/sound.md`, section 6. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftsoundmd)*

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

### Music under speech and fades

*From `editing-craft/fact-check.md`. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftfact-checkmd)*

- 12 TV documentaries: most commentary-over-music gaps measured **10-15 LU**. German broadcasters ask for at least 7 LU generally and 16-23 LU for voice over another voice. BBC advice: lower the music by a further 4 dB [opened, Z].
- NPR training: avoid vocals and busy music under speech; let music play alone for 5-10 s to give breathing space; fade it out before an important event; shorten by whole bars [opened, AA].
- The researchers name attack, hold and release as needing future work [opened, I, Z]. NPR gives no fade length. **No proven ducking or fade time was found.**

### Speech over music

*From `clips-and-motion/02-hooks-retention.md`. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion02-hooks-retentionmd)*

- Listening study recommends commentary at least **10 LU above music** and at least **15 LU above ambience**. Non-experts preferred differences 4 LU higher than experts did. [primary, abstract only] https://cris.fau.de/publications/234640600
- Default [craft]: music 12-15 LU below speech; more for dense, accented or outdoor speech. LU difference must be measured on separate stems, not guessed from fader positions.

### Choosing music

*From `editing-craft/sound.md`, section 7. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftsoundmd)*

[judgement] Write one sentence first: "The viewer should feel ___, moving from ___ to ___."
1. **Function**: carry, support, contrast, or none?
2. **Energy shape**: does it build where the film builds? Shape matters more than genre.
3. **Density**: speech needs few lead melodies and no lyrics.
4. **Tempo** as feel, not law: about 60–80 calm, 80–110 walking/warm, 110–130 energetic, above that urgent. Half-time and double-time change the feel without changing BPM.
5. **Edit points**: clear phrases, a break, a real ending.
6. **Place**: avoid stock "ethnic" shorthand; use local recorded sound, or music with a real connection.
7. **Rights** checked before cutting to it.

Test three different candidates against the same 20–30 seconds. Do not judge a track alone.

### Editing to music

*From `editing-craft/sound.md`, section 8. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftsoundmd)*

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

### Beats and music (Studio detection)

*From `travel-styles/resolve.md`, section 6. [Sources and marks](../13-evidence/sources-and-labels.md#travel-stylesresolvemd)*

1. Edit/Cut page: right-click the **music clip** > **Detect Music Beats** (20 New Features Guide) [S24]. Blackmagic's 21 Studio list and one tutorial say **Show Music Beats** [S1][S25]; it is the same feature.
2. Beat lines appear on the clip. **N** = snapping. Trim cuts to them.
- Made for beat-driven 4/4 or 3/4 music [S24]; loose or ambient music needs hand marking. It does not choose shots [S26].
- **Beat lines are not timeline markers.** No source showed a one-click conversion; treat as unverified.
- **By hand (Free):** play, tap **M**. Clip selected = clip marker; nothing selected = timeline marker [S26].
- **Music Editor (Studio)** changes song *length*, not cuts: Inspector > Audio > Music Editor > **Target Length** > Adjust, or **Live Trim**; four versions offered [S24]. 21.1 improved its choices [S13]. Use first, detect beats after `[J]`.
- Frames per beat = fps × 60 ÷ BPM. 120 BPM: 12 frames at 24, 12.5 at 25, 15 at 30. Rounding is per beat from the start; do not add up rounded steps.
- Cut on 2nd or 4th beat for places, every beat for bursts, and break the pattern every 8 beats `[J]`.

---

### Music, effects, silence [craft]

*From `clips-and-motion/02-hooks-retention.md`. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion02-hooks-retentionmd)*

- Music should mark structure: enter, change or stop with an idea. Avoid lyrics under important speech.
- One effect for one visible action. If removing it changes nothing, leave it out. No whoosh on every cut.
- Silence works before a key answer, after an emotional line, or when real sound matters. Keep room tone, so it does not seem broken.

## Effects and silence

### Cuts, effects, silence [judgement unless marked]

*From `editing-craft/sound.md`, section 9. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftsoundmd)*

- **J-cut**: next sound first, to lead into a place or answer. **L-cut**: current sound continues, for reactions or cutaways. Start at 6–15 frames for speech, 1–2 s for ambience.
- **Every audio cut**: fade 2–10 ms to stop clicks; crossfade ambience 0.25–2 s. Do not fade the first consonant or cut the last breath.
- **Room tone**: take 5–20 s of clean pause from the *same* location; avoid obvious loops.
- **Effects**: add in the order real source, weight, transition. Match distance, size and room. If an effect is noticed before the picture, lower it. Keep recreated sound honest in documentary: do not invent an event.
- **Silence**: remove music 0.5–2 s before an important line or reveal. Usually keep faint ambience; absolute zero sounds like a fault.
- **Never** make jokes or meaning depend only on stereo side or deep bass.

**Playback check**: headphones for clicks/noise; phone speaker at low volume for words; mono for disappearing sound; then once in a noisy room. If bass vanishes on a phone, add audible upper harmonics or another sound, not more bass. Ask someone who has not read the script to repeat key lines.

**Accessibility**: captions for prerecorded video are WCAG 1.2.2, **Level A**; include speaker identity and meaningful non-speech sound, not only words, and do not cover important picture. [verified: https://www.w3.org/WAI/WCAG21/Understanding/captions-prerecorded.html] Write "[thunder nearby]", not "[sound]". Correct automatic captions by hand, especially names and Malayalam/English mixing. A sound-off viewer should still understand the point. [judgement]

### Sound

*From `travel-styles/resolve.md`, section 12. [Sources and marks](../13-evidence/sources-and-labels.md#travel-stylesresolvemd)*

**Order:** clean > level > ambience > effects > music > duck.

- **Wind.** Fairlight EQ high-pass, raised until rumble drops but voice keeps body; or **Dialogue Processor > De-Rumble** (40-235 Hz) [S40]. Start 80-100 Hz speech, 150+ ambience `[J]`. Gusts: **Voice Isolation** (Studio), 70-80; lower if words break [S40][S41]. Words fully covered cannot be recovered [S40]. Voice Isolation strips ambience, so put clean ambience back underneath `[J]`.
- **Noise order:** noise reduction first in the chain [S41].
- **Ambience bed.** One 10-30 s recording per place, own track, fades 12+ frames; start it 6-12 frames before the picture cut (J-cut) `[J]`. About -30 to -24 dBFS under music, up to -18 alone `[J]`.
- **Whoosh:** loudest point on the cut, not its start; 8-15 frames, about -18 to -12 dBFS `[J]`. **Riser:** ends on the drop; 1-2 beats of silence before is stronger than more volume `[J]`. Home-made: filtered noise with a volume swell, or reversed cymbal `[J]`.
- **Ducker (Free).** Mixer > music track > Track FX > **Ducker** > **Source** = voice track. Duck Level default 2.7 dB, suggested 2-5 [S42]; travel voiceover often wants 6-10 `[J]`. Lookahead 15 ms, Rise 10, Hold 150, Recovery 750 are the manual's *screenshot* values, not advice [S42]. Pumping: more Hold/Recovery. First word lost: more Lookahead [S42].
- Older route: compressor side-chain, Send on voice, Listen on music [S43].

---

### Sound on or off

*From `clips-and-motion/02-hooks-retention.md`. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion02-hooks-retentionmd)*

- Design both: the opening should make sense muted, and captions carry speech; sound still adds meaning.
- TikTok says 90% of users call sound vital to its experience (Kantar for TikTok, US, 2021). Survey opinion, not playback measurement. [primary] https://ads.tiktok.com/business/library/Creative_Codes_ENG.pdf

---

## Rights

### Music rights in plain words (not legal advice)

*From `editing-craft/sound.md`, section 10. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftsoundmd)*

- A track normally has **two** works: the composition and the recording. [verified: https://www.copyright.gov/circs/circ56a.pdf] So using an original recording generally needs both permissions; making your own **cover** avoids the old recording, not the songwriter's rights. [judgement; the circular does not discuss video sync]
- **Claim is not a strike.** A Content ID claim may block, monetise or track; a strike follows a valid removal request. [verified: https://support.google.com/youtube/answer/7002106?hl=en]
- **YouTube Audio Library**: standard-licence tracks need no credit; Creative Commons tracks do. Partner Program members may monetise. YouTube says downloaded library tracks will not be claimed. The page is silent on use elsewhere, so do not assume it for Reels/TikTok. [verified: https://support.google.com/youtube/answer/3376882?hl=en]
- "Free" or "royalty-free" can still be claimed. Music safe in a Short may not be safe in a longer video. [verified: https://support.google.com/youtube/answer/15577610]
- **Creative Commons**: read the exact licence. **ND cannot be synced to video**; give credit and name the licence. [verified: https://creativecommons.org/about/arts-culture/arts-culture-resources/legalmusicforvideos/] NC is unsafe for monetised or client work; SA may affect how the video is licensed. [judgement]
- **TikTok**: businesses must use the Commercial Music Library for commercial activity, including organic posts and branded content. [verified: https://ads.tiktok.com/help/article?aid=10005905]
- **Meta**: guidance allows no fixed "safe seconds"; more full-length music raises the risk of muting/blocking. Its Sound Collection is for Facebook and Instagram. [verified: https://about.instagram.com/blog/announcements/updates-and-guidelines-for-including-music-in-video (2020; check current terms)]
- **Paid licensing services**: check platforms, client/ads use, territory, term, whether published videos stay covered after cancelling, and claim clearance. [judgement]
- Keep a record: title, artist, source URL, licence text/PDF, date, account, permitted platforms, credit line. Music added inside an app is licensed for that app's rules, not for a file exported elsewhere. [judgement]
