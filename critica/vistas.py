# renders de analise a partir de cabeca_v6.blend (nao altera o modelo). Uso: blender -b cabeca_v6.blend --python critica/vistas.py -- grupo
import bpy, math, sys, os
G = sys.argv[-1]; S = bpy.context.scene; O = os.path.abspath('critica'); piv, sun, cam = (bpy.data.objects[n] for n in ('Pivo', 'Sol', 'Camera')); ctl = bpy.data.objects['Controles']
if ctl.animation_data: ctl.animation_data.action = None
for k in list(ctl.keys()):
    if isinstance(ctl[k], float): ctl[k] = 0.
ctl.update_tag(); S.eevee.taa_render_samples = 32; S.render.film_transparent = True
bg = next(x for x in S.world.node_tree.nodes if x.type == 'BACKGROUND'); bg.inputs[0].default_value = (0, 0, 0, 1)
def r(n, yaw, pitch=0, sol=(30, 50), res=1000, esc=3.4, dz=.12):
    S.render.resolution_x = S.render.resolution_y = res; piv.rotation_euler = (math.radians(-pitch), 0, math.radians(yaw)); cam.data.ortho_scale = esc; cam.location.z = dz
    sun.rotation_euler = (math.radians(sol[1]), 0, math.radians(sol[0])); S.render.filepath = f'{O}/_{n}.png'; bpy.ops.render.render(write_still=True)
if G == 'vistas':
    for n, y in (('0', 0), ('45', 45), ('90', 90), ('180', 180), ('m45', -45)): r(n, y, 0, (y*1.+20, 50))
elif G == 'luz':
    for n, s in (('l_frente', (0, 45)), ('l_esq', (-70, 55)), ('l_dir', (70, 55)), ('l_topo', (0, 8)), ('l_tras', (180, 60))): r(n, 0, 0, s, 600)
    r('close_rosto', 25, 0, (30, 50), 1000, 1.5, -.1); r('close_topo', 30, 12, (30, 50), 1000, 1.7, 1.0); r('close_orelha', 70, 0, (60, 50), 1000, 1.5, -.1)
else:
    m = bpy.data.materials.new('sil'); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); e = n.nodes.new('ShaderNodeEmission'); o = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0], o.inputs[0]); wire = G == 'malha'
    if wire:
        w = n.nodes.new('ShaderNodeWireframe'); w.use_pixel_size = True; w.inputs[0].default_value = 1.1; x = n.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = (.75, .78, .85, 1); x.inputs[7].default_value = (.02, .03, .12, 1); n.links.new(w.outputs[0], x.inputs[0]); n.links.new(x.outputs[2], e.inputs[0])
    else: e.inputs[0].default_value = (.01, .01, .02, 1)
    for ob in S.objects:
        if ob.type == 'MESH':
            for md in list(ob.modifiers): ob.modifiers.remove(md)
            if ob.name.startswith(('Cabeca', 'Orelha', 'Cabelo', 'Touca', 'Casco', 'Forro')):
                for i in range(len(ob.data.materials)): ob.data.materials[i] = m
            elif not wire: ob.hide_render = not ob.name.startswith('Cilio')
            if not wire:
                for i in range(len(ob.data.materials)): ob.data.materials[i] = m
    for n_, y in ((('w0', 0), ('w90', 90)) if wire else (('s0', 0), ('s45', 45), ('s90', 90), ('s180', 180))): r(n_, y, 0, (30, 50), 1000 if wire else 600)
