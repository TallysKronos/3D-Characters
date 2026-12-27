"""Os 24 clipes nas fantasias: o corpo repete o clipe do tamer de uniforme e a cauda, a fita e as abas do casaco balancam por conta propria (massa, mola, chao, parede e pernas).
uso: python anima_fantasias.py nome [look] [variante]   -> animados/fantasias/nome_look_variante.glb. Rode fantasias.py antes. Com foto no fim: so soma os clipes de tirar foto"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import sys, json, pickle, math, numpy as np, vrm, animar
from animar import q2m, m2q, un; AQ = vrm.AQ
class Corpo(animar.Corpo):
    def __init__(s, n, dados): s.g, I = vrm.constroi(n, False, False, None, dados); s.__dict__.update(I); s.n = n; s.Ra = np.array([I['R'][b] for b in s.ordem]); s.Pa = np.array([I['A'][b] for b in s.ordem]); s.T0 = np.array([I['T'][b]-(I['T'][I['pai'][b]] if I['pai'][b] else 0) for b in s.ordem]); s.pi = [s.ix[I['pai'][b]] if I['pai'][b] else -1 for b in s.ordem]; s.dono = s.JO[np.arange(len(s.JO)), s.WE.argmax(1)]
def raiz_de(ex, F):
    r = np.zeros((F, 3))
    if 'avanco' in ex: r[:, 2] = -np.array(ex['avanco'])
    if 'altura' in ex: r[:, 1] = ex['altura']
    if 'raiz' in ex: q = np.array(ex['raiz']); r[:, 2] = -q[:, 0]; r[:, 1] = q[:, 1]
    return r
VENTO = dict(andar=.9, correr=3.2, montado_andar=1.6, montado_correr=4.)      # avanco em m/s nos clipes que andam sem sair do lugar
class Capsulas:                                          # coxa, canela e tronco, com o raio medido na propria malha
    def __init__(s, C):
        s.C = C; s.c = []; T = C.T
        for a, b in [(l+'UpperLeg', l+'LowerLeg') for l in ('Left', 'Right')]+[(l+'LowerLeg', l+'Foot') for l in ('Left', 'Right')]+[('Hips', 'Chest')]:
            k = np.nonzero(np.isin(C.dono, [C.ix[a]]+([C.ix['Spine']] if a == 'Hips' else [])))[0]; d = C.A[b]-C.A[a]; L = d@d; t = np.clip((C.V[k]-C.A[a])@d/L, 0, 1); r = np.linalg.norm(C.V[k]-C.A[a]-t[:, None]*d, axis=1); s.c.append((C.ix[a], C.ix[b], float(np.quantile(r, .55))))
    def empurra(s, P, i, x, r):                          # P: posicoes de mundo dos ossos no instante; x: ponto solto
        for a, b, R in s.c:
            A, d = P[a], P[b]-P[a]; t = min(1, max(0, (x-A)@d/(d@d))); q = x-A-t*d; n = np.linalg.norm(q)
            if n < R+r: x = A+t*d+q*(R+r)/max(n, 1e-4)
        return x
def rx(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def rz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.]])
def ry(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def desvia(C, cap, ix, h, W, Pw, y, raios, chao, par, bo, rep, tipo, lado):
    """gira a peca inteira pela raiz so o preciso para sair das pernas, do tronco, do chao e da parede; o clipe e resolvido de uma vez, entao nao treme"""
    F = len(y); A1 = np.radians(np.arange(-75, 76, 15) if tipo != 'cauda' else np.arange(-90, 91, 15)); A2 = np.radians(np.arange(-15, 91, 15)*lado if tipo != 'cauda' else np.arange(-60, 61, 20)); est = np.array([(a, b) for a in A1 for b in A2]); FR = (.55, .85, 1.1) if tipo != 'cauda' else (.7, .95, 1.1); vira = lambda a, b: rz(b)@rx(a) if tipo != 'cauda' else ry(b)@rx(a); G = np.array([[vira(a*f, b*f) for a, b in est] for f in FR])       # o desvio se reparte pelos tres elos: o pano curva
    # vertices da peca seguindo a cadeia ja balancada, no quadril
    pts = []; p = np.repeat(y[:, None, 0], len(est), 1); pai = np.tile(np.eye(3), (F, 1, 1)); X0 = []
    for k in (1, 2, 3):
        v = np.nonzero(C.dono == ix[k-1])[0]; v = v[::max(1, len(v)//18)]; s0 = C.T0[ix[k]]; R = np.array([vrm.menor(p@s0, q)@p for p, q in zip(pai, y[:, k]-y[:, k-1])]); pai = R
        if len(v): L = C.V[v]-C.Pa[ix[k-1]]; X0.append(L+C.Pa[ix[k-1]]); pts.append(np.einsum('gab,fvb->fgva', G[k-1], np.einsum('fab,vb->fva', R, L))+p[:, :, None])
        p = p+np.einsum('gab,fb->fga', G[k-1], y[:, k]-y[:, k-1])
    Z = np.concatenate(pts, 2); X0 = np.concatenate(X0); base = np.zeros(len(X0))
    def dentro(P, X): 
        o = np.zeros(X.shape[:-1])
        for a, b, R in cap.c: A = P[:, a][:, None, None]; d = P[:, b][:, None, None]-A; t = np.clip(((X-A)*d).sum(-1)/(d*d).sum(-1), 0, 1); o = np.maximum(o, R+.006-np.linalg.norm(X-A-t[..., None]*d, axis=-1))
        return o
    base = np.maximum(dentro(C.Pa[None], X0[None, None])[0, 0], 0); folga = .010 if tipo != 'cauda' else 0
    X = np.einsum('fab,fgvb->fgva', W[:, h], Z)+Pw[:, h][:, None, None]; e = np.maximum(dentro(Pw, X)-base-folga, 0)
    if chao: e = np.maximum(e, .004-X[..., 1])
    if par is not None: e = np.maximum(e, np.where(X[..., 1] < bo-.01, np.maximum(-par-X[..., 2], 0), 0))
    e = np.maximum(e, 0); custo = 2.2e4*(e**2).mean(-1)+8e3*(e.max(-1)**2)+(.30 if tipo != 'cauda' else .10)*(est**2).sum(1)
    dif = ((est[:, None]-est[None])**2).sum(-1); M = 9.*dif+60.*dif**2; q = np.concatenate([custo[:-1]]*3) if rep else custo; D = q[0].copy(); V = np.zeros(q.shape, int)
    for f in range(1, len(q)): t = D[:, None]+M; V[f] = t.argmin(0); D = t.min(0)+q[f]
    o = np.zeros(len(q), int); o[-1] = D.argmin()
    for f in range(len(q)-1, 0, -1): o[f-1] = V[f, o[f]]
    a = est[o]; k = np.arange(-6, 7); w = np.exp(-.5*(k/2.2)**2); w /= w.sum()
    if rep: n = F-1; a = np.stack([sum(z*a[n+(np.arange(F) % n)+i, c] for i, z in zip(k, w)) for c in (0, 1)], 1)
    else: b = np.pad(a, ((6, 6), (0, 0)), 'edge'); a = sum(z*b[6+i:6+i+F] for i, z in zip(k, w))
    o = y.copy()
    for k in (1, 2, 3): H = np.array([vira(p*FR[k-1], b*FR[k-1]) for p, b in a]); o[:, k] = o[:, k-1]+np.einsum('fab,fb->fa', H, y[:, k]-y[:, k-1])
    return o
def limita(R, s, d, L, mx):                              # o elo nao dobra mais que mx radianos: sem chicote nem volta pelo avesso
    a = R@s/L; b = d/max(1e-6, np.linalg.norm(d)); c = float(np.clip(a@b, -1, 1)); t = math.acos(c)
    if t <= mx: return b*L
    e = b-a*c; n = np.linalg.norm(e); e = e/n if n > 1e-5 else np.cross(a, [1., 0, 0]); return (a*math.cos(mx)+e*math.sin(mx))*L
def cadeia(C, cap, c, nome, T, W, P, ex, raios):
    """giros locais dos tres elos de uma peca solta, quadro a quadro"""
    F = len(T); dt = T[1]-T[0]; ix = [C.ix[c[:-1]+str(k)] for k in range(4)]; h = C.pi[ix[0]]; pend = 'cauda' not in c; aba = 'aba' in c; rep = bool(ex.get('repete')); rz = raiz_de(ex, F); Pw = P+rz[:, None]; seg = [C.T0[i] for i in ix[1:]]; L = [np.linalg.norm(s) for s in seg]; sub = 4; N = F-1 if rep else F
    chao = not ex.get('assento') and 'parede' not in ex; par = ex.get('parede'); bo = ex.get('borda', 9.); rig = .10 if not pend else .045; g = np.array([0, -9.8, 0])*(.10 if not pend else .55); v0 = np.array([0, 0, VENTO.get(nome, 0.)]); arr = .035
    if nome == 'cair' and 'parede' not in ex: v0 = np.array([0, 5., 0])
    def alvo(f, u): j = min(f+1, F-1); return W[f, h]*(1-u)+W[j, h]*u, Pw[f]*(1-u)+Pw[j]*u
    def fixa(R): q, _ = np.linalg.qr(R); return q*np.sign(np.diag(q.T@R))
    Rh, Pf = alvo(0, 0.); x = [Pf[h]+Rh@C.T0[ix[0]]]
    for s in seg: x.append(x[-1]+Rh@s)
    x = np.array(x); ant = x.copy(); out = np.zeros((F, 4, 3))
    for volta in range(5 if rep else 1):
        ini = 0
        for f in range(N):
            for q in range(sub):
                if f == 0 and q == 0 and volta == 0:
                    if not rep:                          # clipe unico: assenta parado antes de comecar
                        for _ in range(240): x, ant = passo(C, cap, x, x+(x-ant)*0+0*x, Rh, Pf, h, ix, seg, L, rig, g, v0*0, arr, dt/sub, raios, chao, par, bo, pend, aba)
                Rh, Pf = alvo(f, q/sub); Rh = fixa(Rh)
                if rep and f == 0 and q == 0 and volta: d = Pf[h]+Rh@C.T0[ix[0]]-x[0]; pulo = rz[-1]-rz[0]; x = x-pulo; ant = ant-pulo
                x, ant = passo(C, cap, x, ant, Rh, Pf, h, ix, seg, L, rig, g, v0, arr, dt/sub, raios, chao, par, bo, pend, aba)
                if q == 0: out[f] = x
    if rep: out[-1] = out[0]+rz[-1]-rz[0]
    # de volta ao quadril, alisado no tempo, e vira giro
    loc = np.einsum('fji,fkj->fki', W[:, h], out-Pw[:, h][:, None]); k = np.arange(-4, 5); w = np.exp(-.5*(k/1.25)**2); w /= w.sum()
    if rep: y = sum(a*loc[(np.arange(F)+i) % (F-1)] for i, a in zip(k, w))
    else: e = np.concatenate([np.repeat(loc[:1], 4, 0), loc, np.repeat(loc[-1:], 4, 0)]); y = sum(a*e[4+i:4+i+F] for i, a in zip(k, w))
    y = desvia(C, cap, ix, h, W, Pw, y, raios, chao, par, bo, rep, 'cauda' if not pend else 'aba', 1 if y[0, 0, 0] > 0 else -1)
    o = {}; pai = np.tile(np.eye(3), (F, 1, 1))
    for j in range(3): d = np.einsum('fji,fj->fi', pai, y[:, j+1]-y[:, j]); R = np.array([vrm.menor(seg[j], v) for v in d]); o[ix[j]] = R; pai = pai@R
    return o
def passo(C, cap, x, ant, Rh, Pf, h, ix, seg, L, rig, g, v0, arr, dt, raios, chao, par, bo, pend, aba):
    n = x.copy(); n[0] = Pf[h]+Rh@C.T0[ix[0]]; v = x-ant; R = Rh
    for k in range(1, 4):
        p = x[k]+v[k]*(1-arr)+(g*dt+(v0*arr/dt*.12 if pend else v0*arr/dt*.05)*dt)*dt; m = n[k-1]+R@seg[k-1]; p = p+(m-p)*(rig*(1.5-.35*k)); d = p-n[k-1]; p = n[k-1]+d*L[k-1]/max(1e-6, np.linalg.norm(d))
        p = n[k-1]+limita(R, seg[k-1], p-n[k-1], L[k-1], (.95-.2*k if aba else .6))
        n[k] = p; R = vrm.menor(R@seg[k-1], p-n[k-1])@R
    return n, x
FEITO = {}
def amacia(q, rep, teto=11.):                            # tira tranco: alisa so em volta de onde o giro muda depressa demais
    F = len(q)
    def liga(q):
        for i in range(1, F): q[i] *= 1 if q[i]@q[i-1] >= 0 else -1
        return q
    q = liga(q)
    for _ in range(60):
        g = 2*np.degrees(np.arccos(np.clip(abs((q[1:]*q[:-1]).sum(1)), 0, 1))); t = np.zeros(F); d = abs(np.diff(g)); t[1:-1] = d; m = np.convolve((t > teto).astype(float), np.ones(7), 'same') > 0
        if not (t > teto).any(): break
        a = np.concatenate([q[-3:-1]*(1 if q[-1]@q[0] >= 0 else -1), q, q[1:3]*(1 if q[-1]@q[0] >= 0 else -1)]) if rep else np.pad(q, ((2, 2), (0, 0)), 'edge'); b = (a[:-4]+4*a[1:-3]+6*a[2:-2]+4*a[3:-1]+a[4:])/16; b /= np.linalg.norm(b, axis=1)[:, None]; q = np.where(m[:, None], b, q)
        if rep: q[-1] = q[0]*(1 if q[-1]@q[0] >= 0 else -1)
        q = liga(q)
    return q
def anima(n, look, var, so=()):
    nome = f'{n}_{look}_{var}'; D = pickle.load(open(f'{AQ}/_dados/{nome}.pkl', 'rb')); fim = pickle.load(open(f'{AQ}/_dados/{n}_final.pkl', 'rb')); C = Corpo(n, D); g = C.g; G = g.G; base = vrm.constroi(n)[1]['ordem']; cap = Capsulas(C); G['animations'] = []; no = next(i for i, x in enumerate(G['nodes']) if x['name'] == 'Rosto'); od = C.ordem; med = {}; guarda = {}
    raios = {}
    for c in D['cadeias']:
        r = [.01]*4
        for k in range(1, 4):
            j = C.ix[c[:-1]+str(k-1)]; q = np.nonzero(C.dono == j)[0]; a, b = C.A[c[:-1]+str(k-1)], C.A[c[:-1]+str(k)]
            if len(q): d = b-a; t = np.clip((C.V[q]-a)@d/(d@d), 0, 1); m = t > .5; r[k] = float(np.quantile(np.linalg.norm(C.V[q]-a-t[:, None]*d, axis=1)[m], .9)) if m.any() else .01
        raios[c] = r if 'aba' not in c else [.01]*4
    velho = pickle.load(open(f'{AQ}/_dados/{nome}_final.pkl', 'rb')) if so else {}
    for cl, (T, Q0, H, Wm, ex) in fim.items():
        F = len(T); Q = np.tile([0., 0, 0, 1], (F, len(od), 1))
        for j, b in enumerate(od):
            if b in base: Q[:, j] = Q0[:, base.index(b)]
        W, P = C.mundo(q2m(Q), H)
        if so and cl not in so: T, Q, H, Wm, ex = velho[cl]      # clipe ja pronto
        for c in D['cadeias'] if not so or cl in so else ():
            if (n, look, c, cl) not in FEITO: FEITO[n, look, c, cl] = cadeia(C, cap, c, cl, T, W, P, ex, raios[c])      # capuz e mascara usam a mesma cauda
            for j, R in FEITO[n, look, c, cl].items():
                q = amacia(np.array([m2q(a) for a in R]), bool(ex.get('repete')))
                Q[:, j] = q
        guarda[cl] = (T, Q, H, Wm, ex)
        if cl in animar.LOCO: T, Q, H, Wm = animar.denso(T, Q, H, Wm, ex)
        sa, ca = [], []; tt = g.dado(T.astype('<f4'), 'SCALAR', True); t1 = g.dado(np.zeros(1, '<f4'), 'SCALAR', True)
        def trilha(j, cam, v, tipo):
            p = np.ptp(v, axis=0).max() < 1e-5; v = v[:1] if p else v; sa.append(dict(input=t1 if p else tt, output=g.dado(v.astype('<f4').reshape(-1) if tipo == 'SCALAR' else v.astype('<f4'), tipo), interpolation='LINEAR')); ca.append(dict(sampler=len(sa)-1, target=dict(node=j, path=cam)))
        for j, b in enumerate(od):
            if np.ptp(Q[:, j], axis=0).max() < 1e-6 and abs(Q[0, j, 3]) > 1-1e-9 and (b in ('Root', 'LeftEye', 'RightEye') or b.endswith('_3')): continue
            trilha(j, 'rotation', Q[:, j], 'VEC4')
        trilha(C.ix['Hips'], 'translation', H, 'VEC3'); trilha(no, 'weights', Wm, 'SCALAR'); G['animations'].append(dict(name=cl, samplers=sa, channels=ca, extras=ex))
    pickle.dump(guarda, open(f'{AQ}/_dados/{nome}_final.pkl', 'wb')); os.makedirs(f'{AQ}/animados/fantasias', exist_ok=True); g.grava(f'{AQ}/animados/fantasias/{nome}.glb'); print(nome, len(fim), 'clipes', os.path.getsize(f'{AQ}/animados/fantasias/{nome}.glb')//1024, 'KB', {c: np.round(r, 3).tolist() for c, r in raios.items()})
if __name__ == '__main__':
    foto = 'foto' in sys.argv; loco = 'loco' in sys.argv; a = [x for x in sys.argv[1:] if x not in ('foto', 'loco')]; from fantasias import LOOKS
    for l, vs in LOOKS.items():
        for v in vs:
            if (len(a) < 2 or a[1] == l) and (len(a) < 3 or a[2] == v): anima(a[0], l, v, animar.FOTO if foto else animar.LOCO if loco else ())
