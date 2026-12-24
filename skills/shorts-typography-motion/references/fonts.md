# Fonts: what was seen in references, and what we may use

Checked 18 Dec 2026. "OFL-1.1" = license field of the `@fontsource/<slug>` npm package.

## Licensed for us (SIL Open Font License 1.1, via Fontsource)

| Family | Slug | Role | Notes |
|---|---|---|---|
| Inter | `inter` | structure sans, captions | 9 weights incl. Black; also the free stand-in for SF Pro |
| Poppins | `poppins` | geometric sans | stand-in for Gilroy-style geometric sans (visual match not verified) |
| DM Sans | `dm-sans` | clean sans | seen in R9 |
| Space Grotesk | `space-grotesk` | techy grotesk | |
| Archivo Black | `archivo-black` | heavy display sans | |
| Anton | `anton` | condensed heavy | stand-in for Headliner / Coolvetica Heavy Compressed |
| Bebas Neue | `bebas-neue` | condensed caps | |
| League Gothic | `league-gothic` | condensed | |
| Oswald | `oswald` | condensed, many weights | |
| Playfair Display | `playfair-display` | editorial serif | seen in R9 |
| Instrument Serif | `instrument-serif` | italic accent | tested in renders |
| DM Serif Display | `dm-serif-display` | display serif | |
| Fraunces | `fraunces` | soft serif, vintage | |
| Great Vibes | `great-vibes` | formal script | seen in R9; one word at a time |
| Anek Latin | `anek-latin` | sans | seen in R9 |
| Lobster | `lobster` | retro script | seen in R3 |
| Gloria Hallelujah | `gloria-hallelujah` | handwritten | seen in R3 |
| Mea Culpa | `mea-culpa` | calligraphic script | seen in R3 |
| Manufacturing Consent | `manufacturing-consent` | blackletter | seen in R3 |
| UnifrakturMaguntia | `unifrakturmaguntia` | blackletter | |

## Seen in references but NOT cleared for us

| Font | Status |
|---|---|
| SF Pro / SF Pro Display | Apple's license allows it only for mock-ups of UIs for Apple-platform software; not for general video. Use Inter. |
| Gilroy | License not checked; not among the OFL families above. Use Poppins or Inter until its license is confirmed. |
| Headliner | License not checked; not among the OFL families above. Use Anton / Bebas Neue. |
| Coolvetica (Heavy Compressed) | Typodermic's free desktop licence covers rendered video, but "one free style does not make every style free"; which Coolvetica weights are free was not verified. Use Anton unless the exact weight is confirmed free. |

## Practical notes (tested)

- libass loads TTF from `fontsdir`; the fetch script converts Fontsource WOFF → TTF with fontTools.
- Each weight file is its own family name (`Inter Black`, `Playfair Display Black`). Use that
  name in the ASS `Fontname`; choose italic with the style's `Italic` flag (`-1`/`1`).
- Fontsource ships per-subset files. English: `latin` (the glob also picks up `latin-ext`).
