"""Traje de mergulho, pela prancha refs/mergulho.jpg: roupa justa verde com faixas menta, mascara de rosto inteiro com regulador, arnes, dois cilindros, mangueiras, cinto com bolsa, luvas, joelheiras e nadadeiras."""
from comum import *
COR = dict(verde=('3F7643', '2B5834', '5A9458'), mata=('1F4C40', '15362F', '2F6656'), menta=('8FDCBB', '62B394', 'C4F3DD'), creme=('FCF1D8', 'DCC9A6', 'FFFFFF'), preto=('3B3B44', '26262E', '5C5C68'), cinza=('7B7A7E', '57565C', 'A2A1A6'), metal=('A9A9B2', '7C7C88', 'E2E2EA'), petro=('2F9A9E', '1F7277', '5CC4C4'), amar=('FFD928', 'DDA414', 'FFF08A'), ciano=('35D2D8', '1E9FB4', 'DDFBFF'), noite=('26262E', '1B1B22', '3B3B44'))
class Pinta(Tinta2):
    LISO = dict(creme=('creme', -.28, .97), preto=('preto', -.22, .95), cinza=('cinza', -.25, .95), metal=('metal', -.2, .94), petro=('petro', -.25), amar=('amar', -.2), veda=('mata', -.2))
    def __init__(s, M): super().__init__(M, COR); s.m = Med(M)
    def p_teal(s, T):
        s.mat(T, 'verde', -.30); y = s.inv(s.M.D['sola']-T.P[:, 2]); x = abs(T.P[:, 0])/s.m.k; fr = T.P[:, 1]-s.m.zo
        xs = np.interp(y, [355, 372, 400, 432, 460], [58, 45, 34, 27, 30]); d = xs-x; d = np.where(y > 352, d, 9); d = np.where((fr > 14) & (T.n[:, 1] > .75), 9, d); s.faixa(T, 'mata', d); w = np.interp(y, [355, 380, 410, 460], [0, 5, 9, 10]); s.faixa(T, 'menta', np.where((fr < 6) & (y > 358), abs(x-xs-w/2)-w/2, 9), ink=1.2)
        z = np.where(T.n[:, 1] < 0, abs(T.P[:, 0])-2.2, 9); T.tinta(TINTA, z-1.3); T.tinta(COR['creme'][0], z)
    def p_manga(s, T):
        s.mat(T, 'verde', -.30); t, a, v, w = s.no_braco(T); lim = np.interp(t, [0, .3, .6, 1], [118, 100, 84, 70]); q = abs((a-190+180) % 360-180); s.faixa(T, 'mata', (q-lim)*.4); s.divisa(T)
    def p_calca(s, T): s.perna_(T); z = np.where(T.n[:, 1] < .1, abs(T.P[:, 0])-2., 9); z = np.maximum(z, s.inv(s.M.D['sola']-T.P[:, 2])-520); T.tinta(TINTA, z-1.3); T.tinta(COR['creme'][0], z)
    def p_perna(s, T): s.perna_(T)
    def perna_(s, T):
        s.mat(T, 'verde', -.30); y, a = s.na_perna(T); r = 36*s.M.g**.7/57.3; e = np.interp(y, [462, 485, 515, 550, 600, 690, 760, 800], [326, 314, 286, 260, 248, 246, 242, 242]); f = np.interp(y, [462, 520, 580, 640, 690, 730, 800], [318, 312, 318, 322, 312, 330, 336]); w = np.interp(y, [462, 500, 560, 640, 700, 760, 800], [7, 11, 9.5, 7, 4.5, 7.5, 6.5])
        s.faixa(T, 'mata', np.maximum(e-a, a-f)*r); q = np.where(y > 700, abs(a-72)-26, 9); s.faixa(T, 'mata', q*r); s.faixa(T, 'menta', abs(a-e)*r-w, ink=1.2)
    def p_grade(s, T): s.mat(T, 'preto', 2.); x, z = T.P[:, 0]-s.rg[0], T.P[:, 2]-s.rg[2]; k = np.maximum(abs(np.mod(z, 5.)-2.5)-1.05, np.hypot(x, z*1.1)-7.5); T.tinta('9A9AA4', k)
    def p_pala(s, T):                                    # nadadeira: moldura preta, duas canaletas azul-petroleo e a ponta amarela
        s.mat(T, 'preto', -.22, .97); u, v = s.uv_pala(T.P); x = abs(u); up = np.where(T.n[:, 2] > .05, 0, 9)
        c = np.maximum(abs(x-np.interp(v, [.1, 1], [.44, .47]))-np.interp(v, [.10, .3, 1], [.06, .15, .23]), np.maximum(.10-v, v-2)*2); s.faixa(T, 'petro', c*np.interp(v, [0, 1], [24, 52])*s.m.r+up, ink=1.3); q = (np.interp(x, [0, .35, .75, 1.], [.86, .83, .75, .72])-v)*100; s.faixa(T, 'amar', q, ink=1.5)
    def uv_pala(s, P): b = s.b; d = np.c_[-abs(P[:, 0]), P[:, 1]]-b.jz[:2]; c, n = np.cos(-b.gi), np.sin(-b.gi); yp = d[:, 0]*n+d[:, 1]*c+b.jz[1]; xp = d[:, 0]*c-d[:, 1]*n+b.jz[0]+s.M.D['pex']; v = (s.M.yy(b.t-(b.t-b.f)*.42)-yp)/s.cp; return xp/pala_larga(v, s.m.r), v
def pala_larga(v, r): return np.interp(v, [0, .18, .45, .8, .93, 1], [23, 29, 41, 53, 56, 55])*r
class Mascara:
    """bolha de vidro na frente do rosto: psi 0 = alto, 90 = esquerda da pessoa"""
    def __init__(s, M):
        s.m = m = Med(M); s.c = m.h(0, 210, 600); s.rx, s.rz = 57., 58.; s.pf = curva([0, 35, 65, 95, 130, 155, 180], [545, 568, 595, 606, 594, 574, 561]); s.p0 = 526
    def f(s, r, psi, e=0.):
        q = abs((psi+180) % 360-180); a = G(psi); z = np.cos(a); x = np.sin(a)*s.rx*(1-.13*max(-z, 0)**2); g = 1-(1-min(r, 1)**2.3)**.55; pr = s.p0+(float(s.pf(q))-s.p0)*g; p = s.c+[x*r*(1+e/60), 0, z*s.rz*r*(1+e/60)]; p[1] = s.m.P(pr)-e*(1-g*.7); return p
def mascara(M, P, m):
    k = Mascara(M); W = {'Head': 1.}; L = []; ps = np.arange(40)*9.; C = np.array([k.f(1., a) for a in ps]); fo = norma((C-k.c)*[1, .25, 1]); L.append(aro('moldura', 'creme', C, 6.2, 5.2, fo, W, 8)); L.append(aro('moldura_i', 'preto', C-fo*4.6+[0, .5, 0], 2.6, 3.2, fo, W, 6))
    A = np.array([C-fo*1, C+[0, 9, 0]-fo*2, C+[0, 14, 0]-fo*10]); V, F, U = anel(A, fora=lambda K: (K-k.c)*[1, 0, 1]); L.append(cola(Peca('vedacao', 'veda', 'uniforme', V, F, U, 1.2), W))
    c = m.h(0, 258, 557); n = norma([0, -1, -.42]); P.rg = c+n*12; L.append(torno('reg', 'creme', c, n, UP, [(-9, 13), (3, 15.5), (9, 15.5), (12, 13.5), (12.4, 10.5)], W, 16, dens=2.)); L.append(torno('reg_g', 'grade', c, n, UP, [(10, 11), (12.6, 10), (13.4, 1.)], W, 14, dens=2.6)); par(L, caixa('reg_o', 'creme', c+[-15, 3, 2], (5, 6, 5), W, 10, 4.))
    # tira em volta da cabeca, com fivela atras
    ya = m.H(190); l = M.linha(ya); th = np.r_[np.linspace(68, 292, 25)]; PN = []
    for a in th: p = M.cabeca(a, l, 1.); d = norma((p-m.h(0, 190, 620))*[1, 1, 0]); PN.append((np.r_[p[:2], M.zy(ya)]+d*tira_e(a, M), d))
    PN = [(k.f(1., 74.)+[2, 3, 0], norma([1, -.2, 0]))]+PN+[(k.f(1., -74.)+[-2, 3, 0], norma([-1, -.2, 0]))]; q, C, T, N = fita('tira', 'creme', PN, 7.5, 3., W, 40, e=.6); L.append(q); i = len(C)//2; L.append(fivela('tira_f', C[i], T[i], N[i], 11.5, 9.5, W, 2.6)); L.append(caixa('tira_p', 'preto', C[i]-N[i]*.5, (7, 1.5, 6), W, 8, 6.)); par(L, caixa('tira_c', 'creme', k.f(1., -74.)+[-3.5, 4, 0], (4, 9, 9), W, 12, 5.)); return L
def tira_e(a, M=None): return float(np.interp(abs((a+180) % 360-180), [60, 100, 130, 180], [5, 15, 10, 9]))+(M is not None and M.n == 'feminino')*5
def vidro(M):
    k = Mascara(M); v, te, td = cupula(lambda r, a, e: k.f(r*.985, a, e-1.), k.c); a, b = tela_vidro([196, 226, 240], 4, 34, [(-.60, .62, .035, .17, -44), (-.80, .36, .024, .06, -24), (.80, -.28, .028, .17, -20)], [176, 212, 234, 84]); return v, te, td, a, b
def cabelo(M, m):
    """franja dentro da mascara, lados por tras da moldura e a tira apertando o cabelo"""
    k = Mascara(M); md = k.m; h, tp = so_cabelo(m); V = m['V'].copy(); W = list(m['W']); pele = m['V'][m['T'][tp == 'pele']]; o = md.h(0, 190, 620)
    for i in h:
        p = V[i].copy(); x, z = p[0], p[2]-k.c[2]; psi = np.degrees(np.arctan2(x, z)); bo = k.f(1., psi); q = np.hypot(x, z)/max(np.hypot(bo[0], bo[2]-k.c[2]), 1); w = 0.
        if q < 1.0: lim = k.f(min(q, .96), psi)[1]+5; p[1] = max(p[1], lim); w = 1.
        elif q < 1.9: b_ = float(suave(35, 60, abs(psi))); f = float(suave(1.14+.2*b_, 1.45+.45*b_, q)); lim = bo[1]+6+3*b_; p[1] = p[1] if p[1] > lim else lim*(1-f)+p[1]*f; w = 1-f
        V[i] = p
        if w: W[i] = mistura((w, {'Head': 1.}), (1-w, W[i]))
    # tira
    a = V[h]-o; r = np.hypot(a[:, 0], a[:, 1]); az = np.degrees(np.arctan2(a[:, 0], -a[:, 1])); l = M.linha(md.H(190)); th = np.arange(0, 361, 10.); R = np.array([np.hypot(*((M.cabeca(t if t <= 180 else t-360, l, 1.)-o)[:2]))+tira_e(t, M) for t in th]); lim = np.interp(az % 360, th, R)-2+np.maximum(abs(a[:, 2])-13, 0)*1.7; lim = np.where(abs(az) < 62, 1e9, lim); f = np.minimum(1, lim/np.maximum(r, 1)); V[h, :2] = o[:2]+a[:, :2]*f[:, None]
    for i, z in zip(h, a[:, 2]):
        w = float(1-suave(8, 40, abs(z)))
        if w: W[i] = mistura((w, {'Head': 1.}), (1-w, W[i]))
    return V, W
def traje(M, P):
    m = P.m; r = m.r; X, Y = m.X, m.Y; L = corpo_base(M, P, m); wt = M.w_tronco; wp = M.w_perna; ch = {'Chest': 1.}
    # gola creme, folgada, e o pescoco
    yg = M.yt-M.D['rosto'][-1][0]
    L.append(pele_pescoco(M, 'veda', [(-2, -5, .6), (-2, -3, 2.), (-1, 6, 3.)])); g = M.g**.8; L.append(pele_pescoco(M, 'creme', [(-1, yg+12, 4), (-1, yg-13, 8*g), (-1, yg-17, 11*g), (-1, yg-14, 15.5*g), (-1, yg-3, 16.5*g), (-1, yg+6, 20*g), (-1, yg+26*g, 32*g)], nome='gola_c', n=24))
    # arnes: por cima do ombro, na frente ate o lado do corpo, e a tira do peito com as duas lentes
    PN = limpos([m.volta(y, a) for y, a in ((419, -142), (420, -122), (419, -102), (414, -84), (404, -68), (390, -57))]+[m.tronco(X(x), Y(y)) for x, y in ((-49, 370), (-48, 342), (-48, 312))]+[m.ombro(-47, 300, q) for q in (28, 48, 68, 88, 112, 135)]); q, C, T, N = fita('arnes', 'preto', PN, 8.6*r, 3.2, m.pesos, 34, e=1.4); par(L, q); i = int(np.argmin(abs(C[:, 2]-M.zy(Y(372)))+(C[:, 1] > m.zo)*99)); par(L, fivela('arnes_f', C[i], T[i], N[i], 10.5*r, 11*r, m.pesos(C[i:i+1])[0], 2.6)); par(L, caixa('arnes_p', 'cinza', C[i], (6*r, 1.5, 7*r), m.pesos(C[i:i+1])[0], 8, 6., eixos=[np.cross(T[i], N[i]), -N[i], T[i]]))
    pe = [m.tronco(X(x), Y(319)) for x in np.linspace(-40, 40, 9)]; q, C, T, N = fita('peito', 'preto', pe, 5.6*r, 3.2, wt, 14, e=2.); L.append(q); c, n = m.tronco(X(-33), Y(318)); par(L, lente('lente_', 'creme', c+n*4, n*[.6, 1, .4]+[0, -.2, 0], 14*r, ch)); L.append(caixa('peito_p', 'cinza', C[len(C)//2]+[0, 1, 0], (9*r, 2.5, 6.5*r), wt(C[7:8])[0], 10, 6.))
    L += cinto(M, m)+bolsa(M)
    # luvas e punhos
    l = Luva(M); L += punho(M, 'preto', None); par(L, l.mao('preto')); A = np.array([l.m(1., z, e) for z, e in ((-31*r, -2), (-30*r, 2.4), (-26*r, 3.2), (4*r, 3.2), (8*r, 2.4), (9*r, -3))]); V, F, U = anel(A); par(L, cola(Peca('punho_l', 'preto', 'uniforme', V, F, U, 1.5), l.WL))
    for i, z in enumerate((-31, 7)): par(L, l.aro_m(f'punho_a{i}', 'menta_', z*r, 4.4, 3.4, 3.4))
    # joelheira
    q = [(np.sin(a)*(50-10*(np.cos(a) < 0))/M.g, 674-np.cos(a)*39) for a in G(np.arange(14)*360/14)]; par(L, chapa('joelheira', 'preto', M.perna, [(x+354, Y(y)) for x, y in q], 4.2*r, wp, fundo=-1., dens=1.8, furo=(.94, .55, .05), fr=FR))
    # meia de neoprene, com tira e fivela
    b = Bota(M); P.b = b; a = b.pe('preto', 'preto'); par(L, a); par(L, b.cano('preto', [(Y(796), 5*r), (Y(799), 6*r), (Y(812), 5.4*r), (Y(840), 3.6*r), (Y(868), 2.2), (Y(900), 2.6), (b.yf-12, 2.4)])); yt = Y(842); par(L, tecido('meia_t', 'cinza', M.perna, [(yt-10*r, 1), (yt-9*r, 6.4*r), (yt-6*r, 7.6*r), (yt+6*r, 7.4*r), (yt+9*r, 6.*r), (yt+10*r, 1)], b.W, 18)); c = M.perna(yt, 335, 8.6*r); n = norma(c-M.perna(yt, 335, 0)); par(L, fivela('meia_f', c, UP, n, 9*r, 7*r, b.W(np.array([c]))[0], 2.2))
    L2 = nadadeira(M, P, m, b); par(L, L2); return L+cilindros(M, P, m)+mascara(M, P, m)
def nadadeira(M, P, m, b):
    """sai do peito do pe e desce ate a ponta, bem na frente dos dedos; dobra junto com os dedos"""
    r = m.r; f0, t0 = b.f, b.t; ini = t0-(t0-f0)*.42; P.cp = cp = ini-f0+84*r; so = b.so; vs = np.array([0, .08, .2, .34, .48, .62, .76, .88, .96, 1.]); us = np.array([-1, -.86, -.5, 0, .5, .86, 1]); alto = curva([0, .12, .3, .5, .7, 1], [104*r, 88*r, 64*r, 38*r, 20*r, 5*r]); D = []
    def sup(u, v, e): w = pala_larga(v, r)*u; ar = 1-.42*abs(u)**2.6*(1-suave(.4, .8, v)); bico = -7*r*(1-u*u)*suave(.8, 1, v)+0; return b.pt(w, ini-cp*v+bico+0, so-max(float(alto(v))*ar, 3.5)-e)
    T = np.array([[sup(u, v, 0) for u in us] for v in vs]); B = np.array([[b.pt(pala_larga(v, r)*u*.97, ini-cp*v-7*r*(1-u*u)*suave(.8, 1, v), so-.4-0*v) for u in us[::-1]] for v in vs]); A = np.concatenate([T, B], 1); V, F, U = anel(A, tampa0=True, tampa1=True); tz = M.p('RightToes'); fr = norma(b.pt(0, b.f, so)-b.pt(0, b.t, so))
    W = lambda V: [mistura((1-k, {'RightFoot': 1.}), (k, {'RightToes': 1.})) for v in V for k in [float(suave(-10, 14, (v-tz)@fr))]]; o = [cola(Peca('pala', 'pala', 'uniforme', V, F, U, 1.7), W)]
    # tira do calcanhar e a boca do sapato
    return o+[b.aro('calcanhar', 'cinza', m.Y(892), 6.2*r, 4.2*r, 3.6, lambda a: 15*r*max(np.cos(G(a)), 0)**2)]
def cilindros(M, P, m):
    k = dict(masculino=1., feminino=.95, robusto=1.2)[M.n]; W = {'Chest': 1.}; L = []; Y = m.Y; zc = M.zy(Y(367)); z = lambda y: zc-(y-367)*k; yb = max(m.tronco(X_, Y(y), True)[0][1] for X_ in (0, m.X(-26)) for y in (300, 340, 380)); L.append(caixa('placa', 'preto', np.array([0, yb+5*k, z(362)]), (44*k, 9*k, 70*k), W, 18, 4., ((-1, .7), (-.85, 1), (.6, 1), (.9, .8), (1, .6)))); r = 23*k; ct = np.array([-25.5*k, yb+34*k, z(371)]); hz = 73*k
    par(L, caixa('tanque', 'creme', ct, (r, r, hz), W, 18, 2., ((-1, .35), (-.965, .68), (-.90, .9), (-.80, 1), (.76, 1.), (.88, .9), (.96, .66), (1, .36)))); par(L, torno('valvula', 'preto', ct+[0, 0, hz], UP, FR, [(-3, 8.5*k), (5*k, 8.5*k), (6*k, 6*k), (11*k, 6*k)], W, 10, dens=1.6))
    for i, (y, t) in enumerate(((342, 'preto'), (408, 'preto'))):
        an = np.linspace(-172, 62, 18); f = lambda e: np.array([ct*[1, 1, 0]+[np.sin(G(a))*(r+e), np.cos(G(a))*(r+e), 0] for a in np.r_[an]]); q = lambda e, h: f(e)+[0, 0, z(y)+h*k]; A = np.stack([q(-1, 7), q(2.4, 6.6), q(2.4, -6.6), q(-1, -7)], 1); V, F, U = anel(A, tampa0=True, tampa1=True, fora=lambda K: (K-ct)*[1, 1, 0]); par(L, cola(Peca(f'cinta{i}', 'petro' if False else 'cinta', 'uniforme', V, F, U, 1.5), W)); c = np.array([0, ct[1]+r*.55, z(y)]); L.append(caixa(f'cinta_m{i}', 'preto', c, (13*k, 9*k, 6.8*k), W, 10, 6.)); L.append(fivela(f'cinta_f{i}', c+[0, 9.5*k, 0], UP, np.array([0, 1., 0]), 8.5*k, 8*k, W, 2.4))
    # canos: um arco curto de cada valvula ate a placa e a mangueira que vai da valvula esquerda ate a mascara
    v = ct*[1, 1, 0]+[0, 0, ct[2]+hz+9*k]; par(L, mangueira('arco', 'preto', [v, v+[-3*k, -4*k, 9*k], v+[-13*k, -20*k, 9*k], v+[-18*k, -32*k, -6*k], v+[-18*k, -36*k, -20*k]], 5.6*k, W, 14, .06)); e = v*[-1, 1, 1]; f = m.h(40, 240, 622); f0 = m.h(47, 236, 604); alto = max(e[2]+20, m.h(0, 234, 0)[2]); P_ = [f0, f, [f[0]+16, f[1]+22, f[2]+7], [max(f[0]+22, 62*k), (f[1]+e[1])/2+16, max(f[2], e[2])+9], [max(f[0]+18, 62*k), e[1]+4, (f[2]+e[2])/2+4], [e[0]+12*k, e[1]+2, e[2]+4], e+[1, 0, -3]]
    L.append(mangueira('mangueira', 'preto', P_, 7.6, lambda C: w_caminho(C, [(0, {'Head': 1.}), (.22, {'Head': 1.}), (.6, {'Neck': .5, 'Chest': .5}), (.8, W), (1., W)]), 34)); return L
Pinta.p_menta_ = lambda s, T: s.mat(T, 'menta', -.25)
def _cinta(s, T): s.mat(T, 'preto', -.22, .95); s.faixa(T, 'petro', (T.n[:, 1]-.35)*20-(abs(T.n[:, 0]) > .5)*3, ink=1.)
Pinta.p_cinta = _cinta
