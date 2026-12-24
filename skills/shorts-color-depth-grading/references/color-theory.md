# Colour theory for Shorts

## Roles
- **Base**: the footage or flat background. Decides light (high-key) vs dark (low-key).
- **Text**: near-white on dark bases, near-black on light bases. Not pure #000 on pure #fff
  for a softer premium look (R2 uses greys/whites; R12 uses cream).
- **Accent**: one saturated hue for the stressed word, highlight box or key shape.
- **Support**: tints of the accent or neutral greys for secondary shapes.

A common graphic-design heuristic is ~60 % base / 30 % secondary / 10 % accent. Treat it as
a starting point, not a rule; the references measured e.g. R2 at 87 % white base with a
small green accent, R7 at 90 % maroon.

## Schemes seen in the references (measured hex, approximate)

| Scheme | Example | Colours |
|---|---|---|
| Monochrome + one accent | R8 editorial | greys/black, red `#d60e0e` |
| High-key minimal + accent | R2 | white `#fdfbfc`, green `#13be02` |
| Flat duotone | R1 | electric blue `#110ad6` / white |
| Low-key + warm/cool complement | R3, R14 | near-black base, warm practicals `#b2501b`, cool blue fill |
| Analogous (one hue family) | R4, R6 | lavender `#e8e0fb` → purple `#944bb1` |
| Dark gradient + saturated accent | R5 | black → deep red `#930607`, white + red type |
| Muted vintage | R12 | olive `#6f7955`, cream `#e7e4bd`, red `#b1402a`, grain |
| Studio neutral + brand pair | R13 | light grey, deep green `#163e34`, red `#c22619` |

## Harmony quick guide (hue wheel)
- **Complementary** (opposite hues, e.g. teal vs orange): maximum separation of subject
  and background. A common talking-head grade pushes shadows toward teal and keeps skin
  warm (seen in R3, R14, R16).
- **Analogous** (neighbours): calm, cohesive; needs value contrast for text to read.
- **Monochrome + accent**: easiest to keep consistent across many Shorts; the accent
  becomes the channel's identity.

## Readability
- WCAG 2.2 SC 1.4.3: 4.5:1 for normal text, 3:1 for large text (18 pt, or 14 pt bold).
  Use `scripts/contrast.py`.
- Busy footage: add `Shadow` (3–6 px, ~60 % black) or a box; or darken/blur the region.
- Saturated text on saturated footage vibrates; put accent text on neutral areas.

## Channel identity
Pick one accent per channel (or per series) and keep it. Store it in the style spec so the
clipper uses it for stress words, highlight boxes, progress bars and CTAs.
