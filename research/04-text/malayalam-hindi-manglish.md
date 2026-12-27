# Malayalam, Hindi and Manglish text

Fonts, line breaks, joined letters and mixed languages.

## Malayalam, Hindi, Manglish

*From `clips-and-motion/03-captions-type.md`, section 5. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion03-captions-typemd)*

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

**Resolve Text+ and MultiText: still Malayalam and Hindi text joins correctly.** [tested, Resolve 21.1.1 on a Mac, 27 December 2026]

| Where | Script and font | Result |
|---|---|---|
| Text+ | Malayalam, Malayalam Sangam MN Bold | Full test string correct; a small gap before the ya sign in the word for "sun" |
| Text+ | Malayalam, Sama Malayalam Bold | Full test string correct, no gap |
| MultiText | Malayalam, Malayalam Sangam MN Bold | Correct |
| Text+ | Hindi, Kohinoor Devanagari Bold | Correct |
| Subtitle track | Malayalam SRT | Imports with its text intact; **look not confirmed**. It needs a burnt-in render or a look at the viewer |
| Transparent overlay | Malayalam and Hindi from `motion/moving_text.py`, made on Linux | Correct |

Both Malayalam fonts were already on the Mac. Not tested: other fonts, Follower, per-character styling and tracking. Picture: `type-tests/resolve_overlay_and_textplus.png`.

Background from before the test: I found no Blackmagic statement on Indic shaping in the release notes I read, and no report specific to Malayalam. Forum users say Text+ and MultiText are Fusion-based and cannot borrow missing glyphs from another font, while the Edit page's basic Text uses a separate engine following system fonts. [opinion] https://forum.blackmagicdesign.com/viewtopic.php?p=1155920
- Still to test: the basic Text title, the subtitle track, and Manjari Bold. Paste the test string and compare to `ml_break_test.png` row 1.
- If any fails: render captions as a transparent ProRes 4444 or PNG sequence with libass/Pillow and place it above the video. Safe default. [craft]
- Never use Follower/Characters-level animation or tracking on these scripts; use Words or Lines. [craft, from the libass result]

**Hindi:** Mukta, Hind, Poppins (all Devanagari) for captions; Teko/Khand for condensed titles; Kalam for handwritten; Rozha One for heavy display. All OFL in metadata. The headline bar must stay unbroken: no tracking, no letter animation. Mukta rendered correctly in Pillow+Raqm [tested]. Netflix wants English words in Hindi subtitles **written in Devanagari** [primary, page above]; social Hinglish commonly keeps them Latin [craft].

**Mixing with Latin [craft]**
- *Malayalam + English words:* keep English brand and technical words in Latin, ordinary loanwords in Malayalam (ബസ്, ഫോൺ). Pick one rule per video.
- The listed Malayalam fonts contain Latin, so one font is safest. For a different Latin face, switch by whole word; scale Latin to about 90-95 % and match weight by eye.
- *Manglish* (Malayalam in Latin letters): use any Latin font; spelling varies, so keep a series word list (e.g. "alle", "ente", "nalla"). Shorter lines than English, 3-4 words. Use for young, chatty clips; use Malayalam script for heritage, news or older viewers. Ask only if audience is unclear.
- Break after a complete phrase; keep a noun with its ending and a verb with its helper.
