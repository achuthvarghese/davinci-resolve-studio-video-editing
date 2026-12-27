# Scripting, and working through Claude

What a script can do, silent failures and the official Claude connection.

## What each version can script

*From `editing-craft/resolve.md`, section 1. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftresolvemd)*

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

## Scripting details for 21.1.1

*From `editing-craft/resolve.md`, section 2. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftresolvemd)*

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
| SRT | **Import by hand**, or on an empty timeline | Scripted append crashed 21.1.2 (Windows) and 21.0.3. On 21.1.1 (Mac) it worked on an empty timeline and closed Resolve on a full one | community-tested: EXT, LIM |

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

## Scripting facts

*From `clips-and-motion/04-motion-resolve.md`, section 3c. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion04-motion-resolvemd)*

**Resolve API** (public copy of the official README, dated 24 Jul 2026, v21.0.4) [primary via mirror] S4:
`InsertFusionTitleIntoTimeline(name)`, `InsertTitleIntoTimeline`, `InsertFusionGeneratorIntoTimeline`, `InsertFusionCompositionIntoTimeline()`, `CreateFusionClip([items])`, `AddFusionComp()`, `ImportFusionComp(path)`, `ExportFusionComp(path, index)`, `GetFusionCompByIndex/ByName`, `GetFusionCompNameList`, `LoadFusionCompByName`, `RenameFusionCompByName`, `DeleteFusionCompByName`, `SetFusionOutputCache(value)`, and `Resolve.Fusion()` to reach Fusion scripting.
- `InsertFusionTitle…` takes a name but no track or time in the text read. `AppendToTimeline` clip info does take `trackIndex` and `recordFrame`. Working order [U]: move the playhead with `SetCurrentTimecode`, insert, then check where it landed.
- `KeyframeMode` constants (all / color / sizing) exist but the API text read ties no title-animation function to them.
- Resolve can run with `-nogui` and still accept scripts.
- **21.1** adds 20 calls: transitions, fades, speed changes, multicam, audio normalising, Inspector properties, presets [secondary] S3, S10. Python 2 support was removed [secondary] S10, S12, although the 21.0.4 text still lists it. The 21.1 README itself was **not** read.

**Fusion scripting** (Fusion 8 guide; an old edition, the only one opened) [primary] S5:
```lua
-- method from S5; tool/input names must exist in your comp
local mg = comp:AddTool("Merge", -32768, -32768)  -- auto-places and connects if possible
mg.Blend = BezierSpline({})     -- number inputs
mg.Blend[1] = 0                 -- key at frame 1
mg.Blend[10] = 1
-- also: tool:SetInput("Angle", 20, 5)   -- value, time
-- spline:SetKeyFrames({[0]={0, RH={3,0}}, [10]={1, LH={4,1}}}, true)
```
- Points use `Path`, not BezierSpline. Connect with `input:ConnectTo(output)`. `comp:Paste(settings_table)` pastes nodes from a settings table. `comp:Lock()` / `Unlock()` stops dialogs while building. `comp:GetToolList(selected, type)` finds tools.
- `SetExpression`: **not found in the part of the guide read.** It is widely used as `input:SetExpression("...")` [U]; test in the console.
- Adding a Follower by script: no source opened. Recommended route [U]: save a working Text+ with Follower as a `.setting` or `.comp` and load it.

**Bezier curve → Fusion handles** [U method]: for `cubic-bezier(x1,y1,x2,y2)`, duration D, change V, right handle = (x1·D, y1·V) and left handle = ((1−x2)·D, end value reached at y2·V). S5's sample shows handles as absolute (frame, value) pairs such as `{12.67, 2.0}` with value 2.0 at frame 0; verify whether your version reads them as absolute before relying on it.

**MCP (21.1, Studio only)**: File > Setup AI Assistants; supports Claude, Claude Code and ChatGPT Codex. Reporting says Blackmagic does not document permissions, logging or safeguards for destructive actions [secondary] S10. Whether it can edit Fusion nodes: **no evidence found.** Work on a duplicated timeline.

## The official Claude connection

*From `editing-craft/resolve.md`, section 3. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftresolvemd)*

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

## Tested script notes and traps

Tested, Resolve 21.1.1 on a Mac, 27 December 2026. Results were read from stills exported by Resolve.

- **Stretched picture trap:** a new timeline takes the project's settings. If the output resolution or pixel aspect differs from the picture (in the test, 4320x4320 and cinemascope), everything is stretched. Check Project Settings > Master Settings, or give the timeline its own settings: `useCustomSettings` 1, `timelinePixelAspectRatio` square, and the output width and height.
- **Subtitles:** an SRT is only appended after `AddTrack("subtitle")`. Do it on an empty timeline, before any clips, or the captions land after the last clip.
- **21.2.2:** moving, trimming, closing gaps, copying attributes and adding effects by script were tested and work.
- **More results and traps** (freezes, speed, Smart Reframe, Resolve FX by script): [Which features we have tested](feature-coverage.md).
- **Stills:** `ExportCurrentFrameAsStill` uses the timeline's output size, and leaves subtitles out of the picture.
- **MultiText:** `InsertFusionTitleIntoTimeline("MultiText")` works. Its inputs are named `Text1.StyledText`, `Text1.Font`, `Text1.Style` and `Text1.Size`.

## Needs testing on the real machine

*From `editing-craft/resolve.md`, section 7. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftresolvemd)*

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
