# Mixed media, paper looks and image-led explainers

Print, cut-out, doodle and scrapbook recipes, and the Vox-style method.

## Mixed media in depth

*From `clips-and-motion/06-animation-styles.md`, section 3. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion06-animation-stylesmd)*

**Meaning:** several techniques or materials combined. In social editing it mostly means real footage plus paper, drawing, print or paint. [secondary] base definition: StudioBinder above; second sentence [craft].

### What makers actually report
| Maker | Method and numbers |
|---|---|
| Thoughts on Threes, *Rite Of Way* | Animate and get motion approval **before** printing. 8 fps = one page per second. After Effects sequence, Photoshop contact sheet, print, scan, colour-correct. Print shifted colours strongly; blue ink ran out; dirty scanner feeder left a black line. [primary] https://thoughtsonthrees.substack.com/p/smell-o-vision-making-fully-printed |
| Same, *Shepherd* | 6, sometimes 4 fps to reduce drawings; made in one weekend; eight frames on the example US Letter sheet; fed in stacks, "a little wonky" scans kept as style. [primary] https://thoughtsonthrees.substack.com/p/shepherd-short-film-breakdown |
| Same, digital + print loop | Posterize to 8 fps; rotate paper texture every 3 frames; white duplicate with wiggle under the art to imitate misregistration; then print, scan, correct, resequence. [primary] https://thoughtsonthrees.substack.com/p/house-md-made-difficult |
| Ade, receipt printer | Loop from archive.org footage; 7-15 fps, 15-20 frames; black/white dither; print about 4x what is needed; scan, then skew corners to align. [primary] https://ade3.substack.com/p/an-obsession-demonstration |
| Hiyka; Cal Lim; Frahan Butt | Print, draw/cut/tear, rescan. Hiyka: 24 fps reduced to 12, 8 or 10; some over 10 h. Lim: about 5 days to a week. Butt: X-Acto cut, scan, Photoshop, After Effects. [primary quotes in secondary] https://www.storyblocks.com/resources/blog/collage-and-mixed-media-animation-in-video |
| Said The Whale, "UnAmerican" (dir. Johnny Jansen) | 2,250 printed photos, stop motion. Timed animatic first, timecode on each print, long moves divided by frame count. [secondary] https://www.diyphotography.net/?p=111382 |
| Em Cooper, "I'm Only Sleeping" | Oil paint on celluloid under a camera; 1,300 paintings; aim about 2 s = 16 frames a day. [primary interview] https://awn.com/animationworld/em-cooper-talks-john-lennon-and-her-im-only-sleeping-music-video |

**Count before starting:** frames = seconds x drawing rate. 10 s at 8 fps = 80 frames = 10 sheets of 8. At 12 fps = 120 frames = 15 sheets (arithmetic). At 2 min of hand work each, 80 frames is about 2 h 40 min before scanning [craft; time one sheet first].

### R1. Real print-and-scan (D3-4) [craft, built from the accounts above]
1. Lock a 3-8 s shot: clear shape, plain background, no critical speech sync. Keep the original for the rest.
2. Export at 8 fps, 8 frames a page with white gaps, page number and corner crosses. Test-print one page to check colour.
3. Print one spare set. Plain paper for marker; thicker paper for wet paint. Let it dry before scanning; **never put paint, glue, tape or loose scraps through a document feeder**, use the flatbed.
4. Mark each frame with one rule only: outline the person, colour the jacket, or tear the edge. Keep the face readable.
5. Scan all at one resolution with auto-colour and auto-crop off; 300 dpi if frames fill half the page width. Phone copy: fixed overhead tripod, locked exposure and white balance, even light.
6. Crop, align by the crosses, leave a little wobble. Import as an 8 fps sequence in a 24 fps timeline (each frame held 3).
7. Cut in for a few seconds at the chorus, reveal or memory; return to clean video. Add light paper sound.

[tested] FFmpeg 6.1, synthetic 4 s 1080p24 clip. Sheets, then crop back, gave 32 cells in the right order and 96 frames at 24 fps, matching a directly stepped copy (SSIM 0.994). No real printer or scan was involved, so alignment and colour are untested.
```
ffmpeg -i shot.mov -vf "fps=8,scale=1120:630,tile=2x4:margin=80:padding=40:color=white" sheet_%03d.png
# cell column c (0-1), row r (0-3): crop=1120:630:(80+c*1160):(80+r*670)
ffmpeg -framerate 8 -i cell_%04d.png -vf "fps=24,scale=1920:1080" back.mov
```
This is for 16:9 frames. For 9:16 use a different tile, e.g. 4x2 with tall cells. Add the crosses and numbers separately.

### R2. Printed-frame look, fully digital (D2) [craft]
1. Duplicate the shot; step the copy to 8 or 12 fps. Resolve: a Stop Motion effect or stepped retime [U]; or FFmpeg below.
2. Lower saturation and contrast slightly, lift blacks to dark ink.
3. Add paper by multiply at 20-50%. Change crop/rotation **only when the held picture changes**, from 4-6 real scans.
4. Shift one colour 1-3 px; add halftone if wanted; move the whole print 2-6 px per held frame.
5. Optional white border, torn edge, shadow. Titles stay sharp above it.

[tested] The chain below ran and gave 32 unique pictures held across 96 frames. It proves the timing only; it was run on a test pattern and the look was not judged on real footage. It adds noise, not a paper scan.
```
fps=8,eq=saturation=0.8:contrast=0.92:brightness=0.03,rgbashift=rh=3:bv=2,noise=alls=14:allf=t,scale=1960:-2,crop=1920:1080:x='20+6*sin(n*12.9)':y='11+5*sin(n*78.2)',fps=24
```
### R3. Cut-out on paper (D3) [craft]
1. Choose a photo with a complete outline and rights to use it.
2. Mask it; simplify the edge as scissors would; expand 6-15 px and fill off-white for the border.
3. Shadow: short, soft, same direction on every piece. Slight brightness variation, not heavy grain.
4. Put on a paper scan. One flat accent shape behind the head or object.
5. Move in 2-4 poses on twos or threes: slide, 2° tilt, settle. Then hold. Arms or jaw may be separate pieces, but not on real people in serious stories.
6. Camera push stays smooth on ones and very small. Fusion path: 04 §3b no. 22.

### R4. Hand-drawn outlines and doodles over footage (D2-4)
A Procreate tutorial uses a short clip, 12 fps, onion skin under 40%, low-jitter brush, all line art before colour, and smear lines only on the fastest frames. [secondary, individual blog] https://luchher.pages.dev/posts/how-to-create-a-rotoscope-animation-using-procreate
1. Pick 1-4 s with a clean silhouette [craft, all steps below]. 3 s at 8 fps = 24 drawings.
2. Export stepped stills; draw on a **transparent** layer; export PNGs with alpha.
3. Draw only what adds meaning: movement line, crown, arrow, circle, outline on the beat.
4. Low-effort version: 3 versions of the same doodle, cycled every 3 frames, and tracked to the object.
5. Composite over full-rate footage. For fast limbs, step the footage too during that short burst or the outline will slide off.
6. Automatic version: outline from a person mask, simplified and roughened. Looks more regular than hand work.

### Looks from the mixed media reel

*From `animation-reels.md`, 27 December 2026. [Sources and marks](../13-evidence/sources-and-labels.md#animation-reels)*

These sit beside R2 to R4. The timing of the reel itself is in [reference videos](../02-styles/reference-videos.md).

| Look | What is seen | How to make it [craft] |
|---|---|---|
| Red silhouette | Person filled with flat dark red (about #7c1218), rough off-white edge, dry-brush gaps at the bottom, over real street video. It wipes on from left to right, piece by piece. | Person mask in Resolve (Magic Mask); fill red; expanded rough copy in off-white behind; dry-brush matte at the bottom; animated wipe mask. |
| Real person, painted world | Person stays real with a white torn edge; street becomes flat colour blocks without signs or windows. | Mask and border as above. The background needs hand-painted frames or an AI restyle; a blur or posterise filter only approximates it. |
| Oil-paint landscape | White edge arrives on the person first; paint then spreads from foreground to sky over about 1 s. | Make one painted version, then reveal it with a rough brush matte in depth order. A nearly still camera is easiest. |
| Scribble outline | Loose crayon line around a real person, redrawn on each held picture; cream-yellow changes to pink-red. | Outline from the person mask, roughened; new variation every second frame. See R4. |
| Torn paper window | Grey paper frame (about #999088) with a hole that changes shape on each held picture; white flame-like lines around the person. | Three or four scanned torn-paper mattes, alternated every second frame; flame lines drawn or made from the mask edge. |

**Recipe [craft; red silhouette rendered in Python and laid over a clip in Resolve, 24 fps, drawn person, 28 December 2026]**
1. Pick a 1-2 s shot with one clear person and a clean outline.
2. Keep the original on V1. Make the person mask and check hair, hands and straps.
3. Choose **one** look from the table and three or four colours for the whole video.
4. Put the treated layer at 12 pictures a second in a 24 fps timeline (every second frame). In a 25 or 30 fps timeline, still hold each picture for two frames. **Hold the footage under it for the same two frames during the burst.** With the footage left smooth, the real arm and leg slid out from under the silhouette on every second frame.
   Dry-brush gaps show the person's own clothes, not the street, unless there is a clean background behind.
5. Change edge, texture and torn shape only when the picture changes, never in between.
6. Keep titles and slow camera moves smooth.
7. Show a little of the real clip first, or beside it, so the change is understood.
8. Watch once at normal speed: face readable, border not crawling, no flicker that is tiring.

**Without AI:** silhouette, white edge, scribble outline and torn window. **Needs painting or AI:** the painted street and landscape. The caption credits invideo's AI agent for the frames [claim]. Check platform rules before posting realistic AI-altered footage.

**Good for:** openings, travel moments, dance, fashion, a change of time or mood. **Avoid for:** shots the viewer must study, crowds, or the whole length of a long video. [craft]

### R5. Photo scrapbook (D2) [craft; good for travel]
1. 5-12 photos with one story order. Add real tickets, map, handwritten place and date. Hide booking codes, addresses and faces that should not be public.
2. Scan or shoot them on real paper, or place on a paper scan with border, tape and shadow.
3. Each photo lands in 3 poses, then holds 1.5-3 s. Stagger; do not move all.
4. Move across one large page by smooth camera, then push into one photo and match-cut to its live video.
5. Two paper sounds, not one per item.

### Textures and licences
- **Safest:** scan your own paper, tape, cardboard and brush marks [craft].
- **ambientCG:** CC0; commercial use, no credit, raw redistribution allowed. [primary] https://docs.ambientcg.com/license
- **Library of Congress Free to Use sets:** described as "rights-free"; maps, travel and WPA posters, advertising, tickets and programmes. The page gives no detailed licence, so check each item's record. [primary] https://loc.gov/free-to-use
- archive.org is **not** a guarantee: check the item [craft]. OpenGameArt and Smithsonian were found in search only (snippet only); licences vary by item.
- Avoid real newspaper pages, logos, banknotes and other people's collage scans as decoration unless cleared. Save the link, licence and date with each file [craft].

---

## Vox-style, image-led explainer

*From `clips-and-motion/06-animation-styles.md`, section 4. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion06-animation-stylesmd)*

**In plain words:** a narrator makes one point; the screen shows the photo, paper, map or chart that proves or explains it; design joins them. It is a way of building an argument, not a paper-texture preset [craft].

### Makers' own accounts
- **Estelle Caswell:** energy goes in before script lock; archive search happens *during* research; "the baked in priority is always the visual evidence"; animation is "like number nine on that list"; she mostly cuts because transitions carry no story meaning; when shown a formal commercial board pipeline: "Never heard of that process." [primary] https://www.schoolofmotion.com/blog/estelle-caswell-vox-podcast
- **Joey Sendaydiego, art director:** joins during script writing; finds one unique "anchor" (flying words; construction-paper craft; a paper clock becoming a pie chart); sketches in After Effects; map borders are checked. Not too perfect, because it could look "more like an ad than an editorial piece". Two to three weeks maximum. [primary] https://www.storybench.org/?p=21229
- **Sam Ellis, Atlas:** research, script, story editor, record voice after lock, After Effects, edit; usually solo with art-director notes; 4-6 weeks typical [primary] https://www.storybench.org/?p=12232 . He also says "I kind of do visuals first, but it's very surface-level" [primary] https://www.storybench.org/?p=14818
- **Joss Fong:** every Vox video had script editors; fast opening; music changed about every 20 s, its starts and ends acting as cues; avoid instruments that compete with the voice pitch. Premiere for edit, After Effects for motion. [primary] https://www.theopennotebook.com/2020/01/07/videogram-how-a-vox-video-explains-the-science-behind-the-first-photo-of-a-black-hole/ Her later channel Howtown: about six weeks per feature, about half on research. [primary] https://www.storybench.org/?p=24033
- **Ed Vega:** seven-moment structure tested with experts; screen-in-screen, corner pinning, CRT-like jitter; notes that photo choice and camera angle can imply a judgement. [primary] https://www.storybench.org/?p=22821
- **Phil Edwards** (former Vox): collects assets after research, then writes with visuals central; adds drawings and 3D so it is not "an archive dump". [secondary] https://theexplainers.substack.com/p/making-the-trivialnontrivial-how
- **Kurzgesagt, vector contrast:** research, script (about a dozen drafts), sketching and illustration, then voice, which sets animation timing, then music. [primary] https://kurzgesagt.org/youtube/

**Conflict to respect:** there is no single "Vox storyboard method". Caswell did not use formal boards. The board below is our addition because it saves a solo editor from animating the wrong thing.

### Working method [craft]
1. **Question and answer:** one sentence each. List claims with a source.
2. **Evidence hunt while writing:** photo, document, map, number, object, original footage. No visual evidence: write differently, or use an honest diagram.
3. **Table, one row per sentence:** `narration | what viewer must understand | evidence + source/licence | picture type | one movement | on-screen words | seconds`.
4. **Choose one anchor** from the subject itself: a receipt for prices, a ticket for travel, a file for law.
5. **Rough board:** phone photos of thumbnail sketches, or grey boxes with the temporary voice. Watch once with no animation. Fix story here.
6. **Record final voice**, then set durations.
7. **Treat images as one family:** same crop logic, 1-2 paper stocks, 2 fonts, 3 colours, one shadow direction. Black-and-white images + one accent joins mixed sources. Do not alter evidence; label reconstructions.
8. **Movement has a verb:** reveal, compare, connect, count, zoom to detail, cross out. If no verb fits, hold or cut.
9. **Build order:** all stills, then moves on key claims, then textures, then sound. Leave ornaments last so they can be dropped.
10. **Check:** facts, borders, names, dates, rights; phone-size reading; then remove the weakest third of the effects.

| Sentence type | Picture | Movement |
|---|---|---|
| "This person decided..." | Cut-out + dated document | Person lands, highlight one line |
| "It was here" | Map | Wide, one push, one label |
| "It doubled" | Two bars or stacked objects | First holds, second grows |
| "A led to B" | Two pieces of evidence | Line drawn between them |
| "But that is wrong" | Same image again | Strike, replace, hold |
| Feeling or consequence | Full live shot or photo | None, or a slow push |

**Outside recreation of the look** (Lewis McGregor, not a Vox account): render graphics at 12 fps in a 24 fps edit; grow a rough-edged lower third in irregular steps, text a few frames later; 5-6 textures; brief blur centred on the camera-move cut; light edge blur and colour fringing. [secondary] https://www.premiumbeat.com/blog/replicating-vox-motion-graphic/ No opened Vox account confirms 12 fps.

**Time [craft guess, not sourced]:** for a first 60 s version allow 1-2 days research/script, half a day collecting, 1-2 days build. Start with 20-30 s.

---
