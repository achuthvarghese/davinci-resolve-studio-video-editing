# DaVinci Resolve Studio 21, part 2: sound, delivery, Studio tools and housekeeping

For a beginner on a Mac with version 21.1.1. Researched 22 December 2026 from documents only; **nothing here was tested in Resolve**.

**How sure is each statement?** Menu names and behaviour come from the sources named at the end of each section. **(J)** = editing judgement, adjust by ear or eye. **(?)** = not confirmed. "Studio" and "free" follow Blackmagic's own comparison table [ST]; you own Studio, so everything marked Studio is open to you.

| Key | Source |
|---|---|
| ST | [Blackmagic's Studio 21 feature table](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) (official) |
| MAN | [Rewrite of the 20.3 manual and the 21 New Features Guide](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/tree/main/references) (third party, faithful in spot checks; the 21 part describes the beta) |
| R19 / R20 / R2111 | Official notes for [19](https://www.blackmagicdesign.com/us/support/content/readme/cb45c8e75fcc459497f21ecbba3b0174), [20](https://www.blackmagicdesign.com/us/support/content/readme/b2ed24d7ddaf4ed9a639be3a63e7f484), [21.1.1](https://www.blackmagicdesign.com/support/content/readme/dfbb6e4233c144d1b328c109c7ebc11e) |
| N21 / N211 | Newsshooter on [21.0](https://www.newsshooter.com/2026/06/02/davinci-resolve-21-final-release/) and [21.1](https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/) |
| D2112 | [Digital Production on 21.1.2](https://digitalproduction.com/2026/10/27/davinci-resolve-21-1-2-ai-ograf-scripting.md) |

---

## 1. Fairlight page: sound

**Fairlight** is the page for recording, cleaning and mixing sound. Open it with the music-note button at the bottom. The same timeline appears there, with the sound tracks made large.

### 1.1 The six words you need

| Word | Plain meaning |
|---|---|
| Clip | One piece of sound on the timeline |
| Track | One horizontal row of clips; keep one kind of sound per track |
| Bus | A meeting point where several tracks are added together. "Bus 1" is normally the final mix |
| Mixer | The panel with one vertical strip per track and bus |
| Fader | The slider in a strip that sets that whole track's loudness |
| Meter | The moving bar that shows level. Red at the top means too loud |

**Set-up steps.** Name tracks and give each a colour. A simple plan (J): A1 speech, A2 voice-over, A3 natural sound, A4 effects, A5 music. For bigger projects, send all speech tracks to a "Dialogue" bus, all music to a "Music" bus, and both to Bus 1. Then one fader controls all speech.

**Mono or stereo?** Mono is one channel, stereo is left and right. Speech tracks should normally be mono, music tracks stereo. To fix a voice heard in one ear, select the clip, open Clip Attributes > Audio and choose the channel with sound, or add the **Stereo Fixer** effect.

**Folder tracks** (21) fold several tracks into one row: select tracks, right-click, **Add Tracks to New Folder**. The sound does not change.

*Common mistake:* leaving a track on Solo (hear only this) or Mute (silence this). Both affect the **exported file**, not only playback.

### 1.2 Clip effects and track effects

A **clip effect** changes one clip. A **track effect** changes everything on the row. The Inspector (settings panel) has **Clip Mode** and **Track Mode** buttons; look at the name shown at the top before you turn a control.

| Use a clip setting when | Use a track setting when |
|---|---|
| One shot was recorded differently | Every clip came from the same microphone |
| One word is too loud | The whole voice needs the same tone |

Each mixer strip holds up to six effects besides its built-in EQ and Dynamics. **Chain FX** (20) saves up to six effects as one reusable unit.

### 1.3 Recording a voice-over

The **Voiceover tool** (20) works on Cut and Edit and is the easiest way.

1. Put on headphones. Allow microphone access if macOS asks.
2. Move the playhead (the line showing the current time) to the start.
3. **Timeline > AI Tools > Record Voiceover**, or the microphone icon. (The manual also gives Timeline > Record Voiceover; the exact place may differ.)
4. Choose the microphone and the track. In the three-dot menu, turn on the 3-second countdown and *Mute Timeline Audio While Recording*.
5. Press record, speak, press again. A new take replaces the last one on the track, but every take stays in the Media Pool (the project's clip storage).

**Fairlight method**, for several microphones or layered takes: Fairlight > **Patch Input/Output** connects the microphone to a track; press **R** on that track (arm, meaning "ready to record"); press the round record button. *View > Show Audio Track Layers* shows older takes under the newest.

*Common mistake:* recording too loud. Peaks should stay well below the top (J: around −12 dBFS). A distorted recording cannot be repaired properly.

### 1.4 The tools, one by one

**EQ** (equaliser: turns low, middle or high tones up or down). *When:* boomy, thin or dull voice. *Steps:* double-click **EQ** on the strip; switch on Band 1 and choose High Pass (removes low rumble), about 80 Hz (J); cut a little near 200–400 Hz if boomy. The clip EQ grew to six bands in 20. *Mistake:* large boosts. Cut before you boost.

**Dynamics** (automatic loudness control) contains:
- **Compressor**: makes loud parts quieter so the voice is steadier. The manual gives 2.5:1 to 3:1 as common speech ratios. Lower the threshold until only loud words are touched.
- **Limiter**: a ceiling that sound cannot pass. Use it last, for rare peaks.
- **Gate/expander**: lowers the sound between words. Use lightly; it can cut word endings.

*Mistake:* so much compression that breaths and room noise jump up.

**De-Esser** softens sharp "s" sounds. **De-Hummer** reduces electrical hum. **Noise Reduction** reduces steady hiss. The manual marks Studio effects in its headings and does not mark these, so probably free (?).

**Voice Isolation** (AI that keeps the voice and removes other sound). **Studio**, since 18.1. *When:* noise hides words. *Steps:* select the clip > Inspector > Audio > Voice Isolation on; for a whole track use Track Mode. Start low. Blackmagic's guide says 70–80 usually sounds natural; 50 is an even blend. *Fails when:* the voice is distorted, or the sound you want is a crowd or music. It works on mono, stereo or dual-mono tracks, not on live input.

**Dialogue Leveler** (rides speech level up and down for you). **Free**, since 18.1. *Steps:* normalise first, switch on in Inspector > Audio, choose a preset. *Lift Soft Dialogue* is the most useful part. *Mistake:* expecting it to remove noise.

**Dialogue Separator** (separate volume for speech, background and room echo). **Studio**, 19. *When:* you want some of the place's sound, not none. The 20.3 manual says mono only: split stereo into two mono channels.

**Dialogue Matcher** (makes one voice clip sound like another in tone, level and echo). **Studio**, 20. *Steps:* right-click the good clip > AI Tools > Dialogue Matcher > **Capture Dialogue Profile**; right-click the other > **Apply Dialogue Profile**. *When:* a re-recorded line sounds pasted in. The simpler **EQ and Level Matcher** also arrived in 20; its edition is not listed (?).

**Ducker** (lowers music automatically when someone speaks). Since 19; not in Blackmagic's Studio list or marked Studio in the manual, so probably free (?). *Steps:* put it on the **music** track; under Source choose the speech track; Command-click for more voices. Manual **defaults**: Duck Amount 2.7 dB (2–5 suggested), Lookahead 15 ms, Rise 10 ms, Hold 150 ms, Recovery 750 ms. Lengthen Hold and Recovery if music pumps between words (J). *Mistake:* putting it on the voice track.

**Music Remixer** (splits a song into vocals, drums, bass, guitar, other). **Studio**, 19. *When:* singing fights with speech; mute Vocals. It does not change who owns the music.

**Music Editor** (changes a song's length without changing its speed). **Studio**, 20; improved in 21.1. *Steps:* select music > Inspector > Audio > **AI Music Editor** > type Target Length > **Adjust** > compare four versions. *Live Trim* lets you drag the edge. *Fails on:* slow, free or ambient music. The end may need your own fade, and the length can be slightly off.

**Beat detection** (marks the beats so cuts can snap to them). **Studio**, 20. *Steps:* right-click music > **Detect Music Beats**; turn on snapping (N). *Limit:* clear rhythm in 4/4 or 3/4 only. *Mistake:* cutting on every beat.

**IntelliCut** (removes silence, or puts each speaker on a separate track). **Studio**, 20. In Fairlight right-click > **Remove Silence**, or AI Tools > **Checkerboard to New Tracks**. On Edit: Clip > Audio Operations > **Ripple Delete Silence**. Red stripes show what will go. *Mistake:* a high threshold that eats soft words and natural pauses.

**Audio Assistant** (makes a whole first mix). **Studio**, 20. *Steps:* **duplicate the timeline**; Timeline > AI Tools > **Audio Assistant** > delivery standard > **Auto Mix**. It sorts and colours tracks, balances speech, applies cleaning where it thinks necessary, ducks music and sets final loudness. If it misreads a track, right-click the header > **Track Category** and run it again. *Mistake:* accepting it without listening.

### 1.5 Loudness

| Unit | Meaning |
|---|---|
| dBFS | Momentary level; 0 is the digital maximum |
| dBTP (true peak) | The highest point the played-back wave really reaches |
| LUFS | How loud it *feels* over time. "Integrated" = the whole video |

**Normalise** means moving a clip's volume to a target without changing its dynamics. Right-click > **Normalize Audio Levels**. *Independent* adjusts each clip separately; *Relative* moves the group together. Use it to even out speech clips. Do not normalise speech and music to the same number: the balance disappears.

**Measure the finished mix.**
1. Project Settings > Fairlight: set the target. It starts at −23 LUFS, a European TV level.
2. For online video use about **−14 LUFS integrated, true peak no higher than −1 dBTP**. This is a working habit, not a confirmed platform rule; see `sound.md`.
3. In the loudness meter press Reset and play the **whole** video.
4. Read *Integrated*. Too quiet: raise the bus. Peaks too high: use the limiter.

### 1.6 Automation

**Automation** is a volume (or other) change that Resolve remembers and repeats. For a beginner, clip keyframes are enough: **Option-click** the volume line to add points, then drag. In Fairlight, turn on the **Automation** button, choose Fader Level in the track header, and draw. To record moves, arm the track, play, and move the fader; it goes red while writing. The Edit page mixer cannot record automation.

*Mistake:* moving a fader later and seeing it jump back. Existing automation controls it. Use **Trim** mode or move the whole line.

### 1.7 Briefly: ADR, foley, sound library

- **ADR** (re-recording a line in time with the lips): the ADR panel holds a cue list, countdown beeps and star-rated takes. Free.
- **Foley** (performing sounds such as footsteps): the **Foley Sampler** plays sounds from a keyboard. The manual says it ships with Studio.
- **Sound Library** (a searchable list of effects): point it at a folder, search, then **Audition** in the timeline and Confirm or Cancel. Select a track first. Free.

Sources: MAN `fairlight/`, `edit/working-with-audio-in-the-edit-page/`, `resolve-21/audio/`; ST; R19; R20; [18.1 release](https://www.blackmagicdesign.com/media/partial/release/20221111-01).

---

## 2. Two beginner mixes

Numbers are starting points (J). Fuller evidence is in `sound.md`.

### A. Speech video (talking, tutorial, narration)

1. Finish the picture edit. Duplicate the timeline and name it "mix".
2. Put speech, natural sound, effects and music on separate tracks. Mute all but speech.
3. Listen once with headphones. Mark bad noises and missing words.
4. Select speech clips > Normalize, *Independent*, so all start near one level.
5. Noise covering words? Voice Isolation on **those clips only**, as low as works.
6. Dialogue Leveler on the speech track.
7. EQ: high-pass near 80 Hz. Small cut if boomy.
8. Compressor 3:1, only if the voice still jumps.
9. Add 2–10 ms fades at speech cuts to remove clicks. Lay quiet room sound under gaps so they are not dead silent.
10. Bring in music until every word is still easy. Aim for music about 15 LU below speech. Add the Ducker, or draw volume by hand.
11. Set loudness on Bus 1 as in 1.5.
12. Check on headphones, then a phone speaker at low volume.

### B. Music-led video (travel montage, promo)

1. Choose music **before** the fine cut. Confirm you may use it.
2. Use Music Editor, or cut whole phrases, to reach the length. Keep the real ending.
3. Detect Music Beats; put the most important shots on strong beats, not every shot.
4. Set music so peaks stay below about −3 dBFS. Finished songs are already compressed, so **do not** compress again.
5. Choose 5–10 moments for real sound: waves, a train door, laughter. Raise those and dip the music 3–6 dB for each.
6. Add short fades, and start a scene's natural sound slightly before its picture to lead us in.
7. If someone speaks, switch to recipe A for that part.
8. Set loudness. If a limiter works all the time, lower the music instead.
9. Watch once with eyes closed, once muted.

---

## 3. Color page: one-page orientation

The **Color page** changes the light and colour of clips. Another guide teaches grading; this explains only the room.

| Area | Purpose |
|---|---|
| Viewer (centre) | Shows the current shot |
| Gallery (top left) | Saved stills and looks; compare shots or copy a grade |
| Node Editor (top right) | The order of colour steps |
| Thumbnails (middle) | One picture per clip; click to choose |
| Palettes (bottom) | The tools |
| Scopes (bottom right) | Graphs of brightness and colour that do not depend on your screen |

**Main palettes.** *Camera Raw*: settings for raw camera files. *Color Wheels*: shadows, middle and highlights. *HDR*: finer brightness zones. *RGB Mixer*: blends channels. *Motion Effects*: noise reduction (Studio). *Curves*: precise contrast and colour. *ColorSlice* and *Warper*: change chosen colours. *Qualifier*: select by colour. *Window*: select by shape. *Tracker*: make a window follow movement. *Magic Mask*: AI selection of a person or object (Studio). *Blur*, *Key*, *Sizing*: softness, strength of a step, and framing.

**What is a node?** A box holding one colour step. The picture flows left to right, for example: balance → skin → look. Option-S normally adds another (?). You can switch one off or reorder steps without losing the rest.

**Color nodes are not Fusion nodes.**

| | Color page node | Fusion page node |
|---|---|---|
| Holds | A bundle of colour tools | One single job, such as blur, text or merge |
| Used for | Correction and look | Building graphics and effects |
| First node | Exists automatically | You connect MediaIn to MediaOut |

*Common mistakes:* grading on a very bright or warm-tinted (Night Shift) screen, and doing everything in one node so nothing can be undone separately.

Source: MAN `getting-started/introduction-to-davinci-resolve/`, `color/`.

---

## 4. Photo page (new in 21)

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

## 5. Deliver page: making the final file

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

## 6. Studio-only and AI tools

**Before using AI tools.** Many need a model downloaded from **DaVinci Resolve > Extras Download Manager**. Results depend on the footage. Test five seconds first, and look at faces, hands and edges. R2111 asks for at least 16 GB of memory for advanced AI tools.

"≤19†" means it existed before 20 but the first version was not checked here. All rows are **Studio** unless "Free" is written.

### 6.1 Finding and assembling

| Tool | Page | Purpose | Steps | Since | Limits |
|---|---|---|---|---|---|
| IntelliSearch | Media Pool | Find "boat at sunset", spoken words or a person | Download model > AI Clip Analysis > Analyze > magnifying glass | 21 | Analyse first; *Better* is slow. Faster in 21.1.2 |
| Analyze for People | Media Pool | Group clips by face | Right-click > AI Tools > Analyze Clips for People | ≤19† | Mixes up similar or small faces; correct by hand |
| SlateFinder / SlateID | Media | Find and read clapperboards | Right-click > AI Tools > Analyze for Slate | 21 | Useless without a slate; labelled unfinished in beta |
| Audio Classification | Media Pool | Label clips as dialogue, music or effect | Analyse, then use Smart Bins | ≤19† | Mixed sounds confuse it |
| Transcription and Speaker Detection | Media Pool, Edit | Turn speech into text; edit by selecting words | Right-click > AI Tools > Audio Transcription | ≤19†; speakers 19 | Language support is limited; Malayalam not found in the list |
| IntelliScript | Edit | Build a rough cut from a written script | Select clips > AI Tools > Create New Timeline Using IntelliScript | 20 | Matches words, not acting. 21 also imports screenplays |
| Multicam SmartSwitch | Edit | Switch cameras to whoever speaks | Right-click multicam clip > Multicam SmartSwitch > Analyze | 20 | A first pass; weak for overlapping speech |
| Scene Cut Detection | Media, Edit | Split a finished video at its cuts | Timeline > Detect Scene Cuts | ≤19† | Misses fades; flashes cause false cuts |
| AI Assistants (MCP) | File menu | Let an assistant such as Claude operate Resolve by script | File > Setup AI Assistants | 21.1 | Can change or delete work; duplicate first. See `resolve.md` |
| Scripting API | All | Automate jobs with Python | See `resolve.md` | Studio-only from 21.1 | Many hand tools have no script command |

### 6.2 Picture repair and movement

| Tool | Page | Purpose | Steps | Since | Limits |
|---|---|---|---|---|---|
| Magic Mask 2 | Color, Fusion | Select a person or object | Stroke on subject > track both ways > check edges | 2 in 20 | Hair, blur, crossing people |
| IntelliTrack | Color, Fusion, Fairlight | Follow a point; also pan sound with it | Choose in Tracker > track | 19 | Hidden or blurred points |
| Smart Reframe | Edit | Turn wide video into vertical | Vertical timeline > Inspector > Smart Reframe > Auto or Reference Point > Reframe | ≤19† | Two people far apart; check every shot |
| Super Scale | Edit, Media | Enlarge small video with new detail | Inspector or Clip Attributes > Super Scale > 2x/3x/4x | ≤19†; Enhanced 3x/4x 20 | Heavy; cannot restore real lost detail |
| Speed Warp | Edit | Smooth slow motion by inventing frames | Retime Process Optical Flow > Motion Estimation Speed Warp | ≤19† | Crossing legs, water, railings |
| UltraNR and other noise reduction | Color | Clean dark, grainy video | Motion Effects > Temporal first, then Spatial/UltraNR | UltraNR 19 | Too much gives waxy skin; very slow |
| UltraSharpen | Effects | Sharpen slightly soft shots | Add effect, low strength | 21 | Does not rescue strong blur |
| Motion Deblur | Media Pool | Reduce blur from movement | Download model > Remove Motion Blur > Standard or Extreme | 21 | Makes a **new** file; fast corner-to-corner motion fails |
| Object Removal | Color | Erase a small moving thing | Mask and track > add effect > Scene Analysis | ≤19† | Needs clean background from other frames; grey patches = failure |
| Patch Replacer, Dust Buster, Dirt Removal, Frame Replace, Deflicker | Color/Effects | Cover marks, dust, bad frames or flicker | Add effect; choose the damaged area | ≤19† | Moving textures reveal patches |

### 6.3 Depth, faces and light

| Tool | Page | Purpose | Steps | Since | Limits |
|---|---|---|---|---|---|
| Depth Map | Color, Fusion | Greyscale guess of near and far | Add effect > adjust near/far > use as mask | v2 in 20 | Edges shimmer; glass and hair |
| CineFocus | Color, Photo | Background blur chosen after filming | Add > Focus > click subject > Aperture Size | 21 | Best on sharp phone footage; check hair and hands |
| Relight | Color | Add a pretend light | Surface map node > light node > place light | ≤19† | Cannot create true shadows; fakes easily |
| Face Refinement, Beauty | Color | Even skin, brighten eyes | Add > Analyze > small changes | ≤19† | Overuse looks plastic; side faces |
| Blemish Removal | Color, Photo | Reduce spots | Add > Strength low | 21 | Confused by dirt or face paint |
| Face Reshaper | Color | Change eyes, nose, mouth shape | Detect > track > sliders | 21 | Turning heads. Ask the person first |
| Face Age Transformer | Color | Make a face older or younger | Detect > track > age values | 21 | Hair and neck do not change |
| Surface Tracker, Warper | Color | Stick a picture to cloth; bend a shape | Draw mesh > track | ≤19† | Folds and blur |

**Do not** alter a real person's face or voice in a way that misleads viewers.

### 6.4 Words and sound

| Tool | Page | Purpose | Steps | Since | Limits |
|---|---|---|---|---|---|
| Create Subtitles from Audio | Edit | Automatic captions | Timeline > AI Tools > Create Subtitles from Audio | ≤19† | Check every line |
| Animated subtitles | Edit | Highlight each spoken word | Effects > Titles > Animated > drag to subtitle track header | 20 | Bad word timing shows |
| Speech Generator | Edit | Read typed text aloud | Timeline > AI Tools > Speech Generator | 21 | Short sentences only; tell viewers; languages (?) |
| Voice Convert | Edit | Same performance, different voice | Right-click > AI Tools > Voice Convert > model > Render | 20 | Own model needs ~10 min clean audio and hours; accent stays. **Written consent** |
| Voice Isolation, Dialogue Separator, Dialogue Matcher, Music Remixer, Music Editor, Beats, IntelliCut, Audio Assistant | Edit, Fairlight | See 1.4 | See 1.4 | 18.1–20 | See 1.4 |
| Dialogue Leveler | Edit, Fairlight | Even speech | See 1.4 | 18.1 | **Free** |

### 6.5 Looks, output and system

| Tool | Purpose | Since | Note |
|---|---|---|---|
| Film Look Creator, Film Grain, Halation | Film-like colour, texture, glow | 19 (Creator) | Add last, gently |
| Lens Blur, Tilt-Shift, Lens Flare, Lens Reflections, Aperture Diffraction, Cinematic Haze | Lens and air effects | ≤19† | One at a time |
| Motion Blur, Motion Trails, Smear | Add blur or trails | ≤19† | Good on fast graphics |
| Sharpen family, Soften and Sharpen, Texture Pop, Contrast Pop, Detail Recovery | Change fine detail | ≤19† | Halos if strong |
| Dehaze, Color Stabilizer, False Color | Clear mist; hold colour steady; exposure picture | ≤19† | False Color is for checking only |
| Above UHD, above 60 fps | Big or fast timelines | ≤19† | Rarely needed online |
| Dolby Vision, HDR10+, HDR scopes, MultiMaster trims | Professional HDR | MultiMaster 21; separate trims 21.1 | Needs a suitable monitor |
| Background rendering | Keep working during export | 21 | Can slow the Mac |
| Lens Correction, colour-fringe removal, AI deinterlacing | Straighten edges; fix fringes; fix comb lines in old TV footage | ≤19† | Not usually needed for phone video |
| Analog Damage, Pencil Sketch, Stylize, DCTL | Old or drawn styles; custom colour code | ≤19† | Short use |
| VR180/360, Apple Immersive, stereo 3D, Dolby Atmos sound, Fusion camera tracker, Cryptomatte | Headset, surround and 3D work | VR expanded 21 | Specialist; skip at first |
| Clean video on a second screen; Photo tethering | Picture-only display; camera by cable | Tethering 21 | Workspace > Video Clean Feed |
| Remote grading, rendering, monitoring host | Work or show pictures from afar | ≤19† | Network needed |

**Also Studio, for specialists:** encoder plug-ins, asset-management links, 96 kHz sound, Sony XAVC and HTJ2K formats, unlimited IMF/JPEG 2000 packages, vector warping. Nvidia RTX effects are not for Mac.

**AI-like but free:** Auto Color, Shot Match and gyroscopic stabilisation. **21.1.1** mainly added background scripting, trim-editor changes and fixes, not a new AI tool. **21.1.2** made IntelliSearch faster and expanded scripting.

Sources: ST for edition; R19, R20, N21, N211, R2111, D2112 for versions; MAN for steps and limits. Some "limits" combine the manual with (J).

---

## 7. Setting up and staying safe

### 7.1 Project settings and preferences

**Project Settings** (Shift-9) belong to one project. **Preferences** (Command-comma) belong to the program. Both have search boxes in 21.

| Setting | Advice |
|---|---|
| Timeline frame rate | Decide **before importing**. It locks once media is in the Media Pool. Usually match most of your footage |
| Timeline resolution | 1920×1080 or 3840×2160 wide; 1080×1920 vertical. Can be changed later |
| Audio sample rate | 48 kHz; locks when the first timeline exists |
| Colour management | Leave until you read the colour guide |
| Project media location | One folder per project, for recordings and generated files |
| Cache and proxy location | Fast drive with free space |

If the rate is wrong, create a new timeline with *Use Project Settings* unticked and choose the rate in Format.

### 7.2 Smooth playback

The number above the viewer shows playback speed. Green is fine; red means the Mac cannot keep up. Try in this order:

1. **Playback > Timeline Proxy Resolution > Half.** Instant; lowers preview only.
2. **Proxies**: small copies used for editing. Select clips > right-click > **Generate Proxy Media**; then **Prefer Proxies** in the Proxy Handling menu.
3. **Render cache**: temporary pre-calculated video. Playback > Render Cache > **Smart**. Pause and let the line turn blue (?).
4. **Render in Place**: turns one heavy clip into a file; reversible.
5. Close other apps, connect power, free disk space.

| | Proxy | Optimised media | Render cache |
|---|---|---|---|
| What | Movable small copies | Copies managed inside Resolve | Finished effects |
| Best for | Phone, 4K and H.265 clips | Same job, one computer | Noise reduction, Fusion, titles |
| Choose for beginners | **Yes** | Not needed as well | **Smart** |

Set ProRes 422 Proxy or LT with half or quarter size in Project Settings > Master Settings. The separate **Blackmagic Proxy Generator** app watches a folder and makes them automatically. Return to *Prefer Camera Originals* for grading. Delete old cache with Playback > Delete Render Cache. **Performance Mode** (Preferences > User > Playback Settings) can stay on Automatic; it does not lower exports.

### 7.3 Saving and backups

- **Live Save** saves every change. Keep it on.
- **Project Backups** and **Timeline Backups**: Preferences > User > Project Save and Load. Turn both on; raise daily copies from 2 to 7 or more. The default is every 10 minutes. Choose a location on **another** drive.
- Restore: Project Manager > right-click > Project Backups; or right-click a timeline > Restore Timeline Backup.
- Backups contain **edits, not videos**. Keep two copies of the originals, one on a separate drive.
- A **project library** is the database holding all your projects. It never contains the footage. Back it up from the Project Manager: show libraries > circled "i" > **Back Up**.
- Before every update, back up the library **and** export important projects (.drp). Blackmagic says a project created or opened in 21.1.1 will not open in 20.3.2.

**Archiving.** Project Manager > right-click the project > **Archive** (may read *Export Project Archive*). This makes a .dra folder with the project *and* its media. Include proxies or cache only if needed. Restore it once as a test before deleting anything. *Mistake:* saving only a .drp, which has no footage.

### 7.4 Collaboration, remote work and iPad

- **Libraries**: *Local* = this Mac. *Network* = one office. *Cloud* = Blackmagic Cloud account.
- **Collaboration** lets several people open one project. The first person in a bin or clip locks it; others look but cannot change it. Everyone still needs the media or proxies. It is in the free edition; cloud storage may cost money.
- **Remote Monitor** sends your picture to a Mac, iPhone or iPad: Workspace > Remote Monitor > Start Session > share the code. Hosting needs Studio.
- **iPad**: an App Store app that exchanges projects with the desktop. Version 21.2.1 needs iPadOS 18; Apple's page recommends an M1 iPad Pro with 8 GB. Studio is a **separate** in-app purchase (US $94.99 when checked). ST lists all pages, but Edit, Fusion and Fairlight may be hidden or limited, and optimised media, Render in Place and ADR are desktop only. Good for rough cuts and colour, not the final mix (J). Do not open an important project in a newer iPad version without a copy.

### 7.5 Keyboard customisation

DaVinci Resolve > **Keyboard Customization** (Option-Command-K (?)). Click a key to see its job, or search a command and press new keys. Presets imitate Premiere Pro and Final Cut Pro. A shortcut can differ by panel, so the same key may act differently where you last clicked. Change few keys, save as a named preset, and export it.

Sources: MAN `projects/`, `performance/`, `getting-started/system-and-user-preferences/`; R2111; ST; [App Store listing](https://apps.apple.com/app/id1581363826).

---

## 8. Troubleshooting

| Problem | Likely cause | Do this |
|---|---|---|
| **Media Offline** (red screen) | File moved, renamed or drive unplugged | Reconnect drive. Select clips > right-click > **Relink Selected Clips** > choose folder. Whole folder moved: **Change Source Folder** |
| Media Offline, but the file exists | Format cannot be read | Check it plays in QuickTime. Convert a copy to ProRes 422 |
| **Clip is black** | Clip disabled, opacity zero, hidden track, or something black above | Select > press D; check Opacity and the track's eye icon; disable clips above one by one (J) |
| **Transparent graphic shows black** | Black is normal with nothing beneath; or alpha (transparency) is off | Put video on a lower track. Clip Attributes > **Alpha Mode**: try Straight, then Premultiplied. H.264 cannot hold transparency |
| **Sound drifts further out of sync** | Variable frame rate from a phone or screen recording | Make a constant-rate copy, replace, compare start and end. Same error throughout is not drift: slide the sound |
| **No sound** | Mute, Solo, wrong output device, wrong channels | Check buttons; Preferences > Video and Audio I/O; Clip Attributes |
| **Export looks washed out** | Mac players and Resolve read Rec.709 brightness labels differently; or log footage was not converted; or wrong Data Levels | See below |
| **Slow playback** | Heavy codec, effects, slow drive | Section 7.2 |
| **Crashes** | Update, plug-in, effect, low memory or disk space | Restart; free space; open a **copy**; turn cache and new plug-ins off; try a new project. Same frame each time: disable effects on that clip. Then update macOS and Resolve after a backup (J) |
| Render stops at one place | Bad clip or heavy effect | Note the frame; Render in Place or replace the clip; try again (J) |
| "GPU memory full" | Too much for graphics memory | Lower timeline size while testing; remove noise reduction; restart (J) |

**Washed-out colours on Mac: a careful method**
1. Compare on a phone and in a browser as well. If only QuickTime differs, it is probably the known label problem.
2. Preferences > System > General: turn on **Use Mac Display Color Profile for viewers**.
3. For web video, also turn on **Automatically Tag Rec.709 Scene Clips as Rec.709-A** there. Rec.709-A is a label meant to match Apple playback. The manual also lists *Viewers match QuickTime Player when using Rec.709 Scene*; try it as an alternative.
4. Restart, export ten seconds, compare. Change **one** setting at a time.
5. Do not make the grade darker just to fix QuickTime; other screens will be too dark.

Experienced users [disagree](https://forum.blackmagicdesign.com/viewtopic.php?p=1082168) about these settings, and no choice looks identical everywhere. Changing the viewer setting can also make old projects look different.

Other sources: MAN `media/`, `getting-started/system-and-user-preferences/`; [format report](https://forum.blackmagicdesign.com/viewtopic.php?p=1134327) (Windows free edition could not read 10-bit GoPro files; reported fine on Mac); `sound.md` for frame-rate drift.

---

## 9. Not confirmed

- Edition of Ducker, EQ and Level Matcher, De-Hummer, Noise Reduction and Chain FX: absent from the Studio list, but absence is not proof.
- The Edit page's *Ripple Delete Silence* carries no Studio mark in the manual, while Blackmagic lists IntelliCut as Studio.
- First versions marked †; menu wording in 21.1.1, because the manual text is 20.3 and 21 beta; default keys if yours were changed.
- From general knowledge, not found in the sources read: Entire Timeline, the queue's pencil, encoder and quality wording, Option-X, Shift-9 and the blue cache line.
- Exact iPad pages in the current app: Blackmagic's table and user reviews differ.
- YouTube loudness: the manual calls −14 LUFS YouTube's published target; YouTube's own help page, checked for `sound.md`, gives no number.

## 10. Glossary

Track, bus, fader and meter are explained in 1.1; EQ, compressor, limiter and ducking in 1.4; automation in 1.6; ADR and foley in 1.7.

| Term | Meaning |
|---|---|
| Alpha | Hidden information that says which parts are transparent |
| Archive (.dra) | Project plus its media in one folder |
| Bit rate | Data used each second; more usually means better quality |
| Cache | Temporary files that make playback smooth |
| Codec | Method of compressing picture or sound |
| dBFS / dBTP | Digital level / estimated real peak |
| Inspector | Panel with settings for the selected item |
| Keyframe | A saved value at one moment |
| LUFS / LU | Loudness over time / a difference in loudness |
| Media Pool | Project's list of clips |
| Node | One processing step |
| Normalise | Move volume to a target |
| Playhead | Current-time line |
| Project (.drp) | Your edit, without footage |
| Project library | Database holding projects |
| Proxy | Small editing copy of a clip |
| Rec.709 | Standard colour system for normal video |
| Render | Calculate and write a finished file |
| Room tone | Quiet natural sound of a place |
| Stem | One separated part of a mix, such as drums |
| Variable frame rate | Frames recorded at uneven intervals |
