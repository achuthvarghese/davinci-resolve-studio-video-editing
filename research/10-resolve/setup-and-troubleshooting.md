# Setting up, saving and fixing problems

Project settings, smooth playback, backups and troubleshooting.

## Setting up and staying safe

*From `editing-craft/guide-resolve-2-sound-deliver-studio-tools.md`, section 7. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-2-sound-deliver-studio-toolsmd)*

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

## Troubleshooting

*From `editing-craft/guide-resolve-2-sound-deliver-studio-tools.md`, section 8. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-2-sound-deliver-studio-toolsmd)*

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
