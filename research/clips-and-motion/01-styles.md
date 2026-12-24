# Editing styles for YouTube, Shorts, Reels, TikTok and clipping

Research date: 2026-12-22. Excludes travel films, colour theory, general cutting theory.

## How to read this file

- **[primary]** official page, or the creator/editor/researcher describing their own work. **[secondary]** press or a write-up about someone else. **[opinion]** vendor or unsourced article.
- **[craft]** = the researcher's own suggestion. **No source.** Use as a starting default, test on the footage, never quote as a finding.
- Pages were read through a tool that returns extracts, some from stored copies. Re-check wording before quoting it. No videos were watched; named examples come from what the cited page says.
- **Limit:** the page-reading budget ran out at 31 pages. Section 7 lists pages found but not opened. Styles marked "weak" have little or no opened evidence.

---

## 1. Findings that should drive the skill

1. **Source quality of the moment beats decoration.** The Diary of a CEO trailer editor works in text first: about 2 h of podcast -> about 1 h of good soundbites -> transcript -> story written in a document -> 90 s edit. [secondary] https://callummcdonnell.substack.com/p/meet-the-viral-editor-behind-steven
2. **Slower is a real option.** MrBeast said on 2024-03-03 he had slowed videos and let scenes breathe, and called the "ultra fast paced/overstim" era ineffective. Tubefilter counted 38 cuts in a mid-video minute of a March 2023 video against 23 in a 2024 one, and says it cannot confirm the change caused the view growth. [secondary] https://tubefilter.com/2024/03/04/mrbeast-editing-style-number-of-cuts-per-video/
   - 23 cuts/min is still about one every 2.6 s. "Slower" is relative. (Arithmetic from the same count.) One minute from each of two videos is a tiny sample.
3. **Looking templated is now a monetisation risk on YouTube.** Policy text targets content that "looks like it's made with a template", image slideshows, and templated storylines with minimal narrative. The same intro/outro is fine if the main content differs. [primary] https://support.google.com/youtube/answer/1311392?hl=en -> *The skill should vary structure per video, not only swap text in one template.* [craft]
4. **Captions or a border do not make someone else's clip original on Instagram.** [primary] https://creators.instagram.com/blog/rewarding-original-creators-on-instagram
5. **AI cannot reliably pick the best podcast moment.** Best trained model hit rate 0.490; zero-shot GPT-4o 0.265, Gemini 0.327 (text only). [primary] https://arxiv.org/html/2505.19429v2 -> *Offer several candidates and let a person choose.* [craft]
6. **Resolve 21.1 can be driven by code for much of this.** It added a native MCP server, and API functions for multicam, SmartSwitch, transcription with speaker and timing data, transitions and render presets. Advanced scripting now needs Studio; Python 2 is gone. [secondary] https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/

---

## 2. Style taxonomy (24)

Difficulty 1-5 is [craft]. "Build" lines are [craft] unless a source is given. Resolve function names in Build lines were not verified against the 21 manual.

### A. Speech-led

**1. Single-moment podcast/interview clip**
- Needs: clean speech, one self-contained idea. Recognised by: one speaker or exchange, captions, no narrator.
- Pace/length: 30 expert examples ran 11-51 s, mean 27.2 s; all five interviewed creators used one moment, not several. [primary] https://arxiv.org/html/2311.05867v2
- Type/graphics: captions, reframing, B-roll, reaction shots, logo; transitions used to hide jump cuts. Sound: fitting music under speech. Viewers said speaker-focused framing, motion captions and fitting music helped attention. [primary] same URL
- Build: transcript -> choose -> remove filler -> punch-ins on jump cuts -> 9:16 -> captions. Difficulty 2.
- Wrong when: the point depends on earlier context ("here", "them" confused new viewers, same URL).

**2. Cinematic podcast trailer**
- Needs: long multicam interview, emotional range, B-roll, music. Recognised by: several hooks, reactions, on-screen text, music that "drops in and dips out", about 1.5 min, complete arc. [secondary] https://www.journalism.co.uk/doacs-anthony-smith-on-creating-podcast-trailers/
- Structure: Hook, Lesson, Emotional Rollercoaster, Cliffhanger. [secondary] https://callummcdonnell.substack.com/p/meet-the-viral-editor-behind-steven
- Conflict: PodReels listeners found a 1 min 54 s teaser too long (https://arxiv.org/html/2311.05867v2) while DOAC succeeds near 90 s. Difference may be production quality or fame; not established.
- Difficulty 4. Wrong when: conversation is flat, or cuts would change the speaker's meaning. Example: Diary of a CEO trailers, Anthony Smith (links above).

**3. Minimal / static talking head**
- Needs: a strong speaker, good light and audio. Recognised by: one shot, few or no cuts, little text. Described as current by a vendor list. [opinion] https://www.opus.pro/blog/editing-aesthetics-dominating-short-form-2026
- Evidence: in 6.9 million edX viewing sessions, informal talking heads and shorter videos were more engaging than polished lectures. Education setting, 2014; not social feeds. [primary] https://pg.ucsd.edu/publications/edX-MOOC-video-production-and-engagement_LAS-2014.txt
- Build: remove dead air only, light punch-in at topic changes, small captions. Difficulty 1. Wrong when: delivery is weak, or the topic needs to be shown.

**4. High-density caption talking head ("Hormozi" type)**
- Needs: punchy speech. Recognised by: large bold word-by-word captions with highlighted keywords, frequent punch-ins, sound effects [craft].
- Status: heavily offered as a preset by caption vendors (search listings only). "Dated" claims come from vendors with something to sell; no independent data found.
- Difficulty 2. Wrong when: serious, premium or emotional material.

**5. Minimal premium captions**
- Recognised by: small, one or two weights, phrase-level, lots of space, one accent [craft]. Evidence: weak, no primary source opened.
- Build: 2-6 words per phrase, short fade, no bounce, no emoji. Difficulty 2. Wrong when: noisy backgrounds make small text unreadable.

**6. Commentary / opinion**
- Needs: a script or strong take, plus evidence such as screenshots and clips. Recognised by: host or voice, quoted evidence, zooms into sources [craft].
- Rules: critical review and edited footage with added storyline and commentary are listed as acceptable reuse. [primary] https://support.google.com/youtube/answer/1311392?hl=en
- Difficulty 2-3. Wrong when: the borrowed clip carries the video and the comment is thin.

**7. Reaction / split-screen / green-screen explain**
- Needs: a source video or image plus a real reaction track, separately recorded. Recognised by: stacked or picture-in-picture layout, or presenter in front of a changing visual.
- Rules: reaction videos that comment on the original are listed as acceptable. [primary] https://support.google.com/youtube/answer/1311392?hl=en Fair use is still a separate question (section 4).
- Pace: a vendor says swap the green-screen visual every 4-6 s, unsourced. [opinion] https://www.opus.pro/blog/editing-aesthetics-dominating-short-form-2026
- Difficulty 2. Wrong when: silent watching, or source fills the screen untouched.

### B. Story and explanation

**8. Host-led visual journalism (Johnny Harris type)**
- Needs: script, field or desk footage, maps, documents. Recognised by: host as guide, maps as argument, textures and archive [craft for texture].
- Tools: he uses the GEOlayers plug-in for After Effects for maps. [primary] https://aescripts.com/learn/how-johnny-harris-makes-maps
- Work split: for *Borders* he researched for "months and months" before travel and had a small team. [primary] https://www.storybench.org/?p=12011
- Build: map stills or GeoJSON rendered in Python, camera moves in Fusion. Difficulty 5. Wrong when: there is no research or story question.

**9. Newsroom explainer (Vox type)**
- Needs: locked script, evidence for every claim. Recognised by: evidence shown on screen, designed type, 12 fps feel.
- Process: Estelle Caswell spends most time before the script is locked, chooses archive and evidence over abstract decoration, and says her job is "to tell a story", not "to decorate a video". [primary] https://www.schoolofmotion.com/blog/estelle-caswell-vox-podcast
- Look recipe: 12 fps graphics inside a 24 fps edit; rough-edge lower third opened in jagged skipped frames; 5-6 textures with 2-3 appearing per second; edge-only blur and chromatic aberration. This is an outsider's recreation. [secondary] https://www.premiumbeat.com/blog/replicating-vox-motion-graphic/
- Difficulty 4. Wrong when: footage is already strong and needs no diagram. Example: Vox *Earworm* (link above).

**10. Archival / found-material story**
- Needs: usable old footage, papers, charts with rights cleared. Recognised by: period documents, animated photos, sources listed.
- Process: Phil Edwards looks for one "Rosetta stone" source, uses public-domain reports and footage, about one week for research and writing then about five days to produce, 9-15 min videos. [secondary] https://theexplainers.substack.com/p/making-the-trivialnontrivial-how
- Build: scan clean-up, slow push, 2.5D cut-outs, highlight lines. Difficulty 3. Wrong when: rights are unknown.

**11. Business documentary (Magnates Media type)** - weak
- Recognised by: narrator, stills in 3D space, dramatic score, cliffhangers [craft]. Many tutorials and freelancers sell this look, so it is widely copied (search listings only); no interview with its makers was found.
- Difficulty 4-5. Wrong when: story has no conflict or stakes. Risk: copied look plus generic script meets the "template" description in YouTube policy.

**12. Faceless narration**
- Needs: original script and voice, relevant visuals. Recognised by: no host.
- Risk: slideshows and templated stories with minimal narrative are named as violations; AI personas posing as experts on health, law, money or politics are demonetised. [primary] https://support.google.com/youtube/answer/1311392?hl=en ; [secondary] https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/
- Difficulty 2 to do, 4 to do well. Wrong when: only stock footage and generic voice are available.

**13. Map / data explainer**
- Needs: a sourced dataset or route. Recognised by: the chart or map carries the argument, one change at a time [craft].
- Tools: GEOlayers for maps (style 8). Python rendering with alpha, then Resolve [craft]. Difficulty 3-4. Wrong when: only one number matters; use a title card.

**14. News / explainer vertical**
- Needs: verified facts, presenter, source visuals. Recognised by: claim first, presenter, screenshot or clip as proof [craft].
- TikTok ad guidance: proposition in the first 3 s, hook in the first 6 s. Written for adverts, not news. [primary] https://ads.tiktok.com/resources/help/article/creative-best-practices?lang=en
- Difficulty 2. Wrong when: story is unverified. Nieman Lab 2026 articles were found but not opened.

**15. Listicle / ranking**
- Needs: comparable items. Recognised by: numbers, repeated card design [craft]. Evidence: weak.
- Related device: "staircase storytelling", escalating stakes such as rising prices, described by former MrBeast editor Trey Yates. [primary quote in secondary article] https://passionfru.it/?p=54202
- Difficulty 1-2. Wrong when: items do not build. Template risk is high.

**16. Before / after, process**
- Needs: matched framing of start and end. Recognised by: result teased, process compressed, reveal [craft]. Evidence: weak. Difficulty 1. Wrong when: the change is small or the angles do not match.

### C. Energy and entertainment

**17. Challenge / high-retention**
- Needs: a clear goal, stakes, lots of coverage. Recognised by: early payoff promise, tight intro, frequent cuts, escalating stakes.
- Numbers: 38 then 23 cuts per sampled minute (section 1). Editor Devin Robbins keeps intros "tight and snappy", sometimes adjusting by one frame. [primary quote in secondary article] https://passionfru.it/?p=54202
- Difficulty 4. Wrong when: footage is calm or has little coverage.

**18. Gaming / stream clip**
- Needs: gameplay plus face camera, reaction audio. Recognised by: game and face stacked. Twitch's own clip editor offers two layouts, split view and full vertical, and a channel-name label (2023; may have changed). [secondary] https://techcrunch.com/2023/05/11/twitch-clip-editor-edit-vertical-video-tiktok-reels
- Build: crop both regions, start shortly before the event, hold the reaction. Difficulty 2. Wrong when: the event cannot be read at phone size.

**19. "Brainrot" / sludge stack**
- Recognised by: talking head plus unrelated gameplay plus captions. A vendor states cuts every 0.6-0.8 s, unsourced. [opinion] https://www.opus.pro/blog/editing-aesthetics-dominating-short-form-2026
- Difficulty 1. Default: do not use unless requested; it adds no meaning and uses extra footage that may need rights [craft].

### D. Design and texture

**20. Paper collage / mixed media**
- Needs: cut-out friendly photos, few ideas, time. Recognised by: visible edges, shadows, scanned paper, layered texture.
- Pace: 24 fps base with animation reduced to 12, 8 or sometimes 10 fps. Fully analogue makers print, decorate and rescan frames: Hiyka over 10 h for some videos; Callista Lim about 5 days to a week. [primary quotes in secondary article] https://www.storyblocks.com/resources/blog/collage-and-mixed-media-animation-in-video
- Build: subject mask -> rough white edge -> offset shadow -> hold each pose 2-3 frames -> swap paper texture. Difficulty 4. Wrong when: footage relies on smooth motion or realism.

**21. Stop-motion / stepped animation**
- Same frame-rate evidence as 20 and the 12 fps recipe in 9. Can be a layer in another style. Keep live footage at full rate and step only the graphics [craft]. Difficulty 2 digital, 5 real. Wrong when: text becomes hard to read.

**22. Kinetic typography / lyric video**
- Needs: strong words or a licensed song. Recognised by: type is the picture, timed to voice or beat.
- Process: for Vox's rap video Caswell counted beats and syllables and animated to them by hand; "After Effects is not meant to edit to audio". [primary] https://www.schoolofmotion.com/blog/estelle-caswell-vox-podcast
- Build: Python onset and word timing -> ASS or Fusion titles. Difficulty 3. Wrong when: words are ordinary speech, or the song has no licence.

**23. Retro / VHS / digicam** - weak
- Recognised by: soft low-detail image, tape noise, timestamp, 4:3 [craft]. 2026 press covers a digicam and analogue revival (search listings only, not opened).
- Difficulty 1-2. Wrong when: product detail or text matters, or memory/nostalgia is not part of the idea.

### E. Product and screen

**24. Product demo / promo**
- *Screen tutorial*: needs clean high-resolution capture. Recognised by automatic zoom to the cursor, padding, smoothed pointer [craft; Screen Studio pages found, not opened]. Difficulty 2. Wrong when: the interface is unreadable on a phone; crop to one control.
- *Promo / cinematic b-roll*: needs controlled light, macro, designed sound. Difficulty 3-4. Wrong when: proof or trust is needed more than polish.
- *UGC review*: handheld, customer-like. [opinion] https://www.opus.pro/blog/editing-aesthetics-dominating-short-form-2026 Must not present a paid actor as a real customer [craft].

### Starting settings for every style

All [craft], no source, except where section 2 gives a number. Pace is deliberately in words because no sourced figures exist for most styles.

| # | Pace | Type and graphics | Sound |
|---|---|---|---|
| 1 | Follows speech; tighten pauses | Phrase captions, topic headline | Voice first, faint bed or none |
| 2 | Builds and releases | Sparse large words at hooks | Score with drops and silence, light hits |
| 3 | Slow | Small captions or none | Clean voice, room tone |
| 4 | Fast | Bold word captions | Hits on keywords only |
| 5 | Medium-slow | Small phrase captions, one accent | Subtle |
| 6 | Medium, holds on evidence | Source name and date, highlight | Voice, light bed |
| 7 | Set by the reaction | Labels for source and reactor | Duck source under comment |
| 8 | Varied; hold on maps | Maps, labels, documents | Location sound, score, map foley |
| 9 | Steady, one idea per shot | Designed type system, diagrams | Voice, light rhythmic bed, paper foley |
| 10 | Slow to medium | Date and source labels | Voice, period sound where licensed |
| 11 | Medium, rising to cliffhangers | Large names, figures, 3D stills | Dramatic score, risers |
| 12 | Medium | Specific visuals per sentence | Voice quality matters most |
| 13 | Slow; one change at a time | Direct labels, source line | Sound marks each change |
| 14 | Quick start, then steady | Headline, source image | Voice, little music |
| 15 | Regular beat, vary item length | Number cards | Short marker per item |
| 16 | Compressed middle, long reveal | Minimal labels | Natural sound, change at reveal |
| 17 | Fast with deliberate pauses | Goal, counter, timer | Music changes by scene |
| 18 | Real time around the event | Short set-up line, captions | Game and voice balanced; reaction peak controlled |
| 19 | Very fast | Dense | Crowded |
| 20 | Stepped, hold each pose | Cut-out letters, tape, handwriting | Paper, scissors, tape foley |
| 21 | Stepped | Keep text still long enough to read | Tactile clicks |
| 22 | Locked to words or beat | The type is the picture | Voice or song leads |
| 23 | Loose | Timestamp, simple camera font | Hiss, tape or shutter noise |
| 24 | Pause on each action or detail | Callouts; one feature at a time | UI clicks, product foley |

**Named examples:** sourced ones exist for styles 2, 8, 9, 10, 17, 20 and 22. For the rest, no example was verified, so none is given.

**Other labels seen, vendor list only:** POV scenario, hands-only ASMR, audio-reactive AI, aesthetic flat-lay, documentary realism, phone-first cinematic. [opinion] https://www.opus.pro/blog/editing-aesthetics-dominating-short-form-2026 The page cites no evidence. Hands-only process footage with natural sound is the most useful addition [craft].

---

## 3. Choosing a style from footage

**Evidence:** no published, tested framework that maps raw footage to a style was found in opened pages. Two articles on finding a style and a Hayden Hillier-Smith interview were found but not opened. The nearest evidence is about clips: duration, style matching genre, topic keywords, who speaks, lively audio (PodReels, five experts), https://arxiv.org/html/2311.05867v2 [primary].

**Proposed decision order [craft, untested]:**

| Step | Question | Leads to |
|---|---|---|
| 1 | Who owns the footage and music? Unknown | Stop; settle rights first |
| 2 | Is speech the main value? | 1-7 |
| 3 | One complete idea under about 60 s? | 1. Several strong moments and emotion: 2 |
| 4 | Speaker strong with no help? | 3 or 5. Good words, weak picture: 22 or B-roll |
| 5 | Facts, places or numbers? | 8, 9, 13, 14 |
| 6 | Mostly stills or old documents? | 10, 20 |
| 7 | Event with visible reaction? | 18, 7, 17 |
| 8 | Screen recording or product? | 24 |
| 9 | Hands, process, transformation? | 16 or natural-sound process |
| 10 | Weak or little footage | Shorten; do not hide it with effects |

Then set four dials separately: **pace, text density, texture, sound density**. Choose one base style and at most one accent, for example 1 + 21. State the reason to the user, and offer one safer alternative.

**Measure first:** speech share, speakers, loudness variation, shot lengths, motion, faces, resolution available for a 9:16 crop. A 16:9 frame cropped to 9:16 at full height keeps about 32% of its width (9/16 divided by 16/9), so 1080p gives about 608 px width; 4K gives 1215 px. (Arithmetic.)

---

## 4. Clipping

### Selecting moments
- **Expert criteria:** hook that fits the genre, on-topic, right speaker, lively audio; add neighbouring sentences for context; cut rambling. Clickbait was seen as eroding trust. [primary] https://arxiv.org/html/2311.05867v2
- **Editor checklist:** self-contained, strong opening, useful alone, represents the show; look at volume peaks for laughter. [secondary, vendor] https://www.descript.com/blog/article/how-to-choose-clips-for-social-media
- **Shape:** topic by 1.5 s, turn in the middle, punchline or cliffhanger at the end. One anonymous producer. [opinion] https://playpodcasts.com/blog/cut-for-the-algorithm-british-podcasts-short-form-clips
- **Machine pipeline:** HIVE (transcript, characters, scenes -> highlight scores -> choose opening and ending -> prune) beat simpler AI but trailed human editors on smoothness (4.48 vs 6.84). Tested on short dramas, not podcasts. [primary] https://arxiv.org/html/2507.02790v2
- **Suggested flow [craft]:** diarised transcript -> 10-15 candidates -> score self-contained / opening / turn / ending / audio energy -> check context for fairness -> person chooses -> cut.

### Reframing and layouts
- Some UK shows shoot vertical directly; BBC *Newscast* is said to use three portrait cameras beside its 16:9 feed. [opinion] https://playpodcasts.com/blog/cut-for-the-algorithm-british-podcasts-short-form-clips
- The same page claims host-reaction shots win about 2:1 on watch time, credited only to "most editors". Do not treat as fact.
- Defaults [craft]: one speaker -> crop with smoothed tracking; quick exchange -> stacked two-shot; wide reaction -> hold a two-shot; screen or slide -> content on top, face below; avoid constant automatic panning.

### Headlines and captions
- TikTok ads: 9:16, at least 720p, stay in the interface safe zone, use captions or text overlays, use sound. The page gives no pixel margins. [primary] https://ads.tiktok.com/resources/help/article/creative-best-practices?lang=en
  - Its "5-10 words per second" text figure as returned is faster than normal speech. Do not use as a caption setting without checking the page.
- "Four in five TikTok views are silent" appears without a source (playpodcasts link above). Do not repeat.
- A headline should state the topic, not promise something the clip does not deliver [craft, consistent with PodReels on trust].

### Platform limits and rules (checked Dec 2026 unless noted)

| Platform | Rule | Source |
|---|---|---|
| YouTube Shorts | Square or vertical, up to **3 min**, for uploads from 2024-10-15 (Official Artist Channels from 2025-12-08) | [primary] https://support.google.com/youtube/answer/15424877?hl=en |
| YouTube Shorts | **Over 1 min with any active copyright claim: blocked worldwide**, no strike | same |
| YouTube Shorts | Most library songs usable up to 90 s; some 60 or 30 s | same |
| YouTube reused content | Judged by channel. Compilations with little narrative, and promotion of others' content, fail **even with permission**. Commentary, critical review and added storyline can pass | [primary] https://support.google.com/youtube/answer/1311392?hl=en |
| YouTube inauthentic content | Policy given this name 2025-07-15; guidance rewritten July 2026 into three groups: generic/repetitive, unsatisfying/off-putting, AI personas on sensitive topics. Tubefilter: rules themselves unchanged | same; [secondary] https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/ |
| Instagram Reels | Up to 20 min, but only **3 min or less** is eligible for recommendation to non-followers | [secondary] https://buffer.com/resources/instagram-reels-length |
| Instagram originality | From 2026-04-30, accounts mainly posting unoriginal work lose recommendations; border, watermark, subtitles or credit are not enough; new information or context can be; judged over rolling 30 days | [primary] https://creators.instagram.com/blog/rewarding-original-creators-on-instagram |
| TikTok | Reproduced content without new creative edits, including others' visible watermarks, not eligible for the For You feed. **Copy opened was the March 2023 version**; check current text | [primary, old] https://www.tiktok.com/community-guidelines/en/integrity-authenticity/ |

TikTok's current maximum length and Creator Rewards rules were not confirmed.

**Reels length data:** 2.73 million Reels, Jan-Aug 2026, each account against itself: 90-179 s reach +7.4%; 180 s and over -49.3%; under 90 s differences within about 3%. Correlation, Buffer users only. [secondary, own data] https://buffer.com/resources/instagram-reels-length -> *Let the idea set the length under 3 min.*

### Copyright and permission
- US fair use is decided by courts on four factors. Credit, "I do not own" and disclaimers do not create it. Content ID cannot judge it, and a few seconds of a song can be claimed. Other countries differ. [primary] https://support.google.com/youtube/answer/6396261?hl=en&amp=&ref_topic=2778546
- Copyright permission and YouTube monetisation are **separate tests**; passing one does not pass the other (follows from the two YouTube pages above).
- Not researched: Indian fair dealing. Relevant if the user works from India. Not legal advice.

### Clipping market, late 2026
- TikTok and YouTube are tightening on mass reposting; Instagram lets creators find matching videos and hide, credit or leave them. One practitioner says a quick cut no longer works without new captions, commentary or breakdown. (2026-11-25) [secondary] https://digiday.com/media/the-clipping-economy-is-changing-as-platforms-crack-down-and-creators-seek-control/
  - That conflicts in part with Instagram, which says subtitles alone are not enough. Follow Instagram's text.
- Clippers often post dozens of copies; platforms both boost clips and act against duplicate pages. (2026-05-12) [secondary] https://www.stlpr.org/npr/2026-05-12/the-clipping-economy-how-short-form-video-clippers-are-overrunning-the-internet
- Paid clips often ignore FTC disclosure rules, a legal risk for brands. (May 2025) [secondary] https://digiday.com/media/wtf-is-clipping-the-low-lift-creator-strategy-grabbing-advertisers-attention

---

## 5. Overused or dated

| Item | Evidence | Strength |
|---|---|---|
| Overstimulating fast cuts in long videos | MrBeast's statement and the cut count | Medium: one leading creator, March 2024, cause unproven |
| Template slideshows, generic faceless video | YouTube policy text | Strong as a monetisation risk; not proof viewers dislike it |
| Reposts with only captions, border or watermark | Instagram April 2026 | Strong |
| Mass duplicate clip posting | Digiday Nov 2026, NPR May 2026 | Medium-strong |
| Unrelated gameplay under speech | 2023-24 press found, not opened; a 2026 vendor still lists it as current | Conflicting |
| Big word-by-word captions with emoji | Vendor posts only | Weak; matter of taste |
| Decorative transitions carrying no information | Caswell: transitions "give you no information" | One expert's view |

No independent 2026 dataset comparing editing styles by performance was found.

---

## 6. Suggested skill rules [craft]

1. Check rights, then analyse, then choose. Never choose a style from a reference video alone.
2. Every effect must point, explain, pace or set mood. Otherwise remove it.
3. Vary structure between videos in a series; keep only identity items constant.
4. Keep Shorts with any claimable music to 60 s or less, or use music that does not raise claims.
5. Keep Reels to 3 min or less when new reach matters.
6. For third-party clips add real commentary or new information, not just captions.
7. Give a person 3 or more candidate moments; do not auto-publish the AI's first choice.
8. Label numbers in this file marked opinion as defaults to test, not facts.

---

## 7. Gaps

**Found but NOT opened (budget ran out); cite nothing from them yet:**
- https://thenextweb.com/news/youtube-ai-slop-crackdown-faceless-creators-collateral-damage
- https://www.niemanlab.org/2025/12/newsroom-vertical-video-meets-a-crossroads/
- https://www.blackmagicdesign.com/products/davinciresolve/whatsnew (official Resolve feature names)
- https://ag.ny.gov/sites/default/files/social-media-policy-report/2026-q1q2-tiktok-inc-policy-1.pdf (newer TikTok rules)
- https://wpengine.fm.co/musicbed/?p=7556 (Hayden Hillier-Smith)
- https://www.storyblocks.com/resources/blog/how-to-find-your-video-editing-style
- https://www.storyblocks.com/resources/blog/retro-video-aesthetics
- https://stealcreatorsedit-newsletter.beehiiv.com/p/smii7y-style-breakdown-episode-5 (gaming)
- https://www.provideocoalition.com/behind-the-scenes-of-word-crimes/amp/ (lyric/kinetic type)
- https://www.screen.studio/llms.txt
- https://gigazine.net/gsc_news/en/20240403-retention-editing-beastification-may-be-end

**Missing evidence:** sourced pace numbers for most styles; makers' own accounts for Magnates Media type, gaming, retro, listicle, before/after, product promo, premium captions; safe-zone pixels; TikTok length; Indian copyright; whether style, rather than topic or fame, causes performance.

**Opened: 31 pages.** 30 are cited above; the other, https://dailydot.com/youtubers-editing-style, is by the same author as the Passionfruit article and repeats it, so it is not independent support.
