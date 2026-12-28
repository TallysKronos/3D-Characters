"""Previa rapida, sem Blender: python previa.py traje nome saida.png [angulos] [zoom=y0,y1,escala] [malha]. O vidro aparece so pelo lado de dentro, opaco"""
import sys, pickle, importlib, importlib.util; from comum import *; from PIL import Image
sp = importlib.util.spec_from_file_location('previa_arm', os.path.join(AQ, '..', 'armaduras', 'previa.py')); pv = importlib.util.module_from_spec(sp); sp.loader.exec_module(pv)
if __name__ == '__main__':
    t, n, sai = sys.argv[1:4]; S = importlib.import_module(t); an = [float(x) for x in (sys.argv[4] if len(sys.argv) > 4 and sys.argv[4][0].isdigit() else '0,45,90,180').split(',')]; M = Molde(n); P = S.Pinta(M); L = S.traje(M, P); falta = {p.tipo for p in L if not hasattr(P, 'p_'+p.tipo)}; assert not falta, falta; a = forja(L, M.D, P, 2048); print(t, n, 'triangulos', len(a['T']), 'densidade', round(a['dens']['uniforme'], 2)); m = pickle.load(open(f'{UN}/_dados/{n}.pkl', 'rb')); g = []
    if hasattr(S, 'cabelo'): m['V'] = S.cabelo(M, m)[0]
    if hasattr(S, 'vidro') and 'semvidro' not in sys.argv: v, te, td, ta, tb = S.vidro(M); g = [dict(V=v['V'], N=v['N'], C=np.zeros(len(v['V'])), T=v['T'][td], TU=v['TU'][td], tex=np.full((8, 8, 3), tb[0, 0, :3], np.uint8))]
    r, tex = pv.junta(m, [a]+g, {x for q in pv.ESCONDE.values() for x in q}); y0, y1, e = 30, 1010, 1.; W, H = 560, 1060; z = [q for q in sys.argv if q.startswith('zoom=')]
    if z: y0, y1, e = [float(q) for q in z[0][5:].split(',')]; W = H = int((y1-y0)*e)
    Image.fromarray(np.concatenate([raster.render(r, tex, q, 0, M.D['sola']-(y0+y1)/2, e, W, H, contorno=1.2, so_malha='malha' in sys.argv) for q in an], 1)).save(sai)
