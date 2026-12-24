# 06 Animation styles and mixed media for online video
Researched 2026-12-22. Extends `01-styles.md` (styles 8-11, 20-22) and `04-motion-resolve.md` (curves, frame tables, build paths). Those numbers are not repeated here.

**Labels.** [primary] = maker, platform or official page. [secondary] = write-up about someone else. [opinion] = vendor or unsupported view. **[craft] = our own suggestion, no source.** [U] = Resolve/Fusion name from working knowledge; confirm in the app. [tested] = run here. Pages were read through an extraction tool, often from stored copies: re-check wording before quoting. **No video was watched**; named examples are only what the cited page says about them.

## 0. The short version [craft unless linked]
1. Style = *what it is made of* (photo, paper, vector, 3D) + *how it moves* (smooth or stepped) + *what it is for* (prove, explain, feel). Choose in the order purpose, material, movement.
2. Best value for one person: photo cut-outs on paper, stepped text and graphics, doodles over a few seconds of live footage, 2.5D photos, maps. Poor value: character animation, claymation, full frame-by-frame.
3. Makers of real printed animation reported here work at about 4-15 fps, so few drawings are needed (section 3).
4. Step the graphics, not the footage, camera move or body text.
5. Vox-type work is mostly research and script. The picture is evidence for the sentence; animation comes late (section 4).
6. One signature device per video, used with restraint, beats six effects.

## Reference reels: content UNKNOWN
`Ddbz2ZYIOnb` (sender's label: mixed media animation) and `DgKRNgPSUid` (sender's label: animation styles). Instagram refused automated reading (robots rule); one search per ID found no caption. Nothing below describes or is based on them. To study them: a screen recording or a few screenshots from the person, then the reference-style-study skill.

---
## 1. Motion graphics from zero
**What it is:** animated graphic design, i.e. text, shapes and graphics moving to carry a message. [secondary] https://www.wyzowl.com/types-of-animation ; https://www.studiobinder.com/blog/types-of-animation-styles/

| Word | Plain meaning | Practical use [craft] |
|---|---|---|
| Keyframe | A marked moment: "be here now". The computer fills the frames between marks. [secondary] https://www.studiobinder.com/blog/types-of-animation-styles/ | Two marks make a move; the curve between them gives character |
| Timing | How many frames an action takes; sets speed, weight and mood (see Disney list) | Heavy = longer. Small = shorter |
| Easing ("slow in, slow out") | More frames near start and end, fewer in the middle (Disney list) | Entering: fast then settle. Leaving: slow then fast. Curves in 04 §1a |
| Anticipation | Small preparation before the action (Disney list) | A tiny backward pull; skip on captions |
| Overshoot | Goes slightly past the mark and settles; related to follow-through | Playful objects only; not serious topics |
| Overlap / stagger | Parts move at different rates (Disney list) | Items start 2-6 frames apart, not all together |
| Hold | Nothing moves, so the viewer can read. A "moving hold" keeps a tiny life | Usually longer than the move |
| Arc | Natural motion curves; machines go straight (Disney list) | Curve the path of thrown or drifting paper |
| Staging | Direct attention to what matters (Disney list) | One strong mover at a time |
| Boil | Outlines change slightly each drawing, so a still picture feels alive | 2-4 alternating drawings |

**Disney's 12 principles:** squash and stretch; anticipation; staging; straight-ahead / pose-to-pose; follow-through and overlap; slow in/slow out; arcs; secondary action; timing; exaggeration; solid drawing; appeal. From Johnston and Thomas, *The Illusion of Life* (1981). [secondary] https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation For text and photos the useful six are staging, timing, slow in/out, anticipation, overlap, arcs [craft].

**Frame rate and "on twos".** On ones = 24 new drawings/s, for fast detailed action; on twos = 12, the common default; on threes = 8, for slower scenes and often anime. They can be mixed. [secondary] https://www.idtech.com/blog/what-does-animating-on-ones-twos-and-threes-mean *Into the Spider-Verse* animation supervisor Josh Beveridge: "we're animating on twos", linked to a crisper pop-art look. [primary quote in press] https://gizmodo.com/how-spider-man-into-the-spider-verses-technical-wizard-1831179866
- 24 fps timeline divides cleanly into 12, 8, 6, 4. A 30 fps timeline divides into 15, 10, 6, 5; 12 or 8 fps there gives uneven holds (arithmetic). Use a 24 fps timeline for stepped work [craft].

**Motion blur.** 180° shutter is the usual cinema setting: about 1/48 s at 24 fps. Smaller angles look stuttered; larger ones smeared. [primary] https://www.reddigitalcinema.com/red-101/shutter-angle-tutorial Real stop motion has no natural blur; Joey Korenman's lesson adds only a very small amount. [primary] https://www.schoolofmotion.com/blog/stop-motion-after-effects So: smooth graphics = 180° blur; stepped paper = none or nearly none [craft].

**Motion comfort.** Movement, size change and parallax can cause dizziness, nausea and headache in people with vestibular disorders. Colour and opacity changes are not counted as motion; the page does not mention blur. Written for web interaction, editor's draft. [primary] https://w3c.github.io/wcag/understanding/animation-from-interactions.html Therefore a fade is the gentlest entrance; avoid constant full-screen zoom and parallax [craft].

---
## 2. Map of animation styles
Definitions marked W = https://www.wyzowl.com/types-of-animation, B = https://www.studiobinder.com/blog/types-of-animation-styles/ (both [secondary]). Everything else in the tables is **[craft]**. Solo: Y = practical with Resolve Studio/Fusion + Python + phone or scanner; P = short pieces only; N = buy, commission or avoid. D = difficulty 1-5. Examples are listed by the cited page; not watched.

### Flat, drawn and character
| Style | Recognise / feeling | Good for | How made | Solo, D | Wrong when | Example |
|---|---|---|---|---|---|---|
| 2D vector / flat | Clean shapes, solid colour; clear, friendly, can be corporate | Systems, abstract ideas, no footage | Lines and shapes defined by maths, sharp at any size (B); Fusion shapes or Python | Y 3 | Real people or proof are needed | Kurzgesagt; process in §4 https://kurzgesagt.org/youtube/ |
| Line drawing | A line draws itself; thoughtful, light | One object, route or idea | Path write-on; few drawings with boil | Y 2 | Busy background | - |
| Whiteboard | Hand or pen draws as story unfolds; teaching, now familiar | Lessons, step order | Illustrator filmed drawing (W); film your own hand from above | Y 2 | Emotional or premium story; stock "hand" template | Northwestern Medicine https://www.youtube.com/watch?v=mxSSDmqT9sw (W) |
| Character, keyframed 2D | Joints rotate, key poses in-betweened (W); warm | Situations without footage | Rigged layered drawing | P 4 | Only a fact must be shown | Airbnb "Breaking Down Walls" https://www.youtube.com/watch?v=BpAdyFdE3-c (W) |
| Cel / frame-by-frame | Every frame drawn (W, B); organic, expensive | 1-3 s accents: smoke, splash, sparks | Tablet, 8-12 drawings/s | P 5 | Deadline is tight | *Spirited Away* (B) |
| Rotoscope | Real movement, hand-drawn surface; dreamlike | Clear silhouettes: dance, walking, sport | Trace footage frame by frame (W, B) | P 4 | Busy crowd; face likeness matters | *A Scanner Darkly* (B) |

### Paper, photo and real objects
| Style | Recognise / feeling | Good for | How made | Solo, D | Wrong when | Example |
|---|---|---|---|---|---|---|
| Cut-out / collage | Photo cut-outs, visible edges, shadows; editorial, witty | People, objects, history, opinion | Mask, edge, shadow, paper; recipe R3 | Y 3 | Grief or evidence photos would look mocked or altered | Makers in §3 |
| Mixed media on live footage | Doodles, paint, torn paper over real video; energetic, personal | Dance, fashion, music, travel moments, portraits | R1, R2, R4 | Y 3-4 | Viewer must study the footage | PayPal "Security" https://vimeo.com/93420559 (W: animation over live action) |
| Stop motion | Real objects in small steps; tactile (W, B) | Food, products, stationery | Phone on tripod, fixed light and exposure, 8-12 photos/s | Y 3 | Object cannot be controlled | *Isle of Dogs* (B) |
| Claymation | Clay, fingerprints; charming, slow (W, B) | Very short brand moment | Same with clay | P 5 | Regular uploads | *Wallace & Gromit* (B) |
| 2.5D photo parallax | Layers of a still separate as camera drifts; reflective | Archive, landscapes, portraits | Cut layers, fill background, small camera move | Y 3 | News evidence altered by fill; hair-heavy edges | A 2024 Vox explainer opening, called "a 2.5D sort of situation" by Ed Vega https://www.storybench.org/?p=22821 |
| Photo scrapbook | Prints, tape, tickets, handwriting; memory | Travel, family, events | R5 | Y 2 | Technical content | - |

### 3D and designed form
| Style | Recognise / feeling | Good for | How made | Solo, D | Wrong when | Example |
|---|---|---|---|---|---|---|
| Isometric | Fixed angled view, no vanishing point; tidy model world | Processes, buildings, logistics | Vector at a set angle, or 3D orthographic camera | P 4 | Human story | - |
| Low-poly / 3D product | Facets, or studio-lit object; modern | Parts, mechanisms, places not filmable | 3D software; cutaway of parts (W "mechanical") | P 4-5 | A real close-up is available | "How a Car Engine Works" https://www.youtube.com/watch?v=ZQvfHyfgBtA (W) |
| 3D type | Letters with depth and light; big statement | Titles, 1-4 words | Fusion Text3D | Y 3 | Sentences | - |
| Liquid | Blobby joins, drips; playful | Music, drinks, brand accents | Blur + threshold, or drawn | P 4 | Serious facts | - |
| Morph | One shape becomes another; "this turns into that" | True transformation or comparison | Match shapes, in-between them | P 3-4 | The link between shapes is false | - |

### Digital, print and information
| Style | Recognise / feeling | Good for | How made | Solo, D | Wrong when | Example |
|---|---|---|---|---|---|---|
| Glitch | Colour split, slices; broken, tense | Tech failure, interruption | Short 3-6 frame bursts | Y 2 | Decoration on calm footage; flashing | - |
| Pixel art | Large square pixels, few colours; game nostalgia | Gaming, maps, humour | Draw small, enlarge with nearest-neighbour | Y 3 | Detail or text needed | - |
| Kinetic type | Words are the image, often timed to voice (W) | Strong short lines | Word timing + title animation | Y 2-3 | Long story (W); weak wording | Apple https://www.youtube.com/watch?v=66XwG1CLHuU (W) |
| Data / map | The change in chart or map is the argument | Routes, comparisons, history | Python from real data, Resolve for camera and labels | Y 3-4 | No reliable source | Vox Atlas https://www.storybench.org/?p=14818 |
| UI animation | Interface parts move; product clarity | Apps, tutorials | Screen capture, rebuilt panels | Y 2-3 | Invented screens look real | Slack https://www.youtube.com/watch?v=W8_tGC8pNvI (W: motion graphics) |
| Comic / halftone | Dots, ink line, panels, held frames; punchy | Action, humour, profile | Threshold, halftone, on twos | Y 3 | Skin tone or product colour must be true | *Into the Spider-Verse* (B; Gizmodo above) |
| Risograph / print texture | 2-3 inks, grain, colours slightly misaligned; indie | Posters, titles, music | Split to 2-3 inks, multiply, small offset, paper | Y 2-3 | Accurate colour needed | Digital misregistration steps by Thoughts on Threes, §3 |
| AI-generated | Often smooth, texture drifting; variable | Backgrounds, impossible scenes | Generate, then select, edit and composite | Y 2 | Real events, real people, factual proof | - |

**Mug Advanced Halftone** for the halftone/riso looks: Resolve and Fusion, five dot shapes, grid, jitter, limited colours, RGB shift; MIT licence, commercial use allowed, credit not required. Copy the `.fuse` to `Fuses` and the `.setting` to `Templates/Edit/Effects`, or use Reactor. [secondary] https://digitalproduction.com/2026/08/21/fridays-for-fusion-mug-advanced-halftone/ Not installed or tested here.

### AI animation: disclosure (re-check on the day of upload)
| Platform | Rule as read |
|---|---|
| YouTube | Disclose AI-made or altered content that *seems realistic*: a real person saying/doing what they did not, altered real event or place, realistic scene that never happened, AI music as the main focus. AI animation in a **fully animated** video, clearly unreal scenes and minor edits are exempt. Disclosure alone does not limit audience or monetisation. [primary] https://support.google.com/youtube/answer/14328491?hl=en |
| Instagram | Label photorealistic AI video and realistic AI audio, **including realistic AI voice-over**. Stylised video, such as a cartoon-like landscape, need not be. AI images: not required, but may be auto-labelled. [primary] https://help.instagram.com/761121959519495 |
| TikTok | Required for realistic AI images, audio or video; encouraged for anything fully generated or significantly edited. The page does not clearly exempt cartoons. Bars fake crisis events and private adults' likeness without permission. [primary] https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content |

Rule [craft]: label whenever AI imagery sits beside real footage. Never use generated pictures as archive or evidence. A YouTube label does not make templated content acceptable (01 §1.3).

---
## 3. Mixed media in depth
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
## 4. Vox-style, image-led explainer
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
## 5. Narration with moving text
**Evidence is thin.**
- Eye tracking, 30 students, single Portuguese words: letters that construct, reveal or morph gave shorter fixations than plain serial words (e.g. about 271 vs 443 ms), but **total** fixation time did not differ; comprehension was not measured. [primary] https://documentserver.uhasselt.be/bitstream/1942/32698/1/impact-of-kinetic-typography-on-readers-attention.pdf
- A 2023 theory paper says the learning benefit comes less from movement than from showing text in the logical order of the thought. [primary abstract only] https://doaj.org/article/48693bb428c149d9b169427295eed650
- No opened study tests blur-in, fade or drift. Everything below is [craft]; values are for 30 fps.

| Device | Meaning it can carry | Start value | Limit |
|---|---|---|---|
| Fade | Calm arrival | 6-10 f | Default for serious lines |
| Blur-in | A thought coming into focus | 10-14 f, sharp when the word is heard | Whole phrase or word, not every letter |
| Blur-out | Letting go, memory | 8-12 f after the word is finished | Do not blur unread text |
| Drift | Quiet life in a hold | 1-2% of frame over the shot | One direction; not for small text |
| Rise / mask reveal | New point | 8-12 f | Same direction all video |
| Stress word | Contrast, number, name | Change **one** thing: size, weight or colour | About one per sentence |
| Older words dim | Shows the current idea | to 30-40% opacity | Remove if context is not needed |
| Text behind person | Subject and word belong together | 1-3 large words, hold 1 s+ | Keep key letters clear |
| Depth of field on text | Moves attention front to back | One focus change | One readable layer at a time |
| Scale-through | Big topic change | 8-12 f | A few times per video |

**Reading rules**
1. Speech and text agree: exact words, or a short label. Never two different sentences together.
2. Break by meaning, not by equal word count. 2-6 words, at most two lines.
3. Text is sharp on the stressed syllable; begin 2-6 f earlier. It must not reveal a punchline early.
4. Movement finishes early; at least two thirds of its screen time is still and sharp.
5. Next phrase enters near the last eye position. Text flying from alternating sides forces a new search.
6. Blur the *background* slightly, or use a plain shade, before adding outlines and glow.
7. Accessible captions stay separate, steady and complete; decorative text is not a caption replacement.
8. Malayalam and other joined scripts: move whole words or lines, no letter stagger or wide tracking (04 §2).
9. Pattern for 10 s: plain phrase, plain phrase, one stress word, empty picture for a breath. If every line moves, nothing is stressed.

---
## 6. How to choose [craft]
| You have | Message is | Under 2 h | About 1 day | Several days |
|---|---|---|---|---|
| Good live footage | Feeling, place | Clean edit + one title | Few doodles or scrapbook opener | R1 print burst at the peak |
| Talking person | Idea | Fade/blur text + stress words | Cut-outs and proof images | Full image-led explainer |
| Stills, documents | History, case | Slow push + highlight | R3 cut-outs, 2.5D | Designed archive story |
| Numbers | Comparison | One counter or bar | Chart build | Data/map story |
| Route | Journey | Line on a still map | Animated map + photos | Map with collage chapters |
| App or product | How it works | Real screen + zoom | Rebuilt UI callouts | 3D cutaway |
| Music, dance | Energy | Cut to beat + type | Digital printed look | Rotoscope or real print |
| Nothing filmed | Abstract idea | Plain type | Simple vector or collage | Vector scenes; AI pieces with labels |

Ask in order: What must the viewer understand or feel? Is real footage enough? If not, what is missing: proof, structure, energy or memory? Proof = documents/maps. Structure = vector/data/UI. Energy = doodle/print/type. Memory = scrapbook/2.5D. Then pick the cheapest method that supplies it. Test 3 s before committing. Use one base style and one accent.

**Stop signs:** less than a quarter of time left for sound and checking; texture hides a face or fact; look comes only from a copied reference; every shot needs a different trick.

## 7. Overused or tiring
**Evidence is opinion, not viewer measurement.**
- Anonymous creatives in Creative Boom (Apr 2026) are tired of AI slop and AI avatar looks, liquid glass, default gradients, lazy minimalism and maximalism, template culture, Y2K/90s nostalgia, bento grids and "motion for motion's sake". Collage was not on that list. [opinion] https://www.creativeboom.com/insight/10-trends-creatives-are-so-over-in-2026/
- Template seller Videobolt promoted hand-drawn, analogue texture, torn paper with reduced frame rate, modular layouts and 2D/3D as 2026 trends. [opinion, sells them] https://blog.videobolt.net/post/top-motion-graphics-trends-2026 So paper is widely *offered*; without a reason it will look like a template [craft].
- Collage maker Frahan Butt prefers it "when [it's] used for storytelling, not just quick visuals". [primary quote] Storyblocks link above.

Likely tired [craft]: crumpled-paper opener on every topic; same white-edged cut-out with yellow highlight; scribbled crown or underline on every noun; endless boil; torn-paper wipe each cut; constant zoom through photos; whole script in blur-in words; fake VHS; stock whiteboard hand; red line across a dark map; glow and glass on everything.
**Fresher:** a material from the subject, your own scan or handwriting, longer holds, fewer moves, a clean return to real footage.

## 8. Gaps
- Both reels unread. No videos viewed.
- No measured data on which style performs better or on blur-in reading.
- No opened named example for scrapbook, isometric, liquid, morph, pixel art, glitch, 3D type or line drawing.
- R1/R2 timing tested on synthetic video only; R3-R5 not built. Resolve names marked [U] and the Halftone plug-in need checking on the person's Mac.
- No opened page by Vox staff confirms a frame rate for the "Vox look".
- Item-level texture licences, current TikTok text and Indian copyright not checked in depth.

**Sources:** 40 fetch calls: 37 pages read (all linked above except the one below), 2 Instagram refusals, 1 redirect. Four of the 37 were already used in 01. Read but of little use: https://ameyasrealm.substack.com/p/how-to-make-mixed-media-animations (confirms the video, stills, print, decorate, scan, playback order; no numbers).
