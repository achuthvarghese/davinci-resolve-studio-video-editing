"""Join the pictures from look_terms.py and six small Python animations into one vertical clip.
Run: python terms_reel.py PICTURES_DIR OUT.mp4 [seconds to test, optional]   (needs pillow, numpy, imageio-ffmpeg)"""
import sys, glob, os, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, out = sys.argv[1:3]; here = os.path.dirname(os.path.abspath(__file__)); W, H, Y, FPS = 1080, 1920, 420, 24
def font(n, s):
    for d in (here, here+'/../fonts', here+'/fonts', here+'/../../motion/fonts', here+'/../../../motion/fonts'):
        if os.path.exists(f'{d}/{n}'): return ImageFont.truetype(f'{d}/{n}', s)
    raise SystemExit(f'font {n} not found next to this script or in ../fonts')
big, small, lab = font('Anton-Regular.ttf', 92), font('Inter.ttf', 42), font('Inter.ttf', 34)
BG, INK, OR, CY, GR = (17, 15, 14), (250, 244, 236), (240, 125, 50), (70, 190, 215), (150, 140, 132)
STILL = [('golden_hour', 'Low, warm sun near sunrise or sunset'), ('blue_hour', 'Deep blue light just after sunset'), ('practical_lights', 'The lamps in the picture do the lighting'),
         ('silhouette', 'Dark subject, bright background'), ('god_rays', 'Visible beams through dusty air'), ('shallow_depth_of_field', 'Subject sharp, background soft'),
         ('anamorphic_bokeh', 'Blurred lights turn into tall ovals'), ('clear_coat', 'A glossy layer over dull paint'), ('displacement', 'The ground really moves, not just the light'), ('dutch_angle', 'Tilt the camera for unease')]
MOVE = [('dolly_zoom', 'Subject stays, background closes in'), ('truck', 'Camera slides sideways, near things pass faster'), ('crane', 'Camera rises to show the place'), ('rack_focus', 'Focus moves from near to far')]
def frame(word, note, pic):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im); w = word.replace('_', ' ').upper(); f = big
    while d.textlength(w, font=f) > W-120: f = f.font_variant(size=f.size-4)
    d.text((60, 345), w, font=f, fill=INK, anchor='ls'); d.text((60, Y+W+45), note, font=small, fill=(215, 205, 195))
    im.paste(pic, (0, Y)); return np.asarray(im)
sm = lambda t: t*t*(3-2*t)
clamp = lambda t: max(0., min(1., t))
def board():   # drawn at double size, then reduced, for smooth edges
    im = Image.new('RGB', (2*W, 2*W), (30, 27, 25)); return im, ImageDraw.Draw(im)
def ball(d, x, y, rx, ry, c): d.ellipse([2*(x-rx), 2*(y-ry), 2*(x+rx), 2*(y+ry)], fill=c)
def finish(im, a='without', b='with'):
    im = im.resize((W, W), Image.LANCZOS); d = ImageDraw.Draw(im); d.line([(0, 540), (W, 540)], fill=(60, 54, 50), width=3)
    d.text((40, 30), a, font=lab, fill=GR); d.text((40, 570), b, font=lab, fill=OR); return im
def easing(t):
    im, d = board(); u = clamp((t-.1)/.7)
    for y, k, c in ((290, u, GR), (830, sm(sm(u)), OR)): d.line([(300, 2*y), (1860, 2*y)], fill=(60, 54, 50), width=6); ball(d, 150+780*k, y, 60, 60, c)
    return finish(im)
def overshoot(t):
    im, d = board(); u = clamp((t-.12)/.72)
    k = 0 if u <= 0 else (-.12*math.sin(math.pi*u/.22) if u < .22 else 1-math.exp(-6.5*(u-.22))*math.cos(15*(u-.22)))
    for y, q, c in ((290, sm(clamp(u*1.6)), GR), (830, k, OR)): d.rounded_rectangle([2*(210+560*q-90), 2*(y-90), 2*(210+560*q+90), 2*(y+90)], 50, fill=c); d.line([(2*770, 2*y-300), (2*770, 2*y-230)], fill=INK, width=8)
    return finish(im)
def squash(t):
    im, d = board(); p = (t*2.0) % 1; h = 4*p*(1-p); v = abs(1-2*p); hit = max(0, 1-min(p, 1-p)/.07)
    for g, c, s in ((455, GR, 0), (1000, OR, 1)):
        d.line([(200, 2*g), (1960, 2*g)], fill=(90, 80, 74), width=6); st = s*(.28*v*(1-hit)-.42*hit); ry = 58*(1+st); rx = 58/(1+st); ball(d, 540, g-ry-300*h, rx, ry, c)
    return finish(im)
def stagger(t):
    im, d = board()
    for top, c, s in ((130, GR, 0), (670, OR, .1)):
        for i in range(4):
            u = clamp((t-.1-i*s)/.3); k = 1-(1-u)**3
            if u > 0: d.rounded_rectangle([2*(160+90*(1-k)), 2*(top+i*88), 2*(160+90*(1-k)+(760-i*110)), 2*(top+i*88+62)], 30, fill=tuple(int(30+(q-30)*k) for q in c))
    return finish(im, 'all together', 'one after another')
def blur(t):
    im = Image.new('RGB', (W, W), (30, 27, 25)); a = np.zeros((1, W), np.float32); xs = lambda q: 80+920*sm(abs(((q*2) % 2)-1))
    d = ImageDraw.Draw(im); x = xs(t); d.rounded_rectangle([x-60, 230, x+60, 350], 24, fill=GR); n = 24
    acc = np.zeros((130, W), np.float32)
    for k in range(n):
        m = Image.new('L', (W, 130), 0); q = xs(t+k/n*.5/36); ImageDraw.Draw(m).rounded_rectangle([q-60, 5, q+60, 125], 24, fill=255); acc += np.asarray(m, np.float32)/n
    im.paste(Image.new('RGB', (W, 130), OR), (0, 765), Image.fromarray(acc.astype(np.uint8))); return finish(im.resize((2*W, 2*W)))
def hit(t):
    im, d = board()
    for y, c, s in ((290, GR, 0), (830, OR, 1)):
        T = .32; hold = .13*s; q = t if t < T else (T if t < T+hold else t-hold); sh = 0
        if s and T <= t < T+hold+.1: sh = 14*math.sin(t*230)*(1-(t-T)/(hold+.1))
        a = 110+430*clamp(q/T)**2; b = 660+(330*(1-(1-clamp((q-T)/.35))**3) if q > T else 0); a2 = a if q < T else 540-40*sm(clamp((q-T)/.3))
        ball(d, a2+sh, y+sh, 58, 58, c); flash = s and T <= t < T+.05; e = 2*(b+sh); d.rounded_rectangle([e-116, 2*(y+sh)-116, e+116, 2*(y+sh)+116], 24, fill=INK if flash else CY)
        if s and T <= t < T+hold:
            for r in range(8): g = r*math.pi/4+.3; d.line([(2*600+150*math.cos(g), 2*y+190*math.sin(g)), (2*600+230*math.cos(g), 2*y+290*math.sin(g))], fill=INK, width=12)
    return finish(im)
ANIM = [('easing', 'Starts and stops softly', easing), ('anticipation and overshoot', 'Pulls back first, then goes slightly too far', overshoot), ('squash and stretch', 'Shape bends with speed and impact', squash),
        ('stagger', 'Items arrive a few frames apart', stagger), ('motion blur', 'Fast things smear, so movement looks smooth', blur), ('hit stop', 'Freeze a few frames on impact, then shake', hit)]
try: import imageio_ffmpeg; ff = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError: ff = 'ffmpeg'
p = subprocess.Popen([ff, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
put = lambda f, n=1: [p.stdin.write(f.tobytes()) for _ in range(n)]
pic = lambda n: Image.open(f'{src}/{n}.png').convert('RGB').resize((W, W), Image.LANCZOS)
for n, note in STILL:
    if not os.path.exists(f'{src}/{n}_1.png'): continue
    a, b = (frame(n, note, pic(f'{n}_{i}')) for i in (0, 1)); put(a, 16)
    for k in range(12):
        x = int(W*sm((k+1)/12)); f = b.copy(); f[Y:Y+W, x:] = a[Y:Y+W, x:]
        if x < W: f[Y:Y+W, max(0, x-4):x] = 255
        put(f)
    put(b, 28)
for n, note in MOVE:
    fs = sorted(glob.glob(f'{src}/{n}_f*.png')); fr = [frame(n, note, pic(os.path.basename(f)[:-4])) for f in fs]
    if fr: put(fr[0], 8); [put(f) for f in fr]; put(fr[-1], 12)
for n, note, fn in ANIM:
    for loop in range(2):
        for k in range(36): put(frame(n, note, fn(k/36)))
p.stdin.close(); sys.exit(p.wait())
