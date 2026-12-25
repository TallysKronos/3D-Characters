"""Folhas animadas do idle e do walk dos 15 NPCs, vistas no Blender. uso: BLENDER=caminho python npcs/filme.py pasta_temp   -> npcs/provas/idle.gif e walk.gif (no maximo 3 Blenders por vez)"""
import os, sys, json, struct, subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); TMP = sys.argv[1]; N = 'aquarintore vaelith pyrak kharven sylvara iskarel voltrix nocthar auralis nexaris luma rui locutor marta filha'.split(); L = 330; VAI = 2.3; px = L/VAI; CX, CY = 188, 296; FPS = dict(idle=10, walk=20); GI = dict(idle=18, walk=50)
def dura(n):
    b = open(f'{A}/animados/{n}.glb', 'rb').read(); j = json.loads(b[20:20+struct.unpack('<I', b[12:16])[0]]); return {a['name']: max(j['accessors'][s['input']]['max'][0] for s in a['samplers']) for a in j['animations']}
def um(k):
    n, c = k; d = dura(n)[c]; m = round(d*FPS[c]); o = f'{TMP}/f_{n}_{c}.png'; r = subprocess.run([os.environ['BLENDER'], '-b', '--factory-startup', '--python', f'{A}/../leve/ver_anim.py', '--', f'{A}/animados/{n}.glb', f'{TMP}/f_{n}_{c}', o, str(GI[c]), c+':'+','.join('%.4f' % (i*d/m) for i in range(m))], capture_output=True, text=True, env=dict(os.environ, VAI=str(VAI), LADO=str(L)))
    assert 'Traceback' not in r.stdout+r.stderr, (n, (r.stdout+r.stderr)[-500:]); q = Image.open(o).convert('RGB'); y1 = int(L/2+(.72+.10)*px); return k, [q.crop((i*L+(L-CX)//2, y1-CY+8, i*L+(L-CX)//2+CX, y1+8)) for i in range(m)]
with ThreadPoolExecutor(3) as ex: F = dict(ex.map(um, [(n, c) for c in ('walk', 'idle') for n in N]))
for c, seg in (('idle', 8), ('walk', 4)):
    q = []
    for t in range(seg*FPS[c]):
        o = Image.new('RGB', (CX*5, CY*3))
        for i, n in enumerate(N): f = F[n, c]; o.paste(f[t % len(f)], (i % 5*CX, i//5*CY))
        q.append(o)
    pal = q[0].quantize(255); q = [x.quantize(palette=pal, dither=0) for x in q]; q[0].save(f'{A}/provas/{c}.gif', save_all=True, append_images=q[1:], duration=1000//FPS[c], loop=0); print(c, len(q), os.path.getsize(f'{A}/provas/{c}.gif')//1024, 'KB')
