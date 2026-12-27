"""os dois GLB (saida/ e animados/) dao a mesma pose? blender -b --factory-startup --python iguais.py -- nome"""
import bpy, sys, os, numpy as np
from mathutils import kdtree, Vector
A = os.path.dirname(os.path.abspath(__file__)); n = sys.argv[-1]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = 30; G = []
for f in (f'{A}/saida/{n}/{n}.glb', f'{A}/animados/{n}.glb'): v = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); o = [x for x in bpy.data.objects if x not in v]; G.append(([x for x in o if x.type == 'MESH' and x.find_armature()], [d for x in o for d in (x, x.data.shape_keys if x.type == 'MESH' else None) if d and d.animation_data])); bpy.context.scene.render.fps = 30
def pts(ms): dg = bpy.context.evaluated_depsgraph_get(); return np.vstack([np.array([e.matrix_world@v.co for v in e.data.vertices]) for m in ms for e in [m.evaluated_get(dg)]])
pior = {}
for nome in sorted({t.name.split('.')[0] for t in G[0][1][0].animation_data.nla_tracks}):
    for _, ds in G:
        for d in ds:
            d.animation_data.action = None
            for t in d.animation_data.nla_tracks: t.mute = t.name.split('.')[0] != nome
    for f in (7, 19): bpy.context.scene.frame_set(f); a, b = pts(G[0][0]), pts(G[1][0])*[-1, -1, 1]; k = kdtree.KDTree(len(b)); [k.insert(Vector(q), i) for i, q in enumerate(b)]; k.balance(); pior[nome] = max(pior.get(nome, 0), max(k.find(Vector(q))[2] for q in a[::3])*1000)
print('IGUAIS', n, 'clipes', len(pior), 'pior diferenca mm', {a: round(b, 2) for a, b in sorted(pior.items(), key=lambda t: -t[1])[:4]})
