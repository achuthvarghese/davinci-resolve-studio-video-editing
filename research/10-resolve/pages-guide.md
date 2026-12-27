# Resolve page by page

What Resolve is, and the Media, Cut, Edit and Photo pages.

## What Resolve is

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 1. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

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

## Media page

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 2. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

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

## Cut page

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 3. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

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

## Edit page

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 4. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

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

## By hand

*From `editing-craft/resolve.md`, section 4. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftresolvemd)*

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

## Photo page (new in 21)

*From `editing-craft/guide-resolve-2-sound-deliver-studio-tools.md`, section 4. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-2-sound-deliver-studio-toolsmd)*

**What it is.** A page for organising, correcting and exporting **still photos**. It shows no video. An **album** is a collection of photos.

**When it helps you.** Travel stills, thumbnails, or giving photos and video one look. Albums can also be opened on Color and used in Cut, Edit and Fusion.

**Steps.**
1. Open Photo > Import Media (also imports from Apple Photos or a Lightroom catalogue).
2. Put photos in an album. Keys **1–5** rate, **S** marks good, **X** rejects.
3. In the Inspector use Auto Balance, then Temp, Lift, Gamma, Gain, Contrast, Shadows, Highlights and Saturation. *Looks* adds a ready style.
4. Add an effect if wanted.
5. **Quick Export**, or Deliver for HEIF, JPEG, PNG or TIFF with exact sizes.

**Raw files** (unprocessed camera pictures) at launch: Canon CR3, Fujifilm RAF, Apple ProRAW, Nikon NEF, Sony ARW. **Tethering** (controlling a camera by cable) began with Canon and Sony; 21.1 added Fujifilm and Leica. Tethering is Studio; the page itself is available in both editions.

*Common mistake:* a grade belongs to the **photo itself**, so changing it in one album changes it in every album. Duplicate first if you want two looks (?).

Sources: MAN `resolve-21/photo/`; N21; N211; ST.

---

## Learn in this order

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`, section 8. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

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

## Timeline set-up

*From `cinematic-terms/files_storyboard_editing_sound.md`, section 3. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsfiles_storyboard_editing_soundmd)*

**In short.** Choose the timeline frame rate before importing anything. It is the one decision that is hard to undo; resolution can be changed later.

**What the sources say**

- After media is imported, the project frame rate is locked, and clips at other rates are converted automatically. A reader adds that the **setting** matters, not the first clip, if you refuse the prompt offering to match it. [Doc; Dec 2024, Resolve 19 period] — [Larry Jordan](https://larryjordan.com/articles/the-importance-of-first-import-into-davinci-resolve/)
- A way round: a **new timeline** with *Use Project Settings* off can have its own rate. [Notes: speed-and-slow-motion.md]
- With *mixed frame rate format* set to **None**, clips are conformed to the timeline rate, so a 60 fps clip in a 24 timeline plays at changed speed. [Doc, 18.6] — [Manual](https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part177.htm)
- Slowest clean slow motion = timeline rate ÷ source rate: 60 in 30 is 50%; 120 in 24 is 20%. [Arithmetic; Notes]
- Compound clips, nested timelines, takes and Fusion clips worked. [Tested]
- Sound sync by waveform found a 2-second offset exactly. A multicam clip was created and placed; switching angles was not tried. [Tested]
- **Sync Bin** (Cut page) needs a shared timecode and a different **Camera #** for each camera, set in the Metadata Editor. Without shared timecode: *Sync Clips Window* icon > Timecode, Audio, In Point or Out Point > **Sync** > **Save Sync**. Sync by audio needs the same sound clearly recorded on each clip. [Doc, 18.6] — [Manual](https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part702.htm)
- **Source Tape** now works on the Edit page: choose a bin, click its icon at the upper right of the Source Viewer, or **Shift-Q**. [Doc, 20 guide p. 54] — [20 guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf)
- 21: multicam clips can keep all audio tracks of every angle and use the full length of clips when created (p. 72). [Doc, contents list] — [21 guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf)
- 21.1: multicams can be **split at timecode gaps**, useful for cameras that stop and start. [Doc] — [Newsshooter 21.1](https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/)
- 20 added a screen layout for vertical video. [Doc] — [Blackmagic 20.0 notes](https://www.blackmagicdesign.com/us/support/content/readme/a6e2bbb59c294d728d131fa21d18676b)
- **Trap:** changing a timeline's size after Fusion had been used froze Resolve twice. Make vertical timelines first, straight after opening. Smart Reframe worked only after Scaling was set to **Fill**. [Tested] — feature-coverage.md

**Advice and working**

**Which frame rate?** [Judgement]

| Situation | Choose |
|---|---|
| Phones and action camera mostly at 30 or 60 | 29.97/30 |
| Film-like travel piece with planned slow motion | 23.976/24 |
| Filmed at 25 or 50, or under 50 Hz lamps | 25 |
| Sport or fast action, smooth look | 59.94/60 |

- Set all four cameras to the same family (30/60/120, or 25/50/100, or 24/120). Mixing them gives uneven motion.
- Resolution: 3840 x 2160 for wide. For vertical, a separate 1080 x 1920 or 2160 x 3840 timeline. Finish the wide version first, unless vertical is the main one.
- Names: `T_wide_v01`, `T_vert_v01`. Duplicate before every big change.
- Track plan: V1 story, V2 cutaways, V3 effects and adjustment clips, V4 titles, subtitle track; A1-A2 speech, A3 camera sound, A4 ambience, A5 effects, A6-A7 music.
- **Multicam or not?** Use it only when two cameras filmed the same moment. For travel clips from different times, bins sorted by date are simpler.

**Not known**

- Whether 21.1.1 still refuses a project frame-rate change after import was not tested. Try it in a throwaway project.
- iPhone clips can have a variable frame rate. No Blackmagic statement on 21 behaviour was opened.
