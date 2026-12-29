"""Previa sem Blender: python previa.py set nome saida.png [pecas separadas por virgula] [angulos]   -> tamer na pose da prancha com as pecas vestidas"""
import sys, pickle, importlib, numpy as np; from forja import *; from PIL import Image
ESCONDE = dict(capacete=(), peitoral=('casaco', 'forro', 'manga', 'punho', 'cinto', 'pelo', 'faixa', 'dragona', 'insignia', 'puxador', 'bolsa', 'aba', 'botaob', 'aro', 'lente', 'tira'), calca=('bacia', 'perna', 'joelheira'), luvas=('mao', 'punho'), botas=('bota', 'sola'))
def junta(m, ms, some):
    """corpo sem as partes escondidas + pecas, cada uma com a sua textura"""
    nm = np.array([q[:-2] if q.endswith('_e') else q for q in m['nomes']]); k = ~np.isin(nm[m['TP']], list(some)); r = dict(V=[m['V']], N=[m['N']], C=[m['C']], T=[m['T'][k]], TU=[m['TU'][k]], TM=[m['TM'][k]]); b = len(m['V']); tex = list(m['tex'])
    for q in ms: r['V'].append(q['V']); r['N'].append(q['N']); r['C'].append(q['C']); r['T'].append(q['T']+b); r['TU'].append(q['TU']); r['TM'].append(np.full(len(q['T']), len(tex))); tex.append(q['tex']); b += len(q['V'])
    r = {x: np.concatenate(v) for x, v in r.items()}; r['CORM'] = {i: (.9, .92, 1.) for i in range(9)}; return r, tex
if __name__ == '__main__':
    st, n, sai = sys.argv[1:4]; S = __import__('materiais').set_(st, 'liso' in sys.argv); q = sys.argv[4].split(',') if len(sys.argv) > 4 and sys.argv[4] != '-' else list(S.PECAS); an = [float(x) for x in (sys.argv[5] if len(sys.argv) > 5 else '0,45,90,180').split(',')]; M = Molde(n); P = S.Pinta(M); ms = []
    for x in q: a = forja(S.PECAS[x](M, P), M.D, P, {**dict(peitoral=1024, capacete=1024), **getattr(S, "TEX", {})}.get(x, 512)); ms.append(a); print(n, x, 'triangulos', len(a['T']), 'densidade', round(a['dens']['uniforme'], 2))
    m = pickle.load(open(f'{UN}/_dados/{n}.pkl', 'rb')); m['V'] = (getattr(S, 'cabelo', getattr(S, 'cabelo_do_elmo', None))(M, m)[0]) if 'capacete' in q else m['V']; r, tex = junta(m, ms, {y for x in q for y in (('mao',) if x == 'luvas' and hasattr(S, 'ESCONDE') else ESCONDE[x])}); W, H, e = 560, 1060, 1.; so = 'malha' in sys.argv; y0, y1 = (30, 1010); z = [a for a in sys.argv if a.startswith('zoom=')]
    if z: y0, y1, e = [float(v) for v in z[0][5:].split(',')]; W = H = int((y1-y0)*e)
    Image.fromarray(np.concatenate([raster.render(r, tex, a, 0, M.D['sola']-(y0+y1)/2, e, W, H, contorno=1.2, so_malha=so) for a in an], 1)).save(sai)
