"""Atual e leve lado a lado: mesma camera, mesma luz, com contorno. uso: blender -b --factory-startup --python leve/comparar.py -- copia.glb pasta_temp nome [malha]"""
import bpy, sys, math, os
A, TMP, NOME, *MALHA_ = sys.argv[sys.argv.index('--')+1:]; RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# reaproveita a cena (cores em 2 tons, contorno, sol) da prova de poses, ate a lista de poses
sys.argv = ['x', '--', A, TMP, 'x']; exec(open(os.path.join(RAIZ, 'vtuber/poses.py'), encoding='utf8').read().split('POSES = [')[0])
from mathutils import Matrix
for k, r in {**baixo(62), **omb(8), **mao(12)}.items(): b = arm.pose.bones[D[k.lower()]]; m = b.bone.matrix_local.to_3x3(); b.matrix_basis = (m.inverted() @ r @ m).to_4x4()
z = arm.data.bones['Head'].head_local.z+.085; w.node_tree.nodes['Background'].inputs[0].default_value = (.78, .78, .80, 1)
if MALHA_:                           # malha: arestas por cima da cor
    li = bpy.data.materials.new('aresta'); li.use_nodes = True; q = li.node_tree; q.nodes.clear(); e_ = q.nodes.new('ShaderNodeEmission'); e_.inputs[0].default_value = (.9, .1, .1, 1); o_ = q.nodes.new('ShaderNodeOutputMaterial'); q.links.new(e_.outputs[0], o_.inputs[0])
    for ob in [o for o in bpy.data.objects if o.type == 'MESH' and o.parent == arm]:
        for md in [m for m in ob.modifiers if m.type == 'SOLIDIFY']: ob.modifiers.remove(md)
        c2 = ob.copy(); c2.data = ob.data.copy(); S.collection.objects.link(c2); c2.data.materials.clear(); c2.data.materials.append(li)
        for p_ in c2.data.polygons: p_.material_index = 0
        md = c2.modifiers.new('a', 'WIREFRAME'); md.thickness = .0008; md.use_even_offset = False
ALTO = float(os.environ.get('ALTO', 0))         # abre o quadro para capuz e chapeu
for i, (yaw, foco) in enumerate([(y, f) for f in (0, 1) for y in ((0, 40, 90, 180) if not MALHA_ else (0, 40))]):
    S.render.resolution_x, S.render.resolution_y = (620, 620) if foco == 0 else (620, 1100); p.location = (0, 0, z+(ALTO/2 if foco == 0 else 0) if foco == 0 else .82+ALTO/2); c.data.ortho_scale = .40+ALTO if foco == 0 else 1.75+ALTO; p.rotation_euler = (0, 0, math.radians(yaw)); S.render.filepath = os.path.join(TMP, f'{NOME}{i}.png'); bpy.ops.render.render(write_still=True)
