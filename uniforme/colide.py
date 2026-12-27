"""Colisao do pano e dos bracos, resolvida no clipe inteiro de uma vez: para cada quadro custa atravessar e custa mudar depressa, e o caminho de menor custo sai sem tremor"""
import math, numpy as np
un = lambda v: v/max(1e-9, np.linalg.norm(v)); NB, NT = 24, 36
class Tubo:
    """perfil de uma parte do corpo no repouso (raio por altura e por angulo), preso a um osso"""
    def __init__(s, C, j, k, a, b):
        s.C, s.j, s.a = C, j, a; s.L = np.linalg.norm(b-a); s.e = un(b-a); u = np.cross(s.e, [0, 0, 1.]); s.u = un(u if np.linalg.norm(u) > .1 else np.cross(s.e, [1., 0, 0])); s.v = np.cross(s.e, s.u); t, g, r = s.pol(C.V[k]); s.R = np.zeros((NB, NT)); i, h = s.casa(t, g); m = (t >= 0) & (t < 1); np.maximum.at(s.R, (i[m], h[m]), r[m])
        for _ in range(3): z = s.R == 0; q = np.stack([np.roll(s.R, 1, 1), np.roll(s.R, -1, 1), np.vstack([s.R[:1], s.R[:-1]]), np.vstack([s.R[1:], s.R[-1:]])]); c = (q > 0).sum(0); s.R = np.where(z & (c > 0), q.sum(0)/np.maximum(c, 1), s.R)
    def pol(s, V): d = V-s.a; x, y = d@s.u, d@s.v; return d@s.e/s.L, np.arctan2(y, x), np.hypot(x, y)
    def casa(s, t, g): return np.clip((t*NB).astype(int), 0, NB-1), ((g/(2*np.pi)+1) % 1*NT).astype(int) % NT
    def fundo(s, W, P, X, folga=0.):
        """X[f, ..., 3] no mundo -> quanto cada ponto esta para dentro"""
        f = X.shape[0]; A = W[:, s.j]@s.C.Ra[s.j]; Y = np.einsum('fji,fnj->fni', A, X.reshape(f, -1, 3)-P[:, s.j][:, None])+s.C.Pa[s.j]; t, g, r = s.pol(Y); i, h = s.casa(t, g); return np.where((t > 0) & (t < 1), np.maximum(s.R[i, h]+folga-r, 0), 0).reshape(X.shape[:-1])
class Corpos:
    def __init__(s, C):
        ix = C.ix; g = lambda *n: np.nonzero(np.isin(C.dono, [ix[b] for b in n]))[0]; A = C.A; s.C = C; s.perna = []
        for l in ('Left', 'Right'): a, b, c = A[l+'UpperLeg'], A[l+'LowerLeg'], A[l+'Foot']; s.perna += [Tubo(C, ix[l+'UpperLeg'], g(l+'UpperLeg'), a+(b-a)*.22, b+(b-a)*.06), Tubo(C, ix[l+'LowerLeg'], g(l+'LowerLeg'), b-(b-a)*.10, c)]
        a, m, b = A['Hips'], A['Chest'], A['Neck']; t = g('Hips', 'Spine', 'Chest'); s.tronco = [Tubo(C, ix['Spine'], t, a-[0, .05, 0], m+(b-m)*.15), Tubo(C, ix['Chest'], t, m, b-(b-m)*.12)]; k = g('Bag'); s.lo, s.hi = np.percentile(C.V[k], 6, 0), np.percentile(C.V[k], 94, 0); s.jb = ix['Bag']; d = ('Thumb', 'Index', 'Middle', 'Ring', 'Little'); s.mao = {l: g(l+'LowerArm', l+'Hand', *[l+q+p for q in d for p in ('Proximal', 'Intermediate', 'Distal')]) for l in ('Left', 'Right')}
    def bolsa(s, W, P, X): A = W[:, s.jb]@s.C.Ra[s.jb]; f = len(X); Z = (np.einsum('fji,fnj->fni', A, X.reshape(f, -1, 3)-P[:, s.jb][:, None])+s.C.Pa[s.jb]).reshape(X.shape); return np.maximum(np.minimum(Z-s.lo, s.hi-Z).min(-1), 0)
def caminho(c, g, lam, rep):
    """c[f, k] custo do quadro f no valor g[k]; devolve o valor por quadro com lam*(mudanca)^2 (anel quando o clipe repete)"""
    F = len(c); q = np.concatenate([c[:-1]]*3) if rep else c; M = lam*(g[:, None]-g[None])**2; D = q[0].copy(); V = np.zeros(q.shape, int)
    for f in range(1, len(q)): t = D[:, None]+M; V[f] = t.argmin(0); D = t.min(0)+q[f]
    o = np.zeros(len(q), int); o[-1] = D.argmin()
    for f in range(len(q)-1, 0, -1): o[f-1] = V[f, o[f]]
    v = g[o]
    if rep: n = F-1; w = np.array([.25, .5, .25]); v = np.convolve(np.r_[v[n-2:2*n+3]], [1/16, 4/16, 6/16, 4/16, 1/16], 'valid'); return np.r_[v[:n], v[0]]
    return np.convolve(np.pad(v, 2, 'edge'), [1/16, 4/16, 6/16, 4/16, 1/16], 'valid')
def eixo_ang(e, t):
    c, s = np.cos(t), np.sin(t); x, y, z = np.moveaxis(e, -1, 0); C = 1-c; return np.stack([np.stack([c+x*x*C, x*y*C-z*s, x*z*C+y*s], -1), np.stack([y*x*C+z*s, c+y*y*C, y*z*C-x*s], -1), np.stack([z*x*C-y*s, z*y*C+x*s, c+z*z*C], -1)], -2)
def fora(X, chao, muro):
    """quanto cada ponto passa do chao (chao = altura por quadro ou None) e da parede (muro = (z da face por quadro, altura do topo por quadro))"""
    o = np.zeros(X.shape[:-1]); s = (-1,)+(1,)*(X.ndim-2)
    if chao is not None: o = np.maximum(o, chao.reshape(s)-X[..., 1])
    if muro is not None: z, t = muro; o = np.maximum(o, np.where(X[..., 1] < t.reshape(s)-.01, np.maximum(np.minimum(z.reshape(s)-X[..., 2], t.reshape(s)-X[..., 1]), 0), 0))
    return o
def casaco(C, B, W, P, R, rot, rep, chao, muro, sento=False, dobra=None):
    """abre (ou fecha) cada pano do casaco so o preciso; muda rot e R"""
    ix = C.ix; F = len(R); Rh = W[:, ix['Hips']]; SAI = dict(Front=(.45, -1), Side=(1, .0), Back=(.45, 1))
    for volta in range(2):
        for l, s in (('Left', -1), ('Right', 1)):
            for sg in ('Side', 'Front', 'Back'):
                for n, grade in ((1, np.arange(-54. if dobra is None else -72., 79, 6)), (2, np.arange(-42., 73, 6))):
                    cad = [ix[f'{l}Coat{sg}{i}'] for i in range(n, 3)]; b = cad[0]; w = np.where(np.isin(C.JO, cad), C.WE, 0); k = np.nonzero(w.sum(1) > .30)[0]; k = k[::max(1, len(k)//90)]; W, P = C.mundo(R, None if False else P[:, ix['Hips']]); X0 = C.pele(W, P, k); piv = P[:, b]; S = np.zeros_like(X0); M = W@C.Ra
                    for c in range(4): j = C.JO[k, c]; q = w[k, c]; S += q[None, :, None]*(np.einsum('fnij,nj->fni', M[:, j], C.V[k]-C.Pa[j])+P[:, j]-piv[:, None])
                    o = un(np.array([s*SAI[sg][0], 0, SAI[sg][1]])); e = np.einsum('fij,j->fi', Rh, np.cross([0, -1., 0], o)); Z = eixo_ang(e[:, None], np.radians(grade)[None]); X = X0[:, None]+np.einsum('fgij,fnj->fgni', Z-np.eye(3), S); pen = np.stack([t.fundo(W, P, X, .004) for t in B.perna]).max(0); pen = np.maximum(pen, fora(X, chao if chao is None or not (sento and sg == 'Front') else None, muro)); c = (np.minimum(pen, .08)**2).mean(-1)*4e6+(pen.max(-1)*1000)**1.5*.5+.030*grade**2*(1 if n == 1 else 1.4)
                    # abertura total do pano, medida no proprio osso: deita na coxa (ou abre de lado), nunca vira para cima do corpo
                    if dobra is not None: v0 = un(C.T[f'{l}Coat{sg}2']-C.T[f'{l}Coat{sg}1']); v = np.einsum('fij,j->fi', np.einsum('fji,fjk->fik', Rh, W[:, b]), v0); ab = np.degrees(np.arctan2(v@o, -v[:, 1])); mx = dict(Front=np.clip(dobra[l]+14, 45, 102), Side=np.full(F, 78.), Back=np.full(F, 62.))[sg]; c = c+1.2*np.maximum(ab[:, None]+grade-mx[:, None]-(0 if n == 1 else 8), 0)**2
                    a = caminho(c, grade, .30, rep)
                    if abs(a).max() < .3: continue
                    Zf = eixo_ang(e, np.radians(a)); pb = W[:, C.pi[b]]; nm = f'{l}Coat{sg}{n}'; rot[nm] = np.einsum('fji,fjk,fkl->fil', pb, Zf, pb)@rot[nm]; R[:, b] = rot[nm]
    return R
def joelhos(C, R, H, chao=True):
    """joelho que cai para tras, deita ou troca de lado: escolhe, no clipe inteiro, a posicao do joelho em volta do eixo quadril-tornozelo que fica na frente, fora do chao, perto da original e sem salto. Quadril, tornozelo e pe ficam onde estao"""
    ix = C.ix; tr = lambda q: np.swapaxes(q, 1, 2); F = len(R); mx = 0.; n = 60; g = np.arange(n)*2*np.pi/n
    for l, s in (('Left', -1), ('Right', 1)):
        W, P = C.mundo(R, H); u, f, m = ix[l+'UpperLeg'], ix[l+'LowerLeg'], ix[l+'Foot']; S, K0, Q = P[:, u], P[:, f], P[:, m]; Rh = W[:, ix['Hips']]; d = Q-S; d = d/np.linalg.norm(d, axis=1, keepdims=True); c = S+d*((K0-S)*d).sum(1, keepdims=True); h = np.linalg.norm(K0-c, axis=1, keepdims=True); a = np.cross(d, Rh[:, :, 0]); a = a/np.linalg.norm(a, axis=1, keepdims=True); b = np.cross(d, a); K = c[:, None]+h[:, None]*(np.cos(g)[None, :, None]*a[:, None]+np.sin(g)[None, :, None]*b[:, None])
        v = np.einsum('fji,fgj->fgi', Rh, K-S[:, None]); v = v/np.linalg.norm(v, axis=-1, keepdims=True); pr = un(np.array([.22*s, .12, -1.])); cu = 14*np.maximum(.45-v@pr, 0)**2*(h/.12)+30*((K-K0[:, None])**2).sum(-1)*.12+(900*np.maximum(.055-K[..., 1], 0)**2*4 if chao else 0)+3*np.maximum(-s*v[..., 0]-.05, 0); L = np.einsum('fji,fgj->fgi', Rh, K-S[:, None]); D = cu[0]; V = np.zeros((F, n), int)
        for i in range(1, F): t = D[:, None]+220*((L[i][None]-L[i-1][:, None])**2).sum(-1); V[i] = t.argmin(0); D = t.min(0)+cu[i]
        o = np.zeros(F, int); o[-1] = D.argmin()
        for i in range(F-1, 0, -1): o[i-1] = V[i, o[i]]
        k = L[np.arange(F), o]; q = np.pad(k, ((2, 2), (0, 0)), 'edge'); w = np.array([1, 3, 4, 3, 1])/12; k = sum(w[j]*q[j:j+F] for j in range(5)); k = np.einsum('fij,fj->fi', Rh, k)+S; e = k-c; e = e-d*(e*d).sum(1, keepdims=True); N = c+e/np.maximum(np.linalg.norm(e, axis=1, keepdims=True), 1e-6)*h; mv = np.linalg.norm(N-K0, axis=1)
        if mv.max() < .02: continue
        mx = max(mx, float(mv.max())); e0, e1 = K0-c, N-c; an = np.arctan2((np.cross(e0, e1)*d).sum(1), (e0*e1).sum(1)); Z = eixo_ang(d, np.where(h[:, 0] > 1e-3, an, 0)); Wu, Wf = Z@W[:, u], Z@W[:, f]; R[:, u] = tr(W[:, C.pi[u]])@Wu; R[:, f] = tr(Wu)@Wf; R[:, m] = tr(Wf)@W[:, m]
    return R, mx
def bracos(C, B, R, H, rep, presas):
    """afasta o punho do tronco e da bolsa so o preciso, com o cotovelo refeito; mao presa (na montaria, na parede, no mon) so abre o cotovelo. presas[lado] = peso por quadro (1 = presa). Devolve R e quanto mexeu (m)"""
    ix = C.ix; F = len(R); mex = {}
    for l, s in (('Left', -1), ('Right', 1)):
        for modo in ('punho', 'frente', 'cotovelo'):
            pr = presas[l]
            if modo != 'cotovelo' and pr.min() > .5: continue
            W, P = C.mundo(R, H); u, f, m = ix[l+'UpperArm'], ix[l+'LowerArm'], ix[l+'Hand']; S, E, Q = P[:, u], P[:, f], P[:, m]; a, b = np.linalg.norm(E-S, axis=1), np.linalg.norm(Q-E, axis=1); k = B.mao[l]; k = k[::max(1, len(k)//110)]; X0 = C.pele(W, P, k); Rc = W[:, ix['Spine']]; loc = np.einsum('fji,fj->fi', Rc, Q-P[:, ix['Spine']])*[1, 0, 1]; loc[:, 0] = np.where(s*loc[:, 0] < .06, s*.06, loc[:, 0]); di = np.einsum('fij,fj->fi', Rc, loc/np.linalg.norm(loc, axis=1, keepdims=True)); G = np.arange(0, .17, .012) if modo != 'cotovelo' else np.arange(-42., 79, 6)
            if modo == 'frente': di = -Rc[:, :, 2]*.85+Rc[:, :, 1]*.5
            def monta(v):
                """v[f] -> giros de mundo novos do braco e do antebraco e o punho"""
                if modo != 'cotovelo': T = Q+di*v[:, None]
                else: T = Q
                d = T-S; n = np.linalg.norm(d, axis=1); n2 = np.minimum(n, (a+b)*.999); d = d/n[:, None]; T = S+d*n2[:, None]; pl = E-S; pl = pl-d*(pl*d).sum(1, keepdims=True); q = np.linalg.norm(pl, axis=1, keepdims=True); pl = np.where(q > .01, pl/np.maximum(q, 1e-6), np.cross(d, Rc[:, :, 0]*s))
                if modo == 'cotovelo': pl = np.einsum('fij,fj->fi', eixo_ang(d, np.radians(v)*np.sign((np.cross(d, pl)*(Rc[:, :, 0]*s)).sum(1)+1e-9)), pl)
                x = (a*a-b*b+n2*n2)/(2*n2); h = np.sqrt(np.maximum(a*a-x*x, 0)); E2 = S+d*x[:, None]+pl*h[:, None]; return E2, T
            def gira(p, q):                            # menor giro por quadro que leva p em q
                p = p/np.linalg.norm(p, axis=1, keepdims=True); q = q/np.linalg.norm(q, axis=1, keepdims=True); e = np.cross(p, q); n = np.linalg.norm(e, axis=1); return eixo_ang(np.where(n[:, None] > 1e-9, e/np.maximum(n, 1e-9)[:, None], [1., 0, 0]), np.arctan2(n, (p*q).sum(1)))
            wa = np.where(C.JO[k] == f, C.WE[k], 0).sum(1); wb = np.where(C.JO[k] == u, C.WE[k], 0).sum(1); c = np.zeros((F, len(G)))
            for i, v in enumerate(G):
                E2, T = monta(np.full(F, v)); Zf = gira(Q-E, T-E2); Zu = gira(E-S, E2-S); X = (X0+(T-Q)[:, None])*(1-wa-wb)[None, :, None]+(np.einsum('fij,fnj->fni', Zf, X0-E[:, None])+E2[:, None])*wa[None, :, None]+(np.einsum('fij,fnj->fni', Zu, X0-S[:, None])+S[:, None])*wb[None, :, None]; pen = np.stack([t.fundo(W, P, X, .003) for t in B.tronco]).max(0); pen = np.maximum(pen, B.bolsa(W, P, X)); c[:, i] = (np.minimum(pen, .08)**2).mean(1)*4e6+(pen.max(1)*1000)**1.5*.5+((3500+3e5*pr)*v*v if modo != 'cotovelo' else .006*v*v)
            v = caminho(c, G, 9000. if modo != 'cotovelo' else .05, rep); mex[l+modo] = float(abs(v).max())
            if abs(v).max() < 1e-3: continue
            E2, T = monta(v); Wu = gira(E-S, E2-S)@W[:, u]; Wf = gira(Q-E, T-E2)@W[:, f]; pu = W[:, C.pi[u]]; tr = lambda q: np.swapaxes(q, 1, 2); R[:, u] = tr(pu)@Wu; R[:, f] = tr(Wu)@Wf; R[:, m] = tr(Wf)@W[:, m]
    return R, mex
