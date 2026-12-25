"""Veste cada peca no tamer e fotografa. uso: blender -b --factory-startup --python leve/acessorios/ver.py -- tamer pasta_temp saida.png [filtro] [colunas de pecas]   (filtro: pedaco do nome, varios com virgula)"""
import sys, os, glob, json, struct
a_ = sys.argv[sys.argv.index('--')+1:]; RA = os.path.dirname(os.path.abspath(__file__)); Q, TMP, OUT = a_[:3]; FIL = (a_[3] if len(a_) > 3 else '').split(','); COL = int(a_[4]) if len(a_) > 4 else 4; os.makedirs(TMP, exist_ok=True); import shutil
for v in ('', '_chapeu'): shutil.copy(f'{RA}/../{Q}_leve{v}.vrm', f'{TMP}/c{v}.glb')
sys.argv = ['x', '--', f'{TMP}/c.glb', TMP, OUT]; src = open(f'{RA}/../../vtuber/poses.py', encoding='utf8').read().split('def dois(')[0]; exec(src); A0 = arm; ob0 = [o for o in bpy.data.objects if o.type == 'MESH']
pre, pos_ = src.split("bpy.ops.import_scene.gltf(filepath=A)")[0], src.split('import json, struct;')[1].split('su = bpy')[0]
antes = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{TMP}/c_chapeu.glb'); novos = [o for o in bpy.data.objects if o not in antes]; arm = next(o for o in novos if o.type == 'ARMATURE'); A1 = arm; ob1 = [o for o in novos if o.type == 'MESH']
exec('import json, struct;'+pos_.replace("o.name.startswith(('Corpo', 'Roupa', 'Cabelo'))", "o in ob1 and o.name.startswith(('Corpo', 'Roupa', 'Cabelo'))"))
N_ = int(os.environ.get('LADO', 300)); S.render.resolution_x = S.render.resolution_y = N_; S.eevee.taa_render_samples = 8; pos = {}
for r in (A0, A1):
    D = {b.name.lower(): b.name for b in r.data.bones}; B_ = {k: r.data.bones[D[k.lower()]] for k in ('head', 'chest', 'hips', 'leftLowerArm', 'rightLowerArm')}; r['o'] = 1; pos[r.name] = {k: r.matrix_world@b.head_local for k, b in B_.items()}
    for k, s in (('leftUpperArm', 1), ('rightUpperArm', -1)): b = r.pose.bones[D[k.lower()]]; m = b.bone.matrix_local.to_3x3(); q = Matrix.Rotation(math.radians(-s*58), 3, 'Y'); b.matrix_basis = (m.inverted()@q@m).to_4x4()
bpy.context.view_layer.update(); T_ = []
for f in sorted(glob.glob(f'{RA}/{Q}/*.glb')):
    n = os.path.basename(f)[:-4]
    if not any(x in n for x in FIL): continue
    b = open(f, 'rb').read(); ex = json.loads(b[20:20+struct.unpack('<I', b[12:16])[0]])['nodes'][0]['extras']; at = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); o = next(x for x in bpy.data.objects if x not in at and x.type == 'MESH' and any(m.type == 'ARMATURE' for m in x.modifiers)) if ex.get('molas') else next(x for x in bpy.data.objects if x not in at and x.type == 'MESH')
    for m in [m for m in o.modifiers if m.type == 'ARMATURE']: m.object.animation_data_clear(); m.object.data.pose_position = 'REST'; o.modifiers.remove(m)      # peca com ossos: aqui se ve o repouso
    if o.parent: mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = mw
    r = A1 if ex['cabelo'] == 'chapeu' else A0; D = {b.name.lower(): b.name for b in r.data.bones}; pb = r.pose.bones[D[ex['osso'].lower()]]
    o.matrix_world = r.matrix_world@pb.matrix@pb.bone.matrix_local.inverted()@r.matrix_world.inverted()@Matrix.Translation(pos[r.name][ex['osso']]); T_.append((n, ex, o, r))
    m = o.data.materials[0]; nt = m.node_tree; tx = next(q for q in nt.nodes if q.type == 'TEX_IMAGE'); em = nt.nodes.new('ShaderNodeEmission'); nt.links.new(tx.outputs[0], em.inputs[0]); nt.links.new(em.outputs[0], next(q for q in nt.nodes if q.type == 'OUTPUT_MATERIAL').inputs[0]); m.use_backface_culling = True; o.data.materials.append(lin); so = o.modifiers.new('l', 'SOLIDIFY'); so.thickness = .0018; so.offset = 1; so.use_flip_normals = True; so.material_offset = 1; so.use_rim = False
w.node_tree.nodes['Background'].inputs[0].default_value = (.82, .83, .86, 1); L_ = []
for n, ex, o, r in T_:
    for x in ob0+ob1+[t[2] for t in T_]: x.hide_render = True
    for x in (ob1 if r is A1 else ob0)+[o]: x.hide_render = False
    H = pos[r.name]['head'].z; tp = ex['tipo']; brc = 'LowerArm' in ex['osso']; z, es = (H+.17, .72) if tp == 'chapeu' else (H+.10, .50) if tp == 'mascara' else (H-.33, .46) if brc else (H-.42, .80) if 'hips' == ex['osso'] else (H*.57, H*1.28) if 'capa' in n else (H-.22, .95) if 'asas' in n else (H-.10, .62); l = []; vs = (0, 40, 90, 180) if tp != 'mascara' or '_lado' in n else (0, 40, 90, 150)
    if 'bracelete' in n: vs = (0, -40, -90, 180)
    for g in vs:
        cx = (-.40 if 'left' in ex['osso'] else .40) if brc else 0
        p.location = (cx, 0, z); p.rotation_euler = (math.radians(4), 0, math.radians(g)); c.data.ortho_scale = es; S.render.filepath = f'{TMP}/i.png'; bpy.ops.render.render(write_still=True); q = bpy.data.images.load(f'{TMP}/i.png', check_existing=False); v = np.empty(N_*N_*4, 'f4'); q.pixels.foreach_get(v); l.append(v.reshape(N_, N_, 4)); bpy.data.images.remove(q)
    L_.append(np.hstack(l))
while len(L_) % (COL//4 or 1): L_.append(np.ones_like(L_[0]))
k = max(1, COL//4); v = np.vstack([np.hstack(L_[i:i+k]) for i in range(0, len(L_), k)][::-1]); o = bpy.data.images.new('o', v.shape[1], v.shape[0]); o.pixels.foreach_set(v.ravel()); o.filepath_raw = OUT; o.file_format = 'PNG'; o.save(); print('Q', [t[0] for t in T_])
