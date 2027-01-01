"""Mede os hibridos de combate direto do GLB, somando a curva de avanco. Rode de dentro de mascotes/:   python ferramentas/fluidez_fera.py 1099_veuprumo
deriva = quanto a pata plantada anda no mundo (cm; meta < 1 por cento da altura);  alcance = a perna nao chega ao apoio;  baixo = osso mais fundo no chao;  tranco = maior salto de giro entre quadros vizinhos (graus)
folga = distancia minima entre duas pecas (cm)"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluidez import le, clipe
PATAS = ('mao_E', 'mao_D', 'pe_E', 'pe_D')
def mede(n, pares=(('lamina', 'crina'), ('lamina', 'cabeca'), ('lamina', 'orelha_D'), ('carga', 'crina'), ('carga', 'pescoco'))):
    g, A = le(n); J = g['skins'][0]['joints']; N = [g['nodes'][i]['name'] for i in J]; at = g['meshes'][0]['primitives'][0]['attributes']; V = A(at['POSITION']); JJ, W = A(at['JOINTS_0']).astype(int), A(at['WEIGHTS_0']); D = JJ[np.arange(len(V)), W.argmax(1)]; ib = A(g['skins'][0]['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1); H = float(np.ptp(V[:, 1])); VH = np.c_[V, np.ones(len(V))]; E = json.load(open(f'dex/{n}_golpes.json', encoding='utf8')); R_ = {}
    from fluidez import clipe
    for a in g['animations']:
        nome = a['name']; t, Q, R, X = clipe(g, A, nome); T = len(t); M = np.stack([np.concatenate([np.einsum('tij,jk->tik', R[i], ib[k][:3, :3]), (np.einsum('tij,j->ti', R[i], ib[k][:3, 3]) + X[i])[..., None]], 2) for k, i in enumerate(J)], 1)
        y = sum(np.einsum('tvk,vk->tv', M[:, JJ[:, c], 1], VH) * W[:, c] for c in range(W.shape[1])); por = {N[k]: 100 * float(y[:, D == k].min()) for k in range(len(N)) if (D == k).any()}; fundo = sorted((v, k) for k, v in por.items() if v < -1.)
        c = E['clipes'].get(nome, {}); av = np.array(c.get('avanco', [[0, 0, 0]] * T), float); q = t * 30; av = np.stack([np.interp(q, np.arange(len(av)), a) for a in av.T], 1); der = {}
        if len(av) == T and 'voo_das_patas' in c:
            an = np.radians(av[:, 2]); co, si = np.cos(an), np.sin(an)
            for p in PATAS:
                k = N.index(p); S = VH[(D == k) & (V[:, 1] < .035)]; pl = np.ones(T, bool)
                for q0, q1 in c['voo_das_patas'][p]: pl &= ~((q > q0 - .01) & (q < q1 + .01)) if q0 < q1 else ((q < q0 + .01) & (q > q1 - .01))
                w = np.einsum('tk,k->t', M[:, k, 0], S.mean(0)), np.einsum('tk,k->t', M[:, k, 2], S.mean(0)); mx, mz = w[0] * co + w[1] * si + av[:, 0], -w[0] * si + w[1] * co + av[:, 1]; alt = np.einsum('tk,vk->tv', M[:, k, 1], S).min(1)
                i = 0; pior = (0., 0)
                while i < T:
                    if pl[i]:
                        j = i
                        while j + 1 < T and pl[j + 1]: j += 1
                        x = np.stack([mx[i:j + 1], mz[i:j + 1]], 1); dd = np.linalg.norm(x - np.median(x, 0), axis=1); z = dd.argmax(); pior = max(pior, (100 * float(dd[z]), i + int(z))); i = j + 1
                    else: i += 1
                der[p] = (*pior, 100 * float(alt[pl].max()) if pl.any() else 0.)
        qs = np.stack([Q[i] for i in J], 1); an = np.degrees(2 * np.arccos(np.clip(np.abs((qs[1:] * qs[:-1]).sum(-1)), 0, 1))); z = np.unravel_index(an.argmax(), an.shape); fo = {}
        for p, r in pares:
            if p in N and r in N and nome in ('espera', 'correr', 'freada', 'ataque', 'skill1', 'skill2', 'skill3', 'vitoria', 'natural', 'reacao', 'dano'):
                a_, b_ = N.index(p), N.index(r); ia, ib_ = np.flatnonzero(D == a_)[::4], np.flatnonzero(D == b_)[::5]
                d = min((float(np.linalg.norm((np.einsum('ik,vk->vi', M[h, a_], VH[ia]))[:, None] - np.einsum('ik,vk->vi', M[h, b_], VH[ib_])[None], axis=2).min()), h) for h in range(0, T, 3)); fo[f'{p}x{r}'] = (100 * d[0], d[1])
        R_[nome] = dict(deriva=der, fundo=fundo[:4], tranco=(float(an.max()), int(z[0]), N[z[1]]), folga=fo)
    return H, R_
if __name__ == '__main__':
    for n in sys.argv[1:]:
        H, R = mede(n.removesuffix('_vivo')); print(f'altura {H:.2f} m, meta de deriva {H:.1f} cm')
        for k, r in R.items():
            d = r['deriva']; print(f"{k:14s}", 'deriva ' + ' '.join(f"{p[0]}{p[-1]} {a:.1f}@{q}{'^%.0f' % h if h > 1.5 else ''}" for p, (a, q, h) in d.items()) if d else '', '| tranco %.0f@%d %s' % r['tranco'], '| fundo ' + ' '.join(f'{b} {v:.0f}' for v, b in r['fundo']) if r['fundo'] else '', '| ' + ' '.join(f'{p} {v:.0f}@{q}' for p, (v, q) in r['folga'].items()) if r['folga'] else '')
