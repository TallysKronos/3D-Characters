"""Folha com um tamer fazendo carinho em cada soulmonster, na altura e no giro que mascotes/carinho.py achou.
uso: blender -b --factory-startup --python mascotes/carinho_ver.py -- tamer.glb pasta_temp x giro tabela.json pasta_dos_mons tamanho nome [nome...]
(varios tamanhos: separe por virgula, uma linha para cada). Os quadros saem em pasta_temp/qNNN.png)"""
import sys, os
a_ = sys.argv[sys.argv.index('--')+1:]; sys.argv = ['x', '--']+a_[:3]; AQ = os.path.dirname(os.path.abspath(__file__)); exec(open(os.path.join(AQ, '../vtuber/poses.py'), encoding='utf8').read().split('def dois(')[0])
import json, struct, math, numpy as np; from mathutils import Vector, Matrix
N_ = int(os.environ.get('LADO', 230)); FI = S.render.fps/S.render.fps_base; S.render.resolution_x = S.render.resolution_y = N_; S.eevee.taa_render_samples = 8; ids = [d for d in list(bpy.data.objects)+list(bpy.data.shape_keys) if d.animation_data]
b_ = open(a_[0], 'rb').read(); EX = {a['name']: a.get('extras', {}) for a in json.loads(b_[20:20+struct.unpack('<I', b_[12:16])[0]])['animations']}; BA = arm.matrix_world.copy(); T = json.load(open(a_[4], encoding='utf8')); TS = [float(x) for x in os.environ.get('TS', '1.3').split(',')]
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, -.002)); m = bpy.data.materials.new('chao'); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); e = n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (.22, .23, .27, 1); o = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0], o.inputs[0]); bpy.context.object.data.materials.append(m)
def clipes(y, modo):
    if modo == 'frente': return [('carinho_gigante', 1.)], np.array(EX['carinho_gigante']['ponto'])
    P = {k: np.array(EX['carinho_'+k]['ponto']) for k in ('baixo', 'joelho', 'joelho_alto', 'medio', 'alto')}; a, b = ('medio', 'alto') if y > P['medio'][1] else ('joelho', 'joelho_alto') if y > P['joelho'][1] else ('baixo', 'joelho'); w = min(1, max(0, (y-P[a][1])/(P[b][1]-P[a][1]))); return [('carinho_'+a, 1-w), ('carinho_'+b, w)], P[a]*(1-w)+P[b]*w
def liga(c, f):                                        # le as duas poses e mistura osso a osso (como faz o jogo)
    po = []
    for n, w in c:
        for d in ids:
            d.animation_data.action = None
            for t in d.animation_data.nla_tracks: t.mute = t.name.split('.')[0] != n
        S.frame_set(int(f), subframe=f-int(f)); po.append((w, {b.name: (b.location.copy(), b.rotation_quaternion.copy()) for b in arm.pose.bones}))
    for t in arm.animation_data.nla_tracks: t.mute = True
    for b in arm.pose.bones:
        l, q = po[0][1][b.name]
        if len(po) > 1: l2, q2 = po[1][1][b.name]; l = l.lerp(l2, po[1][0]); q = q.slerp(q2, po[1][0])
        b.location, b.rotation_quaternion = l, q
    bpy.context.view_layer.update()
os.makedirs(a_[1], exist_ok=True); [os.remove(os.path.join(a_[1], x)) for x in os.listdir(a_[1]) if x[0] == 'q' and x.endswith('.png')]; S.camera.parent = None; L = 0; f_ = BA.to_3x3()@Vector((0, 1, 0)); l_ = BA.to_3x3()@Vector((1, 0, 0)); TA = [float(x) for x in a_[6].split(',')]
for nome in a_[7:]:
    velhos = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(a_[5], nome+'.glb')); nv = [o for o in bpy.data.objects if o not in velhos]; r = bpy.data.objects.new('mon', None); S.collection.objects.link(r)
    for o in nv:
        if o.parent is None: o.parent = r
        if o.type == 'MESH' and not any(k.type == 'ARMATURE' for k in o.modifiers): o.hide_render = True
        if o.animation_data:
            o.animation_data.action = None
            for t in o.animation_data.nla_tracks: t.mute = t.name.split('.')[0] != 'carinho'
    for tam in TA:
        e = next((x for x in T[nome]['tamanhos'] if x['tamanho'] == tam), None)
        for ti in TS:
            if e is None: L += 1; continue
            c, pt = clipes(e['altura'], e['modo']); k = tam/T[nome]['altura']; g = math.radians(e['giro']); R = Matrix.Rotation(g, 3, 'Z'); p = e['ponto']; q = R@Vector((p[0], -p[2], p[1]))*k; alvo = f_*-pt[2]+l_*pt[0]; r.scale = (k, k, k); r.rotation_euler = (0, 0, g); r.location = (alvo.x-q.x, alvo.y-q.y, e['altura']-q.z)
            liga(c, ti*FI); alt = max(1.75, tam*1.08); larg = max(alt, 1.35+tam*.75); cam = S.camera; gi = math.radians(float(a_[3])); cen = Vector((0, 0, larg*.47))+f_*(.25+tam*.22); d = Matrix.Rotation(gi, 3, 'Z')@(f_*1.); cam.data.type = 'ORTHO'; cam.data.ortho_scale = larg*1.04; cam.location = cen+d*12+Vector((0, 0, 1.2)); cam.rotation_euler = (cen-cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.data.clip_end = 100
            S.render.filepath = os.path.join(a_[1], 'q%03d.png' % L); L += 1; bpy.ops.render.render(write_still=True)
    for o in nv+[r]: bpy.data.objects.remove(o, do_unlink=True)
