"""python ver.py nome cara|corpo|malha pasta  -> previa rapida ao lado da prancha, sem Blender"""
import sys, pickle, medidas, previa, raster, numpy as np
from PIL import Image
n, q, S = sys.argv[1:4]; D = medidas.TODOS[n]; m = pickle.load(open(f'_dados/{n}.pkl', 'rb')); tex = m['tex']; m['CORM'] = {0: (1., .9, .85), 1: (.8, .95, .84)}
if q in ('corpo', 'malha'): previa.tres(m, D, tex, 1.0, W=490 if n == 'robusto' else 430, so=q == 'malha', contorno=0 if q == 'malha' else 1.2).save(f'{S}/v_{n}.png')
elif q == 'cara':
    b = [D['rosto'][8][0]-145, D['rosto'][8][0]+85]; I = []; V = lambda g, dx: Image.fromarray(raster.render(m, tex, g, dx, D['sola']-(b[0]+b[1])/2, 3, 720, 690, contorno=1.0))
    for ang, x in ((0, D['cx']), (90, D['sy'])): dx = 15 if ang == 90 else 0; I += [previa.prancha(D, (x-120+dx, b[0], x+120+dx, b[1]), 3), V(ang, dx)]
    I += [V(g, 0) for g in (25, 45, -45, -140)]; O = Image.new('RGB', (720*4, 1380)); [O.paste(i, (720*(q % 4), 690*(q//4))) for q, i in enumerate(I)]; O.resize((2000, 958)).save(f'{S}/c_{n}.png')
else:
    ang, cx, y0, y1, e = [float(v) for v in q.split(',')]; H = int((y1-y0)*e); Image.fromarray(raster.render(m, tex, ang, cx, D['sola']-(y0+y1)/2, e, H, H, contorno=1.0)).save(f'{S}/z_{n}.png')
