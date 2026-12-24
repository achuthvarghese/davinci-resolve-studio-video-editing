# Style catalog — first 16 references (studied 18 Dec 2026)

18 files were supplied; 2 were exact duplicates (same video stream MD5), leaving 16.
All are Instagram downloads (HEVC, mostly 720×1280, two landscape 960×720, one 1080×610).
Measured values come from `analyze_reference.py` (last 4.5 s skipped) and
`sample_color.py`; everything else is observed from contact sheets and key frames.
Hex values of whole-frame palettes are approximate (k-means on 96-px-wide frames).

Fonts named below are what the clips *show or say*; most are not licensed to us.
OFL substitutes are in the typography skill.

| Ref | Genre | Type | Colour / grade (measured) | Motion & tricks (observed) |
|---|---|---|---|---|
| R1 | Kinetic quote, no footage | Heavy geometric sans, lowercase + one script word ("own") | Flat electric blue `#110ad6` / white `#fdfbfc`, ~50/50; sat 0.44 | One word per beat, background flips blue↔white; small lead-in over big hero word; 23 scene changes/10 s (each flip) |
| R2 | Motion-graphics explainer | Clean grotesk + italic serif accent ("every", "Aren't louder") | White base 87 %, green accent `#13be02`; sat 0.04 | Blur-in and typewriter reveals, pill tags appearing one by one (filled vs outlined), hex icons, line-callouts; no hard cuts |
| R3 | Font showcase, talking head | Inter Black, Mea Culpa, Manufacturing Consent, Lobster, Gloria Hallelujah | Low key: luma 0.08, warm practical `#b2501b` vs cool blue window; red title | Strike-through correction ("Favourite" → "Cinematic fonts"), ghost/echo trails as words leave |
| R4 | SFX list demo | Bold sans, quoted labels | Lavender `#e8e0fb` + purple `#a464d8` glow; LRA 16 LU (SFX dynamics) | Waveform pills sliding; SFX vocabulary: hook, light, whoosh, typing, pop in, breaking, money |
| R5 | 3D kinetic lyrics | Condensed heavy sans, white + red words | Black → deep red `#930607` gradient; luma 0.06, sat 0.77 | Words on faces of a rotating 3D column, camera orbit, final slam word; **true 3D: out of scope for libass** |
| R6 | Before/after card | Rounded sans + italic serif | Lavender base, purple `#944bb1` 3D illustrations | Side-by-side cards, word swaps synced to music; 3D illustrations are the reference's own assets |
| R7 | Landscape explainer | Mixed serif + grotesk, one Hindi word | Maroon `#501827` 90 % + cream `#d7c5be` text; static | Paper-cut stickers with white borders, sparse layout |
| R8 | Editorial / Swiss poster | Thin + bold grotesk, tiny meta text, huge outlined type | Near-monochrome (sat 0.11) + red `#d60e0e` circle | B&W cut-outs, thin rules, barcodes/QR as texture, **huge text behind subject**; uses film/cartoon characters (never copy) |
| R9 | Font-pairing tutorial (landscape) | Playfair Display + Gilroy, Great Vibes + Anek Latin, SF Pro Display Black + Headliner, DM Sans + SF Pro, Coolvetica Heavy Compressed + Poppins | Grey paper texture, red-maroon `#8a3237` type | Ghost giant numerals behind each pairing |
| R10 | CapCut tutorial | Rounded heavy sans "MONDAY" | Low key (luma 0.12), orange `#fda506` text, orange line icons | **Text behind subject**, hand-drawn white scribble ellipse around words, torn-paper transition |
| R11 | After Effects 3D text tutorial | Condensed bold caps + small lowercase captions | Mid key, yellow `#f8d33f` titles | Text placed in 3D camera space, lens blur/defocus, wide-angle distortion; partial occlusion by subject |
| R12 | Vintage collage | Condensed high-contrast serif caps | Olive/green `#6f7955`, cream sparkle `#e7e4bd`, red `#b1402a`; grain | Film grain, glow "sparkle" stars, retro UI windows, cutting-mat grid, text behind/around a small figure |
| R13 | Motion-design promo | Condensed bold red caps + glowing script + grotesk | Studio grey gradient + deep green `#163e34` + red `#c22619` | Blur-in kinetic text, mirrored blurred reflection ("WORD"), 3D props with soft shadows; 5.5 scene changes/10 s |
| R14 | 3D text effect tutorial (landscape) | Huge bold sans behind + italic serif in front ("NO" / "fees") | Low key, warm skin, blue accent `#193f7f` | **Layered depth: hero word behind subject, script word in front**, glow on hero word |
| R15 | Caption tricks | Inter-like sans; italic serif for stress | Mid-dark room, olive-yellow highlight box `#89771a` | Three tricks: (1) stress a word: bigger, boxed, or italic serif; (2) tight letter spacing / stacked lines; (3) quick fade "pop". Small lowercase speech captions at lower-middle |
| R16 | Clean premium captions | Small sans, stacked lines of different sizes, script accent ("Premium") | Teal-dark backdrop `#4a5d5e`, warm skin; white cut-away cards | One–three words at a time, stacking sizes, letter-spacing adjustments, white full-screen diagram cut-aways |

## Measured summary

| Ref | luma mean | sat mean | scene changes/10 s | LUFS (I) | LRA |
|---|---|---|---|---|---|
| R1 | 0.586 | 0.435 | 23.1 | −14.0 | 2.8 |
| R2 | 0.959 | 0.036 | 0.0 | −14.3 | 2.3 |
| R3 | 0.084 | 0.549 | 3.0 | −15.1 | 5.8 |
| R4 | 0.882 | 0.114 | 0.0 | −13.8 | 16.0 |
| R5 | 0.058 | 0.774 | 0.0 | −14.3 | 0.3 |
| R6 | 0.817 | 0.124 | 0.0 | −14.1 | 2.0 |
| R7 | 0.185 | 0.655 | 0.0 | −14.1 | 1.2 |
| R8 | 0.272 | 0.111 | 3.4 | −14.2 | 1.3 |
| R9 | 0.743 | 0.109 | 0.7 | −14.1 | 1.9 |
| R10 | 0.118 | 0.225 | 1.8 | −14.1 | 3.2 |
| R11 | 0.389 | 0.173 | 0.7 | −14.1 | 2.4 |
| R12 | 0.424 | 0.310 | 2.0 | −14.1 | 1.8 |
| R13 | 0.484 | 0.224 | 5.5 | −14.2 | 2.8 |
| R14 | 0.135 | 0.388 | 2.7 | −14.7 | 2.9 |
| R15 | 0.267 | 0.261 | 0.0 | −14.4 | 1.5 |
| R16 | 0.382 | 0.268 | 2.0 | −14.0 | 1.7 |

Scene detection misses smooth motion-graphic transitions, so 0.0 means "no hard cuts",
not "static". Loudness was measured on the downloaded files; Instagram may have normalised it.

## Patterns worth building (ranked by how often they appear)

1. Heavy sans + one italic serif/script accent word — R1, R2, R3, R6, R7, R13, R14, R15, R16.
2. One accent colour on neutral or monochrome base — R1, R2, R5, R8, R10, R11, R13, R15.
3. Size-contrast stacks (small lead-in + big hero word) — R1, R8, R13, R16.
4. Text behind subject — R8, R10, R12 (partly), R14; R11 partial occlusion.
5. Blur-in / soft reveals — R2, R13, R16.
6. Stress-word treatments (scale, box, colour, italic) — R3, R15, R16.
7. Hand-drawn annotation (scribble ellipse, strike-through) — R3, R10.
8. Texture: grain, paper, grid, glow — R9, R12, R13.

## Not reproducible with the ffmpeg + libass pipeline (would need a 3D/compositing tool)

True 3D camera through text (R5, R11, R14 tutorials), 3D props and illustrations (R6, R13),
particle/sparkle FX beyond a glow (R12), torn-paper transitions (R10) unless pre-made assets.
