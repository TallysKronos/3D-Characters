"""Capacetes, trajes e fantasias com um cabelo a mais (cabelos.py). As pecas prontas nao mudam: cada arquivo novo e a peca aprovada, lida do proprio .glb, so com a malha de cabelo trocada.
uso: python cabelos_pecas.py repicado base | armaduras [set ...] | trajes [traje ...] | fantasias
 saida/cabelos/repicado/base.glb                       tamer dividido em malhas, para usar com as armaduras
 saida/cabelos/repicado/armaduras/<set>_capacete.glb   no lugar de armaduras/saida/<set>/<tamer>/capacete.glb
 saida/cabelos/repicado/trajes/<traje>_traje.glb e _vestido.glb
 animados/fantasias/<tamer>_<look>_<capuz|chapeu|mascara>_repicado.glb"""
import sys, os, pickle, importlib.util, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/'); sys.path.insert(0, AQ); from cabelos import LISTA
def mod(pasta, nome, como):
    sys.path.insert(0, f'{AQ}/{pasta}'); sp = importlib.util.spec_from_file_location(como, f'{AQ}/{pasta}/{nome}.py'); m = importlib.util.module_from_spec(sp); sys.modules[como] = m; sp.loader.exec_module(m); return m
def dados(q): return pickle.load(open(f'{AQ}/_dados/{LISTA[q]}_{q}.pkl', 'rb'))
def troca(E, f, d, malha, sai):
    """f com a malha de cabelo refeita a partir de d (V e W ja arrumados para a peca); o resto do arquivo segue como esta"""
    CAB = E.CABELO; g = E.abre(f); G = g.G; ix = {G['nodes'][j]['name']: j for j in G['skins'][0]['joints']}; i = next(k for k, m in enumerate(G['meshes']) if m['name'] == malha); no = next(k for k, n in enumerate(G['nodes']) if n.get('mesh') == i); velhos = [p['material'] for p in G['meshes'][i]['primitives']]; tv = G['materials'][velhos[0]]['pbrMetallicRoughness']['baseColorTexture']['index']
    tp = np.array([d['tipos'][k] for k in d['TP']]); h = np.isin(tp, CAB); com = (d['C'][d['T']] > 0).all(1); V, T = d['V'], d['T'][h]; N = np.zeros_like(V); n = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); [np.add.at(N, T[:, k], n) for k in range(3)]; x = np.linalg.norm(N, axis=1) > 1e-6; d['N'] = np.where((x & ((E.norma(N)*d['N']).sum(1) > -.2))[:, None], E.norma(N), d['N'])
    t = d['tex'][0]; z = t.shape[0]; mk = np.zeros((z, z), bool)
    for a in d['TU'][h]*z: x0, y0 = a.min(0).astype(int)-4; x1, y1 = a.max(0).astype(int)+5; mk[max(z-y1, 0):z-y0, max(x0, 0):x1] = True
    G['images'][G['textures'][tv]['source']]['bufferView'] = g.vista(E.png(np.where(mk[..., None], t, 40).astype(np.uint8))); assert com[h].all()
    E.malha(g, ix, malha, d, [np.nonzero(h)[0]], [velhos[0]]); G['meshes'][i] = G['meshes'].pop(); G['nodes'].pop(); G['scenes'][0]['nodes'].pop(); assert G['nodes'][no]['mesh'] == i; os.makedirs(os.path.dirname(sai), exist_ok=True); return g
LIVRE = ('aurorastro', 'bradamara', 'fedim', 'lupregente', 'rabbito', 'velocista', 'vitarraia', 'vespardo', 'noveloz', 'chaspiral')     # tiaras, arcos e capuzes largos: o cabelo fica por fora ou solto dentro
def raios(T, c, r, longe=False):
    """distancia de c, em cada rumo r, ate a malha T (a mais perto ou a mais longe); inf ou 0 onde nao bate"""
    a, u, v = T[:, 0]-c, T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]; o = np.full(len(r), 0. if longe else np.inf); w = np.cross(-a, u); vw = (v*w).sum(1)
    for i in range(0, len(r), 200):
        R = r[i:i+200]; h = np.cross(R[:, None], v[None]); q = (u*h).sum(2); q = np.where(abs(q) < 1e-9, 1e-9, q); x = (-a*h).sum(2)/q; y = R@w.T/q; t = vw/q; b = (x > -1e-5) & (y > -1e-5) & (x+y < 1+1e-5) & (t > 5); o[i:i+200] = np.where(b, t, 0).max(1) if longe else np.where(b, t, np.inf).min(1)
    return o
def assenta_franja(E, f, d, fora=5., dentro=2.):
    """a franja nova e mais alta que a de sempre e furava a beira do elmo: onde o elmo cobre, ela cabe por baixo dele; onde nao cobre, fica rente a testa. As camadas guardam a ordem entre si"""
    import vrm; g = E.abre(f); G = g.G; TE = []
    for m in G['meshes']:
        if m['name'].endswith('_cabelo'): continue
        for p in m['primitives']:
            J = E.dado(g, p['indices']).reshape(-1, 3); TE.append((E.dado(g, p['attributes']['POSITION'])/vrm.K@vrm.EIX)[J])     # pontos do glb de volta para a prancha
    TE = np.vstack(TE); tp = np.array([d['tipos'][k] for k in d['TP']]); V = d['V']; c = np.array([0, 5., 812.]); hc = np.isin(tp, E.CABELO); az = np.radians(np.arange(-120, 121, 3.)); el = np.radians(np.arange(-36, 91, 3.)); A, B = np.meshgrid(az, el, indexing='ij'); r = np.stack([np.sin(A)*np.cos(B), -np.cos(A)*np.cos(B), np.sin(B)], -1).reshape(-1, 3)
    pe = raios(V[d['T'][tp == 'pele']], c, r, True).reshape(A.shape); pe = np.where(pe > 0, pe, 60.); ro = raios(V[d['T'][hc]], c, r, True).reshape(A.shape); ca = raios(TE, c, r).reshape(A.shape); ca = np.where(ca < pe+42, ca, np.inf)
    lim = np.where(np.isfinite(ca), np.clip(ca-dentro-pe, .8, 99), fora); viz = lambda X, op: op(np.stack([np.roll(np.pad(X, 1, 'edge'), (i, j), (0, 1))[1:-1, 1:-1] for i in (-1, 0, 1) for j in (-1, 0, 1)]), 0)
    lim = viz(viz(lim, np.min), np.mean); mx = viz(np.maximum(ro-pe, 0), np.max); k = np.minimum(1, lim/np.maximum(mx, .1))
    h = np.unique(d['T'][hc]); a = V[h]-c; D = np.linalg.norm(a, axis=1); q = a/D[:, None]; fa = (np.degrees(np.arctan2(q[:, 0], -q[:, 1]))+120)/3; fe = (np.degrees(np.arcsin(q[:, 2]))+36)/3; ok = (fa >= 0) & (fa <= 80) & (fe >= 0); i, j = np.clip(fa.astype(int), 0, 79), np.clip(fe.astype(int), 0, 41); x, y = np.clip(fa-i, 0, 1), np.clip(fe-j, 0, 1)
    bi = lambda X: X[i, j]*(1-x)*(1-y)+X[i+1, j]*x*(1-y)+X[i, j+1]*(1-x)*y+X[i+1, j+1]*x*y; P, K_ = bi(pe), bi(k); novo = np.where(D > P, P+(D-P)*K_, D); peso = np.clip((115-abs(fa*3-120))/35, 0, 1)*ok; V = V.copy(); V[h] = c+q*(D+(novo-D)*peso)[:, None]; d['V'] = V
def sem_boina(S, M, d):
    """mergulho: acima da tira o cabelo comprido abria como uma boina; agora ele sobe mais rente"""
    md = S.Mascara(M).m; h, _ = S.so_cabelo(d); V = d['V'].copy(); o = md.h(0, 190, 620); a = V[h]-o; R0 = np.hypot(a[:, 0], a[:, 1]); az = np.degrees(np.arctan2(a[:, 0], -a[:, 1])); l = M.linha(md.H(190)); th = np.arange(0, 361, 10.); R = np.array([np.hypot(*((M.cabeca(t if t <= 180 else t-360, l, 1.)-o)[:2]))+S.tira_e(t, M) for t in th]); z = a[:, 2]; lim = np.interp(az % 360, th, R)-2+np.maximum(z-13, 0)*.55; w = np.clip((abs(az)-50)/30, 0, 1)*(z > 13); f = 1+(np.minimum(1, (lim+.25*np.maximum(R0-lim, 0))/np.maximum(R0, 1))-1)*w; V[h, :2] = o[:2]+a[:, :2]*f[:, None]; d['V'] = V
def ajusta(E, f, st, d):
    if st == 'vitarraia': assenta_franja(E, f, d, 99., 3.)        # so a parte sob a joia recua
    elif st not in LIVRE: assenta_franja(E, f, d)
    if st == 'ferruguelra':                                       # elmo aberto em cima: o topo nao abre para os lados
        h = np.unique(d['T'][np.isin([d['tipos'][k] for k in d['TP']], E.CABELO)]); V = d['V'] = d['V'].copy(); a = V[h, :2]-[0, 14]; R = np.maximum(np.hypot(*a.T), 1); w = np.clip((V[h, 2]-850)/12, 0, 1)*np.clip((V[h, 1]-5)/30, 0, 1); V[h, :2] = [0, 14]+a*(1+(np.where(R > 54, 54+.3*(R-54), R)/R-1)*w)[:, None]
def enxuto(X, g, sai): X.enxuga(g); g.grava(sai)
def base(q):
    n = LISTA[q]; E = mod('armaduras', 'exporta', 'exp_arm'); import vrm; abre, cons = E.abre, vrm.constroi; r = dados(q); pt = f'{AQ}/saida/cabelos/{q}'; os.makedirs(pt, exist_ok=True)
    E.abre = lambda f: abre(f'{AQ}/animados/cabelos/{n}_{q}.glb'); vrm.constroi = lambda *a, **k: (None, dict(m=r)); os.makedirs(f'{pt}/_t', exist_ok=True); E.AQ = f'{pt}/_t'; f = E.base(n); os.replace(f, f'{pt}/base.glb'); os.removedirs(f'{pt}/_t/saida/base'); E.abre, vrm.constroi = abre, cons; print('base', os.path.getsize(f'{pt}/base.glb')//1024, 'KB')
def armaduras(q, sets):
    n = LISTA[q]; E = mod('armaduras', 'exporta', 'exp_arm'); X = mod('traje_espacial', 'exporta', 'exp_esp'); M = E.Molde(n); todos = sorted(x for x in os.listdir(f'{AQ}/armaduras/saida') if os.path.exists(f'{AQ}/armaduras/saida/{x}/{n}/capacete.glb')); os.chdir(f'{AQ}/armaduras')
    for st in sets or todos:
        S = __import__('materiais').set_(st, False); d = dados(q); d['V'], d['W'] = (getattr(S, 'cabelo', None) or S.cabelo_do_elmo)(M, d); ajusta(E, f'{AQ}/armaduras/saida/{st}/{n}/capacete.glb', st, d); sai = f'{AQ}/saida/cabelos/{q}/armaduras/{st}_capacete.glb'; g = troca(E, f'{AQ}/armaduras/saida/{st}/{n}/capacete.glb', d, f'{st}_cabelo', sai); enxuto(X, g, sai); print(st, os.path.getsize(sai)//1024, 'KB', flush=True)
def trajes(q, quais):
    n = LISTA[q]; X = mod('traje_espacial', 'exporta', 'exp_esp'); E = X.E; abre = E.abre; pt = f'{AQ}/saida/cabelos/{q}'; E.abre = lambda f: abre(f'{pt}/base.glb' if f.endswith(f'saida/base/{n}.glb') else f)
    for t in quais or ('espacial', 'mergulho', 'gelo', 'gelo_capuz', 'lava', 'lava_sem_capacete'):
        f = f'{AQ}/traje_espacial/saida/{n}_traje.glb' if t == 'espacial' else f'{AQ}/trajes/saida/{t}/{n}_traje.glb'
        if t == 'espacial': S = X
        else: S = mod('trajes', t, t)
        if hasattr(S, 'cabelo'): d = dados(q); M = S.Molde(n); d['V'], d['W'] = S.cabelo(M, d); t == 'mergulho' and sem_boina(S, M, d); sai = f'{pt}/trajes/{t}_traje.glb'; g = troca(E, f, d, 'Traje_cabelo', sai); enxuto(X, g, sai); f = sai
        s = f'{pt}/trajes/{t}_vestido.glb'; os.makedirs(f'{pt}/trajes', exist_ok=True); tot = E.veste(n, [f], s); w = abre(s); enxuto(X, w, s); print(t, tot, 'triangulos vestido', os.path.getsize(s)//1024, 'KB', flush=True)
def fantasias(q, looks):
    """roda fantasias.py e anima_fantasias.py numa pasta de passagem, para nao tocar nos arquivos prontos"""
    import shutil, vrm, cabelos, fantasias as F, anima_fantasias as N
    n = LISTA[q]; cons = vrm.constroi; r0 = dados(q)
    for l in looks or F.LOOKS:
        t = f'{AQ}/_dados/passagem_{q}_{l}'; [os.makedirs(f'{t}/{x}', exist_ok=True) for x in ('_dados', f'saida/{n}')]; shutil.copy(r0['png']['cabeca'], f'{t}/saida/{n}/{n}_cabeca.png'); F.AQ = N.AQ = t; od = cons(n)[1]['ordem']; fim = pickle.load(open(f'{AQ}/_dados/{n}_final.pkl', 'rb')); pickle.dump({c: (T, cabelos.mais_solto(q, od, Q), *z) for c, (T, Q, *z) in fim.items()}, open(f'{t}/_dados/{n}_final.pkl', 'wb'))
        vrm.constroi = lambda nome, assada=False, denso=False, ajeita=None, dd=None: cons(nome, assada, denso, ajeita, dd or dados(q))
        for v in F.LOOKS[l]: F.monta(n, l, v); N.anima(n, l, v); os.replace(f'{t}/animados/fantasias/{n}_{l}_{v}.glb', f'{AQ}/animados/fantasias/{n}_{l}_{v}_{q}.glb'); os.replace(f'{t}/saida/fantasias/{n}_{l}_{v}.vrm', f'{AQ}/saida/fantasias/{n}_{l}_{v}_{q}.vrm')
        vrm.constroi = cons; shutil.rmtree(t)
if __name__ == '__main__':
    q, o, *a = sys.argv[1:]; base(q) if o == 'base' else globals()[o](q, a)
