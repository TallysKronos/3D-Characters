"""Fotografa as fantasias paradas, com o contorno do jogo. blender -b --factory-startup --python ver_fantasias.py -- pasta lado nome_look_variante ...   -> pasta/X_giro.png (corpo) e X_rGiro.png (rosto). O nome pode ser um caminho .vrm (para comparar com leve/)"""
import bpy, sys, os, math, shutil
from mathutils import Vector, Matrix
a = sys.argv[sys.argv.index('--')+1:]; A = os.path.dirname(os.path.abspath(__file__)); S, LADO = a[0], int(a[1])
for nm in a[2:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; f = nm if nm.endswith('.vrm') else f'{A}/saida/fantasias/{nm}.vrm'; nm = os.path.basename(f)[:-4]; shutil.copy(f, f'{S}/{nm}_t.glb'); bpy.ops.import_scene.gltf(filepath=f'{S}/{nm}_t.glb')
    m = bpy.data.materials.new('tinta'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (.008, .007, .012, 1); s = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0], s.inputs[0]); m.use_backface_culling = True
    arm = next(x for x in bpy.data.objects if x.type == 'ARMATURE'); ms = [x for x in bpy.data.objects if x.type == 'MESH' and x.find_armature()]; [setattr(x, 'hide_render', True) for x in bpy.data.objects if x not in ms]; import bmesh
    for ob in ms:
        c = ob.copy(); c.data = ob.data.copy(); sc.collection.objects.link(c); ruim = {i for i, q in enumerate(c.data.materials) if 'sem_contorno' in q.name}; bm = bmesh.new(); bm.from_mesh(c.data); bmesh.ops.delete(bm, geom=[q for q in bm.faces if q.material_index in ruim], context='FACES'); bm.to_mesh(c.data); bm.free(); c.data.materials.clear(); c.data.materials.append(m)
        for q in c.data.polygons: q.material_index = 0
        k = c.modifiers.new('w', 'WELD'); k.merge_threshold = 1e-5; k = c.modifiers.new('c', 'DISPLACE'); k.strength = -.0016; k.mid_level = 0; c.data.flip_normals()
    no = lambda *n: next(arm.pose.bones[x] for x in n if x in arm.pose.bones)
    for l in ('Left', 'Right'): pb = no(l+'UpperArm', l.lower()+'UpperArm', 'Corpo_'+l.lower()+'UpperArm'); q = pb.bone.matrix_local.to_3x3(); pb.rotation_mode = 'QUATERNION'; g = 1 if (arm.matrix_world@pb.bone.head_local).x > 0 else -1; pb.rotation_quaternion = (q.inverted()@Matrix.Rotation(math.radians(58*g), 3, 'Y')@q).to_quaternion()
    sc.render.engine = 'BLENDER_EEVEE'; sc.view_settings.view_transform = 'Standard'; sc.eevee.taa_render_samples = 6; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.80, .82, .86, 1); cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; sc.render.resolution_x = sc.render.resolution_y = LADO; bpy.context.view_layer.update(); H = (arm.matrix_world@no('Head', 'head').head).z
    for r_, z, es in (('', H*.62, H*1.42), ('r', H+.09, .62)):
        for g in (0, 40, 90, 180): r = math.radians(g); dv = Vector((math.sin(-r), math.cos(r), .05)).normalized(); cam.location = Vector((0, 0, z))+dv*6; cam.rotation_euler = dv.to_track_quat('Z', 'Y').to_euler(); cam.data.ortho_scale = es; sc.render.filepath = f'{S}/{nm}_{r_}{g:03d}.png'; bpy.ops.render.render(write_still=True)
