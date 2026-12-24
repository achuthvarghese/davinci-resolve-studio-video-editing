"""Light, lens, material and camera terms shown on one Blender scene.
Run: python look_terms.py OUTDIR [names|all] [samples] [size]   (uses the scene from realism_words.py, keep both files together)
Stills come as NAME_0.png (without) and NAME_1.png (with). Camera moves come as NAME_f000.png and so on."""
import sys, os, math, bpy
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
OUT = os.path.abspath(args[0]); PICK = args[1] if len(args) > 1 else 'all'; SPP = int(args[2]) if len(args) > 2 else 16; SIZE = int(args[3]) if len(args) > 3 else 1080
import types, re
code = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'realism_words.py')).read()
code = code.replace("for s in STAGES: build(s)", "").replace("    bpy.ops.render.render(write_still=True)\n", "")
keep = sys.argv; sys.argv = ['x', OUT, '0', str(SPP), '100']; ns = {}; exec(compile(code, 'realism_words', 'exec'), ns); sys.argv = keep
D = bpy.data; FRAMES = 36
def scene(st=9):
    ns['build'](st); S = bpy.context.scene; S.render.resolution_x = S.render.resolution_y = SIZE; S.render.use_persistent_data = True
    for k in ('paint', 'rock', 'rubber', 'chrome'):   # no rim light here, so each term is seen alone
        t = D.materials[k].node_tree; i = t.nodes['Principled BSDF'].inputs['Emission Strength']; [t.links.remove(l) for l in list(i.links)]; i.default_value = 0
    return S
def look(c, frm, to): c.location = frm; c.rotation_euler = (Vector(to)-Vector(frm)).to_track_quat('-Z', 'Y').to_euler()
def shot(S, name): S.render.filepath = f'{OUT}/{name}.png'; bpy.ops.render.render(write_still=True)
def sun(d, e, col, ang=2.5): o = D.objects['sun']; o.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler(); o.data.energy = e; o.data.color = col; o.data.angle = math.radians(ang)
def sky(lo, hi, k): t = D.worlds['w'].node_tree; e = [n for n in t.nodes if n.type == 'VALTORGB'][0].color_ramp.elements; e[0].color = (*lo, 1); e[1].color = (*hi, 1); t.nodes['Background'].inputs[1].default_value = k
def lamps(k):
    for n in ('light_r', 'light_w', 'light_c'): D.materials[n].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = k
def noon(): sun((.15, .35, -.92), 4.5, (1, .98, .95)); sky((.62, .76, .92), (.16, .36, .72), .8)
def orb(loc, r, m):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=64, ring_count=32); o = bpy.context.object; o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons)); o.data.materials.append(m); return o
def bulbs():
    import random; random.seed(2); m = []
    for c in ((1, .5, .15), (1, .15, .1), (.1, .7, 1)):
        x = D.materials.new('bulb'); x.use_nodes = True; b = x.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = 25; m.append(x)
    for i in range(34): orb((random.uniform(-7, 8), random.uniform(8, 13), random.uniform(.4, 4.6)), .055, m[i % 3])
DUSK = ((.16, .2, .42), (.03, .07, .22))
def golden_hour(on):
    S = scene(); noon()
    if on: sun((.8, -.5, -.3), 5.5, (1, .6, .28)); sky((1, .5, .22), (.22, .3, .5), .55)
    return S
def blue_hour(on):
    S = scene(); noon()
    if on: sun((.8, -.5, -.3), .12, (.5, .6, 1)); sky(*DUSK, 1.7)
    return S
def practical_lights(on):
    S = scene(11 if on else 9); sun((.8, -.5, -.3), .12, (.5, .6, 1)); sky(*DUSK, .5); lamps(18 if on else 0)
    if on: [o.hide_set(False) for o in S.objects]; fog = [o for o in S.objects if o.data and getattr(o.data, 'materials', None) and o.data.materials and o.data.materials[0].name == 'fog']; [setattr(o, 'hide_render', True) for o in fog]
    return S
def silhouette(on):
    S = scene(); look(S.camera, (.6, -7.5, .75), (.1, .6, 1.5)); D.objects['sun'].data.energy = 5
    if on:   # bright only behind the subject, dark behind the camera
        D.objects['sun'].data.energy = 0; lamps(0); sky((1, .42, .1), (.55, .12, .16), 1); t = D.worlds['w'].node_tree; N = t.nodes
        sep = [n for n in N if n.type == 'SEPXYZ'][0]; k = N.new('ShaderNodeMapRange'); k.inputs['From Min'].default_value = .55; k.inputs['From Max'].default_value = .9; k.inputs['To Max'].default_value = 1.6
        t.links.new(sep.outputs[1], k.inputs[0]); t.links.new(k.outputs[0], N['Background'].inputs[1])
    return S
def god_rays(on):
    S = scene(10 if on else 9); sun((.45, -.75, -.42), 14, (1, .8, .5), .6); sky((.5, .36, .26), (.1, .14, .22), .45); look(S.camera, (1.2, -8.2, 1.7), (.3, 3, 2.3)); S.view_layers[0].cycles.use_denoising = True
    m = D.materials['rock']
    for i, x in enumerate((-4.4, -3.1, -2.0, -.7, .5, 1.9, 3.2, 4.3)):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x-1.2, 4.2, 4.2)); o = bpy.context.object; o.scale = (.75, .3, 8.5); o.data.materials.append(m); o.visible_glossy = False
    if on: D.materials['fog'].node_tree.nodes['Volume Scatter'].inputs['Density'].default_value = .03
    return S
def lens(on, ratio=1, f=.22):
    S = scene(); bulbs(); sun((.8, -.5, -.3), .5, (1, .6, .4)); sky(*DUSK, .7); lamps(5); c = S.camera; look(c, (.7, -5.4, 1.25), (.05, .5, 1.15)); c.data.lens = 50
    c.data.dof.use_dof = on; c.data.dof.focus_distance = 5.6; c.data.dof.aperture_fstop = f; c.data.dof.aperture_ratio = ratio; return S
def shallow_depth_of_field(on): return lens(on)
def anamorphic_bokeh(on): return lens(True, 2.2 if on else 1, .11)
def clear_coat(on):
    S = scene(); look(S.camera, (2.6, -3.6, 1.5), (.25, .4, .8)); b = D.materials['paint'].node_tree.nodes['Principled BSDF']; t = D.materials['paint'].node_tree
    for l in list(b.inputs['Roughness'].links)+list(b.inputs['Base Color'].links): t.links.remove(l)
    b.inputs['Base Color'].default_value = (.5, .02, .02, 1); b.inputs['Roughness'].default_value = .55; b.inputs['Metallic'].default_value = .4
    b.inputs['Emission Strength'].links and t.links.remove(b.inputs['Emission Strength'].links[0]); b.inputs['Emission Strength'].default_value = 0
    if on: b.inputs['Coat Weight'].default_value = 1; b.inputs['Coat Roughness'].default_value = .02
    return S
def displacement(on):
    S = scene(); look(S.camera, (-1.2, -7.4, .75), (-2.2, 0, .55)); g = D.materials['sand']
    w = [o for o in S.objects if o.type == 'MESH' and o.data.materials[0].name == 'water'][0]; w.scale.y = 3.3
    if on:
        t = g.node_tree; bp = [n for n in t.nodes if n.type == 'BUMP'][0]; h = bp.inputs['Height'].links[0].from_socket; d = t.nodes.new('ShaderNodeDisplacement'); d.inputs['Scale'].default_value = .11; d.inputs['Midlevel'].default_value = 1
        t.links.new(h, d.inputs['Height']); t.links.new(d.outputs[0], [n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'][0].inputs['Displacement']); g.displacement_method = 'BOTH'
        o = [o for o in S.objects if o.type == 'MESH' and o.data.materials and o.data.materials[0] == g][0]; m = o.modifiers.new('s', 'SUBSURF'); m.subdivision_type = 'SIMPLE'; m.levels = m.render_levels = 3
    return S
def dutch_angle(on):
    S = scene(); look(S.camera, (2.2, -5.6, .7), (.1, .5, 1.1))
    if on: S.camera.rotation_euler.rotate_axis('Z', math.radians(-13))
    return S
# camera moves
def ease(t): return t*t*(3-2*t)
def dolly_zoom(S, c, t): d = 4.2+13*ease(t); look(c, (.3, .5-d, 1.35), (0, .5, 1.2)); c.data.lens = 24*d/4.2
def truck(S, c, t): x = -3+6*ease(t); c.location = (x, -5.2, 1.3); c.rotation_euler = (math.radians(89), 0, 0); c.data.lens = 30
def crane(S, c, t): look(c, (.8, -8.5+1.5*ease(t), .7+5.2*ease(t)), (.2, .6, .9)); c.data.lens = 34
def rack_focus(S, c, t):
    look(c, (-2.7, -6.2, .8), (-1.3, .2, .95)); c.data.lens = 52; d = c.data.dof; d.use_dof = True; d.aperture_fstop = .16; d.focus_distance = 1.75+(6.6-1.75)*ease(min(1, max(0, (t-.2)/.6)))
STILL = [golden_hour, blue_hour, practical_lights, silhouette, god_rays, shallow_depth_of_field, anamorphic_bokeh, clear_coat, displacement, dutch_angle]
MOVE = [dolly_zoom, truck, crane, rack_focus]
if __name__ == '__main__':
    want = None if PICK == 'all' else PICK.split(',')
    for f in STILL:
        if want is None or f.__name__ in want:
            for on in (0, 1): shot(f(bool(on)), f'{f.__name__}_{on}')
    for f in MOVE:
        if want is None or f.__name__ in want:
            S = scene()
            if f is rack_focus: orb((-2.55, -4.55, .72), .13, D.materials['light_w']); orb((-2.8, -4.5, .6), .11, D.materials['chrome'])
            fr = range(FRAMES) if len(args) < 5 else [0, FRAMES-1]
            for i in fr: f(S, S.camera, i/(FRAMES-1)); shot(S, f'{f.__name__}_f{i:03d}')
