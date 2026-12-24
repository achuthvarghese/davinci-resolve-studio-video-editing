# 03 Typography and captions
Checked 22 Dec 2026. Extends the `shorts-typography-motion` skill; recipes there are not repeated.
Tags: **[primary]** maker or standards body · **[secondary]** someone reporting it · **[opinion]** · **[craft]** my starting value, no source, adjust by eye · **[tested]** rendered here (FFmpeg 6.1.1, libass 0.17.1, Pillow 13.0 with Raqm). Images and scripts: `type-tests/`.

## 0. What to do first
1. Match type to the footage and purpose (section 1), not to the last style used.
2. Use at most two families; one may be Malayalam/Hindi. Get contrast from size and weight first. [craft]
3. Captions are for reading: phrase by default, one accent word. Word-by-word is a deliberate loud style (section 3).
4. **Malayalam: never split a word** into letters, never add tracking, never fake-animate letters. It breaks. [tested]
5. **Resolve's own subtitles do not list Malayalam.** Transcribe outside, correct by hand, import SRT (sections 6-7).
6. In FFmpeg, read the `fontselect` log line. A missing font is swapped silently. [tested]
7. **Correction to the existing skill:** captions centred at y=1340 sit inside TikTok's and Meta's advertised bottom zones. For one file on all platforms, keep the caption's bottom edge at or above **y=1248** (section 8).

## 1. Type basics
**Words:** *typeface/family* = the design (Inter); *font* = one file/weight (Inter Black). *Em* = the font size. *x-height* = height of small letters; tall x-height reads better small. *Tracking* = space across a word. *Kerning* = space in one pair. *Leading* = line spacing. *Weight* = thickness. *Variable font* = one file with sliding weight/width.

Mood words below are [craft] judgements. The last column is evidence: human-given scores (0-100) from Google Fonts' own tag file [primary] https://raw.githubusercontent.com/google/fonts/main/tags/all/families.csv (its README calls them human assessed: https://raw.githubusercontent.com/google/fonts/main/tags/all/README.md)

| Kind | Looks like | Says | Suits | Avoid | Example and Google score |
|---|---|---|---|---|---|
| Serif, old style / transitional | small feet, gentle contrast | trust, story, history | documentary, culture, slow travel | tiny text on busy video | Source Serif 4: competent 92; Newsreader: competent 83 |
| Serif, Didone | hairlines plus thick stems | fashion, luxury | hero titles, perfume, hotels | captions: hairlines vanish after compression | Bodoni Moda: calm 50 |
| Sans, neo-grotesque | neutral, even | clear, modern | tutorial, podcast, UI, all captions | needing personality | Inter: competent 91, calm 80 |
| Sans, geometric | circles, even strokes | friendly, clean brand | promo, app, lifestyle | long text | Poppins: calm 85, business 60 |
| Sans, humanist | pen-like shapes | warm, readable | teaching, Hindi/Malayalam text | aggressive hooks | Mukta: calm 94, business 80 |
| Slab | block feet | solid, bookish or poster | explainers, history, craft | elegant luxury | Zilla Slab: business 88; Alfa Slab One: loud 88 |
| Condensed | tall and narrow | urgent, sport, headline | hooks, news, long words in 9:16 | small captions | Anton: loud 80; Bebas Neue: rugged 65 |
| Display | made for big sizes | strong single idea | titles, comedy | sentences | Bangers: playful 91, loud 80 |
| Script, formal | joined pen | romance, ceremony | weddings, one accent word | ALL CAPS, captions | Great Vibes: artistic 99, fancy 90 |
| Handwritten | marker, note | personal, diary | travel notes, labels, doodles | news, serious topics | Caveat: awkward 51, playful 35; Permanent Marker: artistic 97, rugged 83 |
| Monospace | equal widths | code, data, archive | tech, timestamps, coordinates | long captions (wide) | JetBrains Mono |
| Typewriter | worn ink | evidence, past | crime, history cards | fast shorts | Special Elite: vintage 90, rugged 90 |
| Blackletter | medieval | heritage, metal, streetwear | one logo-like word | anything to be read fast | UnifrakturCook: artistic 90, vintage 85 |
| Variable | any of the above | - | weight-growth animation | libass (section 5) | Anek, Inter |

**By video type [craft]**
| Video | Title | Caption/label |
|---|---|---|
| Travel, calm | light serif or wide-tracked sans, small, much empty space | small sans; handwritten place labels |
| Travel, energetic | condensed caps | sans bold |
| Documentary | serif or quiet grotesque | sentence case, 2 lines, soft shadow |
| Tutorial | sans semibold | sans; mono for keys and code |
| Product promo | geometric sans, one huge word | few words, no word captions over product |
| Podcast clip | heavy sans plus italic serif accent | phrase captions |
| Comedy | display or heavy sans | big word captions timed to the punchline; never show it early |
| News/explainer | condensed bold headline in a bar | clear sans in box |
| Lyric | mood of the song | line or word timed to singing |
| Luxury | Didone or light serif | tiny tracked sans caps, slow fades |

**Setting rules [craft unless marked]**
- **Hierarchy:** three levels at most. Ratio hero : support : label about 4 : 1.5 : 1. Change two things per level (size and weight), not five.
- **Tracking:** big heavy titles -1 to -3 %; body 0; small Latin caps +5 to +12 %; script fonts 0; **Malayalam and Hindi always 0**.
- **Leading:** Latin titles 90-105 %, captions 110-125 %; Hindi and Malayalam 130-150 % because marks and stacked letters go above and below.
- **Alignment:** centre for 1-2 short lines; left for lists, lower thirds and three or more lines. Animated text that grows is steadier left-aligned.
- **Case:** sentence case for captions; caps for 1-4 word Latin titles. Malayalam and Hindi have no capitals: show emphasis with weight, size or colour, not italics.
- **Optical fixes:** check at phone size (about 25 % zoom). Avoid weights under 400 on video.
- **Faux bold/italic:** do not use. Load the real weight.

## 2. Pairing
**Principles [craft]:** (a) one voice leads, one supports; (b) differ clearly (serif + sans, wide + condensed) or stay in one family, never two similar sans; (c) match x-height and stroke feel when they share a line; (d) script/display gets one word; (e) choose the Malayalam/Hindi face first if it carries the message; (f) keep one pair for a series.

**Licence check:** for each font below I read `METADATA.pb` and, for OFL fonts, `OFL.txt` in the google/fonts repo on 22 Dec 2026. Pattern: `https://raw.githubusercontent.com/google/fonts/main/ofl/<slug>/OFL.txt` [primary]. All are **SIL OFL 1.1**, except Special Elite, whose metadata says **APACHE2** (`apache/specialelite`). D = Devanagari, M = Malayalam listed in `subsets`. Selling the font file by itself is a different matter from making video with it; keep the licence file with the project.

| # | Title + text | Slugs | Mood | D/M | Good for |
|---|---|---|---|---|---|
| 1 | Inter Black + Instrument Serif Italic | inter, instrumentserif | premium creator | -/- | podcast, talking head |
| 2 | Anton + Inter | anton, inter | loud, fast | -/- | hooks, sport |
| 3 | Bebas Neue + Montserrat | bebasneue, montserrat | cinematic poster | -/- | travel trailer |
| 4 | Playfair Display + DM Sans | playfairdisplay, dmsans | editorial | -/- | food, culture |
| 5 | Cormorant Garamond + Jost | cormorantgaramond, jost | quiet luxury | -/- | resort, slow travel |
| 6 | Bodoni Moda + Montserrat | bodonimoda, montserrat | fashion | -/- | promo, beauty |
| 7 | Barlow Condensed + Barlow | barlowcondensed, barlow | road-sign, factual | -/- | routes, data, news |
| 8 | Newsreader + Inter | newsreader, inter | serious | -/- | documentary |
| 9 | Zilla Slab + Work Sans | zillaslab, worksans | explainer | -/- | education, history |
| 10 | Space Grotesk + JetBrains Mono | spacegrotesk, jetbrainsmono | tech | -/- | software, AI |
| 11 | Bricolage Grotesque + Caveat | bricolagegrotesque, caveat | personal scrapbook | -/- | vlog, travel notes |
| 12 | Bangers + Nunito | bangers, nunito | comic | -/- | comedy, gaming |
| 13 | Special Elite + Source Serif 4 | specialelite, sourceserif4 | archive | -/- | crime, history |
| 14 | Teko + Mukta | teko, mukta | Hindi headline | D both | Hindi news, sport |
| 15 | Poppins + Hind | poppins, hind | clean Hindi/English | D both | Hinglish captions |
| 16 | Tiro Devanagari Hindi + Mukta | tirodevanagarihindi, mukta | literary Hindi | D both | documentary |
| 17 | Anek Malayalam + Anek Latin | anekmalayalam, aneklatin | bold modern | M first | Malayalam hooks and captions |
| 18 | Manjari + Chilanka | manjari, chilanka | soft, hand-made | M both | Kerala travel, vlog |
| 19 | Noto Serif Malayalam + Noto Sans Malayalam | notoserifmalayalam, notosansmalayalam | formal | M both | documentary, news |
| 20 | Baloo Chettan 2 + Manjari | baloochettan2, manjari | round, fun | M both | comedy, kids; **Baloo not in libass** |

## 3. Reading evidence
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

## 4. Caption styles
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

## 5. Malayalam, Hindi, Manglish
**Script choice**
- The 1971 reform separated the u/uu signs and many joined letters for print; traditional forms continued in handwriting and signs. A 2022 order accepts stacked conjuncts again but keeps detached u/uu signs. Readers often find traditional forms more beautiful and authentic, while the newspaper Manorama sees simplified as easier for young readers. Stacks need more line space. [secondary] https://typotheque.com/articles/malayalam-scripting-tradition-and-modernity
- **Use [craft]:** traditional-looking face for heritage, food, temple, literature titles; simpler, open face for captions and tech. Do not mix both in one frame.
- In my renders Manjari and Chilanka joined u-signs and conjuncts in traditional style; Gayathri, Noto and Anek kept the u-sign more separate. [tested]

**Open fonts (all OFL, Malayalam in METADATA.pb, include full basic Latin and ₹)** [primary/tested]
| Font | Slug | Role | Weights on Google Fonts | Google mood | libass |
|---|---|---|---|---|---|
| Manjari | manjari | **best caption default**, soft | use Bold | calm 86, sincere 70 | correct |
| Anek Malayalam | anekmalayalam | **best heavy title/hook** | 100-800 + width | - | correct after making static |
| Noto Sans Malayalam | notosansmalayalam | neutral, news, small | 100-900 + width | - | correct; bold needs static |
| Noto Serif Malayalam | notoserifmalayalam | documentary | 100-900 | - | correct |
| Gayathri | gayathri | light modern title | use Bold | calm 66 | correct |
| Chilanka | chilanka | handwritten note | one weight | childlike 93, happy 66 | correct |
| Baloo Chettan 2 | baloochettan2 | fun, round, heavy | 400-800 | - | **broken conjuncts**; fine in Pillow+Raqm |
"Best" is my visual judgement. RIT fonts (Rachana, MeeraNew, Panmana, Sundar, others) are a strong traditional option; their maker tests mainly for HarfBuzz and calls other engines "best effort". https://planet.kde.org/rajeesh-k-nambiar-2024-07-06-rit-malayalam-fonts-supporting-a-range-of-opentype-shapers [primary] Their licence was **not verified**: check it in the download first.

**What broke [tested]** (`type-tests/ml_break_test.png`, `ml_baloo_libass_vs_pillow.png`, `ml_font_fallback_test.png`)
| Action | Result |
|---|---|
| libass, whole word or `\kf` per word | correct |
| libass, colour + bold + scale on one whole word | correct |
| libass, `\fsp` tracking | letters fall apart, dotted circles |
| libass, colour or alpha tag between letters (typewriter, wave) | same failure |
| Pillow with Raqm | correct |
| Pillow basic layout | wrong: conjuncts split and vowel signs misplaced |
| Font name not found | silently became FreeSans/Inter; text looked acceptable, so easy to miss |
| Variable font + `\b1` | weight stays regular or is faked |
| `Fontname: Anek Malayalam` with the Google file | not found: its internal name is "Anek Malayalam Medium" |

**Fix for variable fonts:** `python3 type-tests/make_static_font.py "AnekMalayalam[wdth,wght].ttf" AnekHeavy.ttf "AnekML Heavy" wght=800 wdth=100`, then use `Fontname: AnekML Heavy`. [tested]
**Check:** `ffmpeg -v verbose ... 2>&1 | grep fontselect`; the right-hand name must be your font.
**Test string** (look for joined letters, no dotted circles): `സ്ത്രീ കുട്ടി കൃഷി ന്റെ പൂക്കൾ സൂര്യൻ ക്ലാസ്സ്`

**Same number, different size:** libass scales by the font's line metrics. `ASS Fontsize = wanted em px / factor`. [tested/calculated]
| Font | Factor | Font | Factor |
|---|---|---|---|
| Inter | 0.70 | Manjari | 0.61 |
| Montserrat | 0.64 | Anek Malayalam | 0.65 |
| Poppins | 0.57 | Gayathri | 0.63 |
| DM Sans | 0.76 | Chilanka | 0.64 |
| Anton | 0.58 | Noto Sans/Serif Malayalam | 0.80 |
| Bebas Neue, Instrument Serif | 0.77 | Hind | 0.62 |
| Playfair Display | 0.71 | Mukta | 0.60 |
| Barlow Condensed | 0.74 | Baloo Chettan 2 | 0.69 |
Example: 64 px Manjari = Fontsize 105; 64 px Inter = 91.

**Resolve Text+/Fusion/MultiText: Malayalam and Hindi not confirmed.** I found no Blackmagic statement on Indic shaping in the release notes I read, and no report specific to Malayalam. Forum users say Text+ and MultiText are Fusion-based and cannot borrow missing glyphs from another font, while the Edit page's basic Text uses a separate engine following system fonts. [opinion] https://forum.blackmagicdesign.com/viewtopic.php?p=1155920
- Ten-minute test on the user's Mac: paste the test string in Text, Text+, MultiText and the subtitle track with Manjari Bold; compare to `ml_break_test.png` row 1.
- If any fails: render captions as a transparent ProRes 4444 or PNG sequence with libass/Pillow and place it above the video. Safe default. [craft]
- Never use Follower/Characters-level animation or tracking on these scripts; use Words or Lines. [craft, from the libass result]

**Hindi:** Mukta, Hind, Poppins (all Devanagari) for captions; Teko/Khand for condensed titles; Kalam for handwritten; Rozha One for heavy display. All OFL in metadata. The headline bar must stay unbroken: no tracking, no letter animation. Mukta rendered correctly in Pillow+Raqm [tested]. Netflix wants English words in Hindi subtitles **written in Devanagari** [primary, page above]; social Hinglish commonly keeps them Latin [craft].

**Mixing with Latin [craft]**
- *Malayalam + English words:* keep English brand and technical words in Latin, ordinary loanwords in Malayalam (ബസ്, ഫോൺ). Pick one rule per video.
- The listed Malayalam fonts contain Latin, so one font is safest. For a different Latin face, switch by whole word; scale Latin to about 90-95 % and match weight by eye.
- *Manglish* (Malayalam in Latin letters): use any Latin font; spelling varies, so keep a series word list (e.g. "alle", "ente", "nalla"). Shorter lines than English, 3-4 words. Use for young, chatty clips; use Malayalam script for heritage, news or older viewers. Ask only if audience is unclear.
- Break after a complete phrase; keep a noun with its ending and a verb with its helper.

## 6. DaVinci Resolve AI subtitles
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

## 7. Speech to text: Malayalam and mixed speech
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

## 8. Safe areas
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

## 9. Final check
- [ ] Font licence saved; correct font in `fontselect`.
- [ ] Malayalam/Hindi joined correctly in the **exported** file, checked by a reader.
- [ ] Longest caption fits; brightest frame readable; phone-size view readable.
- [ ] Names, places and numbers checked against the speaker.
- [ ] No cover on eyes, mouth, product, burnt-in text.
- [ ] Bottom edge at or above y 1248 when posting everywhere.
- [ ] Style suits this footage; accent used on one idea at a time.
- [ ] SRT also exported for YouTube.

## 10. Gaps
- Google Fonts Knowledge pages opened with no article text, and Butterick's Practical Typography was refused by the shared fetch limit. So type mood, pairing and spacing advice is [craft], except Google's scores.
- bbc.co.uk blocked; BBC numbers are second-hand. Netflix English reading speed page not opened.
- Resolve on a Mac not tested; no language list newer than version 20 seen.
- No Malayalam reading-speed standard found, and no Malayalam ASR comparison on one shared test. Two leads not opened (limit): https://huggingface.co/blog/adalat-ai/vividh-benchmark and https://arxiv.org/pdf/2606.09335
- YouTube Shorts margins and organic TikTok/Reels margins not measured.
- Current popularity of caption styles not measured.
- libass tested at 0.17.1; newer versions may treat Baloo Chettan 2 and variable fonts differently.
