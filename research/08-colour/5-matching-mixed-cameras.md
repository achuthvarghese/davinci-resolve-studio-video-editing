# Matching the ONE RS and the iPhones

Input settings, node order and matching steps when one project mixes these cameras. General colour management is in [page 3](3-colour-management.md). Nothing here was tried on real footage.

## Input setting for each camera file

*From `cinematic-terms/colour_effects_delivery.md`. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termscolour_effects_deliverymd)*

**In short.** Phones have a known answer. The ONE RS in LOG does not: Resolve 21 added an Insta360 I-Log entry, but nothing found says it fits the ONE RS's older "LOG" profile. Only a LUT is documented for that camera, so film ONE RS in Standard for mixed projects, or test before trusting any transform.

**What the sources say**

**Input table**

| File | Input colour space / gamma in Resolve | Official transform? | Mark and source |
|---|---|---|---|
| ONE RS, Standard or Vivid | Rec.709 (gamma 2.4 or Scene; use one choice for all SDR clips) | None published. This is a normal-video assumption | J |
| ONE RS, LOG | **No confirmed entry.** Use Insta360's LUT. The "Insta360 I-Log" entry is only a test candidate | **None found for this camera** | D for the LUT: [Insta360 Studio LUT page](https://onlinemanual.insta360.com/studio/en-us/operation-guide/plugin-features/studio-lut) lists ONE RS among applicable models. D for the entry: Changelog 21, "Support for Insta360 I-Log in color management" |
| ONE RS 360 reframed in Insta360 Studio, no LUT | Same as the profile it was shot in, unless Studio changed it. Check the exported file's tags | None found. A user asked this for an older 360 camera after a ProRes export and got no answer | [Insta360 forum](https://forums.insta360.com/section/14/post/36903) |
| iPhone 13 mini, HDR (Dolby Vision HLG) | Rec.2100 HLG (Rec.2020 primaries, HLG gamma) | Yes, a standard | D: Apple defines its HLG capture space as BT.2020 with HLG, [Apple, AVCaptureColorSpace](https://developer.apple.com/documentation/avfoundation/avcapturecolorspace.md) |
| iPhone 13 mini, SDR | Rec.709 | Standard | J: read the tag first; some phone SDR video may be tagged P3 |
| iPhone 17 Pro, HDR HEVC or ProRes HDR | Rec.2100 HLG | Yes | D: [Apple, AVCaptureColorSpace](https://developer.apple.com/documentation/avfoundation/avcapturecolorspace.md) |
| iPhone 17 Pro, Apple Log | Rec.2020 / Apple Log | Yes | D: "BT2020 as the color primaries, and an Apple-defined Log curve", [Apple, AVCaptureColorSpace](https://developer.apple.com/documentation/avfoundation/avcapturecolorspace.md) |
| iPhone 17 Pro, Apple Log 2 | Colour space **Apple Log 2** (may read Apple Wide Gamut) / gamma **Apple Log** | Yes, in recent builds according to secondary sources | D for the gamut change: "uses Apple Gamut as the color primaries", [Apple, AVCaptureColorSpace](https://developer.apple.com/documentation/avfoundation/avcapturecolorspace.md). Secondary for the menu name: [Ultra Plugin guide](https://ultra-plugin.com/blog/log-to-rec709-davinci-resolve) says 21.1 has a separate entry; [davinciresolve21.com, an independent blog](https://davinciresolve21.com/blog/davinci-resolve-iphone-log-footage-import-problem) says there is none |
| iPhone 17 Pro, ProRes RAW | Color page > Camera Raw: choose the space it decodes to (HLG, Apple Log or Log 2), then treat the clip as that space | Yes, decode added in 20.2 | D: Changelog 20.2; practical detail from [Digital Production](https://digitalproduction.com/2025/09/26/prores-raw-resolve/) |

- Insta360's product page calls the ONE RS profiles **Standard, Vivid and LOG** for all three lenses (4K Boost, 5.7K 360, 1-inch), at up to 100 Mbps. It does not say "I-Log", codec or bit depth. (D) — [Insta360 ONE RS](https://www.insta360.com/us/product/insta360-oners)
- Insta360 says Resolve natively supports its **10-bit** I-Log, on the Ace Pro 3 page. That says nothing about the ONE RS. (D) — [Insta360 Ace Pro 3 manual](https://onlinemanual.insta360.com/acepro3/en-us/camera/features/color-management)
- Insta360 describes I-Log on newer cameras such as X6 as 10-bit and H.265 only. (D) — [Insta360 I-Log page](https://onlinemanual.insta360.com/x5/en-us/operating_tutorials/capture-preview/shooting-function/i-log)
- No Insta360 page found gives the I-Log curve or gamut as numbers. (search result, not proof of absence) — [Insta360 Ace Pro 3 manual](https://onlinemanual.insta360.com/acepro3/en-us/camera/features/color-management), [Insta360 I-Log page](https://onlinemanual.insta360.com/x5/en-us/operating_tutorials/capture-preview/shooting-function/i-log)
- The LUT folder on this Mac has no Insta360 or Apple Log LUT (checked, read only, 27 Dec 2026). Insta360's must be downloaded: Insta360 Downloads > Insta360 Studio > LUT. (T for the folder; D for the download) — [Insta360 Studio LUT page](https://onlinemanual.insta360.com/studio/en-us/operation-guide/plugin-features/studio-lut)
- An Apple engineer said Apple gives no conversion API and advised building the transform from the Apple Log Profile white papers. (D) — [Apple Developer Forums](https://developer.apple.com/forums/thread/853370)
- Do not set Apple Log 2 to Rec.2020: the two logs use different primaries. (D for the primaries, [Apple, AVCaptureColorSpace](https://developer.apple.com/documentation/avfoundation/avcapturecolorspace.md); the warning is also in [Ultra Plugin guide](https://ultra-plugin.com/blog/log-to-rec709-davinci-resolve))
- One blog suggests reading Apple Log 2 as Rec.2020 with PQ. **Reject it**: it conflicts with Apple's own definition. — [davinciresolve21.com, an independent blog](https://davinciresolve21.com/blog/davinci-resolve-iphone-log-footage-import-problem) against [Apple, AVCaptureColorSpace](https://developer.apple.com/documentation/avfoundation/avcapturecolorspace.md)
- Resolve picks an input space in this order: camera raw data, then tags in the file, then the project default; your manual choice in the Media Pool overrides these. (D) — [manual, input space](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color-management/data-levels-color-management-and-aces/identifying-the-input-color-space-of-different-clips.md)
- Since 20.2, colour management and CST use ITU BT.2408 for HLG and PQ conversion. So old HLG recipes can look different now. (D) — Changelog 20.2
- Colour management does not clip on the way into the timeline space. A LUT can clip. (D) — [manual, Input DRT](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color-management/data-levels-color-management-and-aces/input-drt-tone-mapping-options.md), [manual, RCM](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color-management/data-levels-color-management-and-aces/data-level-range-conversion-and-clipping.md)
- "DaVinci" tone mapping is described as a strong choice for mixed cameras. (D) — [manual, Output DRT](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color-management/data-levels-color-management-and-aces/output-drt-tone-mapping-and-inverse-drt.md)
- **Bypass Color Management** is a right-click on a clip in the Color page thumbnail timeline. It removes one clip from management so a LUT or CST can be used by hand. (D) — [manual, bypass](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color-management/data-levels-color-management-and-aces/graphics-white-level-and-display-hdr-on-viewers-if-available.md)
- iPhone 17 Pro ProRes records in **HDR or Log, not SDR**. ProRes is on iPhone 13 Pro to 18 Pro, so the 13 mini is not included. ProRes RAW is recorded with Final Cut Camera and some other apps, not Apple's Camera app. (D) — [Apple, ProRes on iPhone](https://support.apple.com/109041)
- ProRes RAW limits reported by one tester on 20.2.1: full controls needed macOS Sequoia (15.7 tested), a **new project**, and importing the RAW clips before timelines. Demosaic sliders worked on iPhone 17 clips only when Demosaic was Custom. Resolve 21 was not retested. (secondary) — [Digital Production](https://digitalproduction.com/2025/09/26/prores-raw-resolve/)

**Advice and working**

**Setup A, recommended when ONE RS is Standard (J).** Project Settings > Color Management:
1. DaVinci YRGB Color Managed, Automatic off, Custom.
2. Timeline DaVinci WG / Intermediate. Working luminance SDR 100. Input and Output DRT: DaVinci.
3. Output Rec.709 (Scene) for web on a Mac. The existing note explains why.
4. "Use Inverse DRT for SDR to HDR" off at first. The manual says it can amplify noise in flat bright areas, a poor fit for 8-bit clips.
5. In the Media Pool, sort by camera, select all, right-click > Input Color Space, using the table above.

**Setup B, when much ONE RS footage is LOG (J).** Plain DaVinci YRGB, and one Color page group per camera and profile. In each **Group Pre-Clip**:
- iPhone: CST from its space to DaVinci WG / Intermediate.
- ONE RS LOG: exposure node, then Insta360's LUT, then CST from Rec.709 / Gamma 2.4 to DaVinci WG / Intermediate. This assumes the LUT gives Rec.709 gamma 2.4. No LUT specification was found.
- Last node of each **Group Post-Clip**: CST from DaVinci WG / Intermediate to Rec.709, tone mapping DaVinci. Keep it out of the Timeline level, because that would also change titles.

**A 10-minute test for the I-Log entry (J).** Film one scene with a grey card, a face and a white object, in Standard and LOG, same light. Put LOG through (1) the LUT and (2) the Insta360 I-Log input. The better one keeps grey neutral from dark to bright and gives skin like the Standard clip. If (2) leaves a cast that changes with brightness, it is the wrong curve. Write the result down as tested here, not as official.

**One conversion only.** LUT plus managed input plus CST is the usual cause of harsh or washed pictures (C, already in existing notes).

**Not known**

- No public technical document for ONE RS LOG was found. Whether it equals today's I-Log is **unknown**.
- ONE RS bit depth and codec are not on the pages read. This file follows the task's "8-bit H.264/H.265". Check a real file with `ffprobe` or MediaInfo.
- The exact Apple Log 2 menu wording in 21.1.1 was not checked on screen. A Blackmagic forum thread on this very point failed to load.
- No Apple Log 2 white paper was opened. A user thread found none in September 2025. — [Apple Community](https://discussions-cn-prz.apple.com/thread/256131994)

## Node order for 8-bit and 10-bit files

*From `cinematic-terms/colour_effects_delivery.md`. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termscolour_effects_deliverymd)*

**In short.** Convert first in both cases. With 8-bit files, clean noise early, make small smooth moves and avoid hard selections. With 10-bit log or RAW, you can set exposure and shape contrast more freely. Bend the better camera towards the weaker one.

**What the sources say**

- Resolve works internally in full-range 32-bit float whatever the file was. So the damage comes from what the file never stored, not from adding nodes. (D) — [manual, data levels](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color-management/data-levels-color-management-and-aces/data-level-range-conversion-and-clipping.md)
- Low bit depth with a shallow gradient, such as sky or wall, often shows bands. Deband exists for this. (D) — [manual, Deband](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-fx/resolve-fx-revival/dead-pixel-fixer-and-deband.md)
- Noise reduction at the **start** clears noise before contrast raises it, but looks a little softer. At the **end**, edges look sharper but the areas are less smooth. Neither is always right. (D) — [manual, NR order](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/the-motion-effects-and-blur-palettes/spatial-noise-radius-and-reduction-limits.md)
- Try Temporal NR first, then Spatial. Chroma can usually go higher than Luma. (D) — [manual, NR](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/the-motion-effects-and-blur-palettes/motion-effects-palette-and-noise-reduction-controls.md)
- Log wheels belong **before** the conversion to normal contrast. (D) — [manual, Log wheels](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/primaries-palette/log-wheels-for-log-encoded-media.md)
- With colour management on, HDR palette moves feel the same on any clip and copy well between camera types. That suits matching. (D) — [manual, HDR palette](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/hdr-palette/hdr-palette-controls.md)
- ColorSlice blends its ranges and gives a cleaner result than an HSL qualifier, without matte flicker. (D) — [manual, ColorSlice](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/colorslice/colorslice-vectorspace-grading-controls.md)

**Tree 1: 8-bit ONE RS, and 8-bit SDR phone clips (J)**

| # | Node | Setting to start with |
|---|---|---|
| 1 | Noise, if visible | Temporal NR 2 frames, chroma above luma. Very little on fast motion |
| 2 | Conversion, only if management is off | LUT or CST alone on its node |
| 3 | Exposure and white balance | HDR palette Global, or Offset. Up to about half a stop is usually safe |
| 4 | Contrast | Contrast with Pivot, small. The Standard profile already has contrast |
| 5 | Calm colour | Saturation 42 to 48, or ColorSlice on green, blue and skin |
| 6 | Match to hero | Small RGB curve or Gain move |
| 7 | Soft window for face or sky | Wide softness, no hard qualifier |
| 8 | Look, shared | Post-Clip group, weaker on this camera |
| 9 | Deband, then fine grain | Deband only where the sky shows bands |

**Tree 2: 10-bit Apple Log, Log 2 or HLG, and ProRes RAW (J)**

| # | Node | Setting to start with |
|---|---|---|
| 0 | RAW only: Camera Raw palette | White balance and exposure here first |
| 1 | Conversion, only if management is off | CST to DaVinci WG / Intermediate |
| 2 | Exposure and white balance | HDR palette Global |
| 3 | Contrast | Contrast and Pivot, or a custom curve |
| 4 | Colour density | ColorSlice or Color Warper |
| 5 | Parallel: skin, sky, greens | Qualifier with window, or Magic Mask |
| 6 | Light NR, only where needed | After grading, to keep edges |
| 7 | Look, shared | Post-Clip group |
| 8 | Halation, glow, grain | Then the output CST if used |

**Advice and working**

**How far can 8-bit go?** Arithmetic (J): 8-bit video range has about 219 brightness steps, 10-bit about 876. If a log curve needs its middle stretched 2.5 times, 8-bit leaves about 88 real steps across that range and 10-bit about 350. That is why 8-bit **log** breaks before 8-bit **Standard**, although log keeps more highlight.

| Move | 8-bit Standard | 8-bit LOG | 10-bit log |
|---|---|---|---|
| Exposure | About half a stop, one at most | About one stop down; lifting shows noise | One to two stops if well exposed |
| White balance | Small fix | Small to medium fix | Medium fix |
| Hue vs Lum on sky | Avoid | Avoid | Small |
| Qualifier | Only with a soft window | Same | Usable |
| Heavy teal shadows, day for night | Usually breaks | Usually breaks | Possible |

These limits are judgement, not measurements. Stop when bands, blocks or coloured specks appear in motion at 100%. Clipped highlights cannot be recovered at any bit depth.

**Filming advice that saves the grade (J).** ONE RS: use Standard, fixed white balance, low sharpness, and expose for the sky. LOG only for high contrast and good light. iPhone: lock exposure and white balance. Same frame rate and similar shutter on every camera.

**Not known**

- No measured test of ONE RS files under grading was found. Frame.io's bit-depth guide was found but could not be opened: [Frame.io bit depth](https://workflow.frame.io/guide/bit-depth).
- The exact point where a clip breaks depends on noise, bit rate and motion. Use real clips to set your own limits.

## Match an action camera to a phone

*From `cinematic-terms/colour_effects_delivery.md`. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termscolour_effects_deliverymd)*

**In short.** Fix the technical differences first (input space, lens shape, sharpness, frame rate), then match black, white, balance, contrast, saturation and skin in that order. Add the look last. Automatic matching is a starting point only.

**What the sources say**

- Shot Match suits clips that look different. Do not run it on shots that already share the same light. Test one pair before a whole batch. Shot Match on several clips cannot be undone in one step. (D) — [manual, Shot Match](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/automated-grading-commands-and-imported-grades/suggestions-for-using-shot-match-and-broadcast-safe.md)
- Color Match reads a filmed chart. Light it evenly, clip no patch, and put white at 70 to 95% on the waveform. Set Source Gamma to the camera's gamma. (D) — [manual, Color Match](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/automated-grading-commands-and-imported-grades/color-match-and-chart-capture.md)
- Lens Correction > Analyze (Inspector, Studio) straightens wide-lens bending; Distortion adjusts it by hand. (D) — [manual, Lens Correction](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/media/using-the-inspector-in-the-media-page/lens-correction-and-retime-and-scaling.md)
- Copying a grade, groups with a shared look, versions and LUTs worked in this project. Wheels, curves, windows and scopes must be done by hand. (T)

**Advice and working**

**Before the match**
1. Reframe 360 clips in Insta360 Studio first. Export once, at high quality, with no creative filter. Decide there whether the LUT is applied, and note it in the file name.
2. Put files in bins by camera and profile. Set input space for each bin.
3. Make a one-minute test timeline: one wide, one face and one sky from each camera.
4. Choose the hero: usually the iPhone 17 Pro shot, but **grade it only as far as the ONE RS can follow**.

**The match (Color page)**
1. Grab a still of the hero. Turn on Image Wipe. Open Parade, Waveform and Vectorscope.
2. ONE RS clip: straighten the lens. Crop a little so the field of view is nearer.
3. Black point: match the parade bottoms with Offset or HDR Dark zones.
4. White point: match a shared white object with Gain. Leave clipped sky alone.
5. White balance: match a grey or white object with Temp and Tint. Then check neutral areas in dark and bright parts.
6. Middle: match a face or road with Gamma or HDR Global exposure.
7. Contrast: lower Contrast on the action camera, or raise it on the phone log clip.
8. Saturation overall, then green and blue with Hue vs Hue and Hue vs Sat, or ColorSlice. These two often differ most between cameras.
9. Skin: soft window or ColorSlice Skin. Compare the same person in the same light.
10. Texture: soften the over-sharp clip slightly (Midtone Detail below zero). Do not sharpen the phone to match.
11. Movement: if the action camera looks jumpy from a very fast shutter, try Motion Blur in Motion Effects, lightly.
12. Save the action-camera fix as a PowerGrade, or put it in that camera's Group Pre-Clip.
13. Play the cuts. View one frame from every shot in Lightbox. Fix the odd one out.
14. Put one shared look in Group Post-Clip, and shared fine grain at the end.

**When it will not match (J):** place a different shot between them, use a scene change, or make the action shot black and white or a clear "camera view". Do not break the picture to force it.

**Not known**

- No respected step-by-step source for ONE RS to iPhone matching was read. Web results were mainly general blogs, so the order is craft and judgement.
- Not run on real clips.
