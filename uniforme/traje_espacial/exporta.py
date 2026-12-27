"""Exporta o traje: python exporta.py nome
 saida/<nome>_traje.glb     so o traje, peca unica, no esqueleto do tamer e sem clipes; extras.esconde = malhas do tamer que somem (fica so o Rosto)
 saida/<nome>_vestido.glb   tamer ja vestido, com os clipes
Malhas do traje: Traje, Traje_cabelo e Traje_vidro (material transparente, sem contorno: desenhar por ultimo)."""
import sys, os, importlib.util, pickle, io; from traje import *; from PIL import Image
sp = importlib.util.spec_from_file_location('exporta_arm', os.path.join(AQ, '..', 'armaduras', 'exporta.py')); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E)
def transparente(g, nome, t): k = E.mat(g, nome, t); g.G['materials'][k].update(alphaMode='BLEND', doubleSided=False); return k
def rgba(a): b = io.BytesIO(); Image.fromarray(a, 'RGBA').save(b, 'PNG', optimize=True); return b.getvalue()
def enxuga(g):
    """apaga do arquivo vestido as malhas do uniforme que o traje esconde, com seus dados, materiais e texturas"""
    G = g.G; um = sorted({n['mesh'] for n in G['nodes'] if 'mesh' in n}); mm = {a: i for i, a in enumerate(um)}; G['meshes'] = [G['meshes'][i] for i in um]
    for n in G['nodes']:
        if 'mesh' in n: n['mesh'] = mm[n['mesh']]
    mt = sorted({p['material'] for m in G['meshes'] for p in m['primitives']}); mi = {a: i for i, a in enumerate(mt)}; G['materials'] = [G['materials'][i] for i in mt]
    for m in G['meshes']:
        for p in m['primitives']: p['material'] = mi[p['material']]
    refs = []; busca = lambda o: [refs.append((o, k)) if k.endswith('Texture') and isinstance(v, dict) else busca(v) for k, v in o.items()] if isinstance(o, dict) else [busca(v) for v in o] if isinstance(o, list) else None; busca(G['materials']); tx = sorted({o[k]['index'] for o, k in refs}); ti = {a: i for i, a in enumerate(tx)}
    for o, k in refs: o[k]['index'] = ti[o[k]['index']]
    G['textures'] = [G['textures'][i] for i in tx]; im = sorted({t['source'] for t in G['textures']}); ii = {a: i for i, a in enumerate(im)}; G['images'] = [G['images'][i] for i in im]
    for t in G['textures']: t['source'] = ii[t['source']]
    L = []                                               # (dono, chave) de cada leitor
    for m in G['meshes']:
        for p in m['primitives']: L += [(p['attributes'], k) for k in p['attributes']]+[(p, 'indices')]+[(q, k) for q in p.get('targets', []) for k in q]
    for s in G['skins']: L += [(s, 'inverseBindMatrices')] if 'inverseBindMatrices' in s else []
    for a in G.get('animations', []): L += [(s, k) for s in a['samplers'] for k in ('input', 'output')]
    ac = sorted({o[k] for o, k in L}); ai = {a: i for i, a in enumerate(ac)}
    for o, k in L: o[k] = ai[o[k]]
    G['accessors'] = [G['accessors'][i] for i in ac]; E.limpa(g)
def exporta(n):
    M = Molde(n); P = Pinta(M); m = forja(traje(M, P), M.D, P, 2048); d = pickle.load(open(f'{UN}/_dados/{n}.pkl', 'rb')); m['J'] = d['J']; g, ix = E.esqueleto(m, dict(traje='espacial', corpo=n, esconde=[q for q in E.PARTES]+['Cabelo'])); E.malha(g, ix, 'Traje', m, [np.arange(len(m['T']))], [E.mat(g, 'traje', E.material(g, 'traje', E.png(m['tex'])))])
    d['V'], d['W'] = cabelo(M, d); tp = np.array([d['tipos'][i] for i in d['TP']]); h = np.isin(tp, CABELO); com = (d['C'][d['T']] > 0).all(1); V, T = d['V'], d['T'][h]; N = np.zeros_like(V); f = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); [np.add.at(N, T[:, k], f) for k in range(3)]; x = np.linalg.norm(N, axis=1) > 1e-6; d['N'] = np.where((x & ((norma(N)*d['N']).sum(1) > -.2))[:, None], norma(N), d['N']); t = d['tex'][0]; z = t.shape[0]; mk = np.zeros((z, z), bool)
    for a in d['TU'][h]*z: x0, y0 = a.min(0).astype(int)-4; x1, y1 = a.max(0).astype(int)+5; mk[max(z-y1, 0):z-y0, max(x0, 0):x1] = True
    it = E.material(g, 'cabelo', E.png(np.where(mk[..., None], t, 40).astype(np.uint8))); E.malha(g, ix, 'Traje_cabelo', d, [np.nonzero(h & com)[0], np.nonzero(h & ~com)[0]], [E.mat(g, 'cabelo', it), E.mat(g, 'cabelo_sem_contorno', it)])
    v, te, td = vidro(M); a, b = textura_vidro(); E.malha(g, ix, 'Traje_vidro', v, [td, te], [transparente(g, 'vidro_fundo_sem_contorno', E.material(g, 'vidro_fundo', rgba(b))), transparente(g, 'vidro_sem_contorno', E.material(g, 'vidro', rgba(a)))])
    os.makedirs(f'{AQ}/saida', exist_ok=True); f, s = f'{AQ}/saida/{n}_traje.glb', f'{AQ}/saida/{n}_vestido.glb'; g.grava(f); tot = E.veste(n, [f], s); w = E.abre(s); enxuga(w); w.grava(s); print(n, 'traje', len(m['T'])+len(v['T']), 'triangulos; vestido', tot, '; KB', os.path.getsize(f)//1024, os.path.getsize(s)//1024)
if __name__ == '__main__': exporta(sys.argv[1])
