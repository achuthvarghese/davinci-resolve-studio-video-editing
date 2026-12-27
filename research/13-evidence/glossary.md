# Word lists

Start with the full term list. The three shorter lists from the long guides follow it, unchanged.

## Full term list

*From `cinematic-terms/`, 27 December 2026. [Sources and marks](sources-and-labels.md#cinematic-termsshot_camera_light_termsmd)*

400 terms in three parts. Where a term was listed twice, the two rows were joined and the second version follows "Also:". A few words mean two things, such as clipping in sound and in pictures; those keep two rows.

Most meanings are normal film usage, and menu names come from manuals, guides and earlier notes, so check them on screen. Nothing was tried on real camera footage.

| Mark | Meaning |
|---|---|
| A link, D or Doc | Read on the linked page, or in a source named in the notes |
| T or Tested | The function worked in Resolve on a Mac, on generated clips. The menu words were not tested |
| [Notes] or Notes | From earlier notes here, which name their own sources |
| C, [C] or Craft | Normal film usage; no page was opened for it |
| [K] or Check | General Resolve knowledge, not confirmed. Check on screen |
| J, [J] or Judgement | Advice |
| [A] | Arithmetic |
| Method | A way of working, not one button |

**After filming?** POST: can be made in Resolve. PART: can be imitated, with a visible limit. FILM: must be filmed. FIX: Resolve only repairs or protects it. "Free?" means the tool was not on Blackmagic's Studio-only list; it was not tested in the free version. "Manual" links go to an independent copy of the manual.

**Source codes:** [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) StudioBinder shots; [SL](https://www.studiobinder.com/blog/film-lighting-terms/) StudioBinder lighting; [CU](https://filmglossary.ccnmtl.columbia.edu/term) Columbia Film Language Glossary (term list only, used for names); [WK](https://en.wikipedia.org/wiki/Glossary_of_motion_picture_terms) Wikipedia film glossary; [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) Blackmagic's 21.1 Studio feature list; [N21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf) Blackmagic 21 New Features Guide; [FX17](https://ltbits.github.io/davinci-resolve-manuals/DR17/DR17-RM-12–ResolveFXOverview.pdf) Blackmagic Resolve 17 manual, Resolve FX part (old, but official); [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) and [CS](https://davinciresolveclub.com/davinci-resolve-stabilize-video.md) DaVinci Resolve Club, a third-party guide; [FI](https://blog.frame.io/2024/08/15/what-is-resolves-new-film-look-creator-plugin/) Frame.io; [A17](https://www.apple.com/qa/iphone-17-pro/specs/) [A13](https://support.apple.com/en-ie/111873) [FCC](https://www.apple.com/newsroom/2025/09/apple-announces-final-cut-camera-2-0/) Apple; [I360](https://www.insta360.com/product/insta360-oners) [BT](https://onlinemanual.insta360.com/oner/en-us/editing/bullettime) Insta360; [TU](https://tryuncle.com/learn/davinci-resolve/davinci-resolve-360-video-editing-tutorial.md) third-party 360 tutorial; [FT](https://forum.blackmagicdesign.com/viewtopic.php?p=733857) Blackmagic forum.

### 1. Shots, camera, light and composition

#### Shot sizes

| Term | Also called | Plain meaning | Use it when | In Resolve | After filming? | Marks |
|---|---|---|---|---|---|---|
| Establishing shot | - | Shows where the scene is, usually near its start | A new place or time | Edit page: place first; add a Text+ place name. Use Dynamic Zoom for slight life | FILM (choose from existing wides) | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [WK](https://en.wikipedia.org/wiki/Glossary_of_motion_picture_terms) [Notes] |
| Extreme wide shot | EWS, ELS, extreme long | Person tiny in a large place | Scale, isolation | Hold it longer on a phone screen. Do not crop | FILM | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [Notes] |
| Wide shot | WS, long shot; full shot is the tighter version | Whole body and surroundings | Movement, place, group | Inspector > Transform > Zoom to trim edges | FILM; can be cut down from an EWS | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) |
| Medium wide | MWS, medium long; "American" is used loosely for this or the cowboy | About knees up | Walking, groups | Transform Zoom and Position from a wide | PART by crop | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [C] |
| Cowboy shot | - | About mid-thigh up | Stance, hands, objects at the hip | Same crop. Do not cut at the knee joint | PART by crop | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [C] |
| Medium shot | MS | Waist up | Talking with gestures | Same crop | PART by crop | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) |
| Medium close-up | MCU | Chest up | Interview, vertical video | Same crop; Smart Reframe for 9:16 | PART by crop | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| Close-up | CU | Face or one object fills the frame | Emotion, reaction | Crop only if the file has spare pixels; then light UltraSharpen | PART; perspective stays that of the original distance | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [N21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf) [J] |
| Extreme close-up | ECU | Eye, finger, texture | Tension, detail | Super Scale can help, but it cannot add missing real detail | FILM | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) |
| Insert shot | detail shot, Insert shot, cut-in | A close detail inside the scene: key, screen, ticket. Also: Closer view of something in the scene | Making one fact clear. Also: Show the detail | V2 over the main shot; match colour with the scene. Also: F12 on V2. Not the same as the F9 *insert edit* | FILM; may be shot later | [Notes] [C]; Craft |
| Macro shot | - | A very small thing filmed from very near | Food, insects, fabric | Stabilise; CineFocus cannot replace true macro | FILM | [A17](https://www.apple.com/qa/iphone-17-pro/specs/) [J] |

#### Viewpoint, groups and coverage

| Term | Also called | Plain meaning | Use it when | In Resolve | After filming? | Marks |
|---|---|---|---|---|---|---|
| Point of view | POV | We see what a person sees | Involvement, action | Cut looker > view > reaction. Add light movement with Camera Shake (Studio on the older list [Notes]) if too still | FILM | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [Notes] |
| Over-the-shoulder | OTS; over-the-hip is lower | One person seen past another | Conversation | Keep eyelines and sides consistent. A masked foreground layer can fake it | FILM; PART with layers | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [J] |
| Single / two-shot / three-shot | - | One, two or three people in frame | Focus on one person / relationship / group | Split a wide two-shot into two singles by cropping copies | PART: singles from a two-shot | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [J] |
| Master shot | - | One take of the entire scene, wide enough to cover it | Safety and geography | Put on V1, then lay close-ups on V2 | FILM | [C] |
| Coverage | - | All the angles filmed for one scene. Also: Same moment from several sizes and angles | Freedom to cut. Also: Planning | Bins per scene; Sync Bin or multicam if angles ran together | FILM | [C] [K]; Method |
| A-roll | - | The main footage: speaker or main action | Spine of the edit | V1 with its sound | FILM | [C] |
| B-roll | cutaway footage | Supporting shots. Also: Extra pictures around the main one | Showing what is said, hiding cuts. Also: Cover cuts, show things | V2 above A-roll, or Place on Top; mute or lower its sound. Also: Place on Top, F12 | FILM; also photos and maps | [Notes] [K]; Notes |
| Cutaway | - | A shot of something outside the main action. Also: Look at something else, then return | Hiding a jump, compressing time. Also: Hide a speech cut | V2 across the cut. Also: F12 on V2 | FILM; any suitable clip works | [C]; Craft |
| Reaction shot | - | Someone responding | Comedy, emotion. Also: Give a moment meaning | Let it sit after the event; use a J or L cut. Also: F12, with an L-cut | FILM | [C]; Craft |

#### Angles

| Term | Also called | Plain meaning | Use it when | In Resolve | After filming? | Marks |
|---|---|---|---|---|---|---|
| Eye level | shoulder level is just below | Lens at the subject's eye height | Neutral, equal view | Small Pitch corrections only | FILM | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) |
| Low angle | hip, knee, ground level are steps down | Lens looks up | Height, power, speed near the road | Transform > Pitch can ease converging lines, not change viewpoint | FILM | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) |
| High angle | - | Lens looks down | Layout, smallness | As above | FILM | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) |
| Top-down | overhead, bird's eye, flat lay | Straight down | Food, hands, maps, patterns | Rotation Angle to square it to the frame | FILM | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) |
| Aerial shot | drone shot | From high in the air | Geography, scale | Stabilise; Dehaze for mist | FILM; a long 360 pole gives a small version | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [J] |
| Dutch angle | canted, Dutch tilt | Horizon tilted on purpose | Unease, energy | Transform > Rotation Angle, then Zoom to hide corners | POST | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [CU](https://filmglossary.ccnmtl.columbia.edu/term) [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) |

#### Basic moves

| Term | Also called | Plain meaning | Use it when | In Resolve | After filming? | Marks |
|---|---|---|---|---|---|---|
| Locked-off shot | static, fixed | Camera does not move | Calm, comedy, performance | Stabilization > Camera Lock, then Stabilize; hide edges with Zoom | PART; best on a tripod | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [CS](https://davinciresolveclub.com/davinci-resolve-stabilize-video.md) |
| Pan | - | Camera turns left or right on the spot | Follow, connect, reveal | Keyframe Position X on an enlarged clip, or Dynamic Zoom with two equal boxes side by side | PART: slides over the crop | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) [J] |
| Tilt | - | Camera turns up or down on the spot | Tall buildings, head-to-toe reveal | Keyframe Position Y; Pitch adds a slight perspective change | PART | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) |
| Zoom | - | Lens or crop enlarges; camera stays | Emphasis, observation | Dynamic Zoom or Zoom keyframes; set Ease | POST | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) |
| Dolly / push-in and pull-out | pull-back, dolly in/out | Camera travels nearer or farther | Growing tension / revealing context, goodbye | Dynamic Zoom only enlarges. Green is the start and red the end; Swap reverses | PART: no parallax | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) [Notes] |
| Truck | crab; a sideways tracking shot | Camera slides sideways | Depth, streets, landscapes | For photos: split layers and move near layers faster | FILM; PART for layered stills | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [Notes] |
| Pedestal | boom up/down | Whole camera rises or sinks, staying level | Eye-height changes, small reveal | Position Y imitates it without depth | FILM | [C] [J] |
| Crane, jib or drone rise | - | Large sweeping rise | Openings and endings | Smooth with Stabilization, modest strength | FILM | [CU](https://filmglossary.ccnmtl.columbia.edu/term) [Notes] |
| Tracking shot | following, leading, trucking | Camera travels with the subject | Walks, rides, energy | Stabilization > Perspective or Similarity; lower Smooth keeps more of the original motion | FILM; FIX shake | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [CU](https://filmglossary.ccnmtl.columbia.edu/term) [CS](https://davinciresolveclub.com/davinci-resolve-stabilize-video.md) |
| Orbit | arc, circular tracking | Camera circles the subject | Monuments, products, hero moment | Stabilise; ramp speed at the prettiest side | FILM | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [J] |
| Handheld | - | Small human movement | Presence, urgency | Keep some: Strength below 1. To add it: Camera Shake, small amount | PART | [CS](https://davinciresolveclub.com/davinci-resolve-stabilize-video.md) [CU](https://filmglossary.ccnmtl.columbia.edu/term) [Notes] |
| Gimbal / Steadicam shot | - | Motorised or balanced smooth travel | Walk-throughs, elegant follows | Stabilization imitates smoothness, not the path | FILM; PART | [CU](https://filmglossary.ccnmtl.columbia.edu/term) [CS](https://davinciresolveclub.com/davinci-resolve-stabilize-video.md) [J] |
| Crash zoom | snap zoom | Very fast zoom | Comedy, shock | Zoom keyframes over about 4 to 8 frames, eased; optional Zoom Blur | POST | [FX17](https://ltbits.github.io/davinci-resolve-manuals/DR17/DR17-RM-12–ResolveFXOverview.pdf) [J] |
| Dolly zoom | Vertigo effect, zolly | Camera travel and zoom cancel out; background warps | Realisation, once per video | Film a steady walk toward the subject in 4K, then keyframe Zoom from large to 1.0 so the subject stays the same size | PART: needs a real moving shot | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [Notes] |

#### Longer and special moves

| Term | Also called | Plain meaning | Use it when | In Resolve | After filming? | Marks |
|---|---|---|---|---|---|---|
| Reveal | - | Movement or an object uncovers the subject | First sight of a place | Cut at the uncovering; or animate Crop or a masked wipe | PART | [C] [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) |
| Parallax | - | Near things pass faster than far things | Depth cue in any travelling shot | 2.5D photo: layers in Fusion, or Depth Map used as a matte | FILM; PART for stills | [Notes] [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| One-take | oner, long take | A long shot with no cut | Immersion, place tours | Hide joins on whips, walls or dark frames; match colour across the join | FILM; joins POST | [WK](https://en.wikipedia.org/wiki/Glossary_of_motion_picture_terms) [J] |
| Invisible (hidden) cut | - | Two shots look like one | Extending a one-take | Align the wipe object with a mask; add a short dissolve or Smooth Cut | POST with planned footage | [Notes] [K] |
| Timelapse | - | Long time shown quickly, camera nearly still | Clouds, traffic, sunset | Change Clip Speed, or import stills as a sequence; Deflicker (Studio); temporal noise reduction can hide small shimmer | POST from any long clip | [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [K] [J] |
| Hyperlapse | Insta360 TimeShift is similar | Timelapse while the camera travels | Walk to a monument | Speed up first, make a compound clip, then Stabilise and crop; Deflicker | PART: needs steady travel | [I360](https://www.insta360.com/product/insta360-oners) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [J] |
| FPV shot | - | Fast first-person drone flight | Rides, gaps, speed | Speed ramp; Motion Blur (Studio); do not over-stabilise | FILM | [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [J] |
| Slow motion | - | Action slower than life | Water, dance, detail | 120 fps on a 24 fps timeline = 20% with real frames [A]. Otherwise Optical Flow, or Speed Warp (Studio) | Best FILMED; PART | [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| Horizon lock | horizon levelling | Horizon stays level when the camera rolls | Bikes, boats, running | Do it in Insta360 first. In Resolve: Rotation Angle keyframes, or Stabilization > Similarity | PART; easy from 360 | [I360](https://www.insta360.com/product/insta360-oners) [J] |
| Invisible selfie stick shot | third-person view | 360 camera erases its thin pole, so it seems to float | Solo travel, fake drone | Stitch and reframe in Insta360 Studio, then edit. Clean leftovers with Patch Replacer or Object Removal (Studio) | FILM with 360 lens | [BT](https://onlinemanual.insta360.com/oner/en-us/editing/bullettime) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [J] |
| 360 reframing | virtual camera, keyframed 360 | A normal picture is chosen from a sphere later | Hands-free action | Insta360 Studio is simplest. In Resolve: Fusion Spherical Camera with keyframed rotation, or a reframe plug-in | POST from 360 | [TU](https://tryuncle.com/learn/davinci-resolve/davinci-resolve-360-video-editing-tutorial.md) [J] |
| Tiny planet | little planet; inside-out version is rabbit hole | The ground curls into a ball | Opening, playful map-like transition | KartaVR Reframe360 Ultra: Tiny Planet Projection slider. Or make it in the Insta360 app | POST from 360 only | [FT](https://forum.blackmagicdesign.com/viewtopic.php?p=733857) |
| Bullet time | - | Slow view circling the person, made by swinging the camera on a pole | Hero moment | Film in the camera's mode, retime in the Insta360 app or Resolve | FILM; 360 lens needed | [BT](https://onlinemanual.insta360.com/oner/en-us/editing/bullettime) [I360](https://www.insta360.com/product/insta360-oners) |

#### Lens and focus

| Term | Also called | Plain meaning | Use it when | In Resolve | After filming? | Marks |
|---|---|---|---|---|---|---|
| Focal length | - | Number in mm saying how much the lens magnifies | Wide for place, long for faces and compression | Transform Zoom imitates a longer view, not a wider one | FILM | [C] [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) |
| Field of view | FOV, angle of view | How much of the scene the lens sees | Planning distance | Zoom narrows it. 360 footage lets you choose it later | PART: narrower only | [TU](https://tryuncle.com/learn/davinci-resolve/davinci-resolve-360-video-editing-tutorial.md) [C] |
| Wide-angle distortion | barrel, fisheye | Straight lines bow; edges stretch | Action energy; avoid for faces and buildings | Inspector > Lens Correction > Analyze, then adjust Distortion (Studio); centre people | FIX | [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [CU](https://filmglossary.ccnmtl.columbia.edu/term) |
| Perspective compression | telephoto look | Far things look stacked close behind the subject | Mountains behind a person | Cropping a shot taken from far away gives the same perspective | FILM from far away | [C] |
| Depth of field | DoF | How much, front to back, is sharp | Deep for places, shallow for faces | Reduce with CineFocus or Lens Blur (both Studio) | PART: can be reduced, not extended | [N21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| Shallow focus / deep focus | - | Narrow sharp zone / everything sharp | Isolating / showing layers | CineFocus: click subject, set Aperture Size and Depth of Field | PART: shallow only | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [N21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf) |
| Bokeh | - | The look of out-of-focus areas, mainly lights | Night portraits | CineFocus > Shaped Bokeh, Number of Blades, Rotation, Curvature, Boost Highlights | PART | [N21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf) |
| Rack focus | focus shift; a focus pull keeps a moving subject sharp | Focus moves between subjects | Guiding attention without a cut | CineFocus: keyframe Focus Distance; Track Focus to Point follows someone | PART | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [N21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf) |
| Soft focus | diffusion, mist-filter look | Gentle softness, usually with glow | Dreams, memory, flattering skin | Glow at low strength, or Film Look Creator > Bloom | POST | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [FX17](https://ltbits.github.io/davinci-resolve-manuals/DR17/DR17-RM-12–ResolveFXOverview.pdf) [FI](https://blog.frame.io/2024/08/15/what-is-resolves-new-film-look-creator-plugin/) |
| Split diopter | - | Near and far subjects sharp, blurred seam between | Tension between two layers | Combine two locked-off focus takes with a soft mask | PART | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [J] |
| Tilt-shift | miniature look | A narrow band is sharp, so places look like toys | High view of streets | Tilt Shift Blur (Studio), faster speed, more colour | POST | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| Anamorphic look | - | Lens squeezes a wide view: oval bokeh, streak flares, wide frame | Film feel, night city | CineFocus > Anamorphic Lens and Anamorphism; Lens Flare streak; wide blanking | PART. For squeezed footage set pixel aspect in Clip Attributes [K] | [N21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf) [FX17](https://ltbits.github.io/davinci-resolve-manuals/DR17/DR17-RM-12–ResolveFXOverview.pdf) [C] |
| Lens flare | - | Streaks and ghosts from a bright source | Sun, headlights | Effects > Lens Flare (Studio). Track the source and hide it when covered | POST | [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [FX17](https://ltbits.github.io/davinci-resolve-manuals/DR17/DR17-RM-12–ResolveFXOverview.pdf) |
| Aperture star | sunstar, diffraction | Bright points become star shapes | Night streets, sun behind edges | Aperture Diffraction (Studio) | POST | [FX17](https://ltbits.github.io/davinci-resolve-manuals/DR17/DR17-RM-12–ResolveFXOverview.pdf) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| Chromatic aberration | colour fringing | Coloured edges near the frame border | Remove for clean; add for an old lens | Chromatic Aberration Removal (Studio); or CineFocus's option to add it | POST / FIX | [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [N21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf) |

#### Exposure, movement and sensor

| Term | Also called | Plain meaning | Use it when | In Resolve | After filming? | Marks |
|---|---|---|---|---|---|---|
| Shutter speed / shutter angle | - | Exposure time per frame. Angle = time x fps x 360 | Controls smear | No undo in Resolve; see motion blur | FILM | [Notes] [A] |
| 180-degree shutter rule | - | Exposure lasts half the frame time: 1/48 at 24 fps, 1/60 at 30 fps | Natural movement | If too crisp: Motion Blur (Studio). Outdoors, an ND filter is needed | FILM; PART | [Notes] [A] [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| Motion blur | shutter blur, 180-degree look | Smear from movement in a frame. Also: Smear made by movement | Smooth pans; hides stepping. Also: Very fast-shutter action clips | Add: Resolve FX Motion Blur. Reduce: Media Pool > AI Tools > Remove Motion Blur, which makes a new clip. Also: Color > Motion Effects > Motion Blur (Studio); Fusion node > Settings > Motion Blur | POST / FIX | [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [N21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf); C; D [manual, Motion Blur](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/the-motion-effects-and-blur-palettes/spatial-noise-radius-and-reduction-limits.md) |
| Aperture | f-number, iris | Size of the lens opening | Light and focus depth | CineFocus Aperture Size imitates blur only | FILM | [N21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf) [C] |
| ND filter | - | Dark glass for the lens | Bright sun with slow shutter | No equivalent for clipped highlights | FILM | [C] |
| ISO | gain | Brightening applied to the sensor signal | Dark scenes, as low as possible | Raising Gain also raises noise | FILM | [C] |
| Noise | - | Unwanted random specks | Remove before grading or enlarging | Color > Motion Effects: Temporal first, then Spatial or UltraNR (Studio) | FIX | [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [Notes] |
| Bloom | glow | Highlights spread softly | Lamps, dreamlike sun | Glow, or Film Look Creator > Bloom; high threshold | POST | [FX17](https://ltbits.github.io/davinci-resolve-manuals/DR17/DR17-RM-12–ResolveFXOverview.pdf) [FI](https://blog.frame.io/2024/08/15/what-is-resolves-new-film-look-creator-plugin/) [Notes] |
| Gate weave / flicker | - | Slight film wobble / brightness pulsing | Old-film feeling | Film Look Creator > Gate Weave, Flicker. Unwanted flicker: Deflicker | POST | [FI](https://blog.frame.io/2024/08/15/what-is-resolves-new-film-look-creator-plugin/) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| Rolling shutter | jello, skew | Rows are read at different times, so fast lines lean or wobble | Avoid with trains, props and whips | Stabiliser cannot fully fix it | FILM (avoid) | [CS](https://davinciresolveclub.com/davinci-resolve-stabilize-video.md) [C] |
| Moire | - | False patterns on fine lines or cloth | Avoid: step closer or change angle | Slight blur in a tracked Window | FIX, limited | [C] [J] |

#### Frame shape and capture area

| Term | Also called | Plain meaning | Use it when | In Resolve | After filming? | Marks |
|---|---|---|---|---|---|---|
| Open gate | - | Recording the whole sensor, usually taller than 16:9 | One shot for wide and vertical | Full-size file on the timeline, then Position and Zoom | FILM | [FCC](https://www.apple.com/newsroom/2025/09/apple-announces-final-cut-camera-2-0/) |
| Sensor crop | crop mode, crop factor | Only part of the sensor is used, so the view is narrower | Extra reach; watch noise | Cannot restore the missing sides | FILM | [C] |

#### Time of day and natural light

| Term | Also called | Plain meaning | Use it when | In Resolve | After filming? | Marks |
|---|---|---|---|---|---|---|
| Golden hour | magic hour | Low warm sun near sunrise and sunset; long shadows | Arrival, romance, endings | Warm Temp, soft Glow. Long shadows cannot be added | FILM; PART colour | [Notes] |
| Blue hour | dusk, civil twilight | Blue sky after sunset or before sunrise, with lamps on | City openings, calm | Keep blue in balance; protect warm lamps with a Qualifier | FILM; PART colour | [Notes] [K] |
| Ambient (available, natural) light | - | Light already in the place | Documentary travel | Match shots; do not remove the place's colour | FILM | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [J] |
| Volumetric light | god rays, light shafts | Beams made visible by mist or dust | Forest, temple, morning | Light Rays: Source Threshold, Length, Soften; or Cinematic Haze (Studio) | PART | [FX17](https://ltbits.github.io/davinci-resolve-manuals/DR17/DR17-RM-12–ResolveFXOverview.pdf) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [Notes] |

#### Placed light

| Term | Also called | Plain meaning | Use it when | In Resolve | After filming? | Marks |
|---|---|---|---|---|---|---|
| Key light | - | Main light on the subject | Shaping a face | Brighten one side with a soft tracked Window, or Relight (Studio) | FILM; PART | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| Fill light | - | Softens key shadows | Interviews, friendly look | Lift face shadows with a Window or curves; watch noise | PART | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [K] |
| Bounce light | - | Light reflected from a wall, board or shirt | Cheap soft fill | As fill | FILM | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) |
| Back light | - | Light from behind | Separation, hair, dust | Relight behind plus Magic Mask, weak | FILM; PART | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [Notes] |
| Rim light | kicker, edge light | Thin bright outline | Dark background | As above | PART | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [Notes] |
| Three-point lighting | - | Key, fill and back together | Interview, product | Window for each job; do not overdo | FILM | [C] |
| Hard light | - | Small or distant source; sharp shadow edge | Drama, noon, texture | Adding contrast does not sharpen shadow edges | FILM | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [J] |
| Soft light | - | Large or diffused source; smooth shadow edge | Faces, food | Lower contrast and face shine imitate it slightly | FILM; PART | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [J] |
| Motivated light | - | Added light seems to come from something in the scene | Any added light | Relight from the lamp or window side, same colour | PART | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [Notes] |
| Practical light | practicals | Lamp or screen visible in shot and lighting it | Cafe, room, street | Window on the lamp, small gain and Glow | FILM; PART | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [Notes] |
| Negative fill | - | Black material removes bounced light, deepening one side | Flat faces on cloudy days | Darken one side of the face with a soft tracked Window | FILM; PART | [C] [J] |
| Top light / underlight | - | Light from overhead / from below | Stark / eerie | Relight can only hint at it | FILM | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [J] |
| Side or split light | - | One half of the face lit | Conflict, mystery | Strengthen with a Window on the dark half | FILM; PART | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [J] |
| Rembrandt light | - | Small light triangle on the darker cheek | Serious portrait | Enhance only | FILM | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) |

#### Overall mood

| Term | Also called | Plain meaning | Use it when | In Resolve | After filming? | Marks |
|---|---|---|---|---|---|---|
| High key | - | Bright, low contrast | Cheerful, clean, products | Raise Gamma, soften contrast; keep skin below clipping | PART | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [K] |
| Low key | - | Mostly dark, high contrast | Drama, night | Lower midtones, keep one lit subject; check on a phone | PART | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [J] |
| Chiaroscuro | - | Strong sculpted light against dark | Painterly portraits, temples | Windows to darken surroundings round existing light | PART: needs directional light | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [CU](https://filmglossary.ccnmtl.columbia.edu/term) |
| Silhouette | - | Dark subject on a bright background | Sunset, scale, privacy | Expose for sky; pull shadows down | FILM; PART if backlit | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [Notes] |
| Contrast ratio | - | Difference between lit and shaded side | Setting mood | Scopes, Contrast and Pivot | PART | [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [K] |
| Colour contrast | teal-orange, warm/cool | Different hues separate subject and background | Night streets, sunsets | Hue curves or Qualifier; protect skin | POST | [C] [K] |

#### Composition

| Term | Also called | Plain meaning | Use it when | In Resolve | After filming? | Marks |
|---|---|---|---|---|---|---|
| Rule of thirds | - | Subject near lines dividing the frame in three | Quick balanced start | Position X/Y with a viewer grid or safe-area guide | POST within crop | [Notes] [K] |
| Centre framing / symmetry | - | Subject or mirror line in the middle | Temples, corridors, vertical video | Rotation Angle, Position, Yaw to square it | PART | [Notes] [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) |
| Leading lines | - | Lines guide the eye to the subject | Roads, rails, steps | Crop so the line enters from a corner; darken distractions | FILM; PART | [Notes] [J] |
| Headroom | - | Space above the head | Every person shot | Position Y after a small Zoom | POST if filmed loose | [Notes] |
| Lead room | looking room, nose room | Space in front of gaze or movement | Walking, driving, talking | Position X; keyframe to follow | POST if filmed loose | [Notes] |
| Negative space | - | Large quiet empty area | Titles, loneliness, scale | Position subject aside; Text+ in the space | FILM; PART | [Notes] |
| Frame within a frame | - | Door, window or arch surrounds subject | Looking into a place | A masked foreground can imitate it | FILM; PART | [Notes] [J] |
| Foreground element | dirty frame | Something near the lens at the edge | Depth, secrecy | Overlay a blurred leaf or crowd clip with a mask | FILM; PART | [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [Notes] [J] |
| Layers | foreground, middle, background | Several distances in one frame | Depth with small-sensor cameras | Depth Map as a matte to darken or haze the distance | FILM; PART | [Notes] [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| Visual weight and balance | - | Bright, large, sharp or colourful parts pull the eye | Fixing cluttered frames | Lower brightness or saturation of distractions with Windows | PART | [C] [J] |
| Clean frame / tangent | - | No poles from heads or edges just touching | Portraits, signs | Reposition; Object Removal or Patch Replacer (Studio) | FIX | [C] [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |

#### Continuity and staging

| Term | Also called | Plain meaning | Use it when | In Resolve | After filming? | Marks |
|---|---|---|---|---|---|---|
| 180-degree line | axis of action; crossing is "jumping the line" | Stay on one side so people keep their screen sides | Dialogue, vehicles | Bridge with a neutral, moving or wide shot. Horizontal flip only if no text, watch or landmark shows | FILM; PART | [WK](https://en.wikipedia.org/wiki/Glossary_of_motion_picture_terms) [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) [J] |
| 30-degree rule | - | Move at least 30 degrees between shots of one subject | Avoiding accidental jump cuts | Change size clearly with a punch-in, or insert B-roll | FILM; PART | [WK](https://en.wikipedia.org/wiki/Glossary_of_motion_picture_terms) [J] |
| Eyeline match | - | Cut from a looker to what they see, with matching direction. Also: Person looks; we see what they see | POV scenes, conversation. Also: Conversations, views | Order the clips; flip carefully. Also: Cut just after the look settles | FILM; PART | [CU](https://filmglossary.ccnmtl.columbia.edu/term) [J]; Craft |
| Screen direction | - | Which way people or vehicles move on screen | Journeys: keep one main direction | Transform > Flip, or cut via a head-on shot | FILM; PART | [WK](https://en.wikipedia.org/wiki/Glossary_of_motion_picture_terms) [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) |
| Clean entrance and exit | - | Subject enters and leaves an empty frame | Joining places | Keep handles; cut on the empty frame | FILM | [C] |
| Continuity | - | Clothes, props, light and position agree | Any scene | Shot Match and colour fixes for light; cutaway for props | FILM; FIX | [C] [K] |
| Blocking | staging | Planned positions and movement of people | Movement without many cuts | Smart Reframe may follow, not redesign | FILM | [WK](https://en.wikipedia.org/wiki/Glossary_of_motion_picture_terms) [J] |
| Mise-en-scene | - | Everything placed before the camera: place, props, clothes, light, people | Making meaning without words | Colour and mask adjustments only | FILM | [CU](https://filmglossary.ccnmtl.columbia.edu/term) [C] |

### 2. Files, planning, timeline, cutting and sound

#### Files and organisation

| Term | Also called | Plain meaning | Use it when | In Resolve | Marks |
|---|---|---|---|---|---|
| Offload | ingest, dump | Copy a card to a drive | After every shoot | Media > Clone Tool > Add Job | Doc |
| Checksum | hash, MD5, verified copy | A fingerprint proving two files match | Before wiping a card | Clone Tool option menu > Checksum | Doc |
| 3-2-1 backup | - | 3 copies, 2 kinds of storage, 1 elsewhere | Always | Clone Tool takes several destinations | Doc |
| Camera original | source, master clip | The untouched file from the camera | Final colour and export | Playback > Proxy Handling > Prefer Camera Originals | Notes |
| Project library | database | Resolve's store of projects | Back up weekly | Project Manager > Project Libraries > "i" > Back Up | Notes |
| Project file | `.drp` | One project without video | Daily safe copy | File > Export Project | Doc |
| Timeline file | `.drt` | One timeline without video | Sharing or saving a version | File > Export > Timeline | Tested; path Check |
| Project archive | `.dra` | Project with its media | Finished or moving computer | Project Manager > right-click project > export archive | Doc; wording Check |
| Live Save | - | Saves while you work | Leave on | Preferences > User > Project Save and Load | Doc |
| Project and timeline backups | - | Dated older versions | Before risky changes | Same panel; right-click timeline > Restore Timeline Backup | Doc |
| Bin | folder | A folder inside the project | First ten minutes | Media Pool > right-click > Add Bin | Tested |
| Smart Bin | - | Folder that fills itself by rules | Sort by camera, day, rating | Media Pool menu > Show Smart Bins > Create Smart Bin | Doc |
| Power Bin | - | Folder seen in every project of a library | Logos, titles, sounds | Media Pool menu > Show Power Bins | Notes |
| Metadata | clip info | Facts stored with a clip | Camera, place, take | Media > Metadata panel | Tested |
| Keyword | tag | A search word | "beach", "drone" | Metadata panel > Keywords | Notes |
| Rating | stars, good take | How good a clip is | First viewing | Star ratings in the Media Pool, new in 21 | Doc |
| Clip colour | - | Colour on the clip block | Show camera or type | Right-click > Clip Color | Tested; menu Check |
| Flag | - | Small sign on the **source** clip | Needs attention | Flag button on timeline toolbar, or G | Tested; key Check |
| Marker | note, locator | A note on one frame | Beats, fixes, chapters | M; M twice to write | Tested; key Check |
| Camera # | angle name, reel | A, B, C, D per camera | Sync Bin and multicam | Metadata panel > Camera # | Doc |
| Timecode | - | Clock address of each frame | Syncing and notes | Clip Attributes > Timecode; many clips at once in 21.1 | Doc; tab Check |
| Clip Attributes | - | How Resolve reads a file: rate, sound, alpha | Wrong speed or silent sound | Media Pool > right-click > Clip Attributes | Notes |
| Offline | missing media | Resolve cannot find the file | After moving files | Red picture; 21 has an offline Smart Bin | Doc |
| Relink | reconnect | Point Resolve at the moved file | Clips are offline | Right-click > Clip Operations > Relink Selected Clip, or Change Source Folder | Doc (user report) |
| Media Management | consolidate | Copy, trim or convert only what is used | Finish, move or save space | File > Media Management | Doc; path Check |
| Transcode | - | Convert to another format | Unstable phone rate, slow codec | Media Management > Transcode, or Deliver | Doc |
| Proxy | optimised media, low-res copy | Small stand-in copy. Also: Small copy for smooth editing | Slow playback. Also: 5.7K, HEVC, RAW | Media Pool > right-click > Generate Proxy Media; turn off in Deliver | Tested (link); C; D [manual, Advanced](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/delivery/rendering-media/advanced-controls-overview.md) |
| Proxy Generator | - | App that makes proxies from a watched folder | Many clips overnight | Separate app: Add > format > Start | Doc |
| Optimised media | - | Resolve's own easy-play copy | One computer, no sharing | Right-click > Generate Optimized Media | Check |
| Render cache | - | Stored results of heavy effects | Stuttering with effects | Playback > Render Cache > Smart; Manage Render Cache | Doc |
| Render in Place | bake | Turn a finished effect into a file | Very heavy clip | Right-click > Render in Place | Notes |

#### Planning and stages

| Term | Also called | Plain meaning | Use it when | In Resolve | Marks |
|---|---|---|---|---|---|
| Script | - | Words and events | Any narration | Cut > Voiceover > load `.txt`; IntelliScript | Doc |
| Beat sheet | outline | One line per story change | Before a shot list | Markers or titles on an empty timeline | Method |
| Shot list | - | Table of shots to film | Before filming | Not in Resolve; keep a table | Method |
| Mood board | reference board | Pictures showing the feeling | Style undecided | Media Pool > Thumbnail > sort Custom | Doc |
| Storyboard | - | Pictures in story order | Many clips or graphics | Same view, or stills on a timeline | Doc/Method |
| Animatic | moving storyboard | Board with timing and rough sound | Test timing cheaply | Stills + titles + voice on a timeline | Method |
| Paper edit | - | Transcript lines put in order | Interviews | AI Tools > Audio Transcription, then select words | Notes |
| Stringout | KEM roll | All usable footage in one line | Long shoots | Source Tape, or a long timeline | Doc/Method |
| Selects | pulls, circled takes | Only the good parts | After first viewing | I, O, Shift-F12 into `SELECTS` | Notes |
| Assembly | assembly cut | Selects in story order | First full version | Cut > Append; Edit > Shift-F12 | Notes |
| Rough cut | - | Right shape, unfinished | Ask for story notes | Duplicate the timeline first | Method |
| Fine cut | - | Every cut adjusted | Ask for small notes | Trim tool, T | Notes |
| Picture lock | locked cut | Timing will not change | Before mix and grade | Duplicate; padlock on track headers | Method |
| Placeholder | slug, temp | Stand-in for a missing item | Keep timing right | Effects > Titles > Text, or a Solid Color generator | Tested |

#### Timeline building

| Term | Also called | Plain meaning | Use it when | In Resolve | Marks |
|---|---|---|---|---|---|
| Timeline | sequence | The strip holding the edit | Always | File > New Timeline | Notes |
| Frame rate | fps, 24, 25, 30, 50, 60 | Pictures per second | Decide **before** import. Also: Fix before import | File > Project Settings > Master Settings. Also: Project Settings > Timeline Frame Rate | Doc; C; D: upload at the filmed rate, [YouTube encoding settings](https://support.google.com/youtube/answer/1722171?hl=en) |
| Mixed frame rates | - | Clips at other rates in one timeline | Four cameras | Project Settings > mixed frame rate format | Doc |
| Resolution and aspect ratio | - | Picture size and shape | Wide or vertical | New timeline > untick Use Project Settings > Format | Notes |
| Input scaling | fit, fill, crop | How odd-shaped clips fill the frame | Phone clips in wide video | Inspector > Retime and Scaling > Scaling | Tested |
| Compound clip | nest | Several clips packed as one | Move or scale together | Right-click > New Compound Clip | Tested |
| Nested timeline | - | A timeline inside another | Reuse an intro | Drag a timeline into a timeline | Tested |
| Adjustment clip | - | Empty clip whose effect covers clips below | One look or zoom over many shots | Effects > Adjustment Clip | Notes |
| Multicam | - | Same event, several cameras | Concert, interview | Select angles > Create Multicam Clip; 1-9 cuts, Option-1-9 swaps | Partly tested |
| Sync | synchronise | Line up picture and sound | Separate recorder or cameras | Right-click > Auto Sync Audio > Waveform or Timecode | Tested (waveform) |
| Jam sync | - | Give all devices the same clock | Before filming | On the devices, then sync by Timecode | Method |
| Sync Bin | - | Cut page view of all angles at that moment | Fast cutaways from other cameras | Cut > Sync Bin; needs Camera # and matching time | Doc |
| Source Overwrite | - | Lay a synced angle over the same moment | After Sync Bin | Cut page button | Notes |
| Source Tape | - | A whole bin as one long clip | Viewing many clips | Cut, or Edit with Shift-Q | Doc |
| Takes | Take Selector | Several versions in one place | Compare performances | Right-click > Take Selector | Tested |
| Version (timeline) | v01, v02 | A kept older edit | Before big changes | Right-click timeline > Duplicate | Method |
| Compare timelines | diff | Shows what changed | After feedback | Right-click other timeline > Compare With Current Timeline | Notes |
| Stacked timelines | - | Two timelines on screen | Selects above, edit below | Timeline view options > Display Stacked Timelines | Doc |
| Smart Reframe | auto reframe | Makes vertical by following a subject | Shorts from wide video | Inspector > Smart Reframe; Scaling to Fill first | Tested |
| In and out points | - | Start and end you want | Every selection | I and O | Tested |
| Handles | - | Spare frames outside the cut | Needed for transitions | Leave about 1 s each side | Method |
| Gap | - | Empty space | Pauses; mistakes | Select > Forward Delete closes it; 21.1 can copy it | Doc |

#### Cuts and trims

| Term | Also called | Plain meaning | Use it when | In Resolve | Marks |
|---|---|---|---|---|---|
| Insert (edit) | - | Push later clips back | Add a shot in the middle | F9 | Notes |
| Overwrite | - | Cover what is there | Fixed length | F10 | Notes |
| Replace | - | Swap a shot, same length | Better take | F11 | Notes |
| Append | - | Add at the end | Assembly | Shift-F12 | Notes |
| Fit to Fill | - | Change speed to fit a space | Exact length needed | Shift-F11 | Notes |
| Three-point edit | - | Three marks; Resolve finds the fourth | Precise placing | I/O in source plus I in timeline | Craft; Check |
| Lift and extract | - | Remove leaving a gap; or closing it | Cutting out parts | Backspace lifts; Forward Delete closes | Notes; Check for lift |
| Blade | razor, split | Cut one clip in two | Remove a middle part | B, or Cmd-\\ at playhead | Notes |
| Ripple trim | - | Change length; the rest follows | Shot too long | T, drag one side of the cut | Notes |
| Roll trim | - | Move the cut only | Cut too early or late | T, drag the cut; or V then E | Tested (menu) |
| Slip | - | Same place and length, other part of the shot | Wrong moment shown | T, drag upper middle of clip | Notes |
| Slide | - | Move a shot; neighbours adjust | Right shot, wrong place | T, drag its name bar | Notes |
| Dynamic trim | JKL trim | Trim while playing | Feel the rhythm | W, then J K L | Notes |
| Straight cut | hard cut | A stops, B starts | Default | No tool | Craft |
| J-cut | split edit, audio lead | Next **sound** comes first | Lead into a new place | Option-click sound edit, move it earlier | Notes |
| L-cut | split edit, audio lag | Old **sound** stays over new picture | Show the listener or B-roll | Same, move it later | Notes |
| Match cut | graphic match | Shape or position repeats across a cut | Link two ideas | Overlay at 50% opacity, align, restore | Notes |
| Match on action | cutting on action | A movement continues over the cut. Also: Cut during a movement, continued in the next shot | Hide a change of angle. Also: Doors, sitting, steps | Roll with , and . one frame at a time. Also: Trim or roll the cut until the motion lines up | Notes; [C] [K] |
| Match frame | - | Find the same frame in the source clip | Need more of a shot | F | Check |
| Jump cut | - | Time missing in the same framing | Fast speech, energy | B, delete, close the gap | Craft |
| Smash cut | - | Sudden change of mood and sound | Shock, comedy | Hard cut in picture and sound | Craft |
| Cross-cutting | parallel edit, intercut | Two places shown in turn. *Cross-cut* usually means at the same time; *parallel* may be any time | Races, contrast | Two tracks, then alternate | Craft |
| Montage | - | Many shots joined by idea or time | Travel day, progress | Detect Music Beats, then snapping N | Doc |
| Invisible cut | hidden cut, object wipe | Join hidden by darkness, an object or blur | "One take" feel | Fusion polygon mask, or cut at full cover | Notes |
| Whip pan | swish pan, whip transition, whip tilt is vertical | Fast camera turn joins two shots. Also: Very fast pan that smears | Change of place. Also: Joining two places, energy | Cut inside both blurs; or adjustment clip + Transform. Also: Cut inside matching smears. Fake: fast Position keyframes plus Directional Blur | Notes; [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) [CU](https://filmglossary.ccnmtl.columbia.edu/term) [FX17](https://ltbits.github.io/davinci-resolve-manuals/DR17/DR17-RM-12–ResolveFXOverview.pdf) |
| Cold open | teaser | Start with a strong moment before the title | Longer videos | Copy the moment to the front | Craft |
| Hook | - | First seconds that give a reason to stay | Every online video | Mark it; cut the greeting | Craft |
| Beat edit | cutting to music | Cuts agree with the beat | Music-led parts | Right-click music > Detect Music Beats | Doc |
| Pacing | rhythm, tempo | How quickly ideas and shots change | Whole film | Edit Index lists the shots; judge by watching | Craft |
| Scene cut detection | - | Finds cuts in a finished video | Old exports | Timeline > Detect Scene Cuts. Found 5 of 7 in the test | Tested |

#### Transitions and speed

| Term | Also called | Plain meaning | Use it when | In Resolve | Marks |
|---|---|---|---|---|---|
| Dissolve | cross dissolve, crossfade | One picture melts into another | Time passes | Cmd-T; Cmd-D for length | Tested |
| Dip to black or white | fade through | Through one colour | Chapter, end, flash | Effects > Video Transitions > Dip To Color Dissolve | Tested |
| Fade in and out | - | From or to black | Start and end | Drag the white handles at the clip's top corner | Check |
| Wipe | iris, barn door, clock | An edge uncovers the next shot | Playful or graphic style | Effects > Video Transitions > Wipe | Partly tested |
| Push and slide | - | Next shot moves the old one away | Lists, vertical video | Effects > Video Transitions > Push, Slide | Tested |
| Smooth Cut | morph cut | Blends a tiny jump in a still face | Removed "um" | Effects > Video Transitions > Smooth Cut, 2-6 frames | Tested |
| Retime controls | constant speed | Change a clip's speed | Fast or slow clip | Cmd-R, or right-click > Change Clip Speed | Tested |
| Speed ramp | variable speed | Speed changes inside a shot. Also: Speed changes within a shot | Stress one moment. Also: Travel moves, joining actions | Cmd-R > Add Speed Point. Also: Retime Controls and speed points; smooth the Retime Curve | Notes; by hand; [K] |
| Retime curve | speed graph | A line that eases the speed | Smooth ramps | Keyframes tab > curves > Retime Speed | Notes |
| Freeze frame | hold | Picture stops. Also: One picture holds | Name a person, end. Also: Introducing a person, title | Shift-R (whole clip), or Cmd-R menu > Freeze Frame. Also: Clip > Freeze Frame, or a speed point | Tested; [CU](https://filmglossary.ccnmtl.columbia.edu/term) [K] |
| Reverse | - | Plays backwards | Playful, reveal | Cmd-R menu > Reverse Segment | Tested; name Check |
| Optical flow and Speed Warp | - | Invents in-between frames | Slow motion without enough frames | Inspector > Retime and Scaling | Partly tested |

#### Sound

| Term | Also called | Plain meaning | Use it when | In Resolve | Marks |
|---|---|---|---|---|---|
| Diegetic sound | source sound | Sound belonging to the scene's world | Voices, waves, radio | Keep on its own track | Craft |
| Non-diegetic sound | score | Only the audience hears it | Music, narration | Separate music and voice tracks | Craft |
| Natural sound | nat sound, wild sound | Real sound of the place | Travel films | A3; let it lead at times | Craft |
| Ambience | atmosphere, atmos | Steady background of a place | Under every scene | Long loop with fades | Craft |
| Room tone | - | The "silence" of one room | Fill holes in speech | Copy a quiet part under gaps | Craft |
| Foley | - | Everyday sounds performed later | Weak footsteps, cloth | Fairlight > Foley Sampler | Notes |
| Sound effect | SFX, spot effect | Added sound for an event | Door, splash | Fairlight or Edit > Sound Library | Notes |
| Sound bridge | pre-lap, overlap | One sound joins two scenes | Smooth scene change | J- or L-cut with sound fades | Craft |
| Riser | build-up, swell | Sound that climbs to a moment | Before a reveal | End it on the cut frame | Craft |
| Hit | impact, boom | One heavy sound | Title or reveal | Align its start to the frame | Craft |
| Sting | stinger, button | Very short musical phrase | End of a joke or part | Music track, then silence | Craft |
| Whoosh | swish | Air-like movement sound | Whip pan, moving title | Loudest at the fastest point | Craft |
| Music bed | underscore | Quiet music under speech | Narration | About 15 LU below speech | Notes |
| Voice-over | narration, VO | Speaker not on screen | Travel story, tutorial | Timeline > Record Voiceover | Doc |
| ADR | dubbing, looping | Speak a line again to match lips | Spoilt line | Fairlight > ADR panel | Notes |
| Clip gain and fader | - | Volume of one clip; of a whole track | Gain first, fader second | Drag volume line; Mixer | Tested (clip) |
| Normalise | - | Move clips to one level | Uneven clips | Right-click > Normalize Audio Levels | Tested |
| Ducking | sidechain | Music lowers when someone speaks | Speech over music | Ducker on the **music** track; Source = speech | Notes |
| EQ | tone control | Raise or lower low, middle, high sound | Boomy or thin voice | Fairlight Mixer > double-click EQ | Notes |
| High-pass filter | low cut | Removes deep rumble | Wind, traffic | EQ band 1 > High Pass, about 80 Hz | Notes |
| Compression | dynamics | Makes loud parts quieter | Voice jumps in level | Mixer > Dynamics > Compressor, about 3:1 | Notes |
| Limiter | - | Ceiling that sound cannot pass | Last safety step | Mixer > Dynamics, on the main bus | Notes |
| De-esser | - | Softens sharp "s" | Harsh voice | Mixer > Effects > De-Esser | Notes |
| Voice Isolation | - | AI keeps the voice, lowers the rest | Noise hides words | Inspector > Audio > Voice Isolation | Partly tested |
| Dialogue Leveler | - | Evens speech automatically | Quiet and loud words | Inspector > Audio > Dialogue Leveler | Partly tested |
| Dialogue levels | - | How loud speech is | First thing to balance | Peaks about -10 to -6 dBFS while mixing | Notes |
| LUFS | LKFS, loudness, LUFS, true peak | Loudness over time as people hear it. Also: How loud the whole video feels | Final check. Also: Before every export | Fairlight loudness meter > Integrated. Also: Fairlight > Loudness meter; Deliver > Audio > Normalize | Notes; C |
| True peak | dBTP | Highest real point of the wave | Avoid distortion | Loudness meter; keep at or below -1 | Notes |
| Clipping (sound) | distortion | Too loud to be stored | Prevent when recording | Replace; lowering volume does not repair it | Notes |
| Bus | submix, stem | Meeting point of several tracks | One fader for all speech | Fairlight menu > Bus Format | Check |
| Automation | volume keyframes | Remembered volume changes | Music under speech | Option-click volume line; or Fairlight Automation | Notes |
| Silence removal | IntelliCut | Cuts pauses automatically | Long talks | Clip > Audio Operations > Ripple Delete Silence | Notes |

### 3. Colour, effects and export

#### Light and basic colour

| Term | Also called | Plain meaning | Use it when | In Resolve | Marks |
|---|---|---|---|---|---|
| Exposure | brightness, stops, EV | How light or dark the shot is. One stop doubles or halves the light. Also: How much light is recorded; one stop doubles or halves it | First fix on every clip. Also: Protecting faces and sky | Color > HDR palette > Global Exp, or Primaries > Offset. RAW: Camera Raw > Exposure. Also: Color page: HDR Global Exposure or Offset/Lift/Gamma/Gain with scopes | C; [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [K] |
| Contrast | tonal range | Distance between dark and light | When a picture looks flat or harsh | Color > Primaries > Contrast | C; D [manual, Primaries](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/primaries-palette/top-adjustment-controls-and-bottom-adjustment-controls.md) |
| Pivot | contrast centre | The brightness that stays put while contrast changes | Lower for dark shots, so shadows do not crush | Color > Primaries > Pivot | C; D [manual, Primaries](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/primaries-palette/top-adjustment-controls-and-bottom-adjustment-controls.md) |
| White balance | neutral balance, colour cast fix, colour temperature | Making white and grey things neutral. Also: Making white look white, in Kelvin | Before matching or any look. Also: Mixed lamps, matching cameras | Color > Primaries > white balance picker, then Temp and Tint. Also: Color page: Temp and Tint; shot match by scopes | C; [SL](https://www.studiobinder.com/blog/film-lighting-terms/) [K] |
| Colour temperature | Temp, Kelvin, warm and cool | Blue-to-orange balance of light | Shot too orange or too blue | Color > Primaries or HDR palette > Temp | C |
| Tint | green-magenta shift | Balance between green and magenta | Tube lights, LED, green shade | Color > Primaries or HDR palette > Tint | C |
| Saturation | colour strength | How strong all colours are. 50 is normal in Resolve | Calm action-camera colour | Color > Primaries > Saturation | C |
| Colour boost | vibrance | Lifts weak colours more than strong ones | Gentle richness on phone clips | Color > Primaries > Color Boost | C; D [manual, Primaries](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/primaries-palette/top-adjustment-controls-and-bottom-adjustment-controls.md) |
| Midtone detail | MD, clarity, local contrast | Raises or softens texture | Slight minus on over-sharp clips | Color > Primaries > Midtone Detail | C; D [manual, Primaries](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/primaries-palette/top-adjustment-controls-and-bottom-adjustment-controls.md) |
| Hue | colour family | Which colour it is: red, green, blue | Shift one colour, not all | Color > Curves > Hue vs Hue | C |
| Black point and white point | floor and ceiling | Darkest and brightest useful levels | First step in matching | Color > Lift and Gain, checked on Waveform | C |
| Dynamic range | latitude | Span from darkest to brightest detail kept | Choosing log, HDR or Standard. Also: Sunset, windows, forest | Camera choice; seen on Color > Scopes. Also: Color management, then HDR wheels or curves. Clipped areas stay blank | C; [C] [K] |
| Clipping (picture) | blown highlights | Bright detail lost to flat white | Check sky and lamps | Scopes > Waveform: a flat line at the top. Lower Gain to test | C |
| Crushing | blocked shadows | Dark detail lost to flat black | Check hair and night shots | Waveform: a flat line at the bottom. Raise Lift | C |
| Highlight recovery | roll-off, soft clip | Bringing back bright detail that still exists, or bending it gently | Bright sky that is not clipped | Color > Primaries > Highlights; Curves > Soft Clip | C |

#### Main grading tools

| Term | Also called | Plain meaning | Use it when | In Resolve | Marks |
|---|---|---|---|---|---|
| Primary correction | primaries, global grade | A change to the whole picture | Always first | Color > Primaries or HDR palette | C |
| Secondary correction | local or selective grade | A change to one part | Face, sky, grass | Color > Qualifier, Window, Curves, Magic Mask | C |
| Lift, gamma, gain | shadows, midtones, highlights; colour wheels | Three wide, overlapping brightness ranges | Normal SDR clips | Color > Primaries > Color Wheels or Bars | C |
| Offset | printer lights, printer points | Moves the whole signal together | Overall exposure or cast | Color > Primaries > Offset | C |
| Log wheels | Log mode; Shadow, Midtone, Highlight | Narrower ranges made for log pictures | On log, before conversion | Color > Primaries > mode menu > Log | C; D [manual, Log](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/primaries-palette/log-wheels-for-log-encoded-media.md) |
| HDR wheels | HDR palette, zone grading | Many adjustable brightness zones. Works for SDR too | Exposure and matching in a managed project | Color > HDR palette. Not limited in the free version | C; D [manual, HDR palette](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/hdr-palette/hdr-palette-controls.md) |
| Custom curve | RGB curve, S-curve | A line that maps input brightness to output | Smooth contrast, faded blacks | Color > Curves > Custom | C |
| Hue vs curves | Hue vs Hue, Sat, Lum; Lum vs Sat; Sat vs Sat; Sat vs Lum | Change one property only where another matches | Grass, sky, over-strong colours | Color > Curves > choose the type | C; D [manual, Curves](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/curves/custom-lum-vs-sat-and-hue-vs-hue-sat-vs-sat.md) |
| ColorSlice | vector grading, six-vector tool | Seven colour ranges, one for skin, with density | Match greens, blue and skin cleanly | Color > ColorSlice | C; D [manual, ColorSlice](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/colorslice/colorslice-vectorspace-grading-controls.md) |
| Color Warper | Chroma Warp, colour mesh | Drag one colour towards another | Unite different greens | Color > Color Warper. One mode per node | C; D [manual, Color Warper](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/color-warper/introduction-to-the-color-warper-and-chroma-warp.md) |
| RGB mixer | channel mixer | Makes each channel from parts of the others | Black and white, underwater | Color > RGB Mixer | C |
| Qualifier | HSL key, colour key | Selects by colour and brightness | One clear colour; weak on 8-bit | Color > Qualifier > picker, then Matte Finesse | C |
| Power Window | shape mask, vignette mask | A soft shape that limits a change | Face light, sky | Color > Window | C |
| Magic Mask | AI person or object mask | Finds a person or object from a click | Hard shapes a colour key cannot find | Color > Magic Mask; also a Fusion node. Studio | C; D [manual, Magic Mask](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/magic-mask/magic-mask-v2-tracking.md). By hand only (T) |
| Camera Raw | debayer, demosaic, RAW decode | Turning sensor data into a picture | ProRes RAW only, not HEVC | Color > Camera Raw | C; D [Digital Production](https://digitalproduction.com/2025/09/26/prores-raw-resolve/) |

#### Nodes and reuse

| Term | Also called | Plain meaning | Use it when | In Resolve | Marks |
|---|---|---|---|---|---|
| Node | correction step | One box holding one step | One job per node | Color > Node Editor. Option-S adds a serial node | C |
| Serial node | series | Each step works on the last result | Nearly everything | Color > Nodes > Add Serial Node | C |
| Parallel node | parallel mixer | Several changes from the same input, blended | Skin, sky and greens together | Color > Nodes > Add Parallel Node | C |
| Layer node | layer mixer | Branches stacked with priority and blend modes | Protect skin; bleach bypass | Color > Nodes > Add Layer Node (Option-L) | C; D [manual, compositing](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/channel-splitting-and-image-compositing/channel-splitting-conversion-and-compositing.md) |
| Outside node | inverse node | Works on everything not selected before | Darken the background around a face | Color > Nodes > Add Outside Node | C; D [manual, keys](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/combining-keys-and-using-mattes/key-combinations-and-outside-nodes.md) |
| Shared node | linked node | One node used by many clips | Same camera fix everywhere | Right-click a node > Save as Shared Node | C |
| Group | Pre-Clip, Post-Clip | Clips that share a grade before or after their own | One group per camera; one look per scene | Color > right-click clips > Add into a New Group; then change Node Editor mode | C; D [manual, groups](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/grade-management/group-grading-versions-and-grade-export.md) |
| Timeline grade | timeline node | A grade over the whole edit, titles too | Final small trim only | Color > Node Editor mode > Timeline | C |
| Key output | node strength, opacity | How much of a node is used | Turn a look or LUT down | Color > Key > Key Output > Gain | C |
| Still | gallery grab, PowerGrade | A saved frame that also keeps its grade | Matching, reusing a look | Color > right-click viewer > Grab Still. PowerGrade album works in all projects | C |
| Version (grade) | local or remote version | Another grade on the same clip | Compare two looks | Color > right-click thumbnail > Local Versions | C |
| Shot match | automatic match | Resolve copies one clip's balance to others | First guess on different-looking clips | Color > select clips, right-click the good one > Shot Match to This Clip | C; D [manual, Shot Match](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/automated-grading-commands-and-imported-grades/suggestions-for-using-shot-match-and-broadcast-safe.md) |
| Colour chart | ColorChecker, Color Match | A card with known colours, filmed on site | Best camera match | Color > Color Match > choose chart, place grid, Match | C; D [manual, Color Match](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/automated-grading-commands-and-imported-grades/color-match-and-chart-capture.md) |

#### Colour management and scopes

| Term | Also called | Plain meaning | Use it when | In Resolve | Marks |
|---|---|---|---|---|---|
| Colour space | gamut, primaries | Which colours a file can describe | Set for every camera | Media Pool > right-click > Input Color Space | C |
| Gamma | transfer function, tone curve, EOTF | How numbers become brightness | Wrong gamma looks grey or harsh | Input Gamma, or CST > Input Gamma | C |
| Log | flat profile, Apple Log, I-Log, LOG, Log recording | A recording curve that keeps range and looks grey. Also: Low-contrast recording that keeps range for grading | High contrast, if you will grade. Also: High-contrast scenes | Convert by input space, CST or the maker's LUT. Also: Set input colour space or use Color Space Transform before the look | C; [A17](https://www.apple.com/qa/iphone-17-pro/specs/) [K] |
| Rec.709 | BT.709, SDR | Normal HD and web colour | Main delivery here | Color Management > Output Color Space | C |
| Rec.2020 and Rec.2100 | BT.2020, BT.2100 | Wide colour; 2100 adds HDR curves | iPhone HDR input | Input Color Space > Rec.2100 HLG | C; D [Apple, AVCaptureColorSpace](https://developer.apple.com/documentation/avfoundation/avcapturecolorspace.md) |
| P3 | Display P3, DCI-P3 | Colour range between Rec.709 and Rec.2020 | Phone screens, cinema | CST or output space | C |
| DaVinci Wide Gamut | DWG, DaVinci Intermediate | Resolve's large working space and its log curve | Mixed cameras | Color Management > Timeline Color Space | C |
| Resolve Color Management | RCM, DaVinci YRGB Color Managed | Resolve converts every clip by its label | Mixed cameras | Project Settings > Color Management > Color Science | C; D [manual, RCM](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color-management/data-levels-color-management-and-aces/data-level-range-conversion-and-clipping.md) |
| Color Space Transform | CST | One exact conversion in one node | When management is off | Color > Effects > Color Space Transform | C; D [manual, CST](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-fx/resolve-fx-color/aces-chromatic-adaptation-and-color-transforms.md) |
| ACES | Academy colour system | An industry-wide management system | Shared film or VFX work, not needed here | Color Science > ACEScct | C |
| LUT | look-up table, .cube | A fixed list: this colour in, that colour out | Maker's conversion, or a look | Color > LUTs > right-click > Apply to node. Can clip | C; D [manual, RCM](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color-management/data-levels-color-management-and-aces/data-level-range-conversion-and-clipping.md). Applying worked (T) |
| Tone mapping | DRT, highlight compression | Fits bright HDR into a smaller range | HLG or log to SDR | Color Management > Output DRT; or CST > Tone Mapping | C; D [manual, Output DRT](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color-management/data-levels-color-management-and-aces/output-drt-tone-mapping-and-inverse-drt.md) |
| Gamut mapping | saturation compression, gamut limiter | Fits strong colours into a smaller space | Neon, LED, flowers | CST > Gamut Mapping. Gamut Limiter cuts hard instead | C; D [manual, gamut](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-fx/resolve-fx-color/gamut-limiter-and-gamut-mapping-and-invert-color.md) |
| Scopes | waveform, parade, vectorscope, histogram, CIE | Graphs that measure the picture | Every match | Color > Scopes button. Workspace > Video Scopes on other pages | C |
| Skin-tone line | skin indicator, I-line | A guide for average skin hue | A check, not a rule | Scopes > Vectorscope > settings > Show Skin Tone Indicator | C; D [manual, scopes](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/viewers-monitoring-and-video-scopes/parade-scope-display-options-and-options-in-the-parade-scope.md) |
| False colour | exposure map | Paints brightness levels in set colours | Compare exposure across cameras | Color > Effects > False Color. Studio | C; D [Studio 21 Features list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| Data levels | video or full range, legal levels | Whether black is 16 or 0 (8-bit) | Grey or crushed clips | Media Pool > Clip Attributes > Video > Data Levels; Deliver > Advanced > Auto | C; D [manual, data levels](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color-management/data-levels-color-management-and-aces/data-level-range-conversion-and-clipping.md) |

#### Looks and finish

| Term | Also called | Plain meaning | Use it when | In Resolve | Marks |
|---|---|---|---|---|---|
| Look | creative grade, mood | The shared style after correction | Last, and gently | Color > Group Post-Clip | C |
| Teal and orange | warm-cool contrast | Cool background, warm skin | People outdoors | ColorSlice or Color Warper on background blues; pin or protect skin | C |
| Bleach bypass | silver retention | High contrast, weak colour, silvery | Tough or serious scenes | Layer Mixer: black-and-white branch in Overlay or Hard Light, Key Output low | C |
| Film emulation | film look, print film | Imitates film contrast, colour and texture | Travel and story, light amount | Color > Effects > Film Look Creator. Studio | C; D [manual, Film Look Creator](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-fx/resolve-fx-film-emulation/film-look-creator-overview.md) |
| Day for night | DFN, American night | Day footage made to look like night | Shots with no sun or bright sky; avoid on 8-bit. Also: A missing night shot | Lower Gain, cool Temp, less Saturation, small warm windows. Also: Lower exposure, cool, reduce saturation, darken sky; add lamp glows | C; [CU](https://filmglossary.ccnmtl.columbia.edu/term) [J] |
| Monochrome | black and white, mono | No colour, only light and dark | Portraits, or clips that will not match | Color > RGB Mixer > Monochrome | C |
| Pastel | soft, light look | Pale colour, soft contrast, raised blacks | Beach, morning | Custom curve with raised black; Sat vs Sat down | C |
| Split tone | dual tone | One tint in shadows, another in highlights | Mild film mood | Color > Effects > Split Tone, new as its own effect in 20.1 | C; D Changelog 20.1 |
| Halation | red glow, film halo | Reddish glow round bright edges. Also: Coloured (red-orange) film glow round highlights | Lamps, sun edges; low amount. Also: Warm lamps, film look | Color > Effects > Halation. Studio. Also: Halation, or Film Look Creator > Halation: Radius, Hue (Studio) | C; D [Studio 21 Features list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf); [FI](https://blog.frame.io/2024/08/15/what-is-resolves-new-film-look-creator-plugin/) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [Notes] |
| Glow and diffusion | bloom, mist filter, ColorTone Diffuser | Bright parts spread softly | Dreamy light, softening digital edges | Color > Effects > Glow or ColorTone Diffuser; Blur palette > Mist | C |
| Grain | film grain, texture | Fine moving specks. Also: Pleasing organic texture | Join cameras together, hide mild bands. Also: Joining mixed cameras, hiding banding | Color > Effects > Film Grain. Studio. Also: Film Grain or Film Look Creator (Studio), late in the chain | C; D [Studio 21 Features list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf); [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [FI](https://blog.frame.io/2024/08/15/what-is-resolves-new-film-look-creator-plugin/) [J] |
| Vignette | edge darkening | Darker corners. Also: Darker frame edges | Lead the eye, very lightly. Also: Drawing the eye inward | Color > Effects > Vignette, or a large soft inverted Window. Also: Color page: large soft circular Window, invert, lower Gamma slightly; or Film Look Creator | C; [FI](https://blog.frame.io/2024/08/15/what-is-resolves-new-film-look-creator-plugin/) [K] |

#### Repair

| Term | Also called | Plain meaning | Use it when | In Resolve | Marks |
|---|---|---|---|---|---|
| Noise reduction | NR, denoise, temporal, spatial, UltraNR | Smooths random specks | Night, small sensors; keep some texture | Color > Motion Effects. Studio | C; D [manual, NR](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/the-motion-effects-and-blur-palettes/motion-effects-palette-and-noise-reduction-controls.md) |
| Banding | posterisation, stepping | Visible stripes in a smooth sky. Also: Visible steps in smooth sky | 8-bit skies after grading. Also: Protect gradients | Color > Effects > Deband, inside a sky window. Studio in the 20.3 manual. Also: 10-bit source; Deband (Studio on the older list, unconfirmed here); fine grain | C; D [manual, Deband](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-fx/resolve-fx-revival/dead-pixel-fixer-and-deband.md); [K] [J] |
| Compression artefacts | macroblocking, mosquito noise | Blocks and dirt round edges from low bit rate | Waves, leaves, fast action clips | No full repair. Light NR; Effects > Detail Recovery (Studio) | C |
| Sharpening | UltraSharpen, detail | Makes edges stronger | Only on slightly soft clips | Color > Blur palette > Sharpen; Effects > UltraSharpen (21, Studio) | C; D [Resolve 21 New Features Guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf) |
| Motion deblur | deblur, sharpen motion | Reduces smearing from movement | A key shot in low light | Media Pool clip > Remove Motion Blur, which makes a new file (21, Studio) | C; D Changelog 21, [21 guide](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-21/ai-tools/remove-motion-blur-dialog-overview.md) |
| Dehaze | haze removal | Restores contrast in far, misty areas | Hills and sea, lightly | Color > Effects > Dehaze. Studio | C; D [Studio 21 Features list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| Deflicker | flicker removal | Evens changing brightness | LED lights, time-lapse | Color > Effects > Deflicker. Studio | C; D [Studio 21 Features list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf). Failed when added by script (T) |
| Super Scale | AI upscaling | Makes a small picture larger with new detail | Tight reframes from 360 | Inspector > Video > Super Scale. Enhanced 3x and 4x since 20. Studio | C; D [manual, Super Scale](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/media/using-the-inspector-in-the-media-page/lens-correction-and-retime-and-scaling.md), Changelog 20 |
| Lens correction | distortion fix, de-fisheye | Straightens bent lines | ONE RS wide shots | Inspector > Video > Lens Correction > Analyze. Studio | C; D [manual, lens](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/media/using-the-inspector-in-the-media-page/lens-correction-and-retime-and-scaling.md) |
| Stabilisation | smoothing, gyro stabilise | Removes shake, and crops | Hand-held; seldom on already steady action clips | Inspector > Stabilization, or Color > Tracker > Stabilizer | C |

#### Effects

| Term | Also called | Plain meaning | Use it when | In Resolve | Marks |
|---|---|---|---|---|---|
| Keying | chroma key, green screen | Makes one colour see-through | Filmed green or blue wall | Fusion > Delta Keyer or Ultra Keyer; Color > Effects > 3D Keyer | C; T: Ultra Keyer worked on clean generated green |
| Despill | spill suppression | Removes green light left on a person | After keying | Color > Effects > Despill, or the keyer's own control | C; D [manual, Despill](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-fx/resolve-fx-color/despill-and-false-color.md) |
| Luma key | brightness key | Selects by light or dark | Fire, smoke, white paper | Qualifier > Luma; Fusion > Luma Keyer | C |
| Alpha | matte, transparency, key | A hidden black-and-white picture saying what shows | Cut-outs and overlays | Color > right-click > Add Alpha Output; Fusion viewer key C | C |
| Compositing | comp, layering, merge | Joining pictures into one | Any layered effect | Fusion > Merge; Edit > tracks and Composite Mode | C |
| Blend mode | composite mode, Screen, Multiply, Add | Maths for mixing two layers | Light on black: Screen. Dark on white: Multiply | Edit > Inspector > Composite; Fusion > Merge > Apply Mode | C |
| Garbage matte | rough mask | A loose shape that removes junk | Before keying | Fusion > Polygon into the keyer; Color > Window | C |
| Rotoscoping | roto, animated mask | Redrawing a mask as things move | When Magic Mask fails | Fusion > Polygon or B-Spline with keyframes; Color > Window with Tracker Frame mode | C |
| Tracking (effect) | point track, IntelliTrack | Follows a detail so something can stick | Labels, windows | Color > Tracker > Window; Fusion > Tracker. IntelliTrack is Studio | C; D [manual, tracker](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color/motion-tracking-windows/tracker-options-cloud-features-and-intellitrack.md) |
| Planar tracking | surface track, corner pin | Follows a flat area with its angle | Screen, sign, wall | Fusion > Planar Tracker. Surface Tracker for cloth (Studio) | C; D [manual, Planar](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/fusion-nodes/tracking-nodes/planar-tracker-node-controls.md) |
| Match move | 3D camera track, camera solve | Makes an added thing move with the camera | 3D title in a street | Simple: Tracker > Match Move. 3D: Fusion > Camera Tracker (Studio) | C; D [Studio 21 Features list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| Clean plate | empty background | The same view without the subject | Removal, screen effects | Film it, or paint one frame in Fusion > Paint and hold it | C |
| Object removal | inpainting, wire removal | Fills the place of an unwanted thing | Small object, steady background | Color > Effects > Object Removal with a tracked window. Studio | C; D [manual, Object Removal](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-fx/resolve-fx-revival/denoising-object-removal-and-patch-replacement.md) |
| Patch and clone | clone stamp, Patch Replacer, paint | Copies a clean area over a mark | Sensor dirt, small signs | Color > Effects > Patch Replacer (Studio); Fusion > Paint > Clone | C |
| Clone effect | twins, duplicate person | One person appears twice in one shot | Locked camera only | Two takes on V1 and V2, soft crop or Fusion mask between them | C |
| Sky replacement | sky swap | A new sky with matching light | Dull sky, clear horizon | Color > select sky > Effects > Sky Replacement. Free? | C; D [manual, Sky Replacement](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-fx/resolve-fx-stylize/scanlines-and-sky-replacement.md) |
| Screen replacement | screen comp, insert | New picture on a phone or TV | Hide or show an app | Fusion > Planar Tracker > Corner Pin | C |
| Text behind subject | depth title | Words between person and background | One hero title | Magic Mask copy above Text+ on the timeline | C |
| Depth map | Z-depth | Grey picture: near is white, far is black | Haze, focus, light by distance | Color > Effects > Depth Map; also Fusion. Studio | C; D [manual, Depth Map](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-fx/resolve-fx-refine/depth-map-and-face-refinement.md). Worked (T) |
| Artificial focus | CineFocus, fake bokeh, rack focus | Blurs by distance after filming | Phone or action shots with everything sharp | Effects > CineFocus (21, Studio) | C; D [Resolve 21 New Features Guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf) |
| Relight | virtual light | Adds a light using estimated shape | Dark side of a face | Color > Effects > Relight. Studio | C; D [Studio 21 Features list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf). Failed to give a still by script in Fusion (T) |
| Atmosphere | Cinematic Haze, fog, light rays, Haze / atmosphere | Adds air, mist or beams. Also: Air has visible thickness; distance fades | Forest, morning, one scene. Also: Mountains, forest | Effects > Cinematic Haze (20.2, Studio) or Light Rays. Also: Add with Cinematic Haze; reduce with Dehaze (both Studio) | C; D Changelog 20.2, [Studio 21 Features list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf); [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [Notes] |
| Parallax photo | 2.5D photo, Ken Burns with depth | Photo layers move at different speeds | One still photo | Fusion > Image Plane 3D layers, Camera 3D. Simple zoom: Edit > Dynamic Zoom | C |
| Particles | dust, snow, sparks | Many small moving dots | Air and mood | Fusion > pEmitter and pRender | C; T: tried and nothing appeared; not solved |
| Glitch | digital error, RGB split | Fake signal fault | Tech topic, a few frames | Effects > Analog Damage or JPEG Damage; Fusion > split channels and offset. Analog Damage is Studio | C; D [Studio 21 Features list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| Light leak | film burn, flare overlay | Warm light washes over the picture | Memory, change of place | Clip on V2 > Composite Mode Screen or Add | C |
| Split screen | multi-panel, Video Collage | Two or more videos side by side | Compare or show a place | Effects > Video Collage; or Zoom, Position and Crop. Free? | C; D [manual, Video Collage](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-fx/resolve-fx-transform/video-collage.md) |
| Picture-in-picture | PiP, inset | Small video over a large one | Reaction, map, action view | Effects > Picture in Picture (21), or Edit > Zoom and Position. Free? | C; D [21 guide, PiP](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-21/color-and-keyframing/resolve-fx-and-resolve-fx-video-collage-updated.md) |
| Speed effect | retime, slow motion, ramp, Optical Flow, Speed Warp | Changes how fast time runs | Action peaks. Real 100 to 200 fps is best | Edit > Retime Controls; Inspector > Retime Process. Speed Warp is Studio | C; D [Studio 21 Features list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf). Constant speed worked; ramps by hand (T) |

#### Delivery

| Term | Also called | Plain meaning | Use it when | In Resolve | Marks |
|---|---|---|---|---|---|
| Codec | H.264, H.265 (HEVC), ProRes, DNxHR, AV1 | How the picture is packed | H.264 to share, ProRes to keep | Deliver > Video > Codec | C; T: AV1 not offered on this Mac |
| Container | wrapper, format, MP4, MOV | The box that holds picture, sound and captions | MP4 for web, MOV for ProRes | Deliver > Video > Format | C |
| Bit rate | data rate, Mbps | Data used each second | Water and leaves need more | Deliver > Video > Quality > Restrict to | C; D [YouTube encoding settings](https://support.google.com/youtube/answer/1722171?hl=en) |
| Constant and variable bit rate | CBR, VBR, multi-pass | Even data, or more only when needed | Variable for upload | Deliver > Video > Quality and encoder options | C; D [YouTube encoding settings](https://support.google.com/youtube/answer/1722171?hl=en) |
| Bit depth | 8-bit, 10-bit, 12-bit | Number of brightness steps per colour | 10-bit for HDR and log | Deliver > H.265 > Encoding Profile > Main10 | C |
| Chroma subsampling | 4:2:0, 4:2:2, 4:4:4 | Colour stored at lower detail than brightness | 4:2:0 for web, 4:2:2 for a master, 4:4:4 for graphics | Set by codec or profile in Deliver | C; D for web: [YouTube encoding settings](https://support.google.com/youtube/answer/1722171?hl=en) |
| Keyframe interval | GOP, I-frame | How often a full frame is stored | Editing, smooth web playback | Deliver > Video > Key Frames | C; D [YouTube encoding settings](https://support.google.com/youtube/answer/1722171?hl=en) |
| SDR | standard dynamic range | Normal brightness, about 100 nits in mastering | Default here | Output Rec.709 | C |
| HDR | high dynamic range | Much brighter highlights and wider colour | Planned HDR only | Color Management > HDR output; HDR scopes are Studio | C; D [Studio 21 Features list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| HLG | Hybrid Log-Gamma | HDR curve used by iPhone video. It is not camera log | iPhone input, simple HDR upload | Input or Output > Rec.2100 HLG | C; D [Apple, AVCaptureColorSpace](https://developer.apple.com/documentation/avfoundation/avcapturecolorspace.md) |
| PQ | ST 2084, HDR10 base | HDR curve tied to exact nits | Controlled HDR masters | Output > Rec.2100 ST2084; mastering data needed | C; D [YouTube HDR](https://support.google.com/youtube/answer/7126552?hl=en) |
| Dolby Vision | DV, dynamic metadata, trims | HDR with scene-by-scene instructions | Read iPhone clips as HLG. Make a DV master only if asked | Project Settings > Color Management; Color > Dolby Vision. Studio | C; D [Studio 21 Features list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| Nits | cd/m2, luminance | Measured screen brightness | HDR limits | Color Management > working luminance; Scopes | C |
| Colour and gamma tags | NCLC, 1-1-1, metadata tag | Labels that tell a player how to read colour | Washed or dark files | Deliver > Advanced > Color Space Tag, Gamma Tag | C; D [manual, Advanced](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/delivery/rendering-media/advanced-controls-overview.md) |
| Gamma shift | QuickTime wash-out, Rec.709-A | Same file looks lighter in some players | Mac export looks pale | Output Rec.709 (Scene); see existing colour-management note | C |
| Resolution | HD, UHD, 4K, 5.7K | Picture size in pixels | Match the timeline | Project Settings > Timeline Resolution; Deliver > Resolution | C |
| Aspect ratio | 16:9, 9:16, 4:5, 1:1, 2.39:1, 2:1 | Shape of the frame. Also: Width against height: 16:9, 9:16, 1:1, 2.39:1 | 9:16 Shorts and Reels, 2:1 for 360. Also: Choose for the platform first | Timeline Settings > Use vertical resolution or custom. Also: Timeline Settings > resolution; Smart Reframe for other shapes (Studio) | C; [CU](https://filmglossary.ccnmtl.columbia.edu/term) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) [K] |
| Letterbox | black bars, output blanking, cinema bars, pillarbox is at the sides | Bars that make a wider shape. Also: Bars that hold a wider picture in a taller frame | Style choice; never for vertical upload. Also: Wide look inside 16:9 | Timeline > Output Blanking > 2.39, or a real 2.39 timeline. Reposition each shot | C; [WK](https://en.wikipedia.org/wiki/Glossary_of_motion_picture_terms) [K] |
| Captions | subtitles, SRT, closed or burnt-in | Words on screen. SRT is a separate text file | SRT for YouTube; burned in for Reels | Edit > Subtitle track; Deliver > Subtitle Settings | C; D [manual, subtitles](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/delivery/rendering-media/dcp-and-imf-composition-settings-and-subtitle-controls.md) |
| 360 metadata | spatial metadata, equirectangular tag | A label that lets viewers turn the view | Full 360 upload only | Deliver > VR 180/360 preset, then test; or Google's tool | C; D [YouTube 360](https://support.google.com/youtube/answer/6178631?hl=en) |
| Equirectangular | lat-long, 2:1 sphere map | Whole sphere stretched to a flat 2:1 picture | Editing unreframed 360 | Clip Attributes > Projection; Fusion > PanoMap, LatLong Patcher | C; D [21 guide, immersive](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-21/color-and-keyframing/resolve-fx-and-immersive.md) |
| Reframing | flat export, virtual camera, Smart Reframe, punch-in, pan-and-scan | Choosing a normal view from 360, or a new shape from a wide clip. Also: Changing the crop after filming | Shorts from 360 or 4K. Also: Second angle, vertical version | Insta360 Studio for .insv; Inspector > Smart Reframe for flat clips (Studio). Also: Transform; Smart Reframe; Super Scale when enlarging (Studio) | C; D [Studio 21 Features list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf). Smart Reframe needed Scaling set to Fill (T); [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) |
| MultiMaster trim | trim pass | Several graded versions from one timeline | SDR and HDR from one edit | Color > MultiMaster Trim Manager (21, Studio) | C; D [21 guide, MultiMaster](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-21/color-and-keyframing/color-and-multimaster-trim-manager.md) |
| Archive master | mezzanine, textless master, clean master | High-quality finished file kept for later | Every finished project | Deliver > ProRes 422 HQ; second render with title tracks off | C |

## Glossary: Resolve guide 1

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 10. [Sources and marks](sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

Section 1 covers project, library, bin, clip, timeline, track, playhead and frame. Tools are explained where they appear: Edit page tools in section 4, Fusion tools in sections 5 and 6.

| Word | Meaning |
|---|---|
| Alpha | Layer that stores transparency |
| Cache | Pictures prepared in advance for smooth playback |
| Comp | A Fusion node diagram |
| Compositing | Combining pictures into one |
| Corner pin | Fitting a picture to four corners |
| Easing | Gentle start and stop |
| Handles | Spare frames beyond a cut |
| In / Out | Chosen start and end |
| Keyframe | A value pinned to a moment |
| Mask / matte | Stencil limiting an effect |
| Motion blur | Natural streak on moving things |
| Node | One box, one job |
| Parallax | Near moves more than far |
| Proxy | Light copy for easy editing |
| Render | Calculate the final picture |
| Ripple | Later clips move to fit |
| Rotoscoping | Redrawing a mask as things move |
| Spline | A curve, for shapes or animation |

---

## Glossary: Resolve guide 2

*From `editing-craft/guide-resolve-2-sound-deliver-studio-tools.md`, section 10. [Sources and marks](sources-and-labels.md#editing-craftguide-resolve-2-sound-deliver-studio-toolsmd)*

Track, bus, fader and meter are explained in 1.1; EQ, compressor, limiter and ducking in 1.4; automation in 1.6; ADR and foley in 1.7.

| Term | Meaning |
|---|---|
| Alpha | Hidden information that says which parts are transparent |
| Archive (.dra) | Project plus its media in one folder |
| Bit rate | Data used each second; more usually means better quality |
| Cache | Temporary files that make playback smooth |
| Codec | Method of compressing picture or sound |
| dBFS / dBTP | Digital level / estimated real peak |
| Inspector | Panel with settings for the selected item |
| Keyframe | A saved value at one moment |
| LUFS / LU | Loudness over time / a difference in loudness |
| Media Pool | Project's list of clips |
| Node | One processing step |
| Normalise | Move volume to a target |
| Playhead | Current-time line |
| Project (.drp) | Your edit, without footage |
| Project library | Database holding projects |
| Proxy | Small editing copy of a clip |
| Rec.709 | Standard colour system for normal video |
| Render | Calculate and write a finished file |
| Room tone | Quiet natural sound of a place |
| Stem | One separated part of a mix, such as drums |
| Variable frame rate | Frames recorded at uneven intervals |

## Glossary: storyboards and theory

*From `editing-craft/guide-storyboards-frames-theory.md`. [Sources and marks](sources-and-labels.md#editing-craftguide-storyboards-frames-theorymd)*

Words explained in full above: storyboard documents (1.1), key pose (1.5), shot sizes (2.1), headroom and lead room (2.3), frame, timecode, interlaced, codec and variable frame rate (3.1), drop-frame (3.5), easing (3.6), sound terms (4.10).

| Word | Meaning |
|---|---|
| Assembly | First timeline with everything in order |
| B-roll | Extra shots that show or support what is said |
| Bin | Folder inside Resolve |
| GOP | Compressed frames from one I-frame to the next |
| Handles | Spare frames before and after the used part |
| I-frame | Complete picture in a compressed file |
| In / out point | Chosen start and end of a clip |
| Interpolation | Calculating values or pictures in between |
| Judder | Uneven or stepping motion |
| Jump cut | Visible skip in time within similar framing |
| Keyframe (animation) | A value set at a point in time |
| Keyframe (compression) | Another name for an I-frame |
| Montage | Shots joined to build an idea, feeling or passage of time |
| Motion blur | Smear from movement while a frame is exposed |
| Proxy | Smaller copy used for smooth editing |
| Reframe | Change the crop or shape of a shot |
| 180° line | Imaginary line; staying on one side keeps directions consistent |
