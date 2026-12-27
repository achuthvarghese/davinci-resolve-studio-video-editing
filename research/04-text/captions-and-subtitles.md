# Captions and subtitles

Styles, reading speed, positions, languages and speech to text.

## What to do first

*From `clips-and-motion/03-captions-type.md`, section 0. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion03-captions-typemd)*

1. Match type to the footage and purpose (section 1), not to the last style used.
2. Use at most two families; one may be Malayalam/Hindi. Get contrast from size and weight first. [craft]
3. Captions are for reading: phrase by default, one accent word. Word-by-word is a deliberate loud style (section 3).
4. **Malayalam: never split a word** into letters, never add tracking, never fake-animate letters. It breaks. [tested]
5. **Resolve's own subtitles do not list Malayalam.** Transcribe outside, correct by hand, import SRT (sections 6-7).
6. In FFmpeg, read the `fontselect` log line. A missing font is swapped silently. [tested]
7. **Correction to the existing skill:** captions centred at y=1340 sit inside TikTok's and Meta's advertised bottom zones. For one file on all platforms, keep the caption's bottom edge at or above **y=1248** (section 8).

## Caption styles

*From `clips-and-motion/03-captions-type.md`, section 4. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion03-captions-typemd)*

Sizes are **em pixels** (Pillow size). For ASS divide by the factor in section 5. All values [craft]. "S" = 1080x1920, "W" = 1920x1080. Position S: bottom edge at or above y 1248; W: bottom edge about y 990. I chose the list by judgement, not by measured popularity.

| # | Style | Footage fit | Font | S size / words | W size | Look and motion |
|---|---|---|---|---|---|---|
| 1 | Clean phrase | everything; default | Inter SemiBold, Manjari Bold | 60-68 / 3-6, 1-2 lines | 46-54 | white, soft shadow; 80 ms fade |
| 2 | Classic subtitle | documentary, film, translation | Inter Medium, Noto Sans | 54-60 / up to 7 | 44-50, 42 characters | white, shadow, hard in/out |
| 3 | Boxed | news, bright beach/snow, tutorial | DM Sans SemiBold | 54-62 / 3-7 | 42-50 | black 70 % box; no animation |
| 4 | Loud word pop | hype, comedy, hooks | Anton, Montserrat Black | 110-150 / 1-3 | 90-120 | thick outline; scale 80 to 105 to 100 in 160 ms |
| 5 | Active-word highlight | podcast, talking head | Inter Black, Anek 800 | 70-84 / 3-5 | 54-64 | phrase stays; spoken word changes colour |
| 6 | Moving pill | product, lifestyle | Poppins SemiBold | 62-74 / 3-5 | 50-58 | rounded box slides between words, 100-140 ms |
| 7 | Premium mixed serif | interview, brand | Inter + Instrument Serif Italic | 58-66, accent 1.3x / 2-5 | 48-56 | lower case, blur-in 200 ms, one accent |
| 8 | Karaoke fill | songs, chants | Montserrat Bold | 70-84 / one line | 56-66 | `\kf` left-to-right fill; safe for Malayalam by word |
| 9 | Build-up line | list, storytelling | DM Sans Bold | 60-70 / add words, max 7 | 48-56 | words appear in fixed final positions |
| 10 | Big idea behind person | hook, 1-2 s | Anton, Anek 800 | 220-380 / 1-2 | 260-420 | needs mask; separate small captions |
| 11 | Handwritten note | vlog, travel | Caveat Bold, Chilanka | 72-90 / 2-5 | 60-76 | left-to-right wipe, slight tilt, arrow |
| 12 | Minimal corner text | cinematic travel, luxury | Jost, Cormorant Garamond | 34-44 / place, time | 28-38 | tracked Latin caps; 400-600 ms fade |
| 13 | Two-language stack | Malayalam speech, wider audience | Manjari Bold + Inter Medium | 60 + 42 | 48 + 34 | speech language on top, translation at 80 % white |
| 14 | Speaker-coloured | debate, podcast | Inter Bold | 60-70 / 3-6 | 46-54 | one colour each plus name on first line |
| 15 | Typewriter / terminal | crime, tech | Special Elite, JetBrains Mono | 48-58 / short line | 40-48 | Latin only by letter; Malayalam by word |
| 16 | None + title cards | strong ambience, music travel | pair 3 or 5 | cards only | cards only | no captions; provide an SRT if there is speech |

**Choosing:** face large and speech matters: 1, 5, 7. Bright or busy: 3. Scenery is the star: 12 or 16. Joke: 4 for the punchline only. Two languages: 13. Do not cover product labels, food or eyes.

**Line fit (measured average width):** Latin letters take about 0.49 em in Inter, 0.41 Anton, 0.35 Bebas Neue/Barlow Condensed/Instrument Serif, 0.60 JetBrains Mono. So 780 px at 64 px Inter holds about 25 characters. "കേരളത്തിലെ യാത്ര" is 8.2-9.8 em wide, against 7.3-8.5 em for "Journey in Kerala" in the same Malayalam fonts. Plan **2-3 Malayalam words per line** in 9:16. [tested/craft]

## Reading evidence

*From `clips-and-motion/03-captions-type.md`, section 3. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion03-captions-typemd)*

**Broadcast and access rules**
| Source | Speed | Lines and length | Time |
|---|---|---|---|
| Netflix general [primary] https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements | on another page, not opened | max 2 lines, one if it fits; break after punctuation, before conjunctions/prepositions; keep noun with article/adjective | min 5/6 s, max 7 s |
| Netflix Hindi [primary] https://partnerhelp.netflixstudios.com/hc/en-us/articles/115003196707-Hindi-Timed-Text-Style-Guide | 22 characters/s adult, 18 children (subtitles); 25/20 for SDH | 42 characters, 2 lines, lower line longer | - |
| Netflix other languages [primary] https://partnerhelp.netflixstudios.com/hc/en-us/articles/215274938-What-is-the-maximum-number-of-characters-per-line-allowed-in-Timed-Text-assets | - | about 42 avoids display problems in most languages. No Malayalam figure on the page | - |
| DCMP [primary] https://dcmp.org/learn/captioningkey/601 | 130/140/160 words/min for lower/middle/upper level media | - | - |
| BBC, via Clevercast [secondary] https://clevercast.com/bbc-subtitling-guidelines (bbc.co.uk was blocked to me) | 160-180 words/min | 2 lines, 3 if nothing important is hidden; about 68 % of 16:9 width | about 0.3 s/word (4 words = 1.2 s) |

These rules assume viewers read whole lines on a TV. They are not rules for Shorts, but they are the best sourced floor for *reading*.

**Studies**
- Online study, n=49, learners of English, one film's clips: normal full captions gave the best self-rated comprehension. **Showing only timed keywords was clearly worst.** Highlighted keywords were more enjoyable but many called them distracting; no vocabulary gain. [primary] https://ar5iv.labs.arxiv.org/html/2307.05870
- STEM lectures, n=24: keyword highlighting with light animation had lower mental demand than plain overlaid captions (32.5 vs 68.3); adding emoji raised frustration (about 70 vs 50). Small, different content per condition, exploratory. [primary] https://arxiv.org/html/2603.15977v1
- I found **no independent study of full word-by-word social captions vs phrase captions**. "More watch time" claims came from caption sellers in search listings (snippet only): treat as marketing.

**So [craft]:** show a phrase of 3-7 words and highlight within it. One word at a time only for short hooks, comedy, lyrics or hype. For teaching, medical, legal or emotional speech use phrases.

| Setting [craft] | Phrase captions | Word pops |
|---|---|---|
| On screen | 0.9-3 s; at least 0.3 s x words | word length, never under 0.2 s; group shorter words |
| Lead | text 0-2 frames before sound | on the sound |
| Tail | hold 0.2-0.4 s, no flash gaps under 0.2 s | until next word |
| Cuts | snap to a cut if within 3 frames | ignore |
| Text too fast | tighten wording, keep meaning; never change quotes silently | switch to phrases |

**Contrast and backing**
- WCAG ratios (4.5:1; 3:1 large) are in the existing skill. Video moves, so test the *brightest* frame behind white text. [craft]
| Backing [craft] | Use when | 1080-wide start |
|---|---|---|
| Soft shadow | calm, dark or even footage | blur 8-14 px, offset 2-4, black 50-70 % |
| Outline | busy, bright, loud style | 4-8 px, round joins, dark; thin fonts get clogged |
| Box | must be readable anywhere, news, tutorial | black 60-80 %, padding 0.25-0.35 em |
| Gradient at bottom | cinematic, 16:9 | bottom 25-30 %, 0 to 50 % black |
| Highlight box on one word | emphasis | accent colour; check text on it too |
- Do not rely on colour alone to mark a speaker or meaning. [craft]

## Safe areas

*From `clips-and-motion/03-captions-type.md`, section 8. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion03-captions-typemd)*

| Platform | Top | Bottom | Sides | Status |
|---|---|---|---|---|
| TikTok in-feed ad | 240 | 660 | 120; lower-right column 180 wide, 1080 tall | **measured** 11 Nov 2026 from TikTok's own template [secondary] https://www.manypixels.co/blog/social-media-design/tiktok-ad-specs |
| TikTok with anchor + caption | about 252 | 812 to 1014 (1-4 lines) | right column 240 | same |
| TikTok official | templates only; page gives no numbers and says zone depends on caption length | | | [primary] https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads |
| Instagram/Facebook Reels ad | 14 % (269) | 35 % (672) | 6 % (65); bottom-right 40 % kept clear | third party reporting Meta's guide [secondary] https://adsuploader.com/blog/meta-ads-safe-zones |
| YouTube | official overlay images, not text numbers; made for **ads**, not measured here | | | [primary] https://services.google.com/fh/files/helpcenter/ytadsafezones.pdf · https://support.google.com/google-ads/answer/13547298?hl=en |
| General advice behind the current skill's margins | about 15 % | 25-35 % | 10-15 % | editorial advice [opinion] https://reap.video/blog/short-form-video-safe-zones |

All official material is for **ads**. Ordinary posts show different buttons, and apps change often.

**One-file box for all three [craft, from the numbers above]:** x **120-900**, y **288-1248** on 1080x1920.
- Captions: centre x=510, maximum width 780, bottom edge at or above 1248. If exact centring at x=540 matters, keep width to 720.
- YouTube Shorts only: a lower position such as y 1340 may look better, but check on a phone; I have no measured value.
- Hook titles: y 300-560. Never under the status bar or search.
- 16:9: BBC-style box = middle 75 % wide, 90 % tall [secondary, Clevercast page above] = x 240-1680, y 54-1026. Leave the YouTube progress bar area free: bottom edge about 990 [craft].
- 16:9 that will be cropped to 9:16: keep text on its own track and re-place it. Never crop burnt-in captions.

## DaVinci Resolve AI subtitles

*From `clips-and-motion/03-captions-type.md`, section 6. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion03-captions-typemd)*

| Version | What | Source |
|---|---|---|
| 20 | "Animated" title templates (e.g. Word Highlight) drag onto a **subtitle track header**; use the transcription timing. **Studio only**. Custom ones can be built in Fusion | [primary] https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf |
| 20 | Many more languages via Extras Download Manager > Extended Transcription Language Support, then Project Settings > Subtitles and Transcription > Enable Extended Language Support. Some are beta. **Studio only** | same |
| 20 list | **Hindi, Tamil, Kannada, Marathi, Nepali, Urdu: yes. Malayalam: not in the list.** Telugu and Bengali not in it either | same |
| 20.2 | up to 75 % faster transcription on macOS; scripting can add subtitles to render jobs | [primary] https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20.2_New_Features_Guide.pdf |
| 21 | subtitle find/replace, fade in/out, better word timing, spell check, font browser, emoji/colour fonts, CSV import for MultiText | [primary] https://www.blackmagicdesign.com/support/content/readme/2cda7ec076ea4b25aaa007fc68a5cbfc |
| 21 | contents page lists "Audio Transcription Offers External Subtitle Word Timing" (p. 78). Likely useful for outside Malayalam captions, but I could not read its details | [primary, heading only] https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf |
| 21 review | language pack still beta, 1.76 GB; invents text over music; weak speaker detection; set the language by hand; output needs checking | [secondary] https://digitalproduction.com/2026/08/17/hearing-voices-what-can-ai-in-davinci-resolve-21-do-for-you.md |

I did not see a language list newer than version 20's. **Check the dropdown in 21.1 on the Mac** before saying Malayalam is impossible.
**Subtitle panel start [craft]:** W: 42 characters, 2 lines. S: 22-26 characters, 1-2 lines, minimum 0.8 s. Transcribe the clean dialogue track before adding music.

## Subtitles

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 4.12. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

**By hand:** Effects Library > Titles > Subtitles, drag to the timeline. A subtitle track appears; type in the Inspector.

**From speech (Studio):** Timeline > AI Tools > **Create Subtitles from Audio** > language, characters per line > Create. Then read every line.

**Style once:** Inspector > **Track** tab changes them all. 21 adds find and replace, spell check and fades.

**Malayalam is not in the language list found.** Make those captions elsewhere, save an SRT (a plain text caption file) and import it by hand.

**Common mistake:** trusting automatic names of places. Correct them.

*Sources for section 4: M `edit/`, `timeline-effects/`, `resolve-21/editing/`; N211.*

---

## Titles and subtitles

*From `editing-craft/resolve.md`. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftresolvemd)*

- **Text+**: Effects > Titles > drag above the picture. Set font, size and layout in Inspector; Shading holds outline and shadow. Save a designed title to a Power Bin.
- **MultiText**: several independently styled text layers (point, box, circle) in one clip; can import CSV.
- **Speech captions (Studio)**: Timeline > AI Tools > **Create Subtitles from Audio** → language and characters per line → fix every word → style the track. The track menu saves presets.
- **Animated captions (Studio)**: Effects > Titles > Animated → drag a template, such as word highlight, onto the subtitle **track header**. Word timing for typed or imported captions arrived in 21.

## Speech to text: Malayalam and mixed speech

*From `clips-and-motion/03-captions-type.md`, section 7. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion03-captions-typemd)*

WER = percent of words wrong; CER = percent of characters. Malayalam joins many words, so WER looks harsh; read CER too. **Scores below use different tests and cannot be ranked against each other.**

| Option | Malayalam | Word times | Accuracy found | Licence | Mac |
|---|---|---|---|---|---|
| Whisper large-v3/turbo via mlx-whisper | yes, `ml` https://raw.githubusercontent.com/openai/whisper/main/whisper/tokenizer.py | yes, `word_timestamps=True` https://raw.githubusercontent.com/ml-explore/mlx-examples/main/whisper/README.md | varies widely by language per its README; no Malayalam number read | MIT (Whisper) https://raw.githubusercontent.com/openai/whisper/main/LICENSE | yes, made for Apple chips |
| whisper.cpp | as Whisper | not checked | same | not checked | yes: Metal and Core ML https://raw.githubusercontent.com/ggml-org/whisper.cpp/master/README.md |
| adalat-ai whisper-medium-ml-rmft | fine-tuned | page shows segment times | WER 37.6 studio, 31.7 broadcast, 46.1 spontaneous, 39.6 overall (maker's test) | Apache 2.0 | CPU via faster-whisper https://huggingface.co/adalat-ai/ct2-whisper-medium-ml-rmft |
| SMC Malwhisper v1 medium | fine-tuned | not stated | WER 61.8 / CER 15.4 Common Voice 11 (maker's test) | MIT | not stated https://huggingface.co/smcproject/Malwhisper-v1-medium/blob/main/README.md?code=true |
| AI4Bharat IndicConformer 600M | yes, 22 Indian languages | not mentioned | Hindi WER 13.2 on Vaani; no Malayalam number | MIT, login needed | not stated; code uses ONNX https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual |
| WhisperX (aligner) | default Malayalam **and** Hindi alignment models | **yes, its purpose** | - | BSD-2 (code); model licence not checked | not tested https://raw.githubusercontent.com/m-bain/whisperX/main/whisperx/alignment.py |
| Sarvam saaras:v4 (paid cloud) | `ml-IN` | yes, v4 only | v3: about 19 % WER averaged on IndicVoices, maker's claim; no Malayalam figure | service | upload; 30 s per call, 2 h in batch https://docs.sarvam.ai/api/getting-started/models/saaras.md · https://sarvam.ai/blogs/asr |

**Mixed speech:** Sarvam's `codemix` mode writes English in Latin and Malayalam in Malayalam script; `translit` gives Latin letters throughout, useful for **Manglish** [primary, docs above]. I found no independent test for Malayalam-English mixing.

**Recommended path [craft]**
1. Private and free: extract dialogue, 16 kHz mono; run mlx-whisper large-v3 with `language="ml"`; also try the adalat model on the same 60 s; keep the better.
2. **Correct the text by hand** (about 1 word in 3 can be wrong even with the tuned model). The owner speaks Malayalam: show them a plain list with times.
3. Align the *corrected* text (WhisperX) for word times; if alignment is poor, use phrase captions, which tolerate timing errors.
4. If accuracy is still poor or speech is heavily mixed, propose Sarvam. It uploads the user's audio and costs money: **ask first**.
5. Never publish raw Malayalam auto-captions. Turn off Whisper's reading of music-only parts by trimming to speech.

## Final check

*From `clips-and-motion/03-captions-type.md`, section 9. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion03-captions-typemd)*

- [ ] Font licence saved; correct font in `fontselect`.
- [ ] Malayalam/Hindi joined correctly in the **exported** file, checked by a reader.
- [ ] Longest caption fits; brightest frame readable; phone-size view readable.
- [ ] Names, places and numbers checked against the speaker.
- [ ] No cover on eyes, mouth, product, burnt-in text.
- [ ] Bottom edge at or above y 1248 when posting everywhere.
- [ ] Style suits this footage; accent used on one idea at a time.
- [ ] SRT also exported for YouTube.
