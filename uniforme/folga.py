"""Mede, nos 24 clipes, quanto de cada acessorio entra no corpo. uso: python folga.py nome|kael|kaela|bento [filtro]
Para cada peca: % dos vertices que afundam mais de 1 cm (alem do que ja encostam em repouso), pior clipe e profundidade. Serve para comparar com os tamers de leve/."""
import sys, os, json, numpy as np, glob
import acessorios as A
n = sys.argv[1]; F = sys.argv[2] if len(sys.argv) > 2 else ''; NOSSO = n in A.N; LE = os.path.join(A.AQ, '..', 'leve')
s = open(f'{A.LA}/balanco.py', encoding='utf8').read(); s = s.replace("('Corpo', 'Roupa')", "('Corpo', 'Roupa', 'Cabelo', 'Rosto', 'Face')", 1); b = dict(__file__=f'{A.LA}/balanco.py', __name__='b'); exec(compile(s, 'b', 'exec'), b)
t = b['Tamer'](A.tpose(n) if NOSSO else f'{LE}/animados/{n}_leve.glb'); un = b['un']; mat = b['mat']; le = b['le']
kd = lambda q, B, N: None
def pontos(R, P):
    V = np.zeros_like(t.V)
    for k in range(4): j = t.J[:, k]; V += t.W[:, k, None]*(np.einsum('nij,nj->ni', R[j], t.V-t.P0[j])+P[j])
    x = V[t.F]; nn = un(np.cross(x[:, 1]-x[:, 0], x[:, 2]-x[:, 0])); return (x[t.C]*t.Q[..., None]).sum(1), nn[t.C]
def dentro(q, B, N):                                     # profundidade: ponto mais perto do corpo e o lado em que se esta dele
    o = np.zeros(len(q)); lo, hi = q.min(0)-.06, q.max(0)+.06; m = ((B > lo) & (B < hi)).all(1); B, N = B[m].astype('f4'), N[m]
    if not len(B): return o
    d = (q*q).sum(1)[:, None]-2*q.astype('f4')@B.T+(B*B).sum(1); i = d.argmin(1); h = ((q-B[i])*N[i]).sum(1); r = np.sqrt(np.maximum(d[np.arange(len(q)), i], 0)); return np.where((h < 0) & (r < .06) & (-h > .6*r), -h, 0)
R0 = {i: np.eye(3) for i in range(len(t.T))}; B0 = pontos(*t.mundo({}, None)); PE = {}
for f in sorted(glob.glob((f'{A.AQ}/acessorios' if NOSSO else f'{LE}/acessorios')+f'/{n}/*.glb')):
    nm = os.path.basename(f)[:-4]
    if not any(q in nm for q in F.split(",")) or "capa" in nm: continue
    g, B = b['abre'](f); ex = g['nodes'][0]['extras']
    if ex['cabelo'] == 'chapeu': continue                # o chapeu so se move com a cabeca: a folga dele e a de repouso, medida por alarga()
    p = g['meshes'][0]['primitives'][0]; V = np.unique(np.round(le(g, B, p['attributes']['POSITION']).astype(float), 4), axis=0); o = t.HB[ex['osso']]; PE[nm] = (V, o, dentro(V+t.P0[o], *B0))
res = {k: (0, 0, '') for k in PE}; tot = {k: [] for k in PE}
for a in t.G['animations']:
    K = {}; m = max(t.G['accessors'][q['input']]['count'] for q in a['samplers'])
    for c in a['channels']:
        if c['target']['path'] != 'weights': K[c['target']['node'], c['target']['path']] = le(t.G, t.B, a['samplers'][c['sampler']]['output'])
    for fr in range(0, m, max(1, m//8)):
        g_ = lambda v: v[min(fr, len(v)-1)]; R, P = t.mundo({i: mat(g_(v)) for (i, c), v in K.items() if c == 'rotation'}, g_(K[t.HB['hips'], 'translation']).astype(float)); B, N = pontos(R, P)
        for k, (V, o, d0) in PE.items(): d = dentro(V@R[o].T+P[o], B, N); x = (d > d0+.01); y = (100*x.mean(), 100*d.max(), a['name']+f' {fr/30:.1f}s'); tot[k].append(y[0]); res[k] = max(res[k], y)
for k, r in res.items(): print(f'{n:9} {k:26} repouso {100*(PE[k][2] > .005).mean():4.1f}% | pior {r[0]:5.1f}% {r[1]:4.1f} cm em {r[2]:22} | media {np.mean(tot[k]):4.1f}%')
