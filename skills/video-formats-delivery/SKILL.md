---
name: "video-formats-delivery"
description: "Choose resolution, frame rate, codec, bitrate, HDR or SDR and export settings. Use when setting up a project, exporting for YouTube, Shorts, Reels or an archive, or fixing quality or file size."
---

# Video formats, quality and delivery

## 1. The words

- **Resolution**: number of pixels. 1080p = 1920 x 1080. 4K UHD = 3840 x 2160.
- **Aspect ratio**: frame shape. 16:9 wide, 9:16 vertical, 1:1 square, 4:5 portrait.
- **Frame rate**: pictures per second.
- **Container**: the box, such as MP4 or MOV. It does **not** tell you the quality.
- **Codec**: how the picture is compressed, such as H.264, HEVC, ProRes or AV1.
- **Bitrate**: data per second. File size in MB is about Mbps x seconds / 8.
- **Bit depth**: colour steps. 8-bit is normal; 10-bit grades more smoothly and is needed for HDR.
- **Chroma subsampling**: colour detail. 4:2:0 normal, 4:2:2 better for editing, 4:4:4 full.

Quality depends on all of these plus focus and light. A sharp 1080p clip beats a blurry 4K one.
Exporting 1080p as 4K does not create real detail.

## 2. Codecs

| Codec | Good for | Weak at |
|---|---|---|
| H.264 | Final upload, plays nearly everywhere | Larger than HEVC for similar quality |
| HEVC / H.265 | Phone recording, HDR, smaller 4K | Older devices; can play back slowly while editing |
| AV1 | Small web files | Slow to make; less device support |
| ProRes 422 | Smooth editing, masters | Very large |
| ProRes 422 Proxy | Temporary editing copies | Not a final file |
| ProRes 4444 | Graphics with transparency | Even larger |

Compression is **lossy** when it throws detail away (H.264, HEVC). **Inter-frame** codecs store changes between pictures:
small files, harder editing. **Intra-frame** codecs such as ProRes store every picture: big files, easy editing.

ProRes target rates at 1080p 29.97 (Apple): Proxy 45, LT 102, 422 147, HQ 220 Mbps. One minute of ProRes 422 is
about 1.1 GB. 4K is roughly four times more.

Each lossy export loses a little. Always export from the original project, never from an earlier export.
Converting a phone clip to ProRes makes it easier to edit, not better looking.

## 3. Choose project settings

1. **Where will it be watched?** That sets the shape.
2. **What is most of the footage?** That sets the frame rate.
3. **Is the source really 4K?** If not, or if clips will be cropped a lot, choose 1080p.

| Situation | Timeline |
|---|---|
| YouTube, TV, computer | 3840 x 2160 or 1920 x 1080 |
| Reels, Shorts, TikTok | 1080 x 1920 |
| Both | Edit wide first, then make a separate vertical timeline |

Frame rate: use the rate most clips were recorded at. iPhone is usually 30 or 60; choose 24 only if you filmed at 24. Set it
**before importing media**, because Resolve can lock it afterwards. Record 60 fps or more for slow motion: 60 on a 30 timeline gives smooth half speed.
Phone video often has a slightly **variable** frame rate. If sound drifts, make a constant-rate copy and keep the original.

**HDR or SDR**: choose SDR (Rec.709) unless the person wants HDR, the clips are really HDR, and there is an HDR screen to check on.
An iPhone counts for the final check. SDR looks predictable everywhere. HDR is a second, separate master: see section 8.
Turning SDR or generated clips into HDR adds no detail. HDR alone does not make a video look professional; exposure, matching and sound do more.

## 4. Getting originals from iCloud

For copying straight from an iPhone or an Insta360 card, use `camera-footage-prep`.

- **Mac Photos**: File > Export > **Export Unmodified Originals**. Gives the camera files, without edits made in Photos.
- To keep a Photos edit, export that item the normal way as well.
- **iCloud.com**: choose the Unmodified Originals download. Up to 1,000 items at a time.
- Do not use copies sent by WhatsApp or similar; they are recompressed.
- Live Photos export as a picture plus a short MOV. Keep an untouched backup of the export folder.

## 5. Export settings

**YouTube, SDR**: MP4, H.264 High profile, AAC stereo 384 kbps, Rec.709, same frame rate as the timeline.
Video bitrate in Mbps from YouTube Help:

| Size | SDR 24–30 fps | SDR 48–60 fps | HDR 24–30 | HDR 48–60 |
|---|---|---|---|---|
| 1080p | 8 | 12 | 10 | 15 |
| 1440p | 16 | 24 | 20 | 30 |
| 2160p (4K) | 35–45 | 53–68 | 44–56 | 66–85 |

Going somewhat higher is fine. YouTube compresses every upload again.

**YouTube Shorts**: square or vertical, up to 3 minutes. Use 1080 x 1920.

**Instagram Reels**: 1080 x 1920, MP4 H.264, 30 fps or more, AAC stereo. Reported Help Center limits: ratio 1.91:1 to 9:16,
minimum 720 px and 30 fps, up to 20 minutes; over 3 minutes is reported not to be recommended to new viewers. These came from sites
quoting Instagram, so **check Instagram Help again before relying on them**.

**TikTok**: Resolve has a TikTok preset. Tick **Use Vertical Resolution**. Check TikTok's current limits.

**Family sharing**: 1080p H.264 at 10–16 Mbps. **Archive master**: ProRes 422 HQ, or HEVC 10-bit if space matters.

In Resolve: Deliver page, choose format, set **Restrict to** the bitrate, confirm resolution and frame rate, turn
**Use Proxy Media off**, add to the queue, read the job back, render.

## 6. Check the exported file

- [ ] Play from start to end in QuickTime, and on a phone
- [ ] Correct size, shape, frame rate and length
- [ ] Sound in sync at the **end**, not just the start
- [ ] Colours close to Resolve. Small differences between players are normal
- [ ] No blocks in water, leaves or dark skies. If there are, raise the bitrate
- [ ] Titles clear of app buttons

## 7. Fixing problems

| Problem | Likely cause | Do this |
|---|---|---|
| Soft | Low-resolution source, too much crop, proxies in render | Check source size, turn proxies off |
| Blocky | Bitrate too low | Raise it |
| Washed out or too bright | HDR read as SDR, or converted twice | Fix colour management, convert once |
| Stutter | Frame rates mixed, too few frames for slow motion | Match timeline, use less slowdown |
| Sound drifts | Variable frame rate | Use a constant-rate copy |
| Slow editing | HEVC 4K | Proxies |
| Huge file | ProRes or high bitrate | H.264 or HEVC for sharing |

## 8. HDR, surround and 3D: what to make

Read what a file really holds first: `video-toolkit/hdr_check.py clip.mov` in this repository.

| Format | Instagram Reels | YouTube | Do it? |
|---|---|---|---|
| **HLG / Dolby Vision 8.4** (what an iPhone records) | Dolby Vision plays in the iPhone app; other phones get HDR or SDR | HDR as HLG. Its help page does not mention Dolby Vision or Shorts | **Yes**, for real iPhone HDR clips |
| HDR10 (PQ) | One user report says PQ was refused and HLG accepted | Yes, with mastering information | Only for TV or YouTube jobs |
| HDR10+ | Nothing found | Optional extra | No |
| Stereo 3D, spatial video | Nothing found | Accepted. Only headsets show depth; others see flat 2D | Only for a headset project |
| Dolby Atmos | No upload support found | Not supported; it becomes stereo or 5.1 | No, unless a client asks |
| 5.1 | Nothing found | Yes, heard on TVs and consoles | Rarely |
| **Stereo mixed to feel 3D** | Yes | Yes | **Yes**, best on headphones |

**Resolve, Dolby Vision 8.4 for iPhone and Instagram** (export tested in 21.2.2 on a generated clip; look and phone playback not yet tested):
1. Duplicate the timeline. Color Managed, output **Rec.2100 HLG**, clips' Input Color Space Rec.2100 HLG.
   In the project settings turn on Dolby Vision and HDR mastering, as in the export that worked. A script can do this.
2. Grade. Plain white titles near 75% HLG (203 nits), not full white. Keep brighter values for sun, lamps and glints.
3. Deliver: QuickTime, H.265, **Main 10**, Advanced > **Dolby Vision Profile 8.4**. This profile needs no separate analysis or trims.
4. Scripts cannot choose the profile, so a person sets it by hand. It worked with no Dolby licence added. If the option is missing, buy nothing: export plain HLG.
5. Run the checker, watch on the iPhone, then upload from the Instagram **iPhone app**. Look at the published post on an HDR and an SDR phone.

For YouTube: HLG, 10-bit, Rec.2020, at the HDR bitrates above. It makes the SDR version itself, so check both after processing.

**Sound that feels 3D:** `video-toolkit/space_audio.py` puts effects and ambience around the listener in normal stereo. Speech stays in the centre.
Phone speakers lose most of it, so nothing important may depend on it.

Platform limits change. Look them up again if this page is more than about three months old.

## Sources
YouTube Help 1722171 (encoding), 7126552 (HDR), 15424877 (three-minute Shorts); Apple Support 102207 (ProRes) and 111762 (iCloud);
DaVinci Resolve 20.3 manual. Reels limits second-hand, as noted. Checked 23 December 2026.
Section 8, checked 27 December 2026: YouTube Help 7126552, 1722171, 7278886, 11904456; Dolby Professional Support (Instagram FAQ, Dolby Vision FAQ, Profile 8.4 in Resolve);
Meta Engineering 17 November 2025; Apple TN3145; ITU-R BT.2408-9. Details are in the research branch.