"""Mede a familia do Baritonte direto do GLB, com as metas de tecnicas/TROMBA.md. Rode de dentro de mascotes/:
    python ferramentas/fluidez_tromba.py 1079_sussurim 1080_ecofante 1081_clarimante 1082_baritonte
emenda, tranco = os mesmos de fluidez.py
apoio   = parte do ciclo do andar em que cada pe fica no chao;  pes = menor numero de pes no chao ao mesmo tempo (nunca zero);  desliza = fuga do pe plantado (cm por quadro, pior quadro)
ordem   = ordem em que os pes tocam o chao nas formas de quatro patas (sequencia lateral de elefante: TE FE TD FD)
tromba  = atraso da ponta em relacao a base no andar, em fracao do ciclo (> 0 = a dobra corre para a ponta)
mao     = maior distancia entre a mao e a pegada da arma, em qualquer clipe (cm);  arma = ponto mais baixo da arma em cada clipe (cm; negativo = enterrada)"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluidez import le, clipe, mede
PES = {'sussurim': ('quadril', 'mao_E', 'mao_D'), 'baritonte': ('pe_E', 'pe_D')}
def tromba(n):
    o = mede(n); g, A = le(n); q = n.split('_')[1]; nm = {x['name']: i for i, x in enumerate(g['nodes'])}; J = g['skins'][0]['joints']; at = g['meshes'][0]['primitives'][0]['attributes']; V = A(at['POSITION']); D = A(at['JOINTS_0'])[np.arange(len(V)), A(at['WEIGHTS_0']).argmax(1)]; ib = A(g['skins'][0]['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1); H = np.ptp(V[:, 1]); P0 = {i: np.linalg.inv(ib[k])[:3, 3] for k, i in enumerate(J)}
    pts = lambda i: (np.c_[V[D == J.index(i)], np.ones((D == J.index(i)).sum())] @ ib[J.index(i)].T)[:, :3]; baixo = lambda R, X, i: (np.einsum('tb,vb->tv', R[i][:, 1], pts(i)) + X[i][:, 1:2]).min(1)
    t, Q, R, X = clipe(g, A, 'andar'); dt = t[1] - t[0]; C = []
    for b in PES.get(q, ('mao_E', 'mao_D', 'pe_E', 'pe_D')):
        i = nm[b]; y = baixo(R, X, i); c = y < y.min() + .012 * H; bico = np.degrees(np.arctan2(R[i][:, 1, 2], R[i][:, 2, 2])); vz = np.diff(X[i][:, 2]) / dt; p = y < y.min() + .010 * H; m = p[1:] & p[:-1] & (abs(np.diff(bico)) < .6); m &= np.r_[m[1:], m[0]] & np.r_[m[-1], m[:-1]]; C.append((c, vz, m))
    v = -np.median(np.concatenate([a[m] for _, a, m in C])); r = dict(v=v, apoio=[float(c[:-1].mean()) for c, _, _ in C], pes=int(sum(c.astype(int) for c, _, _ in C)[:-1].min()), des=[100 * float(abs(a[m] + v).max()) * dt if m.any() else -1 for _, a, m in C]); tr = sorted(b for b in nm if b[:2] == 'tr' and b[2:].isdigit()); r['tr'] = {}; N = ('FE', 'FD', 'TE', 'TD')
    if len(C) == 4: tc = {k: int(np.flatnonzero(c[:-1] & ~np.roll(c[:-1], 1))[0]) / (len(c) - 1) for k, (c, _, _) in zip(N, C)}; r['ordem'] = ' '.join(sorted(N, key=lambda k: (tc[k] - tc['TE']) % 1))
    for c_, h in (('andar', 2),): Q2 = clipe(g, A, c_)[1]; w = [np.angle(np.fft.rfft(2 * np.degrees(np.arcsin(Q2[nm[b]][:-1, 0] * np.sign(Q2[nm[b]][:-1, 3]))))[h]) for b in (tr[0], tr[-1])]; r['tr'][c_] = float((((w[0] - w[1]) / (2 * np.pi)) % 1) / h)
    if 'arma' in nm:
        a_ = nm['arma']; r['mao'], r['arma'] = (0, ''), {}
        for a in g['animations']:
            _, _, R2, X2 = clipe(g, A, a['name']); r['arma'][a['name']] = round(100 * float(baixo(R2, X2, a_).min()), 1)
            for l in 'ED': k = nm['mao_' + l]; e = 100 * float(np.linalg.norm(X2[a_] + R2[a_] @ (P0[k] - P0[a_]) - X2[k], axis=1).max()); r['mao'] = max(r['mao'], (e, a['name'] + ' ' + l))
    return o, r
if __name__ == '__main__':
    F = lambda x: '/'.join(f'{y:.2f}' for y in x)
    for n in sys.argv[1:]: o, r = tromba(n.removesuffix('_vivo')); print(f"{n:16s} emenda {o['emenda'][0]:.2f} | tranco {o['tranco'][0]:.0f} ({o['tranco'][1]}/{o['tranco'][2]}) | v {r['v']:.2f} m/s, apoio {F(r['apoio'])}, pes min {r['pes']}, desliza {F(r['des'])} cm{', ordem ' + r['ordem'] if 'ordem' in r else ''} | tromba: atraso +{r['tr']['andar']:.2f}" + (f" | mao {r['mao'][0]:.2f} cm ({r['mao'][1]}), arma {r['arma']}" if 'mao' in r else ''))
