# From the card to a finished film

*The whole job in order, for an Insta360 ONE RS, an iPhone 13 mini and an iPhone 17 Pro. Each stage has a deeper page; this one is the short route.*

DaVinci Resolve Studio can take files from all four cameras through the whole job: sorting, storyboard, cutting, sound, colour, effects and export. **One camera needs an extra program first.** The Insta360 ONE RS 360 lens saves `.insv` files, and I found no evidence that Resolve can open or stitch them. Prepare them in the Insta360 Studio app, then edit the result in Resolve. Most wide-lens `.mp4` clips and nearly all iPhone clips go straight in. The two choices that save the most trouble are to set the timeline frame rate before you import, and to tell Resolve which colour setting each camera used. One colour setting is still unknown: **the ONE RS "LOG" profile has no confirmed match in Resolve**, so film that camera in Standard for now. Cinematic terms are useful when each one leads to an action, so every section below has a short term table that says where to click. **Nothing here was tried on real footage from these cameras.** Our tests used computer-made clips only.

**How sure each statement is**

| Mark | Meaning |
|---|---|
| **[D]** Documented | The maker says it, or a copy of the manual does |
| **[T]** Tested | It worked in Resolve Studio on this Mac, now version 21.2.2, on generated clips. Source: the project test sheet, [feature coverage](feature-coverage.md) |
| **[R]** Reported | A reviewer, user or independent site says it |
| **[J]** Judgement | My advice or arithmetic, not tested |

Web pages were checked on 27 December 2026. The term tables hold 80 rows. Their meanings are normal film usage. Their menu paths come from manuals, guides and earlier project notes, so check the exact words on screen. **[T]** in a table means that the function worked, not that the menu words were checked. The [full term list](../13-evidence/glossary.md#full-term-list), with 400 terms, is a separate page.

## Each camera saves different files, and only `.insv` needs another app first

| Camera | What it saves | First step |
|---|---|---|
| ONE RS wide lens | `.mp4` video; `.jpg` and `.dng` photos [D] | Import normal clips. Send files that start with `PRO_` through Insta360 Studio |
| ONE RS 360 lens | `.insv` video; `.insp` and `.dng` photos [D] | Insta360 Studio first |
| iPhone 13 mini | HEVC or H.264 video, with HDR if switched on. No ProRes [D] | Copy the originals, then import |
| iPhone 17 Pro | HEVC, ProRes, Apple Log 2, ProRes RAW [D] | Copy the originals, then import |

Sources: [ONE RS](https://www.insta360.com/product/insta360-oners), [13 mini](https://support.apple.com/en-ie/111873), [17 Pro](https://support.apple.com/en-us/125090).

### Which ONE RS wide lens is it?

Two lenses are wide. **The frame size of one file can settle it.** In Resolve, look at the clip's resolution in the Media Pool. On the Mac, select the file and choose Get Info.

| | 4K Boost Lens | 1-Inch Wide Angle Lens |
|---|---|---|
| Video sizes only this lens has | 4000x3000, 6016x2560 | 5312x2988, 5472x2328 |
| Largest photo | 8000x6000 | 5312x3552 |
| 4K | Up to 60 fps | Up to 60 fps |
| Fastest slow motion | 1080p at 200 fps | 1080p at 120 fps |

All [D], from the [ONE RS page](https://www.insta360.com/product/insta360-oners). A plain 3840x2160 clip could be from either lens. If that is all you have, take one photo at the largest size and check that.

There are also two 360 lenses. The 5.7K 360 Lens gives a finished 360 picture of 5760x2880 [D] ([ONE RS](https://www.insta360.com/product/insta360-oners)). The 1-Inch 360 gives 6144x3072, or 5888x2944 at 30 fps [D] ([1-Inch 360](https://www.insta360.com/product/insta360-oners/1inch-360)).

### Prepare the Insta360 files

- **Normal wide `.mp4`:** import it. The camera has already steadied it.
- **`PRO_` wide files:** the app or Studio must set the shape and add stabilisation [D] ([ONE RS](https://www.insta360.com/product/insta360-oners)). The 4K Boost lens's 6K Widescreen clips are also steadied in Studio, not in the camera [D] ([Insta360 tips](https://insta360.com/blog/tips/insta360-one-rs-4k-boost-lens-pro-tips.html)).
- **360 clips:** one recording makes two large files and one small `.lrv` preview [D] ([ONE RS help](https://onlinemanual.insta360.com/oners/en-us/faq/troubleshooting)). Keep all three together. **Never rename them**, or Studio cannot pair them [R] ([360 Rumors](https://360rumors.com/download-1-inch-360/)).
- **Do not change `.insv` to `.mp4`.** You would see two raw round pictures, not a joined one [R] ([TryUncle](https://tryuncle.com/learn/davinci-resolve/insta360-x4-footage-import-davinci-resolve-settings.md)).

Use only one stabiliser per clip [J]. Studio is the safe choice for `PRO_` and 360 files. Gyroflow, a separate plug-in, supports the ONE RS wide lenses inside Resolve Studio, but not the 1-Inch 360 [D] ([Gyroflow](https://docs.gyroflow.xyz/app/getting-started/supported-cameras/insta360)). Do not add it to a clip that the camera already steadied [J].

### Choose what to record on the iPhones

**The 13 mini is the simple camera.** It films 4K up to 60 fps. Slow motion is 1080p at 120 or 240 fps, and Cinematic mode is 1080p at 30 fps [D] ([Apple](https://support.apple.com/en-ie/111873)). It has no Apple Log [D] ([Apple](https://support.apple.com/en-mide/guide/final-cut-camera/dev14d309a3f/ios)).

**The 17 Pro is the main camera for faces, detail and strong grading** [J]. It films 4K at 100 and 120 fps on the Main camera [D] ([Apple](https://support.apple.com/en-us/125090)). ProRes RAW does not work in Apple's own Camera app [D] ([Apple](https://support.apple.com/en-us/109041)). It needs an app such as Final Cut Camera, where it records the whole sensor at 4224x3024 [D] ([Apple](https://support.apple.com/en-mide/guide/final-cut-camera/dev14d309a3f/ios)). Apple says that RAW in that app needs an external drive [D] ([Apple](https://support.apple.com/guide/final-cut-camera/about-standard-log-and-raw-video-dev8637f6692/ios)). One tester recorded standard RAW inside the phone [R] ([Digital Production](https://digitalproduction.com/2025/09/26/prores-raw-resolve/)). Plan for the drive.

File size matters on a trip. One minute of 4K at 30 fps takes:

| Format | Size per minute [D] | Use it for [J] |
|---|---|---|
| HEVC | Over 175 MB | Daily travel |
| ProRes 422 HQ | Over 6.6 GB | Planned shots you will grade |
| ProRes RAW | Over 10 GB | A few special shots |

Source: [Apple](https://support.apple.com/en-mide/guide/final-cut-camera/dev14d309a3f/ios). A good start is HEVC on both phones, and HEVC with Apple Log 2 on the 17 Pro when the light is hard and you plan to grade [J]. Final Cut Camera can record that [D] ([Apple](https://www.apple.com/in/newsroom/2025/09/apple-announces-final-cut-camera-2-0/)).

## Copy everything twice before you edit anything

A Resolve project does not hold your videos. It only points to them. So keep the files safe first, and do not move them later.

### Folders

This layout is my suggestion [J]:

```
2026-12_TripName/
  01_ORIGINALS/        never edit, never rename
    2026-12-27/  A_ONERS-WIDE/  B_360/  C_IPH13MINI/  D_IPH17PRO/
  02_FROM_STUDIO/      files exported from Insta360 Studio
  03_SOUND/            voice, music, effects
  04_GRAPHICS/         stills, storyboard, LUTs
  05_RESOLVE/          project copies and archive
  06_CACHE/            safe to delete
  07_EXPORTS/
```

### Copy the Insta360 card

1. Set the camera to U-Disk mode and connect it [D] ([Insta360](https://onlinemanual.insta360.com/oners/en-us/faq/troubleshooting)). Or put the card in a reader.
2. In Resolve, open the **Media** page and click **Clone**, then **Add Job**.
3. Drag the card in as the source. Drag in two folders on two drives as destinations. Click **Clone**.
4. Leave the checksum on MD5, the default. Resolve compares the copies and writes a report [D] ([manual copy](https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part482.htm)).
5. Copy the whole `DCIM/Camera01` folder, not single files.

### Copy the iPhones

1. On each phone, open Settings > Photos > Transfer to Mac or PC. Choose **Keep Originals**. "Automatic" can turn HEVC into H.264 [R] ([CleverUtils](https://cleverutils.com/heic-to-jpg/iphone-settings)).
2. If iCloud saves space on the phone, download the originals to the phone first.
3. Connect by cable. Use **Image Capture** on the Mac to import into your folder [D] ([Apple](https://support.apple.com/en-us/120267)).
4. For AirDrop, open Options and switch on **All Photos Data** [D] ([Apple](https://support.apple.com/en-us/109041)).
5. For Cinematic mode clips, use Share > **Export Unmodified Original**, save to Files, then AirDrop that file. Other ways can remove the focus data [D] ([manual copy](https://docs.imaster.org/davinci-resolve-21-manual/part-6-edit/ch.-45-modifying-clips-in-the-timeline)).
6. Do not edit videos sent as normal chat messages. WhatsApp makes them smaller [R] ([MacRumors](https://www.macrumors.com/how-to/send-original-quality-photos-videos-whatsapp/)).

### Check, back up, then sort

Before you clear a card or phone, count the clips and play the first, middle and last one [J]. Then follow the **3-2-1 rule: three copies, on two kinds of storage, with one in another place** [D] ([National Archives of Australia](https://www.naa.gov.au/explore-collection/search-people/researching-your-family/caring-your-personal-digital-collection/storing-your-digital-archive)).

In Resolve, open Preferences > User > Project Save and Load. Turn on Project Backups and Timeline Backups. A `.drp` file is a copy of the project without the videos. A `.dra` archive can include them [D] ([Resolve Club](https://davinciresolveclub.com/where-davinci-resolve-projects-saved/)). Make a new `.drp` after each work day [J].

Next, make one bin per camera and day. Give each camera a letter, A to D, in the **Camera #** box. If playback is slow, right-click the clips and choose Generate Proxy Media. A proxy is a small stand-in copy. It fixes slow playback, not poor picture quality.

| Term | Plain meaning | Where in Resolve |
|---|---|---|
| Checksum | A fingerprint that proves two files match | Media > Clone > option menu |
| Bin | A folder inside the project | Media Pool > right-click > Add Bin [T] |
| Smart Bin | A folder that fills itself by rules | Media Pool menu > Create Smart Bin |
| Metadata | Facts kept with a clip, such as place or camera | Media > Metadata [T] |
| Marker | A note on one moment | Press M [T] |
| Flag | A sign on the source clip | Flag button on the timeline toolbar [T] |
| Proxy | A small stand-in copy for smooth playback | Right-click > Generate Proxy Media [T for linking] |
| Offline and relink | Resolve lost a file; you show it the new place | Right-click > Clip Operations > Relink Selected Clip |

## Build the storyboard from your own clips

I found no storyboard page in Resolve. But two parts of it do the job. One is a wall of pictures that you can drag into any order. The other is a rough timeline made of stills.

1. Write one sentence: what should the viewer know or feel at the end?
2. Watch every clip. Mark the good parts with **I** (in) and **O** (out).
3. In the Media Pool, use Thumbnail view and choose **Custom** in the sort menu. Drag the pictures into story order [D] ([Resolve 20 guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf)).
4. When the order reads well, put the pictures on a timeline called `01_BOARD_v01`.
5. Trim each picture to its planned length. Add a title with the shot number.
6. For a missing shot, add a plain title such as "GAP: wide view, 3 s".
7. Add a rough voice and rough music. This moving storyboard is called an **animatic**.
8. Duplicate the timeline and replace the stills with real clips.

Steps 1, 2 and 4 to 8 are my suggested method [J]. Bins, titles, markers and in and out points all worked in our tests [T]. The full chain was not tested. The picture wall shows order but not time, so move to a timeline as soon as length matters.

For a travel day, try to film these for each place: one wide view, one medium view, two details, one person, one movement, and 30 seconds of quiet sound [J]. This gives you something to cut to later.

| Term | Plain meaning | Where in Resolve |
|---|---|---|
| Shot list | A table of shots to film | Keep it outside Resolve |
| Storyboard | Pictures in story order | Media Pool > Thumbnail > sort: Custom |
| Animatic | Storyboard with timing and rough sound | Stills and titles on a timeline |
| Selects | Only the good parts | Mark I and O, then Shift-F12 |
| Rough cut | The right story, but not yet polished | Duplicate the timeline before big changes |
| Picture lock | No more timing changes | Duplicate, then lock the tracks |

## Choose the frame rate before the first import

**Frame rate is the hardest setting to change later.** After you import media, Resolve locks the project's frame rate. It then converts clips with other rates by itself [D] ([Larry Jordan](https://larryjordan.com/articles/the-importance-of-first-import-into-davinci-resolve/)). A new timeline with its own settings can still use another rate, but it is easier to choose well at the start.

| Your footage | Timeline [J] |
|---|---|
| Filmed at 25 fps, or lit by lamps in a 50 Hz country such as India | 25 |
| Phones and action camera mostly at 30 or 60 | 30 |
| Planned film-like piece shot at 24 | 24 |

**25 fps works on every lens and phone here** for normal 4K or 360 shots. On an iPhone, turn on **Show PAL Formats** in the camera's video settings to see it [R] ([Wccftech](https://wccftech.com/how-to/how-to-record-25fps-pal-format-video-on-iphone-and-eliminate-light-flickering-issue/)). In a manual camera app, a shutter of 1/50 or 1/100 also helps to stop lamp flicker [J].

1. Create a new project. Open File > Project Settings > Master Settings.
2. Set the frame rate. Set the size to 3840x2160 for a wide film.
3. For Shorts or Reels, make a separate 1080x1920 timeline.
4. Import the clips. If Resolve offers to change the project to match a clip, refuse.
5. Use simple tracks: V1 main shots, V2 extra shots, V3 effects, V4 titles. Use A1 and A2 for speech, A3 for camera sound, A4 for place sound, A5 for effects, and A6 for music [J].

**Make vertical timelines right after opening Resolve, before you use Fusion.** Changing a timeline's size after using Fusion froze Resolve twice [T]. Smart Reframe, which follows a subject into a vertical frame, worked only after Scaling was set to Fill [T].

iPhone clips can have uneven frame timing. One user saw small differences between clips from the same phone [R] ([Apple Community](https://discussions.apple.com/thread/255018388)). Check the lip movement at the end of long talking clips. If it drifts, make a constant frame rate copy and keep the original [J].

| Term | Plain meaning | Where in Resolve |
|---|---|---|
| Frame rate | Pictures per second | Project Settings > Master Settings |
| Aspect ratio | Shape of the frame, such as 16:9 or 9:16 | New timeline > untick Use Project Settings > Format |
| Sync | Line up two recordings of one moment | Right-click > Auto Sync Audio > Waveform [T] |
| Multicam | One moment filmed by several cameras | Right-click > Create Multicam Clip [T for creating] |
| Compound clip | Several clips packed as one | Right-click > New Compound Clip [T] |
| Adjustment clip | An empty clip whose effect covers clips below | Effects > Adjustment Clip |

Use multicam only when two cameras filmed the same moment. For clips from different times, bins are simpler [J].

## Cut for the story first, then add movement

A plain cut is the normal choice. Learn four trims and two sound overlaps before you learn any fancy transition [J].

**Work in passes** [J]:

1. Put the good shots in story order. Do not add effects yet.
2. Remove whole shots that repeat an idea.
3. Use a ripple trim to cut each shot to its best part.
4. Use roll and slip to place cuts on movement.
5. Let sound cross some cuts with J- and L-cuts.
6. Add two or three special transitions at most. Give each one a reason.
7. Watch once without stopping, once muted, and once with your eyes closed.
8. Lock the picture. Duplicate the timeline before sound and colour.

Mix many short shots with a few long ones. In a study of 24 films, the average shot was 5.5 seconds, but the middle value was only 3.1 seconds [R] ([study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5849648)). That describes cinema films. It is not a rule for your videos.

| Term | Plain meaning | Where in Resolve |
|---|---|---|
| Append | Add a shot at the end | Shift-F12 |
| Blade | Cut one clip into two | B |
| Ripple trim | Change a length and move everything after it | T, then drag one side of the cut |
| Roll trim | Move only the cut point | T, then drag the cut [T, from the Trim menu] |
| Slip | Show a different part of the shot in the same place | T, then drag the upper middle of the clip |
| Slide | Move a shot while its neighbours adjust | T, then drag the name bar |
| J-cut and L-cut | J: the next sound starts early. L: the old sound continues late | Option-click the sound edit. Move it earlier for J, later for L |
| Cutaway (B-roll) | Another picture laid over the main one | F12 puts it on the track above |
| Match cut | A shape or movement continues across the cut | Line up two shots with Opacity at 50% |
| Jump cut | Time is missing in the same view | Blade, delete, close the gap |
| Dissolve | One picture melts into the next | Cmd-T [T] |
| Smooth Cut | Hides a tiny jump in a still face | Effects > Video Transitions [T] |
| Speed ramp | Speed changes inside one shot | Cmd-R > Add Speed Point. By hand only |

### Use the slow motion you really filmed

Slow motion is smooth when the camera recorded enough frames. The slowest clean speed is the timeline rate divided by the filmed rate [J, arithmetic].

| Filmed at | 25 fps timeline | 30 fps timeline | Which camera [D] |
|---|---|---|---|
| 60 fps | 41.67% | 50% | All except the 360 lenses, at 4K |
| 100 fps | **25%** | 30% | 17 Pro at 4K; 4K Boost at 2.7K; 5.7K 360 at 3K |
| 120 fps | 20.83% | **25%** | 17 Pro at 4K; 13 mini and both wide lenses at 1080p |
| 200 fps | 12.5% | 15% | 4K Boost at 1080p |
| 240 fps | 10.42% | 12.5% | Both phones at 1080p |

Sources: [ONE RS](https://www.insta360.com/product/insta360-oners), [13 mini](https://support.apple.com/en-ie/111873), [17 Pro](https://support.apple.com/en-us/125090). Below these speeds, Resolve must invent frames with Optical Flow or Speed Warp. Both ran in our tests, but nobody has judged their quality [T].

## Name the shot, then decide what can be fixed later

**Resolve can crop, turn, zoom and steady a shot. It cannot add a real new viewpoint, and it cannot make true shadows.** The 360 lens is the exception for direction: you can choose where it looks after filming.

| Term | Plain meaning | In Resolve, and its limit |
|---|---|---|
| Establishing shot | Shows where we are | Put it first; add a place name with Text+ |
| Wide, medium, close-up | How much of a person we see | Inspector > Transform > Zoom. You can crop in, not out |
| Insert | A close detail, such as a ticket | Put it on V2. It must be filmed |
| POV | We see what a person sees | Cut: person looks, view, reaction |
| Pan and tilt | The camera turns sideways, or up and down | Keyframe Position on an enlarged clip |
| Push-in | The camera moves closer | Inspector > Dynamic Zoom. It enlarges, but adds no real depth |
| Parallax | Near things pass faster than far things | Must be filmed. For photos, use layers in Fusion |
| Whip pan | A very fast turn that joins two places | Cut inside the blur of both shots |
| Hyperlapse | Fast time while the camera travels | TimeShift on Insta360, or speed up a steady walk |
| Horizon lock | The horizon stays level | Do it in Insta360 Studio. Or keyframe Rotation Angle |
| Depth of field | How much is sharp from near to far | Effects > CineFocus can blur the background [T: it ran; quality not judged] |
| Motion blur | Smear made by movement | Color > Motion Effects can add some |
| Dynamic range | The span from dark detail to bright detail | HDR wheels or curves. Pure white sky cannot return |
| Golden hour | Low, warm sun near sunrise and sunset | Warm Temp helps. Long shadows must be filmed |
| Key, fill and back light | Main light, shadow softener, light from behind | A soft Window or Relight helps a little |
| Lead room | Space in front of a look or a movement | Position X, if you filmed wide enough |
| 180-degree line | Stay on one side, so people keep their screen sides | Hide a mistake with a wide or front view |

**Which camera for which shot** [J, from the published specifications]:

- **ONE RS wide:** moving, mounted and point-of-view shots. Keep faces away from the edges and not too near.
- **ONE RS 360:** tiny planet, "flying camera" and shots where you do not know where the action will be. The 5.7K lens also has Bullet Time [D] ([ONE RS](https://www.insta360.com/product/insta360-oners)).
- **iPhone 13 mini:** a second angle, wide views and simple 4K.
- **iPhone 17 Pro:** faces, food, details and far views. Its long lens is 100 mm equivalent, with a 200 mm crop [D] ([Apple](https://support.apple.com/en-us/125090)).

Leave 10 to 15 percent extra space around people [J]. You will use it to straighten, steady or make a vertical version. A 4K clip can be enlarged to twice its size on a 1080p timeline and still have enough pixels [J, arithmetic].

For bent lines on wide clips, use Inspector > Lens Correction > Analyze [D] ([manual copy](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/media/using-the-inspector-in-the-media-page/lens-correction-and-retime-and-scaling.md)). To change focus on a real iPhone Cinematic clip, select it on the timeline. Choose **Cinematic** in the viewer's overlay menu and click a focus point. This works on macOS only [D] ([manual copy](https://docs.imaster.org/davinci-resolve-21-manual/part-6-edit/ch.-45-modifying-clips-in-the-timeline)).

## Make speech clear before you add music

Start the sound after picture lock. Build it in this order: speech, place sound, music, effects [J].

1. **Choose one main microphone for each moment.** This is usually the phone nearest the speaker. Mute the others.
2. Check iPhone 17 Pro clips for extra tracks. Version 21.2.1 fixed iPhone spatial sound that came in as four mono tracks [R] ([Newsshooter](https://www.newsshooter.com/2026/12/02/blackmagic-design-davinci-resolve-21-2-1/)). Your version is newer, so it should have the fix.
3. Right-click the speech clips and choose Normalize Audio Levels. A clip that was 8 dB too quiet was raised to match in our test [T].
4. On the **Fairlight** page, remove low rumble with a high-pass filter at about 80 Hz [J].
5. Use Voice Isolation only where noise hides words. Too much can sound false [J].
6. Fill empty holes with room tone from the same place.
7. Add music. Keep it about 15 LU under speech [J]. LU is a step on the loudness scale.
8. Put the Ducker on the **music** track, so music drops when someone speaks.
9. Read the loudness meter over the whole film. About -14 LUFS, with peaks no higher than -1 dBTP, is common practice for YouTube. It is not an official YouTube rule [R] ([Production Advice](https://productionadvice.co.uk/youtube-music/)).

Treat ONE RS sound in wind, or inside a dive case, as sync sound only [J]. Strong wind and distorted sound cannot be fully repaired [R] ([RODE](https://rode.com/blog/all/what-sound-can-and-can-t-you-fix-in-post)).

Our own test mix was poor. The viewer found it off-putting, partly because it used a computer voice [T]. **Trust your ears on this stage, not a script.**

| Term | Plain meaning | Where in Resolve |
|---|---|---|
| Ambience | The steady sound of a place | Its own audio track, with fades |
| Room tone | The "silence" of one room | Copy a quiet part under gaps |
| Voice-over | A speaker we do not see | Timeline > Record Voiceover |
| Normalise | Bring clips to one level | Right-click > Normalize Audio Levels [T] |
| EQ | Turn low, middle or high sound up or down | Fairlight > Mixer > EQ |
| Compressor | Makes loud parts quieter | Fairlight > Mixer > Dynamics |
| Ducking | Music gets quieter under speech | Fairlight > Ducker |
| LUFS | Loudness as people hear it over time | Fairlight > loudness meter > Integrated |

## Set each camera's colour input before you choose a look

Every camera stores colour in its own way. Resolve must know that way first. Only then can you compare the shots fairly.

### The input table

| File | Input Color Space | Input Gamma, if asked separately | How sure |
|---|---|---|---|
| ONE RS, Standard or Vivid | Rec.709 | Rec.709 or Gamma 2.4; use one choice for all | [J] normal video |
| **ONE RS, LOG** | **No confirmed setting** | **None. Use Insta360's own LUT** | [D] for the LUT |
| iPhone 13 mini, HDR off | Rec.709 | As for ONE RS Standard | [J] |
| iPhone 13 mini, HDR on | Rec.2100 HLG; inside a CST, Rec.2020 | Rec.2100 HLG | [D] for the format |
| iPhone 17 Pro, HDR | Rec.2100 HLG; inside a CST, Rec.2020 | Rec.2100 HLG | [D] for the format |
| iPhone 17 Pro, Apple Log | Rec.2020 | Apple Log | [D] for the format |
| iPhone 17 Pro, Apple Log 2 | Apple Log 2 | Apple Log | [D] that the colours differ; [R] for the menu names |
| iPhone 17 Pro, ProRes RAW | First choose the output in Camera Raw. Then use that row | Same | [R] |

Sources: [Apple's colour definitions](https://developer.apple.com/documentation/avfoundation/avcapturecolorspace.md), [HLG steps](https://davinciresolveclub.com/iphone-hdr-to-sdr-davinci-resolve/), [Log 2 menu guide](https://ultra-plugin.com/blog/log-to-rec709-davinci-resolve), [RAW test](https://digitalproduction.com/2025/09/26/prores-raw-resolve/). Do not use Rec.2020 for Apple Log 2. It uses a different colour range.

**Do not treat ONE RS LOG as Insta360 I-Log.** Resolve 21 added an Insta360 I-Log entry [R] ([Newsshooter](https://www.newsshooter.com/2026/06/02/davinci-resolve-21-final-release/)). But Insta360's comparison page marks I-Log as not supported on the ONE RS Twin Edition [D] ([Insta360](https://www.insta360.com/product/compare/x3-vs-oners_twin)). The ONE RS profile is simply called "LOG". The safer route is Insta360's own LUT. A LUT is a file that changes one set of colours into another. The download page lists the ONE RS [D] ([Insta360 LUT page](https://onlinemanual.insta360.com/studio/en-us/operation-guide/plugin-features/studio-lut)).

### Setup for ONE RS Standard and iPhone clips

This is my recommended setup [J]:

1. Open Project Settings > Color Management.
2. Set Color Science to **DaVinci YRGB Color Managed**. Turn automatic colour management off and choose Custom.
3. Set the timeline colour space to DaVinci WG / Intermediate. This is a large working space.
4. Set the output colour space to **Rec.709 (Scene)** for normal web video made on a Mac.
5. In the Media Pool, select all clips from one camera and profile. Right-click > **Input Color Space**, and use the table.

If you have a few ONE RS LOG clips, go to the Color page. Right-click the clip and choose **Bypass Color Management** [D] ([manual copy](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/color-management/data-levels-color-management-and-aces/graphics-white-level-and-display-hdr-on-viewers-if-available.md)). Fix exposure in the first node. Put the Insta360 LUT in the next node. **Convert each clip only once.** If you applied the LUT in Insta360 Studio, do not apply it again in Resolve.

### Correct, match, then style

On the Color page, do one job in each **node**. A node is one box that holds one step.

1. **Balance.** Set exposure and white balance. Use the waveform and parade scopes, not only your eyes.
2. **Contrast.** Make small changes. ONE RS Standard already has contrast.
3. **Choose a hero shot.** This is usually from the 17 Pro. Grade it only as far as the ONE RS can follow.
4. **Match the others to it.** Go in this order: black, white, neutral grey, middle brightness, contrast, saturation, skin.
5. **Soften the ONE RS a little** if it looks too sharp beside the phone. Use Midtone Detail.
6. **Fix small areas.** Use a soft Power Window on a face or sky.
7. **Add one shared look last.** Put all clips in a colour group and use Group Post-Clip.
8. **Add light grain at the end.** It helps different cameras feel related.

This order is craft advice [J]. Copying grades, colour groups and LUTs worked by script [T]. Wheels, curves and windows are done by hand.

Be gentle with ONE RS files. I found no Insta360 page that states their bit depth, so treat them as 8-bit until you check one. An 8-bit file stores fewer steps of brightness. **About half a stop of change is a sensible limit** [J]. Stop when you see stripes in the sky or blocks in moving water.

| Term | Plain meaning | Where in Resolve |
|---|---|---|
| Exposure | How light or dark the shot is | Color > HDR palette > Global |
| White balance | Makes white and grey look neutral | Color > Primaries > Temp and Tint |
| Log | A flat recording that keeps more light range | Convert it before you grade |
| HLG | The HDR type in normal iPhone HDR video. It is not log | Input Color Space > Rec.2100 HLG |
| CST | Color Space Transform: one conversion in one node | Color > Effects |
| LUT | A fixed colour change saved in a file | Color > LUTs [T] |
| Lift, gamma, gain | Dark, middle and bright controls | Color > Primaries |
| Power Window | A soft shape that limits a change | Color > Window |
| Scopes | Graphs that measure the picture | Color > Scopes |
| Banding | Stripes in a smooth sky | Color > Effects > Deband |

HDR export needs more care and is covered in a separate report. For these mixed cameras, make a normal SDR version first [J].

## Use effects to solve one problem at a time

| Term or job | Plain meaning | Where in Resolve | What we know |
|---|---|---|---|
| Magic Mask | Finds a person or object after a click | Color > Magic Mask | By hand. Needs real footage to judge |
| Tracking | Makes an item follow something in the shot | Color > Tracker, or Fusion | Not tried |
| Keying | Makes a green screen see-through | Fusion > Ultra Keyer | [T] on clean generated green only |
| Object Removal | Fills the place of an unwanted thing | Color > Effects | Not tried. Best on small moving objects over a steady background [D] ([manual copy](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-fx/resolve-fx-revival/denoising-object-removal-and-patch-replacement.md)) |
| Depth Map | Separates near from far | Color > Effects, or Fusion | [T] on one sea view |
| Stabilisation | Smooths shake and crops the edges | Inspector > Stabilization | It ran, but the test clip had no shake |
| Noise reduction | Smooths random specks | Color > Motion Effects | Quality needs real footage |

**To put words behind a person** [J]: copy the clip to a track above the title. On the Color page, use Magic Mask on the person in the top copy. Right-click the node area, choose Add Alpha Output, and connect the mask to it. The title then sits between the person and the background.

For titles, use Text+ on the Edit page. Basic titles, scrolls, Text+ and a lower third all worked [T]. For captions, Resolve wrote English captions from one clean line of speech with the right timing [T]. If you import an SRT caption file, do it on an empty timeline first. On a full timeline, captions landed in the wrong place, and Resolve later closed [T].

Three effects need care. Particles showed nothing in our test. Timelapse Deflicker gave a black picture. Speed Warp and Super Scale ran, but nobody has judged them [T].

## Turn 360 into a normal view, or keep the whole sphere

Decide first who will move the view: you or the viewer.

**Route A: you choose the view. This suits most films.**

1. Import the whole `.insv` set into Insta360 Studio.
2. Turn on FlowState and the horizon tools **before** you set keyframes. Turning them on later changes your angles [D] ([Insta360 course](https://www.insta360.com/support/supportcourse?post_id=20605)).
3. Set the view with keyframes. Or use **Deep Track** to follow a person. It supports the ONE RS [D] ([Insta360](https://onlinemanual.insta360.com/studio/en-us/operation-guide/edit-function/deep-tracking-function)).
4. Export a flat video at the original frame rate. Choose ProRes 422 if you will grade it. Insta360 suggests ProRes for heavy editing [D] ([Insta360](https://onlinemanual.insta360.com/studio/zh-cn/operation_guide/file_management/exported-parameter)).
5. Import the export into Resolve. Treat it as a normal clip.

**Route B: the viewer turns the picture.**

1. In Studio, make a project with a **2:1** shape. Add your edits and export the full sphere [D] ([Insta360](https://onlinemanual.insta360.com/studio/en-us/operation-guide/file-management/instructions-for-vr-panoramic-video-editing-and-export)).
2. In Resolve, go to Project Settings > Master Settings > Immersive workflows. Choose **Standard Immersive** before import [D] ([guide copy](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-21/color-and-keyframing/resolve-fx-and-immersive.md)).
3. Match the timeline to the exported file, such as 5760x2880.
4. Use plain cuts and whole-picture colour. A normal zoom or vignette can break the join at the edges [J].
5. Export with a VR360 preset. Blackmagic lists presets for YouTube and Meta Quest [D] ([Blackmagic](https://www.blackmagicdesign.com/media/partial/release/20260414-01)).
6. Upload privately and drag the picture. If it does not turn, add the 360 label with the tool linked by [YouTube](https://support.google.com/youtube/answer/6178631?hl=en).

You can also choose a flat view inside Resolve, with the Spherical Camera tool in Fusion [R] ([TryUncle](https://tryuncle.com/learn/davinci-resolve/davinci-resolve-360-video-editing-tutorial.md)). It is harder for a beginner. No 360 tool has been tested here.

**Expect a softer picture from 360.** The 5.7K is spread around the whole sphere. A 90-degree view uses only about 1440 pixels across [J, arithmetic]. Plan for a 1080p film or short inserts. Move the camera closer instead of zooming in later. Keep people away from the join too. The manual asks for at least 60 cm with the 360 Lens and 50 cm with the 1-Inch 360 [D] ([Insta360](https://onlinemanual.insta360.com/oners/en-us/faq/specs)).

| Term | Plain meaning | Where |
|---|---|---|
| Stitching | Joining two round pictures into one | Insta360 Studio, not Resolve |
| Reframing | Choosing a normal view from a larger picture | Insta360 Studio. For flat clips: Inspector > Smart Reframe [T] |
| Equirectangular | A whole sphere stretched into a 2:1 picture | Clip Attributes > Projection Format |

## Export a share copy and a master copy

| Version | Settings | Basis |
|---|---|---|
| YouTube 4K | MP4, H.264 or H.265, 3840x2160. About 45 Mbps at 24 to 30 fps, or 68 at 50 to 60 | [D] rates from [YouTube](https://support.google.com/youtube/answer/1722171?hl=en) |
| YouTube 1080p | MP4, H.264, 12 to 20 Mbps | [J] |
| Shorts and Reels | MP4, H.264, 1080x1920, 12 to 20 Mbps | [J] |
| Full 360 | MP4, H.265, source size, 80 to 100 Mbps | [J] |
| Master to keep | MOV, ProRes 422 HQ | [J] |

1. On the **Deliver** page, choose a preset or set the table values.
2. Export at the same frame rate as the timeline.
3. If you edited with proxies, set Playback > Proxy Handling > **Prefer Camera Originals** first.
4. Add the job to the queue and render it.
5. **Watch the finished file from start to end**, on a phone as well.
6. Keep the originals, master, caption files, LUTs and a `.dra` archive together.

H.264, H.265, ProRes 422 HQ, ProRes 4444 and DNxHR exports all worked. AV1 was not offered on this Mac. Sound-only WAV failed once in an older version, then worked in 21.2.2. Burnt-in captions came out far too large in vertical video, so check them on a short test [T].

| Term | Plain meaning | Where in Resolve |
|---|---|---|
| Codec | How the picture is packed, such as H.264 or ProRes | Deliver > Video > Codec [T] |
| Bit rate | How much data each second uses | Deliver > Video > Quality |

## Let a script do the repeat work, and do the tasteful work by hand

Claude can control Resolve Studio through scripts. This table comes from the test sheet, on generated clips only [T].

| A script did this | A person must do this |
|---|---|
| Import, bins, metadata, flags, markers | Watch the clips and choose the story |
| Place, trim and move clips; close gaps | Judge the exact cut point and the rhythm |
| Basic transitions, constant speed, freeze | Speed ramps; Dynamic Zoom start and end boxes |
| Titles and English captions from speech | Caption size and style |
| Sync by sound, normalise, volume, fades, silence removal | EQ, compressor, ducking and reverb settings; the final mix |
| Copy grades, apply LUTs, make colour groups | Wheels, curves, windows and scopes |
| Add and remove picture effects | Click the subject for Magic Mask |
| Render files | Check the finished video; agree to any upload |

A script that moves one clip onto another **overwrites** what it lands on [T]. So duplicate the timeline before any large scripted change [J]. Ripple, slip, slide and blade have not been tested yet. Preparing 360 clips in Insta360 Studio is also a hand step here.

## These points still need a real file

| Open question | How to settle it |
|---|---|
| Which ONE RS wide lens do you own? | Check the frame size of one file |
| Which 360 lens is it? | Read the finished 360 size in Insta360 Studio |
| Are ONE RS files H.264 or H.265, and 8-bit or 10-bit? Sources disagree on the codec: [Insta360](https://www.insta360.com/product/compare/x3-vs-oners_twin) says H.264, [a review](https://digitalcameraworld.com/reviews/insta360-one-rs-twin-edition-review) says H.265 | Read one original with MediaInfo |
| Does Resolve 21.2.2 refuse `.insv`? The [codec list I could read](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_Supported_Codec_List.pdf) is for version 20 | Drag one **copied** file into a test project |
| Which conversion suits ONE RS LOG? | Film one scene in Standard and LOG, with a face and a grey card. Compare the LUT result with Standard |
| Are the Apple Log 2 menu names right on this Mac? | Look in the Input Color Space list |
| Do your iPhone clips drift out of sync? | Check the end of a five-minute talking clip |
| Does the VR360 preset add the label YouTube needs? | Make one private upload |
| How good are Magic Mask, stabilisation and noise reduction on these cameras? | Try each on one real clip |

## Conclusion

The hard part of this job comes before Resolve: keeping file sets whole, turning 360 into a usable picture, and labelling colour correctly. The weakest file should then set the limit for the style. A look that only the iPhone 17 Pro can hold will make the action shots stand out.

The best next step is small. Film the same 10-second scene with every camera, at 25 or 30 fps, with a face, something white and some sky. Make a one-minute project from those clips. That single test would answer most of the open questions above, and it would replace much of the judgement in this report with facts from your own files.

## The 16 steps in one table

*From `cinematic-terms/files_storyboard_editing_sound.md`, section 6. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsfiles_storyboard_editing_soundmd)*

**In short.** Sixteen steps. Steps 1-4 protect the footage, 5-7 plan, 8-12 cut, and 13-16 finish. Do not start sound or colour finishing before picture lock.

**What the sources say**

| # | Step | Where in Resolve | Finish line | Mark |
|---|---|---|---|---|
| 1 | Copy cards to two drives with MD5 | Media > Clone Tool | Report shows no errors | [Doc] section 1 |
| 2 | Convert 360 clips; keep `.insv` originals | Insta360 Studio | Files play in Resolve | [Judgement] |
| 3 | New project; set frame rate and size; refuse the "change to match clip" prompt | File > Project Settings > Master Settings | Rate is right *before* import | [Doc] section 3 |
| 4 | Turn on Project and Timeline Backups | Preferences > User > Project Save and Load | A backup file exists | [Doc] section 1 |
| 5 | Import into camera and day bins; set Camera #; correct clocks | Media > Metadata; Clip Attributes | Clips sort in true time order | [Doc] section 1 |
| 6 | Make proxies if playback is slow | Right-click > Generate Proxy Media; Playback > Proxy Handling > Prefer Proxies | Smooth playback | [Notes] |
| 7 | Watch everything; rate, keyword, mark; build the board | Media Pool Thumbnail > Custom; board timeline | Story reads from pictures | [Doc]/[Judgement] section 2 |
| 8 | Stringout, then selects | Source Tape; I, O, Shift-F12 append | One selects timeline | [Doc]/[Craft] |
| 9 | Assembly | Cut or Edit; F9, F10, F12 | Whole story, too long | [Notes]/[Craft] |
| 10 | Rough cut; rough music and voice | T, B, Cmd-\\; Record Voiceover | Order is settled | [Notes]/[Doc] |
| 11 | Fine cut: J and L cuts, speed, transitions | Option-click sound edit; Cmd-R; Cmd-T | Nothing left but small notes | [Notes] |
| 12 | Picture lock: duplicate, export `.drt` and `.drp` | Right-click > Duplicate Timeline; File menu | A safe copy exists | [Judgement] |
| 13 | Colour and titles with originals on | Playback > Proxy Handling > Prefer Camera Originals | See the colour notes | [Notes] |
| 14 | Speech clean-up and levels | Inspector > Audio; Fairlight mixer | Every word clear on a phone | [Notes] |
| 15 | Ambience, effects, music, ducking | Fairlight | Watch with eyes closed: still makes sense | [Craft] |
| 16 | Measure loudness, export, watch the export, archive | Fairlight meter; Deliver; Project Manager archive | File checked; 3 copies kept | [Doc]/[Judgement] |

**Advice and working**

- If music drives the film, choose it between steps 8 and 9.
- For a vertical version, branch at step 12: new vertical timeline, Scaling to Fill, then Smart Reframe, then check each shot by eye.

**Not known**

- The chain has not been run from start to finish with real footage.
