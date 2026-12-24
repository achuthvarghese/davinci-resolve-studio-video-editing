# Two reels: was it really made in Python?

Checked 22 December 2026. Links: instagram.com/reel/DhOY5pPzmkU and instagram.com/reel/DSacr7zk3JN

## Pelican on a bicycle (27 s): made with code, but not Python alone
- The maker, Alex Albert of Anthropic, says it is all code, with no AI image, video or audio generator (x.com/alexalbert__/status/2135104254306369714). The code is not shared, so this is the maker's own claim.
- Python told **Blender**, a free 3D program, what to build, and Blender rendered it. Python also made the sound.
- The top half is an older Claude model given the same prompt, the bottom half a newer one.
- One article (antihype.com.br) says it took about 11 hours. Not confirmed in the maker's posts.
- Blender's Python package needs Python 3.13, so it cannot go in the shared environment (3.9.6). The Blender app brings its own Python.

**Worth it?** Yes for titles, routes, captions and simple graphics, which the current setup can do. No for realistic 3D in regular videos.

**Ideas to reuse**: top and bottom comparison with a fixed label on each half; a white divider that opens into a band for text; captions of 2 to 4 words that blur in with each shot.

## Boy cycling through Giza (10 s): probably AI video
- Its creator tags it #ai and does not name the tool. Our guess is an AI picture animated by a video model.
- **Ideas to reuse**: low camera chasing the rider and swinging side to side; street curving around a bright sky; subject near the centre; blue clothes against warm dust; blurred foreground for speed.

## Does a script always give the same video?
Only if its settings stay the same. `motion/examples/one_script_many_looks.py` gives the same words four looks by changing scene, colours, font, movement and seed. The result is `research/renders/one-script-four-looks.mp4`. A completely new kind of scene needs new code.
