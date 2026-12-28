"""As cinco pecas soltas, como no concept: python vitrine.py set nome saida.png"""
import sys, importlib, numpy as np; from forja import *; from PIL import Image
st, n, sai = sys.argv[1:4]; S = __import__('materiais').set_(st, 'liso' in sys.argv); M = Molde(n); I = []; L = 520
for q in ('capacete', 'peitoral', 'calca', 'luvas', 'botas'):
    P = S.Pinta(M); m = forja(S.PECAS[q](M, P), M.D, P, 1024 if q in ('peitoral', 'capacete') else 512); m['V'][:, 0] -= np.sign(m['V'][:, 0])*70*(q == 'luvas'); a, b = m['V'].min(0), m['V'].max(0); e = L*.86/max(b[2]-a[2], np.hypot(b[0]-a[0], b[1]-a[1])*.95); a_ = np.radians(28); c = (a+b)/2; m['CORM'] = {i: (.9, .92, 1.) for i in range(9)}
    r = raster.render(m, [m['tex'], m['tex']], 28 if q != 'luvas' else 12, 0, c[2], e, L, L, contorno=1.2); r = np.asarray(r); k = np.nonzero((r < 250).any(2).any(0))[0]; r = np.roll(r, L//2-(k[0]+k[-1])//2, 1); I.append(r)
Image.fromarray(np.concatenate(I, 1)).save(sai)
