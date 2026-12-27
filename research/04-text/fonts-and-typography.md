# Fonts and typography

Type basics, pairing and titles.

## Type basics

*From `clips-and-motion/03-captions-type.md`, section 1. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion03-captions-typemd)*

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

## Pairing

*From `clips-and-motion/03-captions-type.md`, section 2. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion03-captions-typemd)*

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

## Titles and generators

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 4.8. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

Effects Library > Titles. Drag onto a track **above** the picture.

| Title | Choose it for |
|---|---|
| Text+ | Nearly everything. It is a Fusion title with full control |
| MultiText | Several separately styled pieces in one clip |
| Fusion titles | Ready-made animated designs |
| Basic Text | A quick plain word |

A **generator** creates a picture from nothing: Solid Color, gradients, or an empty **Fusion Composition** in which to build your own graphic.

Resolve 21 adds a font browser, spell check and emoji in Text+. It also accepts **Lottie** and **OGraf** animated graphics, which you drag in like clips.

**Common mistake:** text at the very edge. Turn on the viewer's **Safe Area** guides.

## Text+ in Fusion

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 6.2. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

Tabs: **Text** (words, font, size), **Layout** (point, frame, circle, path), **Transform** (move letters, words or lines), **Shading** (up to eight layers: fill, outline, shadow), **Image** (canvas size), **Settings**.

- **Write On:** reveals letters in turn. Keyframe **End** from 0 to 1. The Blackmagic manual says 1 to 0, which contradicts written tutorials and may be a mistake [conflict: P18; https://davinciresolveclub.com/davinci-resolve-text-plus-typewriter-effect.md].
- **Follower:** repeats one animation letter by letter. Right-click the text box > **Follower** > Modifiers tab. Values there do nothing until you **keyframe** them. Then set the Delay in the Timing tab.

## Titles, safe areas and vertical video

*From `editing-craft/guide-storyboards-frames-theory.md`, section 2.4. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-storyboards-frames-theorymd)*

**Room for titles.** Choose a shot with a calm area that *stays* calm for the whole title. Scrub through every second, since people walk into empty space. Do not cover eyes, hands at work or existing signs. [judgement]

**Safe areas.** These are margins that stop important content sitting too near the edge.

| Standard | Action margin, each side | Text margin, each side |
|---|---|---|
| EBU R 95 (2017), modern European TV | 3.5% | 5% [verified: https://tech.ebu.ch/docs/r/r095.pdf] |
| At 1920×1080 | about 67 px at the sides, 38 px top and bottom | 96 px and 54 px [arithmetic] |
| Resolve's older manual convention | Action = the central 90% | Title = the central 80% [verified, secondary: https://tryuncle.com/learn/davinci-resolve/how-to-show-safe-area-guides-in-davinci-resolve] |

To show guides in Resolve: on the Cut or Edit page, open the Safe Area / Viewer Guides dropdown above the viewer, then choose Action, Title, Center or Extents. The same menu has shape presets including 9:16, but Action and Title do not adapt to that preset. From version 20.1 there are also custom guides and rulers (same third-party page).

TV margins do **not** account for the buttons and captions that phone apps draw over a vertical video. Those change without notice. Keep words and faces away from the top, the bottom and the right edge, then check a private upload on a real phone. [judgement]

**Turning 16:9 into 9:16**
- A full-height vertical crop keeps only **about 32%** of the width: 608 of 1920 pixels. It must then be enlarged 1.78 times to fill 1080×1920. From a 3840×2160 source the crop is 1215 pixels wide, so no enlargement is needed. [arithmetic]
- Choose the method per shot [judgement]:

| Situation | Method |
|---|---|
| One person or object | Crop and follow |
| Two people far apart | Cut between crops, or stack them |
| The whole width is the point (landscape, screen recording) | Keep it wide inside the vertical frame, with a title area |
| Subject crosses the frame | Animate the crop, slightly behind the movement |

- Smart Reframe (Studio) can follow a subject automatically. Treat it as a first draft: check every cut, and check for heads near the edge. [judgement]
