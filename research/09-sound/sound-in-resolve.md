# Sound in Resolve

The Fairlight page, recording, tools and two beginner mixes.

## Fairlight page: sound

*From `editing-craft/guide-resolve-2-sound-deliver-studio-tools.md`, section 1. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-2-sound-deliver-studio-toolsmd)*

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

### 1.6 Automation

**Automation** is a volume (or other) change that Resolve remembers and repeats. For a beginner, clip keyframes are enough: **Option-click** the volume line to add points, then drag. In Fairlight, turn on the **Automation** button, choose Fader Level in the track header, and draw. To record moves, arm the track, play, and move the fader; it goes red while writing. The Edit page mixer cannot record automation.

*Mistake:* moving a fader later and seeing it jump back. Existing automation controls it. Use **Trim** mode or move the whole line.

### 1.7 Briefly: ADR, foley, sound library

- **ADR** (re-recording a line in time with the lips): the ADR panel holds a cue list, countdown beeps and star-rated takes. Free.
- **Foley** (performing sounds such as footsteps): the **Foley Sampler** plays sounds from a keyboard. The manual says it ships with Studio.
- **Sound Library** (a searchable list of effects): point it at a folder, search, then **Audition** in the timeline and Confirm or Cancel. Select a track first. Free.

Sources: MAN `fairlight/`, `edit/working-with-audio-in-the-edit-page/`, `resolve-21/audio/`; ST; R19; R20; [18.1 release](https://www.blackmagicdesign.com/media/partial/release/20221111-01).

---

## Resolve tools

*From `editing-craft/sound.md`, section 11. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftsoundmd)*

| Tool | Introduced / documented | Edition | Use and caution |
|---|---|---|---|
| Voice Isolation | 18.1 [a] | Studio [b] | Section 3 |
| Dialogue Leveler | 18.1 [a] | Free and Studio [b] | Level riding; not noise removal |
| Dialogue Separator | 19 guide [c] | Studio [b] | Separate dialogue/background/ambience levels. Guide: mono only; split stereo to dual mono |
| Music Remixer | 19 guide [c] | Studio [b] | Vocals, drums, bass, guitar, other. Lower vocals under speech; does not change rights |
| Ducker | 19 guide [c] | Not marked Studio; unconfirmed | On the **music** track; choose dialogue as Source |
| IntelliTrack panning | 19 [c] | Studio [c] | Automatic pan; rarely needed for phone video |
| Music Editor | 20 [d] | Studio [b] | Set target length, compare up to four versions. 21.1 improved repetition and choices [e] |
| Detect / Show Music Beats | 20 [d] | Studio [b] | Right-click audio clip; snap to markers. 4/4 and 3/4 only: verify the downbeat |
| Dialogue Matcher | 20 [d] | Studio [b] | Capture profile from a good clip, apply to another: tone, level, room |
| Audio Assistant | 20 [f] | Studio [b] | Rough mix only. Users report reordered tracks and incomplete undo: **duplicate the timeline first** [g] |
| Remove silences, checkerboard dialogue, 6-band clip EQ, Level Matcher, Chain FX | 20 [f] | Not marked on page | Review every removed pause |
| Speech Generator | 21 [h] | Studio [b] | Disclose synthetic voice; use a real person's voice only with consent |
| Folder tracks, sub-frame audio keyframes | 21 [h] | Not marked | Organisation, precise fades |
| Normalize audio by script | 21.1 [e] | Scripting needs Studio [e] | Clip matching, not a finished mix |

[verified] sources: [a] https://www.blackmagicdesign.com/media/partial/release/20221111-01 · [b] https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf · [c] 19 guide, section 6 · [d] https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf · [e] https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/ · [f] https://www.blackmagicdesign.com/us/support/content/readme/a6e2bbb59c294d728d131fa21d18676b · [g] user reports, https://forum.blackmagicdesign.com/viewtopic.php?p=1140172 · [h] https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf

**Track layout** [judgement]: A1 Speech A, A2 Speech B/voice-over, A3 Natural sound, A4 Ambience, A5 Effects, A6 Music A, A7 Music B. Put Voice Isolation on a clip or speech track, never on Main.

**Loudness check** [practice: https://davinciresolveclub.com/davinci-resolve-audio-levels-lufs.md]
1. Fairlight: meter the same Main bus that will be exported. Project default target is reported as -23, so change it for social work.
2. Turn on Lock Metering to Transport; reset; play the **whole** programme without jumping.
3. Read Integrated and maximum True Peak.
4. Adjust bus gain; use the limiter only for stray peaks. On Deliver, *Normalize to Standard* scales level; *Optimize to Standard* brings loudness into range under a peak ceiling.
5. Export, re-import the file to a clean bus and measure again.

**Clip versus programme**: Normalize Audio Levels makes clips a consistent starting point. Normalizing all layers to the same loudness destroys the speech/music balance.

## Two beginner mixes

*From `editing-craft/guide-resolve-2-sound-deliver-studio-tools.md`, section 2. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-2-sound-deliver-studio-toolsmd)*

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

## Sound order and phone or action-camera sound

*From `cinematic-terms/files_storyboard_editing_sound.md`, section 5. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsfiles_storyboard_editing_soundmd)*

**In short.** Speech first, then real place sound, then music, then effects. Loudness is measured last. EQ, compression and ducking have no script calls, so a person must set them on the Fairlight page.

**What the sources say**

- **Edition check** (Blackmagic's Studio 21 list). *Studio:* Voice Isolation, Dialogue Separator, Dialogue Matcher, Music Remixer, Music Editor, Show Music Beats, IntelliCut, Audio Assistant, Speech Generator, Voice Convert, transcription and subtitles from audio. *Free too:* Dialogue Leveler, ADR and Sound Library. *Not on the list:* Ducker, Foley Sampler, Smooth Cut. [Doc] — [Studio 21 features](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf)
  - This settles a point left open in `sound-in-resolve.md`: silence removal and checkerboarding are IntelliCut, which is **Studio**.
- **Voiceover:** Edit > Timeline > **Record Voiceover** or the microphone icon. On Cut, load a `.txt` script as a prompter and switch on Voice Isolation or Dialogue Leveler while recording. [Doc, 20 guide pp. 38-41, 50] — [20 guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf)
- **Music length:** select music > Inspector > Audio > AI Music Editor > Target Length > **Adjust** > pick one of four versions. For an exact time the guide suggests Elastic Wave in Fairlight. [Doc, 20 guide pp. 26-27] — [20 guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf)
- **Beats:** right-click music > **Detect Music Beats**; best in 4/4 or 3/4. [Doc, 20 guide p. 29] — [20 guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf)
- 21: folder tracks (p. 105) and sub-frame audio keyframes and markers (p. 67). [Doc, contents list] — [21 guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf)
- 21.1: waveform zoom and auto-scale, clear and restore solo, scripts can normalise timeline clips. [Doc] — [Newsshooter 21.1](https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/)
- Evening out clips, clip volume and fades worked: a clip 8 dB too quiet was raised to match. Voice Isolation and Dialogue Leveler settings were accepted, but not listened to. The full test mix was rejected by the viewer, partly because of the stand-in computer voice. [Tested]
- **Loudness targets:** European TV -23 LUFS. Music and place sound under speech: at least 10 LU and 15 LU lower. YouTube publishes no figure; about -14 LUFS with true peak no higher than -1 dBTP is common practice only. [Notes: loudness.md, sound-and-music.md] — [EBU R 128](https://tech-qual.ebu.ch/files/live/sites/tech/files/shared/r/r128v5_0.pdf); [Salford study](https://salford-repository.worktribe.com/OutputFile/1488623); [Production Advice](https://productionadvice.co.uk/youtube-music/)
- Wind gusts and clipped sound are listed as not truly fixable afterwards. [Notes: sound-and-music.md] — [RODE](https://rode.com/blog/all/what-sound-can-and-can-t-you-fix-in-post)

**Advice and working**

**Using sound from these cameras** [Judgement]
- **Pick one main sound per moment.** Usually the phone nearest the person speaking, or a separate microphone. Mute the others; two microphones together sound hollow.
- **Action camera:** treat as a sync reference and for close sounds (water, footsteps, engine). In a case or in wind, assume the speech is unusable.
- **360 camera:** record a minute of still room tone at each place.
- **iPhone 17 Pro:** clips may arrive with extra or spatial audio tracks. Open Clip Attributes > Audio, listen to each channel, keep the plain stereo pair.
- **Every place:** 30-60 seconds of nobody talking. This hides cuts.

**Wind, in order:** choose another take or camera; high-pass at about 80-120 Hz; Voice Isolation at a moderate setting if there is speech; cover with clean ambience of the same kind; or replace with voice-over or music.

**First mix, short form**
1. Duplicate the locked timeline as `MIX_v01`.
2. One kind of sound per track; name and colour them.
3. Right-click speech clips > Normalize Audio Levels, each on its own.
4. Clean only what hides words. Then leveller, EQ, gentle compression.
5. Fill holes with room tone. Fade 2-10 ms at speech cuts.
6. Bring in place sound, then music, then a few effects.
7. Start music about 15 LU under speech; add the Ducker to the **music** track or draw the volume.
8. Fairlight > loudness meter > reset > play the whole film > read *Integrated* and *True Peak*.
9. Adjust the main bus. Listen on headphones and on a phone speaker.

**Not known**

- Ducker's edition is still unstated by Blackmagic in the pages read.
- Exporting sound alone as WAV closed Resolve during a batch test (tried once). Export one job at a time.
- No measurement of these cameras' real audio was made.

## Surround, Atmos and sound that feels 3D

*Added 27 December 2026. [Sources](../13-evidence/sources-and-labels.md#hdr-surround-and-3d-27-december-2026). What survives upload is in [platform rules](../11-export-and-checks/platform-rules.md#hdr-surround-and-3d-what-survives-upload).*

| Name | Plain meaning | Needs | Worth it here? |
|---|---|---|---|
| Stereo | Left and right | Anything | Always |
| Binaural (also: 3D audio, 8D audio) | Stereo shaped the way a head hears, so sounds seem to be around you | Headphones | **Yes**: the only 3D effect that reaches Reels and YouTube listeners |
| 5.1 | Six speakers | A TV sound system | Rarely |
| Dolby Atmos | Sounds are placed as objects; the player fits them to the speakers or headphones | An app that supports Atmos | Not for Reels or YouTube |
| Ambisonics | A recording of the whole sphere of sound | A tool that can turn it | iPhone Spatial Audio uses it |
| Eclipsa (IAMF), ASAF and APAC | Google's and Apple's own systems | Matching devices | Not yet |

### iPhone recordings
- **iPhone 17 Pro** records Spatial Audio: a normal stereo track plus a four-channel ambisonic track, and data for Apple's Audio Mix. **iPhone 13 mini** records stereo only.
- Resolve 21.2.1 and later imports it as one spatial track. Listen, and use the stereo track if anything sounds hollow (J).
- Audio Mix in the Photos app can separate voice from background. Export an unmodified original as well (J).

### Making stereo feel 3D
1. Speech stays in the centre, dry and clear.
2. A wide, quiet bed: rain, forest, sea or a crowd that differs in each ear.
3. One or two sounds that move or sit to the side, matched to something seen: a car passing, steps, a bird. Not everything at once.
4. Near sounds are bright and dry. Far sounds are quieter, duller and have more room.
5. Check on headphones, on a phone speaker and in mono. Meaning must never depend on direction.

These steps are J. By script: `video-toolkit/space_audio.py`. In tests a sound at the side reached the far ear 0.67 ms later and 12 dB quieter, which is about what a head does. A scene of rain, steps and a car lost 2 dB in mono. Nobody has judged it by ear yet.
By hand in Resolve: pan and automate clips in Fairlight; IntelliTrack can make a sound follow a tracked object.

### Atmos in Resolve, if a client asks (Studio, D)
1. Preferences > Video and Audio I/O > Immersive Audio: enable Atmos and its renderer, then restart.
2. Make an Atmos bus and place sounds with the 3D panner. Monitoring set to **Binaural** lets you hear it on headphones.
3. Export: Deliver > Audio Only > Wave > **ADM BWF**. This is a studio master, not something a phone can play. No documented way to export a finished Atmos MP4 from Resolve was found.
4. **Timeline > Audio > Bounce Mix to Track** makes a stereo version. Resolve has no documented Eclipsa export.
