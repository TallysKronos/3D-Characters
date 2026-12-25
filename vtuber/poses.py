"""Prova de deformacao: reabre o .vrm e dobra o corpo em poses de live. uso: blender -b --factory-startup --python poses.py -- copia.glb pasta_temp saida.png"""
import bpy, sys, math, os, numpy as np
from mathutils import Matrix
A, TMP, OUT = sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=A); S = bpy.context.scene; arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
S.render.engine = 'BLENDER_EEVEE'; S.eevee.taa_render_samples = 16; S.view_settings.view_transform = 'Standard'; w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.35, .35, .36, 1)
lin = bpy.data.materials.new('lin'); lin.use_nodes = True; n = lin.node_tree; n.nodes.clear(); e = n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (.03, .015, .01, 1); o = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0], o.inputs[0]); lin.use_backface_culling = True
import json, struct; b_ = open(A, 'rb').read(); g_ = json.loads(b_[20:20+struct.unpack('<I', b_[12:16])[0]]); COR = {m['name']: m['pbrMetallicRoughness'].get('baseColorFactor', [1, 1, 1, 1]) for m in g_['materials'] if m['name'] != 'Pele'}
for corpo in [o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith(('Corpo', 'Roupa', 'Cabelo'))]:       # cores reais em 2 tons, com contorno
  for m in {q for o_ in [corpo] for q in o_.data.materials}:
    if m.get('feito') or m.name.startswith('Gato'): continue
    m['feito'] = 1; n = m.node_tree; sa = next(q for q in n.nodes if q.type == 'OUTPUT_MATERIAL'); tx = next((q for q in n.nodes if q.type == 'TEX_IMAGE'), None); cf = next((q for q in n.nodes if q.type in ('RGB', 'EMISSION', 'BACKGROUND')), None)
    em = n.nodes.new('ShaderNodeEmission'); di = n.nodes.new('ShaderNodeBsdfDiffuse'); di.inputs[0].default_value = (1, 1, 1, 1); sr = n.nodes.new('ShaderNodeShaderToRGB'); ra = n.nodes.new('ShaderNodeValToRGB'); ra.color_ramp.interpolation = 'CONSTANT'; ra.color_ramp.elements[0].color = (.74, .62, .56, 1); ra.color_ramp.elements[1].position = .36; ra.color_ramp.elements[1].color = (1, 1, 1, 1)
    mu = n.nodes.new('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs[0].default_value = 1; n.links.new(di.outputs[0], sr.inputs[0]); n.links.new(sr.outputs[0], ra.inputs[0]); n.links.new(ra.outputs[0], mu.inputs[6]); fator = next((q.inputs[0].default_value[:] for q in n.nodes if q.type == 'EMISSION' and q is not em and not q.inputs[0].is_linked), (.9, .6, .46, 1))
    fa = COR.get(m.name.split('.')[0], (1, .64, .48, 1))
    if tx: m2 = n.nodes.new('ShaderNodeMix'); m2.data_type = 'RGBA'; m2.blend_type = 'MULTIPLY'; m2.inputs[0].default_value = 1; m2.inputs[7].default_value = fa if m.name.split('.')[0] != 'Pele' else (1, 1, 1, 1); n.links.new(tx.outputs[0], m2.inputs[6]); n.links.new(m2.outputs[2], mu.inputs[7])
    else: mu.inputs[7].default_value = COR.get(m.name.split('.')[0], (1, .64, .48, 1))
    n.links.new(mu.outputs[2], em.inputs[0]); n.links.new(em.outputs[0], sa.inputs[0]); m.use_backface_culling = True
  nm = len(corpo.data.materials); corpo.data.materials.append(lin); so = corpo.modifiers.new('l', 'SOLIDIFY'); so.thickness = .0012; so.offset = 1; so.use_flip_normals = True; so.material_offset = nm; so.use_rim = False
su = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); S.collection.objects.link(su); su.data.energy = 2.6; su.rotation_euler = (math.radians(-50), 0, math.radians(-25)); su.data.use_shadow = False       # como no VRM: o MToon exportado nao recebe sombra projetada
c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); S.collection.objects.link(c); S.camera = c; c.data.type = 'ORTHO'; p = bpy.data.objects.new('p', None); S.collection.objects.link(p); c.parent = p; c.location = (0, 4, 0); c.rotation_euler = (math.pi/2, 0, math.pi)
S.render.resolution_x = S.render.resolution_y = 760; R = lambda ax, g: Matrix.Rotation(math.radians(g), 3, ax); D = {b.name.lower(): b.name for b in arm.data.bones}
def dois(nome, fE): return {'left'+nome: fE(1), 'right'+nome: fE(-1)}      # s = +1 esquerda, -1 direita (giros em Y e Z espelham)
def mao(g, lados=('left', 'right'), menos=()): return {l+d+j: R('Y', (-1 if l == 'left' else 1)*g*(.8 if j == 'Distal' else 1)) for l in lados for d in ('Index', 'Middle', 'Ring', 'Little') for j in ('Proximal', 'Intermediate', 'Distal') if d not in menos}
pol = lambda g: {l+'Thumb'+j: R('Z', (1 if l == 'left' else -1)*g*k)@R('Y', (-1 if l == 'left' else 1)*g*.5*k) for l in ('left', 'right') for j, k in (('Proximal', .5), ('Intermediate', .8), ('Distal', .9))}
baixo = lambda g: dois('UpperArm', lambda s: R('Y', -s*g)); omb = lambda g: dois('Shoulder', lambda s: R('Y', -s*g))
POSES = [('frente', {**baixo(62), **omb(8), **mao(12)}, 0, None), ('costas', {**baixo(62), **omb(8), **mao(12)}, 150, None),
 ('acenar', {**baixo(62), **omb(6), 'rightShoulder': R('Y', -8), 'rightUpperArm': R('Y', 12), 'rightLowerArm': R('Y', -105), **mao(8)}, 0, None),
 ('digitar sentada', {**dois('UpperArm', lambda s: R('Z', -s*35)@R('Y', -s*58)), **dois('LowerArm', lambda s: R('Z', -s*85)), **mao(22), **dois('UpperLeg', lambda s: R('X', 85)), **dois('LowerLeg', lambda s: R('X', -85))}, 50, None),
 ('bracos no alto', {**omb(-14), **baixo(-62), **mao(5)}, 0, None), ('joelho e torcao', {**baixo(50), 'spine': R('Z', 18), 'chest': R('Z', 18), 'leftUpperLeg': R('X', 60), 'leftLowerLeg': R('X', -100), 'head': R('Z', -20)}, 35, None),
 ('punho', {**mao(72), **pol(38)}, 0, 'mao'), ('sinal de V', {**mao(78, menos=('Index', 'Middle')), **pol(45), 'leftIndexProximal': R('Z', -9), 'leftMiddleProximal': R('Z', 7)}, 0, 'mao')]
im = []; topo = max((o.matrix_world@v.co).z for o in bpy.data.objects if o.type == 'MESH' for v in o.data.vertices); mais = max(0, topo-1.70)
for i, (nome, q, yaw, foco) in enumerate(POSES):
    for b in arm.pose.bones: b.matrix_basis = Matrix()
    for k, r in q.items(): b = arm.pose.bones[D[k.lower()]]; m = b.bone.matrix_local.to_3x3(); b.matrix_basis = (m.inverted() @ r @ m).to_4x4()
    bpy.context.view_layer.update()
    if foco: p.location = arm.pose.bones[D['leftmiddleproximal']].head; c.data.ortho_scale = .24; p.rotation_euler = (math.radians(48 if nome == 'punho' else 62), 0, math.radians(0))
    else: p.location = (0, .1 if 'sentada' in nome else 0, (.92 if 'alto' in nome else .82)+mais/2); c.data.ortho_scale = (2.05 if 'alto' in nome else 1.8)+mais; p.rotation_euler = (0, 0, math.radians(yaw))
    f = os.path.join(TMP, f'p{i}.png'); S.render.filepath = f; bpy.ops.render.render(write_still=True); a = np.empty(760*760*4, 'f4'); bpy.data.images.load(f).pixels.foreach_get(a); im.append(a.reshape(760, 760, 4))
a = np.vstack([np.hstack(im[4:]), np.hstack(im[:4])]); o = bpy.data.images.new('o', 3040, 1520); o.pixels.foreach_set(a.ravel()); o.filepath_raw = OUT; o.file_format = 'PNG'; o.save(); print('Q poses', len(POSES))
