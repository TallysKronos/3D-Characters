"""Confere os 34 clipes de um traje vestido: python mede.py traje nome
 mao na cabeca: quanto a mao ou o antebraco entram na mascara, no capuz ou no capacete (elipsoide em volta do que esta preso a cabeca)
 pe no chao: quanto a sola ou a nadadeira descem abaixo do chao, e quanto o tamer sem traje ja descia"""
import sys; from exporta import *
def mat(t, q, s):
    x, y, z, w = q; R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]); M = np.eye(4); M[:3, :3] = R*s; M[:3, 3] = t; return M
def slerp(a, b, f): b = b if a@b > 0 else -b; q = a*(1-f)+b*f; return q/np.linalg.norm(q)
def malha_(g, nome): p = next(m for m in g.G['meshes'] if m['name'] == nome)['primitives'][0]['attributes']; return E.dado(g, p['POSITION']), E.dado(g, p['JOINTS_0']), E.dado(g, p['WEIGHTS_0'])
t, n = sys.argv[1:3]; g = E.abre(f'{AQ}/saida/{t}/{n}_vestido.glb'); b = E.abre(f'{AQ}/../armaduras/saida/base/{n}.glb'); G_ = g.G; J = G_['skins'][0]['joints']; IB = E.dado(g, G_['skins'][0]['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1); nm = [q['name'] for q in G_['nodes']]; pai = {c: i for i, q in enumerate(G_['nodes']) for c in q.get('children', [])}; sel = lambda V, Q, W, k: (np.c_[V[k], np.ones(k.sum())], Q[k], W[k]); em = lambda Q, W, *x: (W*np.isin(Q, [i for i, j in enumerate(J) if any(y in nm[j] for y in x)])).sum(1) > .9
V, Q, W = malha_(g, 'Traje'); mao = sel(V, Q, W, em(Q, W, 'Hand', 'Index', 'Middle', 'Ring', 'Little', 'Thumb', 'LowerArm')); pe = sel(V, Q, W, em(Q, W, 'Foot', 'Toes')); cab = V[em(Q, W, 'Head')]; B, BQ, BW = malha_(b, 'Botas'); assert [b.G['nodes'][j]['name'] for j in b.G['skins'][0]['joints']] == [nm[j] for j in J]; bt = sel(B, BQ, BW, em(BQ, BW, 'Foot', 'Toes')); tem = hasattr(importlib.import_module(t), 'cabelo'); ih = J.index(nm.index('Head'))
if tem: lo, hi = np.percentile(cab, 1, 0), np.percentile(cab, 99, 0); ce, ra = (lo+hi)/2, (hi-lo)/2*.96
print(t, n)
for a in G_['animations']:
    ch = {(c['target']['node'], c['target'].get('path')): (E.dado(g, a['samplers'][c['sampler']]['input']), E.dado(g, a['samplers'][c['sampler']]['output'])) for c in a['channels'] if c['target']['path'] in ('translation', 'rotation')}; fim = max(x[-1] for x, _ in ch.values()); r = []
    for tt in np.linspace(0, fim, max(2, int(fim*12)+1)):
        gl = {}
        def loc(i):
            q = G_['nodes'][i]; tr, ro = np.array(q.get('translation', [0, 0, 0.])), np.array(q.get('rotation', [0, 0, 0, 1.]))
            for no, tp in (('translation', 0), ('rotation', 1)):
                if (i, no) in ch:
                    T, X_ = ch[i, no]; X_ = X_.reshape(len(T), -1).astype(float); h = int(np.clip(np.searchsorted(T, tt)-1, 0, max(len(T)-2, 0))); f = 0 if len(T) < 2 else np.clip((tt-T[h])/max(T[h+1]-T[h], 1e-9), 0, 1); v = X_[h] if len(T) < 2 else (slerp(X_[h], X_[h+1], f) if tp else X_[h]*(1-f)+X_[h+1]*f)
                    if tp: ro = v
                    else: tr = v
            return mat(tr, ro, np.array(q.get('scale', [1, 1, 1.])))
        def glob(i):
            if i not in gl: gl[i] = (glob(pai[i])@loc(i)) if i in pai else loc(i)
            return gl[i]
        M = np.array([glob(j)@x for j, x in zip(J, IB)]); pos = lambda s: np.einsum('vk,vkij,vj->vi', s[2], M[s[1]], s[0])[:, :3]; d = 0
        if tem: P = pos(mao); H = np.linalg.inv(M[ih]); P = P@H[:3, :3].T+H[:3, 3]; d = max((1-np.linalg.norm((P-ce)/ra, axis=1)).max()*ra.mean()*100, 0)
        r.append((d, -pos(pe)[:, 1].min()*100, -pos(bt)[:, 1].min()*100))
    r = np.array(r); s = []
    if r[:, 0].max() > .5: s.append(f'mao na cabeca {r[:, 0].max():.1f} cm em {100*(r[:, 0] > .5).mean():.0f}%')
    k = r[:, 1]-np.maximum(r[:, 2], 0)
    if k.max() > 1 and 'montado' not in a['name'] and 'escalar' not in a['name']: s.append(f'pe no chao {r[np.argmax(k), 1]:.1f} cm (sem traje {r[np.argmax(k), 2]:.1f}) em {100*(k > 1).mean():.0f}%')
    if s: print('  ', a['name'], '; '.join(s))
