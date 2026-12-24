---
name: resolve-edit-automation
description: Edit in DaVinci Resolve Studio on a Mac, by hand or through Claude's Resolve connection. Use for importing, trimming, rearranging, transitions, audio, titles, grading, depth effects and first cuts.
---

# DaVinci Resolve: editing and automation

Written for **DaVinci Resolve Studio 21.1.1 on macOS**. Read the real version first; what scripts can do
changes between small updates. For creative choices use `video-editing-craft`; for export use `video-formats-delivery`.

## 1. Safety rules

1. Work only in a project the person named. Say its name back before the first change.
2. **Never** move, rename, convert, overwrite or delete original media.
3. Duplicate the timeline before a large change. Name versions `v01`, `v02`.
4. Ask before deleting clips, timelines, grades or projects, and before any upload.
5. After every write, **read the result back**. Several Resolve calls return False or None with no reason,
   and some return True without changing the picture.
6. Check visual changes on an exported still, not on the return value.
7. If a feature cannot be scripted, say so and give the manual steps. Never pretend that it was done.

## 2. Connect Claude (once)

1. Install and sign in to the Claude desktop app, then quit it fully.
2. Open Resolve with a project open. Choose **File > Setup AI Assistants** and approve the installer.
3. Reopen Claude. Ask: "Which project is open in Resolve? Don't change anything."
4. If it fails: Resolve > Preferences > System > General > External scripting using > **Local**. Restart both.

If no Resolve tools are present in the session, do not claim to control Resolve. Give manual steps.

## 3. What can be scripted

| Task | 21.1.1 | Note |
|---|---|---|
| Import, bins, metadata, markers | Yes | |
| Build a timeline from in/out points | Yes | Main method for a first cut |
| Trim, split or move a clip already placed | No direct call | Rebuild that section from source ranges, or do by hand |
| Add a transition | Yes, new in 21.1 | Cross Dissolve community-tested; test others. Needs handles |
| Fades, constant speed | Yes, new in 21.1 | |
| Speed ramps | No | Retime curve, by hand |
| Position, zoom, crop, opacity | Yes | Existing keyframes can override a new value |
| Text+ titles | Yes | New titles usually land on V1; put them on their own timeline and nest that to choose a track |
| Fusion templates | Yes | Safest: person designs once, Claude reuses |
| LUT, CDL, copy a grade | Yes | Copying replaces the target's grade |
| Wheels, curves, qualifiers, windows | No | By hand, or apply a saved grade |
| Magic Mask | Partly | Person must click the subject first |
| Depth Map | Apply by hand, or test a saved grade | Not verified by script |
| Normalize audio | Yes, new in 21.1 | |
| Fairlight EQ and automation | No | By hand |
| Subtitles from speech | Yes | Text corrections by hand. Check whether the language is supported |
| Render | Yes | Read the queued job back before starting |

Later versions add more: 21.1.2 expands transition properties and node labels; 21.2.2 improves compound clips.
Not needed for a first video. Before any update, back up the project library and projects: a project opened
in a newer version may not open in an older one.

Some community guides, including part of `samuelgursky/davinci-resolve-mcp`, still say clip speed has no
script call. That was true before 21.1.

## 4. First-cut workflow

1. **Set up**: set timeline resolution and frame rate **before importing media**, then colour management (section 6).
2. **Import** into bins: `01 Video`, `02 Photos`, `03 Music`, `04 Graphics`, `05 Timelines`.
3. **Inventory**: list length, size, frame rate, orientation, HDR or SDR, date. Flag missing or odd files.
4. **Select**: mark best in/out ranges. Show the person the shortlist with reasons.
5. **Plan**: a short shot list with order, purpose and length. Get approval.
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

- **Ripple** changes a clip's length and moves everything after it.
- **Roll** moves the cut between two clips; total length stays the same.
- **Slip** changes which part of the clip is seen; its position stays the same.
- **Slide** moves the clip; its neighbours absorb the change.

**Rearrange**: hold **Cmd-Shift** and drag a clip to swap its place. A plain drag overwrites what it lands on.

**Transition**: select the cut, press **Cmd-T** (video and audio), **Option-T** (video only), **Shift-T** (audio only).
Default length is 1 second. If Resolve warns about missing handles, choose Skip and re-trim; "Trim Clips" shortens the shots.
To zoom: match the movement in both shots, or use a Fusion/Inspector zoom on each side of the cut.

**Audio**: drag the clip's volume line. Option-click the line to add points; use at least two for a change.
Drag the corner handles to fade. Right-click > **Normalize Audio Levels** to even out several clips.
For J- and L-cuts turn Linked Selection off (**Cmd-Shift-L**), roll only the audio edit, then turn it back on.

**Text**: Effects > Titles > drag **Text+** above the clip. Edit in the Inspector. Turn on safe-area guides in the Viewer.

**Slow zoom on photos**: Inspector > **Dynamic Zoom**, Ease In and Out. Use Swap to reverse it.

**Speed**: right-click > Change Clip Speed for constant speed. Retime Controls plus speed points for a ramp.

## 6. Colour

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

## 8. Other workflows

- **Vertical version**: duplicate the timeline, set 1080 x 1920, then **Smart Reframe** (Studio). Check every shot.
- **Multicam**: sync angles by timecode or sound, then switch in the multicam viewer.
- **Collaboration**: bins and timelines lock to the person using them. Use Blackmagic Cloud or a shared library; do not
  put a live project database in iCloud Drive.
- **VR 180/360**: before importing, Project Settings > Master Settings > Immersive workflows > **Standard Immersive**.
  VR180 is 1:1, VR360 is 2:1. Needs footage from a suitable camera.
- **Slow playback**: generate proxies at half or quarter size. Turn proxies off for the final render.

## 9. If the person wants more automation

Start with the official connection. Consider `samuelgursky/davinci-resolve-mcp` only for a named missing feature; review
the current version first and test on a throwaway project. Avoid running two Resolve servers at once.

## Sources
Blackmagic release 8 Sept 2026 (21.1) and scripting change log 21.1; DaVinci Resolve 20.3 manual and Resolve 21 guide, read as a
rewritten third-party reference (LevyBytes/AI-SKILL-davinci-resolve); limits list in samuelgursky/davinci-resolve-mcp v11.7.0.
Checked 23 December 2026. **Not yet tested on the person's own Mac.** Correct this file when real use disagrees with it.
