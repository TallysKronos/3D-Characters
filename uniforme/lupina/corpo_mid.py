"""Motor dos clipes da forma Mid: poses em medidas do corpo -> ossos, com cinematica inversa nas quatro patas e molas em cauda, orelhas, chamas, saia, fitas e cabelo.
Eixos: x = direita da pessoa, y = alto, -z = frente; origem no chao, sob o quadril. Metros do corpo masculino, levados aos outros pela perna (K.e) e pelo braco (K.ar)."""
import sys, os, math, pickle, numpy as np
AQL = os.path.dirname(os.path.abspath(__file__)); UN = os.path.join(AQL, '..'); sys.path[:0] = [UN]
import vrm; from animar import q2m, m2q, slerp, LADO
v3 = lambda *a: np.array(a, float); un = lambda v: v/max(1e-9, np.linalg.norm(v)); FPS = 60; UPy = v3(0, 1, 0)
def eu(p, y=0, r=0):
    """p = inclina para a frente, y = vira para a esquerda, r = tomba para a direita (graus)"""
    p, y, r = np.radians([-p, y, -r]); cx, sx, cy, sy, cz, sz = np.cos(p), np.sin(p), np.cos(y), np.sin(y), np.cos(r), np.sin(r); return np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])@np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])@np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
def gira(eixo, g): return q2m(np.r_[un(np.asarray(eixo, float))*math.sin(g/2), math.cos(g/2)])
def meio(A, B, t): return A if t <= 0 else B if t >= 1 else q2m(slerp(m2q(A), m2q(B), t))
def base(d, n): d = un(d); n = un(n-d*(n@d)); return np.stack([d, n, np.cross(d, n)], 1)
def dois(a, alvo, l1, l2, polo):
    """dobra a cadeia de dois ossos ate o alvo; devolve os dois rumos e quanto faltou"""
    d = alvo-a; L = np.linalg.norm(d); m = min(max(L, abs(l1-l2)*1.02+1e-4), (l1+l2)*.997); f = d/max(L, 1e-9); p = polo-f*(polo@f); p = un(p) if np.linalg.norm(p) > 1e-6 else un(np.cross(f, v3(1, .1, .1))); c = (l1*l1+m*m-l2*l2)/(2*l1*m); s = math.sqrt(max(0, 1-c*c)); j = a+f*l1*c+p*l1*s; return un(j-a), un(a+f*m-j), p, max(0, L-m)
SOLTO = dict(hip=(0, 0, 0), rh=(0, 0, 0), sp=(0, 0, 0), hd=(0, 0, 0), me=(-.3, -.85, -.1), md=(.3, -.85, -.1), we=0., wd=0., de=(-.2, -1, -.2), dd=(.2, -1, -.2), ne=(1, 0, 0), nd=(-1, 0, 0), ce=(-.4, 0, 1), cd=(.4, 0, 1), pe=(0, 0, 0), pd=(0, 0, 0), fe=(0, 0), fd=(0, 0), je=(-.25, 0, -1), jd=(.25, 0, -1), ge=.2, gd=.2, ab=.3, rb=(0, 0, 0), orl=(0, 0), pwe=0., pwd=0., te=1., td=1., olho=(0, 0), chama=1.)
PARADO = {'pe', 'pd', 'fe', 'fd', 'we', 'wd', 'pwe', 'pwd', 'te', 'td'}
def P(b, **k): return {**b, **k}
def espelha(q):
    """a mesma pose para o outro lado"""
    o = dict(q); X = lambda v: (-v[0],)+tuple(v[1:]); Y = lambda v: (v[0], -v[1], -v[2])
    for a, b in (('me', 'md'), ('de', 'dd'), ('ne', 'nd'), ('ce', 'cd'), ('pe', 'pd'), ('je', 'jd')): o[a], o[b] = X(q[b]), X(q[a])
    for a, b in (('we', 'wd'), ('ge', 'gd'), ('pwe', 'pwd'), ('te', 'td')): o[a], o[b] = q[b], q[a]
    o['fe'], o['fd'] = (q['fd'][0], -q['fd'][1]), (q['fe'][0], -q['fe'][1]); o['hip'] = X(q['hip'])
    for a in ('rh', 'sp', 'hd', 'rb'): o[a] = Y(q[a])
    return o
class K:
    """um tamer na forma Mid"""
    def __init__(s, n):
        s.n = n; s.m = pickle.load(open(f'{UN}/_dados/{n}_mid.pkl', 'rb')); s.g, I = vrm.constroi(n, dados=s.m); s.__dict__.update(I); o = s.ordem; s.nj = len(o); s.pi = [s.ix[s.pai[b]] if s.pai[b] else -1 for b in o]; T = s.T; s.t0 = np.array([T[b]-(T[s.pai[b]] if s.pai[b] else 0) for b in o]); s.Ra = np.array([s.R[b] for b in o]); s.Pa = np.array([s.A[b] for b in o])
        s.lp = T['LeftUpperLeg'][1]-T['LeftFoot'][1]; s.e = s.lp/.684; L = lambda a, b: np.linalg.norm(T[a]-T[b]); s.l = {l: (L(l+'UpperArm', l+'LowerArm'), L(l+'LowerArm', l+'Hand'), L(l+'UpperLeg', l+'LowerLeg'), L(l+'LowerLeg', l+'Foot')) for l in ('Left', 'Right')}; s.ar = sum(s.l['Left'][:2]); s.nomes = sorted(s.m['morfs']); s.ombro = abs(T['LeftUpperArm'][0])
        s.falta = 0.
    def resolve(s, q):
        """pose -> giros de mundo por osso (os que nao entram aqui herdam do pai) e posicao do quadril"""
        W = {}; T = s.T; e = s.e; H = T['Hips']+np.array(q['hip'])*e; W['Hips'] = eu(*q['rh']); sp = np.array(q['sp'], float); W['Spine'] = W['Hips']@eu(*(sp*.42)); W['Chest'] = W['Spine']@eu(*(sp*.58)); pos = {'Hips': H}
        def desce(b, p): pos[b] = pos[p]+W[p]@(T[b]-T[p])
        for b, p in (('Spine', 'Hips'), ('Chest', 'Spine'), ('Neck', 'Chest')): desce(b, p)
        hd = eu(*q['hd']); W['Neck'] = meio(W['Chest'], hd, .45); W['Head'] = hd; desce('Head', 'Neck'); falta = {}
        for l, k, x in (('Left', 'e', -1.), ('Right', 'd', 1.)):
            U, F, M, S = l+'UpperArm', l+'LowerArm', l+'Hand', l+'Shoulder'; desce(S, 'Chest'); C = W['Chest']; w = q['w'+k]; W[S] = C; m = np.array(q['m'+k], float)
            alvo_c = pos['Chest']+C@(T[U]-T['Chest']+m*s.ar); alvo_w = v3(x*s.ombro+m[0]*e, m[1]*e, m[2]*e); alvo = alvo_c*(1-w)+alvo_w*w if w not in (0, 1) else alvo_w if w else alvo_c
            if 'alvo'+k in q: alvo = np.asarray(q['alvo'+k], float)
            R_ = meio(C, np.eye(3), w); polo = R_@v3(*q['c'+k]); l1, l2 = s.l[l][:2]; d0 = v3(x, 0, 0)
            a = pos[S]+C@(T[U]-T[S]); v = C.T@un(alvo-a); g = math.acos(float(np.clip(v@d0, -1, 1))); up = max(0, v[1])*.30+max(0, -v[2])*.30+max(0, -v[0]*x)*.12+max(0, np.linalg.norm(alvo-a)/s.ar-.9)*.6
            if g > 1e-3: W[S] = C@gira(np.cross(d0, un(v*[1, max(v[1], -.2)*1. if v[1] else 0, 1]*np.array([1, 1, 1])+1e-6)), min(up*g, .42))
            pos[U] = pos[S]+W[S]@(T[U]-T[S]); a, b, p, fa = dois(pos[U], alvo, l1, l2, polo); falta[M] = fa; f0 = base(d0, v3(0, 0, 1)); W[U] = base(a, p)@f0.T; W[F] = base(b, p+a*0)@f0.T; pos[F] = pos[U]+a*l1; pos[M] = pos[F]+b*l2
            hw = base(R_@v3(*q['d'+k]), R_@v3(*q['n'+k]))@base(d0, v3(0, -1, 0)).T; W[M] = hw; r = W[F].T@hw; tw = math.atan2(r[2, 1]-r[1, 2], r[1, 1]+r[2, 2]); W[F] = W[F]@gira(v3(1, 0, 0), tw*.55)
            # pata de tras: a sola gira em volta da bola do pe
            U, F, M, D = l+'UpperLeg', l+'LowerLeg', l+'Foot', l+'Toes'; desce(U, 'Hips'); f = q['f'+k]; Rf = eu(f[0], f[1]); bola = T[D]*[1, 0, 1]+v3(0, T[D][1], 0); pe = np.array(q['p'+k], float)*e; c = bola+pe; alvo = c+Rf@(T[M]-T[D]); pw = q['pw'+k]
            if pw: alvo = alvo*(1-pw)+(H+W['Hips']@(T[M]-T['Hips']+np.array(q['p'+k])*e))*pw; Rf = meio(Rf, W['Hips']@eu(f[0], f[1]), pw)
            l1, l2 = s.l[l][2:]; P0 = meio(np.eye(3), W['Hips'], .5)@v3(*q['j'+k]); a, b, p, fa = dois(pos[U], alvo, l1, l2, P0); falta[M] = fa; g0 = lambda d: base(d, v3(0, 0, -1)); W[U] = base(a, p)@g0(un(T[F]-T[U])).T; W[F] = base(b, p)@g0(un(T[M]-T[F])).T; pos[F] = pos[U]+a*l1; pos[M] = pos[F]+b*l2; W[M] = Rf; tp = float(np.clip(f[0], -5, 62))*q['t'+k]; W[D] = Rf@eu(-tp)
            # dedos
            g = q['g'+k]; sg = -x
            for i, n_ in enumerate(('Index', 'Middle', 'Ring', 'Little')):
                pr = W[M]@gira(UPy, math.radians((1.5-i)*7*q['ab']*x))
                for j, z in zip(('Proximal', 'Intermediate', 'Distal'), (62, 78, 48)): pr = pr@gira(v3(0, 0, 1), math.radians(sg*(g*z)+(0 if g >= 0 else 0))); W[l+n_+j] = pr
            pr = W[M]@gira(UPy, math.radians(x*(14*q['ab']-30*max(g, 0))))
            for j, z in zip(('Proximal', 'Intermediate', 'Distal'), (18, 30, 30)): pr = pr@gira(v3(0, 0, 1), math.radians(sg*g*z)); W[l+'Thumb'+j] = pr
        s.falta = falta; ox, oy = q['olho']
        for l in ('Left', 'Right'): W[l+'Eye'] = W['Head']@eu(-oy*10, ox*14)
        return W, H
    def local(s, W, H):
        R = np.tile(np.eye(3), (s.nj, 1, 1)); G = np.zeros((s.nj, 3, 3))
        for j, b in enumerate(s.ordem): p = s.pi[j]; pw = G[p] if p >= 0 else np.eye(3); G[j] = W.get(b, pw); R[j] = pw.T@G[j]
        return R
    def mundo(s, R, H):
        """R[f, osso] locais -> mundo"""
        G = np.zeros_like(R); X = np.zeros(R.shape[:2]+(3,))
        for j, p in enumerate(s.pi):
            t = H if j == s.ix['Hips'] else np.broadcast_to(s.t0[j], (len(R), 3))
            if p < 0: G[:, j] = R[:, j]; X[:, j] = t
            else: G[:, j] = G[:, p]@R[:, j]; X[:, j] = X[:, p]+np.einsum('fij,fj->fi', G[:, p], t)
        return G, X
    def pele(s, G, X, sel=None):
        k = np.arange(len(s.V)) if sel is None else sel; M = G@s.Ra; o = np.zeros((len(G), len(k), 3))
        for c in range(4): j = s.JO[k, c]; o += s.WE[k, c][None, :, None]*(np.einsum('fnij,nj->fni', M[:, j], s.V[k]-s.Pa[j])+X[:, j])
        return o
# ---------------------------------------------------------------- tempo
def curva(t, Y, x, repete=False, para=False):
    """passa por todas as chaves; para=True: chega e sai parado (contatos)"""
    t = np.asarray(t, float); Y = np.asarray(Y, float); n = len(t); m = np.zeros_like(Y)
    if n == 1: return np.repeat(Y, len(x), 0)
    if not para:
        h = np.diff(t); d = np.diff(Y, axis=0)/h[:, None]
        for i in range(n):
            if 0 < i < n-1: a, b, ha, hb = d[i-1], d[i], h[i-1], h[i]
            elif repete: a, b, ha, hb = d[-1], d[0], h[-1], h[0]
            else: continue
            m[i] = np.where(a*b > 0, (a*hb+b*ha)/(ha+hb), .0); lim = 3*np.minimum(abs(a), abs(b)); m[i] = np.clip(m[i], -lim, lim)
    i = np.clip(np.searchsorted(t, x, 'right')-1, 0, n-2); h = (t[i+1]-t[i])[:, None]; u = np.clip(((x-t[i])[:, None])/h, 0, 1); a, b = Y[i], Y[i+1]; return a*(2*u**3-3*u*u+1)+b*(3*u*u-2*u**3)+(m[i]*(u**3-2*u*u+u)+m[i+1]*(u**3-u*u))*h
def chaves(ks, F, repete=False, livre=()):
    """ks = [(quadro a 30/s, pose, face)] -> lista de poses a FPS"""
    x = np.arange(F*FPS//30+1)*30/FPS; t = [k[0] for k in ks]; o = [{} for _ in x]
    for c in SOLTO:
        Y = [np.atleast_1d(np.asarray(k[1][c], float)) for k in ks]; r = curva(t, Y, x, repete, c in PARADO and c not in livre)
        for i in range(len(x)): o[i][c] = tuple(r[i]) if isinstance(SOLTO[c], tuple) else float(r[i][0])
    fs = sorted({f for k in ks for f in k[2]}); Y = [[k[2].get(f, 0) for f in fs] or [0] for k in ks]; r = np.clip(curva(t, Y, x, repete), 0, 1)
    for i in range(len(x)): o[i]['face'] = dict(zip(fs, r[i]))
    return o
# ---------------------------------------------------------------- molas
def mola(alvo, ac, dt, w, z, rep, peso=1.):
    """rumo que persegue o alvo (mundo, por quadro) com atraso; ac = aceleracao da raiz"""
    F = len(alvo); u = alvo[0].copy(); v = np.zeros(3); o = np.zeros((F, 3)); sub = 4; h = dt/sub
    for volta in range(5 if rep else 1):
        for i in range(F-1 if rep else F):
            o[i] = u
            if i == F-1: break
            for k in range(sub): a_ = alvo[i]+(alvo[i+1]-alvo[i])*(k+1)/sub; f = w*w*(a_-u)-2*z*w*v-ac[i]*peso; f -= u*(f@u); v = v+h*f; v -= u*(v@u); u = un(u+h*v)
        if rep: o[-1] = u
    if rep:                                              # a emenda fecha exata
        d = o[-1]-o[0]
        for i in range(F): o[i] = un(o[i]-d*i/(F-1))
    return o
def menorgiro(a, b): v = np.cross(a, b); c = float(np.clip(a@b, -1, 1)); n = np.linalg.norm(v); return np.eye(3) if n < 1e-7 else gira(v/n, math.atan2(n, c))
CADEIAS = [('LeftEar', 26., .5, .02), ('RightEar', 26., .5, .02), ('HairFringe', 24., .6, .02), ('HairFringe2', 20., .5, .03), ('HairTop', 24., .6, .02), ('HairTop2', 20., .5, .03), ('HairSideLeft', 17., .5, .05), ('HairSideLeft2', 14., .45, .05), ('HairSideRight', 17., .5, .05), ('HairSideRight2', 14., .45, .05), ('HairBack', 17., .5, .05), ('HairBack2', 14., .45, .05)]
def seg(I, b):
    """rumo de repouso do osso: ate o filho da cadeia ou, na ponta, o do pai"""
    f = [q for q in I.ordem if I.pai[q] == b]; f = [q for q in f if q.rstrip('12345678') == b.rstrip('12345678')]
    if f: return un(I.T[f[0]]-I.T[b])
    if 'Ear' in b: return un(v3(np.sign(I.T[b][0])*.25, 1, 0))
    if 'Cord' in b or 'Coat' in b or 'Ribbon' in b: return v3(0, -1., 0)
    if 'Hair' in b: return dict(HairFringe=un(v3(0, -.4, -1)), HairTop=un(v3(0, 1, .2)), HairBack=un(v3(0, -1, .4))).get(b.rstrip('2'), un(v3(np.sign(I.T[b][0]), -1.2, .1)))
    return un(I.T[b]-I.T[I.pai[b]])
def secundario(I, R, H, q, ex, nome):
    """R locais do corpo -> soma cauda, orelhas, chamas, saia, fitas, cordoes e cabelo"""
    F = len(R); dt = 1/FPS; rep = bool(ex.get('repete')); T_ = (F-1)*dt; t = np.arange(F)*dt; ix = I.ix; raiz = np.zeros((F, 3))
    if 'avanco' in ex: raiz[:, 2] = -np.array(ex['avanco'])
    if 'altura' in ex: raiz[:, 1] = ex['altura']
    if 'raiz' in ex: r = np.array(ex['raiz']); raiz[:, 2] = -r[:, 0]; raiz[:, 1] = r[:, 1]
    G, X = I.mundo(R, H); vento = ex.get('velocidade', 0.)
    def ac(p):
        p = p+raiz
        if rep: d = p[-1]-p[0]; z = np.concatenate([p[-7:-1]-d, p, p[1:7]+d]); a = np.gradient(np.gradient(z, dt, axis=0), dt, axis=0); a = (a[:-2]+a[1:-1]+a[2:])/3; a = a[5:-5]
        else: a = np.gradient(np.gradient(p, dt, axis=0), dt, axis=0); a = np.concatenate([a[:1], (a[:-2]+a[1:-1]+a[2:])/3, a[-1:]])
        return np.clip(a, -30, 30)
    cic = lambda f: 2*np.pi*max(1, round(f*T_))/T_ if rep else 2*np.pi*f
    def poe(b, alvo, w, z, pa, base_=None):
        """alvo = rumo pedido (mundo); base_ = giro de mundo sobre o qual o rumo de repouso gira"""
        j = ix[b]; p = I.pi[j]; d0 = seg(I, b); B = G[:, p] if base_ is None else base_; u = mola(alvo, ac(X[:, j]), dt, w, z, rep, pa)
        for i in range(F): g = B[i]@d0; Wj = menorgiro(g, u[i])@B[i]; R[i, j] = G[i, p].T@Wj; G[i, j] = Wj
        for c in I.ordem[j+1:]:
            k = ix[c]; a = I.pi[k]; f = c
            while a >= 0 and I.ordem[a] != b: a = I.pi[a]
            if a >= 0: G[:, k] = G[:, I.pi[k]]@R[:, k]; X[:, k] = X[:, I.pi[k]]+np.einsum('fij,j->fi', G[:, I.pi[k]], I.t0[k])
    # cauda: segue so em parte a inclinacao do quadril; pose = (sobe, vira, enrola)
    hy = []; 
    for i in range(F): f = G[i, ix['Hips']]@v3(0, 0, -1); f2 = un(f*[1, 0, 1]) if np.hypot(f[0], f[2]) > .2 else v3(0, 0, -1); hy.append(base(f2, UPy)@base(v3(0, 0, -1), UPy).T)
    w1, w2 = cic(.5), cic(1.); parado = max(0., 1-vento/2.5); amp = 1.
    for k in range(1, 8):
        b = f'Tail{k}'; d0 = seg(I, b); al = np.zeros((F, 3)); fase = -.55*k
        for i in range(F): s, v, c = q[i]['rb']; g = q[i].get('abana', 1.)*amp; bas = meio(hy[i], G[i, ix['Hips']], .30); al[i] = bas@eu(-(s*(1 if k < 4 else .7)+c*(k-1)*.5)*1. + (3+k*.8)*g*math.sin(w1*t[i]+fase), v*(.55+.15*k)+(3+1.8*k)*g*math.sin(w1*t[i]+fase+1.1)+2*g*math.sin(w2*t[i]+fase), 0)@d0
        if vento: al = np.array([un(a+v3(0, 0, .16*min(vento, 5)*(.3+.1*k))) for a in al])
        al = np.array([un(a*[1, 1, 1]+v3(0, max(0, (.16-x[1])*(3 if a[1] < 0 else 1)), 0)) for a, x in zip(al, X[:, ix[b]])]); poe(b, al, 15.-1.1*k, .55, .10)
    def incl(i, b):                                      # peito deitado ou arqueado: a chama do ombro sai de perto do rosto
        if b == 'TailFlame': return v3(0, 0, 0)
        c = G[i, ix['Chest']][:, 1]; h = G[i, ix['Head']][:, 1]; p = max(0, -c[2]); a = max(0, h[2]-.25); return v3((-1 if b[0] == 'L' else 1)*(.30*p+.9*a), 0, .75*p-.3*a)
    for b in ('TailFlame', 'LeftFlame', 'RightFlame'):
        for k in (1, 2):
            n = f'{b}{k}'; d0 = seg(I, n); fa = dict(TailFlame=0., LeftFlame=1.7, RightFlame=3.9)[b]+k*1.1; wa, wb = cic(.9), cic(1.7); pr = I.pi[ix[n]] if k == 1 else None; al = np.array([un(meio(hy[i], G[i, I.pi[ix[f'{b}1']]], .35)@d0+v3(.16*k*math.sin(wa*t[i]+fa), 0, .13*k*math.sin(wb*t[i]+fa)+.10*min(vento, 5)*k*.8)+incl(i, b)*(.35 if k == 1 else 1.2)) for i in range(F)]); poe(n, al, 13., .5, .12)
            # as chamas nascem e somem com a escala
    # orelhas: pose = (para tras, para fora)
    for l, x in (('Left', 1.), ('Right', -1.)):
        b = l+'Ear'; d0 = seg(I, b); al = np.zeros((F, 3))
        for i in range(F): a, o = q[i]['orl']; tq = ex.get('orelha', 0)*(max(0, math.sin(cic(.5)*t[i]+(0 if x > 0 else 2.)))**14)*16; al[i] = G[i, ix['Head']]@eu(-a-tq-vento*3.2, x*0, -x*o)@d0
        poe(b, al, 26., .5, .02)
    for b, w, z, pa in CADEIAS[2:]:
        if b not in ix: continue
        p = I.pi[ix[b]]; d0 = seg(I, b); al = np.array([un(G[i, p]@d0+v3(0, -.10, .055*min(vento, 5))) for i in range(F)]); poe(b, al, w, z, pa)
    # saia: a coxa empurra, a mola balanca
    L0, L1, L2 = LADO[I.n]; Rh = G[:, ix['Hips']]; up = Rh[:, 1, :]; pv = np.clip(np.degrees(np.arctan2(-up[:, 2], np.maximum(up[:, 1], .15)))*np.clip(up[:, 1]*1.6, 0, 1), -20, 45); fl = {}
    for l, s in (('Left', -1), ('Right', 1)):
        d = np.einsum('fji,fj->fi', Rh, X[:, ix[l+'LowerLeg']]-X[:, ix[l+'UpperLeg']]); d0 = I.t0[ix[l+'LowerLeg']]; f = np.clip((np.degrees(np.arctan2(-d[:, 2], -d[:, 1])-math.atan2(-d0[2], -d0[1]))+75) % 360-75, -45, 150); fl[l] = f; a = np.clip(np.degrees(np.arctan2(s*d[:, 0], np.hypot(d[:, 1], d[:, 2]))-math.atan2(s*d0[0], math.hypot(d0[1], d0[2]))), -30, 80); fr, tr, aa = np.maximum(f, 0), np.maximum(-f, 0), np.maximum(a, 0); gx = np.maximum(fr-55, 0); b5 = np.clip(fr/8, 0, 1)*4
        tab = dict(Front=((fr*L2+b5, aa*.45), (fr*.10-gx*.45, 0*f)), Side=((fr*.42+gx*L0-tr*.35, aa*.75+fr*L1), (-gx*.2, 0*f)), Back=((-tr*.9-np.maximum(-pv, 0)*.2, aa*.3), (-tr*.15, 0*f)))
        for sg, ((p1, r1), (p2, r2)) in tab.items():
            for k, (pp, rr) in ((1, (p1, r1)), (2, (p2, r2))):
                b = f'{l}Coat{sg}{k}'
                if b not in ix: continue
                pj = I.pi[ix[b]]; ca = np.clip(pv*.5, 0, 30) if sg == 'Back' and k == 1 else 0*pv; al = np.array([un(G[i, pj]@eu(-pp[i], 0, s*rr[i])@v3(0, -1, 0)+v3(0, 0, .03*min(vento, 5) if sg != 'Front' else 0)+G[i, ix['Hips']]@v3(0, 0, -1)*0) for i in range(F)]); poe(b, al, 20., .6, .05)
    fm = np.maximum(np.maximum(fl['Left'], fl['Right']), 0)
    for k in (1, 2):
        b = f'Ribbon{k}'; al = np.array([un(meio(Rh[i], np.eye(3), .25)@eu(-(min(max(fm[i]-14, 0)*(.95 if k == 1 else .5)+3, 100)))@v3(0, -1, 0)+v3(0, 0, .02*min(vento, 5))) for i in range(F)]); poe(b, al, 14., .4, .10)
    for l in ('Left', 'Right'): b = l+'Cord'; al = np.array([un(v3(0, -1, .10*min(vento, 5))) for _ in range(F)]); poe(b, al, 13., .32, .16, np.array([G[i, I.pi[ix[b]]]@I_CORD(I, l) for i in range(F)]))
    return R
def I_CORD(I, l):
    """na pose T o antebraco esta deitado: a pontinha do cordao foi modelada com o braco caido"""
    return I.R[l+'LowerArm']
