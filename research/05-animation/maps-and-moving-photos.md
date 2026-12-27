# Maps and moving photos

Routes, 2.5D photos and photo films.

## 3D photo moves and maps

*From `travel-styles/resolve.md`, section 8. [Sources and marks](../13-evidence/sources-and-labels.md#travel-stylesresolvemd)*

### 8.1 Layered photo (cleanest)
1. Split photo into subject, midground, background; fill the hole behind the subject in a photo editor.
2. Fusion: each layer > **Image Plane 3D** (green MaterialInput) > **Merge 3D**; add **Camera 3D** > **Renderer 3D** > MediaOut. Node inputs per 18 manual [S29]; the chain is `[K]`.
3. Transform tab: background Z -2, mid -1, subject 0; scale far layers up to fill. Camera X ±0.1 and Z push 5-10% over 3-5 s `[J]`.

### 8.2 Depth-map photo (fast)
Photo > **Depth Map** node (Studio [S1]; Blackmagic says up to 6x faster in 21 [S4]). Photo to **Image Plane 3D**, **Subdivision Level** raised to 200+ `[J]`; then **Displace 3D**: SceneInput = plane, green Input = depth image; use Channel, **Scale**, **Bias** [S29]. Camera 3D and Renderer 3D as above. Scale 0.05-0.2; tiny camera moves `[J]`.
- **Stretched edges:** lower Scale, blur the map slightly, move camera less. **Inside-out:** invert the map. No written, sourced full recipe was found; this is assembled from node documentation.

### 8.3 Plain option
Inspector > **Dynamic Zoom**, or Zoom 1.00 > 1.08 with Ease In and Out. Fine for most photos `[J]`.

### 8.4 Travel map route
1. Map still at 2x timeline size on the timeline > Fusion page (18.5 tutorial) [S30].
2. MediaIn > **Paint** > **Polyline Stroke** > click the route; drag for curves. Brush Controls: colour, size; **Spacing 2** = dotted [S30].
3. **Write On** (the source transcript mis-hears "Ride On"): End = 0 at first frame, 1 at last [S30]. Ease; 1.5-3 s per leg `[J]`.
4. Leading dot/plane: second stroke with Start following just behind End, Brush = Image/clip [S30].
5. Zoom with a Transform **after** Paint so line and map move together `[J]`.
- **Fixes:** strokes shift = Transform placed before Paint. Whole line shows = Write On not keyed. Edits hard = one stroke per leg.
- **Copyright:** check the map's licence and keep the required credit, e.g. "© OpenStreetMap contributors". Google Maps/Earth have their own rules. (Not checked here.)

---

## Recipe 4. Picture parallax from a photo

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

[tested: 28 December 2026, Resolve 21.2.2, generated clips, with a ready-made cut-out and clean background, so steps 1 and 2 were not tried. The scale formula is right]

**Tested numbers:** with Camera3D left as it comes, a 16:9 photo fills the frame at **D = 1.66**. The far plane's scale is then 1.30, or **1.37** with 5% extra. Camera X −0.03 to 0.03 showed no empty edges.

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

## Recipe 5. Animated map route

*From `editing-craft/guide-resolve-1-media-cut-edit-fusion.md`. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-1-media-cut-edit-fusionmd)*

[from source: https://readray.ai/en/notes/map-animation-20260119/davinci-resolve-animated-travel-map] This is an automatic summary of a video made for 18.5. The Write On control is confirmed in M `fusion/paint/`. [tested: 28 December 2026, Resolve 21.2.2, generated clips: line, size 0.006, dots at spacing 2, End 0 to 1 and the slow push all work. The moving dot and labels were not tried. A new stroke starts at size 0.02 and full softness, so change both]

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
