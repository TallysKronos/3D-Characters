"""Arrasto real: qualquer pé a menos de 2 cm do chão que anda na horizontal, tenha ou não apoio marcado. Lê os clipes gravados."""
import sys, multiprocessing as mp
from lote import *
def le(k):
    b = open(os.path.join(AQUI, 'clipes', k + '.glb'), 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20 + n]); o = 28 + n; an = g['animations'][0]; R = {}; T = {}
    for c, s in zip(an['channels'], an['samplers']):
        v = g['bufferViews'][g['accessors'][s['output']]['bufferView']]; nm = g['nodes'][c['target']['node']]['name']
        if c['target']['path'] == 'rotation': R[nm] = np.frombuffer(b, '<i2', 4 * N, o + v['byteOffset']).reshape(-1, 4) / 32767
        else: T[nm] = np.frombuffer(b, '<f4', 3 * N, o + v['byteOffset']).reshape(-1, 3)
    return R, T, an['extras']
def um_(a):
    k, f = a; b = Mob(k, f); R, T, ex = le(k); K = ex['escala']; off = b.off.copy(); S = np.zeros((N, len(b.pes), 3))
    if not b.pes: return None
    for i in range(N):
        b.off = off.copy(); [b.off.__setitem__(b.ix[o], t[i]) for o, t in T.items()]; W, X = b.fk(np.array([mat(un(R[o][i])) for o in b.nj]), b.off[b.raiz]); r = ex['raiz'][i]; G = ry(np.degrees(r[4])); S[i] = [(V(r[1], 0, r[3]) + G @ (X[p['o']] + W[p['o']] @ p['loc'])) * K for p in b.pes]
    baixo = (S[1:, :, 1] < .02) & (S[:-1, :, 1] < .02); d = np.linalg.norm(np.diff(S[:, :, [0, 2]], axis=0), axis=2) * 100; ar = d * baixo
    return k, ex['tipo'], round(float(ar.max()), 1), round(float(ar.sum(0).max())), int((ar > 2).any(1).sum()), ' '.join(f'{i + 1}:{b.nj[b.pes[j]["o"]]}:{ar[i, j]:.0f}' for i, j in np.argwhere(ar > 2))
if __name__ == '__main__':
    d = modelos(); v = sys.argv[1:]; L = [(k, f) for k, f in d.items() if os.path.exists(os.path.join(AQUI, 'clipes', k + '.glb')) and (not v or k.split('_')[0] in v)]
    with mp.Pool(3) as P: r = [x for x in P.map(um_, L, chunksize=8) if x]
    r.sort(key=lambda x: -x[4]); q = np.array([x[4] for x in r]); print(len(r), 'com pés · quadros com arrasto acima de 2 cm: mediana', np.median(q), '· até 3 quadros:', int((q <= 3).sum()), '· 10 ou mais:', int((q >= 10).sum()))
    for t in sorted({x[1] for x in r}): y = [x for x in r if x[1] == t]; print(t, len(y), 'mediana de quadros', np.median([x[4] for x in y]), 'pior', y[0][:5])
    if v: [print(x[0], x[5][:700]) for x in r]
