# Cabeca anime parametrica. Uso: blender --background --python cabeca_anime.py -- <pasta_saida> [anime|malha]
# Convencao: rosto olha para -Y; "f" = para frente (= -y); linha dos olhos em z ~ 0.
import bpy, sys, os, math
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ARGS = sys.argv[sys.argv.index("--") + 1:]; OUT = ARGS[0]; MODO = ARGS[1] if len(ARGS) > 1 else "tudo"
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene

# ---------- 1. aneis de controle: frente (f,z) | lado (f,z,largura) | nuca (f,z)
R = np.array([
    # Ff    Fz     Sf    Sz     W     Bf    Bz
    [-0.10, 1.36, -0.10, 1.36, 0.00, -0.10, 1.36],
    [ 0.20, 1.31, -0.10, 1.32, 0.32, -0.42, 1.31],
    [ 0.50, 1.15, -0.10, 1.16, 0.60, -0.76, 1.13],
    [ 0.73, 0.88, -0.11, 0.89, 0.80, -1.01, 0.84],
    [ 0.86, 0.55, -0.12, 0.57, 0.90, -1.13, 0.48],
    [ 0.885, 0.25, -0.12, 0.27, 0.915, -1.12, 0.12],
    [ 0.845, 0.02, -0.11, 0.05, 0.89, -1.03, -0.18],
    [ 0.865,-0.18, -0.09,-0.12, 0.85, -0.90, -0.40],
    [ 0.875,-0.38, -0.07,-0.27, 0.80, -0.78, -0.56],
    [ 0.850,-0.58, -0.05,-0.40, 0.745, -0.69, -0.68],
    [ 0.825,-0.76, -0.03,-0.50, 0.69, -0.63, -0.77],
    [ 0.800,-0.92, -0.02,-0.57, 0.64, -0.60, -0.85],
    [ 0.735,-1.02, -0.03,-0.63, 0.585, -0.58, -0.92],
    [ 0.56, -1.03, -0.06,-0.70, 0.49, -0.565,-0.99],
    [ 0.34, -0.99, -0.12,-0.82, 0.385, -0.555,-1.07],
    [ 0.19, -1.05, -0.17,-1.00, 0.335, -0.55, -1.18],
    [ 0.13, -1.25, -0.20,-1.25, 0.325, -0.56, -1.36],
    [ 0.11, -1.38, -0.22,-1.39, 0.335, -0.58, -1.45],
    [ 0.10, -1.54, -0.24,-1.54, 0.37, -0.62, -1.54],
])

def spline(P, n):
    k = len(P); out = []
    ext = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]])
    for s in np.linspace(0, k-1, n):
        i = min(int(s), k-2); t = s-i
        a, b, c, d = ext[i:i+4]
        out.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-3*c+d-a)*t**3))
    return np.array(out)

NR, NS = 91, 96
_m = R[1].copy(); _m[[0, 5]] = R[1][[5, 0]]; _m[4] *= -1      # anel espelhado: topo liso
_n = 5*(NR-1)+1; rows = spline(np.vstack([_m, R]), _n + _n//(len(R)-1))
_z = np.linspace(1, len(R), NR); _s = np.linspace(0, len(R), len(rows))
rows = np.array([[np.interp(q, _s, rows[:, k]) for k in range(7)] for q in _z])
spw = lambda v, p: np.sign(v)*np.abs(v)**p
g = lambda x, z, x0, z0, sx, sz: math.exp(-((x-x0)/sx)**2-((z-z0)/sz)**2)

def detail(x, z):
    ax = abs(x); d = 0
    d += .082*g(x, z, 0, -.395, .072, .085) + .042*g(x, z, 0, -.27, .055, .16)   # nariz
    d -= .055*g(ax, z, .37, -.06, .20, .13)                                      # orbitas
    d += .020*g(ax, z, .36, .17, .25, .07)                                       # arcada
    d += .022*g(x, z, 0, -.615, .13, .030) + .020*g(x, z, 0, -.70, .10, .032)    # labios
    d -= .016*g(x, z, 0, -.80, .14, .045)                                        # sulco
    d += .030*g(x, z, 0, -.94, .13, .07)                                         # queixo
    d += .022*g(ax, z, .42, -.36, .20, .15)                                      # bochecha
    return d

verts, faces = [(0, .10, 1.36)], []
for ri in range(1, NR):
    Ff, Fz, Sf, Sz, W, Bf, Bz = rows[ri]
    face = min(1, max(0, (0.9-Fz)/.8)) if Fz > -1.0 else max(0, 1-(-1.0-Fz)/.05)
    for j in range(NS):
        a = 2*math.pi*j/NS; s, c = math.sin(a), math.cos(a)
        x = W*spw(s, .93)
        if c >= 0:
            f = Sf+(Ff-Sf)*spw(c, .86); w = abs(s)**1.45
            z = Fz+(Sz-Fz)*w
            if ri < NR*.75: f += detail(x, z)*min(1, c*3)
        else:
            f = Sf+(Bf-Sf)*spw(-c, .95); z = Bz+(Sz-Bz)*abs(s)**1.6
        verts.append((x, -f, z))
vid = lambda r, j: 1+(r-1)*NS+j % NS
for j in range(NS): faces.append((0, vid(1, j), vid(1, j+1)))
for r in range(1, NR-1):
    for j in range(NS): faces.append((vid(r, j), vid(r+1, j), vid(r+1, j+1), vid(r, j+1)))
faces.append(tuple(vid(NR-1, j) for j in range(NS)))

def mkobj(name, v, f, mats):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, p)) for p in v], [], f)
    me.validate(); ob = bpy.data.objects.new(name, me); S.collection.objects.link(ob)
    for m in mats: me.materials.append(m)
    bpy.context.view_layer.objects.active = ob; ob.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
    ob.select_set(False)
    for p in me.polygons: p.use_smooth = True
    return ob

# ---------- 2. materiais
def lin(h):
    c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in c)+(1,)
def flat(name, h, cull=False):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree; n.nodes.clear()
    e = n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = lin(h)
    o = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0], o.inputs[0])
    m.use_backface_culling = cull; m.use_backface_culling_shadow = cull; m.diffuse_color = lin(h); return m
def toon(name, light, dark):
    m = flat(name, light); n = m.node_tree; e = next(x for x in n.nodes if x.type == 'EMISSION')
    d = n.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (1, 1, 1, 1)
    s = n.nodes.new('ShaderNodeShaderToRGB'); r = n.nodes.new('ShaderNodeValToRGB')
    r.color_ramp.interpolation = 'CONSTANT'
    r.color_ramp.elements[0].color = lin(dark)
    r.color_ramp.elements[1].position = .22; r.color_ramp.elements[1].color = lin(light)
    n.links.new(d.outputs[0], s.inputs[0]); n.links.new(s.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], e.inputs[0])
    return m
SKIN = toon('Pele', 'FDE6D8', 'EFAE9C'); LINE = flat('Contorno', '4A2526', True)
M = {k: flat(k, h) for k, h in dict(Esclera='FFFBF8', SombraOlho='DCCBD3', Iris='2F7F86', IrisClara='74C9BF',
     Pupila='14272F', Brilho='FFFFFF', Cilio='2B1A20', Sobrancelha='4A2E34', Boca='8E4A48', Nariz='DE9484').items()}

head = mkobj('Cabeca', verts, faces, [SKIN, LINE])

# ---------- 3. orelhas (concha em grade polar)
def ear(side):
    v, f = [], []; nr, ns = 12, 40
    def pt(r, a, back):
        u, w = math.cos(a), math.sin(a)                      # u = tras, w = cima
        L = .165*(1+.22*w)*r*u; H = .27*r*w
        rim = math.exp(-((r-.84)/.13)**2)
        o = .035+.035*rim-.045*math.exp(-(r/.5)**2)
        o = (-.03 if back else o) if r < 1 else .012
        if not back and r < .8: o += .035*math.exp(-(((L-.0)/.035)**2+((H+.01)/.11)**2))
        fpos = -.17-L-.06*H; out = .845+.45*(L+.12)+o+.05*H
        return (side*out, -fpos, -.13+H)
    for back in (0, 1):
        b = len(v); v.append(pt(0, 0, back))
        for i in range(1, nr+1):
            for j in range(ns): v.append(pt(i/nr, 2*math.pi*j/ns, back))
        q = lambda i, j: b+1+(i-1)*ns+j % ns
        for j in range(ns): f.append((b, q(1, j), q(1, j+1)))
        for i in range(1, nr):
            for j in range(ns): f.append((q(i, j), q(i+1, j), q(i+1, j+1), q(i, j+1)))
    ob = mkobj('Orelha_'+('E' if side > 0 else 'D'), v, f, [SKIN, LINE])
    import bmesh
    bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(ob.data); bm.free()
    return ob
ears = [ear(1), ear(-1)]
for ob in [head]+ears:
    m = ob.modifiers.new('Contorno', 'SOLIDIFY'); m.thickness = .011; m.offset = 1
    m.use_flip_normals = True; m.material_offset = 1; m.use_rim = False

# ---------- 4. olhos/boca: tiras 2D projetadas na superficie do rosto
bvh = BVHTree.FromPolygons([Vector(p) for p in verts], faces)
def surf(x, z):
    h = bvh.ray_cast(Vector((x, -3, z)), Vector((0, 1, 0)))[0]
    return h.y if h else -.5
decals = []
def strip(name, mat, xs, top, bot, lift, nv=8):
    for sd in (1, -1):
        v, f = [], []
        for x in xs:
            t, b = top(x), bot(x); t = max(t, b)
            for k in range(nv+1):
                z = b+(t-b)*k/nv; v.append((sd*x, surf(sd*x, z)-lift, z))
        for i in range(len(xs)-1):
            for k in range(nv):
                q = i*(nv+1)+k; f.append((q, q+nv+1, q+nv+2, q+1))
        ob = mkobj(name+('_E' if sd > 0 else '_D'), v, f, [mat]); ob.visible_shadow = False; decals.append(ob)
X0, X1 = .165, .575
def crv(pts):
    c = spline(np.array(pts, float), 120); return lambda x: float(np.interp(x, c[:, 0], c[:, 1]))
up = crv([(.165,-.115),(.22,-.005),(.32,.062),(.43,.070),(.52,.030),(.575,-.030)])
lo = crv([(.165,-.115),(.23,-.165),(.33,-.195),(.44,-.190),(.53,-.130),(.575,-.030)])
L = lambda a, b, n=40: list(np.linspace(a, b, n))
strip('Esclera', M['Esclera'], L(X0, X1), up, lo, .004)
strip('SombraOlho', M['SombraOlho'], L(X0, X1), up, lambda x: max(lo(x), up(x)-.045), .006, 3)
CX, CZ = .365, -.058
def ell(name, mat, cx, cz, rx, rz, lift, clip=True, cut=None):
    h = lambda x: rz*math.sqrt(max(0, 1-((x-cx)/rx)**2))
    T = (lambda x: min(cz+h(x), up(x))) if clip else (lambda x: cz+h(x))
    B = (lambda x: max(cz-h(x), lo(x))) if clip else (lambda x: cz-h(x))
    if cut is not None: T0 = T; T = lambda x: min(T0(x), cut)
    xs = [cx-rx*math.cos(t) for t in np.linspace(0, math.pi, 36)]
    strip(name, mat, xs, T, B, lift)
ell('IrisBorda', M['Pupila'], CX, CZ, .112, .142, .008)
ell('Iris', M['Iris'], CX, CZ, .098, .128, .010)
ell('IrisClara', M['IrisClara'], CX, CZ-.055, .074, .066, .012)
ell('Pupila', M['Pupila'], CX, CZ+.004, .042, .060, .014)
ell('Brilho', M['Brilho'], CX-.045, CZ+.060, .026, .032, .017, False)
ell('Brilho2', M['Brilho'], CX+.045, CZ-.070, .013, .016, .017, False)
lt = lambda x: (.012+.036*min(1, max(0, (x-.165)/.25)))*min(1, max(0, (.578-x)/.05))
strip('CilioSup', M['Cilio'], L(.165, .575), lambda x: up(min(max(x, X0), X1))+lt(x), lambda x: up(x)-.006, .019, 4)
wing = lambda x: (x-.49)/.15
strip('CilioPonta', M['Cilio'], L(.49, .64, 24), lambda x: .098-.050*wing(x)+.012*math.sin(math.pi*wing(x))*-1, lambda x: .040-.030*math.sin(math.pi*wing(x))+.004*wing(x), .020, 3)
strip('CilioInf', M['Cilio'], L(.36, .565), lambda x: lo(x)+.003, lambda x: lo(x)-.011*math.sin(math.pi*(x-.36)/.205), .018, 2)
strip('Palpebra', M['Nariz'], L(.25, .53), lambda x: up(x)+.088, lambda x: up(x)+.088-.009*math.sin(math.pi*(x-.25)/.28), .005, 2)
brow = crv([(.15,.225),(.28,.275),(.42,.305),(.54,.285),(.64,.225)])
strip('Sobrancelha', M['Sobrancelha'], L(.15, .64), lambda x: brow(x)+.021*(1-((x-.15)/.49)**2.2), lambda x: brow(x)-.019*(1-((x-.15)/.49)**2.2), .007, 3)
strip('Boca', M['Boca'], L(0, .125, 24), lambda x: -.658+.010*(x/.125)**2+.0065*(1-(x/.125)**3), lambda x: -.658+.010*(x/.125)**2-.0055*(1-(x/.125)**3), .006, 2)
strip('LabioInf', M['Nariz'], L(0, .05, 12), lambda x: -.735+.004*(1-(x/.05)**2), lambda x: -.735-.004*(1-(x/.05)**2), .005, 2)
strip('Narina', M['Nariz'], L(.012, .046, 10), lambda x: -.462+.006, lambda x: -.462-.004*math.sin(math.pi*(x-.012)/.034), .004, 2)

# ---------- 5. cena
piv = bpy.data.objects.new('Pivo', None); S.collection.objects.link(piv); piv.location = (0, .1, -.13)
cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); S.collection.objects.link(cam)
cam.data.type = 'ORTHO'; cam.data.ortho_scale = 3.45; cam.parent = piv; cam.location = (0, -8, 0); cam.rotation_euler = (math.pi/2, 0, 0)
sun = bpy.data.objects.new('Sol', bpy.data.lights.new('Sol', 'SUN')); S.collection.objects.link(sun)
sun.data.energy = 3.2; sun.data.angle = 0; sun.rotation_euler = (math.radians(48), 0, math.radians(-14))
S.camera = cam
W = bpy.data.worlds.new('Mundo'); S.world = W; W.use_nodes = True
bg = next(n for n in W.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0, 0, 0, 1)
S.render.engine = 'BLENDER_EEVEE'; S.eevee.taa_render_samples = 24; S.view_settings.view_transform = 'Standard'
S.render.film_transparent = True; S.render.image_settings.file_format = 'PNG'
S.render.resolution_x = S.render.resolution_y = 640

def shot(name, yaw, pitch=0):
    piv.rotation_euler = (math.radians(-pitch), 0, math.radians(yaw)); sun.rotation_euler = (math.radians(48), 0, math.radians(yaw-14))
    S.render.filepath = os.path.join(OUT, '_'+MODO+name+'.png'); bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(S.render.filepath); a = np.array(im.pixels[:]).reshape(im.size[1], im.size[0], 4)
    bpy.data.images.remove(im); os.remove(S.render.filepath)
    al = a[..., 3:4]; a[..., :3] = a[..., :3]*al+(1-al)*np.array([.965, .96, .955]); a[..., 3] = 1; return a
def sheet(rows, name):
    a = np.concatenate([np.concatenate(r, 1) for r in rows[::-1]], 0).astype(np.float32)
    im = bpy.data.images.new(name, a.shape[1], a.shape[0]); im.pixels.foreach_set(a.ravel())
    im.filepath_raw = os.path.join(OUT, name+'.png'); im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im)
V = [('f', 0, 0), ('q', 35, 0), ('t', 60, 0), ('p', 90, 0), ('b', 145, 0), ('c', 180, 0), ('lo', 30, -28), ('hi', 30, 28)]
if MODO != 'malha':
    s = [shot(*v) for v in V]; sheet([s[:4], s[4:]], 'folha_anime')

# argila + malha
if MODO != 'anime':
    clay = bpy.data.materials.new('Argila'); clay.use_nodes = True
    b = next(n for n in clay.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (.42, .38, .36, 1); b.inputs['Roughness'].default_value = .6
    bg.inputs[0].default_value = (.25, .26, .3, 1)
    objs = [head]+ears
    for o in objs: o.modifiers['Contorno'].show_render = False; o.data.materials[0] = clay
    for o in decals: o.hide_render = True
    c1 = [shot('k', y) for y in (0, 35, 60, 90)]
    wires = []
    wm = flat('Fio', '241C2C')
    for o in objs:
        d = o.copy(); d.data = o.data.copy(); d.modifiers.clear(); d.data.materials.clear(); d.data.materials.append(wm)
        S.collection.objects.link(d); m = d.modifiers.new('w', 'WIREFRAME'); m.thickness = .005; wires.append(d)
    c2 = [shot('w', y) for y in (0, 35, 60, 90)]
    sheet([c1, c2], 'folha_malha')
    for d in wires: bpy.data.objects.remove(d)
    for o in objs: o.modifiers['Contorno'].show_render = True; o.data.materials[0] = SKIN
    for o in decals: o.hide_render = False
if MODO != 'malha':
    bg.inputs[0].default_value = (0, 0, 0, 1); piv.rotation_euler = (0, 0, math.radians(25))
    sun.rotation_euler = (math.radians(48), 0, math.radians(11))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'cabeca_anime.blend'))
print('FACES', len(head.data.polygons), 'OK')
