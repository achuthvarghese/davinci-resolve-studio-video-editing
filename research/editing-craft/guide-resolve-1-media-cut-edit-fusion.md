# DaVinci Resolve Studio 21 guide, part 1: Media, Cut, Edit and Fusion

For version 21.1.1 on a Mac. Written 22 December 2026 from documents. **Nothing here was tried on a real machine.** Clip styles, colour grading and sound mixing are in other guides.

**How far to trust this**

- Most steps come from a third-party rewrite of Blackmagic's 20.3 manual and 21 New Features Guide [M], checked in places against Blackmagic's own version 18 manual [F18, P18]. The full 21 manual was not read, so a button may have moved.
- **[start]** marks a number I chose as a sensible starting point. It is not from a source. Adjust it by eye.
- **[unverified]** marks a claim with no source opened.
- Recipes are marked individually.

| Key | Source |
|---|---|
| M | https://github.com/LevyBytes/AI-SKILL-davinci-resolve/tree/main/references (folder names are given in each section) |
| F18 | https://raw.githubusercontent.com/ltbits/davinci-resolve-manuals/master/DR18/DR18-RM08-FusionFundamentals.pdf (Blackmagic manual, Fusion basics) |
| P18 | https://raw.githubusercontent.com/ltbits/davinci-resolve-manuals/master/DR18/DR18-RM09-FusionPageEffects.pdf (Blackmagic manual, every Fusion node) |
| STU | https://www.blackmagicdesign.com/products/davinciresolve/studio (official free and Studio comparison) |
| N211 | https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/ (21.1 changes) |

---

## 1. What Resolve is

DaVinci Resolve is one program that does importing, cutting, titles and effects, colour, sound and export. Each job has its own **page**, a full-screen workspace opened from the buttons at the bottom.

**Think of a kitchen.** Your video files are ingredients in the cupboard. The project is the recipe. Resolve never cuts the ingredients themselves; it only writes instructions. So a cut, crop or effect never damages your original file.

### How the parts fit together

```
Project library  (the shelf: holds many projects)
 └─ Project      (one film: settings, timelines, grades, titles)
     └─ Media Pool  (everything this project uses)
         ├─ Bins       (folders for clips)
         └─ Timelines  (the actual edits, one or many)
Your video files stay on the disk, outside all of this.
```

| Term | Plain meaning |
|---|---|
| Project library | A database file that stores your projects. Formerly called the project database. It does **not** contain your video files |
| Project | All instructions for one piece of work |
| Media Pool | The list of clips, sounds, pictures and timelines in this project |
| Bin | A folder inside the Media Pool |
| Clip | One piece of video, sound or a picture |
| Timeline | A strip, read left to right, showing what plays and when |
| Track | One row of the timeline. V1, V2 are video; A1, A2 are audio. **Higher video tracks cover lower ones** |
| Playhead | The vertical line marking the frame you are looking at |
| Frame | One still picture. At 30 fps, 30 of them make a second |

**Two backups are needed.** Copy the video files, and also back up the library: Project Manager > open the Project Libraries sidebar > the "i" beside the library > **Back Up**. Turn on **Live Save** and **Project Backups** in User Preferences.

**Common mistake:** moving or renaming video files in Finder. Resolve then shows them as offline (missing). Move them back, or right-click the clips and choose **Relink Selected Clips**.

### The pages, in working order

| Page | Use it for |
|---|---|
| Photo | Still photographs; new in 21 |
| Media | Bringing in and organising files |
| Cut | A fast first version |
| Edit | Precise editing, titles, everyday effects |
| Fusion | Building effects and moving graphics from connected nodes |
| Color | Colour and light |
| Fairlight | Sound |
| Deliver | Export |

You may move back and forth at any time. The Media Pool and timeline are shared.

### Free or Studio?

Studio is the paid edition and you have it. The free one handles up to Ultra HD at 60 fps; Studio goes further and adds most AI tools [STU]. The list is in section 9.

**Before the first edit:** File > Project Settings. Set resolution and frame rate **before adding clips**, because the frame rate is awkward to change later [unverified].

*Sources: M `projects/`, `media/using-the-media-page/`, `resolve-21/photo/`; STU.*

---

## 2. Media page

**What it is:** the reception desk. You look through your disks, choose clips, and label them.

| Panel | What it does |
|---|---|
| Media Storage | Shows your disks. You can play a file here before importing it |
| Viewer | Plays the selected clip |
| Media Pool | What has been brought into the project |
| Metadata | Labels stored with a clip: scene, place, keywords |
| Audio panel | Sound levels and waveform |
| Clone Tool | Copies whole camera cards safely |

**Steps**

1. Copy the camera card to a disk. Never edit from the card.
2. In the Media Pool, right-click an empty area > **Add Bin**. Useful bins: `01 Timelines`, `02 Video`, `03 Music`, `04 Voice`, `05 Graphics`.
3. Drag clips from Media Storage into a bin.
4. Add keywords such as "beach" or "drone" to the good clips.

**Special bins**

- **Smart Bin:** a folder that fills itself by rule, such as "keyword is drone". Show it from the Media Pool's three-dot menu.
- **Power Bin:** a folder visible in every project in the same library. Keep reusable titles, sounds and logos here.

**Sync separate sound:** select the camera clips and audio files, right-click > **Auto Sync Audio** > choose Waveform (matches by sound) or Timecode (matches by clock).

**Slow playback?** Right-click clips > **Generate Proxy Media**. A **proxy** is a small, light copy used while editing. Then Playback > Proxy Handling > **Prefer Proxies**. Choose Prefer Camera Originals to judge fine detail.

**Common mistake:** importing everything into one bin. Ten minutes of sorting saves hours.

New in 21.1: searches include sub-bins, and list-view text can be edited directly [N211].

*Sources: M `media/`, `performance/`; N211.*

---

## 3. Cut page

**What it is:** a simplified editing table for speed. It shows two timelines: the upper one is the whole film, the lower one is a close view around the playhead.

**When:** first assembly, quick social clips, or sorting through long footage. Move to Edit for detail; it is the same timeline.

**Source Tape** shows every clip in the current bin as one long tape. Scroll it instead of opening clips one by one.

| Button under the Media Pool | Effect |
|---|---|
| Smart Insert | Places the clip at the nearest cut and pushes the rest along |
| Append | Adds it to the end, wherever the playhead is |
| Ripple Overwrite | Replaces a clip; the timeline becomes longer or shorter to fit |
| Close Up | Adds the clip enlarged to about 150%, and tries to centre a face. Useful to fake a closer shot |
| Place on Top | Puts the clip on a higher track |
| Source Overwrite | Lays a synchronised camera angle over the matching moment |

**Steps**

1. Turn on Source Tape and play. Press **I** where the good part starts and **O** where it ends. These are the **In** and **Out points**.
2. Click Append. Repeat until the story is roughly there.
3. Drag clip edges to shorten them.

**Ripple** means that later clips move to close or open a gap. The main track ripples by default, but a **Ripple** control at the top left of the timeline turns that off.

**Common mistake:** dragging a clip on the main track and being surprised that everything moves. That is ripple working normally.

*Source: M `cut/`.*

---

## 4. Edit page

### 4.1 The panels

| Panel | Where | Purpose |
|---|---|---|
| Media Pool | top left | Your clips and timelines |
| Effects Library | left | Transitions, titles, generators, effects |
| Edit Index | left | A list of every cut and marker |
| Sound Library | left | Searchable sound effects |
| Source Viewer | centre left | The clip you are choosing from |
| Timeline Viewer | centre right | The film itself |
| Timeline toolbar | middle | Selection, Trim and Blade tools, snapping, link, volume |
| Timeline | bottom | Tracks and clips |
| Mixer | bottom right | Track volumes |
| Metadata | right | Labels |
| Inspector | right | Settings for the selected item |
| Keyframes | top bar | Opens the keyframe and curve editor |

Most panels are switched on and off from the bar across the top.

**Track buttons.** The padlock stops changes. The eye hides a video track. **M** mutes and **S** solos an audio track. The orange box (V1, A1) chooses where a new clip lands. **Auto Select** decides which tracks a command affects. Parts of the 20.3 text call this the Destination Track Selector, so check the tooltip.

### 4.2 Getting clips onto the timeline

1. Double-click a clip. It opens in the Source Viewer.
2. Press **I** and **O**.
3. Choose how it lands:

| Edit | Key | Everyday meaning |
|---|---|---|
| Insert | F9 | Push into the queue; everyone moves back |
| Overwrite | F10 | Tape over what is there |
| Replace | F11 | Swap one clip, keep the same length |
| Place on Top | F12 | Lay it on a track above |
| Ripple Overwrite | Shift-F10 | Swap, and adjust the length |
| Fit to Fill | Shift-F11 | Change its speed to fill the space |
| Append | Shift-F12 | Join the end |

On a Mac laptop, hold **fn** if F-keys change volume or brightness [unverified].

**Playback:** Space plays. **J**, **K**, **L** are back, stop, forward; press L again for faster.

### 4.3 Trimming

**Trim** means changing where a clip begins or ends. **Handles** are the unused frames beyond the visible part. No handles means nothing to extend.

Press **T** for the Trim tool and **A** to return to Selection.

| Trim | What changes | What stays | Do this |
|---|---|---|---|
| Ripple | One clip's length and the film's length | Order | T, drag one side of a cut |
| Roll | The moment of the cut | Film length | T, drag the cut itself |
| Slip | Which part of the shot is seen | Position and length | T, drag the clip's upper middle |
| Slide | Where the clip sits; neighbours adjust | The clip's content | T, drag the clip's name bar |
| Resize | One edge, may leave a gap or cover a neighbour | Everything else | A, drag an edge |

**Which one?**

- Shot too long: ripple.
- Change comes too early: roll.
- Right length, wrong moment: slip.
- Right shot, wrong place between two others: slide.

Handy keys: **B** Blade tool; **Cmd-\\** split at the playhead; **,** and **.** nudge one frame; **V** select nearest cut; **E** extend it to the playhead; **Forward Delete** (fn-Delete on a laptop) remove and close the gap; **W** Dynamic Trim, where J, K and L trim while playing; **N** snapping; **Cmd-Z** undo.

**Linked Selection** (Cmd-Shift-L) keeps picture and sound together. Turn it off, or Option-click one part, to move only the sound cut. That is how J-cuts and L-cuts are made; see `cuts.md`.

**Common mistake:** rippling one track while another stays still, so sound drifts. Keep **Sync Lock** on for tracks that belong together.

### 4.4 Transitions

A **transition** is a short change from one clip to the next, such as a dissolve. Most need handles on both clips.

1. Click the cut. Press **Cmd-T**.
2. Drag its edge, or press **Cmd-D**, to change the length.
3. Select it and adjust it in the Inspector.
4. Right-click > **Create Transition Preset** to keep it.

Right-click an ordinary dissolve > **Convert to Fusion Cross Dissolve**, then **Open in Fusion Page**, to build your own. Recipe 7 uses this. Transitions work on adjustment clips from 21.1 [N211].

**Common mistake:** clicking **Trim Clips** when Resolve warns about handles. It shortens your shots. Usually use a plain cut or a shorter transition.

### 4.5 The Inspector

The **Inspector** is the settings panel for whatever is selected. Video tab, main groups:

| Group | Use |
|---|---|
| Transform | Zoom, position, rotation, tilt in space (Pitch, Yaw), flip |
| Smart Reframe (Studio) | Turns wide video into vertical by following a subject |
| Cropping | Cuts off edges; softness blurs the edge |
| Dynamic Zoom | Slow push in or out between two boxes |
| Composite | Opacity (see-through amount) and blend mode |
| Speed Change | Speed, reverse, freeze |
| Stabilization | Reduces shake |
| Lens Correction | Straightens wide-angle bending |
| Retime and Scaling | How in-between frames and size changes are made |

The dot switches a group on or off. The curved arrow resets it. Other tabs are Audio, Effects, Transition, Image and File. **Inspector presets** arrived in 21.1 [N211].

Copy settings to other clips: Cmd-C, select the others, **Option-V** (Paste Attributes), tick what you want.

### 4.6 Speed and retime

**Retime** means changing playback speed.

- **Whole clip:** right-click > **Change Clip Speed**. 50% is half speed. Tick **Ripple Sequence** if later clips should move.
- **Speed ramp** (speed changes within one shot): Cmd-R > playhead at the start > speed menu > **Add Speed Point** > add another at the end > drag the **top** handle for speed, the **bottom** handle for position.
- **Smooth it:** open the retime curve and ease the points. In 21, retime uses the same easing tools as other keyframes.
- **Freeze:** Shift-R turns the **whole clip** into the frame under the playhead. To freeze only one moment, split the clip first, or use Freeze Frame in the Cmd-R speed menu.

| Process | Result |
|---|---|
| Nearest | Repeats or drops frames; can stutter |
| Frame Blend | Mixes neighbours; soft |
| Optical Flow | Invents frames from movement; may smear |
| Speed Warp (Studio) | AI version; slow, often cleanest |

**Common mistake:** 25% slow motion from 30 fps footage. There are not enough real frames. `cuts.md` has the limits table.

### 4.7 Keyframes

A **keyframe** is a pin saying "at this moment, this value". Give two pins and Resolve fills in the movement.

1. Playhead at the start. Set Zoom to 1.00. Click the **diamond** beside it; it turns orange.
2. Move 3 seconds later. Set Zoom to 1.10 [start]. A second keyframe appears.
3. Open **Keyframes**. Select both and choose **ease in and out**.

**Easing** makes movement start and stop gently, like a car, rather than like a switch.

New in 21: edit keyframes on several clips together; keyframe Fusion titles and effects directly here; **Step** (jump), **Loop**, **Ping Pong** (back and forth), **Reverse** and a **Shape Box** for stretching a group.

**Common mistake:** changing a value with the playhead in the wrong place, which adds an unwanted third keyframe. Use the small arrows beside the diamond to land exactly on an existing one.

### 4.8 Titles and generators

Effects Library > Titles. Drag onto a track **above** the picture.

| Title | Choose it for |
|---|---|
| Text+ | Nearly everything. It is a Fusion title with full control |
| MultiText | Several separately styled pieces in one clip |
| Fusion titles | Ready-made animated designs |
| Basic Text | A quick plain word |

A **generator** creates a picture from nothing: Solid Color, gradients, or an empty **Fusion Composition** in which to build your own graphic.

Resolve 21 adds a font browser, spell check and emoji in Text+. It also accepts **Lottie** and **OGraf** animated graphics, which you drag in like clips.

**Common mistake:** text at the very edge. Turn on the viewer's **Safe Area** guides.

### 4.9 Effects and adjustment clips

An **effect** (Resolve FX) changes the look of a clip: blur, glow, shake. Drag it onto the clip and adjust it in Inspector > Effects.

An **adjustment clip** is an empty clear sheet laid over other clips. Any effect on it changes everything below, for as long as it lasts.

1. Effects Library > Toolbox > Effects > **Adjustment Clip**.
2. Drag it above several shots.
3. Add the effect to the sheet.

It accepts Inspector transforms, Resolve FX, Fusion effects and grades.

**Common mistake:** leaving titles below the sheet, so they are affected too. Put titles above it.

### 4.10 Compound clips, nested timelines, takes

- **Compound clip:** several clips packed into one parcel. Select > right-click > **New Compound Clip**. Use it to move or scale a finished section together. Right-click > **Open in Timeline** to change what is inside; **Decompose in Place** to unpack.
- **Nested timeline:** one timeline placed inside another. Good for reusing an intro.
- **Take Selector:** several versions of a shot in one place, so you can compare them. Right-click a clip > **Take Selector**, then drop alternatives in.

**Common mistake:** packing too early. Single clips are easier to trim.

### 4.11 Multicam

**Multicam** is one event filmed by several cameras, cut like live television.

1. Select all angles in the Media Pool > right-click > **Create Multicam Clip Using Selected Clips**.
2. Angle Sync: **Sound** if every camera recorded the same sound.
3. Put the new clip on a timeline. Set the Source Viewer to **Multicam**.
4. Play. Press **1**, **2**, **3** to cut to an angle.
5. Fix a wrong choice with **Option-1**, **2**, **3**. This changes the angle without a new cut.

To keep one good sound, choose **video only** below the multicam viewer first. 21 can also keep every audio track of all angles. **SmartSwitch** (Studio) picks the speaker automatically.

### 4.12 Subtitles

**By hand:** Effects Library > Titles > Subtitles, drag to the timeline. A subtitle track appears; type in the Inspector.

**From speech (Studio):** Timeline > AI Tools > **Create Subtitles from Audio** > language, characters per line > Create. Then read every line.

**Style once:** Inspector > **Track** tab changes them all. 21 adds find and replace, spell check and fades.

**Malayalam is not in the language list found.** Make those captions elsewhere, save an SRT (a plain text caption file) and import it by hand.

**Common mistake:** trusting automatic names of places. Correct them.

*Sources for section 4: M `edit/`, `timeline-effects/`, `resolve-21/editing/`; N211.*

---

## 5. Fusion page: understanding it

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

## 6. Fusion page: the nodes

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

### 6.2 Text+

Tabs: **Text** (words, font, size), **Layout** (point, frame, circle, path), **Transform** (move letters, words or lines), **Shading** (up to eight layers: fill, outline, shadow), **Image** (canvas size), **Settings**.

- **Write On:** reveals letters in turn. Keyframe **End** from 0 to 1. The Blackmagic manual says 1 to 0, which contradicts written tutorials and may be a mistake [conflict: P18; https://davinciresolveclub.com/davinci-resolve-text-plus-typewriter-effect.md].
- **Follower:** repeats one animation letter by letter. Right-click the text box > **Follower** > Modifiers tab. Values there do nothing until you **keyframe** them. Then set the Delay in the Timing tab.

### 6.3 Blur, glow and shadow

- **Blur:** softens. Blur Size is the strength. Lock X/Y off allows blur in one direction.
- **Directional Blur:** streaks along an angle.
- **Glow:** makes bright parts bleed light. Raise Threshold so that only bright areas glow; then set Glow Size.
- **Shadow:** a drop shadow made from alpha. Set Offset, Softness and Colour. Needs a picture with transparent areas. Common mistake: shadowing a full-frame clip, where the shadow has nowhere to appear.

### 6.4 Colour nodes

- **Brightness/Contrast:** quick gain, contrast, gamma, saturation. Good for matching a graphic.
- **Color Corrector:** separate control of shadows, midtones and highlights.

If edges of a cut-out turn dark or bright after correction, tick **Pre-Divide/Post-Multiply**. Grade the whole film on the Color page, not here.

### 6.5 Masks

A **mask** is a stencil: white areas are affected, black are not. Attach it to a node's **blue** input.

| Mask | Best for |
|---|---|
| Rectangle | Bars, screens, crops. Corner Radius rounds corners |
| Ellipse | Spotlights, faces |
| Polygon | Any shape; click points, click the first to close |
| B-Spline | Smooth organic shapes with fewer points |
| Magic Mask (Studio) | People and objects, found by clicking |

- **Soft Edge** feathers the border. **Invert** flips it. **Solid** off with **Border Width** gives an outline.
- Chain masks to combine them; choose Add or Subtract under Paint Mode.
- **A polygon animates itself.** Moving its points on another frame records a keyframe. That is **rotoscoping**: redrawing a mask as the subject moves.

**Magic Mask steps:** connect the clip to its orange input > view it > choose a clear frame > click the subject (blue point) > Option-click anything to remove > track forward and back > clean edges in the Matte tab. It is a node, not a mask shape, but its output may go into any blue input. Check hair, fingers and people crossing.

**Common mistake:** masking a Transform when you wanted to cut out the picture. Put the mask on the MediaIn or the Merge.

### 6.6 Tracking

**Tracking** follows something in the shot so that a graphic can stick to it.

**Tracker** follows one or more points.

1. Add it after MediaIn. Place the crosshair on a sharp, high-contrast detail.
2. Track forward (and back if you started in the middle).
3. Use the data in one of two ways:
   - Another node: right-click its **Center** > **Connect To > Tracker1: Offset Position**.
   - Inside the Tracker: Operation tab > **Match Move**; connect the graphic to green.

Studio uses **IntelliTrack**, an AI point tracker, by default. One point gives position; two or more can give rotation and size.

**Planar Tracker** follows a flat surface: sign, wall, phone, table.

1. Go to the frame where the surface is largest and squarest. Click **Set** for Reference Time.
2. Draw a shape **inside** the surface.
3. Motion Type **Perspective**, Tracker **Point**.
4. Track to the end and to the start.
5. Set Operation to **Steady** and play. The surface should stand still.
6. Set Operation to **Corner Pin** to attach a picture.

If it slips, try **Hybrid Point/Area** and mask anything passing in front.

**Create Planar Transform** makes a separate node carrying the movement. Use it to move a mask or paint with the surface.

**Common mistake:** changing the reference frame after tracking. It deletes the track.

### 6.7 Displace and Fast Noise

**Fast Noise** makes cloudy moving patterns: fog, smoke, water. **Seethe Rate** makes it move by itself.

**Displace** pushes pixels around using a second picture as a map: main picture to orange, Fast Noise to green. Small values give heat haze or water; large ones tear the picture. Start near zero.

### 6.8 Particles

A **particle system** creates many small moving things: snow, dust, sparks. The minimum is two nodes:

```
pEmitter1 ──► pRender1 ──► Merge1 (green)
```

**pEmitter** gives birth to them: Number, Lifespan, Velocity, Style, Region. **pRender** turns them into a picture; it starts in 3D, so set Output Mode to **2D** for a simple overlay. Forces such as pTurbulence sit between them.

**Common mistake:** jumping around the timeline. Particles depend on earlier frames, so play from the start.

### 6.9 3D

Fusion's 3D is a small film set. Flat pictures stand in space and a camera films them.

| Node | Role |
|---|---|
| Image Plane 3D | A picture on a board |
| Text 3D | Solid letters; Extrusion Depth makes them thick |
| Shape 3D | Cube, sphere, cylinder |
| Camera 3D | The camera: position, angle of view |
| Merge 3D | The room where everything meets |
| Renderer 3D | Takes the photograph: turns 3D back into 2D |

```
picture ──► ImagePlane3D1 ─┐
Text3D1 ───────────────────┼─► Merge3D1 ──► Renderer3D1 ──► MediaOut1
Camera3D1 ─────────────────┘
```

Rules: 3D nodes cannot connect directly to a normal Merge; **Renderer 3D must stand between**. In the Renderer, choose your Camera. If you use lights, turn lighting on in the Renderer.

**Camera Tracker** works out how the real camera moved, so 3D text can stand on a street. It needs a camera that travels, not only turns.

### 6.10 Keyframes and Spline editor

Click the diamond beside a value in the Inspector. Two editors help:

- **Keyframes editor:** when things happen, shown as bars. Drag to re-time.
- **Spline editor:** how they happen, shown as curves. Steep is fast, flat is still.

In Spline: tick the value on the left > select points > **Shift-S** smooth, **Shift-L** straight, **T** for easing numbers, comma and full stop to nudge (21). Both editors can open in their own window in 21.

**Common mistake:** a smoothed curve that swings past the final value. Shorten the handles.

### 6.11 Modifiers and expressions

A **modifier** drives a value automatically. Right-click the value > **Modify With**.

| Modifier | Effect |
|---|---|
| Shake / Perturb | Random movement |
| Anim Curves | Animates across the clip's length and stretches with it |
| Keyframe Stretcher | Keeps start and end animation when a title changes length |
| XY Path | Splits position into separate X and Y |
| Fairlight Animator (21) | Moves with sound level |

An **expression** is a small formula. Double-click a value, or right-click > **Expression**, then type:

- `sin(time/20)/2+.5` pulses smoothly between 0 and 1.
- `Point(Text1.Center.X, Text1.Center.Y-.1)` keeps something just below Text1.

Drag the **+** beside an expression onto another value to link them. This is called pick whipping.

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

## 7. Eight node recipes

Assume a 1920x1080, 30 fps timeline. **(O)** orange, **(G)** green, **(B)** blue input. Numbers are [start] unless a source is named.

### Recipe 1. Animated lower third

[built from documented tools, untested]

A **lower third** is a name or place strip low in the picture.

```
Rectangle1 ─►(B) Background1 ─►(O) Merge1 ─►(G) Merge2 ─► MediaOut1
                      Text1 ─►(G) Merge1        ▲
MediaIn1 ───────────────────────────────►(O) Merge2
```

1. Background1: bar colour. Rectangle1: Height 0.09, Corner Radius 0.2.
2. Frame 0: Rectangle1 **Width 0**. Frame 15: **Width 0.34**. Smooth in Spline.
3. The rectangle grows from its middle. To grow from the left, give its Center this expression: `Point(0.06 + Rectangle1.Width/2, 0.16)`.
4. Text1: size 0.045, positioned over the bar. In **Merge1**, Blend 0 at frame 8, 1 at frame 18.
5. Exit: repeat the values in reverse over the last 15 frames.

**Check:** the text is never on screen without its bar. For a template, add Keyframe Stretcher to both animated values.

### Recipe 2. Text behind a person

[from source: https://davinciresolveclub.com/davinci-resolve-text-behind-person.md]

The person is placed on top of the text a second time.

```
MediaIn1 ─►(O) Merge1 ─►(O) Merge2 ─► MediaOut1
Text1 ───►(G) Merge1        ▲ ▲
MediaIn1 ──────────────►(G)─┘ │
MediaIn1 ─► MagicMask1 ─►(B)──┘
```

1. Build Merge1 first: the text covers the person.
2. Draw a second pipe from MediaIn1 to Merge2 green.
3. MagicMask1: click the person, track both directions, connect to Merge2 **blue**.
4. Text1: large and bold, 1 or 2 short words, size 0.25 [start].

Without Magic Mask, use an animated Polygon. **Check:** play at full size and watch hair and hands. Keep enough letters visible to read the word.

### Recipe 3. Text that blurs in and out

[built from documented tools, untested]

```
MediaIn1 ───────────────►(O) Merge1 ─► MediaOut1
Text1 ─► Blur1 ─────────►(G) Merge1
```

| Frame | Blur1 Blur Size | Merge1 Blend |
|---|---|---|
| 0 | 40 | 0 |
| 12 | 0 | 1 |
| end − 12 | 0 | 1 |
| end | 40 | 0 |

Smooth all points. For a drift, key Text1 Center Y from 0.48 to 0.50 over the same 12 frames.

**Letter by letter:** remove Blur1. Right-click Styled Text > **Follower** > Modifiers. In Shading, key Opacity 0 to 1 and Softness X and Y from 20 to 0. In Timing, set delay to 1 or 2 frames between characters. The Follower method is documented; these values are not.

### Recipe 4. Picture parallax from a photo

[built from documented tools, untested]

**Parallax** means near things move more than far things. It makes a still photo feel deep.

```
MediaIn1 ─► Paint1 ─► ImagePlane3D1 (far) ─┐
MediaIn2 ─► ImagePlane3D2 (near) ──────────┼─► Merge3D1 ─► Renderer3D1 ─► MediaOut1
  ▲(B) Polygon1 around the person          │
Camera3D1 ─────────────────────────────────┘
```

1. MediaIn2 is the same photo, dragged in from the Media Pool. Polygon1 cuts out the person; Soft Edge 0.002.
2. Paint1: use the Clone brush to paint the person **out**. Otherwise a ghost remains behind.
3. ImagePlane3D2: Z = 0. Camera3D1: move back along Z until the photo fills the frame. Call this distance **D**.
4. ImagePlane3D1: Z = −0.5. To look the same size, set Scale to **(D + 0.5) / D**, then add a few percent to hide edges.
5. Camera X: −0.03 to 0.03 over 4 seconds, smoothed. Keep it small.
6. Renderer3D1: choose Camera3D1; image size 1920x1080.

**Check:** no empty edges, no stretched face. If edges look wrong, change the Renderer's Transparency setting.

### Recipe 5. Animated map route

[from source: https://readray.ai/en/notes/map-animation-20260119/davinci-resolve-animated-travel-map] This is an automatic summary of a video made for 18.5. The Write On control is confirmed in M `fusion/paint/`.

```
MediaIn1 (map) ─► Paint1 ─► Transform1 ─► MediaOut1
```

1. Use a map you may legally publish, and show the credit it requires.
2. Paint1: choose **Polyline Stroke**. Click along the route and bend it with the handles.
3. Brush Controls: colour, size about 0.006 [start], softness low. Larger spacing (about 2) makes dots.
4. Stroke Controls > **Write On**: frame 0, End **0**; frame 90, End **1**.
5. Moving dot: copy the stroke, spacing 0. Start of clip: End 0.001. End of clip: Start 0.999.
6. Labels: Text+ and a Merge for each, before Transform1. Blend 0 to 1 when the line arrives.
7. Transform1: Size 1.0 to 1.15 for a slow push, added by me.

The existing `python/route_title.py` makes the same kind of route line outside Resolve.

### Recipe 6. Screen replacement and tracked label

**6a. Replace a phone or television screen**

[from source: M `fusion-nodes/tracking-nodes/planar-tracker-node-steady-mode.md`; same method in P18, Tracker Nodes]

```
MediaIn1 (shot) ──────►(O) PlanarTracker1 ─► MediaOut1
MediaIn2 (new screen) ►(Corner Pin 1) PlanarTracker1
```

1. Track the screen as in 6.6, with Motion Type Perspective.
2. Operation > **Corner Pin**. Connect MediaIn2 to the Corner Pin 1 input.
3. On the reference frame, drag the four corners onto the screen.
4. Merge Mode: **FG over BG**.
5. Finger crossing the screen: place the original hand on top with another Merge and mask, as in recipe 2.

**Check:** zoom to 200% and watch one corner. Slightly soften or darken the new picture to match.

**6b. Label that follows an object**

[built from documented tools, untested]

```
MediaIn1 ─► Tracker1                (side branch, supplies movement only)
MediaIn1 ─►(O) Merge1 ─► MediaOut1
Text1 ───►(G) Merge1
```

Track a clear detail. Right-click **Merge1 Center > Connect To > Tracker1: Offset Position**. Move the label off the object with the **Tracker Offset** button above the viewer, or by moving Text1's own Center.

### Recipe 7. Zoom and whip transition

**7a. Zoom**

[from source: M `fusion-nodes/modifiers/anim-curves-and-bezier-spline.md`, for the method. My values are untested.]

```
MediaIn1 ─► Transform1 ─► Dissolve (existing) ─► MediaOut1
MediaIn2 ─► Transform2 ─► Dissolve (existing)
```

1. On the cut add a 12-frame Cross Dissolve. Right-click > **Convert to Fusion Cross Dissolve**, then **Open in Fusion Page**.
2. Insert a Transform after each MediaIn. Keep the existing dissolve node.
3. On each **Size**: right-click > Modify With > **Anim Curves**. Source: Transition. Curve: Easing.

| Node | Offset | Scale | Resulting Size |
|---|---|---|---|
| Transform1 | 1.0 | 1.0 | 1 to 2 |
| Transform2 | 0.5 | 0.5 | 0.5 to 1 |

4. Use matching ease In and Out, so that speed peaks in the middle.
5. Both Transforms: Edges **Mirror**. Settings > Motion Blur on, Quality 6, Shutter Angle 180.

**7b. Whip (slide with blur)**

[built from documented tools, untested]

Replace the dissolve with a Merge: Transform1 to orange, Transform2 to green. On each Center: Modify With > **XY Path**, then put Anim Curves on **X**. Transform1: Offset 0.5, Scale −1. Transform2: Offset 1.5, Scale −1. Edges **Canvas** on both. Motion Blur Quality 10, Shutter Angle 270.

**Check:** both pictures travel the same way. Step through frame by frame for gaps. Add a soft whoosh. Save as a transition template.

### Recipe 8. Picture-in-picture with shadow

[built from documented tools, untested]

A **picture-in-picture** is a small video over a larger one.

```
MediaIn1 (main) ─────────────────────────►(O) Merge1 ─► MediaOut1
MediaIn2 (small) ─► Transform1 ─► Shadow1 ─►(G) Merge1
   ▲(B) Rectangle1
```

1. Stack both clips on the timeline and make a **Fusion clip**, so both have the same size.
2. Rectangle1 on MediaIn2: Width 1, Height 1, Corner Radius 0.08.
3. Transform1: Size 0.30, Center 0.81, 0.80. Edges **Canvas**.
4. Shadow1 **after** Transform1, so there is empty space for it: Softness 0.02, dark colour, alpha 0.5, offset slightly down and right.
5. Entrance: Transform1 Size 0 to 0.30 over 10 frames, smoothed.

For a plain box, the Edit page is quicker: V2, Zoom 0.30, change Position.

---

## 8. Learn in this order

Use short copies of your own clips in a project named `practice`.

1. **Import and sort (15 min).** Ten clips, four bins, keywords on three. *Done when you can find any clip in five seconds.*
2. **Thirty-second film (30 min).** Cut page, Source Tape, Append only.
3. **Four trims (20 min).** On the Edit page, use ripple, roll, slip and slide once each. Say aloud what changed.
4. **Sound leads picture (15 min).** Move one sound cut half a second earlier than its picture.
5. **Movement (20 min).** One eased zoom with keyframes, one speed ramp, one adjustment clip.
6. **First nodes (20 min).** MediaIn > Blur > MediaOut. Add a mask. Then add Text+ with a Merge. Swap orange and green to see why it matters.
7. **Recipe 3, then recipe 1 (45 min).** Save the lower third to a Power Bin, then as a template.
8. **Recipe 2 or 6b, then recipe 5 (60 min).** Finish with a 20-second travel clip: route, tracked place name, three shots.

Leave 3D and particles until these feel ordinary.

---

## 9. What is Studio only

| Area | Studio only | Source |
|---|---|---|
| Format | Above Ultra HD, above 60 fps, several GPUs | STU |
| Edit | Smart Reframe, Speed Warp, Super Scale, transcription, text-based editing, IntelliScript, speaker detection, subtitles from audio, animated subtitles, Multicam SmartSwitch | M; STU |
| Tracking and masks | Magic Mask (STU lists it among the AI engine features, which it calls exclusive), IntelliTrack | STU; M `resolve-fx/` |
| Effects | Over 45 extra Resolve FX, including Lens Blur, Motion Blur, Motion Trails, Film Grain, Film Look Creator, Camera Shake, Depth Map, Relight, Warper, Face Refinement, Dehaze | M `resolve-fx/`; STU |
| Automation | Python and Lua scripting; the Claude connection | STU, N211, `resolve.md` |

Not marked Studio only in the pages read: ordinary Fusion nodes, Text+, masks, Planar Tracker, 3D, particles, macros, multicam and adjustment clips. No complete official list for 21.1.1 was found. The free edition marks results from paid effects with a watermark [unverified].

---

## 10. Glossary

Section 1 covers project, library, bin, clip, timeline, track, playhead and frame. Tools are explained where they appear: Edit page tools in section 4, Fusion tools in sections 5 and 6.

| Word | Meaning |
|---|---|
| Alpha | Layer that stores transparency |
| Cache | Pictures prepared in advance for smooth playback |
| Comp | A Fusion node diagram |
| Compositing | Combining pictures into one |
| Corner pin | Fitting a picture to four corners |
| Easing | Gentle start and stop |
| Handles | Spare frames beyond a cut |
| In / Out | Chosen start and end |
| Keyframe | A value pinned to a moment |
| Mask / matte | Stencil limiting an effect |
| Motion blur | Natural streak on moving things |
| Node | One box, one job |
| Parallax | Near moves more than far |
| Proxy | Light copy for easy editing |
| Render | Calculate the final picture |
| Ripple | Later clips move to fit |
| Rotoscoping | Redrawing a mask as things move |
| Spline | A curve, for shapes or animation |

---

## 11. Corrections to `resolve.md`, and what still needs checking

**Corrections**

1. "Its main track **always** ripples" (Cut page) is wrong. It ripples by default and can be switched off [M `cut/trimming-in-the-cut-page/`].
2. **B** as Blade is no longer unverified. The 20.3 rewrite lists B as the Razor tool and Cmd-\\ as Split Clip [M `edit/`].
3. "Freeze: Shift-R on the frame" needs a warning: the **whole clip** freezes [M `timeline-effects/speed-effects/`].
4. Templates: 21 adds **Save to Edit Template** in the Macro Editor, so choosing the folder by hand should not be needed [M `resolve-21/compositing/`].
5. Audio Assistant and Music Editor were "edition unclear". The 20.3 rewrite marks both Studio only [M `edit/working-with-audio-in-the-edit-page/`].
6. Its mask-wipe and whip recipes stay unverified. Recipe 7 gives a documented method for custom transitions.

`cuts.md` had no error that affects this guide.

**Check on the Mac first**

- Text+ Write On direction.
- Default keys, in case the keyboard map was changed.
- Whether Save to Edit Template works without a restart.
- Recipes 1, 3, 4, 6b, 7b and 8: exact numbers.
- Shadow and Rectangle control ranges, and the expression in recipe 1.
