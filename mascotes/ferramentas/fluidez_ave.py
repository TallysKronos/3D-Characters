"""Mede o andar e a asa das aves direto do GLB, com as metas de tecnicas/AVE.md. Rode de dentro de mascotes/:
    python ferramentas/fluidez_ave.py 1067_pespim 1068_cerzibico ...
emenda, tranco = os mesmos de fluidez.py (o tranco nao conta o fio, que e linha solta)
v       = velocidade do chao, tirada do pe plantado (m/s);  apoio = parte do ciclo com o pe no chao (ave andando: mais de .50)
desliza = quanto o pe plantado foge de uma velocidade unica (cm por quadro, no pior quadro com a sola parada no chao)
cabeca  = parte do ciclo em que a cabeca fica quase parada no espaco (menos de 30% de v);  lances = quantas vezes por ciclo ela avanca (2 = uma por passo)
ginga   = balanco do corpo para os lados (graus, de ponta a ponta)
asa     = atraso do cotovelo e do punho em relacao ao ombro (fracao da batida; > 0 = a ponta chega depois) e parte da batida gasta descendo"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluidez import le, clipe, mede
def ave(n):
    o = mede(n); g, A = le(n); nm = {x['name']: i for i, x in enumerate(g['nodes'])}; J = g['skins'][0]['joints']; at = g['meshes'][0]['primitives'][0]['attributes']; V = A(at['POSITION']); D = A(at['JOINTS_0'])[np.arange(len(V)), A(at['WEIGHTS_0']).argmax(1)]; ib = A(g['skins'][0]['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1)
    t, Q, R, X = clipe(g, A, 'andar'); T = t[-1]; dt = t[1] - t[0]; pe = 'pe_E' if 'pe_E' in nm else 'pef_E'; i = nm[pe]; j = J.index(i); k = np.flatnonzero(D == j); L = (np.c_[V[k], np.ones(len(k))] @ ib[j].T)[:, :3]; W = np.einsum('tab,vb->tva', R[i], L) + X[i][:, None]
    baixo = W[:, :, 1].min(1); chao = baixo < baixo.min() + .02 * np.ptp(V[:, 1]); z = X[i][:, 2]; vz = np.diff(z) / dt; bico = np.degrees(np.arctan2(R[i][:, 1, 2], R[i][:, 2, 2])); m = chao[1:] & chao[:-1] & (abs(np.diff(bico)) < .6); v = -np.median(vz[m]); m2 = m & np.r_[m[1:], m[0]] & np.r_[m[-1], m[:-1]]; r = dict(v=v, apoio=float(chao[:-1].mean()), desliza=100 * float(np.abs(vz[m2 if m2.any() else m] + v).max()) * dt)
    ang = lambda a, b: np.degrees(2 * np.arccos(np.clip(abs((a * b).sum(-1)), 0, 1))); tr = []
    for a in g['animations']:
        _, Q2, _, _ = clipe(g, A, a['name'])
        for h, q in Q2.items():
            if g['nodes'][h]['name'][:3] in ('fio', 'gio'): continue
            q = q * np.r_[1, np.cumprod(np.where((q[1:] * q[:-1]).sum(-1) < 0, -1, 1))][:, None]; w = 2 * np.degrees(np.diff(q, axis=0)); tr.append((float(np.linalg.norm(np.diff(w, axis=0), axis=1).max()), a['name'], g['nodes'][h]['name']))
    o['tranco'] = max(tr); c = X[nm['cabeca']][:, 2]; w = np.diff(c) / dt + v; q = abs(w) < .30 * v; r['cabeca'] = float(q.mean()); r['lances'] = int(((~q) & np.roll(q, 1)).sum()); u = R[nm['quadril']][:, :, 1]; r['ginga'] = float(np.ptp(np.degrees(np.arctan2(u[:, 0], u[:, 1]))))
    if 'asa3_E' in nm:
        t, Q, R, X = clipe(g, A, 'vitoria'); a = [np.degrees(2 * np.arctan2(Q[nm[b]][:-1, 2], Q[nm[b]][:-1, 3])) for b in ('asa_E', 'asa2_E', 'asa3_E')]; f = [np.angle(np.fft.rfft(x)[2]) for x in a]; r['asa'] = [((f[0] - y) / (2 * np.pi)) % 1 for y in f[1:]]; r['desce'] = float((np.diff(np.r_[a[0], a[0][0]]) < 0).mean())
    return o, r
if __name__ == '__main__':
    for n in sys.argv[1:]:
        o, r = ave(n.removesuffix('_vivo')); print(f"{n:18s} emenda {o['emenda'][0]:.2f} | tranco {o['tranco'][0]:.0f} ({o['tranco'][1]}/{o['tranco'][2]}) | v {r['v']:.2f} m/s, apoio {r['apoio']:.2f}, desliza {r['desliza']:.2f} cm | cabeca parada {r['cabeca']:.2f}, lances {r['lances']} | ginga {r['ginga']:.1f}" + (f" | asa: cotovelo +{r['asa'][0]:.2f}, punho +{r['asa'][1]:.2f}, desce {r['desce']:.2f}" if 'asa' in r else ''))
