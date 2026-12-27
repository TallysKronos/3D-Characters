"""Mede as fantasias animadas direto do GLB gravado (serve para as nossas e para as de leve/). uso: python mede_fantasias.py arquivo.glb ...
trancos em graus por quadro ao quadrado; emenda e chao em mm; 'dentro' = pior quadro, em mm, de cada peca solta dentro da perna ou do tronco e da mao dentro do tronco, alem do que ja encosta em repouso"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import sys, json, struct, numpy as np
CT = {5121: 'u1', 5123: '<u2', 5125: '<u4', 5126: '<f4'}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
def abre(f):
    d = open(f, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; return json.loads(d[20:20+n]), d[28+n:]
def le(G, B, i):
    a = G['accessors'][i]
    if 'sparse' in a:                                    # formas do rosto: so os pontos que mudam
        z = np.zeros((a['count'], NC[a['type']])) if 'bufferView' not in a else le(dict(G, accessors=[{k: v for k, v in a.items() if k != 'sparse'}]), B, 0); p = a['sparse']; q = lambda d, t, c: np.frombuffer(B, t, p['count']*c, G['bufferViews'][d['bufferView']].get('byteOffset', 0)+d.get('byteOffset', 0))
        z[q(p['indices'], CT[p['indices']['componentType']], 1)] = q(p['values'], CT[a['componentType']], z.shape[1]).reshape(-1, z.shape[1]); return z
    if 'bufferView' not in a: return np.zeros((a['count'], NC[a['type']]))
    v = G['bufferViews'][a['bufferView']]; c = NC[a['type']]; t = np.dtype(CT[a['componentType']]); o = v.get('byteOffset', 0)+a.get('byteOffset', 0); st = v.get('byteStride', 0) or c*t.itemsize; r = np.ndarray((a['count'], c), t, B, o, (st, t.itemsize)).astype(float)
    if a.get('normalized'): r /= np.iinfo(t).max
    return r
def q2m(q): x, y, z, w = np.moveaxis(q/np.linalg.norm(q, axis=-1, keepdims=True), -1, 0); return np.stack([np.stack([1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], -1), np.stack([2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], -1), np.stack([2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)], -1)], -2)
def mede(f):
    G, B = abre(f); N = G['nodes']; pai = {c: i for i, x in enumerate(N) for c in x.get('children', [])}; nome = [x.get('name', '') for x in N]; ordem = []; vai = lambda i: (ordem.append(i), [vai(c) for c in N[i].get('children', [])]); [vai(i) for i in range(len(N)) if i not in pai]
    V, J, W = [], [], []; sk = G['skins'][0]; jn = np.array(sk['joints']); IB = le(G, B, sk['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1)
    for x in N:
        if 'mesh' in x and 'skin' in x:
            vis = set()
            for p in G['meshes'][x['mesh']]['primitives']:
                a = p['attributes']
                if a['POSITION'] in vis: continue
                vis.add(a['POSITION']); V.append(le(G, B, a['POSITION'])); J.append(jn[le(G, B, a['JOINTS_0']).astype(int)]); W.append(le(G, B, a['WEIGHTS_0']))
    V, J, W = map(np.concatenate, (V, J, W)); _, k = np.unique(np.round(np.c_[V, J, W], 4), axis=0, return_index=True); V, J, W = V[k], J[k], W[k]; pos = {j: i for i, j in enumerate(jn)}; Ji = np.vectorize(pos.get)(J); dono = J[np.arange(len(J)), W.argmax(1)]; dn = np.array([nome[i] for i in dono])
    def mundo(rot, tr, F):
        M = np.zeros((len(N), F, 4, 4))
        for i in ordem: x = N[i]; L = np.tile(np.eye(4), (F, 1, 1)); r = rot.get(i, np.array([x.get('rotation', [0, 0, 0, 1.])])); t = tr.get(i, np.array([x.get('translation', [0., 0, 0])])); L[:, :3, :3] = q2m(r); L[:, :3, 3] = t; M[i] = M[pai[i]]@L if i in pai else L
        return M
    def pele(M, k):
        A = np.einsum('jfab,jbc->jfac', M[jn], IB); H = np.c_[V[k], np.ones(len(k))]; return sum(np.einsum('vfab,vb,v->fva', A[Ji[k, q]][:, :, :3], H, W[k, q]) for q in range(4))
    osso = {n.replace('J_Bip_C_', '').replace('J_Bip_L_', 'Left').replace('J_Bip_R_', 'Right'): i for i, n in enumerate(nome)}; low = {k.lower(): v for k, v in osso.items()}; M0 = mundo({}, {}, 1)
    cap = []
    for g, a, b, ds in [('perna', l+x, l+y, [l+x]) for l in ('left', 'right') for x, y in (('upperleg', 'lowerleg'), ('lowerleg', 'foot'))]+[('tronco', 'hips', 'chest', ['hips', 'spine']), ('tronco', 'chest', 'neck', ['chest'])]:
        if a not in low or b not in low: continue
        A, Z = M0[low[a], 0, :3, 3], M0[low[b], 0, :3, 3]; m = np.isin(dono, [low[d] for d in ds if d in low]); P = V[m]; d = Z-A; t = (P-A)@d/(d@d); s = (t > 0) & (t < 1); cap.append((g, low[a], low[b], float(np.quantile(np.linalg.norm(P-A-t[:, None]*d, axis=1)[s], .4))))
    def fundo(M, X, gs):
        o = np.zeros(X.shape[:2])
        for g, a, b, R in cap:
            if g in gs: A = M[a][:, None, :3, 3]; d = M[b][:, None, :3, 3]-A; t = np.clip(((X-A)*d).sum(-1)/(d*d).sum(-1), 0, 1); o = np.maximum(o, R-np.linalg.norm(X-A-t[..., None]*d, axis=-1))
        return o
    sol = {'cauda': np.nonzero([('cauda' in n) for n in dn])[0], 'aba': np.nonzero(['aba' in n for n in dn])[0], 'fita': np.nonzero(['laco' in n for n in dn])[0], 'mao': np.nonzero([n.lower().endswith('hand') or any(q in n for q in ('Thumb', 'Index', 'Middle', 'Ring', 'Little')) for n in dn])[0]}; tudo = np.arange(0, len(V), 2); res = {}
    for an in G['animations']:
        rot, tr = {}, {}; F = max(G['accessors'][s['input']]['count'] for s in an['samplers']); ex = an.get('extras', {})
        for c in an['channels']:
            v = le(G, B, an['samplers'][c['sampler']]['output']); 
            if c['target']['path'] == 'rotation': rot[c['target']['node']] = v
            elif c['target']['path'] == 'translation': tr[c['target']['node']] = v
        M = mundo(rot, tr, F); X = pele(M, tudo); r = dict(quadros=F, chao=round(float(X[..., 1].min()*1000)), emenda=round(float(np.linalg.norm(X[0]-X[-1], axis=1).max()*1000), 1) if ex.get('repete') else None, dur=round(float(le(G, B, an['samplers'][0]['input']).max()), 3) if F > 1 else 0); tc = 0; am = 0
        for j, v in rot.items():
            if ('cauda' in nome[j] or 'fita' in nome[j]) and len(v) > 2: m = q2m(v); a = np.degrees(np.arccos(np.clip((np.einsum('fij,fij->f', m[1:], m[:-1])-1)/2, -1, 1))); tc = max(tc, float(abs(np.diff(a)).max())); am = max(am, float(np.degrees(np.arccos(np.clip((np.trace(m, axis1=1, axis2=2)-1)/2, -1, 1))).max()))
        r['tranco'] = round(tc, 1); r['abre'] = round(am)
        for p, k in sol.items():
            if len(k): base = fundo(M0, pele(M0, k), ('perna', 'tronco')); z = np.maximum(fundo(M, pele(M, k), ('perna', 'tronco') if p != 'mao' else ('perna', 'tronco'))-np.maximum(base, 0), 0); r[p] = (round(float(z.max()*1000)), int((z.max(1) > .012).sum()))
        res[an['name']] = r
    return res
if __name__ == '__main__':
    for f in sys.argv[1:]:
        r = mede(f); print('==', os.path.basename(f), len(r), 'clipes', 'emenda max', max(x['emenda'] or 0 for x in r.values()), 'tranco max', max((x['tranco'], c) for c, x in r.items()), 'chao min', min((x['chao'], c) for c, x in r.items()))
        for p in ('cauda', 'aba', 'fita', 'mao'):
            q = sorted(((x[p][0], x[p][1], x['quadros'], c) for c, x in r.items() if p in x and x[p][0] > 12), reverse=True)
            if q: print('  ', p, 'quadros ruins', sum(a[1] for a in q), 'de', sum(x['quadros'] for x in r.values()), '|', '; '.join(f'{c} {a}mm {b}/{n}' for a, b, n, c in q[:6]))
        print('   dur', sum(x['dur'] for x in r.values()))
