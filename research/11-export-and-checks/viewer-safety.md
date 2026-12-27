# Viewer safety: flashing and dizziness

Limits for flashes, strobes and strong movement.

## Viewer safety

*From `editing-craft/cuts.md`, section 7. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftcutsmd)*

### Flashing: check before export

| Item | Broadcast (ITU, Ofcom) | Web (WCAG 2.2, 2.3.1 level A) |
|---|---|---|
| One flash | A **pair** of opposite brightness changes | Same |
| Brightness change | 20 cd/m2 or more, darker image below 160 cd/m2 (SDR) | 10% or more of maximum relative luminance, darker below 0.80 |
| Red | Any change to or from saturated red | Saturated red pairs, separate colour test |
| Rate | More than 3 flashes in any second fails when area is also exceeded | More than 3 in any second fails unless small enough or below threshold |
| Area | More than 25% of the screen | 25% of any 10-degree field (0.006 steradian) |
| Duration | Over 5 s may be risky even if otherwise compliant | Not used |
| Stripes | More than 5 light/dark pairs: over 40% of screen if still, 25% if changing or flashing | Fine, balanced patterns exempt |

[verified: https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1702-3-202311-I!!PDF-E.pdf , https://www.ofcom.org.uk/__data/assets/pdf_file/0021/16248/gn_flash.pdf , https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html]

- **Working rule: never more than three flashes in any second, any size, and no strobing red.** Viewing size and brightness are unknown online, so do not rely on the area exemption. [judgement]
- Isolated single, double or triple flashes are acceptable. Repeated flashes are acceptable when starts are at least 360 ms apart (50 Hz) or 334 ms apart (60 Hz). [verified: ITU above] That is about 9 frames at 24 or 25 fps and 11 at 30, rounded up. [arithmetic]
- Rapid cuts count when they make the screen flash. [verified: ITU and Ofcom above] Alternating light and dark shots need more than six changes in a second to exceed three flashes, so 0.5 s cuts are not over the rate limit alone; 3-4 frame cutting can be. [arithmetic]
- Camera flashes, strobes, police lights, concerts, glitches and white dips all count. Slow, darken, shorten or remove them. A warning does not make unsafe material comply. [judgement]
- Eye-checking is not certification. Use a flash analyser for broadcast or doubtful clips. [judgement]

### Motion discomfort
- No numeric limit for ordinary flat video was found. The ISO 9241-394 preview contains no limits; the full standard is paid. [verified: https://webstore.ansi.org/preview-pages/ISO/preview_ISO+9241-394-2020.pdf]
- A preliminary study (7 participants analysed) found nausea in every moving condition compared with none, with no clear effect of frequency from 0.05 to 0.8 Hz at constant velocity. It does not justify a "safe shake frequency". [verified: https://www.ieda.ust.hk/dfaculty/so/pdf/Chen-et-al-2012-EHF2012.pdf]
- Avoid long roll, spin, repeated zoom and continuous large shake. Alternate with a stable shot, keep a horizon, and check on a large screen as well as a phone. [judgement]

## Flash and motion safety

*From `clips-and-motion/02-hooks-retention.md`, section 7. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion02-hooks-retentionmd)*

WCAG 2.2 SC 2.3.1 [primary] https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html
- No more than **three flashes in any one-second period**, unless below the general and red flash thresholds.
- General flash: a pair of opposing brightness changes of 10% or more of maximum relative luminance, where the darker image is below 0.80.
- Red flash: opposing transitions involving saturated red. These need extra care.
- Area exception: concurrent flashing totals no more than 0.006 steradians in any 10-degree visual field (25% of that field).
- Analyse at the largest size a viewer may use. PEAT and Harding FPA are listed as tools.

WCAG is a web standard, not a platform upload rule, and passing it does not guarantee safety for every person.

Rules for the skill [craft]
- Default to no strobe. Never exceed 3 flashes/s, even for "small" areas: phone, TV and full-screen sizes differ.
- Rapid light/dark cuts, camera flashes, glitch packs, flicker and beat-synced exposure all count. Avoid saturated red strobes.
- Check the *exported* file by luminance, including fast montages. Do not rely on a warning in place of fixing it.
- Limit full-frame shake, spin and repeated zoom. Prefer short, small moves with rest between them; offer a calm version.

---
