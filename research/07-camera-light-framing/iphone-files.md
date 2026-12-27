# iPhone 13 mini and iPhone 17 Pro files

What each phone records, how to copy it without loss, and what Resolve can read. Nothing here was tried on real files from these phones.

## iPhone 13 mini: what it records

*From `cinematic-terms/iphone_files.md`, section 1. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsiphone_filesmd)*

**In short.** A HEVC or H.264 phone with Dolby Vision HDR to 4K60. It has no ProRes and no Apple Log. Cinematic mode is 1080p30 only and slow motion is 1080p only.

**What the sources say**

- [D] Video: 4K at 24, 25, 30 or 60 fps; 1080p at 25, 30 or 60; 720p at 30. Dolby Vision HDR up to 4K60. Slow motion 1080p at 120 or 240 fps. Cinematic mode 1080p30. Formats HEVC and H.264. Stereo sound. — [Apple specs](https://support.apple.com/en-ie/111873)
- [D] Lenses: 12MP Main f/1.6 with sensor-shift stabilisation; 12MP Ultra Wide f/2.4, 120 degrees; no telephoto. Video digital zoom up to 3x. Front camera 12MP f/2.2. — [Apple specs](https://support.apple.com/en-ie/111873)
- [D] Photos are HEIF or JPEG. The phone has a Lightning port. — [Apple specs](https://support.apple.com/en-ie/111873)
- [D] No ProRes: Apple's supported list starts with iPhone 13 **Pro** and Pro Max. — [Apple, 10 Nov 2026](https://support.apple.com/en-us/109041)
- [D] No Apple Log: it needs iPhone 15 Pro or later. Apple Log 2 needs iPhone 17 Pro or later. — [Final Cut Camera guide](https://support.apple.com/en-mide/guide/final-cut-camera/dev14d309a3f/ios)

**Advice and working**

- [J] Good defaults: 4K25 for normal work under Indian mains light, 4K60 for gentle slow motion, 1080p120/240 only for short effects because the picture is lower resolution.
- [J] HDR on gives more highlight room but needs a colour conversion in Resolve (section 5). HDR off gives an easier Rec.709 file.
- [J] Apple's spec summary lists no Action mode, spatial video or ProRAW for this phone. Do not plan shots around them.

**Not known**

- "Dolby Vision profile 8.4" for iPhone HDR is widely stated, but no Apple page confirming the number was opened.

## iPhone 17 Pro: modes, and which app each needs

*From `cinematic-terms/iphone_files.md`, section 2. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsiphone_filesmd)*

**In short.** Apple's Camera app covers HEVC, Dolby Vision, 4K120, Cinematic, Action, spatial, Dual Capture and ProRes HDR/Log. **ProRes RAW needs Final Cut Camera or a third-party app such as Blackmagic Camera.** Open gate, genlock and external timecode are documented as features of those apps too.

**What the sources say**

**Modes** — all [D], [Apple iPhone 17 Pro specs](https://support.apple.com/en-us/125090)

| Mode | Limits |
|---|---|
| 4K Dolby Vision, rear | 24, 25, 30, 60 fps; 100 and 120 fps on the Main camera |
| 1080p Dolby Vision, rear | 25, 30, 60, 120 fps (120 on Main) |
| Slo-mo | 4K Dolby Vision up to 120; 1080p up to 240 |
| Cinematic mode | up to 4K30 Dolby Vision |
| Action mode | up to 2.8K60 Dolby Vision |
| Spatial video | 1080p30 |
| ProRes, rear | up to 4K120 with external recording |
| ProRes, front | up to 4K60 with external recording |
| Front camera | 4K Dolby Vision to 60 fps; Cinematic to 4K30; slo-mo 1080p120 |
| Also listed | ProRes RAW, Apple Log 2, Academy Color Encoding System (ACES), genlock with compatible hardware |

- [D] Lenses (35 mm equivalents): Main 24 mm f/1.78 (also 48 mm 2x crop); Ultra Wide 13 mm f/2.2; Telephoto 100 mm f/2.8 (also 200 mm 8x crop); 18MP front camera. — [Apple specs](https://support.apple.com/en-us/125090)
- [D] Sound: four "studio-quality" microphones; Spatial Audio and stereo recording; wind noise reduction; Audio Mix. USB 3 up to 10 Gb/s. Photos: HEIF, JPEG, DNG (ProRAW). — [Apple specs](https://support.apple.com/en-us/125090)

**Which app**

| Feature | Apple Camera | Final Cut Camera | Blackmagic Camera |
|---|---|---|---|
| ProRes HDR or ProRes Log | Yes [D] ([Apple](https://support.apple.com/en-us/109041)) | Yes, as LT, 422 or 422 HQ [D] ([guide](https://support.apple.com/en-mide/guide/final-cut-camera/dev14d309a3f/ios)) | not checked in detail |
| ProRes RAW | **No** [D] ([Apple](https://support.apple.com/en-us/109041)) | Yes, also RAW HQ [D] ([guide](https://support.apple.com/en-mide/guide/final-cut-camera/dev14d309a3f/ios)) | Yes, from 3.1 [R] ([PetaPixel, 9 Oct 2025](https://petapixel.com/2025/10/09/blackmagic-cameras-new-updates-take-advantage-of-iphone-17-pros-video-chops)) |
| Apple Log 2 | See gaps | Yes, ProRes or HEVC [D] ([Apple, 9 Sep 2025](https://www.apple.com/in/newsroom/2025/09/apple-announces-final-cut-camera-2-0/)) | Yes, from 3.1 [R] ([CineD, 9 Oct 2025](https://www.cined.com/blackmagic-camera-app-3-1-2-update-for-ios-released-adds-1920x1440-open-gate-and-polishes-3-1-features/)) |
| Open gate | Not in Apple's Camera pages that were read | Yes [D] ([Apple](https://www.apple.com/in/newsroom/2025/09/apple-announces-final-cut-camera-2-0/)) | Yes; 1920x1440 with Apple Log added in 3.1.2 [R] ([CineD](https://www.cined.com/blackmagic-camera-app-3-1-2-update-for-ios-released-adds-1920x1440-open-gate-and-polishes-3-1-features/)) |
| Genlock | No evidence of a control | Yes, 17 Pro or later, with a sync device [D] ([guide](https://support.apple.com/guide/final-cut-camera/set-timecode-and-genlock-devdbb68a124/2.4/ios/26.6)) | Yes, with Camera ProDock [R] ([PetaPixel](https://petapixel.com/2025/10/09/blackmagic-cameras-new-updates-take-advantage-of-iphone-17-pros-video-chops)) |
| Timecode | No evidence of a control | Record Run, Time of Day, or External by USB-C [D] ([guide](https://support.apple.com/guide/final-cut-camera/set-timecode-and-genlock-devdbb68a124/2.4/ios/26.6)) | External through ProDock [R] ([CineD](https://www.cined.com/blackmagic-camera-app-3-1-2-update-for-ios-released-adds-1920x1440-open-gate-and-polishes-3-1-features/)) |

- [D] ProRes RAW in Final Cut Camera is automatically Open Gate, **4224 x 3024**. The colour space choice disappears for RAW. The preview is Apple Log 2 to HDR (HLG). — [Final Cut Camera guide](https://support.apple.com/en-mide/guide/final-cut-camera/dev14d309a3f/ios)
- [D] ProRes is not available with Cinematic, slo-mo or time-lapse. — [Apple](https://support.apple.com/en-us/109041)
- [D] On 256 GB and larger ProRes phones, internal recording lists 1080p to 60 fps and 4K at 24, 25 or 30. 4K60 is listed for iPhone 15 Pro and later, 4K120 for 16 Pro, 17 Pro and 18 Pro **with external storage**. The 17 Pro records ProRes as HDR or Log; an SDR choice is listed only for 13 to 15 Pro. — [Apple](https://support.apple.com/en-us/109041)
- [D] External drive: **exFAT**, not password-encrypted, maximum draw 4.5 W, cable rated 10 Gb/s, sustained write at least **220 MB/s for 4K60** and **440 MB/s for 4K120**. Reformat before each 4K120 session. Unplug the drive to record internally. — [Apple](https://support.apple.com/en-us/109041)
- **Conflict: must ProRes RAW go to an external drive?** Apple says external storage is required for RAW in Final Cut Camera — [Apple guide](https://support.apple.com/guide/final-cut-camera/about-standard-log-and-raw-video-dev8637f6692/ios) [D]; agreed by [ProVideo Coalition](https://www.provideocoalition.com/iphone-17-pro-camera-updates/) [R]. A tester says standard RAW recorded internally and only RAW HQ needed a drive — [Digital Production, 26 Sep 2025](https://digitalproduction.com/2025/09/26/prores-raw-resolve/) [R]. Plan on an SSD.
- [R] Stabilisation is off in ProRes RAW, RAW audio is 16-bit, and the 100 mm lens is softer and about a stop darker than the 24 mm. — [Digital Production](https://digitalproduction.com/2025/09/26/prores-raw-resolve/)
- [R] Dual Capture (Camera app) makes **one** file with the front camera picture baked in, at 1080p or 4K, 24 or 30 fps. The window can be moved while recording, but not afterwards. — [MacRumors, 21 Sep 2025](https://www.macrumors.com/how-to/iphone-17-dual-capture-video/)

**Advice and working**

- [J] Beginner order: (1) HEVC Dolby Vision or SDR for family and travel; (2) ProRes Log or HEVC Log when you will grade; (3) ProRes RAW only for planned shots with SSD, tripod or gimbal.
- [J] HEVC with Apple Log 2 is the best size-to-quality compromise for long travel days. ProRes edits more smoothly but is far larger.
- [J] Open gate (about 4:3) is useful when one shot must serve both 16:9 and 9:16. Frame the subject centrally.
- [J] For a repositionable picture-in-picture, record two separate files instead of using Dual Capture.
- [J] Genlock matters for LED walls and multi-camera rigs, not for a solo traveller.

**Not known**

- Apple's ProRes page says "ProRes Log" for the Camera app without saying whether a 17 Pro writes Log or Log 2. [An independent blog](https://davinciresolve21.com/blog/davinci-resolve-iphone-log-footage-import-problem) [R] says Log 2 is in the native app too. Check the phone's label.
- Not verified: 13 mini compared with 17 Pro for Lock Camera, Enhanced Stabilisation, Auto FPS and "Studio" Audio Mix. Those user-guide pages loaded without their article text.

## Getting files to the Mac without loss

*From `cinematic-terms/iphone_files.md`, section 3. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsiphone_filesmd)*

**In short.** Copy originals by cable with Image Capture, with the phone set to **Keep Originals**; or AirDrop with **All Photos Data** on. Cinematic clips need special care. Never use a normal chat-app video as an edit source.

**What the sources say**

- [R] iPhone Settings > Photos > Transfer to Mac or PC: **Automatic** can convert HEIC to JPG and HEVC to H.264 during cable transfer. **Keep Originals** sends them unchanged and keeps 10-bit colour. — [CleverUtils](https://cleverutils.com/heic-to-jpg/iphone-settings) (Apple's transfer page does not describe this switch: [Apple](https://support.apple.com/en-us/120267)). The location may differ by iOS version.
- [D] Image Capture imports directly to a chosen folder on a Mac. — [Apple, 14 Sep 2026](https://support.apple.com/en-us/120267)
- [D] For ProRes, Apple lists cable with Image Capture, an external drive, iCloud Photos or AirDrop. AirDrop needs **All Photos Data** switched on; a device that does not support ProRes gets HEVC or H.264 instead. — [Apple](https://support.apple.com/en-us/109041)
- [D] iCloud Photos can keep full originals on each device or save space with "device-optimized versions". Before importing to a PC, Apple says to download the full originals to the phone first. — [Apple](https://support.apple.com/en-us/120267)
- [D] Mac Photos: File > Export > **Export Unmodified Original** exports the file format as originally imported. A Live Photo becomes two files, a still and a video. "Export IPTC as XMP" writes a sidecar with titles and keywords. The ordinary video export offers 480p, 720p, 1080p and 4K quality choices. — [Apple Photos guide](https://support.apple.com/guide/photos/export-photos-videos-slideshows-and-memories-pht6e157c5f/mac)
- [D] Resolve 21 (3 Jun 2026) can import media directly from Apple Photos on macOS. — Resolve changelog
- [D] Blackmagic Camera and Resolve can sync captures through Blackmagic Cloud (Resolve 18.1.4, 6 Mar 2023 onward). — Resolve changelog. [R] Camera 3.1 added proxy live sync to Blackmagic Cloud. — [CineD](https://www.cined.com/blackmagic-camera-app-3-1-2-update-for-ios-released-adds-1920x1440-open-gate-and-polishes-3-1-features/)
- **Cinematic clips:** the Resolve 21 manual tells you to use Share > **Export Unmodified Original** on the iPhone, save to the Files app, then AirDrop that file. It warns that other sharing, such as ordinary AirDrop, strips the Cinematic data [D]. — [Resolve 21 manual mirror, ch. 45](https://docs.imaster.org/davinci-resolve-21-manual/part-6-edit/ch.-45-modifying-clips-in-the-timeline). Apple says AirDrop with **All Photos Data** sends both the finished version and the Cinematic asset [D]. — [Apple WWDC23](https://developer.apple.com/videos/play/wwdc2023/10137/). These agree if the option is on; the manual describes AirDrop without it.
- [R] WhatsApp compresses ordinary sends. To avoid that: + > Document > Choose Photo or Video, with a 2 GB limit. — [MacRumors, 4 Dec 2023](https://www.macrumors.com/how-to/send-original-quality-photos-videos-whatsapp/)

**Advice and working**

- [J] **Safe routine:** set Keep Originals; if iCloud optimisation is on, download the originals to the phone; connect; Image Capture; copy to `Footage/<date>/<phone>/`; compare file count and total size; play one clip of each type; back up to a second drive; only then clear the phone.
- [J] Import into Resolve from that folder, not from inside the Photos library, so links do not break.
- [J] Names such as IMG_1234 can repeat between two phones. Separate folders per phone, or a prefix added on the copies before import, avoid relink mistakes.

| File | What it is for an editor |
|---|---|
| `IMG_1234.MOV` | The video. The extension does not show whether it is H.264, HEVC, ProRes, HDR or Log |
| `IMG_1234.HEIC` | Still. With a matching .MOV it is a Live Photo |
| `IMG_E1234.*` | Usually the version with Photos edits applied. Exact behaviour not verified |
| `.AAE` | Small file of Photos edit instructions. Resolve is not known to read it |
| `.DNG` | ProRAW still |

(File table: general knowledge [J], except the Live Photo pairing and DNG, which are sourced above.)
- [J] Trims, filters, focus changes and slow-motion ramps made in Photos may be missing from an unmodified original. Make those changes in Resolve, or export both versions.

**Not known**

- Apple forum threads on IMG_E and AAE files redirected and could not be read.
- No Apple text was found for the Automatic/Keep Originals switch.

## What Resolve supports, and since when

*From `cinematic-terms/iphone_files.md`, section 4. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsiphone_filesmd)*

**In short.** Resolve 21.2.1 handles every main file type from both phones. Update before importing spatial-audio or ProRes RAW clips, because fixes arrived in stages.

**What the sources say**

| Feature | Added | Notes |
|---|---|---|
| Apple Log | 18.6, 15 Sep 2023 [D], changelog | |
| 4:2:2 HEIF decode | 18.6.3, 14 Nov 2023 [D], changelog | |
| iPhone Cinematic video, "initial support" | 19, 22 Aug 2024 [D], changelog | macOS Sonoma or later |
| Spatial photo decode; MV-HEVC spatial video **encode** on Mac | 19.1, 12 Nov 2024 [D], changelog | A tester edited and exported iPhone 16 Pro Max spatial video [R] ([9to5Mac](https://9to5mac.com/2024/11/12/davinci-resolve-19-1-with-spatial-video-editing-support-now-available-on-the-mac-app-store/)) |
| Editable spatial metadata in the Inspector | 20, 28 May 2025 [D], changelog | |
| Apple Spatial Audio Format | 20.1, 7 Aug 2025 [D], changelog | A production format; not proof of iPhone support |
| ProRes RAW decode | 20.2, 10 Sep 2025 [D], changelog | Decode fixes in 20.2.1 (23 Sep 2025); ACES fix in 20.3.2 (12 Feb 2026) |
| HLG/PQ conversion to ITU BT.2408 in colour management and CST | 20.2 [D], changelog | HLG clips may look different from older projects [J] |
| ProRAW decode; HDR HEIC decode; HEIC encode; Photos import; input colour space and gamma shown in metadata view; AI CineFocus | 21, 3 Jun 2026 [D], changelog | ProRAW colour fixes in 21.0.1 (24 Jun 2026) |
| Hardware HEIC decode on Apple Silicon | 21.1, Sep 2026 [R] ([Newsshooter](https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/)) | |
| Fix for "media offline" flashes with some H.265 clips | 21.2, Nov 2026 [R] ([RedShark](https://www.redsharknews.com/davinci-resolve-21-2-whats-new?hs_amp=true)) | |
| **iPhone spatial audio fixes**: no longer imports as four mono tracks; muting works | 21.2.1, Dec 2026 [R] ([Newsshooter](https://www.newsshooter.com/2026/12/02/blackmagic-design-davinci-resolve-21-2-1/)) | |

**Cinematic mode in Resolve**
- [D] macOS only. Put the clip on the timeline and select it; choose **Cinematic** in the Viewer Overlays menu; the tools appear at the bottom of the Video Inspector; click a focus point in the viewer (yellow box); set depth with **F-Stop**. — [Manual mirror ch. 45](https://docs.imaster.org/davinci-resolve-21-manual/part-6-edit/ch.-45-modifying-clips-in-the-timeline), [ch. 44](https://docs.imaster.org/davinci-resolve-21-manual/part-6-edit/ch.-44-using-the-inspector-in-the-edit-page)
- [D] The manual says you can pull focus between points, but the section gives no steps for focus keyframes or tracking. — [ch. 45](https://docs.imaster.org/davinci-resolve-21-manual/part-6-edit/ch.-45-modifying-clips-in-the-timeline)
- [D] Where depth lives: a Cinematic asset holds the original video track, a lower-resolution **disparity** track (relative depth, not distance) and a metadata track with aperture and focus decisions. The shared "rendered" file has the blur baked in and has lost that choice. — [Apple WWDC23](https://developer.apple.com/videos/play/wwdc2023/10137/)
- [D] **CineFocus** (Resolve 21) is a separate AI refocus effect with bokeh and lens effects. — Resolve changelog

**ProRes RAW in Resolve** — [R] [Digital Production, 26 Sep 2025](https://digitalproduction.com/2025/09/26/prores-raw-resolve/), tested on 20.2.1
- The full controls (Demosaic, ISO, RAW to Log, As-Shot White Balance, Color Temperature, Exposure Bias) need macOS Sequoia; Sonoma offered only exposure and white balance.
- Color Noise, Edge Contrast and Detail Enhancement work on iPhone 17 clips with Demosaic set to Custom, and slow playback.
- Decode default was HLG; Apple Log and Apple Log 2 were also offered.
- Settings are per clip; copy them with a Gallery still. Controls were missing in existing projects until a new project was made.
- Another user called iPhone RAW playback "super sluggish" in Sept 2025. — [EOSHD forum](https://www.eoshd.com/comments/topic/90285-blackmagic-brings-genlock-to-the-iphone-17-pro-while-apple%E2%80%99s-first-prores-raw-goes-straight-to-your-pocket/page/2/) [R]

**Advice and working**

- [J] Use the phone's Cinematic data when it survives transfer. Use CineFocus on normal clips or a baked file. Expect errors around hair, glass and fast movement in both.
- [J] For RAW, choose Apple Log 2 in "RAW to Log" and then treat the clip like Apple Log 2. Do not also convert it as HLG.
- [J] If an older Resolve shows odd or silent extra tracks on an iPhone 17 Pro clip, update to 21.2.1 first. Fallback: record Stereo in the phone's sound settings.
- [J] For a normal flat video, spatial video has no advantage: it is only 1080p30.

**Not known**

- No Resolve source explains whether it decodes the APAC spatial track itself or uses a stereo track, or whether Apple's Audio Mix is available. FFmpeg had an open request for APAC support in Feb 2025 ([ticket notice](https://ffmpeg.org/pipermail/ffmpeg-trac/2025-February/072813.html)), so other tools may also fail.
- A forum thread titled "Importing iPhone Cinematic Video Crashes DR 19" exists ([link](https://forum.blackmagicdesign.com/viewtopic.php?f=21&t=214088)) but could not be read; the cause is unknown.
- Which features need Studio rather than the free version was not checked item by item.

## Colour settings (adds to `08-colour/3-colour-management.md`)

*From `cinematic-terms/iphone_files.md`, section 5. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsiphone_filesmd)*

**In short.** **The Apple Log 2 question is settled by agreeing sources: Input Color Space is "Apple Log 2", Input Gamma is "Apple Log".** There is no separate Log 2 gamma.

**What the sources say**

- [R] A user reading the menus on 20 Sep 2025: "Resolve 20.2 only has Apple Log 2 in the Colour Space, and only has Apple Log in the Gamma." — [EOSHD forum](https://www.eoshd.com/comments/topic/90285-blackmagic-brings-genlock-to-the-iphone-17-pro-while-apple%E2%80%99s-first-prores-raw-goes-straight-to-your-pocket/page/2/)
- [R] A guide for **Studio 21.1** gives the same pair, with its own "Apple Log 2" entry, and says older versions may lack it. It warns against using Rec.2020 for Log 2. — [Ultra Plugin](https://ultra-plugin.com/blog/log-to-rec709-davinci-resolve)
- [R] A third guide writes "Apple Log 2 (Apple Wide Gamut)" in a table and "Apple Log 2" in its steps, with gamma "Apple Log". — [Luma Dune](https://lumadune.com/guides/apple-log-lut-davinci-resolve)
- **Contradicted by** one blog, updated July 2026 for 21.0.2, which says there is no labelled entry. — [davinciresolve21.com](https://davinciresolve21.com/blog/davinci-resolve-iphone-log-footage-import-problem) [R]. It promotes a third-party product, and its suggested workaround treats log as PQ, which does not match its own statement that Log 2 keeps the Apple Log curve. Do not follow it.
- "Apple Wide Gamut" is the name of the colour range Log 2 uses, not a second menu choice to look for. — same [blog](https://davinciresolve21.com/blog/davinci-resolve-iphone-log-footage-import-problem) and [Luma Dune](https://lumadune.com/guides/apple-log-lut-davinci-resolve) [R]
- [R] HLG iPhone clips on an SDR timeline: Media Pool > right-click > Input Color Space > **Rec.2100 HLG**. A second entry, **Rec.2100 HLG (Scene)**, also exists. With a CST: Input Color Space **Rec.2020**, Gamma the HLG entry, output Rec.709, tone mapping DaVinci, gamut mapping Saturation Compression. — [DaVinci Resolve Club, updated 22 Dec 2026](https://davinciresolveclub.com/iphone-hdr-to-sdr-davinci-resolve/)

| iPhone clip | Input Color Space | Input Gamma (CST) |
|---|---|---|
| Dolby Vision / HDR | Rec.2100 HLG (in a CST: Rec.2020) | Rec.2100 HLG |
| Apple Log (15 Pro and later) | Rec.2020 | Apple Log |
| Apple Log 2 (17 Pro) | Apple Log 2 | Apple Log |
| SDR | Rec.709 (Scene) | see the colour notes |

**Advice and working**

- [J] **Reading the symptom:** an HLG clip treated as Rec.709 has the wrong colour and brightness, often described as washed out, or overbright when a program converts without good tone mapping. Fix the input colour space first; do not repair it with Saturation and Contrast.
- [J] Start with "Rec.2100 HLG". Try "(Scene)" on one clip only if skin and mid-tones look wrong, then use the same choice for the whole project.
- [J] The Dolby Vision data is not needed for an SDR edit; the HLG picture is what gets converted.
- [J] Resolve 21's metadata view shows the input colour space and gamma, so check there which clips were read wrongly.

**Not known**

- No Blackmagic document was opened that prints the Log 2 entry. A ten-second look at the CST menu would confirm it. The dedicated Blackmagic forum thread on Log 2 settings could not be fetched.

## Variable frame rate and "30 or 29.97"

*From `cinematic-terms/iphone_files.md`, section 6. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsiphone_filesmd)*

**In short.** Built-in Camera recordings can vary slightly in frame timing. Resolve expects constant timing, so long talking clips can drift or stutter. Test the end of a long clip; convert only the clips that show a problem.

**What the sources say**

- [R] iPhone 14 Pro Max rear 1080p60 clips showed 59.89, 59.93, 59.94 and 59.95; front-camera clips showed exactly 60. — [Apple Community, 23 Jul 2023](https://discussions.apple.com/thread/255018388)
- [R] On the Blackmagic forum (11 Apr 2025), 30 fps variable-rate H.265 from an Android phone stuttered in Resolve 19 and 20 even with proxies, while 29.97 clips were fine. Members advised converting to constant-rate ProRes 422 or DNxHR, which one said had worked for iPhone footage too. — [Blackmagic Forum](https://forum.blackmagicdesign.com/viewtopic.php?p=1138018)
- [R] To spot it: MediaInfo > Frame Rate Mode > "Variable". Changing Clip Attributes does not properly repair it; transcode to constant with Shutter Encoder or HandBrake. — [davinciresolve21.com](https://davinciresolve21.com/blog/davinci-resolve-iphone-log-footage-import-problem)
- [R] Constant frame rate was officially announced only for iPhone 17 at the RAW launch. — [Digital Production](https://digitalproduction.com/2025/09/26/prores-raw-resolve/)
- [R] Changing the frame rate in Clip Attributes keeps every frame but plays them at a new speed. It also breaks the link to source timecode and can cause sound sync trouble. — [Frame.io, 7 Oct 2019](https://blog.frame.io/2019/10/07/mixed-rates-resolve-part-2/) (old article, same principle)

**Advice and working**

- [J, arithmetic] 30 against 29.97 (and 24 against 23.976, 60 against 59.94) differs by 0.1%: about 1 frame every 33 seconds at 30 fps, or 3.6 seconds an hour. If Resolve conforms by time, you see an occasional repeated or dropped frame, not drift. If you force the rate in Clip Attributes, sound separately recorded will drift.
- [J] For online work choose a whole-number timeline matching most clips: 25 for India-lit footage, 24 or 30 otherwise. Set it **before** adding clips to the timeline.
- [J] Do not "fix" 59.94 clips to 60 through Clip Attributes when they have dialogue.
- [J] Transcoding: use ProRes 422 HQ, 10-bit, constant rate equal to the intended rate, keep the HLG or Log tags, and keep the original. HandBrake outputs compressed HEVC/H.264, so ProRes through Shutter Encoder is the better edit copy. Resolve's own optimised media or proxies may not cure it, as the forum case shows.
- Commands (standard FFmpeg use, not tested on these phones):
```
# spot it: different values suggest variable timing
ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate,avg_frame_rate -of default=nw=1 in.mov
# fix it: constant 30 fps ProRes 422 HQ for an HLG clip; use only the first sound track
ffmpeg -i in.mov -map 0:v:0 -map 0:a:0 -vf fps=30 -c:v prores_ks -profile:v 3 -pix_fmt yuv422p10le -color_primaries bt2020 -color_trc arib-std-b67 -colorspace bt2020nc -c:a pcm_s16le out.mov
```
- [J] Most reliable prevention: shoot long dialogue in Blackmagic Camera or Final Cut Camera at a fixed rate, record a clap at start and end, and check both ends in the edit.

**Not known**

- No Apple page read here states how much the built-in Camera app varies its rate, or whether 17 Pro Camera-app HEVC clips are constant.

## Slow motion, shutter and 50 Hz light

*From `cinematic-terms/iphone_files.md`, section 7. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsiphone_filesmd)*

**In short.** Slow motion is only smooth when enough frames were recorded. In India use 25 fps, and for artificially lit slow motion on the 17 Pro prefer **100 fps, not 120**.

**What the sources say**

- [D] 4K100 and 4K120 are on the 17 Pro Main camera only; the 13 mini's slow motion is 1080p at 120 or 240. — [17 Pro](https://support.apple.com/en-us/125090), [13 mini](https://support.apple.com/en-ie/111873)
- [R] On iPhone 16 Pro, 4K120 can be shot in Slo-mo mode or normal Video mode, and Photos can change its playback speed later. — [MacRumors](https://www.macrumors.com/how-to/iphone-16-pro-shoot-4k-video-120-fps-slow-mo/)
- [R] Turn on **Show PAL Formats** in Settings > Camera > Record Video to get 25 fps; it reduces banding under 50 Hz light. — [Wccftech, 17 Mar 2021](https://wccftech.com/how-to/how-to-record-25fps-pal-format-video-on-iphone-and-eliminate-light-flickering-issue/), [ProVideo Coalition, 23 Sep 2021](https://www.provideocoalition.com/unlock-the-hidden-25p-mode-in-your-current-iphones-camera-app/amp/)

**Advice and working**

Playback speed that uses every recorded frame [J, arithmetic]:

| Recorded | 24 fps timeline | 25 fps timeline | 30 fps timeline |
|---|---|---|---|
| 60 | 40% | 41.67% | 50% |
| 100 | 24% | **25%** | 30% |
| 120 | **20%** | 20.83% | **25%** |
| 240 | **10%** | 10.42% | **12.5%** |

- [J] **Two methods.** (a) Clip Attributes > Video Frame Rate = timeline rate: the clip becomes slow everywhere and its sound is no longer usable in sync. Best for clips that are only ever slow. (b) Keep the native rate and use Change Clip Speed or Retime Controls with the table: best for ramps and mixed speed.
- [J] Below the table's speed, frames must be invented. Optical Flow or AI Speed Warp can do it, with possible warping around limbs, wheels and water. Speed Warp became up to 2x faster on macOS in Resolve 21 ([D], Resolve changelog).
- [J] An iPhone Slo-mo clip that has been "edited" by Photos may have its slow ramp baked in. Bring in the original.
- [J] **Shutter rule:** exposure cannot be longer than one frame, so 120 fps means 1/120 s or faster and 240 fps means 1/240 s or faster. That is at least 2 and 3 stops less light than 1/30 s. Slow motion needs daylight.
- [J] **Mains flicker:** on 50 Hz supply, many lamps pulse 100 times a second (twice per cycle; the Wccftech page says 50). A shutter of **1/50 or 1/100** collects whole pulses and stays even.
  - 25 fps at 1/50: safe, natural motion blur.
  - 30 fps is also safe if the shutter is locked at 1/50 or 1/100 in a manual app. The Camera app gives no shutter control.
  - 60 fps: lock 1/100.
  - 100 fps at 1/100: safe. 120 and 240 fps: exposure is shorter than one pulse, so flicker may remain.
  - Some cheap LEDs and screens pulse at other rates. Record 5 seconds and look for moving bands before the real take.
- [J] Outdoors by day, mains frequency does not matter; choose any rate.
- [J] For repair, try Resolve's Deflicker effect, but expect only partial success on rolling bands.

**Not known**

- Apple's own text on PAL formats and Auto FPS could not be read. An Apple thread on 120 fps flashing also redirected.

## File sizes and Mac decoding

*From `cinematic-terms/iphone_files.md`, section 8. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsiphone_filesmd)*

**In short.** HEVC is about 0.2 GB a minute at 4K30; ProRes 422 HQ about 6.6 GB; ProRes RAW 10 to 15 GB. Decoding is rarely the problem on Apple Silicon; drive speed and space are.

**What the sources say**

One minute at **4K30** unless noted:

| Format | Size | Source |
|---|---|---|
| HEVC | over 175 MB | [Final Cut Camera guide](https://support.apple.com/en-mide/guide/final-cut-camera/dev14d309a3f/ios) [D] |
| ProRes LT | over 3.1 GB | same [D] |
| ProRes 422 | over 4.4 GB | same [D] |
| ProRes 422 HQ | over 6.6 GB | same [D] |
| ProRes RAW, full sensor | over 10 GB | same [D] |
| ProRes RAW HQ, full sensor | over 15 GB | same [D] |
| H.264 4K30 | about 350 MB | [iMore, Sept 2017, iPhone 8](https://www.imore.com/how-shoot-trim-edit-and-share-4k-video-iphone) [R] |
| HEVC 4K24 | about 135 MB | same [R] |
| HEVC 4K60 | about 400 MB | same [R] |
| 1080p30 default | about 65 MB | [MacRumors, 18 Nov 2024](https://www.macrumors.com/how-to/save-storage-space-recording-video-iphone-ipad/) [R] |

- [R] Measured: RAW open gate at 25 fps about 1200 Mbps. — [Digital Production](https://digitalproduction.com/2025/09/26/prores-raw-resolve/). That is about 9 GB a minute, in line with Apple's figure [J].
- [D] ProRes can be up to 30 times larger than HEVC. — [Apple](https://support.apple.com/en-us/109041)
- [D] Example Mac: the M3 Pro and M3 Max media engines accelerate H.264, HEVC, ProRes and ProRes RAW, and decode AV1. Max has two ProRes engines. — [Apple specs](https://support.apple.com/en-us/117737)

**Advice and working**

- [J] Scaled by frame rate, not published: ProRes 422 HQ 4K60 is about 13 GB a minute and 4K120 about 26 GB a minute. That matches Apple's 220 and 440 MB/s drive rules.
- [J] 1 TB holds roughly 95 hours of 4K30 HEVC, 2.5 hours of ProRes 422 HQ, or 1.6 hours of ProRes RAW, before free-space margin.
- [J] HEVC plays through the media engine, but long-GOP files, 4K120, stacked effects and noise reduction can still stutter. Make ProRes Proxy or half-resolution proxies. For RAW, lower Decode Quality while editing and return it to full for export.
- [J] Edit RAW and 4K120 ProRes from a fast SSD, not a hard drive or memory stick.

**Not known**

- No current Apple per-minute figure was found for HEVC 4K60 HDR, 4K100/120, 1080p240, Cinematic 4K or spatial video. HDR and high frame rates will be larger than the older figures.
- The Mac's chip was not looked up. Check Apple's spec page for that model.
