"""previa rapida ao lado da prancha, sem Blender. python ver.py nome corpo|cara|ang,cx,y0,y1,esc pasta"""
import sys, pickle, numpy as np
import medidas_g as mg, medidas, raster, prancha
from PIL import Image
n, q, S = sys.argv[1:4]; D = medidas.TODOS[n]; m = pickle.load(open(f'{mg.AQ}/_dados/{n}.pkl', 'rb')); m['CORM'] = {0: (1., .9, .85), 1: (.8, .95, .84)}; tex = m['tex']
def R(ang, cx, y0, y1, esc, W, malha=False): return Image.fromarray(raster.render(m, tex, ang, cx, D['sola']-(y0+y1)/2, esc, int(W*esc), int((y1-y0)*esc), contorno=0 if malha else 1.1, so_malha=malha))
def junta(I, col): w, h = I[0].size; O = Image.new('RGB', (w*col, h*-(-len(I)//col)), 'white'); [O.paste(i, (w*(k % col), h*(k//col))) for k, i in enumerate(I)]; return O
if q in ('corpo', 'malha'):
    I = []; W = 560
    for a, v in ((0, 'frente'), (45, 'meio'), (90, 'perfil'), (180, 'costas')): dx = 40 if v == 'perfil' else 0; I += [prancha.recorte(n, v, W/2, -30, 1000, .95), R(a, dx*0, -30, 1000, .95, W, q == 'malha')]
    junta(I, 4).save(f'{S}/v_{n}.png')
elif q == 'cara':
    y = D['rosto'][8][0]; b = (y-105, y+100); I = []
    for a, v in ((0, 'frente'), (45, 'meio'), (90, 'perfil'), (180, 'costas')): I += [prancha.recorte(n, v, 105, *b, 3), R(a, {90: 20, 45: 14}.get(a, 0), *b, 3, 210)]
    I = [i.resize((630, 615)) for i in I]; junta(I, 4).resize((2000, 976)).save(f'{S}/c_{n}.png')
else: ang, cx, y0, y1, e = [float(v) for v in q.split(',')]; R(ang, cx, y0, y1, e, (y1-y0)).save(f'{S}/z_{n}.png')
