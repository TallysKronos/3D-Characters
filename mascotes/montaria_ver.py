"""Mostra o tamer montado. uso: blender -b --factory-startup --python mascotes/montaria_ver.py -- tamer_animado.glb pasta_saida nome clipe:tempo:giro[:p] [...]
clipe = o da montaria (espera, andar, correr); o tamer usa o que casa com ele. p = de perto. Grava pasta_saida/nome_00.png, _01.png... LADO=pixels."""
import sys, os
a_ = sys.argv[sys.argv.index('--')+1:]; sys.argv = ['x', '--', a_[0], a_[1], 'x']; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); exec(open(os.path.join(AQ, '../vtuber/poses.py'), encoding='utf8').read().split('def dois(')[0])
import math, numpy as np; from mathutils import Vector, Matrix; import montaria
M_ = montaria.Monta(); FI = S.render.fps/S.render.fps_base; S.render.resolution_x = S.render.resolution_y = int(os.environ.get('LADO', 420)); S.eevee.taa_render_samples = 8; C = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
ids = [d for d in list(bpy.data.objects)+list(bpy.data.shape_keys) if d.animation_data]; tam = bpy.data.objects.new('tam', None); S.collection.objects.link(tam)
for o in list(bpy.data.objects):
    if o.parent is None and o not in (tam, p, su, c): o.parent = tam
velhos = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=montaria.ARQ); nv = [o for o in bpy.data.objects if o not in velhos]; mon = bpy.data.objects.new('mon', None); S.collection.objects.link(mon); mon.scale = (M_.K,)*3
for o in nv:
    if o.parent is None: o.parent = mon
    if o.type == 'MESH' and any(k.type == 'ARMATURE' for k in o.modifiers):
        n = len(o.data.materials); o.data.materials.append(lin); so = o.modifiers.new('l', 'SOLIDIFY'); so.thickness = .0016*M_.K; so.offset = 1; so.use_flip_normals = True; so.material_offset = n; so.use_rim = False
    elif o.type == 'MESH': o.hide_render = True
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -.004)); m = bpy.data.materials.new('chao'); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); e = n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (.22, .23, .27, 1); o = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0], o.inputs[0]); bpy.context.object.data.materials.append(m)
cam = S.camera; cam.parent = None
def usa(objs, clipe):
    for d in objs:
        d.animation_data.action = None
        for t in d.animation_data.nla_tracks: t.mute = t.name.split('.')[0] != clipe
for i, q in enumerate(a_[3:]):
    clipe, t, g, *z = q.split(':'); t = float(t); usa(ids, M_.an[clipe]['extras']['tamer']); usa([o for o in nv if o.animation_data], clipe); S.frame_set(int(t*FI), subframe=t*FI % 1)
    R, pt = M_.mundo(M_.pose(clipe, t))[M_.ia]; T = Matrix.Identity(4)
    for l in range(3):
        for k in range(3): T[l][k] = R[l][k]
        T[l][3] = pt[l]*M_.K
    tam.matrix_world = C@T@C.inverted(); perto = bool(z); cen = (C@Vector((*[float(v) for v in pt*M_.K], 1.))).to_3d()+Vector((0, 0, .22)) if perto else Vector((0, 0, 2.5)); g = math.radians(float(g)); d = Vector((math.sin(g), -math.cos(g), .12)).normalized(); cam.data.type = 'ORTHO'; cam.data.ortho_scale = float(z[0] or 2.1) if perto else 5.5; cam.data.clip_end = 100; cam.location = cen+d*14; cam.rotation_euler = (cen-cam.location).to_track_quat('-Z', 'Y').to_euler()
    S.render.filepath = os.path.join(a_[1], '%s_%02d.png' % (a_[2], i)); bpy.ops.render.render(write_still=True)
