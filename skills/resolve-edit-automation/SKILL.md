---
name: "resolve-edit-automation"
description: "Edit in DaVinci Resolve Studio on a Mac, by hand or through Claude's Resolve connection. Use for importing, trimming, transitions, speed, titles, Fusion nodes, audio, depth effects, first cuts and explaining any Resolve page."
---

# DaVinci Resolve: editing and automation

Written for **DaVinci Resolve Studio 21.2.2 on macOS**, first checked on 21.1.1. Read the real version first; what scripts can do
changes between small updates. Prepare Insta360 and iPhone files with `camera-footage-prep`. For creative choices use `video-editing-craft`; for colour `video-colour-grading`; for export `video-formats-delivery`.

Full beginner guides, page by page, with node recipes, Studio tools and troubleshooting: `research/10-resolve/`
on the `research` branch of this repository (https://github.com/achuthvarghese/davinci-resolve-studio-video-editing/tree/research/research). `pages-guide.md` covers Media, Cut, Edit and Photo, `fusion.md` the nodes,
`feature-coverage.md` lists what was really tested, `card-to-finished-film.md` the whole job in order, `versions-studio-and-ai-tools.md` the Studio and AI tools, `setup-and-troubleshooting.md` fixes, and `scripting-and-claude.md` exact script calls. Sound is in `09-sound/`, export in `11-export-and-checks/`. The person is new to Resolve: explain terms plainly.

## 1. Safety rules

1. Work only in a project the person named. Say its name back before the first change.
2. **Never** move, rename, convert, overwrite or delete original media.
3. Duplicate the timeline before a large change. Name versions `v01`, `v02`.
4. Ask before deleting clips, timelines, grades or projects, and before any upload.
5. After every write, **read the result back**. Several Resolve calls return False or None with no reason,
   and some return True without changing the picture. In 21.1.1 True can also mean "started", so check the actual result.
6. Check visual changes on an exported still, not on the return value.
7. If a feature cannot be scripted, say so and give the manual steps. Never pretend that it was done.
8. The connection has no known undo or backup. `run_script` can still change or delete project content. `run_script_unsafe` reaches the whole Mac: ask before every use.
9. Start with `get_resolve_status`, then `search_scripting_api` for the exact call in the installed build. A script may run 60 s at most: start long jobs, then check them in later calls.

## 2. Connect Claude (once)

1. Install and sign in to the Claude desktop app, then quit it fully.
2. Open Resolve with a project open. Choose **File > Setup AI Assistants** and approve the installer.
3. Reopen Claude. Ask: "Which project is open in Resolve? Don't change anything."
4. If it fails: Resolve > Preferences > System > General > External scripting using > **Local**. Restart both.

If no Resolve tools are present in the session, do not claim to control Resolve. Give manual steps.

## 3. What can be scripted

"Tested" means tried on generated clips in 21.2.2 on 28 December 2026. Never on real camera footage.

| Task | Script | Note |
|---|---|---|
| Import, bins, metadata, markers | Yes | Marker frames count from the timeline start. Smart and Power Bins: by hand |
| Build a timeline from in/out points | Yes | `AppendToTimeline`: source end frame is not included, `recordFrame` is absolute, overlaps are dropped silently. Create tracks first |
| Trim or move a clip already placed, close gaps | Yes, tested | `SetStart`, `SetEnd`, `SetPosition`, `MoveItems`, `DeleteGaps`. **Moving a clip onto another overwrites it.** In 21.1.1 there is no direct call: rebuild from source ranges. Splitting: by hand, or rebuild |
| Copy attributes; add or remove a picture effect; label a node | Yes, tested | `CopyAttributes`, `AddEffect("ofx", id)` with ids from `GetEffectsList("video")`, `SetNodeLabel` |
| Cut silence from a voice clip | Yes, tested | `RippleDeleteSilence` |
| Add a transition | Yes, new in 21.1 | Cross Dissolve community-tested; test others. Needs handles, an exact name and a duration. Type cannot be read back |
| Fades, constant speed | Yes, new in 21.1 | Reverse, ripple and pitch are untested |
| Speed ramps | No | Retime curve, by hand. The retime process can be set by script |
| Position, zoom, crop, opacity | Yes | Use `Pan` and `Tilt`, not `PositionX/Y`. No Edit-page keyframes by script; existing ones override a new value |
| Text+ titles | Yes, with care | **Inserting pushes later clips on every unlocked track.** Safer: one title per small timeline, then append that timeline to the chosen track |
| Fusion templates | Yes | Safest: person designs once, Claude reuses |
| LUT, CDL, copy a grade | Yes | Copying replaces the target's grade |
| Wheels, curves, qualifiers, windows | No | By hand, or apply a saved grade |
| Magic Mask | Partly | Person must click the subject first |
| Depth Map | Apply by hand, or test a saved grade | Not verified by script |
| Normalize audio | Yes, new in 21.1 | List the modes first. This evens clips; it does not set final loudness |
| Clip volume, pan, pitch, voice isolation, dialogue leveler | Yes, new in 21.1 | Check against a real meter |
| Fairlight EQ, Vocal Channel, De-Esser, Reverb | Add only | They can be added to a clip; no call was found to change their settings |
| Ducking, automation, compressor settings | No | By hand |
| Subtitles from speech | Yes | Text corrections by hand. **Malayalam was not in the language list found**: make an SRT elsewhere and import it by hand. An SRT by script is safe only on an **empty** timeline: add the subtitle track, append the SRT alone, then the clips. On a full one captions landed in the wrong place and Resolve later closed. Size and style: by hand |
| Check frame | Yes | `ExportCurrentFrameAsStill` |
| Duplicate a timeline | Yes | The copy becomes the current one |
| Render | Yes | Load a preset first, read the job back, then inspect the finished file |

Moving and trimming placed clips, effects and node labels arrived in 21.1.2; 21.2.1 fixes iPhone spatial-audio import. After an update, restart Claude: the old connection kept reporting the old version. Before any update, back up the project library and projects: a project opened
in a newer version may not open in an older one.

Some community guides, including part of `samuelgursky/davinci-resolve-mcp`, still say clip speed has no
script call. That was true before 21.1.

## 4. First-cut workflow

1. **Set up**: set timeline resolution and frame rate **before importing media**, then colour management (section 6).
2. **Import** into bins: `01 Video`, `02 Photos`, `03 Music`, `04 Graphics`, `05 Timelines`.
3. **Inventory**: list length, size, frame rate, orientation, HDR or SDR, date. Flag missing or odd files.
4. **Select**: mark best in/out ranges. Show the person the shortlist with reasons.
5. **Plan**: a storyboard with order, purpose and length (`video-editing-craft` section 3). Get approval. Insert a plain title for each gap so timing survives.
6. **Assemble** `Trip - v01`: straight cuts only, about 1 s handles, natural sound kept.
7. **Verify**: read back clip count, order, gaps and total length. Look at stills across the timeline.
8. **Person reviews.** Then in order: trims, music, sound, colour, titles, transitions, depth effects.
9. **Export** a review file, then the final.

Do not style before the cut is approved; it is wasted work.

## 5. Doing it by hand (Edit page, default Mac keyboard)

**Trim**

| Action | How |
|---|---|
| Selection / Trim / Blade tool | A / T / B |
| Cut at the playhead | Cmd-\ |
| Trim start / end to the playhead | Shift-[ / Shift-] |
| Delete, leave a gap | Delete |
| Delete and close the gap | Forward Delete (Fn-Delete on a laptop) |
| Nudge 1 / 5 frames | , or . / Shift-, or Shift-. |
| Trim to the playhead and close the gap | Cmd-Shift-[ / Cmd-Shift-] |
| Select nearest edit / extend it to the playhead | V / E |
| Choose edit side / video or audio | U / Option-U |
| Trim while playing | W, then J K L |
| Insert / overwrite / replace / place on top | F9 / F10 / F11 / F12 |
| Select everything after | Y |

- **Ripple** changes a clip's length and moves everything after it.
- **Roll** moves the cut between two clips; total length stays the same.
- **Slip** changes which part of the clip is seen; its position stays the same.
- **Slide** moves the clip; its neighbours absorb the change.

**Rearrange**: hold **Cmd-Shift** and drag a clip to swap its place. A plain drag overwrites what it lands on.

**Transition**: select the cut, press **Cmd-T** (video and audio), **Option-T** (video only), **Shift-T** (audio only).
Default length is 1 second. If Resolve warns about missing handles, choose Skip and re-trim; "Trim Clips" shortens the shots.
To zoom: match the movement in both shots, or use a Fusion/Inspector zoom on each side of the cut. Ready-made: Crash Zoom, Push, Slide, Foreground Wipe.
Reuse a good one: adjust it in the Inspector, right-click > **Create Transition Preset**. **Smooth Cut** (2-6 frames) only for a still talking head.

**Audio**: drag the clip's volume line. Option-click the line to add points; use at least two for a change.
Drag the corner handles to fade. Right-click > **Normalize Audio Levels** to even out several clips.
For J- and L-cuts turn Linked Selection off (**Cmd-Shift-L**), roll only the audio edit, then turn it back on. Or Option-click the audio edit.
**Dialogue Leveler** evens speech. Studio tools: **Voice Isolation** (noise), **Dialogue Separator** (voice, background, echo), **Music Remixer** (lower vocals or drums), **Detect Music Beats** (right-click the music).
**Audio Assistant** makes a quick mix, but users report incomplete undo: duplicate the timeline first. Lower music under speech with the **Ducker** on the music track, then judge by ear.

**Text**: Effects > Titles > drag **Text+** above the clip. Edit in the Inspector. Turn on safe-area guides in the Viewer.

**Slow zoom on photos**: Inspector > **Dynamic Zoom**, Ease In and Out. Use Swap to reverse it.

**Speed**: right-click > Change Clip Speed for constant speed.
Ramp: **Cmd-R**, playhead at the start, speed menu > Add Speed Point, again at the end. Drag the **top** handle to set speed, the **bottom** handle to move where it happens; smooth it in the Retime Speed curve.
A ramp can change clip length and mutes its sound, so lay sound separately. **Shift-R** freezes the whole clip.
Invented slow-motion frames: Optical Flow, or Speed Warp (Studio, slowest). Check limbs, water and railings.

**Many clips at once**: put an **Adjustment Clip** above them; its effect changes everything below. Multicam: select angles > Create Multicam Clip, sync by Sound, then press 1-9 while playing.

## 6. Colour

If `video-colour-grading` is installed, follow it for all colour work; where the two differ, it wins. The rest of this section is the short fallback.

iPhone footage is often HDR. **Check each clip**; a library can mix HDR, SDR and Log.
For a normal (SDR) video, starting setup in Project Settings > Color Management:
- Color science: **DaVinci YRGB Color Managed**
- Automatic color management: **on**, Color processing mode: **SDR**
- Output: the SDR Rec.709 option

Then look at an HDR clip and an SDR clip. Neither should be washed out or blown out. If one is wrong, set that
clip's Input Color Space. Never apply a second HDR-to-SDR conversion on top. The automatic conversion strongly
compresses bright areas, so check skies and lights by eye.

Nodes, in order: 1 exposure and balance, 2 contrast and saturation, 3 skin or local fixes, 4 look. Save the finished grade as a
still so it can be reused. Fix one hero shot per location, match the rest to it, then add the look.

## 7. Depth and blur (Color page, Studio)

- **Depth Map**: add to a node and set Far and Near Limit until the subject separates. Turn the preview off. Right-click
  the node > **Use OFX Alpha**. Blur on the following node; use Invert if the wrong side blurs. Faster while adjusting, Better for the final.
- **Magic Mask**: click the subject, then track. Better for people than Depth Map.
- **Text behind a person**: clip on V1, title on V2, copy of the clip with a tracked person mask on V3.
- Check hair, hands and edges **in motion**. If they flicker, reduce the effect or change the shot.

### Fusion page in brief

Fusion builds effects and animation. A **node** is one step, like a station in a kitchen: a picture goes in, one thing happens, the result goes on. Lines show the order.

- **MediaIn** brings the clip, **MediaOut** returns it to the timeline. Nothing shows unless it reaches MediaOut.
- **Merge** puts a foreground over a background. Yellow input is the background, green is the foreground, blue is a mask.
- **Transform** moves and sizes. **Text+** writes. **Blur**, **Glow** and **Shadow** style. **Rectangle, Ellipse, Polygon** masks limit where a node works. **Tracker** and **Planar Tracker** follow movement.
- Keyframes set values over time; shape them in the **Spline** editor.
- Lower third: Background + Rectangle mask, merge Text+ over it, animate one Transform, merge over MediaIn.
- Text blur in: Text+ > Blur > Merge over MediaIn; keyframe blur high to 0 and Merge Blend 0 to 1.
- Label that follows something: track the object, connect the label's Merge centre to the tracker.
- Save a good one as a macro and use it from the Edit page as a title. Use the Edit page when it can already do the job.
- Fusion nodes build pictures; Color page nodes are colour steps. They are different graphs.

Eight full recipes are in `guide-resolve-1-...`. Most are untested on this Mac: build on a copy and look at the result.

## 8. Other workflows

- **Vertical version**: make the 1080 x 1920 timeline **straight after opening Resolve, before using Fusion**: resizing one after Fusion froze Resolve twice. Set Scaling to Fill, then **Smart Reframe** (Studio); before that it reported success and changed nothing. Check every shot.
- **Multicam**: sync angles by timecode or sound, then switch in the multicam viewer.
- **Collaboration**: bins and timelines lock to the person using them. Use Blackmagic Cloud or a shared library; do not
  put a live project database in iCloud Drive.
- **VR 180/360**: before importing, Project Settings > Master Settings > Immersive workflows > **Standard Immersive**.
  VR180 is 1:1, VR360 is 2:1. Needs footage from a suitable camera. Insta360 `.insv` files go through Insta360 Studio first: see `camera-footage-prep`.
- **Slow playback**: generate proxies at half or quarter size. Turn proxies off for the final render.

## 9. If the person wants more automation

Start with the official connection. Consider `samuelgursky/davinci-resolve-mcp` only for a named missing feature; review
the current version first and test on a throwaway project. Avoid running two Resolve servers at once.

## Sources
Blackmagic release 8 Sept 2026 (21.1) and scripting change log 21.1; DaVinci Resolve 20.3 manual and Resolve 21 guide, read as a
rewritten third-party reference (LevyBytes/AI-SKILL-davinci-resolve); limits list in samuelgursky/davinci-resolve-mcp v11.7.0.
Rechecked 23 December 2026 against the 21.1 scripting definitions, release notes, a rewrite of the 20.3 manual and community tests; sources are in `resolve.md` and the two guides.
Rows marked tested, and the traps, come from `research/10-resolve/feature-coverage.md`: 21.1.1 and 21.2.2 on this Mac, generated clips. Other steps and calls are not yet tested there. Correct this file when real use disagrees with it.