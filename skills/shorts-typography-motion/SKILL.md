---
name: "shorts-typography-motion"
description: "Choose fonts, pair them, set type hierarchy, style captions and animate text for any video, vertical or wide, in English, Malayalam, Hindi or Manglish. Use for titles, captions, subtitles, moving text and FFmpeg/libass text."
---

# Typography and text motion for video

Choose type for the footage and purpose, not from habit. Examples in this skill are a starting shelf. Values without a source are starting points to check by eye.
Full detail with sources: `research/04-text/` on the `research` branch of this repository: `text-animations.md` (the full list of ways to move words), `captions-and-subtitles.md`, `fonts-and-typography.md` and `malayalam-hindi-manglish.md`.

## 1. Which kind of type

| Kind | Says | Suits | Avoid | Example |
|---|---|---|---|---|
| Serif | Story, trust, history | Documentary, culture, slow travel | Tiny text on busy video | Newsreader, Source Serif 4 |
| High-contrast serif | Fashion, luxury | Large titles | Captions: thin lines vanish | Bodoni Moda, Playfair Display |
| Neutral sans | Clear, modern | Captions, tutorials, podcasts | Needing strong character | Inter, DM Sans |
| Geometric sans | Friendly, clean | Promo, lifestyle | Long text | Poppins, Montserrat |
| Condensed | Urgent, sport, headline | Hooks, news, long words in vertical | Small captions | Anton, Bebas Neue |
| Slab | Solid, bookish | Explainers, history | Elegant luxury | Zilla Slab |
| Display | One loud idea | Comedy, titles | Sentences | Bangers |
| Formal script | Romance, ceremony | One accent word | Capitals, captions | Great Vibes |
| Handwritten | Personal, diary | Travel notes, labels | News, serious topics | Caveat |
| Monospace, typewriter | Data, evidence, past | Tech, crime, coordinates | Long captions | JetBrains Mono, Special Elite |
| Blackletter | Heritage, streetwear | One word | Anything read fast | UnifrakturMaguntia |

| Video | Title | Captions or labels |
|---|---|---|
| Travel, calm | Light serif or spaced sans, small, much empty space | Small sans, handwritten places |
| Travel, energetic | Condensed capitals | Bold sans |
| Documentary | Serif or quiet sans | Sentence case, two lines, soft shadow |
| Tutorial | Semibold sans | Sans; monospace for keys and code |
| Podcast clip | Heavy sans with one italic serif word | Phrases |
| Comedy | Display or heavy sans | Big words, never before the punchline |
| News, explainer | Condensed headline in a bar | Sans in a box |
| Lyric | Mood of the song | Line or word timed to singing |
| Luxury | High-contrast or light serif | Tiny spaced capitals, slow fades |

## 2. Hierarchy and pairing

1. Three levels at most. Hero to support to label about 4 : 1.5 : 1. Size first, then weight, then colour.
2. Two families at most. One leads, one supports. Make them clearly different, or stay in one family. Script or display gets one word.
3. **One** stressed word per phrase, changed in one way: larger, heavier, coloured, boxed or italic serif. One accent colour per video.
4. Spacing: big heavy titles -1 to -3 %, body 0, small Latin capitals +5 to +12 %. **Malayalam and Hindi always 0.**
5. Line spacing: Latin titles 90-105 %, captions 110-125 %, Malayalam and Hindi 130-150 %.
6. Centre one or two short lines; left-align lists, three or more lines, and text that grows.
7. Load the real bold or italic, never a faked one. Nothing thinner than 400 on video. Judge at phone size.
8. Same pair through a series.

| Pair (title + text) | Mood |
|---|---|
| Inter Black + Instrument Serif Italic | Premium creator |
| Anton + Inter | Loud, fast |
| Bebas Neue + Montserrat | Film poster |
| Playfair Display + DM Sans | Editorial, food |
| Cormorant Garamond + Jost | Quiet luxury, slow travel |
| Barlow Condensed + Barlow | Routes, facts |
| Newsreader + Inter | Serious documentary |
| Zilla Slab + Work Sans | Explainer |
| Space Grotesk + JetBrains Mono | Tech |
| Bricolage Grotesque + Caveat | Scrapbook, vlog |
| Special Elite + Source Serif 4 | Archive, crime |
| Bangers + Nunito | Comic |
| DM Serif Display or Fraunces + Space Grotesk | Vintage |
| Poppins + Great Vibes, one word only | Soft premium |
| Teko + Mukta; Poppins + Hind | Hindi headline; clean Hindi and English |
| Anek Malayalam + Anek Latin | Bold modern Malayalam |
| Manjari + Chilanka | Soft, handmade Malayalam |
| Noto Serif Malayalam + Noto Sans Malayalam | Formal Malayalam |

**Licence**: every font in this table was checked as free for video (SIL OFL; Special Elite is Apache). Keep the licence file. Never ship SF Pro. Do not use Gilroy,
Headliner or Coolvetica weights until their licence is checked. More in `references/fonts.md`; `scripts/fetch_fonts.py` fetches OFL fonts.

## 3. Captions

**Default: phrases of 3-7 words with one accent.** One word at a time is a deliberate loud style. In one small study full captions gave the best understanding and
timed single keywords the worst; no independent test of social word-by-word captions was found.

| Style | Footage | Font and size at 1080x1920 | Motion |
|---|---|---|---|
| Clean phrase | Almost anything | Inter SemiBold, Manjari Bold, 60-68 | 80 ms fade, soft shadow |
| Classic subtitle | Documentary, translation | Inter Medium, 54-60 | None |
| Boxed | Bright beach, snow, news, tutorial | DM Sans SemiBold, 54-62, black 70 % box | None |
| Loud word | Hype, comedy, hooks | Anton, Montserrat Black, 110-150, 1-3 words | Scale 80, 105, 100 % in 160 ms |
| Active word | Podcast, talking head | Inter Black, Anek 800, 70-84 | Spoken word changes colour |
| Moving pill | Product, lifestyle | Poppins SemiBold, 62-74 | Box slides between words, 100-140 ms |
| Premium serif accent | Interview, brand | Inter + Instrument Serif Italic, 58-66 | Blur-in 200 ms |
| Karaoke fill | Songs | Montserrat Bold, 70-84 | Fill by word |
| Build-up line | Lists, stories | DM Sans Bold, 60-70 | Words appear in fixed places |
| Handwritten note | Vlog, travel | Caveat, Chilanka, 72-90 | Wipe, slight tilt |
| Corner text | Cinematic travel, luxury | Jost, Cormorant, 34-44 | 400-600 ms fade |
| Two languages | Malayalam speech, wider audience | Manjari Bold 60 + Inter 42 | None |
| Speaker colours | Debate, podcast | Inter Bold, 60-70 | Name on the first line |
| No captions, title cards | Scenery and music | - | Supply an SRT if there is speech |

For 1920x1080 use about three quarters of these sizes. Sizes are true letter-em pixels; for ASS see section 5.

- **Time**: at least 0.3 s a word, phrases 0.9-3 s, hold 0.2-0.4 s after speech. Too fast: use shorter wording, but never change a quotation silently.
- **Breaks**: two lines at most; break by meaning; keep a noun with its article or ending.
- **Contrast**: 4.5:1, or 3:1 for large text, against the **brightest** frame. Then shadow, outline, box or bottom gradient, in that order of quietness. White text on yellow or bright green fails.
- **Never cover** eyes, mouth, product, food or text already in the picture. Colour alone must not carry meaning.
- Export an SRT for YouTube as well.

**Position**
- One vertical file for Shorts, Reels and TikTok: keep text within x 120-900, y 288-1248. Captions centred near x 510, at most 780 wide, **bottom edge at y 1248 or higher up**. Hook titles y 300-560.
  This comes from reported ad-overlay sizes; ordinary posts differ and apps change. The older y 1340 position can be tried for Shorts only, after a phone check.
- Wide: x 240-1680, bottom edge about y 990.
- Test the longest caption, not the first one.
- A wide video that will be cropped later: keep text on its own track and place it again. Never crop burnt-in captions.

## 4. Moving text

| Motion | Meaning | Start value at 30 fps |
|---|---|---|
| Cut | Direct, handmade, deadpan | 0 |
| Fade | Calm | 6-10 frames |
| Blur-in | A thought coming into focus | 10-14, sharp when the word is heard |
| Blur-out | Letting go | 8-12, after the word is finished |
| Rise or line reveal | New point, editorial | 8-14 |
| Pop | Energy | 6-8, 4-10 % overshoot; under 3 % when calm |
| Slam | Shock, punchline | 5-7 |
| Typewriter | Process, evidence | 1-2 per letter, Latin only |
| Fly past the camera | Big change of topic | 8-12, a few times per video |
| Slow drift | Life during a hold | 1-2 % of the frame over the shot |
| Strike-through | "Not this, that" | Line 5-8, new word 3 later |
| Marker, circle, underline | Points at a word | 8-20 |
| Letters popping | Play, one or two hero words | 7 each, 1-2 apart, Latin only |
| Curved path | Journey, process | 30-60 along one bend; lean the letters only slightly |
| Black to white | Turning point: the whole screen and text reverse | 20-25; never repeat quickly |
| Letters that make a picture | Code, AI, mystery | About 1 s, then show the real picture |

1. Enter fast and settle; leave slowly then fast. Leaving takes a little less time than arriving. In spoken captions keep the entrance under 250 ms.
2. Text is still and sharp for at least two thirds of its time.
3. Stagger words 2-4 frames when not timed to a voice; keep the whole entrance under about 20.
4. One strong mover at a time, one entrance family per video. The next phrase arrives near where the eye is.
5. Text on screen matches the speech or is a short label of it, never a different sentence.
6. Fades are the gentlest for people who get dizzy. Avoid constant full-screen zoom.
7. Put accessible captions on a separate, steady layer. Decorative words do not replace them.

**Where to build**: text that may change, or sits behind a person: Resolve Text+ or Fusion (masks: `shorts-color-depth-grading`). Many timed words: `motion/moving_text.py` (see `python-motion-graphics`). Plain
captions in bulk: ASS in section 5. In Resolve, MultiText and the animated subtitle titles came with version 20; animated subtitles need Studio. Real 3D words and cameras: Fusion.

## 5. ASS captions with FFmpeg

Recipes are in `references/ass-recipes.md`: `pop`, `blur_in`, `karaoke`, `typewriter`, `tracking`, `tilt`, `ellipse_wipe`, `glow`, `box` and `strike` were rendered and checked. Mirrored reflection does not render.
1. `python3 scripts/fetch_fonts.py fonts/ttf <slugs>`; use the exact family names it prints (each weight is its own family, such as `Inter Black`).
2. `PlayResX 1080`, `PlayResY 1920`, `ScaledBorderAndShadow: yes`, `WrapStyle 2`, positions with `\pos`, colours `&HAABBGGRR`.
3. Render: `ffmpeg -i in.mp4 -vf "ass=subs.ass:fontsdir=fonts/ttf" out.mp4`.
4. **Font size is not pixels.** `Fontsize = wanted pixels / factor`: Inter 0.70, Montserrat 0.64, Poppins 0.57, DM Sans 0.76, Anton 0.58, Bebas Neue 0.77, Instrument Serif 0.77,
   Playfair 0.71, Manjari 0.61, Anek Malayalam 0.65, Noto Malayalam 0.80, Hind 0.62, Mukta 0.60. So 64 px Inter is 91.
5. A missing font is swapped silently. Run with `-v verbose` and read the `fontselect` line.
6. Variable fonts ignore weight here. Make a fixed one first with `research/04-text/type-tests/make_static_font.py` (`research` branch).
7. Look at frames at entry, middle and exit of each animated line.

## 6. Malayalam, Hindi and Manglish

- **Never split a word**: no letter animation, no tracking, no colour tag inside a word. Whole-word colour, scale and karaoke fill are fine.
- Captions: **Manjari Bold**. Heavy titles: **Anek Malayalam 800**. Small or formal: Noto. Handwritten: Chilanka. Baloo Chettan 2 breaks in libass but works in Pillow with Raqm.
- Plan 2-3 Malayalam words a line in vertical. No capitals or italics exist, so stress with size, weight or colour.
- Traditional-looking letters suit heritage, food and temples; simpler ones suit captions and tech. One kind per frame.
- English brand and technical words stay in Latin letters, one rule per video. For Manglish keep a spelling list; 3-4 words a line.
- **Test string**, look for dotted circles or loose signs: `സ്ത്രീ കുട്ടി കൃഷി ന്റെ പൂക്കൾ സൂര്യൻ ക്ലാസ്സ്`
- **Resolve 21.1.1, tested with still text on a Mac**: Malayalam joins correctly in Text+ (Malayalam Sangam MN Bold, Sama Malayalam Bold) and MultiText (Sangam); Hindi joins correctly in Text+ (Kohinoor Devanagari Bold).
  Other fonts, Follower and tracking are not tested, so paste the test string first. How a Malayalam subtitle track looks is not confirmed. If it breaks, use a transparent overlay.
- **Automatic subtitles**: Blackmagic's version 20 list has Hindi but not Malayalam. Check the list in the installed version. Otherwise transcribe outside Resolve and import an SRT.
- **Speech to text**: Whisper can run on a Mac with word times, but even a tuned Malayalam model gets about one word in three wrong. Always have the person correct the text. A paid
  cloud service that handles mixed Malayalam and English uploads their audio: ask first.

## 7. Final check

- [ ] Type suits this footage and is not just the last video's choice
- [ ] Longest caption fits; brightest frame readable; readable at phone size
- [ ] Names, numbers and "not" match the speaker
- [ ] Malayalam or Hindi joined in the exported file, read by a person
- [ ] Text inside the safe area; nothing important covered
- [ ] Font licence kept