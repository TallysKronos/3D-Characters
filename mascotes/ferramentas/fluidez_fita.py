"""Mede o andar das fitas direto do GLB, com as metas de tecnicas/FITA.md. Rode de dentro de mascotes/:
    python ferramentas/fluidez_fita.py 1075_fitim 1076_fiapoente ...
emenda, tranco = os mesmos de fluidez.py (o tranco nao conta as pontas do laco, que sao linha solta)
apoio   = parte do ciclo em que cada apoio fica no chao (ate 1% da altura);  desliza = quanto o apoio plantado foge da velocidade do chao (cm por quadro, pior quadro)
no ar   = parte do ciclo sem nenhum apoio (andar de cobra: 0)
estica  = maior mudanca de tamanho de um pedaco da fita em qualquer clipe (%);  abre = maior vao no fecho do aro (cm)
cabeca  = giro da cabeca acordada no andar (graus, de ponta a ponta) e quanto ela sobe e desce (% da altura)
onda    = na espera, atraso de cada junta em relacao a anterior, em fracao do ciclo (> 0 = a onda corre pela fita)"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluidez import le, clipe, mede
AP = {'fitim': ('quadril', 'rolo'), 'fiapoente': ('quadril', 'cabeca2'), 'lacanoite': ('ar1_E', 'ar1_D'), 'equinoxia': ('ba1_E', 'ba1_D')}; FECHO = {'lacanoite': [('ar5_D', 'no')], 'equinoxia': [('ba5_D', 'no'), ('ci4_D', 'nuca')]}; ONDA = {'lacanoite': [f'ar{i}_E' for i in range(1, 6)], 'equinoxia': [f'ba{i}_E' for i in range(1, 6)]}
def fita(n):
    o = mede(n); g, A = le(n); q = n.split('_')[1]; nm = {x['name']: i for i, x in enumerate(g['nodes'])}; J = g['skins'][0]['joints']; at = g['meshes'][0]['primitives'][0]['attributes']; V = A(at['POSITION']); D = A(at['JOINTS_0'])[np.arange(len(V)), A(at['WEIGHTS_0']).argmax(1)]; ib = A(g['skins'][0]['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1); P0 = {i: np.linalg.inv(ib[k])[:3, 3] for k, i in enumerate(J)}; pai = {c: i for i, x in enumerate(g['nodes']) for c in x.get('children', [])}
    t, Q, R, X = clipe(g, A, 'andar'); T = t[-1]; dt = t[1] - t[0]; r = dict(ap=[], des=[]); C = []
    for b in AP[q]: z = X[nm[b]][:, 2]; y = X[nm[b]][:, 1]; c = y < y.min() + .01 * np.ptp(V[:, 1]); vz = np.diff(z) / dt; p_ = y < y.min() + .006 * np.ptp(V[:, 1]); m = p_[1:] & p_[:-1]; m &= np.r_[m[1:], m[0]] & np.r_[m[-1], m[:-1]]; C.append((c, vz, m)); r['ap'].append(float(c[:-1].mean()))
    v = -np.median(np.concatenate([vz[m] for _, vz, m in C])); r['v'] = v; r['des'] = [100 * float(abs(vz[m] + v).max()) * dt for _, vz, m in C]; r['ar'] = float((~(C[0][0] | C[1][0])).mean())
    i = nm['cabeca']; f = R[i][:, :, 2]; r['cab'] = float(np.ptp(np.degrees(np.arctan2(f[:, 0], f[:, 2])))) , float(100 * np.ptp(X[i][:, 1]) / np.ptp(V[:, 1]))
    if q in ONDA: X5 = clipe(g, A, 'espera')[3]; w = [np.angle(np.fft.rfft(X5[nm[b]][:-1, 2] - X5[nm[b]][:-1, 2].mean())[1]) for b in ONDA[q]]; r['onda'] = [float(((a - b + np.pi) / (2 * np.pi)) % 1 - .5) for a, b in zip(w, w[1:])]
    e, ab, tr = 0, 0, []; cad = [x for x in nm if x[:2] in ('ar', 'ba', 'ci', 'tr', 'fr') and x != 'ba']
    for a in g['animations']:
        _, Q2, R2, X2 = clipe(g, A, a['name'])
        for b in cad: k, p = nm[b], pai[nm[b]]; L = np.linalg.norm(P0[k] - P0[p]); e = max(e, 100 * float(abs(np.linalg.norm(X2[k] - X2[p], axis=1) - L).max()) / L if L > .01 else 0)
        for b, c in FECHO.get(q, []): k, c = nm[b], nm[c]; ab = max(ab, 100 * float(np.linalg.norm(X2[k] + R2[k] @ (P0[c] - P0[k]) - X2[c], axis=1).max()))
        for h, z in Q2.items():
            if g['nodes'][h]['name'][:4] in ('fita', 'pont'): continue
            z = z * np.r_[1, np.cumprod(np.where((z[1:] * z[:-1]).sum(-1) < 0, -1, 1))][:, None]; w = 2 * np.degrees(np.diff(z, axis=0)); tr.append((float(np.linalg.norm(np.diff(w, axis=0), axis=1).max()), a['name'], g['nodes'][h]['name']))
    r.update(estica=e, abre=ab); o['tranco'] = max(tr); return o, r
if __name__ == '__main__':
    for n in sys.argv[1:]: o, r = fita(n); F = lambda x: '/'.join(f'{y:.2f}' for y in x); print(f"{n:15s} emenda {o['emenda'][0]:.2f} | tranco {o['tranco'][0]:.0f} ({o['tranco'][1]}/{o['tranco'][2]}) | v {r['v']:.2f} m/s, apoio {F(r['ap'])}, no ar {r['ar']:.2f}, desliza {F(r['des'])} cm | estica {r['estica']:.2f}%, abre {r['abre']:.2f} cm | cabeca gira {r['cab'][0]:.1f}, sobe {r['cab'][1]:.1f}%" + (f" | onda {F(r['onda'])}" if 'onda' in r else ''))
