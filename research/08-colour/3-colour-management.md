# Colour management

CST, camera settings, Mac viewing, HDR and SDR.

## In plain words

*From `colour/3-colour-management.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour3-colour-managementmd)*

- Every camera stores colour in its own "language". One file's number for red is not the same red as another's.
- **Colour management** translates each camera's language into one shared working language, then into the language of the final screen.
- A colour language has two halves. **Colour space (gamut)** is which colours it can describe. **Gamma (transfer function)** is how its numbers turn into brightness. Both must be right.
- **SDR (Rec.709)** is normal video. **HDR (HLG, PQ)** holds much brighter highlights. **Log** is a flat, grey-looking recording that keeps detail for grading.
- **Tone mapping** squeezes brightness to fit a smaller screen range. **Gamut mapping** squeezes colour to fit.
- **CST (Color Space Transform)** is one effect that does one translation, on one node. Colour management does the same maths for the whole project (D).

## Which method

*From `colour/3-colour-management.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour3-colour-managementmd)*

| Situation | Use |
|---|---|
| Mixed phone, drone and camera clips | Colour management, Custom (below) |
| Quick job, files correctly tagged | Colour management, Automatic, SDR |
| One camera, or full control in nodes | Plain DaVinci YRGB with CST nodes |
| SDR clips and many graphics (Shorts) | Plain DaVinci YRGB, Rec.709 (Scene) |
| Film or VFX exchange with a facility | ACES |

These choices are J. Never convert twice: no CST or conversion LUT on a clip that colour management already converts.

### Custom settings (Project Settings > Color Management)
1. Color science **DaVinci YRGB Color Managed**; untick **Automatic Color Management**; preset **Custom**.
2. Timeline: **DaVinci WG / DaVinci Intermediate**.
3. Timeline Working Luminance: **SDR 100** for an SDR-only job (D).
4. Input DRT and Output DRT: **DaVinci**. It rolls off highlights and shadows smoothly and suits mixed cameras (D).
5. Output: **Rec.709 (Scene)** for web work on a Mac.
6. Check **Input Color Space** on every clip in the Media Pool (right-click). Automatic choice depends on the file's tags.

The source-to-timeline step does not clip. The timeline-to-output step does, unless mapping is on (D). A LUT or Soft Clip inside the grade can also clip (D).

### CST method
1. First node: CST from the camera to **DaVinci Wide Gamut / DaVinci Intermediate**, tone and gamut mapping None.
2. Grade on the nodes between.
3. Last node: CST from DaVinci Wide Gamut / Intermediate to **Rec.709**, tone mapping **DaVinci**, gamut mapping **Saturation Compression** (called Saturation Mapping in the older manual).
4. Give each CST its own node. Effects run before the wheels and curves inside a node (D), so a CST sharing a node with adjustments happens first.
5. For very bright scenes such as noon snow, raise **Adaptation** above its usual 0 to 10 (D).

## Input settings by source

*From `colour/3-colour-management.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour3-colour-managementmd)*

| Source | Colour space / gamma | Sure? |
|---|---|---|
| iPhone HDR (Dolby Vision, HLG) | Rec.2020 / Rec.2100 HLG | High |
| iPhone SDR, most Android SDR | Rec.709 (Scene); keep the choice consistent | Medium |
| Apple Log | Rec.2020 / Apple Log | High |
| Apple Log 2 | "Apple Log 2" / Apple Log. "Apple Wide Gamut" is the name of the colour range, not another entry. Three sources agree, one does not: see [iPhone files](../07-camera-light-framing/iphone-files.md) | Medium: user-reported, not seen on screen |
| Insta360 ONE RS LOG | No confirmed setting. See [mixed cameras](5-matching-mixed-cameras.md) | - |
| Samsung Log | Samsung Log (Resolve 20 or later) | High |
| Other Android HDR | Read the file's tags: could be PQ or HLG | High |
| DJI D-Log | DJI D-Gamut / D-Log | High |
| DJI D-Log2 | DJI D-Gamut2 / D-Log2 (21.1 or later) | High |
| DJI D-Log M | No entry. Use DJI's own D-Log M LUT. It is not D-Log | High |
| Screen recording, PNG | sRGB, or its actual tag | Medium |
| Transparent overlay (ProRes 4444) | The space it was rendered in. Match the alpha setting or edges show a fringe | Medium |

## Keeping titles and brand colours exact

*From `colour/3-colour-management.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour3-colour-managementmd)*

- In colour management, Fusion titles sit before the output conversion, so pure white can turn grey (P).
- Custom colour management has a setting to disable tone mapping for Fusion conversions. It exists in 21.1.1. Users say it does not fix every case.
- **Graphics White Level** sets one maximum brightness for titles and generators (D).
- Order matters: a **Timeline** grade runs after titles are laid over the video, so it changes the titles too. **Group Post-Clip** and **Clip** grades do not. Subtitles come after the Timeline grade (D, Resolve 18 chart).
- Test: put white and one brand colour on screen, export, and sample the pixels.
- Most exact: finish the video, then add graphics to the finished SDR file.

## Why exports look washed out on a Mac

*From `colour/3-colour-management.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour3-colour-managementmd)*

- Apple shows normal HD video with a gamma near 1.96, for bright rooms. TV standard is 2.4, for dim rooms. The same file therefore looks lighter in QuickTime. This is deliberate, not a broken file (D).
- Files carry three tags: colour, gamma, matrix. **1-1-1** is standard HD.
- For web video: output **Rec.709 (Scene)**, turn on the Mac viewer options in Preferences > System > General, leave the export tags on "Same as Project", and confirm 1-1-1.
- Do not add a correction LUT to make one player match. For TV work, use Gamma 2.4 on a calibrated screen. Experts disagree on Rec.709-A; it is a Resolve compatibility option, not a standard.
- On an XDR display, check with the **HDTV Video (BT.709-BT.1886)** reference mode.

## SDR or HDR for upload

*From `colour/3-colour-management.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour3-colour-managementmd)*

**Default: SDR.** You control how highlights are squeezed, captions stay predictable, and it looks alike on more devices (J).

- YouTube accepts HDR in 10-bit or more, Rec.2020, PQ or HLG, correctly tagged, and makes its own SDR version (D). Its HDR page does not mention Shorts.
- Instagram accepts HDR from phones and makes both versions (D). Uploading an HDR master from a computer is not described there, so test first.
- If HDR is wanted: HLG, 10-bit HEVC, white text at about 203 nits, and check the platform's SDR version.

## HDR kinds, and which one to use

*Added 27 December 2026. [Sources](../13-evidence/sources-and-labels.md#hdr-surround-and-3d-27-december-2026). What each app shows after upload is in [platform rules](../11-export-and-checks/platform-rules.md#hdr-surround-and-3d-what-survives-upload).*

| Name | Plain meaning | For this project |
|---|---|---|
| HLG | HDR that older screens can partly understand. Values are relative to the screen | The base of iPhone HDR. **Use this** |
| Dolby Vision 8.4 | HLG plus notes for every frame that tell the screen how to show it (D) | What the iPhone 13 mini and 17 Pro record (D), up to 4K 60 and 4K 120. **Use for Instagram on iPhone** |
| HDR10 (also: PQ, ST 2084) | Exact brightness values, one note for the whole video | TV and YouTube jobs |
| HDR10+ | HDR10 with notes for each scene; Dolby Vision's rival | Skip. Apple lists it for the 17 Pro but not the 13 mini (D) |
| Dolby Vision 5, 8.1 | Versions for TV streaming and for HDR10 screens | Not needed |

Dolby Vision is therefore not an extra to add to iPhone clips. They already have it; the job is **not to lose it**.

### HLG levels (ITU-R BT.2408-9)

| Thing | Nits | HLG | PQ |
|---|---|---|---|
| Grey card | 26 | 38% | 38% |
| White paper, titles, graphics | 203 | 75% | 58% |
| Light skin | 65-110 | 55-65% | 45-55% |
| Medium skin | 40-85 | 45-60% | 40-50% |
| Dark skin | 10-40 | 25-45% | 30-40% |

Skin rows are indicative ranges in the report, not targets. Above 75% is for sun, lamps and glints (J). A normal white converted with FFmpeg `npl=203` landed on 74.8% HLG (T).

### HDR master in Resolve, from iPhone clips (D; the export itself is tested, the look is not)

1. Duplicate the finished timeline. Never change the colour science of a graded project without a copy.
2. DaVinci YRGB Color Managed, output **Rec.2100 HLG**. Check each clip's Input Color Space.
3. Grade on an HDR screen. Dolby's guide uses an external HDR monitor through Blackmagic hardware; for a personal Reel, exporting ten seconds and watching on the iPhone is a workable check (J).
4. Deliver: QuickTime, H.265, encoding profile **Main 10**, Advanced > **Dolby Vision Profile 8.4**. The frame notes are made during export; a separate analysis or trim is not used for 8.4.
5. No such option: export plain HLG with the same settings.

**Licence, settled for 21.2.2:** Dolby's general FAQ lists "Export a Dolby Vision Profile 8.4 file" under what needs no licence, and says only the trim controls need its $1,000 licence. Dolby's Resolve page lists the licence as needed for encoding. The test below worked with no licence added, so buy nothing.

**Tried in 21.2.2, 27 December 2026:** a 2 second HLG, 10-bit H.265 export from a generated clip finished with the right HDR labels (T). The picture was not judged. A second export, with Profile 8.4 chosen by hand, was labelled 8.4, carried Dolby Vision data on all 60 frames and opened without errors (T). Scripts cannot choose the profile. Resolve's program files also list 5.0 and 8.1. Phone playback is not tested. Setup that worked: Dolby Vision controls and HDR mastering on (scriptable), output Rec.2100 HLG, QuickTime, H.265 Main 10; then the profile by hand in Deliver > Video > Advanced Settings. The file reads profile 8, compatibility id 4, level 4, with 60 RPU units (the frame notes) for 60 frames. The plain HLG export has none. Whether both project settings are required was not tested.

**Ambient-light label:** Apple says an 8.4 file must carry one (`amve`), and that losing it makes the picture too bright on its devices. Whether Resolve writes it is not known.
**21.2.1** fixed HDR10 brightness information in H.265 renders.

### When HDR is not worth it
- Generated or SDR clips, such as the sunset test video: there is no extra highlight detail to show.
- A mix of mostly SDR and a few HDR clips.
- "Professional look": exposure, matched shots, steady movement and clean sound matter more than the HDR label (J).

## FFmpeg: HDR to SDR

*From `colour/3-colour-management.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour3-colour-managementmd)*

Tested on a photo turned into HLG: this conversion came back close to the original, slightly less bright (white 74% against 85%). Only changing the tags lost about half the colour. Not tried on real phone footage.

```
ffmpeg -i in.mov -vf "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=709,tonemap=mobius:desat=0,zscale=t=709:m=709:r=limited:d=error_diffusion,format=yuv420p" -c:v libx264 -crf 16 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -movflags +faststart out.mp4
```

- `npl` works like exposure. Start at 203 with `mobius`, or 100 with `hable`.
- Changing only the tags does not convert anything. That is the usual cause of grey, flat HDR clips.
- Check tags: `ffprobe -v error -select_streams v:0 -show_entries stream=pix_fmt,color_range,color_space,color_transfer,color_primaries -of default=nw=1 file`
- An iPhone HDR file shows `arib-std-b67` and `bt2020`.
- A LUT does not know what it is given. Feed it exactly the format it was made for.

## Viewing at home

*From `colour/3-colour-management.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour3-colour-managementmd)*

- Standard reference: 100 nits white, D65 white point, dim room, soft neutral light behind the screen (D).
- Turn off True Tone, Night Shift and automatic brightness. Keep brightness fixed. Trust the scopes and check on two phones.

## Common mistakes

*From `colour/3-colour-management.md`. [Sources and marks](../13-evidence/sources-and-labels.md#colour3-colour-managementmd)*

- "HLG is log." It is an HDR format.
- "Apple Log and Apple Log 2 are the same", "D-Log M is D-Log". They are not.
- "Changing the tag changes the picture data." It only changes how it is read.
- "Upload HDR to get better SDR." I found no official support for this.
