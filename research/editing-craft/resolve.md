# DaVinci Resolve Studio 21.1.1 on a Mac: real edits by hand and by script

> First research notes. Corrections are in `fact-check.md` and the three `guide-` files; where they differ, those are right.

Researched 22 December 2026 from documents only. **Nothing here was run on a Resolve machine by this researcher.**

**Tags.** `verified` = stated by Blackmagic (page, or an unmodified public mirror of its file) or by a faithful rewrite of its manual. `community-tested` = someone else reports measuring it; the build is given when known. `unverified` = no adequate source. Each tag names a key from this table instead of repeating the URL.

| Key | URL |
|---|---|
| CHG | https://github.com/samuelgursky/davinci-resolve-mcp/blob/main/docs/reference/resolve_scripting_changelog_21.1.md (mirror of vendor changelog) |
| PYI | https://github.com/samuelgursky/davinci-resolve-mcp/blob/main/docs/reference/DaVinciResolveScript.pyi (vendor stub, 21.1.0.14) |
| LIM | https://github.com/samuelgursky/davinci-resolve-mcp/blob/main/docs/reference/api-limitations.md |
| TRANS / SPEED / NORM | same folder: `resolve211-native-transitions.md`, `resolve211-speed-fades.md`, `resolve211-normalization.md` |
| LUTDOC | same folder: `lut-file-controls.md` |
| EXT | https://github.com/CaptRauti/ResolveMCP-ext (Windows, 21.1.2.10 and 21.2.0.6) |
| LINK | https://github.com/FerretMedia/linker-edit/tree/main/packages/resolve-mcp |
| NATIVE | https://github.com/ismael-joffroy-chandoutis/comfyui-cinema-pipeline/blob/main/docs/12-davinci-resolve-native-mcp.md (macOS, 21.1.0) |
| R2111 | https://www.blackmagicdesign.com/support/content/readme/dfbb6e4233c144d1b328c109c7ebc11e (official 21.1.1) |
| R20 | https://www.blackmagicdesign.com/us/support/content/readme/b2ed24d7ddaf4ed9a639be3a63e7f484 (official 20.0) |
| PR211 | https://www.blackmagicdesign.com/media/partial/release/20260908-03 (official) |
| NFG21 | https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf (official; first part only could be read) |
| MAN | https://github.com/LevyBytes/AI-SKILL-davinci-resolve/tree/main/references (third-party rewrite of the 20.3 manual and 21 guide) |
| KEYS15 | https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-15-Keyboard-Shortcuts.pdf (official but old) |
| DP2112 | https://digitalproduction.com/2026/10/27/davinci-resolve-21-1-2-ai-ograf-scripting.md |
| NS211 / NS212 / NS2121 / NS2122 | https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/ ; …/2026/11/04/blackmagic-design-davinci-resolve-21-2/ ; …/2026/12/02/blackmagic-design-davinci-resolve-21-2-1/ ; …/2026/12/14/blackmagic-design-davinci-resolve-21-2-2/ |
| EDDIE | https://www.heyeddie.ai/learn/eddie/claude-chatgpt-davinci-resolve (vendor blog) |
| DP211 | https://digitalproduction.com/2026/09/08/resolve-21-1-adds-mcp-and-finally-gets-presets/ |
| PRIMAL | https://primalvideo.com/guides/davinci-resolve-ai-assistance/?from=bd_signal |
| BEAT | https://davinciresolveclub.com/davinci-resolve-beat-detection/ |

## 1. What each version can script

| Version | Added | Tag |
|---|---|---|
| 20.1 / 20.2 | Voice isolation state (track, clip); `SetName` on clips; subtitle export in render settings | verified: CHG |
| 20.2.2 | Fairlight preset list/apply; audio-only `trackIndex` fix in append | verified: CHG |
| 21.0 / 21.0.4 | Speaker detection, audio classification, motion deblur, IntelliSearch, slate, `GenerateSpeech`; `Timeline.GetSelectedClips`, render handles | verified: CHG |
| **21.1** | `AddTransition`, `Get/SetFades`, `Get/SetSpeed`, `NormalizeAudioLevel`, audio keys in properties, `CreateMulticamClip`, `FlattenMulticam`, `PerformMulticamSmartSwitch`, `AutoAlignClips`, `GetTranscription`, preset functions. `GetProperty/SetProperty` and `GetSetting/SetSetting` overloads deprecated for `GetProperties/SetProperties`, `GetSettings/SetSettings` | verified: CHG, PYI |
| **21.1.1** | Background (async) versions of quick export, transcription, scene cuts, Smart Reframe and subtitles, Studio only; apply a DRX grade to all node layers | verified: R2111 |
| 21.1.2 | Move, trim, extend, delete gaps/silence, copy attributes, manage effects: `SetPosition`, `Timeline.MoveItems`, `SetLeftOffset`, `SetRightOffset`, `DeleteGaps`, `CopyAttributes`, `AddEffect/GetEffects/DeleteEffects`, `ExportFrame`, `Graph.SetNodeLabel` | verified (areas): DP2112; community-tested (names): EXT |
| 21.2 | `GetCDL`, node enabled state, playback rate; compound clip can replace an in/out range in place | community-tested: EXT; verified: NS212 |
| 21.2.1 / 21.2.2 | Assistant skills and deeper integrations / scripting improvements and fixes | verified: NS2121, NS2122 |

**21.1.2 is the update that matters for automation**, because 21.1.1 cannot move or trim a placed clip. One report says a project opened in 21.1.2 cannot be reopened in 20.3.2 [verified: DP2112]. Back up first; whether it reopens in 21.1.1 is [unverified].

## 2. Scripting details for 21.1.1

### Import and assembly

| Task | Call | Limits | Tag |
|---|---|---|---|
| Import | `MediaPool.ImportMedia([paths])`; image sequences as `{FilePath, StartIndex, EndIndex}` | Goes to the current bin. Check each path exists first: a missing path hung one 21.2 build | verified: PYI; community-tested: LIM |
| Append range | `MediaPool.AppendToTimeline([{mediaPoolItem, startFrame, endFrame, mediaType, trackIndex, recordFrame}])` | `mediaType` 1 = video, 2 = audio, omit = both | verified: PYI |
| Source range | `startFrame`, `endFrame` | Source frames, **end exclusive** (length = end − start) | community-tested: LIM |
| Place in time | `recordFrame` | **Absolute**: add `timeline.GetStartFrame()` (86400 for 01:00:00:00 at 24 fps). Too low is accepted but gives a broken timeline | community-tested: LIM |
| Tracks | `Timeline.AddTrack(type)` first | A missing track is not created; a locked track refuses | community-tested: LIM |
| Overlap | none | Later item is dropped silently; there is no overwrite | community-tested: LIM |
| Mixed frame rates | none | Length rounds down; expect 1-frame gaps | community-tested: LIM |
| From clips | `CreateTimelineFromClips(name, clipInfos)` | No `trackIndex`; clips' bin must be current | verified: PYI; community-tested: LIM |
| SRT | **Import by hand** | Scripted append crashed 21.1.2 (Windows) and 21.0.3 | community-tested: EXT, LIM |

### Changing placed clips

| Task | Call | Limits | Tag |
|---|---|---|---|
| Trim, move, split, overwrite, replace | None in 21.1.1 | Rebuild on a new timeline. Trim/move arrive in 21.1.2 | verified: PYI |
| Delete | `Timeline.DeleteClips(items, ripple)` | Edit page open; `False` on a locked track | community-tested: LIM |
| Transition | `TimelineItem.AddTransition({type, category, position, alignment, duration})`. Category `simple/fusion/ofx/audio`; position `start/end`; alignment `left/center/right` | Centred Cross Dissolve render-tested on macOS 21.1.0. No handles returns `None`. Always give `duration`. Type and alignment cannot be read back. Transitions then appear in the track's item list, so filter on `GetType()` | verified: PYI; community-tested: TRANS |
| Fades | `SetFades({FadeIn, FadeOut})`, frames | Picture-checked | community-tested: SPEED |
| Speed | `SetSpeed({Percentage, PitchCorrection, StretchKeyframesToFit, RippleTimeline})`; 0 = freeze | 50% picture-checked. Reverse, ripple and pitch untested. **No ramps** | community-tested: SPEED |
| Retime quality | `SetProperties`: `RetimeProcess`, `MotionEstimation` (includes Speed Warp) | | verified: PYI |
| Picture | `SetProperties`: `Pan`, `Tilt`, `ZoomX`, `ZoomY`, `RotationAngle`, crop, `Opacity`, `CompositeMode`, `DynamicZoomEnabled`, `DynamicZoomEase` | `PositionX/Y` do nothing. Dynamic Zoom rectangles are not exposed. Existing keyframes win while the read-back looks right | verified: PYI; community-tested: LIM |
| Keyframes | None on the Edit page | Use a Fusion composition spline | verified: PYI; community-tested: LINK |
| Nest | `CreateCompoundClip`, `CreateFusionClip` | Do not compound titles: text becomes unreachable | community-tested: LIM |

### Titles

| Step | Detail | Tag |
|---|---|---|
| Insert | `Timeline.InsertFusionTitleIntoTimeline("Text+")` goes in at the playhead on the source-patched track, normally V1. **It pushes later clips on every unlocked track** | community-tested: LINK |
| Safe route | Make a one-title timeline, get its `GetMediaPoolItem()`, append that with `trackIndex` and `recordFrame` | community-tested: LIM |
| Text | `item.GetFusionCompByIndex(1).FindTool("Template").SetInput("StyledText", text)` | community-tested: LIM |
| Trap | All uses of one nested title timeline share its text; make one per title | community-tested: LIM |

### Markers, audio, speech

| Task | Call | Limits | Tag |
|---|---|---|---|
| Markers | `Timeline.AddMarker(frame, …)` | Frame is **relative** to timeline start, unlike `recordFrame`; not range-checked | community-tested: LIM |
| Normalize | `Timeline.NormalizeAudioLevel(items, {normalizationMode, targetLevel, targetLoudness, setLevelMode})`; list modes first with `GetNormalizeAudioModes` | −6 dBFS and −23 LKFS confirmed | community-tested: NORM |
| Clip audio | `SetProperties`: `AudioVolume` (−100 to 30 dB), `AudioPan`, `AudioPitch`, dialogue leveler and voice isolation keys | New in 21.1 | verified: PYI |
| Ducking, EQ, automation, Audio Assistant | None | A Fairlight preset can be applied, but it changes the whole mix | verified: PYI |
| Subtitles | `Timeline.CreateSubtitlesFromAudio(settings)` | Keys and values must be `resolve.*` constants; plain strings are ignored. Style is by hand | verified: PYI; community-tested: LIM |
| Subtitle words | Read with `GetName()` | No documented call to edit text or timing; correct by hand. After hand edits `GetName()` may still return the **old** words, so check the exported SRT. One tool uses `SetName()` to rewrite them; evidence conflicts | community-tested: LIM, LINK |
| Transcript | `TranscribeAudio()`, then `MediaPoolItem.GetTranscription()` | Segments, words, speakers | verified: CHG |

**Malayalam is not in the language list found**, although Hindi, Tamil and Kannada are [verified: MAN]. Make Malayalam captions elsewhere and import an SRT by hand.

### Analysis, grades, stills, output

| Task | Call | Limits | Tag |
|---|---|---|---|
| Scene cuts / stabilise / reframe | `DetectSceneCuts()`, `Stabilize()`, `SmartReframe()` | No settings by script | verified: PYI |
| Magic Mask | `CreateMagicMask("F" / "B" / "BI")` | Tracks only after a person clicks the subject | verified: PYI; community-tested: LIM |
| Versions, LUT, CDL, copy | `AddVersion`, `LoadVersionByName`, `Graph.SetLUT`, `SetCDL`, `CopyGrades` | LUT must be inside Resolve's LUT folders. Send all CDL keys together. Copy overwrites. No CDL read-back before 21.2 | verified: PYI; community-tested: LIM, EXT |
| Saved grade | `Graph.ApplyGradeFromDRX(path, gradeMode)` | Best script route to complex looks | verified: PYI |
| Check frame | `Project.ExportCurrentFrameAsStill(path)` | Safer than Gallery `ExportStills`, which needs the Gallery panel open | community-tested: LIM |
| Render | `LoadRenderPreset` → `SetRenderSettings` → `AddRenderJob` → `GetRenderJobList` → `StartRendering` → `GetRenderJobStatus` | Old settings carry over; an empty `CustomName` rejects everything | verified: PYI; community-tested: LIM |
| Duplicate | `Timeline.DuplicateTimeline(name)` | The **copy becomes current**; state which one you mean to edit | community-tested: LIM |
| Exchange | `Timeline.Export(file, resolve.EXPORT_…, subtype)`: EDL, FCP 7 XML, FCPXML, OTIO, DRT, AAF | OTIO lost timeline markers, DRT lost clip markers, EDL is video only | verified: PYI; community-tested: LIM |

No script calls were found for proxy generation, Smart/Power Bins, Render in Place or undo [verified: PYI].

### Silent failures and safe read-back

| Trap | Check |
|---|---|
| In 21.1.1 `True` can mean "started" [community-tested: LIM] | Poll status or the actual result. Newer builds have `Project.GetSmartReframeStatus`, `GetDetectSceneCutsStatus`, `GetTranscribeAudioStatus`, `GetCreateSubtitlesFromAudioStatus` [community-tested: EXT]. An old "Complete" may linger |
| Method-existence checks always pass [community-tested: LIM] | Use `name in dir(obj)`, not `hasattr` |
| Append returns items without usable IDs [community-tested: LIM] | Re-read every track: count, `GetStart`, `GetEnd`, `GetDuration`, name, linked items |
| Items vanish on save [community-tested: LIM] | Save, then read again |
| `GetSourceStartFrame` off by one [community-tested: LIM] | Compare `GetLeftOffset` and a still |
| Open dialog makes calls return `None` [community-tested: LIM] | Close dialogs, stop playback, retry once |
| Property reads back but picture is unchanged [community-tested: LIM] | Export a frame inside the clip and look |
| Render "Complete" | Inspect the file: duration, size, frame rate, audio |

Safe order: record project and timeline names → duplicate → set current → write one clip → read → still → do the rest.

## 3. The official Claude connection

| Point | Finding | Tag |
|---|---|---|
| Setup | **File > Setup AI Assistants**, Studio 21.1 or later | verified: PR211; community-tested: EDDIE |
| Mac App Store build | Reported not to include it; use Blackmagic's own download | community-tested: EDDIE |
| Form | Local program inside the app: `…/DaVinci Resolve.app/Contents/Applications/ResolveMCP` | community-tested: NATIVE |
| Tools (14 seen in 21.1) | `launch_resolve`, `get_resolve_status`, `get_whats_new`, `get_scripting_api`, `search_scripting_api`, `get_scripting_docs`, `run_script`, `run_script_unsafe`, `list_luts`, `generate_lut`, `delete_lut`, `list_dctls`, `update_dctl`, `delete_dctl` | community-tested: NATIVE, LUTDOC |
| `run_script` | Python; `resolve` and `project` ready; assign `result`. Default 10 s, maximum 60 s. No file, system or network modules. **It can still change or delete project content** | community-tested: NATIVE |
| `run_script_unsafe` | Full machine access: ask before every use | community-tested: NATIVE |
| Long jobs | Start in one call, poll in later calls | inference from the 60 s limit |
| Safety | No built-in backup, undo or confirmation found; Blackmagic's introduction does not discuss permissions | community-tested: NATIVE, DP211 |
| Privacy | Clip names and transcripts returned by tools go to the AI provider | inference |
| Realistic result | One test cut 24 min to 7 min in about 15 min, but missed repeated takes | community-tested: PRIMAL |

Always begin with `get_resolve_status`, then `search_scripting_api` for the exact method in the installed build.

## 4. By hand

Menu paths, tools and keys in this section are [verified: MAN] unless marked. Advice on when to use each is editing judgement.

### Pages and trimming

**Cut page**: fast assembly. Its main track always ripples; Source Tape shows a whole bin as one strip; Sync Bin finds matching angles. **Edit page**: precise tracks, audio, titles and keyframes.

| Edit | Steps | Keys |
|---|---|---|
| Ripple | Trim tool, drag a clip edge | T; Shift-[ and Shift-] trim to playhead; Cmd-Shift-[ and ] ripple to playhead |
| Roll | Trim tool, drag the cut itself; or select it and Extend Edit | V nearest edit, E extend |
| Slip | Trim tool, drag the clip's upper middle | S switches slip/slide |
| Slide | Trim tool, drag the lower name bar | |
| Trim during playback | Dynamic Trim, then J K L | W |
| Choose side / video or audio | Select the edit, then cycle | U / Option-U |
| Nudge 1 / 5 frames | | , . / Shift-, Shift-. |
| Swap | Cmd-Shift-drag the clip | |
| Split / Blade tool | | Cmd-\ / B [B itself unverified]. Cmd-B is razor in the old official list [verified: KEYS15] |
| Insert / overwrite / replace / on top | From the source viewer | F9 / F10 / F11 / F12 |
| Ripple overwrite / fit to fill / append | | Shift-F10 / Shift-F11 / Shift-F12 |
| Ripple cut / paste insert / paste attributes | | Cmd-Shift-X / Cmd-Shift-V / Option-V |
| Select all forward | | Y |

The Selection tool (A) does not ripple when trimming. Keep Sync Lock on for tracks that must move together.

**J/L cut**: Option-click the audio edit only, choose the roll, nudge with , or . and check lip sync. Moving audio earlier gives a J-cut, later gives an L-cut. Alternative: Cmd-Shift-L off, roll, on again.

**Multicam**: select angles → right-click **Create Multicam Clip Using Selected Clips** → sync by In, Out, Timecode, Sound or Marker → put it in a timeline → set the viewer to Multicam → play and press 1–9 to cut; Option-1–9 changes the current angle without cutting. Choose video-only when one master audio should continue. Right-click > **Flatten Multicam Clip** at the end.

### Transitions

| Goal | Steps |
|---|---|
| Add | Select cut (V). Cmd-T both, Option-T video, Shift-T audio. Press U first to choose the side. Cmd-D changes duration |
| No handles | Dialog offers Trim Clips, Skip Clips or Cancel. Skip, then make handles |
| Reuse | Adjust in Inspector → right-click > **Create Transition Preset**; also Set as Standard Transition |
| Smooth Cut | For a small jump in a still talking head, 2–6 frames. Reject it if mouth or hands melt |
| Zoom or push | Effects > Video Transitions: Crash Zoom, Zoom In/Out, Push, Slide, Camera Shake |
| Whip | Join two pans in the same direction at peak speed; cover the cut with 4–8 frames of directional blur or a Pan transition [unverified recipe] |
| Mask wipe | When an object fills the frame, clip B below, mask A's object edge in Fusion or Magic Mask, keyframe until B fills the frame [unverified recipe]. Quick form: Foreground Wipe |
| Luma | Matte clip on top with a luma composite mode, or a Fusion luma matte [unverified recipe] |
| Customise | Right-click a Fusion transition > open it in Fusion |

21.1 allows transitions on adjustment clips and saved Inspector presets [verified: NS211].

### Effects, speed and movement

| Tool | Steps and limits |
|---|---|
| Adjustment clip | Effects > Toolbox > Effects > Adjustment Clip, above the shots. It changes everything below. Drag to the Media Pool to reuse |
| Constant speed | Right-click > **Change Clip Speed**; turn Ripple Sequence on to move later clips |
| Ramp | Cmd-R → playhead at start → speed menu > Add Speed Point → repeat at end → drag the **top** handle to set speed, **bottom** handle to move where it happens → open Retime Speed curve → smooth points |
| Ramp warning | It can change clip length. Sound is muted on variable speed, so lay music or ambience separately |
| Freeze | Shift-R on the frame |
| Nearest / Frame Blend / Optical Flow | Repeats frames / blends frames / invents frames. Speed Warp (Studio) is the slowest and often best; check crossing limbs, water and railings |
| Dynamic Zoom | Off by default. Inspector on → viewer overlay > Dynamic Zoom → set start and end boxes → Swap to reverse → Ease In and Out |
| Stabilization | Inspector: Perspective, Similarity or Translation; adjust Cropping Ratio, Smooth, Strength; press Stabilize again after changes. Camera Lock only for tripod-like shots |
| Keyframes | Inspector diamond; Cmd-[ adds, Option-] deletes, Shift-; and Shift-' move between. Shape them in the Keyframes/Curves area |

Resolve 21 adds multi-clip keyframing, easing on retime curves, Step, Loop, Ping Pong and Reverse behaviours [verified: MAN, 21 guide].

### Titles and subtitles

- **Text+**: Effects > Titles > drag above the picture. Set font, size and layout in Inspector; Shading holds outline and shadow. Save a designed title to a Power Bin.
- **MultiText**: several independently styled text layers (point, box, circle) in one clip; can import CSV.
- **Speech captions (Studio)**: Timeline > AI Tools > **Create Subtitles from Audio** → language and characters per line → fix every word → style the track. The track menu saves presets.
- **Animated captions (Studio)**: Effects > Titles > Animated → drag a template, such as word highlight, onto the subtitle **track header**. Word timing for typed or imported captions arrived in 21.

### Organising and speed

| Tool | Steps |
|---|---|
| Compound / Fusion clip | Select → right-click > New Compound Clip / New Fusion Clip. Open in Timeline to edit, Decompose in Place to undo |
| Smart Bin | Media Pool menu > Show Smart Bins → right-click > Create Smart Bin → rules from metadata, keywords, people |
| Power Bin | Show Power Bins → Add Bin. Shared by every project in the library; keep titles, sounds and presets here |
| Proxies | Right-click clip > Generate Proxy Media. Playback > Proxy Handling > Prefer Proxies; choose Prefer Camera Originals for grading |
| Cache | Playback > Render Cache > Smart. Right-click > Render in Place for a finished heavy effect |
| Versions | Duplicate `v01` to `v02`; File > Create Timeline Backup also exists |
| Compare | Open one timeline → right-click the other > Compare With Current Timeline → read the Diff Index → accept only wanted changes |

## 5. New features

| Version | Feature | Studio? | Tag |
|---|---|---|---|
| 20 | **IntelliScript**: right-click clips > AI Tools > Create New Timeline Using IntelliScript; matches speech to a plain text script, alternate takes on disabled tracks | Studio | verified: R20, MAN |
| 20 | Animated subtitles; Multicam SmartSwitch (cuts by speaker); Magic Mask 2 | Studio | verified: R20, MAN |
| 20 | Audio Assistant, Music Editor, IntelliCut | Edition unclear | verified (exists): R20 |
| 20 | Music beat detection: right-click music > **Detect Music Beats**, turn on snapping (N), place cuts on lines | Studio | verified (exists): R20; community-tested: BEAT |
| 20 | MultiText | No Studio mark found | verified (exists): R20 |
| 21 | Photo page; IntelliSearch; Speech Generator; CineFocus; face tools; motion deblur; slate ID | AI tools mostly Studio; check badge | verified: NFG21, MAN |
| 21 | Lottie/OGraf graphics, better keyframes, subtitle fades and spell check | Edition unclear | verified: NFG21, MAN |
| 21.1 | AI assistant connection | Studio | verified: PR211 |
| 21.1 | Inspector presets, viewer trim handles, improved music editor, marker PDF | Edition unclear | verified: NS211 |
| 21.1.1 | Trimming several edit points; audio-only trim view | Edition unclear | verified: R2111 |

Reports say 21.1 also moved Python scripting to Studio [community-tested: LIM]. This does not affect a Studio owner.

## 6. Corrections to the current skill

| Current row or statement | Verdict | Change to make |
|---|---|---|
| Import, bins, metadata, markers | Correct | Add: Smart/Power Bins not scriptable; marker frames relative |
| Timeline from in/out points | Correct | Add end-exclusive source range, absolute `recordFrame`, tracks first |
| Trim, split, move: no direct call | Correct for 21.1.1 | Say trim and move arrived in **21.1.2** |
| Transition | Correct | Name must be exact; duration explicit; no type read-back |
| Fades, constant speed | Correct | Only 50% and fades have picture checks |
| Speed ramps: No | Correct | Retime process can be set by script |
| Position, zoom, crop, opacity | Correct | Use `Pan`/`Tilt`; no keyframes by script |
| Text+ | **Incomplete, risky** | Warn that insertion pushes later clips |
| Fusion templates | Correct | None |
| LUT, CDL, copy grade | Correct | LUT folder rule; complete CDL; no read-back until 21.2 |
| Wheels, curves, windows: No | Correct | None |
| Magic Mask: Partly | Correct | None |
| Depth Map | Correct for 21.1.1 | 21.1.2 can add effects by script; Depth Map itself untested |
| Normalize | Correct | List modes first |
| Fairlight EQ and automation: No | Correct but incomplete | Add row: clip volume, pan, pitch, voice isolation and leveler **are** scriptable |
| Subtitles: Yes | **Needs warning** | Background job; Malayalam not listed; never append SRT by script |
| Render | Correct | Load preset first; inspect the file |
| "21.1.2 expands transition properties and node labels" | **Half unsupported** | Node labels yes. Replace the rest with move, trim, gaps, effects, copy attributes |
| "21.2.2 improves compound clips" | **Wrong version** | In-place compound clips came in 21.2 |
| "Not needed for a first video" | Reasonable | Add: worth it if Claude must adjust clips after assembly |
| Safety rule 5 | Correct | Add: in 21.1.1 True may only mean "started" |
| Setup menu path; Local scripting | Correct | Add Mac App Store limit and ask-first rule for `run_script_unsafe` |
| Trim, nudge, delete, swap, transition, Linked Selection keys | Correct | Add ripple-to-playhead keys, U, V, E, W, S |
| Skip and Trim Clips | Correct | None |
| Dynamic Zoom, Change Clip Speed, Retime | Correct | Add the ramp handle steps |
| Smart Reframe, multicam, proxies | Correct | Script has no reframe settings |

Colour, depth, VR and collaboration sections were not checked here.

## 7. Needs testing on the real machine

Use a throwaway project with copied clips.

1. Exact build, and whether it is the Mac App Store edition.
2. `dir(project)`, `dir(timeline)`, `dir(item)`: do the async status methods exist in 21.1.1?
3. Append one range at a known `recordFrame`; confirm end-exclusive length by a frame-numbered clip.
4. Mixed 30/60 fps iPhone clips: gaps and audio sync.
5. Transitions other than Cross Dissolve, audio transitions, left/right alignment.
6. `SetSpeed` with ripple, reverse and pitch.
7. Whether Text+ insertion pushes other tracks, and the nested-title route.
8. `AudioVolume` against a real meter reading.
9. Subtitle text editing by `SetName`; the exact subtitle language list.
10. Smart Reframe and scene detection: how completion can be seen.
11. Default shortcuts, since the person may use a changed keyboard map.
12. B, Cmd-B and Detect Music Beats menu wording in 21.1.1.

## 8. Weak spots

- Many API limits come from one large community project (LIM); its tests were on several builds and systems.
- 21.1.2 and later method names were mostly measured on Windows.
- Hand steps come from a rewrite of the 20.3 manual, not a full reading of the official 21 manual.
- Not opened: official 21.1 readme (link returned only the support home page), full 21 manual, the rest of the 21 New Features Guide, Blackmagic forum threads, a public changelog or stub newer than 21.1.
