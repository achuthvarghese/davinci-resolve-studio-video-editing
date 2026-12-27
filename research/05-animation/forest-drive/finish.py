"""Adds light beams, glow, colour, grain to the EXR frames from forest.py.
finish(path_to_exr, camera_info) -> 8-bit RGB picture. Needs numpy, opencv-python-headless, OpenEXR."""
import numpy as np, cv2, OpenEXR, json, sys, os
def load(p):
    with OpenEXR.File(p) as f:
        ch = f.parts[0].channels if len(f.parts) == 1 else {f'{i}.{k}': v for i, q in enumerate(f.parts) for k, v in q.channels.items()}
        rgb = m = None
        for k, v in ch.items():
            px = v.pixels
            if 'Mist' in k: m = px if px.ndim == 2 else px[..., 0]
            elif 'Combined' in k and px.ndim == 3: rgb = px[..., :3]
        if rgb is None:
            g = lambda c: next(v.pixels for k, v in ch.items() if 'Combined' in k and k.endswith('.'+c)); rgb = np.stack([g('R'), g('G'), g('B')], -1)
    return rgb.astype('f4').copy(), m.astype('f4').copy()
EXPO = {1: 1.0, 2: 1.25, 3: 1.05, 4: 1.15}
def smooth(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def finish(path, info, shot, f, W=1920, H=816, n=100):
    c, mist = load(path); h, w = c.shape[:2]; c = np.minimum(np.nan_to_num(c), 60); M = np.array(info['m'], 'f4'); fx = info['lens']/36*w
    qw, qh = w//4, h//4; sun = np.array(info['sun'], 'f4'); sky = smooth(.985, 1., mist)
    # light beams: smear the bright sky outwards from the sun, at quarter size
    sc = M[:3, :3].T@sun; q = cv2.resize(c, (qw, qh), interpolation=cv2.INTER_AREA)
    if sc[2] < -.05:
        sx, sy = (w/2+fx*sc[0]/-sc[2])/4, (h/2-fx*sc[1]/-sc[2])/4; s = np.clip(q-1.0, 0, 5)*cv2.resize(sky, (qw, qh), interpolation=cv2.INTER_AREA)[..., None]; r = s.copy()
        gx, gy = np.meshgrid(np.arange(qw, dtype='f4'), np.arange(qh, dtype='f4')); z = .30
        for i in range(5):
            t = 1-z/2**i; A = cv2.remap(r, sx+(gx-sx)*t, sy+(gy-sy)*t, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); r = (r+A)/2
        off = max(0, abs(sx-qw/2)/qw-.5)+max(0, abs(sy-qh/2)/qh-.5); r = cv2.GaussianBlur(r, (0, 0), 1.5)*.55*np.exp(-off*1.5); c = c+cv2.resize(r, (w, h), interpolation=cv2.INTER_LINEAR)*np.array([1, .72, .42], 'f4')
    hi = np.clip(q-1.3, 0, 12); g = cv2.GaussianBlur(hi, (0, 0), 3*w/1920*1.3)*.16+cv2.GaussianBlur(hi, (0, 0), 14*w/1920)*.10+cv2.GaussianBlur(hi, (0, 0), 48*w/1920)*.07
    c = c+cv2.resize(g, (w, h), interpolation=cv2.INTER_LINEAR)*np.array([1.1, .85, .6], 'f4')
    c = c*EXPO[shot]
    # film-like curve, a little desaturation in the brightest parts
    l = c@np.array([.25, .65, .1], 'f4'); wh = smooth(1.2, 9, l)[..., None]*.75; c = c*(1-wh)+l[..., None]*np.array([1.06, 1., .86], 'f4')*wh; x = np.maximum(c*.92, 0); c = (x*(2.51*x+.03))/(x*(2.43*x+.59)+.14); c = np.clip(c, 0, 1)**(1/2.2)
    l = (c@np.array([.25, .65, .1], 'f4'))[..., None]; c = c+(1-smooth(0, .42, l))*np.array([-.012, .004, .020], 'f4')+smooth(.45, 1, l)*np.array([.018, .004, -.022], 'f4'); c = l+(c-l)*1.07
    X, Y = np.meshgrid(np.linspace(-1, 1, w), np.linspace(-1, 1, h)); c = c*(1-.20*np.clip((X**2*.8+Y**2*.5)-.25, 0, 1))[..., None].astype('f4')
    if w != W: c = cv2.resize(c.astype('f4'), (W, H), interpolation=cv2.INTER_LANCZOS4); b = cv2.GaussianBlur(c, (0, 0), 1.4); c = c+(c-b)*.35
    r = np.random.default_rng(shot*1000+f); gr = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype('f4'), (0, 0), .7)*.017; c = c+gr[..., None]
    return (np.clip(c, 0, 1)*255+.5).astype('u1')
if __name__ == '__main__':
    d = sys.argv[1]
    for p in sys.argv[2:]:
        s, f = int(p[1]), int(p[3:]); info = json.load(open(f'{d}/cam{s}.json'))[str(f)]; im = finish(f'{d}/{p}.exr', info, s, f); cv2.imwrite(f'{d}/{p}.jpg', im[..., ::-1])
