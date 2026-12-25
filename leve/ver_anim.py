"""Tira de quadros de um clipe. uso: blender -b --factory-startup --python leve/ver_anim.py -- modelo_animado.glb pasta_temp saida.png giro clipe:t,t,t [clipe:t,t...]"""
import sys, os
a_ = sys.argv[sys.argv.index('--')+1:]; sys.argv = ['x', '--']+a_[:3]; exec(open(os.path.join(os.path.dirname(__file__), '../vtuber/poses.py'), encoding='utf8').read().split('def dois(')[0])
N_ = int(os.environ.get('LADO', 420)); FI = S.render.fps/S.render.fps_base; S.render.resolution_x = S.render.resolution_y = N_; S.eevee.taa_render_samples = 8; ids = [d for d in list(bpy.data.objects)+list(bpy.data.shape_keys) if d.animation_data]; L_ = []
import json, struct; from mathutils import Vector
b_ = open(a_[0], 'rb').read(); EX = {a['name']: a.get('extras', {}) for a in json.loads(b_[20:20+struct.unpack('<I', b_[12:16])[0]])['animations']}; VAI = float(os.environ.get('VAI', 0)); BASE_ = arm.matrix_world.copy()      # VAI=largura em metros: mostra o avanco do rolar
def placa(n, cor, tam, loc):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = tam; o.location = BASE_@Vector(loc); o.rotation_euler = BASE_.to_euler(); m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = cor; s = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0], s.inputs[0]); o.data.materials.append(m); return o
PA_ = next((e['parede'] for e in EX.values() if 'parede' in e), 0); MURO = [placa('muro', (.30, .27, .25, 1), (1.3, .05, 2.6), (0, PA_+.026, 1.25))]+[placa('faixa', (.20, .18, .17, 1), (1.3, .05, .012), (0, PA_+.0245, 0)) for _ in range(12)] if PA_ else []
bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, -.002)); ch = bpy.context.object; m = bpy.data.materials.new('chao'); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); e = n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (.22, .23, .27, 1); o = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0], o.inputs[0]); ch.data.materials.append(m)
def poe_mon(arq, ex, clipe='espera'):                   # MON=arquivo.glb: soulmonster com o topo da cabeca no 'ponto' do carinho, de frente para o tamer
    velhos = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=arq); nv = [o for o in bpy.data.objects if o not in velhos]
    for o in nv:
        for a in ([o.animation_data] if o.animation_data else []):
            a.action = None
            for t in a.nla_tracks: t.mute = t.name.split('.')[0] != clipe
    S.frame_set(0); dg = bpy.context.evaluated_depsgraph_get(); pt = np.array([tuple(e.matrix_world@v.co) for o in nv if o.type == 'MESH' and any(k.type == 'ARMATURE' for k in o.modifiers) for e in [o.evaluated_get(dg)] for v in e.data.vertices]); topo = pt[pt[:, 2] > pt[:, 2].max()-.03].mean(0); r = bpy.data.objects.new('mon', None); bpy.context.collection.objects.link(r)
    for o in nv:
        if o.parent is None: o.parent = r
    x, y, z = ex['ponto']; k = y/(topo[2]-pt[:, 2].min()); fr = float(os.environ.get('MON_GIRO', 0)); r.scale = (k, k, k); r.rotation_euler = (0, 0, math.radians(fr)); R_ = Matrix.Rotation(math.radians(fr), 3, 'Z'); d = R_@Vector((topo[0]*k, topo[1]*k, 0)); f_ = BASE_.to_3x3()@Vector((0, 1, 0)); l_ = BASE_.to_3x3()@Vector((1, 0, 0)); p_ = f_*-z+l_*x; r.location = (p_.x-d.x, p_.y-d.y, -pt[:, 2].min()*k); return r, nv
MON = {}
for g in a_[4:]:
    clipe_ = g.split(':')[0]
    if os.environ.get('MON'):
        for r, nv in MON.values():
            for o in nv: o.hide_render = True
        if 'ponto' in EX.get(clipe_, {}):
            MON[clipe_] = MON.get(clipe_) or poe_mon(os.environ['MON'], EX[clipe_])
            for o in MON[clipe_][1]: o.hide_render = False
    clipe, ts = g.split(':'); l = []; ex_ = EX.get(clipe, {})
    for o in MURO: o.hide_render = 'parede' not in ex_
    if MURO: bo = ex_.get('borda'); MURO[0].scale = (1.3, 1.2, bo) if bo else (1.3, .05, 2.6); MURO[0].location = BASE_@Vector((0, PA_+(.601 if bo else .026), bo/2 if bo else 1.25))
    for d in ids:
        d.animation_data.action = None
        for t in d.animation_data.nla_tracks: t.mute = t.name.split('.')[0] != clipe; t.is_solo = False
    for t in ts.split(','):
        t, _, alt_ = t.partition('^'); t, _, perto = t.partition('@'); f = float(t)*FI; S.frame_set(int(f), subframe=f % 1); giro = math.radians(float(a_[3])); p.location = (0, -.12, .72); p.rotation_euler = (math.radians(9), 0, giro); c.data.ortho_scale = VAI or 1.95
        for i, o in enumerate(MURO[1:]): o.location.z = (i*.22-float(t)*ex_.get('sobe', 0)) % 2.64-.05
        av = ex_.get('avanco'); d = av[min(len(av)-1, round(float(t)*30))] if av and VAI else 0; rz = ex_.get('raiz'); rz = rz[min(len(rz)-1, round(float(t)*30))] if rz and VAI else (0, 0)
        if ex_.get('borda'): [setattr(o.location, 'z', i*.22+.1 if i*.22+.1 < ex_['borda'] else -9) for i, o in enumerate(MURO[1:])]; p.location.z = VAI/2-.02 if VAI else .72
        arm.matrix_world = Matrix.Translation(BASE_.to_3x3()@Vector((0, d+rz[0]-(VAI and av and av[-1]/2 or 0), rz[1]+float(alt_ or 0))))@BASE_
        if alt_ and VAI: p.location.z = VAI/2-.15
        if perto: p.location = arm.matrix_world@arm.pose.bones[D[perto.lower()]].head; c.data.ortho_scale = .42
        fi = os.path.join(TMP, 'q.png'); S.render.filepath = fi; bpy.ops.render.render(write_still=True); q = bpy.data.images.load(fi, check_existing=False); v = np.empty(N_*N_*4, 'f4'); q.pixels.foreach_get(v); l.append(v.reshape(N_, N_, 4)); bpy.data.images.remove(q)
    L_.append(l)
w_ = max(map(len, L_)); L_ = [np.hstack(l+[np.ones((N_, N_, 4), 'f4')]*(w_-len(l))) for l in L_]; v = np.vstack(L_[::-1]); o = bpy.data.images.new('o', v.shape[1], v.shape[0]); o.pixels.foreach_set(v.ravel()); o.filepath_raw = OUT; o.file_format = 'PNG'; o.save()
