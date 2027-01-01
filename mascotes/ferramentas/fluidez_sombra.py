"""Mede a familia do Duplarcano direto do GLB, com as metas de tecnicas/SOMBRA.md. Rode de dentro de mascotes/:
    python ferramentas/fluidez_sombra.py 1083_breuzim 1084_sombrirmao 1085_lacombra 1086_duplarcano
emenda, tranco = os mesmos de fluidez.py
apoio  = parte do ciclo do andar em que cada pe fica no chao;  pes = menor numero de pes no chao ao mesmo tempo;  desliza = fuga do pe plantado (cm por quadro, pior quadro)
eixo   = distancia no chao entre o centro de massa (volume do corpo, sem a sombra e o laco) e o pe de apoio na espera (cm, pior quadro)
eco    = atraso do tronco da sombra em relacao ao tronco do dono no andar (s)
corda  = maior afastamento entre o no preso e quem o segura, em qualquer clipe (cm)
baixo  = ponto mais baixo de cada clipe (cm) e o osso que chega la"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluidez import le, clipe, mede
PES = {'breuzim': ('mao_E', 'mao_D', 'pe_E', 'pe_D')}
SEM = ('sombra', 'stro', 'scab', 'chif', 'chig', 'sbra', 'sante', 'smao', 'sora', 'sorb', 'sorc', 'sord', 'sfre', 'stra', 'spe', 'cap', 'sd', 'sf', 'borla', 'srab')
solto = lambda b: b.startswith(SEM) or b[1:].isdigit()
def sombra(n):
    o = mede(n); g, A = le(n); q = n.split('_')[1]; nm = {x['name']: i for i, x in enumerate(g['nodes'])}; J = g['skins'][0]['joints']; pr = g['meshes'][0]['primitives'][0]; at = pr['attributes']; V = A(at['POSITION']); D = A(at['JOINTS_0'])[np.arange(len(V)), A(at['WEIGHTS_0']).argmax(1)]; T = A(pr['indices']).reshape(-1, 3).astype(int); ib = A(g['skins'][0]['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1); H = np.ptp(V[:, 1]); P0 = {i: np.linalg.inv(ib[k])[:3, 3] for k, i in enumerate(J)}; NO = [g['nodes'][j]['name'] for j in J]
    pts = lambda i: (np.c_[V[D == J.index(i)], np.ones((D == J.index(i)).sum())] @ ib[J.index(i)].T)[:, :3]; baixo = lambda R, X, i: (np.einsum('tb,vb->tv', R[i][:, 1], pts(i)) + X[i][:, 1:2]).min(1)
    a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; vol = np.einsum('ij,ij->i', a, np.cross(b, c)) / 6; cen = (a + b + c) / 4; dono = D[T[:, 0]]; M = {}
    for k, no in enumerate(NO):
        if solto(no): continue
        w = vol[dono == k]
        if len(w) and w.sum() > 0: M[J[k]] = (w.sum(), np.linalg.inv(np.linalg.inv(ib[k]))[:3] @ np.r_[(cen[dono == k] * w[:, None]).sum(0) / w.sum(), 1.])
    cm = lambda R, X: sum(w * (np.einsum('tij,j->ti', R[i], l) + X[i]) for i, (w, l) in M.items()) / sum(w for w, _ in M.values())
    t, Q, R, X = clipe(g, A, 'andar'); dt = t[1] - t[0]; C = []; pes = PES.get(q, ('pe_E', 'pe_D'))
    for b in pes:
        i = nm[b]; y = baixo(R, X, i); c = y < y.min() + .012 * H; bico = np.degrees(np.arctan2(R[i][:, 1, 2], R[i][:, 2, 2])); vz = np.diff(X[i][:, 2]) / dt; p = y < y.min() + .010 * H; m = p[1:] & p[:-1] & (abs(np.diff(bico)) < .6); m &= np.r_[m[1:], m[0]] & np.r_[m[-1], m[:-1]]; C.append((c, vz, m))
    v = -np.median(np.concatenate([a[m] for _, a, m in C])); r = dict(v=v, apoio=[float(c[:-1].mean()) for c, _, _ in C], pes=int(sum(c.astype(int) for c, _, _ in C)[:-1].min()), des=[100 * float(abs(a[m] + v).max()) * dt if m.any() else -1 for _, a, m in C])
    if 'stro' in nm:
        gi = lambda b: np.unwrap(np.arctan2(R[nm[b]][:-1, 0, 2], R[nm[b]][:-1, 2, 2])); w = [np.angle(np.fft.rfft(gi(b) - gi(b).mean())[1]) for b in ('tronco', 'stro')]; r['eco'] = float((((w[0] - w[1]) / (2 * np.pi)) % 1) * (t[-1] - t[0]))
    _, _, R, X = clipe(g, A, 'espera'); c = cm(R, X); f = {b: X[nm[b]] + np.einsum('tij,j->ti', R[nm[b]], pts(nm[b]).mean(0)) for b in pes}; bx = {b: baixo(R, X, nm[b]) for b in pes}; ap = [b for b in pes if bx[b].max() < .03 * H]; r['ap'] = ap; r['eixo'] = 100 * float(np.linalg.norm((c - sum(f[b] for b in ap) / len(ap))[:, [0, 2]], axis=1).max()) if ap else -1
    r['baixo'] = {}; r['corda'] = (0, '')
    PR = {'sombrirmao': [('g0', 'mao_E'), ('g8', 'speb')]}.get(q, [])
    if q in ('lacombra', 'duplarcano'):
            _, _, R, X = clipe(g, A, 'espera'); fo = lambda no, k: 100 * float(np.linalg.norm(X[nm[k]] + R[nm[k]] @ (P0[nm[no]] - P0[nm[k]]) - X[nm[no]], axis=1).max()); PR = [(min((x for x in nm if x[0] == 'l' and x[1:].isdigit()), key=lambda x: fo(x, k)), k) for k in ('smao_E', 'smao_D')] if q == 'lacombra' else [(min((x for x in nm if x[0] == c and x[1:].isdigit()), key=lambda x: fo(x, k)), k) for c, k in (('l', 'tronco'), ('k', 'stro'))]
    for a in g['animations']:
        _, _, R, X = clipe(g, A, a['name']); L = [(100 * float(baixo(R, X, i).min()), NO[k]) for k, i in enumerate(J) if (D == k).any()]; L.sort(); r['baixo'][a['name']] = L[0]
        for no, k in PR: no, k_ = nm[no], nm[k]; e = 100 * float(np.linalg.norm(X[k_] + R[k_] @ (P0[no] - P0[k_]) - X[no], axis=1).max()); r['corda'] = max(r['corda'], (e, a['name'] + ' ' + k))
    return o, r
if __name__ == '__main__':
    F = lambda x: '/'.join(f'{y:.2f}' for y in x)
    for n in sys.argv[1:]: o, r = sombra(n.removesuffix('_vivo')); print(f"{n:16s} emenda {o['emenda'][0]:.2f} | tranco {o['tranco'][0]:.0f} ({o['tranco'][1]}/{o['tranco'][2]}) | v {r['v']:.2f} m/s, apoio {F(r['apoio'])}, pes min {r['pes']}, desliza {F(r['des'])} cm | eixo {r['eixo']:.1f} cm sobre {'+'.join(r['ap'])}" + (f" | eco {r['eco']:.2f} s" if 'eco' in r else '') + (f" | corda {r['corda'][0]:.2f} cm ({r['corda'][1]})" if r['corda'][1] else '') + '\n    baixo: ' + ', '.join(f'{a} {y:.1f} {b}' for a, (y, b) in r['baixo'].items()))
