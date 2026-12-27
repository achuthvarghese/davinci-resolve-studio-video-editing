# Fusion

Nodes explained, the building blocks and the recipes.

## Fusion page: understanding it

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 5. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

### 5.1 What is a node?

A **node** is a box that does one job to a picture and passes it on.

**Everyday comparison: making tea.** Water goes to the kettle, then to the pot with tea, then milk is added, then it is poured into the cup. Each station does one thing. Swap the milk station and nothing else changes. The order matters: adding milk before boiling gives a different result.

In Fusion the ingredient is a picture, and pipes carry it between stations. The whole diagram is a **composition**, or **comp**. The area where you draw it is the **Node Editor**, also called the Flow.

```
MediaIn1 ──► Blur1 ──► MediaOut1
(your clip)  (one job)  (back to the timeline)
```

Read it by following the pipes, normally left to right. Where a box sits on screen makes no difference; only the pipes count.

### 5.2 The screen

| Area | Use |
|---|---|
| Two viewers | Look at two different stages. Select a node, press **1** for left or **2** for right |
| Toolbar | Common nodes to click |
| Node Editor | Boxes and pipes |
| Inspector | Settings of the selected node |
| Keyframes / Spline | Timing of animation |
| Effects Library | Every node |

**Add a node:** select the one it should follow, press **Shift-Space**, type its name, press Return. It is placed straight into the pipe.

**Switch a node off to compare:** select it, press **Cmd-P**.

### 5.3 Pipe colours

| Triangle | Meaning |
|---|---|
| Orange (sometimes yellow) | Main or background picture |
| Green | Foreground or second picture |
| Blue | Mask: where the job happens |
| Grey or white | Special mattes, on certain nodes |
| Small square | Output |

### 5.4 Alpha: the transparency channel

**Alpha** is an invisible fourth layer that says how solid each point is: white is solid, black is see-through. Text+ has alpha, so only the letters cover the video. An ordinary phone clip has solid alpha everywhere, so it hides everything below until you mask it. Click in a viewer and press **C** to switch between colour and alpha.

### 5.5 Coordinates

Fusion measures position from 0 to 1. The centre is **0.5, 0.5**; bottom left is 0, 0; top right is 1, 1. This stays true at any resolution.

### 5.6 Layers or nodes?

| Edit page | Fusion page |
|---|---|
| Tracks stacked upwards | Pictures joined with Merge nodes |
| V2 covers V1 | Green covers orange |
| Effects hidden in the Inspector | Every step visible |
| Best up to two or three layers | Best when layers interact |

Three tracks become two Merges:

```
V1 ──► Merge1 (orange)
V2 ──► Merge1 (green) ──► Merge2 (orange)
V3 ─────────────────────► Merge2 (green) ──► MediaOut1
```

### 5.7 Three ways into Fusion

| Way | What happens | Use it for |
|---|---|---|
| **Fusion composition on a clip:** playhead on clip, open Fusion | Only the top visible clip comes in, at its **own** resolution. The effect lives in that clip | Work on one shot |
| **Fusion clip:** select stacked clips > right-click > New Fusion Clip | All layers arrive, already merged, at **timeline** resolution | Several timed layers |
| **Fusion Composition generator** | Empty canvas | Titles and maps |

A fourth, the **Referenced Composition**, shares one comp between many clips. Change it once and all change.

**Trap:** a 4K clip in a Fusion clip on an HD timeline is reduced to HD, so later zooms lose detail. To keep 4K, open one clip and drag the others in from the Media Pool.

**Order of work:** the Fusion page is processed **before** Edit page transforms and stabilisation. So a stabilised clip still shakes in Fusion.

*Sources for section 5: F18 chapters 63 to 67, 78, 79; M `fusion/`. Keys are from the 20.3 rewrite, not checked in 21.*

---

## Fusion page: the nodes

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 6. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

### 6.1 In, out and joining

**MediaIn** brings a clip in. 21 shows the clip's name instead of a number. **MediaOut** sends the result back. Common mistake: finishing a tree but not connecting it to MediaOut, so nothing changes on the timeline.

**Merge** puts one picture over another.

- **Orange = background, green = foreground.** Connect orange first. With only green connected, there is no output.
- The **background decides the output size**.
- **Center**, **Size**, **Angle** move the foreground only. **Blend** is its opacity.
- **Apply Mode** is the mixing method. Normal for most things, Screen for light on black.
- Wrong way round? Select it, press **Cmd-T** to swap.

**MultiMerge** joins many layers in one node with a list, like tracks.

**Transform** moves, scales and turns a picture. **Edges > Mirror** fills empty borders with a reflection. Use a chain of Transforms freely; neighbouring ones are combined to save quality.

**Background** makes a plain colour or gradient. Alpha at 0 makes an empty transparent canvas, the usual start for graphics.

### 6.12 Macros and templates

A **macro** is a group of nodes saved as one, showing only the controls you choose. Saved in the right place, it becomes a title, effect or transition on the Edit page.

1. Build it. Select the nodes. For a **title**, leave MediaIn and MediaOut out. For a **transition**, include both MediaIns and MediaOut.
2. Right-click > **Macro > Create Macro**.
3. Tick only useful controls: Styled Text, Font, Size, Colour.
4. In 21: Macro Editor's three-dot menu > **Save to Edit Template** > Title, Generator, Effect or Transition.
5. Look in the Effects Library. If it is missing, restart Resolve.

Mac folder: `~/Library/Application Support/Blackmagic Design/DaVinci Resolve/Fusion/Templates/Edit/` then `Titles`, `Effects`, `Generators` or `Transitions`. A **.drfx** file bundles several for another computer.

**Common mistake:** ordinary keyframes in a template. If the title is lengthened, the exit happens too early. Add **Anim Curves** or **Keyframe Stretcher** first.

**Quick alternative:** drag a finished Text+ clip into a Power Bin. Simple and reliable.

### 6.13 Performance

- Fusion does not always play in real time. The first pass draws frames into memory; a **green line** marks ready frames.
- Right-click beside the playback controls: turn off **HiQ** and **MB** (motion blur), or turn on **Prx**, while building.
- Work on a short range by dragging the yellow render-range marks.
- Project Settings > Fusion > **Downscale Timeline Resolution for Timeline Clip Compositions** helps 4K clips on an HD timeline [exact wording may differ in 21].
- Playback > **Render Cache > Smart** prepares Fusion clips in the background.
- When finished: right-click the clip on the Edit page > **Render in Place**, with Fusion included. **Decompose to Original** brings the nodes back.
- Costly nodes: Magic Mask, Planar Tracker, 3D with soft shadows, many particles, large blurs, motion blur.

*Sources for section 6: P18 (chapters by node type), F18 chapters 68, 71, 72, 74, 80, 82, 83, 85, 87; M `fusion/`, `fusion-nodes/`, `resolve-21/compositing/`; N211.*

---

## Eight node recipes

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 7. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

The recipes now sit with their topics: [1 lower third, 2 text behind a person, 3 blurred text](../04-text/text-animations.md#recipe-1-animated-lower-third), [4 parallax, 5 map route](../05-animation/maps-and-moving-photos.md#recipe-4-picture-parallax-from-a-photo), [6 tracking, 8 picture-in-picture](../06-effects-and-depth/effects-masks-and-depth.md#recipe-6-screen-replacement-and-tracked-label), [7 zoom and whip](../03-cuts-and-transitions/transitions.md#recipe-7-zoom-and-whip-transition). All but 6 were tested on 28 December 2026.

Assume a 1920x1080, 30 fps timeline. **(O)** orange, **(G)** green, **(B)** blue input. Numbers are [start] unless a source is named.

## Build paths in Resolve

*From `clips-and-motion/04-motion-resolve.md`, section 3. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion04-motion-resolvemd)*
