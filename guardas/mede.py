"""Mede os GLB animados dos guardas: emenda, chao, tranco dos ossos soltos, manga/tronco para fora da capa. uso: python mede.py nome ..."""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import sys, numpy as np, medidas_g as mg; from mede_fantasias import abre, le, q2m; from anima_fantasias import raiz_de
def mede(n):
    G, B = abre(f'{mg.AQ}/animados/{n}.glb'); N = G['nodes']; pai = {c: i for i, x in enumerate(N) for c in x.get('children', [])}; nm = [x.get('name', '') for x in N]; o = []; vai = lambda i: (o.append(i), [vai(c) for c in N[i].get('children', [])]); [vai(i) for i in range(len(N)) if i not in pai]
    jn = np.array(G['skins'][0]['joints']); IB = le(G, B, G['skins'][0]['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1); V, J, W = [], [], []; vis = set()
    for x in N:
        if 'mesh' in x and 'skin' in x:
            for p in G['meshes'][x['mesh']]['primitives']:
                a = p['attributes']
                if a['POSITION'] not in vis: vis.add(a['POSITION']); V.append(le(G, B, a['POSITION'])); J.append(le(G, B, a['JOINTS_0']).astype(int)); W.append(le(G, B, a['WEIGHTS_0']))
    V, J, W = map(np.concatenate, (V, J, W)); k = np.unique(np.round(np.c_[V, J, W], 4), axis=0, return_index=True)[1][::2]; V, J, W = V[k], J[k], W[k]; piores = []; tr_max = []; ch = []; em = []
    for an in G['animations']:
        rot, tr = {}, {}; ex = an.get('extras', {}); F = max(G['accessors'][s['input']]['count'] for s in an['samplers'])
        for c in an['channels']:
            v = le(G, B, an['samplers'][c['sampler']]['output']); t = c['target']
            if t['path'] == 'rotation': rot[t['node']] = v
            elif t['path'] == 'translation': tr[t['node']] = v
        M = np.zeros((len(N), F, 4, 4))
        for i in o: x = N[i]; L = np.tile(np.eye(4), (F, 1, 1)); L[:, :3, :3] = q2m(rot.get(i, np.array([x.get('rotation', [0, 0, 0, 1.])]))); L[:, :3, 3] = tr.get(i, np.array([x.get('translation', [0., 0, 0])])); L[:, :3, :3] = L[:, :3, :3]; M[i] = M[pai[i]]@L if i in pai else L
        A = np.einsum('jfab,jbc->jfac', M[jn], IB)[:, :, :3]; H = np.c_[V, np.ones(len(V))]; X = sum(np.einsum('vfab,vb,v->fva', A[J[:, q]], H, W[:, q]) for q in range(4))
        X = X+raiz_de(ex, F)[:, None]; f_, v_ = np.unravel_index(X[..., 1].argmin(), X.shape[:2]); ch.append((round(float(X[f_, v_, 1]*1000), 1), an['name'], nm[jn[J[v_, W[v_].argmax()]]], int(f_)))
        if ex.get('repete'): em.append((round(float(np.linalg.norm(X[0]-X[-1], axis=1).max()*1000), 1), an['name']))
        for j, v in rot.items():
            if nm[j].startswith(('capa_', 'rabo_', 'brinco_')) and len(v) > 2: m = q2m(v); a = np.degrees(np.arccos(np.clip((np.einsum('fij,fij->f', m[1:], m[:-1])-1)/2, -1, 1))); tr_max.append((round(float(abs(np.diff(a)).max()), 1), an['name'], nm[j]))
    print(n, len(G['animations']), 'clipes | emenda max', max(em), '| chao min', sorted(c for c in ch if c[0] < -3 and "montado" not in c[1]), '| tranco do pano', sorted(tr_max)[::-1][:5])
[mede(n) for n in sys.argv[1:]]
