# Export

The Deliver page, presets and common mistakes.

## Deliver page: making the final file

*From `editing-craft/guide-resolve-2-sound-deliver-studio-tools.md`, section 5. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-2-sound-deliver-studio-toolsmd)*

**Rendering** means calculating the finished video and writing it as a file.

### 5.1 The fast way

**File > Quick Export** works from any page. Choose a preset, press Export, name the file. If In and Out points (start/end marks) exist, only that part is exported. Quick Export can also upload, but keep uploading a separate, deliberate step.

### 5.2 The full way

1. Finish, then play the timeline once.
2. Open **Deliver** (rocket icon).
3. Pick a preset at the top, or **Custom Export**.
4. Set the file name and location.
5. Choose **Single Clip**.
6. Check Video, Audio and File (below).
7. Set the range above the timeline to **Entire Timeline**.
8. **Add to Render Queue**. The queue is a list of waiting jobs.
9. **Render All** (or the selected jobs).
10. Check the file (5.5).

**Single clip or individual clips?** *Single* = the whole edit as one file: use this for finished videos. *Individual* = each shot as its own file, for passing to another person or program.

### 5.3 Useful presets and settings

| Preset | What it makes |
|---|---|
| YouTube, Vimeo, TikTok | MP4 at chosen sizes, with optional upload. *Normalize Audio* adjusts loudness |
| H.264 Master | Plays almost everywhere; larger file for the same quality |
| H.265 Master | Smaller file, supports 10-bit; slower on old devices |
| ProRes | Very large, high quality; for archive or further editing |

| Setting | Beginner choice |
|---|---|
| Format / Codec | *Format* is the container (MP4, QuickTime); *codec* is how the picture is compressed. MP4 + H.264 for sharing |
| Resolution, frame rate | Same as the timeline |
| Quality | Automatic Best, or restrict the bit rate (data per second) to a known target |
| Encoder | Hardware/native encoding is faster on Mac |
| Data Levels | **Auto**. Wrong levels give grey or crushed blacks |
| Color Space / Gamma Tag | Same as Project. These are labels read by players |
| Use Proxy Media, Optimized Media, Render Cached Images | **Off** for the best final file |
| Force sizing / debayer to highest quality | On for the final export |
| Audio | AAC for sharing, Linear PCM for a master; output **Bus 1** |
| Subtitles | *Burn in* makes them permanent; *separate file* makes an SRT for upload |

*Normalize to Standard* only shifts the level. *Optimize to Standard* also controls peaks. Do not normalise again here if you already mixed to target.

**Save your own preset:** Custom Export > set everything > three-dot menu > **Save as New Preset** > tick *Add to quick export*. It works only for Single Clip.

### 5.4 More about the queue

- Changing settings after adding a job does not change that job. Remove it and add it again, or edit it with the pencil.
- A warning appears if the timeline has missing media. Cancel and fix it.
- 21 can render in the background: Preferences > System > **Background Tasks**. It is off at first. R2111 lists 32 GB memory for this.

### 5.5 Check the finished file

1. Open it in QuickTime Player, not in Resolve.
2. Is the length right? Is the last second there?
3. Watch the start, the end and every effect.
4. Listen with headphones, then a phone.
5. In QuickTime press **Command-I**: confirm size and frame rate.
6. Drag the file back into Resolve above the timeline; compare a few places.
7. Watch on the kind of phone your viewers use.
8. Only then upload. Keep the project until the published copy is checked.

### 5.6 Common mistakes

| Result | Likely reason |
|---|---|
| Only part exported | Old In/Out points; press Option-X and set Entire Timeline |
| No sound | Export Audio off, track muted, or wrong bus |
| Blurry picture | Proxies used, bit rate too low, or small clips enlarged |
| Black bars | Timeline shape does not match the platform |
| Single Clip is greyed out | A clip filter is active; set it to All Clips |

Sources: MAN `delivery/`; `resolve-21/general-improvements/`; R2111. Preset advice and the checklist are (J).

---

## Settings for YouTube, Reels, Shorts, 360 and an archive

*From `cinematic-terms/colour_effects_delivery.md`. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termscolour_effects_deliverymd)*

**In short.** For this mix, deliver SDR Rec.709 H.264 or H.265 at the timeline's frame rate, plus one ProRes master and separate SRT files. Make HDR only as a deliberate second version.

**What the sources say**

- YouTube SDR: MP4, H.264 High Profile, progressive, 4:2:0, BT.709, AAC-LC at 48 kHz, same frame rate as filmed. 4K at 24 to 30 fps: 35 to 45 Mbps; at 48 to 60 fps: 53 to 68. 1080p: 8 or 12. (D) — [YouTube encoding settings](https://support.google.com/youtube/answer/1722171?hl=en)
- YouTube HDR: 4K 44 to 56 Mbps, or 66 to 85 at high frame rates. (D) — [YouTube encoding settings](https://support.google.com/youtube/answer/1722171?hl=en)
- YouTube HDR files need 10- or 12-bit, Rec.2020, and PQ or HLG, correctly tagged. HEVC, AV1 and VP9 Profile 2 are recommended. PQ should also carry mastering data. The page does not mention Dolby Vision or Shorts. YouTube makes the SDR version itself. (D) — [YouTube HDR](https://support.google.com/youtube/answer/7126552?hl=en)
- YouTube 360: stitch first, add 360 information with Google's spatial-media tool or an app that supports it, then check on a computer. Processing the 360 view can take up to an hour. (D) — [YouTube 360](https://support.google.com/youtube/answer/6178631?hl=en)
- Resolve 21 added VR180 and VR360 deliver presets for Meta Quest and YouTube. (D) — Changelog 21. The preset adds VR information to the **file name**. (D) — [21 guide, immersive](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/resolve-21/color-and-keyframing/resolve-fx-and-immersive.md)
- A 360 timeline is set at Project Settings > Master Settings > Immersive workflows > **Standard Immersive**, before import, at 2:1. Then set Projection Format in Clip Attributes. (D) — same source
- Captions: Deliver > Video > Subtitle Settings. As a separate file (SRT, WebVTT, IMSC1, DFXP), burned in, or embedded. (D) — [manual, subtitles](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/delivery/rendering-media/dcp-and-imf-composition-settings-and-subtitle-controls.md)
- Data Levels: leave on Auto. Color Space Tag and Gamma Tag: Same as Project. (D) — [manual, Advanced](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/blob/main/references/delivery/rendering-media/advanced-controls-overview.md)
- On this Mac, H.264, H.265, ProRes 422 HQ and 4444, DNxHR, PNG and GIF exported. **AV1 was not in the MP4, MOV or MKV lists.** Burnt-in subtitles came out far too large in vertical. A sound-only job was followed by a crash, once. (T)
- Dolby Vision and HDR10+ workflows need Studio. (D) — [Studio 21 Features list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf)

**Settings to start with**

| Version | Format | Colour | Bit rate | Mark |
|---|---|---|---|---|
| YouTube 4K | MP4, H.264 or H.265, 3840x2160 | Rec.709, 8-bit 4:2:0; 10-bit is fine in H.265 | 45 Mbps, or 68 at 50/60 fps | D for rates |
| YouTube 1080p | MP4, H.264 | Rec.709 | 12 to 20 Mbps, above YouTube's minimum advice | J |
| Shorts and Reels | MP4, H.264, 1080x1920, usually 30 fps | Rec.709 SDR | 12 to 20 Mbps, AAC 48 kHz | J; not confirmed on Instagram's page |
| 360 | MP4, H.265, 5760x2880 from a 5.7K source, or the source size | Rec.709 | 80 to 100 Mbps | J |
| HDR | MP4 or MOV, H.265 10-bit | Rec.2100 HLG | 44 to 56 Mbps at 4K | D for rates |
| Archive master | MOV, ProRes 422 HQ; 4444 only if you need transparency | Same as finished grade | Set by codec | C |
| Clean master | Same, without titles and captions | Same | Same | C |

**Archive set (J):** original files untouched, project archive (.dra) or project export (.drp), ProRes master, clean master, SRT files, LUTs and DCTLs used, fonts list, and a note of Resolve's version and colour settings.

**Advice and working**

- A reframed 360 shot is a **normal** video. Do not add 360 metadata to it.
- Mixed 8-bit SDR and HDR phone clips favour an SDR master. Turning ONE RS clips into HDR stretches noise.
- Do not trust the file name as 360 proof on YouTube. Upload privately and drag the picture. If it does not turn, use Google's tool.

**Not known**

- Instagram's official Reels page was found but could not be opened: [Instagram, Reels Resolution and Size](https://help.instagram.com/1038071743007909). So Reels numbers are judgement. The existing notes cover length and originality rules.
- Whether Resolve's VR preset writes the metadata YouTube needs was not confirmed.
- No current official YouTube bit-rate advice special to Shorts was found.
