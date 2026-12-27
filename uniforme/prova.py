"""Reimporta o GLB num Blender vazio e fotografa. blender -b --factory-startup --python prova.py -- nome pasta modo
modos: vistas (GLB puro), contorno (com a casca que o jogo desenha), rosto (expressoes e cabeca virada), controles (os 57), rosto_lados, malha, zoom, confere (so numeros)"""
import bpy, sys, os, pickle, json, struct, numpy as np
from mathutils import Vector, kdtree
from math import radians, sin, cos
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); import medidas
n, S, modo = sys.argv[sys.argv.index('--')+1:][:3]; K = medidas.K; D = medidas.TODOS[n]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f'{A}/saida/{n}/{n}.glb'); sc = bpy.context.scene; arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); ms = [o for o in bpy.data.objects if o.type == 'MESH' and o.find_armature()]
for o in list(bpy.data.objects):
    if o not in ms and o != arm: o.hide_render = True
sc.render.engine = 'BLENDER_EEVEE'; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.eevee.taa_render_samples = 16; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'
arm.animation_data_create(); trs = {t.name: t.strips[0].action for t in arm.animation_data.nla_tracks}
for t in list(arm.animation_data.nla_tracks)+[t for o in ms if o.data.shape_keys and o.data.shape_keys.animation_data for t in o.data.shape_keys.animation_data.nla_tracks]: t.mute = True
for o in ms:                                             # o importador deixa uma acao ligada no rosto, que passaria por cima dos controles
    if o.data.shape_keys and o.data.shape_keys.animation_data: o.data.shape_keys.animation_data.action = None
arm.animation_data.action = None
def zera():
    arm.animation_data.action = None
    for pb in arm.pose.bones: pb.matrix_basis.identity()
def foto(nome, ang, c, alt, W, H, sobe=0):
    a = radians(ang); b = radians(sobe); d = Vector((sin(a)*cos(b), -cos(a)*cos(b), sin(b))); cam.location = Vector(c)+d*6; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); cam.data.ortho_scale = alt*max(W/H, 1); sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.filepath = f'{S}/{n}_{nome}.png'; bpy.ops.render.render(write_still=True)
CASCA = []
def poe(kb, v):
    for q in [kb]+CASCA:
        for k in q[1:]: k.value = v.get(k.name, 0)
def contorno():
    m = pickle.load(open(f'{A}/_dados/{n}.pkl', 'rb')); kd = kdtree.KDTree(len(m['V'])); [kd.insert(Vector(v*K), i) for i, v in enumerate(m['V'])]; kd.balance(); t = bpy.data.materials.new('contorno'); t.use_nodes = True; nt = t.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); b = nt.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value = (.008, .007, .012, 1); nt.links.new(b.outputs[0], o.inputs[0]); t.use_backface_culling = True
    import bmesh
    for ob in list(ms):                                  # casca separada, sem as faces internas (olho, boca, forro), presa aos mesmos ossos e controles
        c = ob.copy(); c.data = ob.data.copy(); sc.collection.objects.link(c); c.data.materials.clear(); c.data.materials.append(t); vg = c.vertex_groups.new(name='_c'); ok = {v.index for v in c.data.vertices if m['C'][kd.find(c.matrix_world @ v.co)[1]] > 0}; vg.add(list(ok), 1, 'REPLACE'); bm = bmesh.new(); bm.from_mesh(c.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if not any(v.index in ok for v in f.verts)], context='FACES'); bm.to_mesh(c.data); bm.free()
        s = c.modifiers.new('w', 'WELD'); s.merge_threshold = 1e-5; s = c.modifiers.new('c', 'DISPLACE'); s.strength = 1.1*K; s.mid_level = 0; s.vertex_group = '_c'; c.data.flip_normals(); s.strength *= -1
        if c.data.shape_keys: CASCA.append(c.data.shape_keys.key_blocks)
def clipe(nome, f): zera(); ac = trs[nome]; arm.animation_data.action = ac; sc.frame_set(int(f))
alt = D['sola']*K; topo = (D['sola']-50)*K; meio = topo/2; cz = (D['sola']-D['rosto'][8][0]+18)*K
if modo in ('vistas', 'contorno', 'malha'):
    zera()
    if modo == 'contorno': contorno()
    if modo == 'malha':
        for ob in ms:
            x = ob.data.materials[0]; ob.data.materials.clear(); q = bpy.data.materials.new('q'); q.use_nodes = True; q.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (.62, .72, .85, 1) if ob.name == 'Uniforme' else (.85, .66, .55, 1) if ob.name == 'Rosto' else (.5, .5, .75, 1); q.use_backface_culling = True; ob.data.materials.append(q); t = bpy.data.materials.new('f'); t.use_nodes = True; nt = t.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); b = nt.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value = (.02, .02, .05, 1); nt.links.new(b.outputs[0], o.inputs[0]); ob.data.materials.append(t); r = ob.modifiers.new('r', 'WIREFRAME'); r.thickness = .0011; r.use_replace = False; r.material_offset = 1; r.use_even_offset = False
        l = bpy.data.objects.new('l', bpy.data.lights.new('l', 'SUN')); l.data.energy = 2.2; l.rotation_euler = (.9, 0, -.5); sc.collection.objects.link(l); w.node_tree.nodes['Background'].inputs[1].default_value = .55
    for nm, a in (('frente', 0), ('perfil', 90), ('costas', 180), ('tresquartos', 35), ('tresquartos_dir', -35)): foto(f'{modo}_{nm}', a, (0, 0, meio+.01), topo+.06, 620 if n != 'robusto' else 660, 1240)
elif modo == 'rosto':
    contorno(); ro = next(o for o in ms if o.data.shape_keys); kb = ro.data.shape_keys.key_blocks
    ex = dict(neutro={}, piscar=dict(eyeBlinkLeft=1, eyeBlinkRight=1), meio_piscar=dict(eyeBlinkLeft=.5, eyeBlinkRight=.5), sorriso=dict(mouthSmileLeft=1, mouthSmileRight=1), boca_aberta=dict(jawOpen=1), sorriso_aberto=dict(jawOpen=.8, mouthSmileLeft=1, mouthSmileRight=1, browInnerUp=.4), bravo=dict(browDownLeft=1, browDownRight=1, mouthFrownLeft=1, mouthFrownRight=1), triste=dict(browInnerUp=1, mouthFrownLeft=.9, mouthFrownRight=.9), surpresa=dict(browOuterUpLeft=1, browOuterUpRight=1, browInnerUp=.6, mouthFunnel=1))
    for nm, v in ex.items():
        zera()
        poe(kb, v)
        for q, a in (('f', 0), ('t', 40)): foto(f'rosto_{nm}_{q}', a, (0, 0, cz-.02), .30, 420, 420)
    poe(kb, {})
    for g, q in ((55, 'e'), (-55, 'd')):                  # cabeca virada: gola, oculos e cabelo
        zera(); from mathutils import Matrix
        for b, k in (('Neck', .4), ('Head', .6)): pb = arm.pose.bones[b]; B = pb.bone.matrix_local.to_3x3(); pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (B.inverted()@Matrix.Rotation(radians(g*k), 3, 'Z')@B).to_quaternion()
        foto(f'rosto_virar_{q}_f', 0, (0, 0, cz-.02), .42, 420, 420); foto(f'rosto_virar_{q}_t', 150, (0, 0, cz-.02), .42, 420, 420)
elif modo == 'controles':                                # os 57, um por um
    contorno(); kb = next(o for o in ms if o.data.shape_keys).data.shape_keys.key_blocks; zera()
    for k in list(kb)[1:]: poe(kb, {k.name: 1}); foto(f'ctl_{k.name}', 20, (0, 0, cz-.03), .25, 200, 200)
elif modo == 'zoom':
    contorno(); kb = next(o for o in ms if o.data.shape_keys).data.shape_keys.key_blocks
    for nm, v in (('fala', dict(jawOpen=1)), ('riso', dict(jawOpen=.8, mouthSmileLeft=1, mouthSmileRight=1)), ('pisca', dict(eyeBlinkLeft=1, eyeBlinkRight=1))):
        zera()
        poe(kb, v)
        foto(f'zoom_{nm}', 0, (0, 0, (D['sola']-D['boca'][1 if nm != 'pisca' else 1]-(0 if nm != 'pisca' else -26))*K), .16, 560, 420)
elif modo == 'rosto_lados':
    zera(); contorno()
    for a in (0, 45, 90, 180, -45): foto(f'cabeca_{a}', a, (0, .02, cz+.02), .46, 700, 700)
elif modo == 'confere':
    r = dict(nome=n); d = open(f'{A}/saida/{n}/{n}.glb', 'rb').read(); L = struct.unpack('<I', d[12:16])[0]; g = json.loads(d[20:20+L]); r['materiais'] = [x['name'] for x in g['materials']]; r['imagens'] = [list(i.size) for i in bpy.data.images if i.size[0]]; r['juntas'] = len(g['skins'][0]['joints']); r['MB'] = round(len(d)/1e6, 2); r['malhas'] = {}; r['tri'] = 0; pior = 0; soma = [9, 0]
    for ob in ms:
        t = sum(len(p.vertices)-2 for p in ob.data.polygons); r['malhas'][ob.name] = t; r['tri'] += t
        for v in ob.data.vertices: q = [x.weight for x in v.groups if x.weight > 0]; pior = max(pior, len(q)); soma = [min(soma[0], sum(q)), max(soma[1], sum(q))]
    r['influencias'] = pior; r['soma_pesos'] = [round(x, 4) for x in soma]; r['morphs'] = [k.name for o in ms if o.data.shape_keys for k in o.data.shape_keys.key_blocks[1:]]; r['clipes'] = sorted(trs); co = np.vstack([np.array([o.matrix_world @ v.co for v in o.data.vertices]) for o in ms]); r['altura'] = round(float(co[:, 2].max()), 3); r['chao'] = round(float(co[:, 2].min()), 4); N = g['nodes']; r['ossos'] = {N[j]['name']: [round(x, 4) for x in N[j].get('rotation', [0, 0, 0, 1])] for j in g['skins'][0]['joints']}; pai = {c: i for i, x in enumerate(N) for c in x.get('children', [])}; r['pais'] = {N[j]['name']: N[pai[j]]['name'] if j in pai else None for j in g['skins'][0]['joints']}
    # contato e atravessamento por clipe: chao, e profundidade da perna para fora da saia do casaco
    json.dump(r, open(f'{A}/_dados/{n}_confere.json', 'w'), indent=1); print('CONFERE', {k: v for k, v in r.items() if k not in ('ossos', 'pais')})
