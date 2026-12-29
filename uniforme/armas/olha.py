"""Previa sem Blender: python olha.py modulo saida.png [filtro] [angulos]   -> cada arma na inclinacao do desenho, ao lado do recorte da prancha"""
import sys, importlib; from oficina import *; from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def quadro(a):
    mod, nome, an, l = a; s = getattr(importlib.import_module(mod), nome)(); m = s.monta(); V = m['V']; o = []; L = 360; q = V[:, [0, 2]]; e = L*.92/np.ptp(V, axis=0).max()
    for g in an: c = (V.min(0)+V.max(0))/2; r = np.radians(g); mm = dict(m, V=V-c); o.append(raster.render(mm, [m['tex']]*3, g, 0, 0, e, L if s.tipo != 'espada' else 230, L, contorno=1.1/e**.5))
    return nome, len(m['T']), round(m['dens']['uniforme'], 2), np.concatenate(o, 1)
if __name__ == '__main__':
    mod, sai = sys.argv[1:3]; fi = sys.argv[3] if len(sys.argv) > 3 else ''; an = [float(x) for x in (sys.argv[4] if len(sys.argv) > 4 else '0,50,90,180').split(',')]; S = importlib.import_module(mod); F = [f.__name__ for f in S.ARMAS if fi in f.__name__]
    with ProcessPoolExecutor(5) as ex: R = list(ex.map(quadro, [(mod, n, an, i//3) for i, n in enumerate(F)]))
    for n, t, d, _ in R: print(n, t, 'triangulos, densidade', d)
    li = [np.concatenate([x[3] for x in R[i:i+3]], 1) for i in range(0, len(R), 3)]; w = max(x.shape[1] for x in li); Image.fromarray(np.concatenate([np.pad(x, ((0, 0), (0, w-x.shape[1]), (0, 0)), constant_values=255) for x in li])).save(sai)
