"""Mede o andar e a louca da familia do Loucatlas direto do GLB, com as metas de tecnicas/CARGA.md. Rode de dentro de mascotes/:
    python ferramentas/fluidez_carga.py 1072_praterrante 1073_travessal 1074_loucatlas
ordem  = ordem em que os pes tocam o chao (T = tras, F = frente; E, D = lado). A sequencia lateral e TE FE TD FD
pes    = menor e medio numero de pes no chao ao mesmo tempo (nunca zero)
sobe   = quanto o corpo sobe e desce, em % da altura
louca  = maior inclinacao da louca (graus) e, entre parenteses, a do corpo que a segura
bola   = maior distancia entre a ervilha e o meio do prato (cm), no andar e no pior clipe"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluidez import le, clipe
def carga(n):
    g, A = le(n); nm = {x['name']: i for i, x in enumerate(g['nodes'])}; J = g['skins'][0]['joints']; at = g['meshes'][0]['primitives'][0]['attributes']; V = A(at['POSITION']); D = A(at['JOINTS_0'])[np.arange(len(V)), A(at['WEIGHTS_0']).argmax(1)]; ib = A(g['skins'][0]['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1)
    t, Q, R, X = clipe(g, A, 'andar'); H = np.ptp(V[:, 1]); C = {}
    for s, o in (('TE', 'pe_E'), ('FE', 'mao_E'), ('TD', 'pe_D'), ('FD', 'mao_D')):
        i = nm[o]; j = J.index(i); k = np.flatnonzero(D == j); L = (np.c_[V[k], np.ones(len(k))] @ ib[j].T)[:, :3]; y = (np.einsum('tab,vb->tva', R[i], L) + X[i][:, None])[:, :, 1].min(1)[:-1]; C[s] = y < y.min() + .012 * H
    toca = {s: int(np.flatnonzero(c & ~np.roll(c, 1))[0]) / len(c) for s, c in C.items()}; o0 = toca['TE']; ordem = sorted(C, key=lambda s: (toca[s] - o0) % 1); q = sum(c.astype(int) for c in C.values()); tilt = lambda R, o: np.degrees(np.arccos(np.clip(R[nm[o]][:, 1, 1], -1, 1)))
    lo = next(o for o in ('bacia', 'prato', 'prato_E') if o in nm); y = X[nm['quadril']][:, 1]; r = f"{n:17s} ordem {' '.join(ordem)} ({', '.join('%.2f' % ((toca[s] - o0) % 1) for s in ordem)}) | pes min {q.min()}, media {q.mean():.1f} | sobe {100 * np.ptp(y) / H:.1f}% | louca no andar {tilt(R, lo).max():.1f} ({tilt(R, 'quadril').max():.1f})"
    pior = {}; bola = {}
    for a in g['animations']:
        _, _, R, X = clipe(g, A, a['name']); pior[a['name']] = float(tilt(R, lo).max())
        if 'ervilha' in nm: b = nm['ervilha']; p = nm[lo]; d = np.einsum('tba,tb->ta', R[p], X[b] - X[p]); bola[a['name']] = 100 * float(np.linalg.norm((d - d[0] * [0, 1, 0])[:, [0, 2]] - (np.array(g['nodes'][b]['translation'])[[0, 2]]), axis=1).max())
    k = max(pior, key=pior.get); r += f", pior {pior[k]:.0f} em {k}"
    if bola: k = max(bola, key=bola.get); r += f" | bola {bola['andar']:.1f} cm no andar, {bola[k]:.1f} em {k}"
    return r
if __name__ == '__main__':
    for n in sys.argv[1:]: print(carga(n.removesuffix('_vivo')))
