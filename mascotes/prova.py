"""Folha de prova: blender -b --factory-startup --python mascotes/prova.py -- mascotes/bandeiro.glb"""
import bpy, sys, math, os, tempfile
import numpy as np
from mathutils import Vector
glb = os.path.abspath(sys.argv[sys.argv.index('--') + 1]); T = 400; tmp = tempfile.mkdtemp()
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
bpy.ops.import_scene.gltf(filepath=glb)
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); m = next(o for o in bpy.data.objects if o.type == 'MESH' and o.find_armature())
for o in bpy.data.objects:
    if o.type == 'MESH' and o is not m: o.hide_render = True
S = bpy.context.scene; S.render.engine = 'BLENDER_WORKBENCH'; s = S.display.shading; s.light = 'FLAT'; s.color_type = 'TEXTURE'; s.show_backface_culling = True
S.display.render_aa = '8'; S.render.resolution_x = S.render.resolution_y = T; S.view_settings.view_transform = 'Standard'
S.world = bpy.data.worlds.new('w'); S.world.color = (.33, .33, .36)
c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); S.collection.objects.link(c); S.camera = c; c.data.type = 'ORTHO'
alt = max(v.co.z for v in m.data.vertices) if False else max((m.matrix_world @ v.co).z for v in m.data.vertices); k = alt / 1.74
q = []
def foto(yaw, esc=2.15, alvo=(0, 0, .86)):
    esc *= k; alvo = [a * k for a in alvo]
    d = Vector((math.sin(yaw), -math.cos(yaw), .14)).normalized(); c.location = Vector(alvo) + d * 8; c.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); c.data.ortho_scale = esc
    S.render.filepath = f'{tmp}/{len(q)}.png'; bpy.ops.render.render(write_still=True); q.append(S.render.filepath)
ad = arm.animation_data
for t in ad.nla_tracks: t.mute = True
def pose(nome, f):
    a = next(a for a in bpy.data.actions if a.name.startswith(nome)); ad.action = a; ad.action_slot = a.slots[0]; i, j = a.frame_range; S.frame_set(round(i + (j - i) * f))
pose('espera', 0)
for y in (0, 35, 90, 145, 180): foto(math.radians(y))
cab = (arm.matrix_world @ (arm.data.bones.get('cabeca') or arm.data.bones[0]).head_local).z / k + .26; foto(math.radians(28), .95 if cab < 1.3 else .75, (0, -.1, min(cab, 1.38)))
for nome, fs in (('andar', (.25, .5, .75)), ('ataque', (.28, .5)), ('dano', (.18,)), ('vitoria', (.1, .5)), ('queda', (.35, 1)), ('espera', (.25, .75))):
    for f in fs: pose(nome, f); foto(math.radians(35), 2.5 if nome != 'queda' else 2.9)
L = 6; A = -(-len(q) // L); F = np.ones((A * T, L * T, 4), np.float32) * .33
for i, p in enumerate(q):
    im = bpy.data.images.load(p); x = np.empty(T * T * 4, np.float32); im.pixels.foreach_get(x); r = A - 1 - i // L; F[r * T:(r + 1) * T, i % L * T:(i % L + 1) * T] = x.reshape(T, T, 4)
F[..., 3] = 1; o = bpy.data.images.new('folha', L * T, A * T); o.pixels.foreach_set(F.ravel()); o.filepath_raw = glb[:-4] + '_prova.png'; o.file_format = 'PNG'; o.save(); print('PROVA', len(q))
