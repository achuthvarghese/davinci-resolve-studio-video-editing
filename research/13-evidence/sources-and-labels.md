# Sources and labels

How each original set of notes was made, what its marks mean, and its source list. Marks such as [J], (D), [U] or S4 are only valid for text from that set.

## clips-and-motion/01-styles.md

**Original title:** Editing styles for YouTube, Shorts, Reels, TikTok and clipping

Research date: 2026-12-22. Excludes travel films, colour theory, general cutting theory.

### How to read this file

- **[primary]** official page, or the creator/editor/researcher describing their own work. **[secondary]** press or a write-up about someone else. **[opinion]** vendor or unsourced article.
- **[craft]** = the researcher's own suggestion. **No source.** Use as a starting default, test on the footage, never quote as a finding.
- Pages were read through a tool that returns extracts, some from stored copies. Re-check wording before quoting it. No videos were watched; named examples come from what the cited page says.
- **Limit:** the page-reading budget ran out at 31 pages. Section 7 lists pages found but not opened. Styles marked "weak" have little or no opened evidence.

## clips-and-motion/02-hooks-retention.md

**Original title:** Hooks, retention, pacing and structure

Research date: 2026-12-22. Excludes travel, colour, and platform length/reuse rules (see `01-styles.md`).

### How to read this file

- **[primary]** official page, study authors, or a creator describing their own work. **[secondary]** press or a third party. **[opinion]** vendor or unsupported statement.
- **[craft]** = the researcher's suggestion. No source. A starting default to test, never a finding.
- Pages were read through a tool that returns extracts, some from stored copies. Re-check wording before quoting. No videos were watched. "Abstract only" means the paper itself was not read.
- An official page can still be a weak source for *cause*: TikTok's figures are its own ad research, not independent.

## clips-and-motion/03-captions-type.md

**Original title:** 03 Typography and captions
Checked 22 Dec 2026. Extends the `shorts-typography-motion` skill; recipes there are not repeated.
Tags: **[primary]** maker or standards body · **[secondary]** someone reporting it · **[opinion]** · **[craft]** my starting value, no source, adjust by eye · **[tested]** rendered here (FFmpeg 6.1.1, libass 0.17.1, Pillow 13.0 with Raqm). Images and scripts: `type-tests/`.

## clips-and-motion/04-motion-resolve.md

**Original title:** 04 Text animation and motion graphics: craft + DaVinci Resolve Studio 21 / Fusion

Researched 2026-12-22. **Status: PARTIAL.** 15 sources opened, target was 20+. The shared page-fetch budget ran out part-way, so sections 1b, 2, 5, 6 and 7 rest mostly on unverified craft knowledge. Section 8 lists what to fetch next.

**How to read the labels**
- `[primary]` / `[secondary]` / `[opinion]` + URL key (S1–S15, list at end) = taken from a page that was opened. Pages were read through an extraction tool, so re-check exact wording before quoting.
- `[calc]` = computed here from a sourced or stated curve.
- `[U]` = **unverified**: the agent's own working knowledge, no source opened. Treat as a starting value and test it in Resolve. Do not present it as a sourced fact.
- Everything in a table column headed `[U]` is unverified.

### Sources opened (15)
- S1 [primary] Resolve 21 New Features Guide (contents list and part of text): https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf
- S2 [primary] Resolve 20 New Features Guide (to p. 76): https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf
- S3 [secondary] CineD, 21.1 (cut off before Fusion section): https://www.cined.com/davinci-resolve-21-1-released-ai-assistant-integration-via-mcp-individual-hdr-trims-and-python-scripting-moves-to-studio/
- S4 [primary, public copy] Scripting API README 21.0.4 (first 100,000 characters): https://gist.github.com/X-Raym/2f2bf453fc481b9cca624d7ca0e19de8
- S5 [primary, old version] Fusion 8 Scripting Guide (first part): https://documents.blackmagicdesign.com/UserManuals/Fusion8_Scripting_Guide.pdf
- S6 [primary] Material Components Android, Motion: https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md
- S7 [primary, superseded] Material 1 duration and easing: https://m1.material.io/motion/duration-easing.html
- S8 [secondary] CineD, 21.0 final (cut off before Fusion section): https://www.cined.com/davinci-resolve-21-final-release-now-available-new-photo-page-expanded-ai-toolset-krokodove-in-fusion-and-wide-raw-support/
- S9 [secondary] ProVideo Coalition, 21.1: https://www.provideocoalition.com/davinci-resolve-21-1-is-a-huge-update/amp/
- S10 [secondary] Digital Production, 21.1: https://digitalproduction.com/2026/09/08/resolve-21-1-adds-mcp-and-finally-gets-presets/
- S11 [secondary] Newsshooter, 21.0 final: https://www.newsshooter.com/2026/06/02/davinci-resolve-21-final-release/
- S12 [secondary] Newsshooter, 21.1: https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/
- S13 [primary, third-party mirror, v18.6] Fusion manual, Follower: https://www.steakunderwater.com/VFXPedia/__man/Fusion18-6/Fusion18_Manual_files/part989.htm
- S14 [primary, mirror, v18.6] Text+: https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part2352.htm
- S15 [primary, mirror, v18.6] Anim Curves with Path; BezierSpline: https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part2566.htm

## clips-and-motion/05-python.md

**Original title:** Videos made in Python, compared with DaVinci Resolve Studio 21

Checked 22 December 2026. **[primary]** = the project's own docs, repository, licence or PyPI record. **[secondary]** = press or third party.
**[opinion]** = judgement. **[tested]** = measured by us in a Linux cloud container (4 CPU cores, no GPU), not on the Mac.
This answers the question in general. The Instagram video itself was not seen, so nothing here is about how it was made.

## clips-and-motion/06-animation-styles.md

**Original title:** 06 Animation styles and mixed media for online video
Researched 2026-12-22. Extends `01-styles.md` (styles 8-11, 20-22) and `04-motion-resolve.md` (curves, frame tables, build paths). Those numbers are not repeated here.

**Labels.** [primary] = maker, platform or official page. [secondary] = write-up about someone else. [opinion] = vendor or unsupported view. **[craft] = our own suggestion, no source.** [U] = Resolve/Fusion name from working knowledge; confirm in the app. [tested] = run here. Pages were read through an extraction tool, often from stored copies: re-check wording before quoting. **No video was watched**; named examples are only what the cited page says about them.

## clips-and-motion/README.md

**Original title:** Clips, typography and motion: start here

A plain guide, then the detailed notes. Researched 22-23 December 2026.

### Detailed notes
| File | Covers |
|---|---|
| `01-styles.md` | 24 video styles, choosing, clipping, platform rules |
| `02-hooks-retention.md` | Openings, structure, pace, sound, checking results, popular myths |
| `03-captions-type.md` | Typography from the basics, font pairs, captions, Malayalam and Hindi |
| `04-motion-resolve.md` | Motion principles, 31 techniques, Resolve steps (partly unconfirmed; marked [U]) |
| `05-python.md` | Python compared with Resolve, speed tests, tools and licences |
| `06-animation-styles.md` | Animation styles, mixed media recipes, Vox-style method |

[craft] in these files means our own suggestion, without a source.

## colour/1-colour-theory.md

**Original title:** Colour theory for video

**Strong** = well supported by research. **Custom** = common design practice. **Disputed** = evidence is mixed.

### Sources
Briggs, The Dimensions of Colour. Schloss and Palmer 2011 (PMC3037488). O'Donovan et al. 2011, University of Toronto. Palmer and Schloss 2010 (PMC2889342). Jonauskaite et al. 2020 (30 nations; India was not included). Jonauskaite and Mohr 2025 (PMC12325498). Elliot 2015 (PMC4383146). handprint.com on colour perception. Kitaoka on chromostereopsis. Leeds study on memory colours (eprints.whiterose.ac.uk/195219). Wong, Nature Methods, on colour-blind-safe colours. PubMed 22472762 and PMC6150100 on colour blindness. Getty on Itten. CineD on stereotypes. Outlook Traveller on kasavu. The Instagram post by huggyyx was one example, not the base.
Not opened: Ou and Luo's harmony model; cinematography textbooks.

## colour/2-grading-nodes-scopes.md

**Original title:** Colour grading, nodes, scopes and every colour tool in Resolve

**D** = documented by Blackmagic. **P** = a professional's published practice. **J** = my judgement or common craft, treat numbers as starting points.

### Sources
Resolve 18 manual, chapters 124 to 154, including the processing-order charts (github.com/ltbits/davinci-resolve-manuals). Resolve 20 Colorist Guide (Blackmagic). Change list inside Resolve 21.1.1. Van Hurkman, Color Correction Handbook sample. Frame.io: skin tones 5 October 2020, LUTs 12 August 2019, exposure 9 October 2023, node graphs 1 April 2024, Film Look Creator 15 August 2024. Mixing Light (public parts): fixed node tree, shot matching, ColorSlice. Juan Melara: node order. Xiao et al. 2017, Skin Research and Technology. YouTube Help 1722171.
Not opened: Resolve 21's full manual. Tool behaviour marked D comes from version 18 to 20 documents unless a version is given.

## colour/3-colour-management.md

**Original title:** Colour management, CST and Mac viewing

Checked 23 December 2026 for Resolve Studio 21.1.1 on a Mac. **D** = documented by the maker or a standard. **P** = published practice or user reports. **J** = my judgement.

### Sources
Resolve 18 manual, chapters 9, 141 and 154 (github.com/ltbits/davinci-resolve-manuals) and the change list inside Resolve 21.1.1. Blackmagic: DaVinci Wide Gamut Intermediate note. ITU: BT.2408-9, BT.2035. Apple: AVFoundation article on measuring video colour, support.apple.com/108321. YouTube Help 7126552 and 1722171. Meta engineering, 17 July 2023 and 17 November 2025. Samsung developer page on Samsung Log. prolost.com/applelog, ultra-plugin.com (camera table for 21.1), gamut.io (Apple Log 2), davinciresolveclub.com, digitalproduction.com (8 April 2026), Blackmagic forum posts 1157360, 566388 and 629393.
Not opened: the Resolve 21 manual's colour chapters. Read menu names in the app if they differ.

## colour/4-palettes-and-looks.md

**Original title:** Palettes, looks and colour by type of video

Mostly practice and judgement. Points with research or an official source say so. These are starting points: look at the footage first.

### Sources
StudioBinder and TED on film palettes and Pixar. American Cinematographer on Killers of the Flower Moon. Post Magazine 2026 on The Devil Wears Prada 2. Ohio State University on food colour. W3C WCAG 2.2, contrast minimum. Nielsen Norman Group on text over images. RED on chroma subsampling. Material Design on imagery. BBC subtitle guidance (older copy). MDPI Technologies 13(6) 230 on palette extraction. NSF PAR 10500619 on colourfulness and likes. vidIQ and Search Engine Journal on thumbnails (company data). Boris FX on bleach bypass. Noam Kroll on day for night. Frame.io on exposure and skin.

## colour/README.md

The introduction and sources of this set stayed with its text.

## colour/STATUS.md

The introduction and sources of this set stayed with its text.

## editing-craft/README.md

**Original title:** Video editing: the full guide

Written for someone new to editing. Works for any kind of video; travel is one branch, used when the video is a travel video.
Updated 23 December 2026.

### Read in this order

| File | What you get |
|---|---|
| 1. guide-resolve-1-media-cut-edit-fusion.md | What Resolve is, the Media, Cut, Edit and Fusion pages, what a node is, 8 node recipes, 8 practice exercises, word list |
| 2. guide-storyboards-frames-theory.md | Storyboards with templates, framing, what frames, frame rates and keyframes are, and the editing theories |
| 3. guide-resolve-2-sound-deliver-studio-tools.md | Fairlight (sound), Photo and Deliver pages, every Studio and AI tool, setup, fixing problems |
| 4. styles.md | Kinds of video and how each is edited |
| 5. story.md | Finding a story, choosing shots, editing speech fairly |
| 6. cuts.md | Every cut and transition, pace, slow motion, flash safety |
| 7. sound.md | Speech, music, loudness, music rights |
| resolve.md | Exact script calls for Claude, and 12 tests to run on the Mac |
| fact-check.md | 26 main claims checked again, with corrections |

Files 4 to 7 and resolve.md are the first research notes. **Where they differ from fact-check.md or the three guides, the newer file is right.**

Other subjects: colour is in `../colour/`, clip and moving-text styles in `../clips-and-motion/`, travel styles in `../travel-styles/`.

### How far to trust it

- "Verified" means a source says so. "Judgement" or "default" means a starting point to adjust by eye.
- Web pages were read through a summarising tool, so check exact wording before quoting.
- Resolve steps come mainly from a third-party rewrite of the 20.3 manual and the version 21 guide. Some menu names may differ.
- Nothing has been tried on real clips or built in Resolve yet.
- No study was found that gives an ideal shot length, video length, transition length or photo time for each kind of video.

## editing-craft/cuts.md

**Original title:** Cuts, pacing, transitions, speed and effects

> First research notes. Corrections are in `fact-check.md` and the three `guide-` files; where they differ, those are right.

Research notes, December 2026. Colour grading is excluded.

**Evidence tags**
- [verified: URL]: page opened and it says this.
- [practice: URLs]: practitioners agree, pages opened.
- [arithmetic]: follows from the numbers.
- [judgement]: editing convention or my reasoning. **No source was opened for it.** Includes most catalogue wording and all frame counts given as starting points.

Page fetching hit a session limit partway through, so several planned sources were not read (list at the end).

## editing-craft/fact-check.md

The introduction and sources of this set stayed with its text.

## editing-craft/guide-resolve-1-media-cut-edit-fusion.md

**Original title:** DaVinci Resolve Studio 21 guide, part 1: Media, Cut, Edit and Fusion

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

## editing-craft/guide-resolve-2-sound-deliver-studio-tools.md

**Original title:** DaVinci Resolve Studio 21, part 2: sound, delivery, Studio tools and housekeeping

For a beginner on a Mac with version 21.1.1. Researched 22 December 2026 from documents only; **nothing here was tested in Resolve**.

**How sure is each statement?** Menu names and behaviour come from the sources named at the end of each section. **(J)** = editing judgement, adjust by ear or eye. **(?)** = not confirmed. "Studio" and "free" follow Blackmagic's own comparison table [ST]; you own Studio, so everything marked Studio is open to you.

| Key | Source |
|---|---|
| ST | [Blackmagic's Studio 21 feature table](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) (official) |
| MAN | [Rewrite of the 20.3 manual and the 21 New Features Guide](https://github.com/LevyBytes/AI-SKILL-davinci-resolve/tree/main/references) (third party, faithful in spot checks; the 21 part describes the beta) |
| R19 / R20 / R2111 | Official notes for [19](https://www.blackmagicdesign.com/us/support/content/readme/cb45c8e75fcc459497f21ecbba3b0174), [20](https://www.blackmagicdesign.com/us/support/content/readme/b2ed24d7ddaf4ed9a639be3a63e7f484), [21.1.1](https://www.blackmagicdesign.com/support/content/readme/dfbb6e4233c144d1b328c109c7ebc11e) |
| N21 / N211 | Newsshooter on [21.0](https://www.newsshooter.com/2026/06/02/davinci-resolve-21-final-release/) and [21.1](https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/) |
| D2112 | [Digital Production on 21.1.2](https://digitalproduction.com/2026/10/27/davinci-resolve-21-1-2-ai-ograf-scripting.md) |

## editing-craft/guide-storyboards-frames-theory.md

**Original title:** Storyboards, frames and editing theory: a beginner's guide

For DaVinci Resolve Studio 21 on a Mac. Checked 22 December 2026.

**How to read the labels**
- **[verified: URL]**: the page was opened and says this. For papers it means "this study found it", not "this is a law".
- **[practice: URLs]**: not used here; conventions without an opened source are marked judgement.
- **[arithmetic]**: follows from the numbers.
- **[judgement]**: standard craft knowledge or a recommendation; no source was opened for it.

Pages were read through a summarising tool. Recheck a figure at its source before publishing it. Nothing here was tested in Resolve or on real footage, so menu names marked "check" need a look in the installed version. See also `story.md` (structure, choosing shots), `cuts.md` (cuts, transitions, speed) and `resolve.md`.

## editing-craft/resolve.md

**Original title:** DaVinci Resolve Studio 21.1.1 on a Mac: real edits by hand and by script

> First research notes. Corrections are in `fact-check.md` and the three `guide-` files; where they differ, those are right.

Researched 22 December 2026 from documents only. **Nothing here was run on a Resolve machine by this researcher.**

**Tags.** `verified` = stated by Blackmagic (page, or an unmodified public mirror of its file) or by a faithful rewrite of its manual. `community-tested` = someone else reports measuring it; the build is given when known. `unverified` = no adequate source. Each tag names a key from this table instead of repeating the URL.

| Key | URL |
|---|---|
| CHG | https://github.com/samuelgursky/davinci-resolve-mcp/blob/main/docs/reference/resolve_scripting_changelog_21.1.md (mirror of vendor changelog) |
| PYI | https://github.com/samuelgursky/davinci-resolve-mcp/blob/main/docs/reference/DaVinciResolveScript.pyi (vendor stub, 21.1.0.14) |
| LIM | https://github.com/samuelgursky/davinci-resolve-mcp/blob/main/docs/reference/api-limitations.md |
| TRANS / SPEED / NORM | same folder: `resolve211-native-transitions.md`, `resolve211-speed-fades.md`, `resolve211-normalization.md` |
| LUTDOC | same folder: `lut-file-controls.md` |
| EXT | https://github.com/CaptRauti/ResolveMCP-ext (Windows, 21.1.2.10 and 21.2.0.6) |
| LINK | https://github.com/FerretMedia/linker-edit/tree/main/packages/resolve-mcp |
| NATIVE | https://github.com/ismael-joffroy-chandoutis/comfyui-cinema-pipeline/blob/main/docs/12-davinci-resolve-native-mcp.md (macOS, 21.1.0) |
| R2111 | https://www.blackmagicdesign.com/support/content/readme/dfbb6e4233c144d1b328c109c7ebc11e (official 21.1.1) |
| R20 | https://www.blackmagicdesign.com/us/support/content/readme/b2ed24d7ddaf4ed9a639be3a63e7f484 (official 20.0) |
| PR211 | https://www.blackmagicdesign.com/media/partial/release/20260908-03 (official) |
| NFG21 | https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf (official; first part only could be read) |
| MAN | https://github.com/LevyBytes/AI-SKILL-davinci-resolve/tree/main/references (third-party rewrite of the 20.3 manual and 21 guide) |
| KEYS15 | https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-15-Keyboard-Shortcuts.pdf (official but old) |
| DP2112 | https://digitalproduction.com/2026/10/27/davinci-resolve-21-1-2-ai-ograf-scripting.md |
| NS211 / NS212 / NS2121 / NS2122 | https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/ ; …/2026/11/04/blackmagic-design-davinci-resolve-21-2/ ; …/2026/12/02/blackmagic-design-davinci-resolve-21-2-1/ ; …/2026/12/14/blackmagic-design-davinci-resolve-21-2-2/ |
| EDDIE | https://www.heyeddie.ai/learn/eddie/claude-chatgpt-davinci-resolve (vendor blog) |
| DP211 | https://digitalproduction.com/2026/09/08/resolve-21-1-adds-mcp-and-finally-gets-presets/ |
| PRIMAL | https://primalvideo.com/guides/davinci-resolve-ai-assistance/?from=bd_signal |
| BEAT | https://davinciresolveclub.com/davinci-resolve-beat-detection/ |

## editing-craft/sound.md

**Original title:** Sound and music in video editing: research findings

> First research notes. Corrections are in `fact-check.md` and the three `guide-` files; where they differ, those are right.
Checked 22 Dec 2026. Target: DaVinci Resolve Studio 21.x on a Mac.

**Labels.** [verified: URL] = the page was opened and says this (read through a summarising fetch tool, not line by line). [practice: URLs] = practitioners' advice. [judgement] = editing reasoning, not sourced; adjust by ear. Nothing here has been tested on real footage.

## editing-craft/story.md

**Original title:** Story, structure and shot selection — research findings (checked 22 Dec 2026)

> First research notes. Corrections are in `fact-check.md` and the three `guide-` files; where they differ, those are right.

Tags: **[verified: URL]** = page opened and it says this. **[practice: URLs]** = several practitioners/teachers agree; convention, not proof. **[judgement]** = my synthesis; adjust by eye.
"Verified" for an editor's or broadcaster's page means *they advise it*, not that it is proven to work.
Pages were read through a summarising fetch tool, so figures come from its extraction of each page.

## editing-craft/styles.md

**Original title:** Video editing styles by kind of video: research findings

> First research notes. Corrections are in `fact-check.md` and the three `guide-` files; where they differ, those are right.

**Labels.** [verified: URL] = page opened, claim is on it (read through a fetch tool that summarises, so check wording before quoting).
[practice: URLs] = two or more practitioner sources opened that agree. [one practitioner: URL] = a single opinion or a vendor.
[judgement] = no source found or opened. Unlabelled table cells are [judgement].
**Limit of this research.** The shared page-fetch budget ran out part-way. Sport, vlog, photo timing and documentary shot length are the
thinnest. Pages found but not opened are listed at the end and support nothing here.

## realism-words/more-terms.md

The introduction and sources of this set stayed with its text.

## realism-words/realism-words.md

The introduction and sources of this set stayed with its text.

## travel-styles/README.md

The introduction and sources of this set stayed with its text.

## travel-styles/reels.md

**Original title:** The seven reference reels

All seven studied on 23 Dec 2026 from video files. An earlier version was partly made by scripting Instagram's page, which its robots.txt does not allow without permission; these numbers replace it. Do not script Instagram. Use files.

"Measured" = from every frame. "Seen" = judged from stills, 4 to 6 a second. **Nobody listened to the sound**, so whether cuts land on the beat is not confirmed. Music names and creators come from the Instagram pages; files were matched to pages by exact length. File 7 had no page to match, so it is assumed to be DOQa0rhje1a.
These are examples of taste. They are not templates: choose from the footage first (`styles.md`).

## travel-styles/resolve.md

**Original title:** Travel-video techniques in DaVinci Resolve Studio 21 (installed: 21.1.1, macOS)

Researched 2026-12-22 from web sources only. Nothing was tested in Resolve.

**Evidence tags**
- `[S#]` = stated by that source (list at the end, with the version it covers).
- `[K]` = general Resolve knowledge, NOT confirmed in a source this session. Check the label in the app first.
- `[J]` = judgement: a starting value or taste call.
- "Studio" / "Free" = edition. Studio list is Blackmagic's own [S1].

**Limits of this research.** The 21 Reference Manual (about 4,400 pages) could not be read directly. Where a third-party page cites the 21.1 manual, that is second-hand. Older manual pages (18.x) were used where labels are likely unchanged. Three Blackmagic forum threads on 21.0.3 retiming would not load. Most trainer material is video and was not watched.

### Sources (version covered)
- S1 Blackmagic, Studio 21 Features list (21): https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf
- S2 TryUncle, speed ramp (21.0.2): https://tryuncle.com/learn/davinci-resolve/how-to-speed-ramp-in-davinci-resolve
- S3 DaVinci Resolve Club, clip speed (cites 21.1 manual): https://davinciresolveclub.com/change-clip-speed-davinci-resolve/
- S4 Blackmagic, About Resolve Studio 21 (21.0): https://www.blackmagicdesign.com/support/content/readme/2cda7ec076ea4b25aaa007fc68a5cbfc
- S5 RedShark, 21.0.3 notes: https://www.redsharknews.com/davinci-resolve-21.0.3-whats-new
- S6 note.com editor blog, retime ease (21.0.3): https://note.com/videolife/n/n7489cfc98815?hl=en
- S7 Exlima, Legacy Speed Mode (iPad, 21.0.3): https://exlima.net/davinci-resolve-ipad-update-legacy-speed-mode-retime-curve-explained/
- S8 DRC, frame rate (21.x; page version not stated): https://davinciresolveclub.com/davinci-resolve-frame-rate/
- S9 DRC, Speed Warp (21.1): https://davinciresolveclub.com/davinci-resolve-speed-warp/
- S10 Official manual mirror, Retime and Scaling / Lens Correction (18.6): https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part1257.htm (curves: part1274.htm)
- S11 DRC, motion blur (version not stated): https://davinciresolveclub.com/davinci-resolve-motion-blur/
- S12 DRC, transitions (version not stated): https://davinciresolveclub.com/davinci-resolve-transitions/
- S13 Blackmagic, About Resolve Studio 21.1: https://www.blackmagicdesign.com/us/support/content/readme/baf7c071c0524fbf8ccc961925c9f443
- S14 Cutsio, zoom transition (version not stated): https://cutsio.com/blog/zoom-transition-tutorial-in-davinci-resolve-smooth-zoom-blur-transition
- S15 Mimi and Mason, mask transition, caption text seen in search result only (version and app not stated): https://www.tiktok.com/@_mimiandmason/video/7299849375713414405
- S16 bysumex, Fusion mask transition (version not stated): https://medium.com/@bysumex/tutorials-how-to-make-a-mask-transition-in-davini-resolve-with-fusion-1a44e0bdf34e
- S17 DRC, text behind person (21.1): https://davinciresolveclub.com/davinci-resolve-text-behind-person/
- S18, S24 Blackmagic, 20 New Features Guide (20.0): https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf
- S19 DRC, replace sky (21.1): https://davinciresolveclub.com/replace-sky-davinci-resolve/
- S20 Official manual mirror, wipes (18.6): https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part2642.htm
- S21 DRC, image sequence (version not stated): https://davinciresolveclub.com/import-image-sequence-davinci-resolve/
- S22 TourBox, flicker (version not stated): https://www.tourboxtech.com/en/news/how-to-remove-flicker-in-davinci-resolve.html
- S23 DRC, stabilise (version not stated): https://davinciresolveclub.com/davinci-resolve-stabilize-video/
- S25 JayAreTV, Beat Detector (version not stated; updated March 2026): https://jayaretv.com/edit/davinci-resolve-ai-beat-detector-explained/
- S26 DRC, beat detection (21.1): https://davinciresolveclub.com/davinci-resolve-beat-detection/
- S27 DRC, freeze frame (21.1): https://davinciresolveclub.com/freeze-frame-davinci-resolve/
- S28 davinciresolve21.com, still duration (21.1; not a Blackmagic site): https://davinciresolve21.com/blog/davinci-resolve-photo-album-change-photo-duration
- S29 Official manual extract, Fusion 3D nodes (18): https://ltbits.github.io/davinci-resolve-manuals/DR18/DR18-RM09-FusionPageEffects.pdf
- S30 Transcript notes of Joris Hermans map tutorial (18.5): https://readray.ai/en/notes/map-animation-20260119/davinci-resolve-animated-travel-map
- S31 DRC, Film Look Creator (21.1): https://davinciresolveclub.com/davinci-resolve-film-look-creator/
- S32 RedShark, 21.1.1 notes: https://www.redsharknews.com/davinci-resolve-21-1-1-whats-new
- S33 DRC, light leaks (version not stated): https://davinciresolveclub.com/davinci-resolve-light-leaks/
- S34 DRC, aspect ratio (21): https://davinciresolveclub.com/change-aspect-ratio-davinci-resolve/
- S35 DRC, split screen (21.1): https://davinciresolveclub.com/davinci-resolve-split-screen/
- S36 Larry Jordan, Smart Reframe (19): https://larryjordan.com/articles/convert-horizontal-video-to-vertical-video-in-davinci-resolve-19/
- S37 DRC, iPhone HDR to SDR (version not stated): https://davinciresolveclub.com/iphone-hdr-to-sdr-davinci-resolve/
- S38 Blackmagic forum, DJI Air 3 D-Log M (user posts, pre-21.1): https://forum.blackmagicdesign.com/viewtopic.php?p=1154428
- S39 Blackmagic, 21 New Features Guide (21.0): https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf
- S40 DRC, background noise (version not stated): https://davinciresolveclub.com/remove-background-noise-davinci-resolve/
- S41 DRC, audio effects (version not stated): https://davinciresolveclub.com/davinci-resolve-audio-effects/
- S42 DRC, ducking (21.1): https://davinciresolveclub.com/davinci-resolve-audio-ducking/
- S43 Boris FX, ducking (version not stated): https://borisfx.com/blog/davinci-resolve-audio-ducking-tutorial-in-5-steps/

DRC = davinciresolveclub.com, an independent site. Its pages carry a "Download" button to an unrelated domain (streamly.surf): do not use it. Get Resolve only from Blackmagic or the App Store.

## travel-styles/styles.md

**Original title:** Travel video editing styles (researched 2026-12-22)

**How to read this.** `[S#]` = sourced; the page is in the source list and was read. `(J)` = my editing judgement, not sourced. In style entries, any line without a tag is (J).
**Shot lengths:** I found NO source that measures average shot length in travel videos. Every shot length below is (J) unless tagged. Treat them as starting points and change them by eye.
**Examples:** a creator is named only where a source read here supports the description. The films themselves were not watched or measured.
**Weak** = company blog, trade-blog opinion or commenters' guesses.

### Sources
S1 https://nofilmschool.com/editing-techniques-better-travel-videos (2019)
S2 https://musicbed.com/blog/?p=2458 (Li interview)
S3 https://fstoppers.com/travel/how-successfully-film-travel-vlog-518604
S4 https://www.skillshare.com/classes/Video-Editing-Transforming-Footage-into-Evocative-Travel-Stories/619628161/transcripts (Astrologo)
S5 https://de.player.fm/series/the-editing-podcast-3535813/how-to-make-travel-videos-people-will-actually-watch (episode notes)
S6 https://benkophoto.substack.com/p/a-conversation-with-filmmaker-brandon
S7 https://artlist.io/blog/beau-miles-interview/
S8 https://www.nikon.co.uk/en_GB/learn-and-explore/magazine/tips-and-tricks/cut-to-the-chase-10-tricks-to-add-pace-and-energy-to-your-edits (2025)
S9 https://read.hereandthere.club/p/how-kraig-adams-defined-an-entire
S10 https://manychat.com/blog/instagram-trends-for-creators-2026/ (weak)
S11 https://vimeo.com/27244727 (film's own page)
S12 https://www.skillshare.com/classes/Filming-Scene-Transitions-Creative-Techniques-on-a-Budget/1542694082 (Brown)
S13 https://fstoppers.com/vfx/art-creating-captivating-travel-films-210692
S14 https://musicbed.com/articles/?p=4855 (Kolder)
S15 https://musicbed.com/blog/?p=2302 (Kolder)
S16 https://musicbed.com/blog/?p=1957 (Dalessandri)
S17 https://www.premiumbeat.com/blog/editing-breakdown-watchtower-of-turkey (weak on technique)
S18 https://petapixel.com/2014/07/07/flow-motion-hyperlapse-barcelona-wont-blow-mind-itll-get-close/
S19 https://www.diyphotography.net/?p=36154 (Whitworth, 2015)
S20 https://www.provideocoalition.com/jay-christensen-a-top-gun-drone-pilot-and-videographer/ (2021)
S21 https://nofilmschool.com/2016/08/7-storytelling-techniques-you-can-learn-filmmaker-youtube-star-casey-neistat
S22 https://rosetta.to/u/digspaghetti/what-luke-korns-learned-filming-in-50-countries (interview transcript/summary)
S23 https://thetakeout.com/parts-unknown-anthony-bourdain-tom-vitale-interview-1835808638
S24 https://globalvoices.org/2019/07/21/walk-the-streets-of-japan-on-youtube-with-rambalac/
S25 https://blog.youtube/culture-and-trends/whats-all-the-noise-about-silent-vlogs/ (2021)
S26 https://naturedocumentaries.org/7876 (search result only)
S27 https://www.storyblocks.com/resources/blog/retro-video-aesthetics (2025, weak)
S28 https://rosetta.to/u/digspaghetti/natalie-lynn-makes-cinematic-videos-that-feel-like-journal-entries
S29 https://davescomputertips.com/how-itchyboots-became-a-youtube-sensation (weak: viewer's description)
S30 https://asthemagpieflies.squarespace.com/blog/howtofilmyouradventure
S31 https://theasc.com/articles/chefs-table-a-tasting-menu
S32 https://www.yahoo.com/entertainment/articles/chef-table-dp-breaks-down-170000513.html
S33 https://seasonedtraveller.com/stories/Mark-Wiens-interview
S34 https://algae-lion-9pgd.squarespace.com/articles/the-art-of-silence-with-kraig-adams
S35 https://www.socialmediatoday.com/news/instagram-shares-reels-creation-tips-in-new-guide/ (Sept 2026)
S36 https://medium.com/google-earth/how-vox-video-uses-earth-studio-for-dynamic-visual-storytelling-703fc871766e
S37 https://aescripts.com/learn/how-johnny-harris-makes-maps
S38 https://www.storybench.org/?p=12011 (Harris)
S39 https://www.storyblocks.com/resources/blog/collage-and-mixed-media-animation-in-video
S40 https://matadornetwork.com/notebook/how-to-create-a-photomotion-video
S41 https://hotelsfilmed.squarespace.com/hotel-videography/the-dos-and-donts-of-hotel-videography (weak)
S42 https://jonnyelwyn.co.uk/film-and-video-editing/inside-professional-trailer-editing/
S43 https://nofilmschool.com/how-to-edit-trailer-music (2025)
S44 https://nofilmschool.com/you-can-make-poetic-short-film
S45 https://en.wikipedia.org/wiki/1_Second_Everyday (search result only)
S46 https://later.com/blog/instagram-reels-trends (Dec 2026, weak)
S47 https://creators.instagram.com/blog/instagram-recommendations-eligibility-tips-creators (official)
S48 https://developers.facebook.com/documentation/instagram-platform/reference/instagram-media/insights (official)
S49 https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-for-2025/738034/
S50 https://support.google.com/youtube/answer/10059070?hl=en (official)
S51 https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/
S52 https://support.google.com/youtube/answer/12220281?hl=en&co=GENIE.Platform%3DDesktop (official)
S53 https://ads.tiktok.com/help/article/creative-best-practices (official, ads)

## effects-breakdown/effects-breakdown.md

The introduction and sources of this set stayed with its text.

## claude-animation-styles/claude-animation-styles.md

The introduction and sources of this set stayed with its text.

## other-notes/python-made-reels.md

**Original title:** Two reels: was it really made in Python?

Checked 22 December 2026. Links: instagram.com/reel/DhOY5pPzmkU and instagram.com/reel/DSacr7zk3JN

## other-notes/references.md

The introduction and sources of this set stayed with its text.

## other-notes/skill-repos.md

The introduction and sources of this set stayed with its text.

## repos/repos-review-2026-12-25.md

The introduction and sources of this set stayed with its text.

## forest-drive-demo/forest-drive.md

The introduction and sources of this set stayed with its text.

## animation-reels

**Original title:** Two animation reels, studied 27 December 2026

Labels: **[measured]** by script on the file; **[seen]** in still frames; **[craft]** our advice, not yet rendered; **[claim]** said by the maker. Neither soundtrack was listened to. Copy the principles, not the creators' footage, characters, handles or layouts. Do not commit the videos or stills from them.

Reels: instagram.com/reel/Ddbz2ZYIOnb (its caption says an AI video tool, invideo, rebuilt a normal clip at 12 pictures a second with paper textures, rough cut-outs and oil paint) and instagram.com/reel/DgKRNgPSUid.

## cinematic-terms/shot_camera_light_terms.md

**Original title:** Shot, camera, lens, light and composition terms, and what to do with each in DaVinci Resolve Studio

Checked 27 December 2026. Web pages were read through a tool that returns extracts, so check wording before quoting.

141 merged glossary rows. Checked 27 December 2026. Target: Resolve Studio 21.x on a Mac. **Nothing here was tried in Resolve.** This builds on the existing notes in `research/07-camera-light-framing/`, `research/10-resolve/versions-studio-and-ai-tools.md`, `research/05-animation/3d-and-realism.md` and `research/13-evidence/glossary.md`, called [Notes] below.

**How to read the marks**

| Mark | Meaning |
|---|---|
| A linked code, such as [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) | Documented: the linked page was read and supports the meaning or the tool step |
| [Notes] | Taken from the existing notes, which hold their own sources |
| [C] | Craft convention: common film-school usage, no page opened for it |
| [K] | Resolve step from general product knowledge. No manual page opened; check the menu name in the app |
| [J] | Judgement |
| [A] | Arithmetic |

**After filming?** POST = can be made in Resolve. PART = can be imitated or improved, with a visible limit. FILM = must be filmed. FIX = Resolve only repairs or protects it.

**Source codes:** [SB](https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots) StudioBinder shots; [SL](https://www.studiobinder.com/blog/film-lighting-terms/) StudioBinder lighting; [CU](https://filmglossary.ccnmtl.columbia.edu/term) Columbia Film Language Glossary (term list only, used for names); [WK](https://en.wikipedia.org/wiki/Glossary_of_motion_picture_terms) Wikipedia film glossary; [ST21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) Blackmagic's 21.1 Studio feature list; [N21](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf) Blackmagic 21 New Features Guide; [FX17](https://ltbits.github.io/davinci-resolve-manuals/DR17/DR17-RM-12–ResolveFXOverview.pdf) Blackmagic Resolve 17 manual, Resolve FX part (old, but official); [CI](https://davinciresolveclub.com/davinci-resolve-inspector.md) and [CS](https://davinciresolveclub.com/davinci-resolve-stabilize-video.md) DaVinci Resolve Club, a third-party guide; [FI](https://blog.frame.io/2024/08/15/what-is-resolves-new-film-look-creator-plugin/) Frame.io; [A17](https://www.apple.com/qa/iphone-17-pro/specs/) [A13](https://support.apple.com/en-ie/111873) [FCC](https://www.apple.com/newsroom/2025/09/apple-announces-final-cut-camera-2-0/) Apple; [I360](https://www.insta360.com/product/insta360-oners) [BT](https://onlinemanual.insta360.com/oner/en-us/editing/bullettime) Insta360; [TU](https://tryuncle.com/learn/davinci-resolve/davinci-resolve-360-video-editing-tutorial.md) third-party 360 tutorial; [FT](https://forum.blackmagicdesign.com/viewtopic.php?p=733857) Blackmagic forum.

## cinematic-terms/files_storyboard_editing_sound.md

**Original title:** File management, storyboarding, timeline, cutting, pacing and sound in DaVinci Resolve Studio 21.x (Mac)

Checked 27 December 2026. Web pages were read through a tool that returns extracts, so check wording before quoting.



### How to read these notes

**In short.** Every claim carries a mark. Resolve 21.1.1 is the version tested on this Mac; the newest feature lists read were for 21.0 and 21.1. Menu names from the 18.6 manual should be checked on screen before they are taught as exact.

**What the sources say**

| Mark | Meaning |
|---|---|
| **[Doc]** | Read this session in the linked page. "18.6" means the older official manual on a mirror |
| **[Notes]** | Already in this project's notes, taken there from the 20.3/21 manual or another named source. File named; not reopened |
| **[Tested]** | Done in Resolve 21.1.1 on this Mac with generated clips, per `10-resolve/feature-coverage.md`. It means the **function** worked, mostly by script. The menu words and keys beside it come from the notes or manual, and were not themselves tested |
| **[Craft]** | Normal film-trade usage. No opened source unless linked |
| **[Judgement]** | A recommendation made here |
| **[Check]** | General knowledge of Resolve, no page opened that confirms it. Check on screen before relying on it |

**Advice and working**

- Nothing here was tested with real Insta360 or iPhone files. Camera-specific advice is [Judgement] unless linked.

**Not known**

- Direct downloads from `blackmagicdesign.com` and `documents.blackmagicdesign.com` were blocked. They were read through a web reader that returns extracts and stops part-way through long PDFs, and may contain reading slips. The 21 New Features Guide body was cut near page 48, so for its Cut/Edit, Media and Fairlight chapters only the contents list was seen.
- The shared page-reading allowance ran out. Pages found but **not opened**: StudioBinder film editing techniques, No Film School editor glossary, Frame.io editing stages, Pressbooks sound chapter, Insta360 forum INSV/LRV thread, Apple thread on extra iPhone audio tracks. They are not used as evidence.

## cinematic-terms/colour_effects_delivery.md

**Original title:** Colour, effects and delivery: terms and Resolve 21.x workflow for Insta360 ONE RS, iPhone 13 mini and iPhone 17 Pro

Checked 27 December 2026. Web pages were read through a tool that returns extracts, so check wording before quoting.

**Written:** 27 December 2026. **Marks:** **D** documented (source linked), **T** tested in this project on Resolve Studio 21.1.1 on a Mac, with generated clips only, **C** craft convention or standard industry meaning, **J** my judgement or arithmetic.

**Read this first**
- No step below was tried on real footage from these three cameras. The project's test sheet covers generated clips only (T: `10-resolve/feature-coverage.md`).
- "manual" links go to a third-party rewrite of Blackmagic's 20.3 manual and 21 New Features Guide. The project found it faithful in spot checks. Blackmagic's own PDFs could not be downloaded here; one was partly read through a fetch tool. Treat exact menu wording as "check on screen".
- "Changelog" means Blackmagic's entries returned by Resolve's own connection on the Mac (versions 19.1.1 to 21.0.4). The nearest public page is [Blackmagic, About DaVinci Resolve 21](https://www.blackmagicdesign.com/us/support/content/readme/59dd4eef1f4941c29fb8dc48b33f5c87), which was found but not opened. The changelog returned no entries after 21.0.4, so 21.1 comes from [Newsshooter, Resolve 21.1](https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/).
- Existing notes already cover basic theory, palettes, skin, Mac gamma and matching basics. This file adds to them.
- **Updates to the older notes:** Insta360 was not covered there. HLG conversion changed in 20.2. Apple now documents that Log 2 uses its own gamut, not Rec.2020. Picture in Picture is a ready effect since 21. ProRes RAW decodes since 20.2.
- Most web pages were read through a fetch tool that summarises them, so short quotes are from those summaries. The Studio list is for version 21, not 21.1.

## cinematic-terms/insta360_one_rs_files.md

**Original title:** Insta360 ONE RS files in DaVinci Resolve Studio (wide lenses and 360 lenses)

Checked 27 December 2026. Web pages were read through a tool that returns extracts, so check wording before quoting.

**How to read this.** All pages were checked on 27 December 2026. "Page date" is the date printed on the page, where there is one. Labels: **[Doc]** = the maker documents it. **[User]** = a reviewer, forum or third party reports it. **[Judgement]** = my reasoning, not tested. Nothing here was tested in Resolve or on real ONE RS files. Pages were read through a fetch tool that summarises them, so check exact wording before quoting. Pages that could not be opened are listed under Gaps.

## cinematic-terms/iphone_files.md

**Original title:** iPhone 13 mini and iPhone 17 Pro files in DaVinci Resolve Studio 21.x

Checked 27 December 2026. Web pages were read through a tool that returns extracts, so check wording before quoting.

Checked 27 December 2026. Labels: **[D]** documented by the maker (or in its manual or release notes), **[R]** reported by reviewers, users or independent sites, **[J]** judgement or arithmetic. Nothing here was tested on real footage in Resolve.

How sources were read: pages were read through a fetch tool that returns summaries, often from stored copies, so wording is paraphrased unless in quotes. Direct download of support.apple.com and documents.blackmagicdesign.com was blocked. The Resolve 21 manual was read on a mirror (docs.imaster.org). Resolve release notes for 18.0.1 to 21.0.4 came from the changelog built into Blackmagic's Resolve connection ("Resolve changelog" below, no URL). Later versions came from Newsshooter and RedShark.

Latest version found: **Resolve 21.2.1**, reported 2 Dec 2026 — [Newsshooter](https://www.newsshooter.com/2026/12/02/blackmagic-design-davinci-resolve-21-2-1/).

## HDR, surround and 3D, 27 December 2026

Pages were read through a summariser, so exact wording may differ. D = documented, T = tested on made-up files, J = judgement.

- YouTube Help: [HDR](https://support.google.com/youtube/answer/7126552?hl=en), [encoding](https://support.google.com/youtube/answer/1722171?hl=en), [3D videos](https://support.google.com/youtube/answer/7278886?hl=en), [5.1 on TV](https://support.google.com/youtube/answer/11904456)
- Dolby: [Instagram FAQ](https://professionalsupport.dolby.com/s/article/Meta-Instagram-Dolby-Vision-FAQs-for-Content-Creators?language=en_US), [general FAQ](https://professionalsupport.dolby.com/s/article/General-Dolby-Vision-FAQs?language=en_US), [Resolve page](https://professionalsupport.dolby.com/s/article/Davinci-Resolve?language=en_US), [8.4 in Resolve](https://professionalsupport.dolby.com/s/article/Best-Practises-Create-Dolby-Vision-Profile-8-4-using-DaVinci-Resolve-with-an-external-HDR-display?language=en_US) (written for Resolve 18), [Meta news](https://news.dolby.com/en-WW/272004-dolby-and-meta-expand-dolby-atmos-and-dolby-vision-across-meta-s-ecosystem/)
- Meta Engineering: [Dolby Vision, 2025](https://engineering.fb.com/2025/11/17/ios/enhancing-hdr-on-instagram-for-ios-with-dolby-vision/), [HDR Reels, 2023](https://engineering.fb.com/2023/07/17/video-engineering/hdr-video-reels-meta/)
- Apple: [iPhone 17 Pro](https://support.apple.com/en-us/125090), [iPhone 13 mini](https://support.apple.com/en-ie/111873), [TN3145, HDR labels](https://developer.apple.com/documentation/technotes/tn3145-hdr-video-metadata.md), [Spatial Audio files](https://developer.apple.com/videos/play/wwdc2025/251/?time=1005)
- [ITU-R BT.2408-9](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BT.2408-9-2026-PDF-E.pdf)
- Resolve: [Fairlight guide 20, immersive lesson](https://docs.imaster.org/fairlight-audio-guide-r20/l11-exploring-immersive-audio-integration), [21.2.1 changes](https://www.newsshooter.com/2026/12/02/blackmagic-design-davinci-resolve-21-2-1/), [8.4 without analysis](https://daejeonchronicles.com/2023/10/30/dolby-vision-profile-8-4-update/)
- Secondary: [PQ refused by Reels, 2024](https://community.adobe.com/t5/premiere-pro-discussions/instagram-reels-how-to-upload-hdr/m-p/13544657), [Shorts HDR, 2023](https://gadgetstouse.com/blog/2023/09/20/upload-extra-bright-hdr-youtube-shorts/), [Atmos on YouTube](https://pointerclicker.com/does-youtube-support-dolby-atmos/), [spatial video on YouTube](https://www.iphoneincanada.ca/2026/12/09/youtube-now-supports-3d-spatial-videos-from-iphone-and-vision-pro/), [Eclipsa devices](https://spatial9.ai/blog/eclipsa-audio-youtube-creators) and [Eclipsa from Resolve](https://spatial9.ai/blog/davinci-resolve-to-eclipsa-audio-workflow) (the last two are from a company selling a converter)
- Not opened: the Blackmagic forum threads on 8.4 and Atmos MP4 export refused to load.
