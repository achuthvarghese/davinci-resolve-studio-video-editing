---
name: "camera-footage-prep"
description: "Prepare Insta360 ONE RS (wide or 360) and iPhone footage for DaVinci Resolve. Use before importing or matching these cameras, for .insv, PRO_, LOG, Apple Log, ProRes RAW, Cinematic or HDR clips, 360 reframing and safe copying."
---

# Camera footage: from the card to Resolve

For the Insta360 ONE RS (4K Boost Lens, 1-Inch Wide Angle, 5.7K 360 Lens, 1-Inch 360), iPhone 13 mini and iPhone 17 Pro, edited in DaVinci Resolve Studio 21 on a Mac.
Other cameras: use the same order of work, but look up their own files and colour profile.

Marks: **D** documented by the maker or the manual, **R** reported by users or reviewers, unmarked = judgement. **Nothing here has been tried on real footage from these cameras.** Say so when it matters.
Sources and detail: `research/07-camera-light-framing/insta360-one-rs-files.md`, `iphone-files.md`, `research/08-colour/5-matching-mixed-cameras.md` and `research/10-resolve/card-to-finished-film.md`, on the `research` branch of
https://github.com/achuthvarghese/davinci-resolve-studio-video-editing

Next steps belong to other skills: plan with `video-editing-craft`, work in Resolve with `resolve-edit-automation`, grade with `video-colour-grading`, export with `video-formats-delivery`.

## 1. Rules

1. Never rename, move, trim or convert an original. Studio pairs 360 files by name (R).
2. Copy to two drives and play a few clips before anyone clears a card or phone.
3. **Read each file before advising.** The extension does not show codec, HDR, log or bit depth. Use `ffprobe`, MediaInfo or Clip Attributes.
4. Set the project frame rate before the first import.
5. Convert colour once per clip, and stabilise once per clip.

```
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,pix_fmt,r_frame_rate,avg_frame_rate,color_space,color_transfer,color_primaries -of default=nw=1 FILE
```

## 2. What is this file?

| Clue | Camera | First step |
|---|---|---|
| `.mp4`, 4000x3000 or 6016x2560 (D) | ONE RS 4K Boost Lens | Import. 6K Widescreen (6016x2560) is steadied in Insta360 Studio first (D) |
| `.mp4`, 5312x2988 or 5472x2328 (D) | ONE RS 1-Inch Wide Angle | Import |
| `.mp4` with a name starting `PRO_` (D) | Either ONE RS wide lens | Insta360 Studio or app: set the shape and add stabilisation |
| `.insv` (with a second `.insv` and an `.lrv`) (D) | ONE RS 360 lens | Insta360 Studio. Keep the whole set together |
| `.insp` (D) | Insta360 photo | Export JPG or DNG from Studio |
| `.MOV` HEVC, HLG or `arib-std-b67` tag | iPhone with HDR video on | Import; input Rec.2100 HLG |
| `.MOV` HEVC or H.264, bt709 | iPhone with HDR off | Import |
| `.MOV` ProRes, ProRes RAW or Apple Log | iPhone 17 Pro. The 13 mini has none of these (D) | Import; see section 5 |
| `.HEIC`, `.DNG` | iPhone photo | Resolve 21 reads both (D) |

- A plain 3840x2160 `.mp4` does not tell the two wide lenses apart. The largest photo does: 8000x6000 is the 4K Boost, 5312x3552 the 1-Inch (D).
- Finished 360 size: 5760x2880 is the 5.7K 360 Lens. 6144x3072, or 5888x2944 at 30 fps, is the 1-Inch 360 (D).
- ONE RS codec: Insta360 says H.264, one review says H.265. No official bit depth was found. Read the file; treat it as 8-bit until then.

## 3. Copy without loss

**Insta360:** set the camera to U-Disk mode (D), or use a card reader. Copy all of `DCIM/Camera01`. Resolve's Media page > Clone checks the copies and writes a report (D).

**iPhone**
1. Settings > Photos > Transfer to Mac or PC > **Keep Originals**. "Automatic" can convert HEVC to H.264 (R).
2. If iCloud saves space on the phone, download the originals to the phone first.
3. Cable and Image Capture into a dated folder for that phone (D). Two phones can both make `IMG_1234`, so never mix their folders.
4. AirDrop only with **All Photos Data** on (D). From Mac Photos use Export Unmodified Original (D).
5. Cinematic clips: Share > Export Unmodified Original, save to Files, then AirDrop that file. Other ways can remove the focus data (D).
6. Never edit from a normal chat-app copy.

**Folders:** `01_ORIGINALS/<date>/<camera>/`, `02_FROM_STUDIO/`, `03_SOUND/`, `04_GRAPHICS/`, `05_RESOLVE/`, `06_CACHE/`, `07_EXPORTS/`. Keep three copies, on two kinds of storage, one in another place (D).

## 4. The 360 lens

No native `.insv` support or official Insta360 plug-in for Resolve was found (coverage to 21.1.2, checked 27 December 2026). Third-party `.insv` plug-ins found support only the X5 and X6. Changing the ending to `.mp4` shows two unstitched circles (R).

**The editor chooses the view (most films)**
1. Import the whole set into Insta360 Studio. Turn on FlowState and horizon options **before** keyframes; later changes move the angles (D).
2. If one half has a different colour, use Chromatic Calibration (D). If the seam is poor, recalibrate the stitch (D).
3. Keyframe the view, or use Deep Track, which supports the ONE RS (D).
4. Export flat, ProRes 422, at the original frame rate, with Studio's own colour changes off.

**The viewer turns the picture**
1. In Studio make a **2:1** project and export the full sphere (D).
2. In Resolve choose Project Settings > Master Settings > Immersive workflows > Standard Immersive **before** import (D). Match the timeline to the file.
3. Avoid normal zooms, windows and vignettes across the edges.
4. Export with a VR360 preset. It is not confirmed that this writes the label YouTube needs: make a private upload and test.

**Expect softness.** A 90-degree view from 5.7K is about 1440 pixels across. Plan for 1080p or short inserts. Keep people away from the seam: at least 60 cm for the 360 Lens, 50 cm for the 1-Inch 360 (D).

## 5. Colour input

| File | Input Color Space | Gamma, if asked |
|---|---|---|
| ONE RS Standard or Vivid; iPhone with HDR off | Rec.709 | One choice for all |
| **ONE RS LOG** | **No confirmed setting.** Use Insta360's own LUT for the ONE RS, once | None |
| iPhone HDR | Rec.2100 HLG; inside a CST, Rec.2020 | Rec.2100 HLG |
| Apple Log | Rec.2020 | Apple Log |
| Apple Log 2 | Apple Log 2 (R, menu name), never Rec.2020 | Apple Log |
| ProRes RAW | Choose the output in Camera Raw, then use that row (R) | Same |

- **Do not assign Resolve's "Insta360 I-Log" to ONE RS LOG.** Insta360 marks I-Log as unsupported on the ONE RS Twin Edition (D). Test it first against a Standard shot of the same scene.
- Advise filming the ONE RS in Standard until a test settles its LOG.
- Match to the weakest file. Grade the iPhone 17 Pro only as far as the ONE RS can follow. About half a stop is a sensible limit on 8-bit files.
- In a colour-managed project, a clip that uses a LUT needs **Bypass Color Management** (D).

## 6. Stabilise once

| Clip | Use |
|---|---|
| Normal wide `.mp4` | Nothing: the camera steadied it |
| `PRO_`, 6K Widescreen and all 360 | Insta360 Studio |
| Wide clip with camera stabilisation off, needing control in Resolve | Gyroflow plug-in. Supports the ONE RS wide lenses, not the 1-Inch 360 (D). Needs the untouched original |
| iPhone, or no motion data | Inspector > Stabilization, lightly |

## 7. iPhone modes

- **13 mini:** 4K to 60 fps, 1080p slow motion at 120 or 240, Cinematic at 1080p30 only (D).
- **17 Pro:** 4K to 120 fps on the Main camera, Cinematic to 4K30, Apple Log 2, ProRes (D). ProRes there records HDR or Log, not SDR (D). ProRes RAW needs Final Cut Camera or Blackmagic Camera, not Apple's Camera app (D). Plan for an external drive.
- One minute of 4K30: HEVC over 175 MB, ProRes 422 HQ over 6.6 GB, ProRes RAW over 10 GB (D). Default to HEVC; use HEVC with Apple Log 2 when the light is hard and the clip will be graded.
- **Cinematic clips in Resolve (macOS):** select the clip, Viewer overlays > Cinematic, click a focus point, set F-Stop (D).
- **Spatial sound:** 21.2.1 is reported to fix clips arriving as four mono tracks (R). Mute extra tracks and use the best one.
- **Uneven frame timing:** test lip movement at the end of long talking clips. If it drifts, make a constant-rate ProRes copy and keep the original.

## 8. Frame rate

- 25 fps works on every lens and phone here for normal shots, and suits lamps in a 50 Hz country such as India. Use 30 if most clips are 30 or 60, 24 only for a piece planned that way.
- Slowest clean speed = timeline rate / filmed rate. At 25 fps: 100 fps gives 25%, 120 gives 20.83%, 200 gives 12.5%, 240 gives 10.42%.

## 9. Which camera for which shot

| Camera | Best for | Avoid |
|---|---|---|
| ONE RS wide | Moving, mounted and point-of-view shots | Faces near the edge; heavy grading |
| ONE RS 360 | Tiny planet, "flying camera", unknown direction | Close crops, low light, the only copy of an important shot |
| iPhone 13 mini | Second angle, wide views, simple 4K | Strong grading |
| iPhone 17 Pro | Faces, food, details, far views, difficult light | Filling the phone with ProRes |

## 10. Before the edit starts

- [ ] Every clip readable, and counts match the card
- [ ] 360 and `PRO_` clips exported from Studio
- [ ] Camera, date and profile written in the clip metadata; one bin per camera
- [ ] Input colour set for each camera and checked on one frame each
- [ ] Wrong camera clocks noted
- [ ] A 10-second test cut with one clip from every camera
