"""Modelo em repouso na mesma escala da prancha (numeros em refs/nome.json, feitos por medir.py), em cima dela.
blender -b --factory-startup --python mascotes/compara.py -- modelo.glb prancha.png saida.png escala chao_px x_frente x_34 x_lado x_costas"""
import bpy, sys, math, tempfile
import numpy as np
from mathutils import Vector
glb, pr, sai, *n = sys.argv[sys.argv.index('--') + 1:]; esc = float(n[0]); chao, *xs = map(int, n[1:])
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
bpy.ops.import_scene.gltf(filepath=glb); arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); arm.data.pose_position = 'REST'
for o in bpy.data.objects: o.hide_render = o.type == 'MESH' and not o.find_armature()
S = bpy.context.scene; S.render.engine = 'BLENDER_WORKBENCH'; s = S.display.shading; s.light = 'FLAT'; s.color_type = 'TEXTURE'; s.show_backface_culling = True; S.display.render_aa = '8'
S.view_settings.view_transform = 'Standard'; S.world = bpy.data.worlds.new('w'); S.world.color = (.79, .79, .8)
im = bpy.data.images.load(pr); W, H = im.size; a = np.empty(W * H * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(H, W, 4); F = np.ones((H * 2, W, 4), np.float32); F[:H] = a; F[H:, :, :3] = .9
L = 520; S.render.resolution_x, S.render.resolution_y = L, H; c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); S.collection.objects.link(c); S.camera = c; c.data.type = 'ORTHO'; c.data.ortho_scale = max(L, H) / esc
for x, y in zip(xs, (0, 35, 90, 180)):
    y = math.radians(y); d = Vector((math.sin(y), -math.cos(y), 0)); c.location = Vector((0, 0, (chao - H / 2) / esc)) + d * 8; c.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    S.render.filepath = tempfile.mktemp('.png'); bpy.ops.render.render(write_still=True); q = bpy.data.images.load(S.render.filepath); b = np.empty(L * H * 4, np.float32); q.pixels.foreach_get(b); b = b.reshape(H, L, 4)
    i0 = max(0, x - L // 2); i1 = min(W, x + L // 2); F[H:, i0:i1] = b[:, i0 - x + L // 2:i1 - x + L // 2]
F[..., 3] = 1; o = bpy.data.images.new('f', W, H * 2); o.pixels.foreach_set(F.ravel()); o.filepath_raw = sai; o.file_format = 'PNG'; o.save(); print('COMPARA ok')
