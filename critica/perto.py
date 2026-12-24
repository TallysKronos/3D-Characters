# closes do rosto a partir de cabeca_v6.blend. Uso: blender -b cabeca_v6.blend --python critica/perto.py -- grupo saida
import bpy, math, sys, os, json
G, OUTN = sys.argv[-2:]; S = bpy.context.scene; piv, sun, cam = (bpy.data.objects[n] for n in ('Pivo', 'Sol', 'Camera')); ctl = bpy.data.objects['Controles']
if ctl.animation_data: ctl.animation_data.action = None
S.eevee.taa_render_samples = 32; S.render.resolution_x = S.render.resolution_y = 600; PR = json.loads(ctl['PRESETS'])
def pose(k):
    for n in list(ctl.keys()):
        if isinstance(ctl[n], float): ctl[n] = float(k.get(n, 0))
    ctl.update_tag(); bpy.context.view_layer.update()
def r(n, yaw, cx, cz, esc, sol=None):
    piv.rotation_euler = (0, 0, math.radians(yaw)); cam.data.ortho_scale = esc; cam.location.x = cx; cam.location.z = cz
    sun.rotation_euler = (math.radians(50), 0, math.radians((yaw-15) if sol is None else sol)); S.render.filepath = os.path.abspath(f'critica/_{OUTN}_{G}_{n}.png'); bpy.ops.render.render(write_still=True)
if G == 'olhos':
    pose({}); r('0', 0, 0, .05, 1.7); r('45', 45, -.45, .0, 1.1); r('m45', -45, .45, .0, 1.1); r('90', 90, -.6, -.35, 1.3)
else:
    for i, (k, y) in enumerate((({'jawOpen': 1}, 90), ({'jawOpen': 1}, 65), ({'fala_O': 1}, 90), (PR['alegria'], 90))): pose(k); r(str(i), y, -.72 if y == 90 else -.55, -.62, .9)
