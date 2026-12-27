# Which Resolve features we have tested

DaVinci Resolve Studio 21.1.1 and then 21.2.2 on a Mac, 27 and 28 December 2026. Generated clips only, no real camera footage. Driven by script through the Claude connection,
except the trims, which used Resolve's own Trim menu. Picture results were checked on stills or on the finished file unless the row says otherwise.

**States:** *Worked*, *Partly*, *Failed*, *By hand* (no script route found, so a person must do it), *Needs footage*, *Needs a download* (or may need one: not tried), *Not tried*.

## Retested after updating to 21.2.2

28 December 2026. Both test projects opened, and all 18 timelines had the same lengths and clip counts as before. These rows replace the 21.1.1 results further down where they differ.

| Feature | State | Note |
|---|---|---|
| Trim a placed clip | Worked | `SetStart`, `SetEnd` |
| Move clips, close gaps | Worked | `SetPosition`, `MoveItems`, `DeleteGaps`. Moving a clip onto another **overwrites** what it lands on |
| Copy attributes between clips | Worked | `CopyAttributes`, tried with zoom |
| Read a CDL, label a node | Worked | `GetCDL`, `SetNodeLabel` |
| Add, switch off and remove a picture effect | Worked | `AddEffect("ofx", id)`; ids come from `Resolve.GetEffectsList("video")` |
| Add Fairlight EQ, Vocal Channel, De-Esser, Reverb to a clip | Partly | The exported sound changed. No call was found to change their settings, so those are by hand |
| Cut silence out of a voice clip | Worked | `RippleDeleteSilence` |
| English transcription, captions from speech, audio classification | Worked | No download needed. Captions landed under the right words. Tried on one line of clean speech |
| Relight, Motion Trails, Smear, Deflicker | Worked | A frame now exports. Only Relight clearly changed the test clip |
| UltraSharpen, CineFocus | Partly | Ran without a download. Quality not judged |
| Sound-only WAV export | Worked | 48 seconds, 24-bit, using the Audio Only preset. Resolve stayed open |
| FCPXML import | Worked | Import the `Info.fcpxml` inside the exported folder |
| Export a frame by number | Worked | `Timeline.ExportFrame`, no need to move the playhead |

**After an update:** the old Claude connection kept saying it was version 21.1.1 and that Resolve had opened when it had not. Restart Claude so that the new connection program is used.

## Third round: tools that were still untried

28 December 2026, 21.2.2, generated clips, no downloads.

| Feature | State | Note |
|---|---|---|
| Motion Deblur | Worked | `MediaPoolItem.RemoveMotionBlur`. A blurred pan became clearly sharper, with slightly wobbly edges. It makes a new file in Resolve's project folder. 45 HD frames took between 1 and 2 minutes, and Resolve did not answer meanwhile |
| Blemish Removal | Partly | Runs. It faded one of five drawn spots at its default setting. Needs a real face, and its settings are by hand |
| Multicam SmartSwitch | Partly | Ran for up to 17 seconds, chose the wide angle and made no cuts. The people were drawings, so it needs real faces |
| Slip, slide, ripple trim, blade | Worked | From the Trim and Timeline menus. Read back, exact to the frame |
| Photo page: album, square crop, black and white look, zoom, flip, rating, auto colour, copy a grade | Worked | All by script (`CreatePhotoAlbumFromPhotos`, `SetProperties`) |
| Photo export: JPEG, HEIC, TIFF | Worked | `RenderPhotosWithQuickExport` |
| IntelliScript, Music Remixer | By hand | No script call or menu item found |
| Cut page's own buttons (Smart Insert, Close Up, Source Overwrite, Sync Bin) | By hand | Not in the menus or the script calls |
| Fusion recipes 1, 2, 3, 4, 5, 7 and 8 | Worked | Corrections are in each recipe. Parts not tried are named there |
| Fusion recipe 6 (tracking) | By hand | A script could not start the tracker |
| Fusion transitions by script | Worked | `AddTransition` with category `fusion`; the nodes inside can then be edited |
| Red silhouette over footage; one walk in five styles | Worked | Graphics made in Python, joined and exported in Resolve at 24 fps |

## Media, Cut, Edit

| Feature | State | Note |
|---|---|---|
| Import, bins, metadata, flags, clip colours, markers, in and out points | Worked | Read back. Marker colour "Orange" is refused |
| Replace a clip with a new file, link and unlink a proxy | Worked | Read back |
| Sound sync by waveform | Worked | Found a 2 second offset exactly |
| Multicam clip | Partly | Created and placed. Angle switching not tried |
| Roll trim | Worked | Trim menu: Select Nearest Edit To > Roll, move the playhead, Extend Edit |
| Ripple, slip, slide, blade | Worked | See the third round |
| Transitions: Cross, Additive and Dip To Color Dissolve, Smooth Cut, Push, Slide | Worked | Center Wipe was placed, but its still was inconclusive |
| Size, position, rotation, crop, flip, opacity, blend mode, lens correction, 3D tilt | Worked | Multiply was tried over an empty track only |
| Constant speed, reverse, freeze | Worked | |
| Optical Flow, Speed Warp | Partly | Settings accepted and a frame rendered. Quality not judged |
| Speed ramps | By hand | |
| Dynamic Zoom | Partly | Switched on by script. The start and end boxes are by hand |
| Compound clip, Fusion clip, nested timelines, takes | Worked | |
| Titles: Text, Scroll, Text+, MultiText, a lower third. Generators | Worked | |
| Subtitles from an SRT | Partly | See traps below. Size and style are by hand |
| Scene cut detection | Partly | Found 5 of 7 hard cuts, no false ones. Missed two cuts between similar pictures |
| Stabilise | Partly | Ran. The test clip had no shake, so nothing to judge |
| Smart Reframe | Worked | Only after setting Scaling to Fill; before that it reported success and changed nothing |
| Super Scale | Partly | Setting accepted, picture not judged |
| Cut page tools | By hand | Only opened. The Photo page is in the third round |
| Exchange files: EDL, FCPXML, FCP 7 XML, OTIO, AAF, DRT, CSV | Partly | All exported. OTIO imported back; the FCPXML import did not finish |

## Fusion

| Feature | State | Note |
|---|---|---|
| Node graphs, masks, expressions, Text+, glow, picture matte | Worked | |
| 3D text with camera and light, Ultra Keyer, Fast Noise, Color Corrector | Worked | Keyer tried on a clean generated green only |
| Particles | Failed | Nodes built, nothing visible. Settings probably wrong |
| Tracker, Planar Tracker | Not tried | Nodes can be added. Tracking needs real movement to judge |
| Resolve FX inside Fusion, by script | Worked | `AddTool("ofx.com.blackmagicdesign.resolvefx.<Name>")`. 75 tried: 58 changed the picture, 12 showed no change, 5 failed (next rows) |
| Relight, Motion Trails, Smear, Deflicker | Failed | No still could be exported while they were on |
| Timelapse Deflicker | Failed | Gave a black picture |
| Drop Shadow, Stop Motion, Warper, Video Collage, Burn Away, Motion Blur and six more | Not judged | No visible change at the settings tried |
| Depth Map | Worked | Sensible near and far on a sea view. Allow a few seconds |

## Color

| Feature | State | Note |
|---|---|---|
| Correcting with CDL, versions, copying a grade, groups with a shared look, LUT | Worked | Fixed one flat green clip and one dark clip |
| Gallery stills, node on and off, node cache, LUT export | Worked | LUT export returned False on the Edit page and worked on Color |
| Wheels, curves, qualifiers, windows, Color Warper, HDR wheels, scopes | By hand | |
| Magic Mask | By hand | A person must click the subject first. Needs footage of people |
| Object Removal, face tools, noise reduction quality | Needs footage | |

## Fairlight

| Feature | State | Note |
|---|---|---|
| Even out voice clips, clip volume, fades | Worked | A clip 8 dB too quiet was raised to match |
| Pan, pitch, voice isolation, dialogue leveler | Partly | Settings read back, not listened to |
| Equaliser, compressor, de-esser, gate, limiter, ducking, automation, reverb | By hand | No script calls. No Fairlight presets were installed |
| The mix itself | Failed | The viewer found the sound off-putting, or like AI. The stand-in Mac voice was used. To be redone |

## Deliver

| Feature | State | Note |
|---|---|---|
| H.264, H.265, ProRes 422 HQ and 4444, DNxHR, PNG sequence, GIF | Worked | |
| Burnt-in subtitles | Partly | Rendered, but far too large in vertical |
| Sound-only export | Failed | See traps below |
| AV1 | Not available | Not in the MP4, MOV or MKV lists on this Mac |
| Quick Export, uploads | Not tried | Uploading needs a yes first |

## Needs a download

Resolve 21.2.2 lists six optional AI packages (`Resolve.GetExtrasPackages()`). None is installed, so none was tried.

| Package | Download |
|---|---|
| AI Slate ID | 5.6 GB |
| AI IntelliSearch, Better | 4.4 GB |
| Extended AI Transcription Language Support 2 | 1.9 GB |
| AI Speech Generator | 1.8 GB |
| AI IntelliSearch, Faster | 1.1 GB |
| AI Voice Training, for Voice Convert | 0.3 GB |

Motion Deblur, Blemish Removal and Multicam SmartSwitch ran without a download. IntelliScript and Music Remixer are by hand, not tried.

## Not planned unless asked

VR and immersive video, remote grading, shared projects, camera tethering, hardware panels.

## Researched, waiting for a test in Resolve

| Feature | Plan | Where |
|---|---|---|
| HLG export, 10-bit H.265 | Partly done in 21.2.2: a generated clip exported with the right labels. Picture not judged; needs a real iPhone HDR clip | [HDR kinds](../08-colour/3-colour-management.md#hdr-kinds-and-which-one-to-use) |
| Dolby Vision 8.4 export | Worked in 21.2.2, with the profile chosen by hand in Deliver > Video > Advanced Settings; the other settings can be scripted. 60 of 60 frames carry Dolby Vision data. No licence was added. Look and phone playback need a real iPhone clip | [HDR kinds](../08-colour/3-colour-management.md#hdr-kinds-and-which-one-to-use) |
| iPhone Spatial Audio import, binaural listening | Test with an iPhone 17 Pro clip | [3D sound](../09-sound/sound-in-resolve.md#surround-atmos-and-sound-that-feels-3d) |
| Atmos, HDR10+, stereo 3D | Not planned: little or nothing reaches a Reels or YouTube viewer on a phone | [What survives upload](../11-export-and-checks/platform-rules.md#hdr-surround-and-3d-what-survives-upload) |

## Traps found

- **Locked composition:** nodes built between `comp.Lock()` and `comp.Unlock()` read back correctly but changed nothing in the picture. Build unlocked.
- **Loader node:** adding one unlocked opens a file window, and Resolve stops answering until it is cancelled. Lock only while adding the Loader and setting its file, then unlock.
- **Numbered photos:** `photo_0.jpg`, `photo_1.jpg` and so on are read as one moving clip, both on import and in a Loader. Import them one at a time, and give a Loader a name without a number.

- **Freeze:** changing a timeline's size after Fusion had been used locked Resolve, twice. Make and size vertical timelines first, straight after opening Resolve. Duplicating one that is already vertical was safe.
- **SRT:** on a timeline that already had clips, captions were added after the last clip and `recordFrame` was ignored. Resolve then closed by itself when they were deleted and added again
  with `startFrame` and `endFrame`. Safe order: empty timeline, `AddTrack("subtitle")`, append the SRT alone, then add the clips.
- **Sound-only WAV job:** Resolve closed by itself while a batch of export jobs was being added. The WAV job was the last one and the only one missing afterwards. Tried once, so the cause is likely, not proven.
- **Speeding up a clip** brought back the whole source, so it became longer than planned. Trim it afterwards.
- **First still after changing page** can be black or fail. Wait a second or two. The folder for the still must exist.
- **Particle, depth and motion effects** are slow to appear: wait, then try the still again.
