"""Join the stills from realism_words.py into a vertical before/after clip.
Run:  python words_reel.py STILLS_DIR OUT.mp4   (needs pillow, numpy, imageio-ffmpeg)"""
import sys, glob, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1:3]; here = os.path.dirname(os.path.abspath(__file__))
def font(n, s):
    for d in (here, here+'/../fonts', here+'/fonts', here+'/../../motion/fonts', here+'/../../../motion/fonts'):
        if os.path.exists(f'{d}/{n}'): return ImageFont.truetype(f'{d}/{n}', s)
    raise SystemExit(f'font {n} not found next to this script or in ../fonts')
NOTE = ['No realism words yet', 'Flat colour becomes sand and stone', 'Cracks appear, the shape stays the same', 'Stone goes dry, chrome stays shiny',
        'Creases and contact points go dark', 'One low sun puts the car on the ground', 'Sun shines through the flag', 'The pool mirrors the scene',
        'Cool light on edges facing away', 'Bright light lines on the pool floor', 'Air you can see, so far feels far', 'Lights glow past their edges']
files = sorted(glob.glob(src+'/*.png')); FPS, HOLD, WIPE = 30, 38, 16; W, H, Y = 1080, 1920, 420
big, small, num = font('Anton-Regular.ttf', 92), font('Inter.ttf', 42), font('Inter.ttf', 38)
def page(i):
    im = Image.new('RGB', (W, H), (17, 15, 14)); d = ImageDraw.Draw(im)
    word = os.path.basename(files[i])[3:-4].replace('_', ' ').upper(); f = big
    while d.textlength(word, font=f) > W-120: f = f.font_variant(size=f.size-4)
    if i: d.text((60, 190), f'{i} of {len(files)-1}', font=num, fill=(240, 150, 80))
    d.text((60, 345), word, font=f, fill=(250, 244, 236), anchor='ls')
    im.paste(Image.open(files[i]).convert('RGB').resize((W, W), Image.LANCZOS), (0, Y)); d.text((60, Y+W+45), NOTE[i], font=small, fill=(215, 205, 195))
    return np.asarray(im)
try: import imageio_ffmpeg; ff = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError: ff = 'ffmpeg'
p = subprocess.Popen([ff, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18',
                      '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
prev = page(0)
for _ in range(HOLD): p.stdin.write(prev.tobytes())
for i in range(1, len(files)):
    cur = page(i)
    for k in range(WIPE):
        t = (k+1)/WIPE; x = int(W*(t*t*(3-2*t))); fr = cur.copy(); fr[Y:Y+W, x:] = prev[Y:Y+W, x:]
        if x < W: fr[Y:Y+W, max(0, x-4):x] = 255
        p.stdin.write(fr.tobytes())
    for _ in range(HOLD*(2 if i == len(files)-1 else 1)): p.stdin.write(cur.tobytes())
    prev = cur
p.stdin.close(); sys.exit(p.wait())
