# Files, copying and backup

From the camera card to a safe, sorted project. Saving projects and fixing playback are in [setup and troubleshooting](setup-and-troubleshooting.md).

## File management: from card to a safe, sorted project

*From `cinematic-terms/files_storyboard_editing_sound.md`, section 1. [Sources and marks](../13-evidence/sources-and-labels.md#cinematic-termsfiles_storyboard_editing_soundmd)*

**In short.** Copy the whole card with a checksum, keep three copies, and never rename or move originals after importing. Fix camera clocks early; since 21.1 the start timecode of many clips can be shifted in one go.

**What the sources say**

**Offload and verify (Clone Tool)**
- Media page > **Clone** button, far left of the Media Pool toolbar > **Add Job** > drag the card to *Drop source here* and one **or more** folders to *Drop destination here* > **Clone**. Right-click a disk > *Set As Clone Source* / *Set As Clone Destination* also works. [Doc, 18.6] — [Manual, Clone Tool](https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part482.htm)
- Option menu > **Preserve Folder Name** keeps the card's top folder. The folder structure inside is always kept. [Doc, 18.6] — [same](https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part482.htm)
- Option menu > **Checksum**: None, File Size, CRC 32, **MD5 (default)**, SHA 256, SHA 512. A report is written at the root of each destination. [Doc, 18.6] — [same](https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part482.htm)
- A *checksum* is a fingerprint worked out from the file's contents. Matching fingerprints mean the copy matches the source; File Size only compares sizes. [Doc for the options] — [same](https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part482.htm)

**Backups**
- **3-2-1 rule:** three copies, on two different types of storage, one of them in a different place. The same page warns that hard drives can become unreadable and cloud services may reformat images without telling you. [Doc] — [National Archives of Australia](https://www.naa.gov.au/explore-collection/search-people/researching-your-family/caring-your-personal-digital-collection/storing-your-digital-archive)

**What each Resolve save or file contains**

| Item | What it is | Contains your video? | Where | Mark and source |
|---|---|---|---|---|
| Project library | Database of all projects | No | Default Mac folder: `~/Library/Application Support/Blackmagic Design/DaVinci Resolve/Resolve Disk Database`. The Mac App Store build uses `~/Library/Containers`. Never edit by hand | [Doc] [Resolve Club](https://davinciresolveclub.com/where-davinci-resolve-projects-saved/) |
| `.drp` | One exported project | No | File > Export Project, or Project Manager | [Doc] [Resolve Club](https://davinciresolveclub.com/where-davinci-resolve-projects-saved/) |
| `.dra` | Project archive, a folder | Yes, if Media Files is chosen in Archive Options | Project Manager > right-click project > Export Project Archive [Check wording] | [Doc for contents] [Resolve Club](https://davinciresolveclub.com/where-davinci-resolve-projects-saved/) |
| `.drt` | One timeline | No | File > Export > Timeline [Check wording]. 21 adds link and conform options on import | Export [Tested]; 21 change [Doc, contents list, p. 76] [21 guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf) |
| Live Save | Saves as you work, on by default. Also saves your mistakes; not a second copy | No | Preferences > User > Project Save and Load | [Doc] [Resolve Club](https://davinciresolveclub.com/where-davinci-resolve-projects-saved/) |
| Project Backups | Dated versions, stored apart from the library. Leaves out stills and LUTs; opens as a new project | No | Same panel; default is a ProjectBackup folder on the scratch disk | [Doc] [Resolve Club](https://davinciresolveclub.com/where-davinci-resolve-projects-saved/) |
| Timeline Backups | Every 10 minutes by default. Restoring adds a new timeline with "Backup" in the name; the current one is not overwritten | No | Same panel. Media Pool > right-click timeline > **Restore Timeline Backup** | [Doc, 18.6] [Manual](https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part841.htm) |

- New in 21: a timeline can be compared with its backup snapshots (p. 76). [Doc, contents list] — [21 guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf)
- New in 21.1: project-level Media Management also writes a `.drp`; archives can choose stills, LUTs and only used media. [Doc] — [Blackmagic 21.1 notes](https://www.blackmagicdesign.com/us/support/content/readme/baf7c071c0524fbf8ccc961925c9f443)

**Sorting and labelling**
- Import, bins, metadata, flags, clip colours, markers and in/out points all worked by script and read back. The marker colour "Orange" was refused. [Tested] — feature-coverage.md
- **Smart Bin:** Media Pool option menu > Show Smart Bins > right-click that area > **Create Smart Bin** > name, rules, match **All** or **Any**. [Doc, 18.6] — [Manual, ingest and organise](https://ltbits.github.io/davinci-resolve-manuals/DR18/DR18-RM03-IngestAndOrganizeMedia.pdf)
- New in 21 (contents list only): tabbed Media Pool, view saved per bin, star ratings for clips, Smart Bins on the Cut page, automatic Smart Bin for **offline** clips, custom metadata usable in Smart Bins, naming tags and burn-in (pp. 82-87). [Doc] — [21 guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf)
- New in 21.1: edit text and tick boxes directly in list view; search includes sub-bins and exact match; created/modified dates for multicams, compound clips and timelines; delete selected markers in list view. [Doc] — [Newsshooter 21.1 list](https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/)

**Wrong camera clock**
- 21.1 can change the **starting timecode of several selected clips at once**. [Doc] — [Blackmagic 21.1 notes](https://www.blackmagicdesign.com/us/support/content/readme/baf7c071c0524fbf8ccc961925c9f443)
- One user's GoPro clips showed five hours out in Resolve but correct in the file browser. Other users blamed time-zone handling and suggested sorting by Date Modified and checking phones carefully. No fix was confirmed. [User reports] — [Blackmagic forum](https://forum.blackmagicdesign.com/viewtopic.php?p=1151807)

**Relinking**
- In Resolve 20: select clips > right-click > **Clip Operations** > *Relink Selected Clip* or *Change Source Folder*. The commands were moved into this submenu, which older guides miss. [User report] — [Blackmagic forum](https://forum.blackmagicdesign.com/viewtopic.php?p=1151674)
- Replacing a clip with a new file worked. [Tested] — feature-coverage.md

**Media Management**
- Works on **Entire Project**, **Timelines** or **Clips**. Copy or Transcode to a chosen folder, with an estimated size shown first. *Copy and trim used media keeping 12 frame handles* keeps only what is used, plus spare frames. *Relink to new files* points the timeline at the copies. [Doc, 18.6] — [Manual](https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part1143.htm)
- The manual says H.264 can be trimmed without re-compressing. *Consolidate multiple edit segments* can make files larger. [Doc, 18.6] — [same](https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part1143.htm)
- It is also used to make a smaller, used-only set with its own `.drt`. [Doc, 18.6] — [Manual](https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part1141.htm)

**Proxy, optimised media, cache**

| | Proxy media | Optimised media | Render cache |
|---|---|---|---|
| What | Small, separate copy of a clip | Resolve's own easy-play copy | Ready-played result of effects and grades |
| Best for | Slow phone, 360 or high-resolution clips; moving between computers | One person, one computer | Heavy effects |
| Share with others | Yes | Not the better choice | No [Check] |
| Make it | Right-click > Generate Proxy Media, or Proxy Generator | Right-click > Generate Optimized Media [Check] | Playback > Render Cache > Smart [Notes] |

- Optimised media suits solo work; proxies suit sending to others or bringing in proxies made elsewhere. [Doc] — [dvresolve.com](https://dvresolve.com/tutorial/proxy-media-vs-optimized-media/)
- **Blackmagic Proxy Generator** is a separate small app. Add a watch folder, choose the format, press Start. Proxies go in a subfolder named **Proxy** beside the originals. A watch folder may not itself be called "proxy", and its drive needs room for both sets. [Doc, 18.6] — [Manual](https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part261.htm)
- Linking and unlinking a proxy worked. [Tested] — feature-coverage.md
- Old cache can be deleted automatically: DaVinci Resolve > Preferences > User > **Cache Management**, set days. By hand: Playback > **Manage Render Cache**. [Doc, 20 guide p. 10] — [20 guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf)
- 20 added a user-chosen folder for media made in Resolve. [Doc] — [Blackmagic 20.0 notes](https://www.blackmagicdesign.com/us/support/content/readme/a6e2bbb59c294d728d131fa21d18676b)

**Insta360 files**
- Insta360 Studio exports JPG, MP4, DNG, MOV and INSV. "Video (Original)" keeps the INSV source for trimmed 360 clips. Local batch export has no stated number limit. [Doc] — [Insta360 Studio manual](https://onlinemanual.insta360.com/studio/en-us/operation-guide/file-management/file-export-instructions)

**Advice and working**

**Folder plan for these four cameras** [Judgement]
```
2026-12_TripName/
  01_ORIGINALS/            (never edit, never rename)
     2026-12-27/  A_ONERS-WIDE/  B_360/  C_IPH13MINI/  D_IPH17PRO/
  02_FROM_360_STUDIO/      (reframed MP4/MOV; keep .insv in 01)
  03_SOUND/   voice/  music/  effects/
  04_GRAPHICS/   stills/  storyboard/  luts/
  05_RESOLVE/    drp/  drt/  archive/
  06_CACHE/      (safe to delete)
  07_EXPORTS/    v01/  v02/
```
- Proxies land beside originals in a `Proxy` folder, so leave room there.
- Copy the **whole** Insta360 card folder, including small preview and paired files, because one 360 recording may be stored as more than one file.
- Reel names A, B, C, D match Resolve's Camera # field and make multicam and Smart Bins easy.
- Put new names in Resolve's **Clip Name** or metadata, or on *new* exports: `2026-12-27_B_beach_001`. Do not rename originals.
- Suggested Smart Bins: Camera # = A/B/C/D; Good Take; keyword "no-sound"; frame rate above 50; offline.
- Colour code: A blue, B purple, C green, D yellow. Flags = action needed. Markers = a moment.

**Fix a clock** [Judgement; the bulk timecode step is documented, not tested]
1. On every camera, film the same phone clock for five seconds at the start of each day, or clap once.
2. Note the difference, such as "B is 1 h 03 m 12 s behind".
3. Select all of B > Clip Attributes > Timecode [Check exact tab] and add the difference.
4. Check two shots seen by both cameras, morning and evening. If the gap grows, the clock drifts: sync those shots by sound.
5. This changes Resolve's record only. Leave file dates alone.

**Before wiping a card:** the checksum report shows no failure; the clip count matches; first, middle and last clips play; two copies exist on different devices. [Judgement]

**What to back up daily:** `.drp`, new graphics and sound, and the library backup. A `.drp` without the videos is useless, and videos without the `.drp` lose the edit. [Judgement]

**Not known**

- Not confirmed: whether Resolve 21.1.1 opens `.insv` files directly. Safest path is Insta360 Studio first.
- Not confirmed on screen in 21: the exact tab for bulk timecode, and whether *Clip Operations* still holds the relink commands.
- The 18.6 Clone Tool was described; no change since then was found, and it was not in the test list.
