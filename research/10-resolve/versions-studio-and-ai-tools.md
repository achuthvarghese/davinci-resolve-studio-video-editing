# Studio, AI tools and new features

What needs Studio, what each AI tool does and what each version added.

## What is Studio only

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 9. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

| Area | Studio only | Source |
|---|---|---|
| Format | Above Ultra HD, above 60 fps, several GPUs | STU |
| Edit | Smart Reframe, Speed Warp, Super Scale, transcription, text-based editing, IntelliScript, speaker detection, subtitles from audio, animated subtitles, Multicam SmartSwitch | M; STU |
| Tracking and masks | Magic Mask (STU lists it among the AI engine features, which it calls exclusive), IntelliTrack | STU; M `resolve-fx/` |
| Effects | Over 45 extra Resolve FX, including Lens Blur, Motion Blur, Motion Trails, Film Grain, Film Look Creator, Camera Shake, Depth Map, Relight, Warper, Face Refinement, Dehaze | M `resolve-fx/`; STU |
| Automation | Python and Lua scripting; the Claude connection | STU, N211, `resolve.md` |

Not marked Studio only in the pages read: ordinary Fusion nodes, Text+, masks, Planar Tracker, 3D, particles, macros, multicam and adjustment clips. No complete official list for 21.1.1 was found. The free edition marks results from paid effects with a watermark [unverified].

---

## Studio-only and AI tools

*From `editing-craft/guide-resolve-2-sound-deliver-studio-tools.md`, section 6. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-2-sound-deliver-studio-toolsmd)*

**Before using AI tools.** Many need a model downloaded from **DaVinci Resolve > Extras Download Manager**. Results depend on the footage. Test five seconds first, and look at faces, hands and edges. R2111 asks for at least 16 GB of memory for advanced AI tools.

"≤19†" means it existed before 20 but the first version was not checked here. All rows are **Studio** unless "Free" is written.

### 6.1 Finding and assembling

| Tool | Page | Purpose | Steps | Since | Limits |
|---|---|---|---|---|---|
| IntelliSearch | Media Pool | Find "boat at sunset", spoken words or a person | Download model > AI Clip Analysis > Analyze > magnifying glass | 21 | Analyse first; *Better* is slow. Faster in 21.1.2 |
| Analyze for People | Media Pool | Group clips by face | Right-click > AI Tools > Analyze Clips for People | ≤19† | Mixes up similar or small faces; correct by hand |
| SlateFinder / SlateID | Media | Find and read clapperboards | Right-click > AI Tools > Analyze for Slate | 21 | Useless without a slate; labelled unfinished in beta |
| Audio Classification | Media Pool | Label clips as dialogue, music or effect | Analyse, then use Smart Bins | ≤19† | Mixed sounds confuse it |
| Transcription and Speaker Detection | Media Pool, Edit | Turn speech into text; edit by selecting words | Right-click > AI Tools > Audio Transcription | ≤19†; speakers 19 | Language support is limited; Malayalam not found in the list |
| IntelliScript | Edit | Build a rough cut from a written script | Select clips > AI Tools > Create New Timeline Using IntelliScript | 20 | Matches words, not acting. 21 also imports screenplays |
| Multicam SmartSwitch | Edit | Switch cameras to whoever speaks | Right-click multicam clip > Multicam SmartSwitch > Analyze | 20 | A first pass; weak for overlapping speech |
| Scene Cut Detection | Media, Edit | Split a finished video at its cuts | Timeline > Detect Scene Cuts | ≤19† | Misses fades; flashes cause false cuts |
| AI Assistants (MCP) | File menu | Let an assistant such as Claude operate Resolve by script | File > Setup AI Assistants | 21.1 | Can change or delete work; duplicate first. See `resolve.md` |
| Scripting API | All | Automate jobs with Python | See `resolve.md` | Studio-only from 21.1 | Many hand tools have no script command |

### 6.2 Picture repair and movement

| Tool | Page | Purpose | Steps | Since | Limits |
|---|---|---|---|---|---|
| Magic Mask 2 | Color, Fusion | Select a person or object | Stroke on subject > track both ways > check edges | 2 in 20 | Hair, blur, crossing people |
| IntelliTrack | Color, Fusion, Fairlight | Follow a point; also pan sound with it | Choose in Tracker > track | 19 | Hidden or blurred points |
| Smart Reframe | Edit | Turn wide video into vertical | Vertical timeline > Inspector > Smart Reframe > Auto or Reference Point > Reframe | ≤19† | Two people far apart; check every shot |
| Super Scale | Edit, Media | Enlarge small video with new detail | Inspector or Clip Attributes > Super Scale > 2x/3x/4x | ≤19†; Enhanced 3x/4x 20 | Heavy; cannot restore real lost detail |
| Speed Warp | Edit | Smooth slow motion by inventing frames | Retime Process Optical Flow > Motion Estimation Speed Warp | ≤19† | Crossing legs, water, railings |
| UltraNR and other noise reduction | Color | Clean dark, grainy video | Motion Effects > Temporal first, then Spatial/UltraNR | UltraNR 19 | Too much gives waxy skin; very slow |
| UltraSharpen | Effects | Sharpen slightly soft shots | Add effect, low strength | 21 | Does not rescue strong blur |
| Motion Deblur | Media Pool | Reduce blur from movement | Download model > Remove Motion Blur > Standard or Extreme | 21 | Makes a **new** file; fast corner-to-corner motion fails |
| Object Removal | Color | Erase a small moving thing | Mask and track > add effect > Scene Analysis | ≤19† | Needs clean background from other frames; grey patches = failure |
| Patch Replacer, Dust Buster, Dirt Removal, Frame Replace, Deflicker | Color/Effects | Cover marks, dust, bad frames or flicker | Add effect; choose the damaged area | ≤19† | Moving textures reveal patches |

### 6.3 Depth, faces and light

| Tool | Page | Purpose | Steps | Since | Limits |
|---|---|---|---|---|---|
| Depth Map | Color, Fusion | Greyscale guess of near and far | Add effect > adjust near/far > use as mask | v2 in 20 | Edges shimmer; glass and hair |
| CineFocus | Color, Photo | Background blur chosen after filming | Add > Focus > click subject > Aperture Size | 21 | Best on sharp phone footage; check hair and hands |
| Relight | Color | Add a pretend light | Surface map node > light node > place light | ≤19† | Cannot create true shadows; fakes easily |
| Face Refinement, Beauty | Color | Even skin, brighten eyes | Add > Analyze > small changes | ≤19† | Overuse looks plastic; side faces |
| Blemish Removal | Color, Photo | Reduce spots | Add > Strength low | 21 | Confused by dirt or face paint |
| Face Reshaper | Color | Change eyes, nose, mouth shape | Detect > track > sliders | 21 | Turning heads. Ask the person first |
| Face Age Transformer | Color | Make a face older or younger | Detect > track > age values | 21 | Hair and neck do not change |
| Surface Tracker, Warper | Color | Stick a picture to cloth; bend a shape | Draw mesh > track | ≤19† | Folds and blur |

**Do not** alter a real person's face or voice in a way that misleads viewers.

### 6.4 Words and sound

| Tool | Page | Purpose | Steps | Since | Limits |
|---|---|---|---|---|---|
| Create Subtitles from Audio | Edit | Automatic captions | Timeline > AI Tools > Create Subtitles from Audio | ≤19† | Check every line |
| Animated subtitles | Edit | Highlight each spoken word | Effects > Titles > Animated > drag to subtitle track header | 20 | Bad word timing shows |
| Speech Generator | Edit | Read typed text aloud | Timeline > AI Tools > Speech Generator | 21 | Short sentences only; tell viewers; languages (?) |
| Voice Convert | Edit | Same performance, different voice | Right-click > AI Tools > Voice Convert > model > Render | 20 | Own model needs ~10 min clean audio and hours; accent stays. **Written consent** |
| Voice Isolation, Dialogue Separator, Dialogue Matcher, Music Remixer, Music Editor, Beats, IntelliCut, Audio Assistant | Edit, Fairlight | See 1.4 | See 1.4 | 18.1–20 | See 1.4 |
| Dialogue Leveler | Edit, Fairlight | Even speech | See 1.4 | 18.1 | **Free** |

### 6.5 Looks, output and system

| Tool | Purpose | Since | Note |
|---|---|---|---|
| Film Look Creator, Film Grain, Halation | Film-like colour, texture, glow | 19 (Creator) | Add last, gently |
| Lens Blur, Tilt-Shift, Lens Flare, Lens Reflections, Aperture Diffraction, Cinematic Haze | Lens and air effects | ≤19† | One at a time |
| Motion Blur, Motion Trails, Smear | Add blur or trails | ≤19† | Good on fast graphics |
| Sharpen family, Soften and Sharpen, Texture Pop, Contrast Pop, Detail Recovery | Change fine detail | ≤19† | Halos if strong |
| Dehaze, Color Stabilizer, False Color | Clear mist; hold colour steady; exposure picture | ≤19† | False Color is for checking only |
| Above UHD, above 60 fps | Big or fast timelines | ≤19† | Rarely needed online |
| Dolby Vision, HDR10+, HDR scopes, MultiMaster trims | Professional HDR | MultiMaster 21; separate trims 21.1 | Needs a suitable monitor |
| Background rendering | Keep working during export | 21 | Can slow the Mac |
| Lens Correction, colour-fringe removal, AI deinterlacing | Straighten edges; fix fringes; fix comb lines in old TV footage | ≤19† | Not usually needed for phone video |
| Analog Damage, Pencil Sketch, Stylize, DCTL | Old or drawn styles; custom colour code | ≤19† | Short use |
| VR180/360, Apple Immersive, stereo 3D, Dolby Atmos sound, Fusion camera tracker, Cryptomatte | Headset, surround and 3D work | VR expanded 21 | Specialist; skip at first |
| Clean video on a second screen; Photo tethering | Picture-only display; camera by cable | Tethering 21 | Workspace > Video Clean Feed |
| Remote grading, rendering, monitoring host | Work or show pictures from afar | ≤19† | Network needed |

**Also Studio, for specialists:** encoder plug-ins, asset-management links, 96 kHz sound, Sony XAVC and HTJ2K formats, unlimited IMF/JPEG 2000 packages, vector warping. Nvidia RTX effects are not for Mac.

**AI-like but free:** Auto Color, Shot Match and gyroscopic stabilisation. **21.1.1** mainly added background scripting, trim-editor changes and fixes, not a new AI tool. **21.1.2** made IntelliSearch faster and expanded scripting.

Sources: ST for edition; R19, R20, N21, N211, R2111, D2112 for versions; MAN for steps and limits. Some "limits" combine the manual with (J).

---

## AI tools for travel clips (all Studio [S1])

*From `travel-styles/resolve.md`, section 11. [Sources and marks](../13-evidence/sources-and-labels.md#travel-stylesresolvemd)*

**IntelliSearch.** DaVinci Resolve > **Extras Download Manager** > Faster/Better model. Media Pool > **AI Clip Analysis** > Analyze for IntelliSearch (optional Identify Faces). Magnifier > Visual / Transcript / Metadata; All or Selected Bins; Full Clips or Segments; **Add as SmartBin** [S39]. Plain searches: "beach sunset", "train window", "street food" `[J]`. Check results; it may miss or mislabel. Face search on strangers: leave off unless needed `[J]`.

**AI Motion Deblur.** Extras model > Media Pool right-click > **AI Tools > Remove Motion Blur** > Mode **Standard**/Extreme, In/Out only, source resolution > **Render**. Makes a new clip; up to 60 s per second of footage. Good: slow pans, mild shake, subject central, higher fps. Bad: fast movement across the frame [S39]. Use before Speed Warp or a freeze `[J]`.

**UltraSharpen.** Resolve FX, one control: **Sharpen Amount**; for slightly soft or low-resolution clips [S39]. Start low, view at 100%, before grain `[J]`. It cannot rescue missed focus.

**CineFocus.** Resolve FX on a Color node; click the viewer to focus. Tabs Depth / Focus / Aperture / Result; Focus Distance is keyframeable; **Track Focus to Point**; Bokeh Quality [S39]. Mild aperture; check hair, leaves, glass `[J]`. Rack focus 12-20 frames `[J]`.

Needs 16 GB memory on Apple Silicon for advanced AI tools; macOS 15+ [S4].

---

## New features

*From `editing-craft/resolve.md`, section 5. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftresolvemd)*

| Version | Feature | Studio? | Tag |
|---|---|---|---|
| 20 | **IntelliScript**: right-click clips > AI Tools > Create New Timeline Using IntelliScript; matches speech to a plain text script, alternate takes on disabled tracks | Studio | verified: R20, MAN |
| 20 | Animated subtitles; Multicam SmartSwitch (cuts by speaker); Magic Mask 2 | Studio | verified: R20, MAN |
| 20 | Audio Assistant, Music Editor, IntelliCut | Edition unclear | verified (exists): R20 |
| 20 | Music beat detection: right-click music > **Detect Music Beats**, turn on snapping (N), place cuts on lines | Studio | verified (exists): R20; community-tested: BEAT |
| 20 | MultiText | No Studio mark found | verified (exists): R20 |
| 21 | Photo page; IntelliSearch; Speech Generator; CineFocus; face tools; motion deblur; slate ID | AI tools mostly Studio; check badge | verified: NFG21, MAN |
| 21 | Lottie/OGraf graphics, better keyframes, subtitle fades and spell check | Edition unclear | verified: NFG21, MAN |
| 21.1 | AI assistant connection | Studio | verified: PR211 |
| 21.1 | Inspector presets, viewer trim handles, improved music editor, marker PDF | Edition unclear | verified: NS211 |
| 21.1.1 | Trimming several edit points; audio-only trim view | Edition unclear | verified: R2111 |

Reports say 21.1 also moved Python scripting to Studio [community-tested: LIM]. This does not affect a Studio owner.

## New features by version

*From `clips-and-motion/04-motion-resolve.md`, section 3d. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion04-motion-resolvemd)*

| Version | Feature | Source |
|---|---|---|
| 20.0 | **MultiText**: many text layers in one title; Point, Text Box and Circle text; wrap/clip to box | [primary] S2 |
| 20.0 | Animated subtitles, e.g. Word Highlight template on the subtitle track (**Studio**) | [primary] S2 |
| 20.0 | Keyframe Editor and Curve Editor on the Edit page; ease in/out buttons | [primary] S2 |
| 20.0 | Vector Warp / Vector Transform / Vector Denoise (Studio); deep-image tools (Studio) | [primary] S2 |
| 20.0 | Magic Mask v2: click-based, paint touch-up (Studio) | [primary] S2 |
| 20.0 | Default start frame for Fusion comps in Project Settings; affects scripts that assume frame 0 | [primary] S2; script warning [U] |
| 21.0 | Krokodove toolset built in, also as Edit effects | [primary] S1 |
| 21.0 | Improved Macro Editor, publishes to Edit effects | [primary] S1; [secondary] S11 |
| 21.0 | Fusion animation driven by Fairlight audio | [primary] S1 |
| 21.0 | Lottie and OGraf (HTML graphics) support | [primary] S1 |
| 21.0 | Emoji/colour fonts, font browser, spell check; MultiText pivot, align, **CSV import** | [primary] S1 |
| 21.0 | Fusion effects, generators and text keyframable in the Edit Keyframe Editor | [primary] S1 |
| 21.0 | Keyframe loop, ping-pong, reverse, stretch; 4-point bezier retime | [secondary] S11 |
| 21.0 | Multi-Inspector, nudge spline keys, SpeedWarp node | [primary] S1 |
| 21.1 | 25+ more Krokodove shape/3D tools; OpenPBR material; animated OGraf clips with frame/ease/scale controls | [secondary] S9, S10, S12 |
| 21.1 | Macro Editor loads and saves multi-template DRFX bundles, thumbnails, category choice | [secondary] S9, S10 |
| 21.1 | Import external camera tracks; tracker trim and reference frame | [secondary] S9, S10 |
| 21.1 | Fairlight Animator high/low-pass filters; Inspector presets | [secondary] S10 |

S1 was read as a **contents list with page numbers** (Fusion section pp. 108–144), not the full descriptions.
**Conflict:** Krokodove count is "over 70 new graphics" in S1 and S9, but "over 100" motion tools in S8 and S11. Do not quote a number.
Dates: 21.0 final, article 2 June 2026 (S11); 21.1, articles 7–8 Sept 2026 (S10, S12).

---
