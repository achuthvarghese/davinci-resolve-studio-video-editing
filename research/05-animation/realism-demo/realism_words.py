"""One scene, eleven realism words. Each stage adds one word and keeps the earlier ones.
Run:  python realism_words.py OUTDIR [stages e.g. 0,1,2] [samples] [percent]
Needs Blender's Python (pip package bpy 5.3.1 on Python 3.13), or: blender -b -P realism_words.py -- OUTDIR
"""
import bpy, sys, math, random
from mathutils import Vector, noise
a = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
OUT = a[0]; SAMPLES = int(a[2]) if len(a) > 2 else 64; PCT = int(a[3]) if len(a) > 3 else 100
WORDS = ['flat start','procedural noise','normal mapping','roughness map','ambient occlusion','soft directional shadows',
         'subsurface scattering','planar reflection','fresnel rim light','water caustics','volumetric fog','emissive bloom']
STAGES = [int(x) for x in a[1].split(',')] if len(a) > 1 else range(12)

def mat(name, base, rough, st, kind):
    """kind: sand, rock, paint, chrome, rubber, glass, flag, water, light"""
    m = bpy.data.materials.new(name); m.use_nodes = True
    t = m.node_tree; N = t.nodes; L = t.links; b = N['Principled BSDF']
    def new(k, **kw):
        n = N.new(k)
        for p, v in kw.items(): setattr(n, p, v)
        return n
    geo = new('ShaderNodeNewGeometry'); pos = geo.outputs['Position']
    def tex(scale, detail=8):
        n = new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail
        L.new(pos, n.inputs['Vector']); return n.outputs[0]
    def ramp(src, stops):
        r = new('ShaderNodeValToRGB'); e = r.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for el, (p, c) in zip(e, stops): el.position = p; el.color = (*c, 1) if len(c) == 3 else c
        L.new(src, r.inputs[0]); return r.outputs[0]
    def mul(c1, c2, f=1.0, mode='MULTIPLY'):
        x = new('ShaderNodeMix', data_type='RGBA', blend_type=mode); x.inputs[0].default_value = f
        cs = [i for i in x.inputs if i.type == 'RGBA']
        for s, c in zip(cs, (c1, c2)):
            if hasattr(c, 'links'): L.new(c, s)
            else: s.default_value = (*c, 1)
        return [o for o in x.outputs if o.type == 'RGBA'][0]
    earthy = kind in ('sand', 'rock')
    col = None
    # 1 procedural noise: colour made by maths
    if st >= 1 and earthy:
        d = tuple(c*.45 for c in base); l = tuple(min(1, c*1.35) for c in base)
        col = ramp(tex(.7 if kind == 'sand' else 1.6), [(.3, d), (.5, base), (.7, l)])
        g = ramp(tex(38, 3), [(.35, (.62,)*3), (.65, (1.15,)*3)]); col = mul(col, g)
    if st >= 1 and kind == 'paint':
        dust = tex(2.4); f = ramp(dust, [(.5, (0,)*3), (.75, (.55,)*3)])
        x = mul(base, (.62, .34, .16), 0, 'MIX'); L.new(f, x.node.inputs[0]); col = x
    # 2 normal mapping: the light is told the surface has cracks, the mesh stays flat
    if st >= 2 and earthy:
        v = new('ShaderNodeTexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = 1.7 if kind == 'sand' else 1.3
        w = new('ShaderNodeVectorMath', operation='ADD'); L.new(pos, w.inputs[0])
        nn = new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value = 1.5; L.new(pos, nn.inputs['Vector']); L.new(nn.outputs[1], w.inputs[1])
        L.new(w.outputs[0], v.inputs['Vector'])
        crack = ramp(v.outputs[0], [(0, (0,)*3), (.06, (1,)*3)])
        h = mul(crack, tex(9), .45)
        bp = new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .75; bp.inputs['Distance'].default_value = .12
        L.new(h, bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    # 3 roughness: before it, everything has the same plastic shine
    b.inputs['Roughness'].default_value = .22
    if st >= 3:
        b.inputs['Roughness'].default_value = rough
        if kind == 'chrome': b.inputs['Metallic'].default_value = 1
        if earthy or kind == 'paint':
            lo, hi = (.75, 1) if earthy else (.12, .75)
            L.new(ramp(tex(2.4), [(.45, (lo,)*3), (.75, (hi,)*3)]), b.inputs['Roughness'])
    # 9 caustics, the cheap way: a warped cell pattern lit up on the pool floor
    if kind == 'water':
        floor = base
        if st >= 9:
            nn = new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value = 1.2; L.new(pos, nn.inputs['Vector'])
            w = new('ShaderNodeVectorMath', operation='ADD'); L.new(pos, w.inputs[0]); L.new(nn.outputs[1], w.inputs[1])
            v = new('ShaderNodeTexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = 1.9
            L.new(w.outputs[0], v.inputs['Vector'])
            c = ramp(v.outputs[0], [(0, (.8, 1, .92)), (.05, (.12, .5, .5)), (.16, (.01, .13, .17))]); col = c
            L.new(c, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .5
        if st >= 7:   # 7 planar reflection: a smooth flat layer that mirrors the scene
            b.inputs['Roughness'].default_value = .25; b.inputs['Specular IOR Level'].default_value = .5
            b.inputs['Coat Weight'].default_value = 1; b.inputs['Coat Roughness'].default_value = .015; b.inputs['Coat IOR'].default_value = 1.6
            bp = new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .05; bp.inputs['Distance'].default_value = .05
            L.new(tex(2.5, 2), bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Coat Normal'])
        else: b.inputs['Roughness'].default_value = .9; b.inputs['Specular IOR Level'].default_value = 0
    # 4 ambient occlusion: darken creases and contact points
    if st >= 4 and kind not in ('light', 'flag'):
        ao = new('ShaderNodeAmbientOcclusion', samples=8); ao.inputs['Distance'].default_value = .9
        r = ramp(ao.outputs['AO'], [(.25, (.12,)*3), (.95, (1,)*3)])
        col = mul(col if col is not None else base, r, 1 if st == 4 else .55)
    # 6 subsurface: sun passes through the cloth
    if kind == 'flag':
        chk = new('ShaderNodeTexChecker'); chk.inputs['Scale'].default_value = 1; uv = new('ShaderNodeTexCoord')
        mp = new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (6, 4, 1); L.new(uv.outputs['UV'], mp.inputs[0]); L.new(mp.outputs[0], chk.inputs[0])
        chk.inputs[1].default_value = (.95, .28, .06, 1); chk.inputs[2].default_value = (.9, .85, .75, 1); col = chk.outputs[0]
        b.inputs['Roughness'].default_value = .8
        if st >= 6:   # thin cloth: the thin-sheet version of subsurface scattering is a Translucent shader
            tr = new('ShaderNodeBsdfTranslucent'); L.new(col, tr.inputs[0]); mx = new('ShaderNodeMixShader'); mx.inputs[0].default_value = .7
            L.new(b.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], N['Material Output'].inputs[0])
    if col is not None: L.new(col, b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value = (*base, 1)
    if kind == 'light':
        b.inputs['Emission Color'].default_value = (*base, 1); b.inputs['Emission Strength'].default_value = 14 if st >= 11 else .5
    # 8 fresnel rim: edges that turn away from the camera catch cool light
    if st >= 8 and kind in ('paint', 'rock', 'rubber', 'chrome'):
        lw = new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5
        p = new('ShaderNodeMath', operation='POWER'); p.inputs[1].default_value = 5; L.new(lw.outputs['Facing'], p.inputs[0])
        k = new('ShaderNodeMath', operation='MULTIPLY'); k.inputs[1].default_value = 1.0 if kind != 'rock' else .35; L.new(p.outputs[0], k.inputs[0])
        b.inputs['Emission Color'].default_value = (.45, .75, 1, 1); L.new(k.outputs[0], b.inputs['Emission Strength'])
    return m

def build(st):
    bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(4)
    S = bpy.context.scene; S.render.engine = 'CYCLES'
    C = S.cycles; C.device = 'CPU'; C.samples = SAMPLES; C.use_denoising = True; C.max_bounces = 5; C.volume_bounces = 0; C.sample_clamp_indirect = 4
    M = {k: mat(k, *v, st, k.split('_')[0]) for k, v in dict(sand=((.62, .27, .09), .95), rock=((.5, .17, .07), .9), paint=((.02, .2, .32), .3),
        chrome=((.75, .75, .75), .08), rubber=((.025,)*3, .85), glass=((.02, .03, .04), .05), flag=((1, .5, .1), .8), water=((.03, .3, .36), .1),
        light_r=((1, .06, .03), .5), light_w=((1, .75, .4), .5), light_c=((.05, .8, 1), .5)).items()}
    def fin(o, m, bevel=0, smooth=True):
        o.data.materials.append(M[m])
        if bevel: x = o.modifiers.new('b', 'BEVEL'); x.width = bevel; x.segments = 4
        if smooth: o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons))
        return o
    def box(p, s, m, bevel=.05, rot=(0, 0, 0)):
        bpy.ops.mesh.primitive_cube_add(size=1, location=p, rotation=rot); o = bpy.context.object; o.scale = s
        bpy.ops.object.transform_apply(location=False, rotation=False); return fin(o, m, bevel)
    def cyl(p, r, d, m, rot=(0, 0, 0), bevel=.03):
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=p, rotation=rot, vertices=64); return fin(bpy.context.object, m, bevel)
    def rock(p, s, seed, tall=1):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5, radius=1, location=p); o = bpy.context.object
        for v in o.data.vertices:
            n = v.co.normalized(); q = n*1.3+Vector((seed*7.1, 0, 0)); v.co = n*(1+.38*noise.noise(q)+.14*noise.noise(q*3.1))
            v.co.z = round(v.co.z*3.2)/3.2*.35+v.co.z*.65; v.co.x *= s; v.co.y *= s; v.co.z *= s*tall
        fin(o, 'rock')
    # ground with a dip for the pool
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=240, y_subdivisions=240, size=60, location=(0, 15, 0)); g = bpy.context.object
    for v in g.data.vertices:
        x, y = v.co.x, v.co.y+15
        d = ((x-1.0)/3.6)**2+((y+3.2)/1.75)**2+.35*noise.noise(Vector((x*.8, y*.8, 0)))
        v.co.z = .16*noise.noise(Vector((x*.35, y*.35, 2)))*min(1, max(0, (abs(y-.6)-1.2)))-.45*max(0, 1-d)-.03
    fin(g, 'sand')
    bpy.ops.mesh.primitive_plane_add(size=1, location=(1, -3.2, -.12)); w = bpy.context.object; w.scale = (9, 5, 1); fin(w, 'water')
    for p, s, sd, t in [((-5.2, 6, .6), 2.3, 1, 1.9), ((5.6, 7.5, .6), 2.7, 2, 1.7), ((0.6, 15, .5), 3.6, 3, 1.3), ((-11, 14, 1), 4, 5, 1.8), ((11, 16, 1), 4.4, 6, 1.7),
                        ((-3.6, -1.9, .05), .5, 7, .8), ((-3.0, -2.5, 0), .27, 8, .8), ((4.4, -.9, .05), .42, 9, .8), ((3.9, 2.6, .1), .6, 4, .9)]: rock(p, s, sd, t)
    # buggy, side on, nose to the right
    box((0, .5, .62), (3.3, 1.35, .42), 'paint', .16); box((-.25, .5, 1.02), (1.6, 1.15, .5), 'paint', .2)
    box((-.25, .5, 1.05), (1.25, 1.19, .28), 'glass', .08); box((-1.62, .5, 1.12), (.42, 1.5, .06), 'paint', .025); box((-1.55, .5, .95), (.08, .9, .35), 'chrome', .02)
    box((1.72, .5, .5), (.12, 1.4, .16), 'chrome', .06); box((-1.72, .5, .5), (.12, 1.4, .16), 'chrome', .06); box((0, -.2, .42), (1.7, .1, .1), 'chrome', .04)
    for x in (-1.08, 1.08):
        for y in (-.18, 1.18):
            cyl((x, y, .41), .43, .34, 'rubber', (math.pi/2, 0, 0), .07); cyl((x, y-.13 if y < 0 else y+.13, .41), .24, .14, 'chrome', (math.pi/2, 0, 0), .04)
    box((1.64, -.0, .72), (.1, .32, .13), 'light_w', .03); box((-1.65, -.0, .72), (.08, .32, .1), 'light_r', .03); box((.0, -.185, .72), (1.5, .03, .05), 'light_c', .01)
    # flag and gate
    cyl((-2.75, .9, 1.7), .045, 3.5, 'chrome')
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=80, y_subdivisions=50, size=1, location=(-1.9, .9, 2.85), rotation=(math.pi/2, 0, 0)); f = bpy.context.object
    f.scale = (1.7, 1.1, 1); bpy.ops.object.transform_apply(location=False, rotation=False)
    for v in f.data.vertices: u = v.co.x+.85; v.co.z = .16*u*math.sin(u*5+v.co.y*1.3)
    fin(f, 'flag')
    for x in (2.75, 3.65): cyl((x, 1.6, 1.3), .05, 2.7, 'rubber')
    for z in (2.0, 2.3, 2.6): box((3.2, 1.56, z), (.85, .06, .09), 'light_c', .02)
    # light: one low sun from behind left, plus sky
    sun = bpy.data.lights.new('sun', 'SUN'); so = bpy.data.objects.new('sun', sun); S.collection.objects.link(so)
    so.rotation_euler = Vector((.62, -.62, -.52)).to_track_quat('-Z', 'Y').to_euler(); sun.energy = 5; sun.color = (1, .8, .58); sun.angle = math.radians(2.5)
    W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True; t = W.node_tree; bg = t.nodes['Background']
    tc = t.nodes.new('ShaderNodeTexCoord'); sep = t.nodes.new('ShaderNodeSeparateXYZ'); r = t.nodes.new('ShaderNodeValToRGB')
    t.links.new(tc.outputs['Generated'], sep.inputs[0]); t.links.new(sep.outputs[2], r.inputs[0]); t.links.new(r.outputs[0], bg.inputs[0])
    e = r.color_ramp.elements; e[0].position = 0; e[0].color = (1, .62, .36, 1); e[1].position = .6; e[1].color = (.13, .33, .62, 1); bg.inputs[1].default_value = .6
    # 5 shadows: before this word nothing blocks light, 7: before this word nothing is seen in a reflection
    for o in S.objects:
        if o.type == 'MESH': o.visible_shadow = o.visible_diffuse = st >= 5; o.visible_glossy = st >= 7
    if st >= 10:  # 10 fog: a box of thin air that light can hit
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 14, 5)); o = bpy.context.object; o.scale = (60, 50, 11); m = bpy.data.materials.new('fog'); m.use_nodes = True
        T = m.node_tree; T.nodes.clear(); vs = T.nodes.new('ShaderNodeVolumeScatter'); vs.inputs['Color'].default_value = (1, .86, .72, 1)
        vs.inputs['Density'].default_value = .016; vs.inputs['Anisotropy'].default_value = .55; ou = T.nodes.new('ShaderNodeOutputMaterial'); T.links.new(vs.outputs[0], ou.inputs['Volume']); o.data.materials.append(m)
        o.visible_glossy = o.visible_diffuse = False
    cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); S.collection.objects.link(co); S.camera = co; cam.lens = 38
    co.location = (.9, -9.2, 2.35); co.rotation_euler = (Vector((.25, .6, 1.0))-co.location).to_track_quat('-Z', 'Y').to_euler()
    R = S.render; R.resolution_x = 1080; R.resolution_y = 1080; R.resolution_percentage = PCT; R.image_settings.file_format = 'PNG'; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
    if st >= 11:  # 11 bloom: bright pixels spill, done after the render
        G = bpy.data.node_groups.new('comp', 'CompositorNodeTree'); S.compositing_node_group = G
        G.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
        rl = G.nodes.new('CompositorNodeRLayers'); gl = G.nodes.new('CompositorNodeGlare'); go = G.nodes.new('NodeGroupOutput')
        gl.inputs['Type'].default_value = 'Bloom'; gl.inputs['Threshold'].default_value = 2.0; gl.inputs['Strength'].default_value = .7; gl.inputs['Size'].default_value = .5
        G.links.new(rl.outputs[0], gl.inputs[0]); G.links.new(gl.outputs[0], go.inputs[0])
    R.filepath = f'{OUT}/{st:02d}_{WORDS[st].replace(" ", "_")}.png'
    bpy.ops.render.render(write_still=True)
for s in STAGES: build(s)
