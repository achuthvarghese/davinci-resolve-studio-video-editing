"""Sunset forest drive: every tree, the road and the car are built here in code, no downloaded models.
Run: python forest.py SHOT(1-4) OUTDIR [frames: all | 10,40 | 0-95] [samples] [percent]
Needs Blender's Python (pip package bpy 5.3.1, Python 3.13). Writes EXR frames; finish.py grades them."""
import bpy, sys, math, os, json, time
import numpy as np
from mathutils import Vector, Matrix
a = sys.argv[1:]
SHOT = int(a[0]); OUT = a[1]; FR = a[2] if len(a) > 2 else 'all'; SPP = int(a[3]) if len(a) > 3 else 24; PCT = int(a[4]) if len(a) > 4 else 100
FPS = 24; rad = math.radians
LEN = {1: 96, 2: 92, 3: 84, 4: 140}
SPEED = {1: 11.5, 2: 13., 3: 12., 4: 12.}
Y0 = {1: 28.5, 2: 120., 3: 268., 4: 330.}                 # where the car starts along the road
SUN = {1: (-7, 8.5), 2: (-80, 12), 3: (172, 11), 4: (-3, 6)}  # compass angle from the road direction, height (degrees)
rng = np.random.default_rng(7)

# ---------- land ----------
_H = np.random.default_rng(3).random((256, 256))
def vn(x, y):
    xi = np.floor(x).astype(int); yi = np.floor(y).astype(int); fx = x-xi; fy = y-yi
    fx = fx*fx*(3-2*fx); fy = fy*fy*(3-2*fy); g = lambda i, j: _H[(xi+i) & 255, (yi+j) & 255]
    return (g(0,0)*(1-fx)+g(1,0)*fx)*(1-fy)+(g(0,1)*(1-fx)+g(1,1)*fx)*fy
def fbm(x, y, o=4): return sum(vn(x*2**i+17*i, y*2**i+31*i)*.5**i for i in range(o))/sum(.5**i for i in range(o))-.5
def ss(e0, e1, x): t = np.clip((x-e0)/(e1-e0), 0, 1); return t*t*(3-2*t)
def rx(y): return 11*np.sin(np.asarray(y)/62.)+3.2*np.sin(np.asarray(y)/27.+1)
def rz(y): return 1.8*np.sin(np.asarray(y)/75.)+.7*np.sin(np.asarray(y)/33.)
def height(t, y):
    x = rx(y)+t; d = np.abs(t)
    h = rz(y)+.05*(1-ss(0, 3.4, d))
    h = h-.28*ss(3.3, 4.4, d)*(1-ss(4.8, 6.5, d))
    h = h+ss(4, 14, d)*(fbm(x/9, y/9)*1.6+.5)+ss(3.4, 5, d)*fbm(x/1.3, y/1.3, 3)*.22
    if SHOT == 2: d = np.where(t < 0, np.minimum(d, 14), d)      # open, low ground on the sun side
    h = h+ss(12, 60, d)*(6+fbm(x/45, y/45)*14)+ss(60, 330, d)*(38+70*fbm(x/140, y/140))
    return h

# ---------- small helpers ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
def mesh(name, V, F, mats=(), smooth=False, attrs=None, midx=None):
    V = np.asarray(V, 'f4'); me = bpy.data.meshes.new(name)
    Fs = F if isinstance(F, list) else [F]; Fs = [np.asarray(f, 'i4') for f in Fs if len(f)]
    n = sum(len(f) for f in Fs); loops = np.concatenate([f.ravel() for f in Fs]); sizes = np.concatenate([np.full(len(f), f.shape[1]) for f in Fs])
    me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(len(loops)); me.loops.foreach_set('vertex_index', loops)
    me.polygons.add(n); me.polygons.foreach_set('loop_start', np.concatenate([[0], np.cumsum(sizes)[:-1]]).astype('i4'))
    if midx is not None: me.polygons.foreach_set('material_index', np.asarray(midx, 'i4'))
    me.polygons.foreach_set('use_smooth', np.full(n, smooth))
    for k, v in (attrs or {}).items():
        at = me.attributes.new(k, 'FLOAT', 'POINT'); at.data.foreach_set('value', np.asarray(v, 'f4'))
    for m in mats: me.materials.append(m)
    me.update(calc_edges=True); return me
def obj(name, me, col=None):
    o = bpy.data.objects.new(name, me); (col or S.collection).objects.link(o); return o
class NT:
    def __init__(s, m): s.t = m.node_tree; s.N = s.t.nodes; s.L = s.t.links
    def n(s, k, **kw):
        x = s.N.new(k)
        for p, v in kw.items(): setattr(x, p, v)
        return x
    def put(s, sock, v):
        if hasattr(v, 'links'): s.L.new(v, sock)
        elif isinstance(v, tuple) and len(v) == 3 and sock.type == 'RGBA': sock.default_value = (*v, 1)
        else: sock.default_value = v
    def math(s, op, *v, clamp=False):
        x = s.n('ShaderNodeMath', operation=op, use_clamp=clamp)
        for i, q in enumerate(v): s.put(x.inputs[i], q)
        return x.outputs[0]
    def noise(s, scale, detail=4, vec=None):
        x = s.n('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = scale; x.inputs['Detail'].default_value = detail
        if vec is not None: s.L.new(vec, x.inputs['Vector'])
        return x.outputs[0]
    def step(s, v, lo, hi): 
        x = s.n('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); s.put(x.inputs[0], v); x.inputs[1].default_value = lo; x.inputs[2].default_value = hi; return x.outputs[0]
    def mix(s, f, c1, c2, mode='MIX'):
        x = s.n('ShaderNodeMix', data_type='RGBA', blend_type=mode); s.put(x.inputs[0], f)
        cs = [i for i in x.inputs if i.type == 'RGBA']; s.put(cs[0], c1); s.put(cs[1], c2); return [o for o in x.outputs if o.type == 'RGBA'][0]
    def attr(s, k): x = s.n('ShaderNodeAttribute'); x.attribute_name = k; return x.outputs['Fac']
def newmat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; q = NT(m); return m, q, q.N['Principled BSDF']
def simple(name, base, rough=.5, metal=0, coat=0, emit=0, ecol=None):
    m, q, b = newmat(name); b.inputs['Base Color'].default_value = (*base, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .04
    if emit: b.inputs['Emission Color'].default_value = (*(ecol or base), 1); b.inputs['Emission Strength'].default_value = emit
    return m
def leafmat(name, cols, trans=.55):
    """cols: list of colours, picked per plant and varied per leaf; light passes through from behind"""
    m = bpy.data.materials.new(name); m.use_nodes = True; q = NT(m); q.N.remove(q.N['Principled BSDF'])
    r = q.n('ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) < len(cols): e.new(.5)
    for i, (el, c) in enumerate(zip(e, cols)): el.position = i/max(1, len(cols)-1); el.color = (*c, 1)
    oi = q.n('ShaderNodeObjectInfo'); f = q.math('ADD', q.math('MULTIPLY', oi.outputs['Random'], .75), q.math('MULTIPLY', q.attr('tint'), .25)); q.L.new(f, r.inputs[0])
    br = q.math('ADD', .55, q.math('MULTIPLY', q.attr('tint'), .9)); x = q.mix(1., r.outputs[0], (1, 1, 1), 'MULTIPLY')
    c = q.n('ShaderNodeVectorMath', operation='SCALE'); q.L.new(r.outputs[0], c.inputs[0]); q.L.new(br, c.inputs['Scale']); c = c.outputs[0]
    d = q.n('ShaderNodeBsdfDiffuse'); t = q.n('ShaderNodeBsdfTranslucent'); q.L.new(c, d.inputs[0]); q.L.new(c, t.inputs[0])
    mx = q.n('ShaderNodeMixShader'); mx.inputs[0].default_value = trans; q.L.new(d.outputs[0], mx.inputs[1]); q.L.new(t.outputs[0], mx.inputs[2]); q.L.new(mx.outputs[0], q.N['Material Output'].inputs[0]); return m

def bark(name, c1, c2):
    m, q, b = newmat(name); tc = q.n('ShaderNodeTexCoord'); mp = q.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (9, 9, 1.6); q.L.new(tc.outputs['Object'], mp.inputs[0])
    n = q.noise(1., 5, mp.outputs[0]); q.put(b.inputs['Base Color'], q.mix(q.step(n, .35, .65), c1, c2)); b.inputs['Roughness'].default_value = .92
    bp = q.n('ShaderNodeBump'); bp.inputs['Strength'].default_value = .9; bp.inputs['Distance'].default_value = .05; q.L.new(n, bp.inputs['Height']); q.L.new(bp.outputs[0], b.inputs['Normal']); return m
M = dict(barkS=bark('barkS', (.028, .023, .019), (.09, .078, .064)), barkB=bark('barkB', (.05, .04, .032), (.24, .19, .14)),
    needle=leafmat('needle', [(.018, .05, .016), (.03, .075, .02), (.05, .09, .022)], .35),
    leaf=leafmat('leaf', [(.10, .16, .02), (.30, .24, .02), (.50, .24, .02), (.55, .14, .015), (.16, .2, .025)], .6),
    fern=leafmat('fern', [(.05, .12, .02), (.09, .16, .025), (.24, .17, .03)], .5), grass=leafmat('grass', [(.08, .13, .025), (.2, .19, .05), (.32, .24, .08)], .5),
    litter=leafmat('litter', [(.32, .13, .03), (.5, .24, .03), (.2, .08, .025)], .3), rock=bark('rock', (.09, .085, .08), (.24, .22, .19)))

# ---------- plants ----------
def tube(P, R, k=7):
    P = np.asarray(P, float); n = len(P); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    up = np.where(np.abs(T[:, 2:3]) > .9, [[1., 0, 0]], [[0, 0, 1.]]); A = np.cross(T, up); A /= np.linalg.norm(A, axis=1)[:, None]; B = np.cross(T, A)
    an = np.arange(k)/k*2*np.pi; V = (P[:, None]+np.asarray(R)[:, None, None]*(np.cos(an)[None, :, None]*A[:, None]+np.sin(an)[None, :, None]*B[:, None])).reshape(-1, 3)
    i = np.arange(n-1)[:, None]*k; j = np.arange(k)[None]; F = np.stack([i+j, i+(j+1) % k, i+k+(j+1) % k, i+k+j], -1).reshape(-1, 4); return V, F
class Soup:
    def __init__(s): s.V = []; s.Q = []; s.T = []; s.mq = []; s.mt = []; s.c = []; s.n = 0
    def quads(s, V, F, m, tint=.5): s.V.append(V); s.Q.append(F+s.n); s.mq.append(np.full(len(F), m)); s.c.append(np.full(len(V), tint) if np.isscalar(tint) else tint); s.n += len(V)
    def tris(s, V, m, tint):  # V: n,3,3
        n = len(V); s.V.append(V.reshape(-1, 3)); s.T.append(np.arange(n*3).reshape(-1, 3)+s.n); s.mt.append(np.full(n, m)); s.c.append(np.repeat(tint, 3)); s.n += n*3
    def diamonds(s, C, D, W, m, tint):  # leaf shapes: base, direction*length, half-width vector
        n = len(C); V = np.stack([C, C+D*.45+W, C+D, C+D*.45-W], 1).reshape(-1, 3); s.quads(V, np.arange(n*4).reshape(-1, 4), m, np.repeat(tint, 4))
    def mesh(s, name, mats):
        F = [np.concatenate(x) for x in (s.Q, s.T) if x]; mi = np.concatenate(s.mq+s.mt); return mesh(name, np.concatenate(s.V), F, mats, False, {'tint': np.concatenate(s.c)}, mi)
def unit(v): return v/np.maximum(1e-6, np.linalg.norm(v, axis=-1, keepdims=True))
def conifer(r, H, z0, Rm, dens=1.):
    s = Soup(); z = np.linspace(0, H, 14); bend = r.normal(0, .012, 2); P = np.stack([bend[0]*z**1.4, bend[1]*z**1.4, z-.3], 1)
    s.quads(*tube(P, .012*H*(1-z/H)**.85*(1+.5*np.exp(-z*2))+.012, 9), 0)
    B, D, W, C = [], [], [], []
    zz = z0
    while zz < H-.25:
        u = (zz-z0)/(H-z0); L0 = Rm*(1-u)**.75*(.55+.45*min(1, u*6)); nb = r.integers(5, 8)
        for k in range(nb):
            if r.random() < .12: continue
            an = r.random()*6.283; L = L0*r.uniform(.65, 1.12)+.12; hd = np.array([np.cos(an), np.sin(an), 0]); sd = np.array([-np.sin(an), np.cos(an), 0])
            base = np.array([bend[0]*zz**1.4, bend[1]*zz**1.4, zz-.3+r.normal(0, .08)]); t = np.linspace(0, 1, 6); rise = .5*u-.12
            Bp = base+hd*(L*t)[:, None]+np.array([0, 0, 1.])*(L*(rise*t-.32*t**2+.14*t**4))[:, None]
            s.quads(*tube(Bp, .02*(L/2+.3)*(1-.85*t), 3), 0)
            nt = max(4, int(L*9*dens)); tt = np.repeat(np.linspace(.12, 1, nt), 2); side = np.tile([1., -1.], nt)
            c = np.stack([np.interp(tt, t, Bp[:, i]) for i in range(3)], 1); tl = (L*.34*(1.05-tt)**.7+.07)*r.uniform(.7, 1.2, len(tt))
            td = unit(hd*.75+sd*side[:, None]*r.uniform(.6, 1.1, len(tt))[:, None]+np.array([0, 0, 1])*r.uniform(-.45, .05, len(tt))[:, None])
            m = 9; f = np.linspace(.05, 1, m); cc = (c[:, None]+td[:, None]*(tl[:, None]*f)[:, :, None]).reshape(-1, 3); T = np.repeat(td, m, 0)
            nd = unit(T*.8+r.normal(0, .55, cc.shape)+[0, 0, .15]); B.append(cc); D.append(nd*r.uniform(.07, .13, len(cc))[:, None]); W.append(unit(np.cross(nd, r.normal(0, 1, cc.shape)))*.011)
            C.append(np.clip(.25+.6*np.repeat(tt, m)+r.normal(0, .12, len(cc)), 0, 1))
        zz += r.uniform(.22, .42)*(1.25-.5*u)/dens**.3
    B, D, W, C = map(np.concatenate, (B, D, W, C)); s.tris(np.stack([B-W, B+W, B+D], 1), 1, C); return s
def broadleaf(r, H, spread, leaves, lsize=.13, base=.34):
    s = Soup(); tips = []
    def grow(p, d, L, R, lev):
        n = 5; P = [p]
        for i in range(n): d = unit(d+r.normal(0, .13, 3)+np.array([0, 0, .06])); P.append(P[-1]+d*L/n)
        P = np.array(P); s.quads(*tube(P, np.linspace(R, R*.62, n+1), 8 if lev == 0 else 5 if lev < 3 else 3), 0)
        if lev >= 3: tips.extend(P[1:])
        if lev >= 4: return
        for k in range(3 if lev else 5):
            q = P[-1] if k < 2 else P[r.integers(2, n+1)]; an = r.random()*6.283; o = np.array([np.cos(an), np.sin(an), r.uniform(-.1, .5)])
            grow(q, unit(d*.75+o*spread), L*r.uniform(.6, .8)*(.8 if lev == 0 else 1), R*.56, lev+1)
    grow(np.array([0, 0, -.3]), np.array([0, 0, 1.]), H*base, H*.0125, 0)
    tips = np.array(tips); c = tips[r.integers(0, len(tips), leaves)]+r.normal(0, .26*H/14, (leaves, 3)); d = unit(r.normal(0, 1, (leaves, 3))+[0, 0, -.5])*r.uniform(.7, 1.3, leaves)[:, None]*lsize
    s.diamonds(c, d, unit(np.cross(d, r.normal(0, 1, d.shape)))*lsize*.33, 1, r.random(leaves)); return s
def fern(r):
    s = Soup(); C, D, W, T = [], [], [], []
    for k in range(r.integers(8, 13)):
        an = r.random()*6.283; L = r.uniform(.5, .95); h = np.array([np.cos(an), np.sin(an), 0]); sd = np.array([-h[1], h[0], 0]); t = np.linspace(.08, 1, 26); lift = r.uniform(.7, 1.1)
        P = h*(L*t)[:, None]+np.array([0, 0, 1.])*(L*lift*(t-.72*t*t))[:, None]
        for sg in (1, -1): C.append(P); l = .24*L*np.sin(np.pi*t**.75)**.8+.01; dd = unit(sd*sg+h*.45+np.array([0, 0, -.12]))*l[:, None]; D.append(dd); W.append(np.tile(h*.014, (26, 1))); T.append(np.full(26, r.random()))
    s.diamonds(*map(np.concatenate, (C, D, W, T))[:0] if False else [np.concatenate(C), np.concatenate(D), np.concatenate(W)], 0, np.concatenate(T)); return s
def grass(r, n=110, R=.4, h=.38):
    s = Soup(); p = np.c_[r.normal(0, R*.5, (n, 2)), np.zeros(n)-.03]; d = unit(np.c_[r.normal(0, .38, (n, 2)), np.ones(n)])*r.uniform(.4, 1.15, n)[:, None]*h; w = unit(np.c_[r.normal(0, 1, (n, 2)), np.zeros(n)])*.006
    m = p+d*.55; e = p+d+np.c_[d[:, :2]*.7, -.1*h*np.ones(n)]; ti = r.random(n)
    s.quads(np.stack([p-w, p+w, m+w*.8, m-w*.8], 1).reshape(-1, 3), np.arange(n*4).reshape(-1, 4), 0, np.repeat(ti, 4)); s.tris(np.stack([m-w*.8, m+w*.8, e], 1), 0, ti); return s
def litter(r, n=46, R=1.1, z=.012):
    s = Soup(); c = np.c_[r.uniform(-R, R, (n, 2)), r.uniform(.0, z, n)]; a_ = r.random(n)*6.283; l = r.uniform(.05, .1, n)[:, None]; d = np.c_[np.cos(a_), np.sin(a_), r.normal(.05, .25, n)]*l; w = np.c_[-np.sin(a_), np.cos(a_), r.normal(0, .3, n)]*l*.34
    c[:, 2] += .025; s.diamonds(c, d, w, 0, r.random(n)); return s
def rockm(r, name):
    import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1); sd = r.random(3)*50
    from mathutils import noise
    for v in bm.verts: n = v.co.normalized(); v.co = n*(1+.45*noise.noise(n*1.2+Vector(sd))+.16*noise.noise(n*3.5+Vector(sd))); v.co.z *= .62
    me = bpy.data.meshes.new(name); bm.to_mesh(me); me.materials.append(M['rock']); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); return me
LIB = {}
def lib(key, meshes):
    c = bpy.data.collections.new(key); LIB[key] = c
    for i, m in enumerate(meshes): obj(f'{key}{i:02d}', m, c)
g = lambda k: np.random.default_rng(k)
lib('spruce', [conifer(g(10+i), H, z0, R).mesh(f'spruce{i}', [M['barkS'], M['needle']]) for i, (H, z0, R) in enumerate([(19, 1.6, 2.9), (23, 3.2, 3.2), (15, .9, 2.5), (20, 2.4, 2.6)])])
lib('pine', [conifer(g(20+i), H, z0, R, .9).mesh(f'pine{i}', [M['barkS'], M['needle']]) for i, (H, z0, R) in enumerate([(22, 10.5, 2.9), (25, 13, 3.1), (20, 9, 2.6)])])
lib('broad', [broadleaf(g(30+i), H, sp, 30000).mesh(f'broad{i}', [M['barkB'], M['leaf']]) for i, (H, sp) in enumerate([(14, .75), (12, .9), (16, .65)])])
lib('bush', [broadleaf(g(40+i), 2.4, 1., 2600, .075, .22).mesh(f'bush{i}', [M['barkB'], M['leaf']]) for i in range(3)])
lib('fern', [fern(g(50+i)).mesh(f'fern{i}', [M['fern']]) for i in range(4)]); lib('grass', [grass(g(60+i)).mesh(f'grass{i}', [M['grass']]) for i in range(4)])
lib('litter', [litter(g(70+i)).mesh(f'litter{i}', [M['litter']]) for i in range(4)]); lib('rock', [rockm(g(80+i), f'rock{i}') for i in range(4)])

def scatter(key, t, y, scale, sink=0., tilt=.04, align=False):
    """copy plants onto points (t = metres sideways from the road centre, y = along the road)"""
    n = len(t); P = np.c_[rx(y)+t, y, height(t, y)-sink]; me = bpy.data.meshes.new('pts_'+key); me.vertices.add(n); me.vertices.foreach_set('co', P.astype('f4').ravel())
    R = np.c_[rng.normal(0, tilt, n), rng.normal(0, tilt, n), rng.random(n)*6.283]
    if align:
        e = .3; R[:, 0] = np.arctan((height(t, y+e)-height(t, y-e))/(2*e)); R[:, 1] = -np.arctan((height(t+e, y)-height(t-e, y))/(2*e)); R[:, 2] = 0
    at = me.attributes.new('rot', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', R.astype('f4').ravel()); at = me.attributes.new('scl', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.asarray(scale, 'f4')*np.ones(n, 'f4'))
    at = me.attributes.new('pick', 'INT', 'POINT'); at.data.foreach_set('value', rng.integers(0, 60, n).astype('i4')); o = obj('sc_'+key, me)
    ng = bpy.data.node_groups.new('gn_'+key, 'GeometryNodeTree'); ng.interface.new_socket('G', in_out='INPUT', socket_type='NodeSocketGeometry'); ng.interface.new_socket('G', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    N = ng.nodes; L = ng.links; i = N.new('NodeGroupInput'); u = N.new('NodeGroupOutput'); ip = N.new('GeometryNodeInstanceOnPoints'); ci = N.new('GeometryNodeCollectionInfo')
    ci.inputs[0].default_value = LIB[key]; ci.inputs['Separate Children'].default_value = True; ci.inputs['Reset Children'].default_value = True; ip.inputs['Pick Instance'].default_value = True
    def at_(nm, ty): x = N.new('GeometryNodeInputNamedAttribute'); x.data_type = ty; x.inputs[0].default_value = nm; return x.outputs[0]
    L.new(i.outputs[0], ip.inputs['Points']); L.new(ci.outputs[0], ip.inputs['Instance']); L.new(at_('pick', 'INT'), ip.inputs['Instance Index'])
    er = N.new('FunctionNodeEulerToRotation'); L.new(at_('rot', 'FLOAT_VECTOR'), er.inputs[0]); L.new(er.outputs[0], ip.inputs['Rotation']); L.new(at_('scl', 'FLOAT'), ip.inputs['Scale']); L.new(ip.outputs[0], u.inputs[0])
    o.modifiers.new('gn', 'NODES').node_group = ng; return o

# ---------- ground and road (one mesh, painted by distance from the road centre) ----------
ya, yb = Y0[SHOT]-90, Y0[SHOT]+(900 if SHOT in (1, 4) else 330)
if SHOT == 3: ya = Y0[3]-330; yb = Y0[3]+200
c0 = np.arange(-3.6, 3.61, .3); c1 = np.arange(3.9, 16, .4); c2 = np.geomspace(17, 620, 70); T = np.r_[-c2[::-1], -c1[::-1], c0, c1, c2]
yn = np.r_[np.arange(ya, min(yb, Y0[SHOT]+160), .5), np.arange(min(yb, Y0[SHOT]+160), yb, 3.)]
tt, yy = np.meshgrid(T, yn); V = np.stack([rx(yy)+tt, yy, height(tt, yy)], -1).reshape(-1, 3); nc = len(T); i = (np.arange(len(yn)-1)[:, None]*nc+np.arange(nc-1)[None]).ravel(); F = np.stack([i, i+1, i+nc+1, i+nc], 1)
m, q, b = newmat('ground'); pos = q.n('ShaderNodeNewGeometry').outputs['Position']; lat = q.attr('lat'); lon = q.attr('lon'); alat = q.math('ABSOLUTE', lat)
n1 = q.noise(.45, 5, pos); n2 = q.noise(7., 6, pos); n3 = q.noise(90., 3, pos); n4 = q.noise(1.6, 4, pos)
soil = q.mix(q.step(n2, .35, .68), (.05, .028, .014), (.17, .095, .04)); soil = q.mix(q.math('MULTIPLY', q.step(n1, .5, .62), .8), soil, (.045, .075, .018))
gravel = q.mix(q.step(n3, .35, .65), (.07, .055, .042), (.24, .19, .15))
edge = q.math('ADD', alat, q.math('MULTIPLY', q.math('SUBTRACT', q.noise(2.6, 6, pos), .5), .9)); soil = q.mix(q.step(edge, 3.7, 4.6), gravel, soil)
asph = q.mix(q.step(n3, .3, .7), (.035, .034, .036), (.105, .10, .098)); asph = q.mix(q.math('MULTIPLY', q.step(n1, .42, .6), .4), asph, (.045, .042, .042))
wear = q.math('MULTIPLY', q.step(q.math('ABSOLUTE', q.math('SUBTRACT', q.math('ABSOLUTE', q.math('SUBTRACT', alat, 1.55)), .75)), .35, .0), .3); asph = q.mix(wear, asph, (.12, .115, .11))
vo = q.n('ShaderNodeTexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = .55; wv = q.n('ShaderNodeVectorMath', operation='ADD'); q.L.new(pos, wv.inputs[0]); nn = q.n('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value = 1.7; q.L.new(pos, nn.inputs['Vector']); q.L.new(nn.outputs[1], wv.inputs[1]); q.L.new(wv.outputs[0], vo.inputs['Vector'])
crack = q.math('MULTIPLY', q.step(vo.outputs[0], .018, .004), q.step(n4, .48, .58)); asph = q.mix(q.math('MULTIPLY', crack, .8), asph, (.012, .011, .01))
dash = q.math('LESS_THAN', q.math('FRACT', q.math('DIVIDE', lon, 9.)), .36); line = q.math('MULTIPLY', q.step(alat, .075, .055), dash); el = q.step(q.math('ABSOLUTE', q.math('SUBTRACT', alat, 2.88)), .06, .045)
paint = q.math('MULTIPLY', q.math('ADD', line, el, clamp=True), q.step(q.noise(13., 5, pos), .36, .52)); asph = q.mix(q.math('MULTIPLY', paint, .8), asph, (.62, .6, .55))
isr = q.step(edge, 3.42, 3.28); q.put(b.inputs['Base Color'], q.mix(isr, soil, asph))
ro = q.math('ADD', .36, q.math('MULTIPLY', n4, .36)); mr = q.n('ShaderNodeMix'); q.L.new(isr, mr.inputs[0]); mr.inputs[2].default_value = .95; q.L.new(ro, mr.inputs[3]); q.L.new(mr.outputs[0], b.inputs['Roughness'])
hgt = q.math('ADD', q.math('MULTIPLY', n3, .25), q.math('MULTIPLY', q.math('MULTIPLY', n2, q.math('SUBTRACT', 1., isr)), 2.2)); hgt = q.math('SUBTRACT', hgt, q.math('MULTIPLY', crack, .2))
bp = q.n('ShaderNodeBump'); bp.inputs['Strength'].default_value = .6; bp.inputs['Distance'].default_value = .03; q.L.new(hgt, bp.inputs['Height']); q.L.new(bp.outputs[0], b.inputs['Normal'])
obj('ground', mesh('ground', V, F, [m], True, {'lat': tt.ravel(), 'lon': yy.ravel()}))

# ---------- car: a made-up boxy 4x4, nose towards +Y, driver on the right ----------
P = dict(body=None, cream=simple('cream', (.72, .62, .45), .3, 0, .6), black=simple('black', (.012, .012, .013), .55), rubber=simple('rubber', (.018, .017, .016), .85), chrome=simple('chrome', (.65, .65, .66), .18, 1),
    steel=simple('steel', (.06, .06, .065), .4, .8), headl=simple('headl', (1, .85, .6), .2, 0, 0, 13, (1, .72, .42)), amber=simple('amber', (.9, .25, .02), .2, 0, .5, .6), tail=simple('tail', (.7, .01, .01), .2, 0, .5, 7, (1, .03, .015)),
    seat=simple('seat', (.13, .06, .03), .7), skin=simple('skin', (.33, .17, .1), .6), shirt=simple('shirt', (.5, .42, .28), .9), hair=simple('hair', (.01, .008, .007), .6), bagA=simple('bagA', (.10, .13, .06), .9), bagB=simple('bagB', (.34, .16, .05), .75), bagC=simple('bagC', (.05, .1, .16), .9), plate=simple('plate', (.7, .7, .66), .5))
m, q, b = newmat('paint'); ps = q.n('ShaderNodeTexCoord').outputs['Object']; geo = q.n('ShaderNodeSeparateXYZ'); q.L.new(ps, geo.inputs[0]); dirt = q.math('MULTIPLY', q.step(geo.outputs[2], 1.05, .45), q.step(q.noise(3.5, 6, ps), .25, .7))
q.put(b.inputs['Base Color'], q.mix(q.math('MULTIPLY', dirt, .75), (.40, .035, .012), (.17, .10, .055))); q.put(b.inputs['Roughness'], q.math('ADD', .28, q.math('MULTIPLY', dirt, .5))); b.inputs['Coat Weight'].default_value = .8; b.inputs['Coat Roughness'].default_value = .05; P['body'] = m
m = bpy.data.materials.new('glass'); m.use_nodes = True; q = NT(m); q.N.remove(q.N['Principled BSDF']); tr = q.n('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.62, .66, .64, 1); em = q.n('ShaderNodeEmission')
fr = q.n('ShaderNodeFresnel'); fr.inputs[0].default_value = 1.5; rf = q.n('ShaderNodeSeparateXYZ'); rv = q.n('ShaderNodeTexCoord').outputs['Reflection']; q.L.new(rv, rf.inputs[0]); rr = q.n('ShaderNodeValToRGB'); e = rr.color_ramp.elements   # painted sky reflection: a real one is too noisy at low samples
e[0].position = .0; e[0].color = (.05, .04, .035, 1); e[1].position = .55; e[1].color = (.30, .36, .50, 1); x = e.new(.18); x.color = (.55, .33, .20, 1); q.put(rr.inputs[0], q.math('ADD', rf.outputs[2], q.math('MULTIPLY', q.math('SUBTRACT', q.noise(5., 4, rv), .5), .5)))
q.L.new(rr.outputs[0], em.inputs[0]); q.put(em.inputs[1], q.math('MULTIPLY', fr.outputs[0], 1.3)); mx = q.n('ShaderNodeAddShader'); q.L.new(tr.outputs[0], mx.inputs[0]); q.L.new(em.outputs[0], mx.inputs[1]); q.L.new(mx.outputs[0], q.N['Material Output'].inputs[0]); P['glass'] = m
root = bpy.data.objects.new('car', None); S.collection.objects.link(root); body = bpy.data.objects.new('carbody', None); S.collection.objects.link(body); body.parent = root
def fin(o, mt, bev=0, seg=3, par=None):
    o.data.materials.clear(); o.data.materials.append(P[mt]); o.parent = par or body; o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons))
    if bev: x = o.modifiers.new('b', 'BEVEL'); x.width = bev; x.segments = seg; x.limit_method = 'ANGLE'; x.harden_normals = True
    else:
        o.data.set_sharp_from_angle(angle=rad(35))
    return o
def box(c, s, mt, bev=.02, rot=(0, 0, 0), par=None, top=None):
    x, y, z = (k/2 for k in s); tx, ty = top or (1, 1)
    V = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x*tx, -y*ty, z), (x*tx, -y*ty, z), (x*tx, y*ty, z), (-x*tx, y*ty, z)]
    o = obj('box', mesh('box', V, np.array([(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]))); o.location = c; o.rotation_euler = rot; return fin(o, mt, bev, 3, par)
def cyl(c, r, d, mt, axis='X', bev=.008, k=40, par=None):
    an = np.arange(k)/k*2*np.pi; V = np.r_[np.c_[np.cos(an)*r, np.sin(an)*r, np.full(k, -d/2)], np.c_[np.cos(an)*r, np.sin(an)*r, np.full(k, d/2)]]; j = np.arange(k)
    me = bpy.data.meshes.new('cyl'); me.from_pydata(V.tolist(), [], [list(j[::-1]), list(j+k)]+[(int(i), int((i+1) % k), int((i+1) % k+k), int(i+k)) for i in j]); o = obj('cyl', me); o.location = c
    o.rotation_euler = {'X': (0, math.pi/2, 0), 'Y': (math.pi/2, 0, 0), 'Z': (0, 0, 0)}[axis]; return fin(o, mt, bev, 2, par)
def prism(poly, w, mt, bev=.03):
    """side outline (y, z) pushed out to width w"""
    n = len(poly); V = [(-w/2, y, z) for y, z in poly]+[(w/2, y, z) for y, z in poly]; me = bpy.data.meshes.new('prism'); me.from_pydata(V, [], [list(range(n))[::-1], list(range(n, 2*n))]+[(i, (i+1) % n, (i+1) % n+n, i+n) for i in range(n)])
    import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); return fin(obj('prism', me), mt, bev)
WR = .41; WY = (1.36, -1.30)
def arch(yc, r=.51, k=18): return [(yc+r*math.cos(t), WR+r*math.sin(t)) for t in np.linspace(.27, math.pi-.27, k)]
poly = [(2.06, .56), (2.08, .62), (2.08, 1.13), (1.98, 1.19), (.86, 1.24), (-2.08, 1.2), (-2.1, .56)]+[(y, max(.56, z)) for y, z in arch(WY[1])[::-1]]+[(y, max(.56, z)) for y, z in arch(WY[0])[::-1]]
prism(poly, 1.74, 'body', .035); box((0, 0, .52), (1.2, 3.9, .2), 'black', .02)
box((0, 1.42, 1.225), (1.3, 1.06, .07), 'body', .03)                     # bonnet
for x in (-.55, .55): box((x, 1.42, 1.262), (.04, .95, .012), 'black', .004)
# cabin with real window openings
yb0, yf0, yb1, yf1, zb, zt, wb, wt = -2.07, .84, -1.99, .40, 1.2, 1.86, 1.68, 1.50
V = [(-wb/2, yb0, zb), (wb/2, yb0, zb), (wb/2, yf0, zb), (-wb/2, yf0, zb), (-wt/2, yb1, zt), (wt/2, yb1, zt), (wt/2, yf1, zt), (-wt/2, yf1, zt)]
cab = obj('cab', mesh('cab', V, np.array([(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]))); fin(cab, 'body')
so_ = cab.modifiers.new('s', 'SOLIDIFY'); so_.thickness = .05; so_.offset = -1
cutc = bpy.data.collections.new('cut')
def cutter(pts, n):
    p = np.array(pts, float); n = np.array(n, float); k = len(p); me = bpy.data.meshes.new('cut'); me.from_pydata(np.r_[p-n, p+n].tolist(), [], [list(range(k))[::-1], list(range(k, 2*k))]+[(i, (i+1) % k, (i+1) % k+k, i+k) for i in range(k)])
    import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); obj('cut', me, cutc)
def lerp(a_, b_, t): return a_+(b_-a_)*t
z1, z2 = 1.27, 1.78; v1 = (z1-zb)/(zt-zb); v2 = (z2-zb)/(zt-zb)
for ya_, yb_, slant in ((-1.92, -1.18, 0), (-1.08, -.32, 0), (-.22, .70, .29)):       # side windows
    cutter([(x, y, z) for x, (y, z) in zip([0]*4, [(ya_, z1), (yb_, z1), (yb_-slant, z2), (ya_, z2)])], (.0, 0, 0)) if False else None
    q4 = [(ya_, z1), (yb_, z1), (yb_-slant, z2), (ya_+(.05 if ya_ < -1.5 else 0), z2)]; n = 4
    me = bpy.data.meshes.new('cut'); me.from_pydata([(-1, y, z) for y, z in q4]+[(1, y, z) for y, z in q4], [], [(3, 2, 1, 0), (4, 5, 6, 7)]+[(i, (i+1) % 4, (i+1) % 4+4, i+4) for i in range(4)]); import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); obj('cut', me, cutc)
    for sx in (-1, 1): 
        gx = lambda z: sx*(lerp(wb, wt, (z-zb)/(zt-zb))/2-.025); obj('pane', mesh('pane', [(gx(z), y, z) for y, z in q4], np.array([(0, 1, 2, 3)]), [P['glass']])).parent = body
for f0, f1, w_ in ((yf0, yf1, .72), (yb0, yb1, .66)):                                       # windscreen, rear window
    pts = [(-w_, lerp(f0, f1, v1), z1), (w_, lerp(f0, f1, v1), z1), (w_*.93, lerp(f0, f1, v2), z2), (-w_*.93, lerp(f0, f1, v2), z2)]; cutter(pts, (0, .2, .02))
    s_ = -.02 if f0 > 0 else .02; obj('pane', mesh('pane', [(x, y+s_, z) for x, y, z in pts], np.array([(0, 1, 2, 3)]), [P['glass']])).parent = body
S.collection.children.link(cutc)
for cu in list(cutc.objects): bo = cab.modifiers.new('bool', 'BOOLEAN'); bo.object = cu; bo.solver = 'EXACT'; cu.hide_render = True; cu.display_type = 'WIRE'; cu.parent = body
x = cab.modifiers.new('b', 'BEVEL'); x.width = .012; x.segments = 2; x.limit_method = 'ANGLE'
box((0, (yb1+yf1)/2, 1.895), (1.6, yf1-yb1+.12, .085), 'cream', .035)              # roof
# seams, handles, steps, trim
for sx in (-1, 1):
    for y in (.80, -.27, -.92): box((sx*.871, y, .92), (.004, .012, .56 if y != -.92 else .5), 'black', 0)
    for y in (-.12, -.82+.35): pass
    for y in (-.14, ): box((sx*.885, y, 1.1), (.03, .13, .025), 'chrome', .008)
    box((sx*.873, -.0, .80), (.012, 4.0, .03), 'black', .004) if False else None
    box((sx*.86, .04, .46), (.2, 1.62, .045), 'black', .015); box((sx*.875, -.02, 1.165), (.02, 1.7, .02), 'chrome', .005)
    box((sx*1.0, .72, 1.36), (.2, .09, .17), 'black', .03); box((sx*.9, .73, 1.28), (.14, .03, .03), 'black', .006)
    for yc in WY:      # wheel arch lips
        t = np.linspace(.2, math.pi-.2, 22); r0, r1 = .505, .575; V = []; 
        for th in t:
            for r_, xx in ((r0, .82), (r0, .95), (r1, .95), (r1-.0, .86)): V.append((sx*xx, yc+r_*math.cos(th), WR+r_*math.sin(th)))
        F = [(i*4+j, i*4+(j+1) % 4, i*4+4+(j+1) % 4, i*4+4+j) for i in range(21) for j in range(4)]+[(0, 1, 2, 3), (84, 87, 86, 85)]; me = mesh('lip', V, np.array(F)); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); fin(obj('lip', me), 'black', .012, 2)
        cyl((sx*.55, yc, WR+.05), .5, .5, 'black', 'X', 0) if False else None
    # front lamps, rear lamps
    cyl((sx*.60, 2.085, .97), .135, .05, 'chrome', 'Y'); cyl((sx*.60, 2.10, .97), .108, .05, 'headl', 'Y'); cyl((sx*.80, 2.08, .97), .045, .05, 'amber', 'Y')
    box((sx*.78, -2.1, .98), (.1, .04, .2), 'tail', .012); box((sx*.78, -2.1, .84), (.1, .035, .07), 'amber', .01)
box((0, 2.085, .97), (.86, .03, .26), 'black', .02)
for k in range(5): box((0, 2.105, .87+k*.05), (.82, .02, .014), 'chrome', .004)
box((0, 2.2, .60), (1.78, .14, .15), 'steel', .03); box((0, -2.2, .58), (1.74, .13, .14), 'steel', .03); box((0, 2.12, .47), (1.2, .1, .12), 'chrome', .02)
box((0, 2.277, .60), (.46, .008, .11), 'plate', .003); box((-.45, -2.13, .80), (.46, .02, .11), 'plate', .003)
for x in (-.5, .5): cyl((x, 2.24, .76), .07, .07, 'headl', 'Y')
# wheels
def wheel(par, sx, spare=False):
    pr = [(-.115, .25), (-.125, .33), (-.105, .385), (-.07, .405), (.07, .405), (.105, .385), (.125, .33), (.115, .25)]; k = 48; V = [(x, r*math.cos(t), r*math.sin(t)) for t in np.arange(k)/k*2*math.pi for x, r in pr]; n = len(pr)
    F = [(i*n+j, i*n+j+1, ((i+1) % k)*n+j+1, ((i+1) % k)*n+j) for i in range(k) for j in range(n-1)]; me = mesh('tyre', V, np.array(F)); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); fin(obj('tyre', me), 'rubber', 0, 3, par)
    V, F = [], []
    for i in range(30):
        t = i/30*2*math.pi
        for sg in (-1, 1):
            th = t+(sg*.05); c_, s_ = math.cos(th), math.sin(th); b0 = len(V)
            for r_ in (.395, .418):
                for x_, u in ((sg*.012, -.03), (sg*.115, -.022), (sg*.115, .03), (sg*.012, .022)): V.append((x_, r_*c_-u*s_, r_*s_+u*c_))
            F += [(b0+a_, b0+b_, b0+c2_, b0+d_) for a_, b_, c2_, d_ in ((4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]
    fin(obj('tread', mesh('tread', V, np.array(F))), 'rubber', 0, 3, par)
    cyl((sx*.06, 0, 0), .262, .10, 'cream', 'X', .012, 48, par); cyl((sx*.112, 0, 0), .2, .012, 'cream', 'X', .004, 40, par); cyl((sx*.12, 0, 0), .07, .06, 'chrome', 'X', .015, 24, par)
    for i in range(8): t = i/8*2*math.pi; cyl((sx*.115, .15*math.cos(t), .15*math.sin(t)), .03, .012, 'black', 'X', 0, 16, par)
WH = []
for yc in WY:
    for sx in (-1, 1):
        st = bpy.data.objects.new('steer', None); S.collection.objects.link(st); st.parent = root; st.location = (sx*.77, yc, WR); sp = bpy.data.objects.new('spin', None); S.collection.objects.link(sp); sp.parent = st; wheel(sp, sx); WH.append((st, sp, yc > 0))
sp = bpy.data.objects.new('spare', None); S.collection.objects.link(sp); sp.parent = body; sp.location = (.18, -2.24, 1.08); sp.rotation_euler = (0, 0, -math.pi/2); wheel(sp, 1)
# roof rack and luggage
for x in (-.70, .70): cyl((x, -.8, 2.06), .014, 2.2, 'black', 'Y', 0, 12)
for y in np.linspace(-1.88, .28, 7): cyl((0, y, 2.0), .012, 1.4, 'black', 'X', 0, 12)
for x in (-.70, .70):
    for y in (-1.88, -1.1, -.4, .28): cyl((x, y, 1.99), .012, .14, 'black', 'Z', 0, 12)
for y in (-1.88, .28): cyl((0, y, 2.06), .014, 1.4, 'black', 'X', 0, 12)
box((-.22, -1.42, 2.15), (.82, .62, .27), 'bagB', .05); box((-.22, -1.42, 2.15), (.84, .05, .285), 'black', .01); box((.42, -1.35, 2.12), (.4, .75, .2), 'bagC', .08); cyl((0, -.72, 2.13), .13, 1.15, 'bagA', 'X', .05); cyl((-.3, -.72, 2.13), .135, .04, 'black', 'X', 0); cyl((.3, -.72, 2.13), .135, .04, 'black', 'X', 0); box((.1, -.2, 2.09), (.9, .55, .15), 'bagA', .05)
# seats, driver on the right, steering wheel
for x in (-.38, .38): box((x, -.15, 1.13), (.46, .16, .62), 'seat', .06, (rad(8), 0, 0)); box((x, -.2, 1.54), (.24, .09, .17), 'seat', .04)
box((0, -1.05, 1.1), (1.25, .16, .55), 'seat', .06); box((0, .66, 1.16), (1.45, .25, .16), 'black', .04)
def ball(c, s, mt):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=1, location=c); o = bpy.context.object; o.scale = s; o.data.materials.clear(); return fin(o, mt)
box((.38, .0, 1.24), (.42, .22, .46), 'shirt', .09); ball((.38, .05, 1.59), (.085, .105, .125), 'skin'); ball((.38, .03, 1.625), (.095, .11, .11), 'hair'); ball((.38, .02, 1.45), (.055, .055, .07), 'skin')
bpy.ops.mesh.primitive_torus_add(location=(.38, .48, 1.3), rotation=(rad(65), 0, 0), major_radius=.18, minor_radius=.014); fin(bpy.context.object, 'black')
for x in (.22, .54): box((x, .25, 1.32), (.085, .45, .085), 'shirt', .035, (0, 0, 0))
for x in (-.6, .6):   # real light beams from the lamps
    L = bpy.data.lights.new('hl', 'SPOT'); L.energy = 300; L.spot_size = rad(62); L.spot_blend = .8; L.color = (1, .8, .55); L.shadow_soft_size = .08; o = bpy.data.objects.new('hl', L); S.collection.objects.link(o); o.parent = body; o.location = (x, 2.2, .97); o.rotation_euler = (rad(83), 0, 0)

# ---------- motion ----------
N = LEN[SHOT]; DY = 1/FPS; fs = np.arange(-2, N+3)
yl = np.arange(Y0[SHOT]-60, Y0[SHOT]+260, .05); LANE = -1.55
px = rx(yl)+LANE; pz = rz(yl)+.03; arc = np.r_[0, np.cumsum(np.sqrt(np.diff(px)**2+np.diff(yl)**2))]; a0 = np.interp(Y0[SHOT], yl, arc)
def car_at(f): s = f/FPS*SPEED[SHOT]; y = np.interp(a0+s, arc, yl); return s, y
def lane(y): return Vector((float(rx(y))+LANE, float(y), float(height(LANE, y))))
def head(y): d = lane(y+1.2)-lane(y-1.2); return d
def key(o, f, loc=None, rot=None):
    if loc is not None: o.location = loc; o.keyframe_insert('location', frame=int(f))
    if rot is not None: o.rotation_euler = rot; o.keyframe_insert('rotation_euler', frame=int(f))
for f in fs:
    s, y = car_at(f); d = head(y); yaw = math.atan2(-d.x, d.y); pit = math.atan2(d.z, math.hypot(d.x, d.y)); key(root, f, lane(y), (pit, 0, yaw)); t = f/FPS
    d2 = head(y+3); st = (math.atan2(-d2.x, d2.y)-yaw)*1.2
    bn = .010*math.sin(t*11)+.007*math.sin(t*17.3+1)+.004*math.sin(t*29); key(body, f, (0, 0, bn), (.006*math.sin(t*7.1), .010*math.sin(t*5.3+.5)-st*.12, 0))
    for so2, sp2, fr_ in WH: key(sp2, f, None, (-s/WR, 0, 0)); fr_ and key(so2, f, None, (0, 0, st))
cam = bpy.data.cameras.new('c'); co = obj('cam', cam); S.camera = co; cam.sensor_width = 36
def rel(y, side, fwd, up): p = lane(y+fwd); return Vector((float(rx(y+fwd))+side, y+fwd, float(rz(y+fwd))+up))
def camera(f):
    """where the camera is, what it looks at, lens, focus distance"""
    t = f/FPS; s, y = car_at(f); u = f/(N-1); c = lane(y)+Vector((0, 0, 1.)); wob = Vector((.012*math.sin(t*2.1), 0, .010*math.sin(t*2.7+1)))
    if SHOT == 1:   # low at the roadside, the car sweeps past into the sun
        p = rel(38., 1.9, 0, .85); far = rel(38., -1.0, 30, 2.6); e = float(ss(.2, 1., u)); tg = far.lerp(c+Vector((.4, 0, .7)), .55*e); return p+Vector((0, .8*u, .1*u))+wob*.3, tg, 30, max(4.5, (c-p).length)
    if SHOT == 2:   # beside the car, inside the trees
        p = rel(y, 9.2, 1.0+2.2*u, 1.25-.1*u)+wob; return p, c+Vector((0, .5+.6*u, .28)), 40, (c-p).length-.9
    if SHOT == 3:   # in front, letting the car come closer
        p = rel(y, .55, 13.-5.2*u, .72+.2*u)+wob; return p, c+Vector((.55, 0, .12)), 48, (c-p).length-2.
    e = float(ss(.12, .95, u)); e2 = e**1.25   # 4: behind, then up over the trees
    p = rel(y, -1.0+2.3*e, -8.2-44*e, 1.7+23.5*e2)+wob; near = c+Vector((.25, 0, .35)); far = rel(y, 0, 170, 0); far.z = p.z-(far-p).length*math.tan(rad(9.2)); d1 = (near-p).normalized(); d2 = (far-p).normalized(); return p, p+d1.lerp(d2, float(ss(.02, .66, u)))*20, 32-9*e, (c-p).length
pts = [camera(f)[0] for f in fs]
for f in fs:
    p, tg, ln, fd = camera(f); co.location = p; co.rotation_euler = (tg-p).to_track_quat('-Z', 'Y').to_euler('XYZ', co.rotation_euler) if f > -2 else (tg-p).to_track_quat('-Z', 'Y').to_euler(); key(co, f, p, co.rotation_euler.copy())
    cam.lens = ln; cam.dof.focus_distance = fd; cam.keyframe_insert('lens', frame=int(f)); cam.dof.keyframe_insert('focus_distance', frame=int(f))
cam.dof.use_dof = True; cam.dof.aperture_fstop = {1: 4., 2: 3.2, 3: 2.8, 4: 5.6}[SHOT]

# ---------- plant the forest ----------
CP = np.array([[p.x, p.y, p.z] for p in pts]); yc0, yc1 = CP[:, 1].min(), CP[:, 1].max(); back = SHOT == 3
def field(cell, tmin, tmax, y_a, y_b, keep=1.):
    t = np.arange(-tmax, tmax, cell); y = np.arange(y_a, y_b, cell); t, y = np.meshgrid(t, y); t = (t+rng.uniform(-.48, .48, t.shape)*cell).ravel(); y = (y+rng.uniform(-.48, .48, y.shape)*cell).ravel(); k = (np.abs(t) > tmin) & (rng.random(len(t)) < keep); return t[k], y[k]
def clear(t, y, r):  # keep plants off the camera's path
    x = rx(y)+t; h = height(t, y); d = np.full(len(t), 1e9)
    for p in CP[::3]: d = np.minimum(d, np.hypot(x-p[0], y-p[1])+np.maximum(0, (p[2]-h-26))*9)
    return d > r
fa_, fb_ = (yc0-(330 if back else 45), yc1+(70 if back else 330 if SHOT != 2 else 110))
t, y = field(4.1, 6.4, 75, fa_, fb_, .92)
if SHOT in (1, 4): t2, y2 = field(9.5, 75, 430, yc0-20, yc1+820); t3, y3 = field(7, 6.6, 75, fb_, yc1+820); t = np.r_[t, t2, t3]; y = np.r_[y, y2, y3]
if SHOT == 2: t2, y2 = field(6, 75, 170, yc0-60, yc1+150); t = np.r_[t, t2]; y = np.r_[y, y2]
k = clear(t, y, 3.4 if SHOT != 2 else 2.6); t, y = t[k], y[k]
grove = fbm((rx(y)+t)/26, y/26, 3)+rng.normal(0, .07, len(t)); d = np.abs(t); kind = np.where(grove > .10, 2, np.where(grove > -.10, 1, 0)); kind = np.where((d < 11) & (kind == 0) & (rng.random(len(t)) < .6), 1, kind)
if SHOT == 2: kind = np.where((t > 2) & (t < 24), 1, kind); keep = ~((t > 2) & (t < 11.5) & (rng.random(len(t)) < .62)) & ~((t < -6) & (t > -45) & (rng.random(len(t)) < .74)); t, y, kind = t[keep], y[keep], kind[keep]
for i, nm in enumerate(('spruce', 'pine', 'broad')): j = kind == i; scatter(nm, t[j], y[j], rng.uniform(.72, 1.18, j.sum()), .05)
R_ = 32 if SHOT != 4 else 26; ga, gb = (yc0-60, yc1+12) if back else (yc0-6, yc1+55) if SHOT != 2 else (yc0-22, yc1+30)
t, y = field(.62, 3.7, R_, ga, gb, .75); k = clear(t, y, .7) & (fbm((rx(y)+t)/5, y/5, 3)+rng.normal(0, .08, len(t)) > -.05-.12*(np.abs(t) < 7)); scatter('grass', t[k], y[k], rng.uniform(.5, 1.25, k.sum()), .0, .1)
t, y = field(1.15, 4.7, R_, ga, gb, .8); k = clear(t, y, 1.3) & (fbm((rx(y)+t)/8+40, y/8, 3) > -.06); scatter('fern', t[k], y[k], rng.uniform(.6, 1.35, k.sum()), .02, .12)
t, y = field(4.6, 5.6, 45, ga-10, gb+30, .5); k = clear(t, y, 2.4); scatter('bush', t[k], y[k], rng.uniform(.4, 1.0, k.sum()), .02)
t, y = field(2.0, 2.4, 20, ga, gb, .85); scatter('litter', t, y, 1., 0, 0, True); t, y = field(2.6, 0, 3, ga, gb, .25); scatter('litter', t, y, rng.uniform(.6, 1., len(t)), 0, 0, True)
t, y = field(7, 4.8, 40, ga, gb, .5); k = clear(t, y, 1.8); scatter('rock', t[k], y[k], rng.uniform(.15, .75, k.sum())**1.3, .03, .3)
# leaves lifted by the car, and a few falling
lm = litter(g(99), 1, .001).mesh('flyleaf', [M['litter']])
for i in range(70 if SHOT != 2 else 40):
    r = g(500+i); o = obj('fly', lm); o.scale = (1.1,)*3; fall = i % 5 == 0; f0 = r.uniform(-20, N); kick = Vector((r.normal(0, .9), r.uniform(1., 5.5), r.uniform(.8, 2.6))); w = r.uniform(4, 13, 3); ph = r.random(3)*6
    if fall: b0 = Vector(CP[int(r.uniform(0, len(CP)))].tolist())+Vector((r.uniform(-6, 6), r.uniform(4, 22)*(-1 if back else 1), r.uniform(1, 5)))
    else: _, yk = car_at(f0); b0 = lane(yk-2.0)+Vector((r.uniform(-1.1, 1.1), 0, .03))
    for f in range(-2, N+3, 1):
        dt = (f-f0)/FPS
        if fall: dt = f/FPS; p = b0+Vector((.5*math.sin(dt*1.7+ph[0]), .4*dt, -.75*dt+.12*math.sin(dt*3.4+ph[1])))
        else:
            dt = max(0, dt); drag = (1-math.exp(-1.6*dt))/1.6; zz = b0.z+kick.z*drag-.9*max(0, dt-.25)**1.5+.05*math.sin(dt*8+ph[0]); p = Vector((b0.x+kick.x*drag+.12*math.sin(dt*5+ph[1])*min(1, dt), b0.y+kick.y*drag, max(b0.z, zz)))
        mv = 1 if fall or (dt > 0 and p.z > b0.z+.001) else 0; key(o, f, p, tuple(ph+w*dt*(1 if fall else min(dt, 1.6)/max(dt, .01))))

# ---------- light ----------
az, el_ = SUN[SHOT]; ymid = (yc0+yc1)/2; dr = float(rx(ymid+20)-rx(ymid-20))/40; ang = math.atan(dr)+rad(az); sd = Vector((math.sin(ang)*math.cos(rad(el_)), math.cos(ang)*math.cos(rad(el_)), math.sin(rad(el_))))
L = bpy.data.lights.new('sun', 'SUN'); L.energy = 11; L.color = (1, .56, .24); L.angle = rad(1.1); o = bpy.data.objects.new('sun', L); S.collection.objects.link(o); o.rotation_euler = (-sd).to_track_quat('-Z', 'Y').to_euler()
W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True; q = NT(W); bg = q.N['Background']; dv = q.n('ShaderNodeTexCoord').outputs['Generated']; sp3 = q.n('ShaderNodeSeparateXYZ'); q.L.new(dv, sp3.inputs[0]); z = sp3.outputs[2]
dt = q.n('ShaderNodeVectorMath', operation='DOT_PRODUCT'); q.L.new(dv, dt.inputs[0]); dt.inputs[1].default_value = sd; dp = q.math('MAXIMUM', dt.outputs['Value'], 0.)
r = q.n('ShaderNodeValToRGB'); e = r.color_ramp.elements; stops = [(0, (.95, .42, .17)), (.10, (.85, .42, .25)), (.25, (.46, .36, .42)), (.6, (.14, .20, .38)), (1, (.07, .12, .27))]
while len(e) < len(stops): e.new(.5)
for k_, (p, c) in zip(e, stops): k_.position = p; k_.color = (*c, 1)
q.put(r.inputs[0], q.math('MAXIMUM', z, 0.)); sky = r.outputs[0]
# thin clouds, stretched towards the horizon
cv = q.n('ShaderNodeVectorMath', operation='DIVIDE'); zz = q.math('ADD', q.math('MAXIMUM', z, 0.), .12); cx = q.n('ShaderNodeCombineXYZ'); q.L.new(zz, cx.inputs[0]); q.L.new(zz, cx.inputs[1]); cx.inputs[2].default_value = 1; q.L.new(dv, cv.inputs[0]); q.L.new(cx.outputs[0], cv.inputs[1]); mp = q.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.55, 1.5, .0); q.L.new(cv.outputs[0], mp.inputs[0])
cl = q.math('MULTIPLY', q.step(q.noise(1.3, 7, mp.outputs[0]), .48, .72), .75); sky = q.mix(cl, sky, (1.25, .55, .30))
def glow(p, c): x = q.n('ShaderNodeVectorMath', operation='SCALE'); x.inputs[0].default_value = c; q.L.new(q.math('POWER', dp, float(p)), x.inputs['Scale']); return x.outputs[0]
def add(a_, b_): x = q.n('ShaderNodeVectorMath', operation='ADD'); q.L.new(a_, x.inputs[0]); q.L.new(b_, x.inputs[1]); return x.outputs[0]
sky = add(add(sky, glow(6, (.55, .20, .05))), glow(60, (2.2, .95, .28))); disc = q.n('ShaderNodeVectorMath', operation='SCALE'); disc.inputs[0].default_value = (90, 52, 22); q.L.new(q.math('MULTIPLY', q.step(dt.outputs['Value'], math.cos(rad(1.25)), math.cos(rad(.95))), q.n('ShaderNodeLightPath').outputs['Is Camera Ray']), disc.inputs['Scale']); sky = add(sky, disc.outputs[0])
q.L.new(sky, bg.inputs[0]); bg.inputs[1].default_value = 1.

# ---------- mist: every surface fades to a glowing haze with distance, warmer towards the sun ----------
FOG = {1: (.0055, .95), 2: (.0075, .9), 3: (.005, .7), 4: (.0030, .95)}[SHOT]
for m in bpy.data.materials:
    if m.name == 'glass' or not m.node_tree: continue
    q = NT(m); mo = next(n for n in q.N if n.type == 'OUTPUT_MATERIAL'); src = mo.inputs[0].links[0].from_socket
    dist = q.n('ShaderNodeCameraData').outputs['View Distance']; fa = q.math('MULTIPLY', q.math('SUBTRACT', 1., q.math('EXPONENT', q.math('MULTIPLY', q.math('MAXIMUM', q.math('SUBTRACT', dist, 6.), 0.), -FOG[0]))), FOG[1])
    fa = q.math('MULTIPLY', fa, q.n('ShaderNodeLightPath').outputs['Is Camera Ray']); dt = q.n('ShaderNodeVectorMath', operation='DOT_PRODUCT'); q.L.new(q.n('ShaderNodeNewGeometry').outputs['Incoming'], dt.inputs[0]); dt.inputs[1].default_value = -sd; dp = q.math('MAXIMUM', dt.outputs['Value'], 0.)
    base = q.n('ShaderNodeCombineXYZ'); base.inputs[0].default_value, base.inputs[1].default_value, base.inputs[2].default_value = .20, .18, .22
    col = add(add(base.outputs[0], glow(4, (.55, .25, .08))), glow(40, (1.3, .62, .2))); em = q.n('ShaderNodeEmission'); q.L.new(col, em.inputs[0]); mx = q.n('ShaderNodeMixShader')
    q.L.new(fa, mx.inputs[0]); q.L.new(src, mx.inputs[1]); q.L.new(em.outputs[0], mx.inputs[2]); q.L.new(mx.outputs[0], mo.inputs[0]); m.cycles.emission_sampling = 'NONE'

# ---------- render ----------
S.render.engine = 'CYCLES'; C = S.cycles; C.device = 'CPU'; C.samples = SPP; C.use_adaptive_sampling = True; C.adaptive_threshold = .06; C.use_denoising = True; C.denoiser = 'OPENIMAGEDENOISE'; C.denoising_prefilter = 'FAST'; C.denoising_quality = 'BALANCED' if hasattr(C, 'denoising_quality') else 0
C.max_bounces = 4; C.diffuse_bounces = 2; C.glossy_bounces = 2; C.transmission_bounces = 3; C.transparent_max_bounces = 6; C.sample_clamp_indirect = 3; C.sample_clamp_direct = 12; C.caustics_reflective = C.caustics_refractive = False
R = S.render; R.use_persistent_data = True; R.use_motion_blur = True; R.motion_blur_shutter = .45; R.resolution_x = 1920; R.resolution_y = 816; R.resolution_percentage = PCT; R.fps = FPS; S.frame_start = 0; S.frame_end = N-1
S.view_layers[0].use_pass_mist = True; W.mist_settings.start = 0; W.mist_settings.depth = 600; W.mist_settings.falloff = 'LINEAR'
try: R.image_settings.media_type = 'MULTI_LAYER_IMAGE'
except Exception: pass
R.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; R.image_settings.color_depth = '16'; R.image_settings.exr_codec = 'ZIP'
C.use_fast_gi = True; C.fast_gi_method = 'REPLACE'; C.ao_bounces_render = 1; C.ao_bounces = 1; W.light_settings.distance = 6; W.light_settings.ao_factor = .5; S.render.use_simplify = True; W.cycles.sampling_method = 'NONE'
for k_ in ('headl', 'tail', 'amber'): P[k_].cycles.emission_sampling = 'NONE'
os.makedirs(OUT, exist_ok=True); info = {}
if FR == 'all': fl = list(range(N))
elif '-' in FR: x, y = map(int, FR.split('-')); fl = list(range(x, y+1))
else: fl = [int(x) for x in FR.split(',')]
for f in range(N):
    S.frame_set(f); mw = co.matrix_world; info[f] = dict(m=[list(r_) for r_ in mw], lens=cam.lens, sun=list(sd), dist=(root.location-co.location).length, y=root.location.y-co.location.y)
json.dump(info, open(f'{OUT}/cam{SHOT}.json', 'w')); print('BUILT', time.process_time(), flush=True)
for f in fl:
    pth = f'{OUT}/s{SHOT}_{f:04d}.exr'
    if FR == 'all' and os.path.exists(pth): continue
    t0 = time.time(); S.frame_set(f); R.filepath = pth; bpy.ops.render.render(write_still=True); print(f'FRAME {SHOT} {f} {time.time()-t0:.1f}s', flush=True)
