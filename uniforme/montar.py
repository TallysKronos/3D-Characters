"""Blender: blender -b --factory-startup --python montar.py -- nome   (rode gerar.py antes)
Monta malhas, armadura, pesos, morphs, materiais e os clipes do jogo; salva saida/nome/nome.blend e exporta saida/nome/nome.glb."""
import bpy, sys, os, pickle, json, struct, numpy as np
from mathutils import Vector, Matrix, Quaternion
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); import medidas
n = sys.argv[sys.argv.index('--')+1]; K = medidas.K; m = pickle.load(open(f'{A}/_dados/{n}.pkl', 'rb')); ref = pickle.load(open(f'{A}/_dados/masculino.pkl', 'rb'))['J']; S = f'{A}/saida/{n}'
bpy.ops.wm.read_factory_settings(use_empty=True); C = bpy.context; col = C.scene.collection; C.scene.render.fps = 30
bpy.ops.wm.save_as_mainfile(filepath=f'{S}/{n}.blend')
# ---- armadura: a direcao de cada osso vem do masculino, entao a orientacao e igual nas tres e um clipe serve em todas
J = m['J']; ordem = []; falta = dict(J)
while falta:
    for b, (p, _) in list(falta.items()):
        if p is None or p in ordem: ordem.append(b); del falta[b]
FIL = dict(Hips='Spine', Spine='Chest', Chest='Neck', Neck='Head'); FIX = dict(Root=(0, 0, 1), Head=(0, 0, 1), Bag=(0, 0, -1), Goggles=(0, -1, 0), ZipperPull=(0, 0, -1), LeftEye=(0, -1, 0), RightEye=(0, -1, 0), HairTop=(0, 0, 1), HairFringe=(0, -.5, -1))
def direcao(b):
    if b in FIX: return np.array(FIX[b], float)
    l = 'Left' if b.startswith('Left') else 'Right'; c = b[len(l):] if b.startswith(l) else b; f = None
    if b in FIL: f = FIL[b]
    elif c.endswith('Toes'): return ref[b][1]-ref[l+'Foot'][1]
    elif c in ('Shoulder', 'UpperArm', 'LowerArm', 'UpperLeg', 'LowerLeg', 'Foot'): f = l+dict(Shoulder='UpperArm', UpperArm='LowerArm', LowerArm='Hand', UpperLeg='LowerLeg', LowerLeg='Foot', Foot='Toes')[c]
    elif c == 'Hand': f = l+'MiddleProximal'
    elif c.endswith('Proximal'): f = l+c.replace('Proximal', 'Intermediate')
    elif c.endswith('Intermediate'): f = l+c.replace('Intermediate', 'Distal')
    elif c.endswith('Distal'): return ref[b][1]-ref[l+c.replace('Distal', 'Intermediate')][1]
    elif b+'2' in ref: f = b+'2'
    elif b[-1] == '1': f = b[:-1]+'2'
    elif b[-1] == '2': p = ref[b][0]; return ref[b][1]-ref[p][1]
    return ref[f][1]-ref[b][1]
ad = bpy.data.armatures.new('Esqueleto'); arm = bpy.data.objects.new('Esqueleto', ad); col.objects.link(arm); C.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
for b in ordem:
    p, h = J[b]; d = direcao(b); d = d/np.linalg.norm(d); e = ad.edit_bones.new(b); filhos = [np.linalg.norm(J[q][1]-h) for q in J if J[q][0] == b]; L = max(min(filhos+[60]), 7) if not b.endswith('Distal') else 9
    e.head = Vector(h*K); e.tail = Vector((h+d*L)*K); e.align_roll(Vector((0, -1, 0)) if abs(d[1]) < .8 else Vector((0, 0, 1))); e.parent = ad.edit_bones[p] if p else None
bpy.ops.object.mode_set(mode='OBJECT'); ad.display_type = 'STICK'; arm.show_in_front = True
# ---- materiais sem luz: a cor pintada e a cor final (KHR_materials_unlit no GLB)
mats = []
for q in ('cabeca', 'uniforme'):
    im = bpy.data.images.load(f'{S}/{n}_{q}.png'); im.name = f'{n}_{q}'; im.filepath = f'//{n}_{q}.png'; im.pack(); mt = bpy.data.materials.new(f'{n}_{q}'); mt.use_nodes = True; nt = mt.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; b = nt.nodes.new('ShaderNodeBackground'); nt.links.new(t.outputs[0], b.inputs[0]); nt.links.new(b.outputs[0], o.inputs[0]); mt.use_backface_culling = True; mats.append(mt)
tinta = bpy.data.materials.new('contorno'); tinta.use_nodes = True; nt = tinta.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); b = nt.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value = (.008, .007, .012, 1); nt.links.new(b.outputs[0], o.inputs[0]); tinta.use_backface_culling = True
# ---- malhas: rosto (com morphs), cabelo e uniforme
cab = {'cabelo', 'escuro', 'cacho', 'lisa', 'trevo'}; tp = [m['tipos'][i] for i in m['TP']]; grupo = np.array(['Uniforme' if t else 'Cabelo' if q in cab else 'Rosto' for q, t in zip(tp, m['TM'])]); obs = []
for g in ('Rosto', 'Cabelo', 'Uniforme'):
    k = np.nonzero(grupo == g)[0]; T = m['T'][k]; us = np.unique(T); inv = {v: i for i, v in enumerate(us)}; me = bpy.data.meshes.new(g); me.from_pydata([tuple(v*K) for v in m['V'][us]], [], [[inv[i] for i in t] for t in T]); uv = me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv', m['TU'][k].reshape(-1)); me.polygons.foreach_set('use_smooth', [True]*len(T)); ob = bpy.data.objects.new(g, me); col.objects.link(ob); me.materials.append(mats[1 if g == 'Uniforme' else 0])
    for i, v in enumerate(us):
        for b, w in m['W'][v].items(): (ob.vertex_groups.get(b) or ob.vertex_groups.new(name=b)).add([i], w, 'REPLACE')
    vc = ob.vertex_groups.new(name='_contorno'); [vc.add([i], float(m['C'][v]), 'REPLACE') for i, v in enumerate(us) if m['C'][v] > 0]
    if g == 'Rosto':
        ob.shape_key_add(name='Basis')
        for nm in sorted(m['morfs']):
            sk = ob.shape_key_add(name=nm, from_mix=False); sk.value = 0
            for v, d in m['morfs'][nm].items(): 
                if v in inv: sk.data[inv[v]].co += Vector(d*K)
    ob.parent = arm; mo = ob.modifiers.new('Esqueleto', 'ARMATURE'); mo.object = arm; obs.append(ob)
# ---- os clipes do jogo, ja calculados por animar.py, no esqueleto do .blend
cl = np.load(f'{A}/_dados/{n}_clipes.npz'); od = [str(x) for x in cl['ordem']]; ic = {b: i for i, b in enumerate(od)}; EXT = {}; ks = obs[0].data.shape_keys; arm.animation_data_create(); ks.animation_data_create(); rest = {b.name: np.array(b.matrix_local) for b in ad.bones}
def curvas(ac, dono, cam, V, F0):
    for i in range(V.shape[1]):
        v = V[:, i]; fc = ac.fcurve_ensure_for_datablock(dono, cam, index=i) if cam.startswith('pose') else ac.fcurve_ensure_for_datablock(dono, cam); k = [0] if np.ptp(v) < 1e-6 else range(len(v)); fc.keyframe_points.add(len(k)); fc.keyframe_points.foreach_set('co', np.stack([np.array(k, float)+F0, v[list(k)]], 1).ravel()); fc.keyframe_points.foreach_set('interpolation', [1]*len(k)); fc.update()
for nome in [k[2:] for k in cl.files if k.startswith('r_')]:
    R, P, W = cl['r_'+nome].astype(float), cl['p_'+nome].astype(float), cl['m_'+nome]; F = len(R); EXT[nome] = json.loads(str(cl['e_'+nome])); ac = bpy.data.actions.new(nome); arm.animation_data.action = ac; X = {b: R[:, ic[b]]@rest[b][:3, :3] for b in od}
    for b in od:
        p = J[b][0]; base = np.broadcast_to(rest[b][:3, :3], (F, 3, 3)) if p is None else X[p]@(rest[p][:3, :3].T@rest[b][:3, :3]); L = np.swapaxes(base, 1, 2)@X[b]; q = [Matrix(l).to_quaternion() for l in L]
        for i in range(1, F): q[i].make_compatible(q[i-1])
        curvas(ac, arm, f'pose.bones["{b}"].rotation_quaternion', np.array([list(x) for x in q]), 0)
        if b == 'Hips': curvas(ac, arm, 'pose.bones["Hips"].location', (P[:, ic[b]]-rest[b][:3, 3])@rest[b][:3, :3], 0)
    am = bpy.data.actions.new(nome+'_rosto'); ks.animation_data.action = am
    for i, nm in enumerate(cl['nomes']): curvas(am, ks, f'key_blocks["{nm}"].value', W[:, i:i+1], 0)
    for dono, a_ in ((arm, ac), (ks, am)): dono.animation_data.action = None; tr = dono.animation_data.nla_tracks.new(); tr.name = nome; st = tr.strips.new(nome, 0, a_); st.frame_end = F-1; tr.mute = True
ks.animation_data.action = None
arm.animation_data.action = None
for tr in arm.animation_data.nla_tracks: tr.mute = True
for pb in arm.pose.bones: pb.matrix_basis = Matrix()
arm['escala'] = f'{K} m por pixel da prancha (provisoria)'; arm['frente'] = '-Y no Blender, +Z no glTF'
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in obs+[arm]]
for tr in list(arm.animation_data.nla_tracks)+list(ks.animation_data.nla_tracks): tr.mute = False
bpy.ops.export_scene.gltf(filepath=f'{S}/{n}.glb', export_format='GLB', use_selection=True, export_apply=False, export_animations=True, export_animation_mode='NLA_TRACKS', export_morph=True, export_morph_normal=False, export_skins=True, export_influence_nb=4, export_all_influences=False, export_image_format='AUTO', export_yup=True, export_try_sparse_sk=True, export_force_sampling=True, export_def_bones=False, export_rest_position_armature=True)
for tr in list(arm.animation_data.nla_tracks)+list(ks.animation_data.nla_tracks): tr.mute = True
for k in ks.key_blocks[1:]: k.value = 0
d = open(f'{S}/{n}.glb', 'rb').read(); L = struct.unpack('<I', d[12:16])[0]; g = json.loads(d[20:20+L])                                   # dados de cada clipe (repete, velocidade, segura...) no 'extras', como nos tamers atuais
r = bytearray(d[28+L:])
for a in g['animations']:
    a['extras'] = EXT[a['name']]; T = cl['t_'+a['name']]
    if abs(T-np.arange(len(T))/30).max() > 1e-4:           # passo da montaria: a duracao dela nao cai em quadros inteiros
        while len(r) % 4: r.append(0)
        g['bufferViews'].append(dict(buffer=0, byteOffset=len(r), byteLength=4*len(T))); r += T.astype('<f4').tobytes(); g['accessors'].append(dict(bufferView=len(g['bufferViews'])-1, componentType=5126, count=len(T), type='SCALAR', min=[float(T[0])], max=[float(T[-1])]))
        for q in a['samplers']:
            if g['accessors'][q['input']]['count'] == len(T): q['input'] = len(g['accessors'])-1
g['buffers'][0]['byteLength'] = len(r); r = struct.pack('<II', len(r), 0x004E4942)+bytes(r)
j = json.dumps(g, separators=(',', ':'), ensure_ascii=False).encode(); j += b' '*(-len(j) % 4); open(f'{S}/{n}.glb', 'wb').write(struct.pack('<III', 0x46546C67, 2, 20+len(j)+len(r))+struct.pack('<II', len(j), 0x4E4F534A)+j+r)
# ---- contorno so de previa no .blend: casca invertida, que o jogo desenha por conta propria
for ob in obs:
    ob.data.materials.append(tinta); s = ob.modifiers.new('Contorno (previa)', 'SOLIDIFY'); s.thickness = 1.1*K; s.offset = 1; s.use_flip_normals = True; s.use_rim = False; s.material_offset = 1; s.vertex_group = '_contorno'; s.thickness_vertex_group = 0
C.scene.view_settings.view_transform = 'Standard'; bpy.ops.wm.save_as_mainfile(filepath=f'{S}/{n}.blend', compress=True)
# ---- confere o GLB escrito
d = open(f'{S}/{n}.glb', 'rb').read(); L = struct.unpack('<I', d[12:16])[0]; g = json.loads(d[20:20+L]); print('GLB', n, 'unlit' if all('KHR_materials_unlit' in x.get('extensions', {}) for x in g['materials']) else 'SEM UNLIT', [x['name'] for x in g['materials']], 'tri', sum(g['accessors'][p['indices']]['count']//3 for q in g['meshes'] for p in q['primitives']), 'juntas', len(g['skins'][0]['joints']), 'clipes', [a['name'] for a in g.get('animations', [])], round(len(d)/1e6, 2), 'MB')
