"""Exporta um traje: python exporta.py traje nome        (trajes: mergulho, gelo, gelo_capuz, lava, lava_sem_capacete)
 saida/<traje>/<nome>_traje.glb     so o traje, peca unica, no esqueleto do tamer e sem clipes; extras.esconde = malhas do tamer que somem
 saida/<traje>/<nome>_vestido.glb   tamer ja vestido, com os clipes
Malhas: Traje; Traje_cabelo (so quando mascara, capuz ou capacete mexe no cabelo); Traje_vidro (transparente, sem contorno: desenhar por ultimo)."""
import sys, os, importlib, importlib.util, pickle; from comum import *
sp = importlib.util.spec_from_file_location('exporta_esp', os.path.join(AQ, '..', 'traje_espacial', 'exporta.py')); X = importlib.util.module_from_spec(sp); sp.loader.exec_module(X); E = X.E
def poe_cabelo(g, ix, S, M, d):
    d['V'], d['W'] = S.cabelo(M, d); tp = np.array([d['tipos'][i] for i in d['TP']]); h = np.isin(tp, CABELO); com = (d['C'][d['T']] > 0).all(1); V, T = d['V'], d['T'][h]; N = np.zeros_like(V); f = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); [np.add.at(N, T[:, k], f) for k in range(3)]; x = np.linalg.norm(N, axis=1) > 1e-6; d['N'] = np.where((x & ((norma(N)*d['N']).sum(1) > -.2))[:, None], norma(N), d['N']); t = d['tex'][0]; z = t.shape[0]; mk = np.zeros((z, z), bool)
    for a in d['TU'][h]*z: x0, y0 = a.min(0).astype(int)-4; x1, y1 = a.max(0).astype(int)+5; mk[max(z-y1, 0):z-y0, max(x0, 0):x1] = True
    it = E.material(g, 'cabelo', E.png(np.where(mk[..., None], t, 40).astype(np.uint8))); E.malha(g, ix, 'Traje_cabelo', d, [np.nonzero(h & com)[0], np.nonzero(h & ~com)[0]], [E.mat(g, 'cabelo', it), E.mat(g, 'cabelo_sem_contorno', it)])
def exporta(t, n):
    S = importlib.import_module(t); M = Molde(n); P = S.Pinta(M); m = forja(S.traje(M, P), M.D, P, 2048); d = pickle.load(open(f'{UN}/_dados/{n}.pkl', 'rb')); m['J'] = d['J']; cab, vid = hasattr(S, 'cabelo'), hasattr(S, 'vidro'); g, ix = E.esqueleto(m, dict(traje=t, corpo=n, esconde=[q for q in E.PARTES]+['Cabelo']*cab)); E.malha(g, ix, 'Traje', m, [np.arange(len(m['T']))], [E.mat(g, 'traje', E.material(g, 'traje', E.png(m['tex'])))]); nt = len(m['T'])
    if cab: poe_cabelo(g, ix, S, M, d)
    if vid: v, te, td, a, b = S.vidro(M); nt += len(v['T']); E.malha(g, ix, 'Traje_vidro', v, [td, te], [X.transparente(g, 'vidro_fundo_sem_contorno', E.material(g, 'vidro_fundo', X.rgba(b))), X.transparente(g, 'vidro_sem_contorno', E.material(g, 'vidro', X.rgba(a)))])
    os.makedirs(f'{AQ}/saida/{t}', exist_ok=True); f, s = f'{AQ}/saida/{t}/{n}_traje.glb', f'{AQ}/saida/{t}/{n}_vestido.glb'; g.grava(f); tot = E.veste(n, [f], s); w = E.abre(s); X.enxuga(w); w.grava(s); print(t, n, 'traje', nt, 'triangulos; vestido', tot, '; KB', os.path.getsize(f)//1024, os.path.getsize(s)//1024)
if __name__ == '__main__': exporta(*sys.argv[1:3])
