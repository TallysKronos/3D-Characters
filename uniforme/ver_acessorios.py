"""Veste cada peca e fotografa, com o contorno do jogo. blender -b --factory-startup --python ver_acessorios.py -- nome pasta [filtro,filtro] [lado]   -> pasta/nome_peca_giro.png"""
import bpy, sys, os, glob, json, struct, math, shutil
from mathutils import Vector, Matrix
a = sys.argv[sys.argv.index('--')+1:]; A = os.path.dirname(os.path.abspath(__file__)); n, S = a[:2]; FI = (a[2] if len(a) > 2 else '').split(','); LADO = int(a[3]) if len(a) > 3 else 260; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def plano(nm, c): m = bpy.data.materials.new(nm); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = c; s = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0], s.inputs[0]); return m
tinta = plano('tinta', (.008, .007, .012, 1)); tinta.use_backface_culling = True
def casca(ob, e=.0016):
    import bmesh; c = ob.copy(); c.data = ob.data.copy(); sc.collection.objects.link(c); ruim = {i for i, m in enumerate(c.data.materials) if 'sem_contorno' in m.name}; bm = bmesh.new(); bm.from_mesh(c.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index in ruim], context='FACES'); bm.to_mesh(c.data); bm.free(); c.data.materials.clear(); c.data.materials.append(tinta)
    for f in c.data.polygons: f.material_index = 0
    s = c.modifiers.new('w', 'WELD'); s.merge_threshold = 1e-5; s = c.modifiers.new('c', 'DISPLACE'); s.strength = -e; s.mid_level = 0; c.data.flip_normals(); return c
def traz(f): v = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); return [o for o in bpy.data.objects if o not in v]
B = {}
for v in ('', '_chapeu'):
    shutil.copy(f'{A}/saida/{n}/{n}{v}.vrm', f'{S}/{n}{v}_t.glb'); o = traz(f'{S}/{n}{v}_t.glb'); arm = next(x for x in o if x.type == 'ARMATURE'); ms = [x for x in o if x.type == 'MESH' and x.find_armature()]; [setattr(x, 'hide_render', True) for x in o if x not in ms]; ms += [casca(x) for x in ms]
    for l, s in (('Left', 1), ('Right', -1)): pb = arm.pose.bones[l+'UpperArm']; m = pb.bone.matrix_local.to_3x3(); pb.rotation_mode = 'QUATERNION'; g = 1 if (arm.matrix_world@pb.bone.head_local).x > 0 else -1; pb.rotation_quaternion = (m.inverted()@Matrix.Rotation(math.radians(58*g), 3, 'Y')@m).to_quaternion()
    B[v] = (arm, ms)
sc.render.engine = 'BLENDER_EEVEE'; sc.view_settings.view_transform = 'Standard'; sc.eevee.taa_render_samples = 6; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.80, .82, .86, 1); cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; sc.render.resolution_x = sc.render.resolution_y = LADO; bpy.context.view_layer.update()
for f in sorted(glob.glob(f'{A}/acessorios/{n}/*.glb')):
    nm = os.path.basename(f)[:-4]
    if not any(x in nm for x in FI): continue
    d = open(f, 'rb').read(); ex = json.loads(d[20:20+struct.unpack('<I', d[12:16])[0]])['nodes'][0]['extras']; os_ = traz(f); arm, ms = B['_chapeu' if ex['cabelo'] == 'chapeu' else '']; o = next(x for x in os_ if x.type == 'MESH' and (not ex.get('molas') or x.find_armature()))
    for m in [m for m in o.modifiers if m.type == 'ARMATURE']: o.modifiers.remove(m)
    o.parent = None; b = arm.data.bones[ex['osso'][0].upper()+ex['osso'][1:]]; pb = arm.pose.bones[b.name]; o.matrix_world = arm.matrix_world@pb.matrix@b.matrix_local.inverted()@Matrix.Translation(b.head_local); [setattr(x, 'hide_render', True) for x in os_ if x != o]; o2 = casca(o); mt = [o, o2]
    for t in B.values(): [setattr(x, 'hide_render', x not in ms) for x in t[1]]
    [setattr(x, 'hide_render', False) for x in ms]; H = (arm.matrix_world@arm.pose.bones['Head'].head).z; tp = ex['tipo']; brc = 'LowerArm' in ex['osso']; big = n == 'robusto'
    z, es = (H+.17, .74) if tp == 'chapeu' else (H+.10, .54) if tp == 'mascara' else (H-.33, .52) if brc else (H-.42, .86+.2*big) if ex['osso'] == 'hips' else (H*.57, H*1.28) if 'capa' in nm else (H-.22, 1.0+.2*big) if 'asas' in nm else (H-.12, .70+.2*big); gs = (0, 40, 90, 180) if not 'bracelete' in nm else (0, -40, -90, 180); cx = 0
    if brc: cx = (arm.matrix_world@arm.pose.bones[('Left' if 'left' in ex['osso'] else 'Right')+'Hand'].head).x
    for g in gs:
        r = math.radians(g); dv = Vector((-math.sin(r), math.cos(r), .07)).normalized() ; dv = Vector((math.sin(-r), math.cos(r), .07)).normalized(); cam.location = Vector((cx, 0, z))+dv*6; cam.rotation_euler = dv.to_track_quat('Z', 'Y').to_euler(); cam.data.ortho_scale = es; sc.render.filepath = f'{S}/{n}_{nm}_{abs(g):03d}.png'; bpy.ops.render.render(write_still=True)
    for x in mt: bpy.data.objects.remove(x)
