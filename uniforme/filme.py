"""Filma os clipes do GLB animado, com o contorno que o jogo desenha. blender -b --factory-startup --python filme.py -- arquivo.glb pasta prefixo lado passo giro,giro clipe[:t,t,..] ...
As pecas paradas de veste.py, presas a ossos, tambem aparecem.
passo = pular quantos quadros (2 = 15 por segundo). Grava pasta/prefixo_clipe_giro_NNN.png. clipe:t,t = so esses segundos. FACES=1 aproxima o rosto; FACES=.7 mostra 70 cm em volta dele"""
import bpy, sys, os, json, struct, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--')+1:]; glb, S, pre, LADO, PASSO, GI = a[0], a[1], a[2], int(a[3]), int(a[4]), [float(x) for x in a[5].split(',')]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = 30; bpy.ops.import_scene.gltf(filepath=glb); sc = bpy.context.scene; sc.render.fps = 30; arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); ms = [o for o in bpy.data.objects if o.type == 'MESH' and (o.find_armature() or o.parent_type == 'BONE')]; d = open(glb, 'rb').read(); EX = {x['name']: x.get('extras', {}) for x in json.loads(d[20:20+struct.unpack('<I', d[12:16])[0]]).get('animations', [])}
for o in bpy.data.objects:
    if o not in ms and o != arm: o.hide_render = True
def plano(n, c): m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = c; s = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0], s.inputs[0]); return m
tinta = plano('tinta', (.008, .007, .012, 1)); tinta.use_backface_culling = True
if not os.environ.get('SEM_CASCA'):
    import bmesh
    for ob in list(ms):
        c = ob.copy(); c.data = ob.data.copy(); sc.collection.objects.link(c); ruim = {i for i, m in enumerate(c.data.materials) if 'sem_contorno' in m.name}; bm = bmesh.new(); bm.from_mesh(c.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index in ruim], context='FACES'); bm.to_mesh(c.data); bm.free(); c.data.materials.clear(); c.data.materials.append(tinta)
        for f in c.data.polygons: f.material_index = 0
        s = c.modifiers.new('w', 'WELD'); s.merge_threshold = 1e-5; s = c.modifiers.new('c', 'DISPLACE'); s.strength = -.0016; s.mid_level = 0; c.data.flip_normals()
        if c.data.shape_keys and ob.data.shape_keys:
            for k in c.data.shape_keys.key_blocks[1:]: f = k.driver_add('value').driver; f.type = 'AVERAGE'; v = f.variables.new(); v.targets[0].id_type = 'KEY'; v.targets[0].id = ob.data.shape_keys; v.targets[0].data_path = f'key_blocks["{k.name}"].value'
sc.render.engine = 'BLENDER_EEVEE'; sc.view_settings.view_transform = 'Standard'; sc.eevee.taa_render_samples = 6; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.compression = 20; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.62, .66, .70, 1); cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; sc.render.resolution_x = sc.render.resolution_y = LADO
def caixa(n, c, tam, loc): bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = tam; o.location = loc; o.data.materials.append(plano(n, c)); return o
chao = caixa('chao', (.20, .22, .26, 1), (9, 9, .004), (0, 0, -.0045)); muro = caixa('muro', (.36, .32, .28, 1), (1.4, .05, 2.6), (0, 0, 0)); sela = caixa('sela', (.45, .30, .22, 1), (.34, .60, .40), (0, 0, 0)); faixas = [caixa('faixa', (.24, .21, .19, 1), (1.4, .05, .014), (0, 0, 0)) for _ in range(13)]
ids = [x for x in list(bpy.data.objects)+list(bpy.data.shape_keys) if x.animation_data and x.animation_data.nla_tracks]
for g in a[6:]:
    nome, _, ts = g.partition(':'); ex = EX.get(nome, {})
    for x in ids:
        x.animation_data.action = None
        for t in x.animation_data.nla_tracks: t.is_solo = False; t.mute = t.name.split('.')[0] != nome
    tr = next(t for x in ids for t in x.animation_data.nla_tracks if t.name.split('.')[0] == nome); I0 = round(tr.strips[0].frame_start); F = round(tr.strips[0].frame_end)-I0; qs = [round(float(t)*30) for t in ts.split(',')] if ts else list(range(0, F+(0 if ex.get('repete') else 1), PASSO)); pa = ex.get('parede'); bo = ex.get('borda'); sen = 'assento' in ex; muro.hide_render = pa is None; sela.hide_render = not sen; chao.hide_render = sen
    if pa is not None: muro.scale = (1.4, 1.2, bo) if bo else (1.4, .05, 2.6); muro.location = (0, pa+(.601 if bo else .026), bo/2 if bo else 1.3)
    if sen: sela.location = (0, 0, -.205)
    for k, f in enumerate(qs):
        f = min(f, F); sc.frame_set(f+I0); t = f/30; av = ex.get('avanco'); av = av[min(len(av)-1, f)] if av else 0; al = ex.get('altura'); al = al[min(len(al)-1, f)] if isinstance(al, list) else 0; rz = ex.get('raiz'); rz = rz[min(len(rz)-1, f)] if rz else (0, 0); arm.location = (0, av+rz[0], rz[1]+al); bpy.context.view_layer.update()
        for i, o in enumerate(faixas): o.hide_render = pa is None; o.location = (0, (pa or 0)+(.0005 if bo else .0245)+(.024 if bo else 0), ((i*.22-t*ex.get('sobe', 0)) % 2.64-.05) if not bo else (i*.22+.1 if i*.22+.1 < bo else -9))
        for q in GI:
            r = math.radians(q); e = math.radians(8); dv = Vector((math.sin(r)*math.cos(e), math.cos(r)*math.cos(e), math.sin(e))); c = Vector((0, arm.location.y*.9, .40 if sen else .92+arm.location.z*(.8 if bo else .55))); esc = 2.25 if not bo else 2.9
            if bo: c.z = 1.35; c.y = .3
            if os.environ.get('FACES'): c = arm.matrix_world@arm.pose.bones['Head'].head+Vector((0, 0, .09)); esc = float(os.environ['FACES']) if '.' in os.environ['FACES'] else .36
            cam.location = c+dv*6; cam.rotation_euler = dv.to_track_quat('Z', 'Y').to_euler(); cam.data.ortho_scale = esc; sc.render.filepath = f'{S}/{pre}_{nome}_{int(q)}_{k:03d}.png'; bpy.ops.render.render(write_still=True)
