"""Previa rapida, sem Blender (o vidro aparece so pelo lado de dentro, opaco): python previa.py nome saida.png [angulos] [zoom=y0,y1,escala] [malha]"""
import sys, pickle; from traje import *; import importlib.util; from PIL import Image
sp = importlib.util.spec_from_file_location('previa_arm', os.path.join(AQ, '..', 'armaduras', 'previa.py')); pv = importlib.util.module_from_spec(sp); sp.loader.exec_module(pv)
if __name__ == '__main__':
    n, sai = sys.argv[1:3]; an = [float(x) for x in (sys.argv[3] if len(sys.argv) > 3 and sys.argv[3][0].isdigit() else '0,45,90,180').split(',')]; M = Molde(n); P = Pinta(M); a = forja(traje(M, P), M.D, P, 2048); print(n, 'triangulos', len(a['T']), 'densidade', round(a['dens']['uniforme'], 2)); m = pickle.load(open(f'{UN}/_dados/{n}.pkl', 'rb')); m['V'] = cabelo(M, m)[0]
    v, te, td = vidro(M); g = dict(V=v['V'], N=v['N'], C=np.zeros(len(v['V'])), T=v['T'][td], TU=v['TU'][td], tex=np.full((8, 8, 3), (108, 200, 220), np.uint8)); r, tex = pv.junta(m, [a, g], {x for q in pv.ESCONDE.values() for x in q}); y0, y1, e = 30, 1010, 1.; W, H = 560, 1060; z = [q for q in sys.argv if q.startswith('zoom=')]
    if z: y0, y1, e = [float(q) for q in z[0][5:].split(',')]; W = H = int((y1-y0)*e)
    Image.fromarray(np.concatenate([raster.render(r, tex, q, 0, M.D['sola']-(y0+y1)/2, e, W, H, contorno=1.2, so_malha='malha' in sys.argv) for q in an], 1)).save(sai)
