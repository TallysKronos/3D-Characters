"""Prova visual do .vrm: reabre o arquivo exportado e aciona as expressoes ARKit. uso: blender -b --factory-startup --python ver_vrm.py -- copia.glb pasta_temp saida.png"""
import bpy, sys, math, os, numpy as np
A, TMP, OUT = sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=A); S = bpy.context.scene
f = next(o for o in bpy.data.objects if o.type == 'MESH' and o.data.shape_keys); K = f.data.shape_keys.key_blocks; print('Q', len(K)-1, 'expressoes', len(f.data.materials), 'materiais')
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); print('Q ossos', len(arm.data.bones))
S.render.engine = 'BLENDER_EEVEE'; S.view_settings.view_transform = 'Standard'; w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.9, .9, .9, 1)
c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); S.collection.objects.link(c); S.camera = c; c.data.type = 'ORTHO'; c.data.ortho_scale = .38; p = bpy.data.objects.new('p', None); S.collection.objects.link(p); p.location = (0, 0, arm.data.bones['Head'].head_local.z+.085); c.parent = p; c.location = (0, 2, 0); c.rotation_euler = (math.pi/2, 0, math.pi)
topo = max((o.matrix_world@v.co).z for o in bpy.data.objects if o.type == 'MESH' for v in o.data.vertices)-p.location.z
if topo > .20: c.data.ortho_scale = .38+(topo-.19); p.location.z += (topo-.19)/2       # cabelo alto: abre o quadro
S.render.resolution_x = S.render.resolution_y = 440; im = []
d2 = lambda **k: {a+l: v for a, v in k.items() for l in ('Left', 'Right')}
q = [(0, {}, 0), (0, d2(eyeBlink=1), 0), (0, dict(fala_A=1), 0), (0, dict(eyeBlinkLeft=1, mouthSmileLeft=1, mouthSmileRight=1), 0),
     (40, dict(jawOpen=.7, **d2(mouthSmile=1)), 0), (40, d2(browDown=1, mouthFrown=1), 0), (-40, dict(tongueOut=1, **d2(eyeBlink=.5)), 0), (0, dict(browInnerUp=1), 22)]
bpy.context.view_layer.objects.active = arm
for i, (y, e, giro) in enumerate(q):
    for k in K[1:]: k.value = e.get(k.name, 0)
    h = arm.pose.bones['Head']; h.rotation_mode = 'XYZ'; m = h.bone.matrix_local.to_3x3(); from mathutils import Matrix
    h.matrix_basis = (m.inverted() @ Matrix.Rotation(math.radians(giro), 3, 'Y') @ m).to_4x4()
    for b in arm.pose.bones:            # vento falso: dobra as mechas para conferir os pesos
        if b.name.startswith('Cabelo_') and b.name.endswith('_0'): b.rotation_mode = 'XYZ'; mm = b.bone.matrix_local.to_3x3(); b.matrix_basis = (mm.inverted() @ Matrix.Rotation(math.radians(14 if i in (6, 7) else 0), 3, 'Y') @ mm).to_4x4()
    p.rotation_euler.z = math.radians(y); n = os.path.join(TMP, f'{i}.png'); S.render.filepath = n; bpy.ops.render.render(write_still=True)
    a = np.empty(440*440*4, 'f4'); bpy.data.images.load(n).pixels.foreach_get(a); im.append(a.reshape(440, 440, 4))
a = np.vstack([np.hstack(im[4:]), np.hstack(im[:4])]); o = bpy.data.images.new('o', 1760, 880); o.pixels.foreach_set(a.ravel()); o.filepath_raw = OUT; o.file_format = 'PNG'; o.save()
