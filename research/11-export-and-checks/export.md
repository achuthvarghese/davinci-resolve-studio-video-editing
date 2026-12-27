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
