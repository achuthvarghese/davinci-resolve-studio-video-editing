# Colour research: status, 23 December 2026 (IST)

Saved so the work can continue if it is cut off. The guide files in this folder hold the findings. All of them are written.

## Done
- Four research reports finished (theory, grading, colour management, colour by video type). Their findings go straight into the guide files.
- Checked against the Resolve 18 manual text and Resolve 21.1.1 on this Mac (read only, nothing changed):
  - Order of levels: RCM input conversion, Fusion, group pre-clip, edit-page effects, clip, group post-clip, track compositing, timeline grade, subtitles, output conversion.
    So a **timeline-level look also changes titles**. Subtitles come after it.
  - Order inside one node: noise reduction, Resolve FX, Midtone Detail, Color Boost, Temp/Tint, HDR wheels, Lift/Gamma/Gain, Contrast, custom curves, Log wheels and Offset, saturation, LUT, Hue/Sat curves, Color Warper, RGB Mixer, Soft Clip.
    So a CST (a Resolve FX) on the same node runs **before** that node's wheels. Give it its own node.
  - Parallel mixer blends overlapping corrections. In a layer mixer the lowest input wins.
  - CST uses the same maths as colour management and does not clip like a LUT. Tone mapping "DaVinci" suits mixed cameras. Colour management can be off.
  - Shot Match is designed to be used after Auto Color (the A button) on each clip. Color Stabilizer needs clips without clipped highlights.
  - Fusion tone mapping can be turned off: the setting `disableFusionToneMapping` exists in 21.1.1.
  - The open project uses plain DaVinci YRGB, Rec.709 (Scene) timeline and output.
- Changes since Resolve 18: ColorSlice and Film Look Creator (19), Magic Mask v2, Depth Map v2, Chroma Warp, ACES 2, Samsung Log (20), Split Tone (20.1), BT.2408 for HDR conversion (20.2), node layer list, MultiMaster, AI UltraSharpen (21).
- Apple Log: Rec.2020 + Apple Log. Apple Log 2: colour space "Apple Log 2" or "Apple Wide Gamut" + gamma Apple Log. Sources disagree on the name, so read the menu.
- Resolve's Film Looks LUTs expect Cineon log input (their own file header, reported on the Blackmagic forum for the Fujifilm one).
- Skin study (Xiao 2017, 960 people): redness is about the same across four groups and yellowness differs, so skin does not sit on one exact hue line.
- Emotion review (Jonauskaite and Mohr 2025, 132 articles, 42,266 people): light colours link to positive feelings, dark to negative. These are associations, not proof that a colour makes viewers feel something.
- `colour_tools.py` written and tested on three photos: main colours, small strong accents, levels, and text contrast.

- Methods tested on sample images: protecting skin from a teal look, black and white mixing, HDR to SDR conversion, text contrast.

- The `video-colour-grading` skill is saved to the Claude account (23 December).

## Left to do
- Try the guide on real clips, in Resolve.
- Check in Resolve: the Apple Log 2 menu name, and white titles in a colour-managed export.
