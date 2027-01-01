"""Mede a familia do Velarco direto do GLB, com as metas de tecnicas/ABRACO.md. Rode de dentro de mascotes/:
    python ferramentas/fluidez_abraco.py 1087_fitico 1088_mimifita 1089_abracarte 1090_velarco
emenda, tranco, apoio, pes, desliza, eixo e baixo = os mesmos de fluidez_sombra.py (no 1087 os 'pes' sao os dois apoios do corpo enrolado)
fita   = quanto o pedaco de fita que mais muda estica (%), em qualquer clipe
encontro = distancia entre as duas pontas na foto do gesto natural (cm);  onda = atraso somado da raiz a ponta da fita na espera (s); no 1088 mede a fita erguida, porque a baixa e corrigida pelo piso"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fluidez_sombra as fs
from fluidez import le, clipe, mede
fs.PES.update(mimifita=('mao_E', 'mao_D', 'pe_E', 'pe_D'), fitico=('cauda2', 'tras')); fs.SEM = fs.SEM + ('fi_', 'fi', 'al', 'ba', 'lp', 'laco', 'cauda', 'seta') ; FI = dict(mimifita=('fi_E', 'fi_D'), abracarte=('fi%d_E', 'fi%d_D'), velarco=('ba%d_E', 'ba%d_D')); NAT = dict(mimifita=50 / 84, abracarte=57 / 96, velarco=67 / 120)
def fitas(n):
    g, A = le(n); q = n.split('_')[1]; nm = {x['name']: i for i, x in enumerate(g['nodes'])}; J = g['skins'][0]['joints']; pr = g['meshes'][0]['primitives'][0]['attributes']; V = A(pr['POSITION']); D = A(pr['JOINTS_0'])[np.arange(len(V)), A(pr['WEIGHTS_0']).argmax(1)]; ib = A(g['skins'][0]['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1); r = {}; NO = [g['nodes'][j]['name'] for j in J]; P0 = {no: np.linalg.inv(ib[k])[:3, 3] for k, no in enumerate(NO)}
    r['baixo'] = {}; esti = 0
    for a in g['animations']:
        _, _, R, X = clipe(g, A, a['name']); L = []
        for k, i in enumerate(J):
            if (D == k).any(): c = (np.c_[V[D == k], np.ones((D == k).sum())] @ ib[k].T)[:, :3]; L.append((100 * float((np.einsum('tb,vb->tv', R[i][:, 1], c) + X[i][:, 1:2]).min()), NO[k]))
        r['baixo'][a['name']] = min(L)
        for f in FI.get(q, ()):
            O = [o for o in (([f + str(i) for i in range(9)]) if '%' not in f else [f % i for i in range(9)]) if o in nm]
            for x, y in zip(O, O[1:]): d0 = np.linalg.norm(P0[y] - P0[x]); esti = max(esti, float(abs(np.linalg.norm(X[nm[y]] - X[nm[x]], axis=1) / d0 - 1).max()))
    r['estica'] = 100 * esti
    if q in FI:
        from importlib import import_module
        O = [[o for o in (([f + str(i) for i in range(9)]) if '%' not in f else [f % i for i in range(9)]) if o in nm] for f in FI[q]]; t, _, R, X = clipe(g, A, 'natural'); i = int(round(NAT[q] * (len(t) - 1))); pt = []
        for o in O: k = NO.index(o[-1]); W = V[D == k]; d = np.linalg.norm(W - P0[o[-2]], axis=1); e = W[d > np.quantile(d, .85)].mean(0); pt.append(X[nm[o[-1]]][i] + R[nm[o[-1]]][i] @ (e - P0[o[-1]]))
        r['encontro'] = 100 * float(np.linalg.norm(pt[0] - pt[1])); t, Q, _, _ = clipe(g, A, 'espera'); fase = []
        for o in O[1 if q == 'mimifita' else 0][1:]: w = Q[nm[o]][:-1]; w = w * np.sign((w @ w[0]))[:, None]; w = w - w.mean(0); u = np.linalg.svd(w, full_matrices=False)[2][0]; fase.append(np.angle(np.fft.rfft(w @ u)[1]) / (2 * np.pi))
        r['onda'] = float(sum((a - b + .25) % .5 - .25 for a, b in zip(fase, fase[1:]))) * (t[-1] - t[0])      # o sentido do eixo e livre: cada passo vale ate um quarto de volta
    return r
if __name__ == '__main__':
    F = lambda x: '/'.join(f'{y:.2f}' for y in x)
    for n in sys.argv[1:]:
        n = n.removesuffix('_vivo'); f = fitas(n)
        if 'abracarte' in n: o, r = mede(n), None
        else: o, r = fs.sombra(n)
        print(f"{n:15s} emenda {o['emenda'][0]:.2f} | tranco {o['tranco'][0]:.0f} ({o['tranco'][1]}/{o['tranco'][2]})" + (f" | v {r['v']:.2f} m/s, apoio {F(r['apoio'])}, pes min {r['pes']}, desliza {F(r['des'])} cm | eixo {r['eixo']:.1f} cm" if r else '') + f" | fita estica {f['estica']:.2f}%" + (f" | encontro {f['encontro']:.1f} cm | onda {f['onda']:.2f} s" if 'encontro' in f else '') + '\n    baixo: ' + ', '.join(f'{a} {y:.1f} {b}' for a, (y, b) in f['baixo'].items()))
