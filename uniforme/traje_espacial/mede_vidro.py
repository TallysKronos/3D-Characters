"""Em que clipes a mao ou o braco entram no capacete: python mede_vidro.py nome   (profundidade em cm, no quadro pior)"""
import sys; from exporta import *
n = sys.argv[1]; g = E.abre(f'{AQ}/saida/{n}_vestido.glb'); G = g.G; o = Ovo(Molde(n)); K = E.vrm.K; J = G['skins'][0]['joints']; IB = E.dado(g, G['skins'][0]['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1); nm = [q['name'] for q in G['nodes']]; pai = {c: i for i, q in enumerate(G['nodes']) for c in q.get('children', [])}
p = next(m for m in G['meshes'] if m['name'] == 'Traje')['primitives'][0]['attributes']; V = E.dado(g, p['POSITION']); Q = E.dado(g, p['JOINTS_0']); W = E.dado(g, p['WEIGHTS_0']); alvo_ = [i for i, j in enumerate(J) if any(x in nm[j] for x in ('Hand', 'Index', 'Middle', 'Ring', 'Little', 'Thumb', 'LowerArm'))]; k = (W*np.isin(Q, alvo_)).sum(1) > .9; V = np.c_[V[k], np.ones(k.sum())]; Q = Q[k]; W = W[k]; ic = nm.index('Head'); c = np.r_[E.vrm.EIX@o.c*K, 1.]; r = abs(E.vrm.EIX@np.diag(o.r)@E.vrm.EIX.T).diagonal()*K
def mat(t, q, s):
    x, y, z, w = q; R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]); M = np.eye(4); M[:3, :3] = R*s; M[:3, 3] = t; return M
def slerp(a, b, f): b = b if a@b > 0 else -b; q = a*(1-f)+b*f; return q/np.linalg.norm(q)
for a in G['animations']:
    ch = {(c_['target']['node'], c_['target'].get('path')): (E.dado(g, a['samplers'][c_['sampler']]['input']), E.dado(g, a['samplers'][c_['sampler']]['output'])) for c_ in a['channels'] if c_['target']['path'] in ('translation', 'rotation')}; fim = max(t[-1] for t, _ in ch.values()); pior = (0, 0); ne = 0; ts = np.linspace(0, fim, max(2, int(fim*15)+1))
    for t in ts:
        gl = {}
        def loc(i):
            q = G['nodes'][i]; tr, ro = np.array(q.get('translation', [0, 0, 0.])), np.array(q.get('rotation', [0, 0, 0, 1.]))
            for nome_, tipo in (('translation', 0), ('rotation', 1)):
                if (i, nome_) in ch:
                    T, X = ch[i, nome_]; X = X.reshape(len(T), -1).astype(float); h = int(np.clip(np.searchsorted(T, t)-1, 0, max(len(T)-2, 0))); f = 0 if len(T) < 2 else np.clip((t-T[h])/max(T[h+1]-T[h], 1e-9), 0, 1); v = X[h] if len(T) < 2 else (slerp(X[h], X[h+1], f) if tipo else X[h]*(1-f)+X[h+1]*f)
                    if tipo: ro = v
                    else: tr = v
            return mat(tr, ro, np.array(q.get('scale', [1, 1, 1.])))
        def glob(i):
            if i not in gl: gl[i] = (glob(pai[i])@loc(i)) if i in pai else loc(i)
            return gl[i]
        M = np.array([glob(j)@b for j, b in zip(J, IB)]); P = np.einsum('vk,vkij,vj->vi', W, M[Q], V)[:, :3]; H = np.linalg.inv(M[J.index(ic)]); P = P@H[:3, :3].T+H[:3, 3]; d = 1-np.linalg.norm((P-c[:3])/r, axis=1); x = d.max()*r.mean()*100; ne += x > .3
        if x > pior[0]: pior = (x, t)
    if pior[0] > .3: print(f"{n} {a['name']}: {pior[0]:.1f} cm em {pior[1]:.2f} s; {100*ne//len(ts)}% do clipe")
print(n, 'fim')
