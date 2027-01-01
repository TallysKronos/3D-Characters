"""Mede a familia do Portaleza direto do GLB, com as metas de tecnicas/PORTAO.md. Rode de dentro de mascotes/:
    python ferramentas/fluidez_portao.py 1091_batentim 1092_portacao 1093_soleirao 1094_portaleza
emenda, tranco, apoio, pes, desliza, eixo e baixo = os mesmos de fluidez_sombra.py
porta = maior angulo (graus) de cada folha em relacao ao pilar, por clipe;  encurta = quanto a orelha do 1091 encolhe ao deitar no chao (cm)"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fluidez_sombra as fs
from fluidez import le, clipe
P4 = ('mao_E', 'mao_D', 'pe_E', 'pe_D')
fs.PES.update(batentim=P4, portacao=P4, soleirao=P4, portaleza=P4); fs.SEM = fs.SEM + ('orelh', 'rabo', 'folha', 'argola')
def extra(n):
    g, A = le(n); nm = {x['name']: i for i, x in enumerate(g['nodes'])}; J = g['skins'][0]['joints']; pr = g['meshes'][0]['primitives'][0]['attributes']; V = A(pr['POSITION']); JJ, W = A(pr['JOINTS_0']).astype(int), A(pr['WEIGHTS_0']); D = JJ[np.arange(len(V)), W.argmax(1)]; ib = A(g['skins'][0]['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1); r = dict(baixo={}, porta={}, encurta=0.)
    for a in g['animations']:
        _, Q, R, X = clipe(g, A, a['name']); y = 0.
        for c_ in range(W.shape[1]):      # altura de cada ponto com os pesos de verdade
            z = np.zeros((len(X[J[0]]), len(V)))
            for k, i in enumerate(J):
                m = (JJ[:, c_] == k) & (W[:, c_] > 0)
                if m.any(): z[:, m] = np.einsum('tb,vb->tv', R[i][:, 1], (np.c_[V[m], np.ones(m.sum())] @ ib[k].T)[:, :3]) + X[i][:, 1:2]
            y = y + z * W[:, c_]
        j = int(y.min(0).argmin()); r['baixo'][a['name']] = (100 * float(y.min()), g['nodes'][J[D[j]]]['name']); f = [o for o in nm if o.startswith('folha')]
        if f: r['porta'][a['name']] = max(float(np.degrees(2 * np.arccos(np.clip(abs(Q[nm[o]][:, 3]), 0, 1))).max()) for o in f)
        if 'batentim' in n: d = np.linalg.norm(X[nm['orelhb_E']] - X[nm['orelha_E']], axis=1); r['encurta'] = max(r['encurta'], 100 * float(np.ptp(d)))
    return r
if __name__ == '__main__':
    F = lambda x: '/'.join(f'{y:.2f}' for y in x)
    for n in sys.argv[1:]:
        n = n.removesuffix('_vivo'); f = extra(n); o, r = fs.sombra(n)
        print(f"{n:15s} emenda {o['emenda'][0]:.2f} | tranco {o['tranco'][0]:.0f} ({o['tranco'][1]}/{o['tranco'][2]}) | v {r['v']:.2f} m/s, apoio {F(r['apoio'])}, pes min {r['pes']}, desliza {F(r['des'])} cm | eixo {r['eixo']:.1f} cm" + (f" | orelha encurta {f['encurta']:.1f} cm" if 'batentim' in n else '') + '\n    baixo: ' + ', '.join(f'{a} {y:.1f} {b}' for a, (y, b) in f['baixo'].items()) + ('\n    porta: ' + ', '.join(f'{a} {y:.0f}' for a, y in f['porta'].items()) if f['porta'] else ''))
