# Insta360 ONE RS files

What each wide and 360 lens records, which files go straight into Resolve, and what Insta360 Studio must do first. Nothing here was tried on real ONE RS files. Colour is in [matching mixed cameras](../08-colour/5-matching-mixed-cameras.md).

## What does each lens record, and how do I tell the files apart?

*From `cinematic-terms/insta360_one_rs_files.md`, section 1. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsinsta360_one_rs_filesmd)*

**In short.** The two wide lenses record `.mp4`. The two 360 lenses record `.insv`. Between the two wide lenses, frame size is the best clue (4000x3000 and 6016x2560 = 4K Boost; 5312x2988 and 5472x2328 = 1-Inch Wide Angle). "Wide camera" in the user's request could be either, so check one file first.

**What the sources say**

**Video [Doc]**

| Lens | File | Sizes and frame rates | Max bit rate | Colour profiles |
|---|---|---|---|---|
| 4K Boost Lens | `.mp4` | 6016x2560 at 25/24 (6K Widescreen, 2.35:1); 4000x3000 (4:3) at 30/25/24; 3840x2160 at 60/50/30/25/24; 2720x1530 at 100/60/30/25/24; 1920x1080 at 200/120/60/30/25/24 | 100 Mbps | Standard, Vivid, LOG |
| 1-Inch Wide Angle Lens | `.mp4` | 5472x2328 at 30/25/24 (Widescreen mode); 5312x2988 (5.3K) at 30/25/24; 3840x2160 at 60/50/30/25/24; 2720x1530 at 60/30/25/24; 1920x1080 at 120/60/30/25/24 | 100 Mbps | Standard, Vivid, LOG |
| 5.7K 360 Lens | `.insv` | 5760x2880 at 30/25/24; 3840x1920 at 50/30; 3008x1504 at 100 (all 2:1) | 100 Mbps | Standard, Vivid, LOG |
| 1-Inch 360 Lens | `.insv` | 6144x3072 at 25/24; 5888x2944 at 30; 3840x1920 at 30/25/24; 3040x1520 at 50 (all 2:1) | 120 Mbps | Standard, Vivid, LOG |

Sources: first three rows — [Insta360 ONE RS product page](https://www.insta360.com/product/insta360-oners); last row — [Insta360 1-Inch 360 product page](https://www.insta360.com/product/insta360-oners/1inch-360).

**Photos [Doc]**

| Lens | Formats | Sizes |
|---|---|---|
| 4K Boost | `.jpg`, RAW `.dng` | 8000x6000, 8000x4500, 4000x3000, 4000x2250 |
| 1-Inch Wide Angle | `.jpg`, RAW `.dng` | 5312x3552, 5312x2988 |
| 5.7K 360 | `.insp`, RAW `.dng` | 6080x3040 |
| 1-Inch 360 | `.insp`, RAW `.dng` | 6528x3264 |

Same two sources as above.

**Video modes [Doc]**
- 4K Boost: Standard, Slow Motion, Active HDR, Timelapse, TimeShift, Loop, 6K Widescreen. — [ONE RS product page](https://www.insta360.com/product/insta360-oners)
- 1-Inch Wide Angle: Standard, Slow Motion, Timelapse, TimeShift, Loop, Widescreen. Active HDR is not listed for it. — [same page](https://www.insta360.com/product/insta360-oners)
- 5.7K 360: Standard, HDR, Timelapse, TimeShift, Bullet Time, Loop. — [same page](https://www.insta360.com/product/insta360-oners)
- 1-Inch 360: Standard, Timelapse, TimeShift, Loop. No HDR *video* and no Bullet Time are listed. HDR is a photo mode. — [1-Inch 360 page](https://www.insta360.com/product/insta360-oners/1inch-360)
- The ONE RS manual agrees that 6K Widescreen and Active HDR belong to the 4K Boost Lens, and HDR video to the 360 Lens. — [ONE RS manual, modes](https://onlinemanual.insta360.com/oners/en-us/faq/firmware/modes)
- Active HDR widens dynamic range for action shots. Insta360 does not recommend it in low light. — [4K Boost tips](https://insta360.com/blog/tips/insta360-one-rs-4k-boost-lens-pro-tips.html)
- 6K Widescreen: stabilisation is added in Insta360 Studio, not in camera. Shoot it in good light. [Doc] — [4K Boost tips](https://insta360.com/blog/tips/insta360-one-rs-4k-boost-lens-pro-tips.html). A reviewer found unstabilised pans "a little jumpy" and was not convinced by the mode. [User, 22 Mar 2022] — [Digital Camera World](https://digitalcameraworld.com/reviews/insta360-one-rs-twin-edition-review)

**Codec: sources conflict**
- Insta360's own comparison pages give **H.264** for ONE RS Twin Edition, and H.264/H.265 for the older ONE R. [Doc] — [RS vs R](https://www.insta360.com/product/compare/oners_twin-vs-oner_twin), [X3 vs RS](https://www.insta360.com/product/compare/x3-vs-oners_twin)
- A review says it records up to 100 Mbps using **H.265**. [User, 22 Mar 2022] — [Digital Camera World](https://digitalcameraworld.com/reviews/insta360-one-rs-twin-edition-review)
- The main product pages do not name a codec. — [ONE RS](https://www.insta360.com/product/insta360-oners), [1-Inch 360](https://www.insta360.com/product/insta360-oners/1inch-360)

**LOG is not the same label as I-Log**
- ONE RS offers a "LOG" profile, — [ONE RS product page](https://www.insta360.com/product/insta360-oners) — but Insta360's comparison pages mark **I-Log as not supported** on ONE RS Twin Edition. [Doc] — [X3 vs RS](https://www.insta360.com/product/compare/x3-vs-oners_twin), [RS vs R](https://www.insta360.com/product/compare/oners_twin-vs-oner_twin)

**Other limits [Doc]**
- ISO 100–3200 for video on both 360 and wide versions. — [1-Inch 360 page](https://www.insta360.com/product/insta360-oners/1inch-360), [4K Edition spec sheet at a retailer](https://www.cliftoncameras.co.uk/uploads/specifications/Insta360%20One%20RS%204K%20Edition.pdf), [1-Inch Edition spec sheet](https://www.cliftoncameras.co.uk/uploads/specifications/Insta360%20One%20RS%201-Inch%20Edition.pdf)
- Card: exFAT microSD, UHS-I, V30, up to 1 TB. — [4K Edition spec sheet](https://www.cliftoncameras.co.uk/uploads/specifications/Insta360%20One%20RS%204K%20Edition.pdf)

**Advice and working**

**Identify the lens from a file [Judgement, from the tables above]**
1. `.insv` or `.insp` = a 360 lens. `.mp4` or `.jpg` = a wide lens.
2. For `.mp4`, read the frame size (Finder > Get Info, or Resolve > Clip Attributes):
   - 4000x3000, 6016x2560, 1080p200 or 2.7K100 = 4K Boost.
   - 5312x2988 or 5472x2328 = 1-Inch Wide Angle.
   - Plain 4K, 2.7K or 1080p at shared frame rates could be either. Look at another clip or a photo from the same day (8000x6000 = 4K Boost; 5312x3552 = 1-Inch).
3. For 360, open in Insta360 Studio and read the stitched size: 5760x2880 = 5.7K 360 Lens; 6144x3072 or 5888x2944 = 1-Inch 360. 3840x1920 at 30 could be either. If each lens is a separate file, each picture should be about half as wide (for example about 2880x2880 or 3072x3072).
4. 6K Widescreen adds a lot of width but only a little height over 4K (2560 against 2160 lines), so it suits a 2.35:1 picture, not big vertical crops.
5. At 24 fps, 1080p200 plays about 8.3 times slower, 1080p120 is 5 times slower, 2.7K100 about 4.2 times, 4K60 is 2.5 times.
6. Treat ONE RS clips as 8-bit until a file check says otherwise. Insta360 advertises 10-bit only for later cameras (for example 10-bit I-Log on X6 — [X5/X6 I-Log manual](https://onlinemanual.insta360.com/x5/en-us/operating_tutorials/capture-preview/shooting-function/i-log)). With 8-bit LOG, strong grades can band. Choose Standard for easy work, and LOG only for well-exposed, high-contrast scenes.
7. To settle codec, bit depth and frame-rate type on real files: `ffprobe -v error -show_entries stream=codec_name,pix_fmt,width,height,r_frame_rate,avg_frame_rate -of default=nw=1 clip.mp4`. `yuv420p` = 8-bit; `yuv420p10le` = 10-bit. Unequal `r_frame_rate` and `avg_frame_rate` suggests variable frame rate.

**Not known**

- No Insta360 page found that states bit depth for ONE RS.
- H.264 or H.265 per lens and mode is unresolved. Check a real file.

## File names and types: what must stay together?

*From `cinematic-terms/insta360_one_rs_files.md`, section 2. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsinsta360_one_rs_filesmd)*

**In short.** Copy the whole `DCIM/Camera01` folder and rename nothing. A 360 clip at full size is normally two `.insv` files plus one `.lrv`, and Insta360 Studio pairs them by name.

**What the sources say**

- Files are in `DCIM > Camera01`. Connect the camera with the official cable. [Doc] — [ONE RS file transfer](https://onlinemanual.insta360.com/oners/en-us/camera/filetransfer). Set the camera to **U-Disk** mode before connecting. [Doc] — [ONE RS troubleshooting](https://onlinemanual.insta360.com/oners/en-us/faq/troubleshooting)
- **Two files per 360 clip.** Because of the high bit rate of 5.7K 360, each recording makes "two high-resolution VID files" plus one LRV. [Doc] — [ONE RS troubleshooting Q16](https://onlinemanual.insta360.com/oners/en-us/faq/troubleshooting)
- The 1-Inch 360 also makes three files per video: front lens, rear lens and low-resolution preview. They share a number such as "001". [User, 30 Jun 2022] — [360 Rumors](https://360rumors.com/download-1-inch-360/)
- **Never rename.** "It is absolutely critical that you do not rename the files." Renamed files cannot be paired in Studio. The set must be in the same folder. Subfolders per scene are fine if each set stays together. [User, 30 Jun 2022] — [360 Rumors](https://360rumors.com/download-1-inch-360/)
- **Name pattern** `VID_20240416_213000_00_001`: type (VID, LRV or IMG), date, time, lens and master/proxy digits, sequence number. First digit: 0 = back lens (facing the scene), 1 = screen-side lens. Second digit: 0 = master, 1 = proxy. So `_00_` = back lens master and `_10_` = screen-side lens master. [Doc, but for X-series cameras] — [X3 file format manual](https://onlinemanual.insta360.com/x3/en-us/operating-tutorials/storage/fileformat)
- **Conflict:** Studio's import-error page calls the pair "00" (front) and "01" (rear), and lists ONE RS among its models. [Doc] — [Studio media import errors](https://onlinemanual.insta360.com/studio/en-us/troubleshooting/file-import-issue/media-import-issue)
- Correct extensions: `.insv` 360 master, `.lrv` 360 proxy, `.mp4` wide video, `.insp` Insta360 photo. "Unknown error (2)" in Studio can mean a changed extension or damage; restore the right extension and import again. An `.lrv` alone cannot be edited. If one lens file is missing, Studio reports that it cannot be retrieved. [Doc] — [Studio media import errors](https://onlinemanual.insta360.com/studio/en-us/troubleshooting/file-import-issue/media-import-issue)
- `.lrv` is a small preview copy, not for final use. It can be deleted when the work is finished. `.insv` is the original: if deleted, it is gone. [Doc, page date 22 Jun 2026] — [INSV vs LRV](https://www.insta360.com/blog/tips/how-insv-vs-lrv-video-files-transfer-workflow.html)
- `.insp` exports as JPG from the app, or as JPG and DNG from Studio. [Doc, X-series page] — [X3 file format manual](https://onlinemanual.insta360.com/x3/en-us/operating-tutorials/storage/fileformat). Studio's DNG export can roughly triple file size. [Doc] — [Studio export](https://onlinemanual.insta360.com/studio/en-us/operation-guide/file-management/file-export-instructions)
- **`PRO_` wide files.** `.mp4` files whose names start `PRO_` must go through the app or Studio to set aspect ratio and add Post FlowState. [Doc] — [ONE RS product page](https://www.insta360.com/product/insta360-oners)
- This is the same split as on ONE R: Basic = `.mp4` stabilised in camera; Pro = `PRO_` file stabilised later with FlowState, at all sizes and frame rates. [Doc, ONE R page] — [ONE R Basic & Pro](https://onlinemanual.insta360.com/oner/en-us/camera/basic&pro)
- Studio says gyroscope data cannot be exported. [Doc] — [Studio export](https://onlinemanual.insta360.com/studio/en-us/operation-guide/file-management/file-export-instructions)

**Advice and working**

- **[Judgement]** Because the gyro data travels with the original clip and Studio cannot export it separately, keep the untouched original always. A re-encoded or trimmed copy may lose it.
- **[Judgement]** Suggested folders: `01_Camera_Originals/ONE_RS/2026-12-27_Card01/DCIM/Camera01/` (read-only, never renamed), `02_Studio_Exports/`, `03_Proxies/`, `04_Resolve/`, `05_Renders/`. Put scene names on folders and on *Studio exports*, not on originals. In Resolve, use Clip Name metadata rather than renaming the file.
- **[Judgement]** Copy to two drives and check that a few clips open before formatting the card.

**Not known**

- No ONE RS-specific name table was found. Lens digits come from X-series pages. Read your own card to confirm.
- No official page found on what happens to the 4 GB or time-based splitting of long ONE RS clips.

## What opens directly in Resolve, and does Resolve support `.insv`?

*From `cinematic-terms/insta360_one_rs_files.md`, section 3. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsinsta360_one_rs_filesmd)*

**In short.** As of 27 December 2026 (Resolve 21.1.2), I found **no evidence of native `.insv` support or stitching, and no official Insta360 plug-in for Resolve**. In-camera stabilised `.mp4` wide clips import directly. `PRO_` wide files should be processed first, and `.insv` should go through Insta360 Studio.

**What the sources say**

| File | In Resolve | Label |
|---|---|---|
| Wide `.mp4` (FlowState in camera) | Import directly. Resolve on Mac decodes H.264 and H.265 in `.mp4` | [Doc] [Resolve 20 codec list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_Supported_Codec_List.pdf) |
| Wide `PRO_*.mp4` | Studio or the app must add stabilisation and aspect ratio | [Doc] [ONE RS page](https://www.insta360.com/product/insta360-oners) |
| `.insv` | Not in the codec list. Resolve will not import it directly | [Doc by omission] [codec list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_Supported_Codec_List.pdf); [User, 24 Nov 2026] [Spatial Film guide](https://spatial.film/resolve/guide/) |
| `.dng` | Listed as decode-only | [Doc] [codec list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_Supported_Codec_List.pdf) |
| `.jpg` | Import directly | [Judgement] |
| `.insp` | Export to JPG or DNG in Studio first | [Judgement] from [X3 file manual](https://onlinemanual.insta360.com/x3/en-us/operating-tutorials/storage/fileformat) |

**What Resolve 21 added**
- 21.0 (June 2026): VR180 and VR360 "standard immersive" workflow; clips viewed as immersive or viewport; immersive timelines with their own transform controls; PanoMap immersive rotation in Fusion; Deliver presets for Meta Quest and YouTube; **Insta360 I-Log in colour management**. No `.insv` is mentioned. [2 Jun 2026] — [Newsshooter](https://www.newsshooter.com/2026/06/02/davinci-resolve-21-final-release/). Blackmagic confirms the immersive option, PanoMap rotation and presets, and names neither INSV nor Insta360 in that release. [Doc, 14 Apr 2026] — [Blackmagic release](https://www.blackmagicdesign.com/media/partial/release/20260414-01)
- 21.1 (Sept 2026): adds Canon EOS VR import for VR180; no `.insv`. — [Newsshooter, 7 Sep 2026](https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/)
- 21.1.2 (Oct 2026): no mention of 360, Insta360 or `.insv`. — [Newsshooter, 26 Oct 2026](https://www.newsshooter.com/2026/10/26/davinci-resolve-21-1-2/)
- A tester using 21.0.3 also reports no native `.insv` decoding, and says Adobe Premiere has an official Insta360 plug-in while Resolve does not. [User, 31 Jul 2026; the site sells a Resolve helper product] — [TryUncle](https://tryuncle.com/learn/davinci-resolve/insta360-x4-footage-import-davinci-resolve-settings.md)

**Renaming `.insv` to `.mp4`**
- A user workaround: rename a *copy* to `.mp4`, import both lens files, apply KartaVR to each, set roll to -90° on one and +90° on the other, then merge. No camera model or date is given. [User] — [Insta360 forum](https://forums.insta360.com/section/17/post/26298)
- What you see is the raw fisheye circles, not a stitched picture. [User, 31 Jul 2026] — [TryUncle](https://tryuncle.com/learn/davinci-resolve/insta360-x4-footage-import-davinci-resolve-settings.md)

**Third-party plug-ins (none confirmed for ONE RS)**
- Spatial Film Immersive Utility 1.4.0: Mac with Apple silicon and macOS 26 or later; Resolve Studio 20 or later. Supports Insta360 **X5 and X6** `.insv` only, through a free converter that makes a lossless `.mp4` twin. It can also reframe **any already stitched 2:1 video**, so ONE RS works after a Studio 360 export. [User/vendor, 24 Nov 2026] — [guide](https://spatial.film/resolve/guide/)
- InstaReframeX6 v2.1: free on GitHub, Resolve Studio 21, calibrated for **X6 only**. It splits the `.insv` without re-encoding. [Vendor] — [GitHub](https://github.com/CaptRauti/InstaReframeX6)

**Advice and working**

- **[Judgement]** Do not rename originals. Renaming gives you no stitch, FlowState, horizon lock or lens calibration, and breaks Studio pairing. Use a duplicate and only for effects work on a single lens.
- **[Judgement]** Resolve's new Insta360 I-Log colour option is not proven right for ONE RS "LOG", because Insta360 marks I-Log as unsupported on that camera. Test it against a Standard-profile shot of the same scene before trusting it.

**Not known**

- The Resolve 21 codec list was not opened. The Resolve 20 list was used. No search result showed a later change, but absence of evidence is not proof. A quick test (drag one copied `.insv` into the Media page) settles it.
- The Blackmagic Forum threads on Insta360 were blocked to the fetch tool.

## Insta360 Studio: what to do there and how to export

*From `cinematic-terms/insta360_one_rs_files.md`, section 4. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsinsta360_one_rs_filesmd)*

**In short.** Studio is where 360 files get stitched, stabilised and levelled. Export either a flat reframed video (simple) or a 2:1 360 video (reframe later in Resolve). Use ProRes for grading and effects.

**What the sources say**

**Prepare**
- Stabilisation options: automatic horizon correction, FlowState, and Lock Direction. [Doc, ONE R-era page] — [Studio basic settings](https://onlinemanual.insta360.com/oner/en-us/studio/import/basicsetting)
- Decide on stabilisation *before* setting keyframes. Turning it on later changes the angles. [Doc] — [Insta360 Studio course](https://www.insta360.com/support/supportcourse?post_id=20605)
- 360 Horizon Lock keeps the horizon level at any camera angle, without cropping, on the 1-Inch 360. [Doc] — [1-Inch 360 page](https://www.insta360.com/product/insta360-oners/1inch-360)
- Stitching: choose the matching lens guard or dive case (above or under water). Calibration options are Dynamic Stitching, Chromatic Calibration and Aerial Edition. [Doc] — [Studio basic settings](https://onlinemanual.insta360.com/oner/en-us/studio/import/basicsetting). If the seam is poor, pick a reference frame and calibrate the clip. [Doc] — [Studio course](https://www.insta360.com/support/supportcourse?post_id=20605)
- Chromatic Calibration: tick it when one half is lighter, darker or a different colour. [Doc, page date 30 Dec 2025] — [1-Inch 360 tips](https://insta360.com/blog/tips/rs-1-inch-360-pro-tips-best-settings.html)
- Media Processing options: ColorPlus (photos), **AquaVision** (underwater video), True Audio (voice or action focus). [Doc, ONE R-era page; current Studio may name these differently] — [Media Process](https://onlinemanual.insta360.com/oner/en-us/studio/import/mediaprocess)

**Reframe**
- A keyframe stores pan, tilt, FOV and distance. Views include Tiny Planet, Crystal Ball, Fisheye, Natural and Flat. Tiny Planet can also be a transition between keyframes. [Doc] — [Studio course](https://www.insta360.com/support/supportcourse?post_id=20605)
- Deep Track keeps a subject in frame. ONE RS is supported. Only 360 video, not Bullet Time or Timelapse. Steps: select the clip, find a clear frame, click Deep Track. [Doc] — [Deep Track](https://onlinemanual.insta360.com/studio/en-us/operation-guide/edit-function/deep-tracking-function)

**Export**
- Codecs: H.264, H.265 and ProRes 422. [Doc] — [X2 Studio export](https://onlinemanual.insta360.com/onex2/en-us/studio/export). Insta360 recommends H.264 for sharing and ProRes for heavy post work such as layers and grading. [Doc, Chinese page] — [Studio export parameters](https://onlinemanual.insta360.com/studio/zh-cn/operation_guide/file_management/exported-parameter). For mixing in other editors its 4K Boost page suggests 4K ProRes 422 HQ. [Doc] — [4K Boost tips](https://insta360.com/blog/tips/insta360-one-rs-4k-boost-lens-pro-tips.html)
- Media page: export at the original size. Sources under 50 fps export only at the shot rate; 50 fps or more can drop to an even division (100 to 50 or 25, not 24 or 30). Project page: 24 to 60 fps; 1080p, 2K or 4K. The bit rate you set is a target, not a promise. [Doc] — [Studio export parameters](https://onlinemanual.insta360.com/studio/zh-cn/operation_guide/file_management/exported-parameter)
- **360 (2:1) export:** Studio 5.6.1 or later. Make a project with Aspect Ratio 2:1, edit, use Reorient to set the front, then Export with a platform preset. ONE RS is listed. [Doc] — [VR 360 export](https://onlinemanual.insta360.com/studio/en-us/operation-guide/file-management/instructions-for-vr-panoramic-video-editing-and-export)
- Keep the highest size and bit rate until the final export. Do not shoot 4K on the 1-Inch 360: use 6K at 30. [Doc] — [1-Inch 360 tips](https://insta360.com/blog/tips/rs-1-inch-360-pro-tips-best-settings.html)
- Reframing 16:9 from 360 gives "a noticeable loss of resolution". [User, 22 Mar 2022] — [Digital Camera World](https://digitalcameraworld.com/reviews/insta360-one-rs-twin-edition-review)

**LUTs**
- Official place: Insta360 Downloads > Insta360 Studio > LUT > Download. ONE RS is on the page's list of applicable models. Load the LUT in your colour software. [Doc] — [Studio LUT](https://onlinemanual.insta360.com/studio/en-us/operation-guide/plugin-features/studio-lut)
- For grading in Resolve, turn off Studio's own colour changes before export. [User] — [TryUncle](https://tryuncle.com/learn/davinci-resolve/insta360-x4-footage-import-davinci-resolve-settings.md)

**Advice and working**

**[Judgement] Which export?**

| Goal | Export from Studio | Then in Resolve |
|---|---|---|
| Normal 16:9 or 9:16 video from 360 | Reframed flat video, ProRes 422, original frame rate, no trim of useful ends | Cut and grade as any clip |
| Change the view during the edit, or tiny planet in Fusion | 2:1 360 video, full size, ProRes 422 | Reframe in Fusion |
| Upload an interactive 360 video | 2:1 360 video, full size | 2:1 timeline, 360 metadata |
| `PRO_` or 6K Widescreen wide clips | Stabilised at original size, ProRes 422 | Cut and grade |
| Wide clips stabilised in camera | No Studio step | Import directly |

- A normal view taken from a 5.7K sphere is much smaller than 5.7K. A 90° view covers about a quarter of the width: 5760 / 4 = 1440 pixels, or 6144 / 4 = 1536. So reframed ONE RS 360 suits a 1080p finish or short 4K inserts, not a full 4K film.
- ProRes 422 does not add colour depth that the camera did not record. It gives smoother playback and avoids another round of heavy compression.
- Apply the LOG-to-Rec.709 LUT once: in Studio *or* in Resolve. In Resolve, correct exposure and balance in a node before the LUT node.
- With LOG clips, do not leave the profile conversion on in Studio and convert again in Resolve.

**Not known**

- The current ProRes variants offered (422, HQ, LT) and any size limits per camera were not confirmed.
- The name of the LUT file for ONE RS was not seen, only the download route. Some later LUTs may be made for I-Log cameras (X5, X6); check the label.
- Lens distortion correction controls for ONE RS wide files were not documented on pages opened.

## 360 editing in Resolve

*From `cinematic-terms/insta360_one_rs_files.md`, section 5. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsinsta360_one_rs_filesmd)*

**In short.** Use a stitched 2:1 file and a 2:1 timeline for 360 output, or Fusion's Spherical Camera for a flat view. Resolve 21 can deliver YouTube VR360 with a preset. The free KartaVR toolset still installs but is no longer developed.

**What the sources say**

**Built-in tools**
- Fusion's VR group has Lat Long Patcher, Pano Map, Spherical Camera and Spherical Stabilizer. [Doc, Resolve 18.6 manual copy] — [VR Nodes chapter](https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part2544.htm)
- **PanoMap** converts between 360 layouts and turns the view (pitch, yaw, roll). It does not stitch. **Spherical Camera** is a virtual 3D camera inside the sphere; used with a 3D renderer. [User, 31 Jul 2026] — [TryUncle 360 guide](https://tryuncle.com/learn/davinci-resolve/davinci-resolve-360-video-editing-tutorial.md)
- **Spherical Stabilizer** is Studio only. It needs a spherical picture, tracks features, then smooths or removes turning. Controls: track forward or back, Stabilization Strength (0 to 1), Smoothing (0 = fixed view, 1 = gentle), Offset Rotation. The first tracked frame is the reference. [Doc, 18.6 manual copy] — [Spherical Stabilizer](https://www.steakunderwater.com/VFXPedia/__man/Fusion18-6/Fusion18_Manual_files/part1182.htm)

**Timeline**
- Match the timeline to the stitched clip exactly, for example 5760x2880 or 6144x3072, and match frame rate. A black column at the seam often means the sizes differ. For Resolve 21's immersive tools, set the timeline type to Immersive when creating it. [User] — [TryUncle 360 guide](https://tryuncle.com/learn/davinci-resolve/davinci-resolve-360-video-editing-tutorial.md)
- Free Resolve stops at UHD, so full-size 360 needs Studio, which the user has. [User] — [Spatial Film](https://spatial.film/resolve/guide/)

**360 label (metadata)**
- Resolve 21 has VR360 Deliver presets for YouTube and Meta Quest. [Doc] — [Blackmagic, 14 Apr 2026](https://www.blackmagicdesign.com/media/partial/release/20260414-01). A guide says they also write the metadata; on Resolve 20 and earlier use Google's free Spatial Media Metadata Injector. [User] — [TryUncle 360 guide](https://tryuncle.com/learn/davinci-resolve/davinci-resolve-360-video-editing-tutorial.md)
- To tag a clip as 360: Clip Attributes > Stereoscopic Mode "Monoscopic", Projection Format "Equirectangular 360°". [User, 24 Nov 2026] — [Spatial Film](https://spatial.film/resolve/guide/)
- YouTube links to the metadata tool, advises encoding at high resolution, and says 360 playback can take up to an hour to appear. [Doc] — [YouTube Help](https://support.google.com/youtube/answer/6178631?hl=en)

**KartaVR / Kartaverse**
- Free, installed with the Reactor package manager. On **23 January 2026** its author paused development, with no planned updates or support. It can still be downloaded. [Doc by author] — [Kartaverse group](https://groups.google.com/g/kartaverse/c/FPQgJIo2agU)

**Advice and working**

**[Judgement] Simple Fusion recipes, not tested**
- *Flat view from 360:* `MediaIn (2:1 clip)` > `Spherical Camera` image input, then connect it with `Merge3D` if needed to `Renderer3D` > `MediaOut`. Set Renderer size to 1920x1080, animate the camera's rotation and angle of view.
- *Level or turn the sphere:* `MediaIn` > `PanoMap` (LatLong in, LatLong out, change rotation) > `MediaOut`.
- *Remove a tripod or add a title without bending:* use `Lat Long Patcher` to extract a flat patch, paint or add text, and apply it back with a second patcher.
- *Tiny planet:* Studio's Tiny Planet view is easiest. In Resolve it needs a different projection (KartaVR or a polar-type warp).
- Resolve's normal Edit-page zoom, rotate, lens blur, vignettes and wipes can break the left-right wrap of a 360 picture. Prefer whole-frame colour changes, straight cuts and dissolves. Check the seam by yawing the picture 180° with PanoMap.
- Prefer Studio stabilisation to Spherical Stabilizer for ONE RS, because Studio uses the camera's gyro data and the Fusion tool can only track the picture.
- After export, upload as Unlisted and wait for the 360 control. If the video plays as a flat stretched picture, the metadata is missing: run the injector on a copy.

**Not known**

- Manual pages for PanoMap, Spherical Camera and Lat Long Patcher controls could not be opened. The patcher recipe is from general knowledge.
- KartaVR on Resolve 21 was not verified.
- Whether the Resolve 21 YouTube preset writes metadata was not confirmed in a Blackmagic manual.

## Stabilisation: camera, Studio, Gyroflow or Resolve?

*From `cinematic-terms/insta360_one_rs_files.md`, section 6. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsinsta360_one_rs_filesmd)*

**In short.** Choose one stabiliser per clip. Studio is the safe default for `PRO_` and all 360 files. Gyroflow supports ONE RS wide files inside Resolve, but not the 1-Inch 360.

**What the sources say**

- 4K Boost has two routes: **FlowState** in camera, for quick sharing; and **Post FlowState**, for editing later, with a wider view. [Doc] — [4K Boost tips](https://insta360.com/blog/tips/insta360-one-rs-4k-boost-lens-pro-tips.html), [ONE RS modes](https://onlinemanual.insta360.com/oners/en-us/faq/firmware/modes)
- In-camera FlowState works up to 4K60 and saves MP4. [User, 22 Mar 2022] — [CineD](https://www.cined.com/insta360-one-rs-review-the-modular-one-r-on-steroids/)
- **Gyroflow:** ONE R and ONE RS are supported, no manual sync needed, with built-in official lens profiles. 360 cameras, including "ONE RS 1-Inch 360", are **not** supported. Some Insta360 models need FreeFrame mode so motion data is saved. Avoid strong motion blur. [Doc] — [Gyroflow Insta360 page](https://docs.gyroflow.xyz/app/getting-started/supported-cameras/insta360)
- **Install on Mac:** Gyroflow app > Video editor plugins > OpenFX > Install. Or copy `Gyroflow.ofx.bundle` to `/Library/OFX/Plugins` (the main Library, not the user one). [Doc] — [Gyroflow Resolve page](https://docs.gyroflow.xyz/app/video-editor-plugins/davinci-resolve-openfx)
- **Use:** Preferences > external scripting = **Local**; select the clip; add the Gyroflow effect; click **Load for current file**. Needs Resolve Studio. Does not work on Compound Clips. If it says "No gyro data in this file", the data is not in that clip. Turn off Stabilization Overview before rendering. [Doc] — [same page](https://docs.gyroflow.xyz/app/video-editor-plugins/davinci-resolve-openfx)
- For Insta360, the plug-in can be used directly; opening the Gyroflow app first is not required. It works without re-encoding. Vertical footage works properly only if clip and timeline have the same shape. [Doc] — [plug-in workflow](https://docs.gyroflow.xyz/app/video-editor-plugins/general-plugin-workflow)

**Advice and working**

**[Judgement]**

| Situation | Use |
|---|---|
| Quick share, little editing | In-camera FlowState |
| Important wide shots | Post FlowState (`PRO_`), then Studio |
| Wide shots where you want control over crop and smoothing in the timeline | Gyroflow on the untouched original with camera stabilisation off |
| Any 360 clip | Studio |
| Clip with no gyro data, or a small remaining shake | Resolve's own Stabilization in the Inspector |

- Do not put Gyroflow or Resolve stabilisation on a clip that already has in-camera FlowState. The picture has already been warped, so the gyro correction no longer matches.
- Do not use a Studio export with Gyroflow: use the original.
- Use a fast shutter for stabilised action shots, and add motion blur later if wanted. A 180° shutter plus strong stabilisation gives smeared frames that do not move.

**Not known**

- Gyroflow's page does not say which ONE RS setting ("Post FlowState" or other) keeps motion data. Test one short clip.
- Whether the 5.7K 360 Lens works as a single-lens source is not stated.

## Known problems and fixes

*From `cinematic-terms/insta360_one_rs_files.md`, section 7. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsinsta360_one_rs_filesmd)*

**In short.** Most problems come from three causes: moved or renamed files, heavy compressed video, and weak light. Proxies solve playback, not picture quality.

**What the sources say**

- **Stitch line:** keep people at least 0.5 m away (more if possible), keep main subjects off the seam, do not rotate the camera while shooting. [Doc, page date 30 Dec 2025] — [1-Inch 360 tips](https://insta360.com/blog/tips/rs-1-inch-360-pro-tips-best-settings.html). The manual's minimum distances are 60 cm for the 360 Lens and 50 cm for the 1-Inch 360. [Doc] — [ONE RS specs](https://onlinemanual.insta360.com/oners/en-us/faq/specs)
- **Low light:** the 5.7K 360 module sometimes gave "strange artifacts" in low light. [User, 22 Mar 2022] — [CineD](https://www.cined.com/insta360-one-rs-review-the-modular-one-r-on-steroids/). On the 1-Inch 360, set exposure by hand and lower ISO and shutter speed when still; use a faster shutter and higher ISO when moving. [Doc] — [1-Inch 360 tips](https://insta360.com/blog/tips/rs-1-inch-360-pro-tips-best-settings.html)
- **Recording stops or card errors:** use the right card; back up, then format as exFAT; file fragmentation can also make a card too slow. [Doc] — [ONE RS troubleshooting](https://onlinemanual.insta360.com/oners/en-us/faq/troubleshooting)
- **Playback lag:** Project Settings > Master Settings > Optimized Media: choose Half and ProRes 422 Proxy. In the Media Pool, right-click > Generate Optimized Media. Then Playback > Use Optimized Media If Available. Optimised files are only for use inside Resolve. [User, reputable trade source] — [Frame.io workflow guide](https://workflow.frame.io/guide/resolve-proxies)
- H.264 and H.265 decoding on Mac is hardware accelerated where the Mac supports it. [Doc] — [Resolve 20 codec list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_Supported_Codec_List.pdf)

**Advice and working**

**[Judgement] Problem and fix table**

| Problem | Likely cause | Fix |
|---|---|---|
| Red "Media Offline" | Files moved, drive unplugged or renamed | Reconnect the drive; right-click clips > Relink Selected Clips |
| Studio cannot open a 360 clip | One lens file missing or renamed | Put the whole set in one folder; restore names |
| Two round pictures in Resolve | Raw `.insv` renamed to `.mp4` | Stitch in Studio |
| Clip looks shaky and very wide | `PRO_` file used directly | Process in Studio, or use Gyroflow |
| Lag | Compressed 5.3K or 6K video | Lower Timeline Proxy Resolution first, then make proxies, or use ProRes exports |
| Sound drifts | Variable frame rate | Check with ffprobe; make a constant-rate copy, or export through Studio |
| Wobble or jelly on fast pans or vibration | Rolling shutter | Solid mount, faster shutter; Gyroflow (gyro-based) or Resolve Studio's Rolling Shutter effect. Cannot always be fixed |
| Grey, flat picture | LOG without conversion | Add the correct LUT or colour transform once |
| Colour bands in sky | 8-bit LOG pushed hard | Smaller grade; light noise reduction before contrast; Resolve's Deband; add fine grain |

**[Judgement] Card to finished video in 10 steps**
1. Set the camera to U-Disk. Copy all of `DCIM/Camera01` to two drives. Rename nothing.
2. Sort by type: `.mp4`, `PRO_*.mp4`, `.insv` with `.lrv`, photos.
3. Check one file per lens for size, codec and frame rate.
4. In Studio, open `.insv` and `PRO_` files: stabilise, level the horizon, fix the stitch.
5. Reframe with keyframes or Deep Track, or export 2:1.
6. Export ProRes 422 at the original frame rate, into `02_Studio_Exports`.
7. In Resolve, set the timeline frame rate **before** importing (it is hard to change later). Import exports, camera-stabilised `.mp4` files and photos.
8. Make proxies if playback is not smooth. Cut, add sound and titles.
9. Grade: convert LOG once, balance, match lenses, then add the look.
10. Deliver. Use the VR360 preset only for a 2:1 interactive 360 video.

**Not known**

- I found no measured rolling-shutter figure and no reliable report of variable frame rate in ONE RS files. Both rows in the table are general video practice, not proven ONE RS faults.
- Pages I could not open: Blackmagic Forum threads (site refused), several manual pages, and some review pages. The shared page-fetch limit was also reached several times.
