"""Set Bradamara, pela prancha refs/outras-areas/07-*: tiara de concha com chifres roxos, ombreiras de caracol e leque dourado, braceletes em barril listrado, saia de panos de concha e botas de bico de vieira."""
from gala import *
COR = dict(pano=('5B2276', '3E1454', '8244A0'), elmo=('FFECD8', 'E0C2A6', 'FFFAF2'), creme=('FFECD8', 'E0C2A6', 'FFFAF2'), sombra=('DDBB9C', 'BF9A7C', 'FFECD8'), roxo=('6A2A8A', '431460', 'A764C4'), gola=('5B2276', '3E1454', '8244A0'), jade=('A8E6C8', '74BE9E', 'DDF8EA'), ouro=('FFD23A', 'D9981E', 'FFF0A0'), sola=('FFD23A', 'D9981E', 'FFF0A0'), noite=('35104A', '240A34', '5B2276'))
class Pinta(Gala):
    def __init__(s, M): super().__init__(M, COR)
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1)
        s.tira(T, B, [(44, 268), (26, 296), (0, 312)], 5.5, 'ouro', fr); s.listra(T, A, [(0, 312), (8, 344), (-10, 372), (-2, 400), (0, 452)], 6.5, 'ouro', fr, (1., 1.1, .8, .8, .7), .9); s.tira(T, B, [(66, 316), (52, 350), (46, 400), (38, 440)], 3., 'ouro', fr)
        s.tira(T, B, [(54, 290), (30, 330), (0, 352)], 6, 'ouro', 1-fr); s.tira(T, B, [(0, 352), (0, 450)], 6, 'ouro', 1-fr); s.tira(T, B, [(66, 330), (52, 380), (46, 440)], 3., 'ouro', 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'pano', -.22); a, y = s.na_perna(T); A = np.stack([a*.6, y], 1); s.tira(T, A, [(10, 540), (22, 590), (2, 640), (-4, 668)], 3., 'ouro'); s.tira(T, A, [(-46, 600), (-34, 650), (-10, 690)], 2.6, 'ouro'); s.tira(T, A, [(0, 740), (-4, 780), (4, 830), (0, 880)], 3.6, 'ouro')
    def p_bota(s, T): s.mat(T, 'pano', -.2)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.risco(T, Y-.62*L+abs(X)*.3, 'ouro', 2.6)
    def p_braco(s, T): s.mat(T, 'jade', -.2)
    def p_barril(s, T): s.mat(T, 'pano', -.2); k, a = s.no_braco(T); s.forma(T, (abs(k-1.62)-.15)*100, 'creme')
MATERIAIS = ('tiara:metal petala:laca leque:metal concha:laca caracol:laca tronco:tronco manga:manga gola:couro bacia:tecido perna:calca pano:tecido saia:tecido laco:tecido barril:laca chifre:laca mao:couro cano:couro pe:couro vieira:laca cuff:laca', 'ouro:ouro creme:osso jade:tecido noite:nada sola:liso')
_T = lambda M: Tiara(M, dict(masculino=30, feminino=30, robusto=30)[M.n], 13, 6., 9, dict(masculino=17, feminino=20, robusto=20)[M.n], 104)
def cabelo(M, m): return _T(M).cabelo(m)
def capacete(M, P):
    q = Topo(M); W = {'Head': 1.}; T = _T(M); L = [T.faixa('ouro')]; cr = liso(P, 'creme'); b = lambda a: T.pt(a, 0, 5); u = lambda x, y, d: np.array([x*q.f, d*q.f, y*q.f]); nerv = lambda T_, g: (P.mat(T_, 'creme', -.24), T_.tinta(COR['creme'][1], abs(g['x'])-.8, (g['v'] < .8)*1.))
    # leque de petalas que nasce na testa
    for i, (a, tx, ty, d, w) in enumerate(((0, 0, 66, 22, 34), (12, 24, 58, 24, 32), (-12, -24, 58, 24, 32), (26, 48, 42, 26, 32), (-26, -48, 42, 26, 32))): c = b(a); L += petala(P, f'petala{i}', [c-UP*4, c+u(tx*.22, ty*.36, d*.05), c+u(tx*.55, ty*.72, d*.4), c+u(tx, ty, d)], w*q.f, [0, -1, .35], W, nerv, (.55, .95, 1., .66, .04), .26, 7, 5)
    ouro = lambda T_, g: P.p_ouro(T_)
    for s in (1, -1): c = b(40*s); L += petala(P, f'leque{s}', [c-UP*3, c+u(10*s, 18, 2), c+u(28*s, 34, 10), c+u(42*s, 62, 14)], 26*q.f, [s*.3, -1, .3], W, ouro, (.8, 1., .9, .55, .04), .2, 6, 5)
    L += petala(P, 'petala_g', [b(0)+UP*2+FR*3, b(0)+u(0, 14, -4), b(0)+u(0, 28, 0), b(0)+u(0, 40, 6)], 17*q.f, [0, -1, .3], W, liso(P, 'roxo'), (.5, 1., .7, .04), .2, 6, 5)
    # chifres: dois grandes nos lados, com base de concha, e dois menores atras
    for s in (1, -1):
        c = b(62*s); L.append(chifre(f'chifre{s}', 'roxo', [c, c+u(20*s, 8, 4), c+u(38*s, 32, 8), c+u(36*s, 66, 10), c+u(14*s, 100, 6)], 14.5*q.f, W, (.85, 1., .95, .72, .4, .03), 13, 10)); L.append(no_(f'concha{s}', 'creme', c+u(4*s, 0, 0), u(1*s, .3, 0), 17*q.f, 8*q.f, W, 12))
        c = T.pt(24*s, -26); L.append(chifre(f'chifr2{s}', 'roxo', [c, c+u(9*s, 26, 2), c+u(9*s, 50, 8), c+u(-3*s, 72, 12)], 9.5*q.f, W, (1., 1., .8, .5, .03), 9, 8))
        for i, (x, y, d, w) in enumerate(((30, 6, 30, 26), (34, -14, 34, 26))): c = T.pt(80*s, 0, 4)-UP*i*10; L += petala(P, f'petala_l{i}{s}', [c, c+u(x*.3*s, y*.2, d*.4), c+u(x*.7*s, y*.6, d*.8), c+u(x*s, y+8, d*1.2)], w*q.f, [s*.6, -.6, .4], W, cr, (.7, 1., .9, .5, .04), .22, 6, 5)
    return L
def peitoral(M, P):
    L = tronco_(M, P, (15, 34, 17.)); R = P.R; r = R.r; o = Ombro(M); W = w_ombro(M); k = o.k
    for p in L:
        if p.nome == 'beira_gola': p.tipo = 'creme'
    # leque dourado, asa de concha e o caracol
    raia = lambda T, g: (P.p_ouro(T), T.tinta(COR['ouro'][1], abs(g['x'])-1.))
    for i, (x, y, z, w) in enumerate(((40, 12, 98, 34), (70, 12, 84, 36), (94, 10, 62, 36), (108, 8, 34, 34))): par(L, petala(P, f'leque{i}', [o(-6, 8, 16), o(-6+(x+6)*.36, y, 16+(z-16)*.40), o(-6+(x+6)*.72, y+2, 16+(z-16)*.78), o(x, y+4, z)], w*k, [-.1, -1, .25], W, raia, (.4, .8, 1., .8, .10), .3, 6, 5))
    par(L, petala(P, 'concha_a', [o(-32, -6, 14), o(-22, -8, 40), o(2, -6, 66), o(30, 2, 104)], 54*k, [-.3, -1, .3], W, liso(P, 'creme'), (.8, 1., .8, .44, .03), .34, 8, 6))
    C = linha([o(-24, -20, 2), o(-14, -8, 16), o(14, -2, 24), o(46, 0, 14), o(76, 0, 2), o(104, 2, -4)], 15); t = np.linspace(0, 1, 15); ra = 31*k*np.interp(t, [0, .14, .36, .6, .82, 1], [.55, .92, 1., .80, .44, .04]); par(L, cano('caracol', 'creme', C, ra, ra, [0, -1, .2], 13, W, 1.5)); c = o(4, -40, -2); par(L, voluta('caracol_v', 'creme', c, [.12, -1, .06], UP, [(x*k, y*k) for x, y in espi((-1, 0), 2, 25, 40, 620, 26)], 6.4*k, 6*k, W, (.9, 1., 1., 1., .8), 30, 7)); par(L, ovo('caracol_c', 'sombra', c+np.array([0, 5*k, 0]), 30*k, 10*k, 30*k, W, 12))
    # pano verde-agua por baixo da ombreira
    for i, a in enumerate((20, 80, -40)): m2 = M.braco(.33, a, 10*r); par(L, petala(P, f'pano{i}', [M.braco(.10, a, 8*r), M.braco(.24, a, 9*r), m2, M.braco(.42, a, 13*r)], 50*r, m2-M.braco(.34, a+180, 0), o.W, liso(P, 'jade'), (.8, 1., 1., .8, .10), .2, 6, 5))
    return L+punho(M, 'pano', None)
def vieira(P, L, nome, c, fr, up, w, h, W, tipo='ouro', n=5, z=5.):
    """concha de vieira: gomos em leque a partir de um no embaixo"""
    q, f, _, _ = plano(c, fr, up)
    for i in range(n): a = G((i-(n-1)/2)*(130/(n-1))); L.append(chifre(f'{nome}{i}', tipo, [q(0, -h*.35, 0), q(np.sin(a)*w*.55, -h*.35+np.cos(a)*h*.7, z*.8), q(np.sin(a)*w, -h*.35+np.cos(a)*h*1.05, z*.3)], w*.30, W, (.35, .85, 1., .8, .1), 7, 7))
    L.append(ovo(nome+'_n', tipo, q(0, -h*.42, 1), w*.26, w*.2, w*.2, W, 9))
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna'); WF = w_frente(M, 60); H = {'Hips': 1.}; S = Cone(M, P, [(430, 5, 4), (500, 24, 10), (580, 52, 20), (680, 88, 30), (780, 106, 38), (840, 110, 40)]); cr, jd = liso(P, 'creme'), liso(P, 'jade'); co = bordo(P, 'creme', 'ouro', 8., None, lambda g: np.minimum((1-g['u'])*2*g['h']*1., g['fim'])); co2 = bordo(P, 'creme', 'ouro', 8., None, lambda g: np.minimum(g['u']*2*g['h']*1., g['fim']))
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; g4 = lambda nome, a0, a1, a2, y0, y1, e0, e1, pt, nv=8, tr='jade', gd=.5: par(L, gomo(M, P, S, nome+f, *([vi(a1), vi(a0)] if ft else [a0, a1]), vi(a2), y0, y1, e0, e1, W, pt, 6, nv, tr, gd))
        g4('pano_a', 34, 92, 78, 540, 812, 0, 2, jd, 9); g4('pano_b', 66, 92, 91, 540, 770, -3, -1, jd); g4('pano_c', 6, 46, 20 if ft else 16, 476, 628 if not ft else 700, 2, 4, jd)
        g4('saia_a', 44, 92, 89, 520, 724, 6, 10, co2 if not ft else co, 9); g4('saia_b', 22, 86, 58, 474, 612, 11, 15, cr, 8, 'jade', .8); g4('saia_c', 14, 88, 78, 452, 548, 16, 20, cr, 7, 'jade', .7)
        z = 180 if ft else 0; w = W if ft else WF; L += painel(M, P, S, f'bico{f}', [(z-15, 460), (z-19, 520), (z-10, 552), (z-.4, 580)], [(z+15, 460), (z+19, 520), (z+10, 552), (z+.4, 580)], 18, w, bordo(P, 'pano', 'ouro', 7), 7, 7)
        if ft: L += gomo(M, P, S, 'saia_t', 156, 204, 180, 520, 760, 8, 9, W, cr, 7, 8, 'jade')
        # volutas nos panos da frente e de tras
        a = vi(52); c = S(584, a, 17*r); n_ = norma((S(584, a, 30*r)-S(584, a, 0))*[1, 1, 0]); v = -1 if ft else 1; ps = [(x*v*r, y*r) for x, y in espi((0, 0), 2, 22, 40, 560, 24)]; par(L, voluta(f'saia_v{f}', 'creme', c, n_, UP, ps, 6*r, 5.4*r, W, (.9, 1., 1., 1., .7), 28, 7))
        c = S(447, z, 24*r); s = -1 if z == 0 else 1; vieira(P, L, f'fivela{f}', c, [0, s, .06], UP, 27*r, 30*r, H); [L.extend(petala(P, f'laco{f}{q}', [c+np.array([q*6*r, 0, 0]), S(440, z+q*24, 20*r), S(430, z+q*42, 22*r), S(420, z+q*58, 25*r)], 32*r, [0, s, .3], W, cr, (.5, .9, 1., .8, .1), .3, 6, 5)) for q in (1, -1)]
    C = np.array([S(450, a, 16*r) for a in np.arange(0, 360, 18)]); L.append(aro('cinta', 'creme', C, 10*r, 7*r, UP, W, 8))
    yk = M.D['juntas']['joelho'][1]; WL = M.w_perna; sp = lambda a, y, z: M.perna(yk+y*r, a, z*r); par(L, chapa('placa_j', 'creme', lambda y, a, e: sp(a, y, e/r), [(-50, 10), (-34, -16), (-24, -34), (0, -76), (26, -26), (40, -8), (50, 10), (26, 22), (0, 40), (-26, 22)], 8*r, WL, 1., 1.8)); par(L, faixa(M, 'joelho', 'ouro', [(yk+8*r+18*r*np.exp(-(a/26)**2), a) for a in np.linspace(-170, 170, 15)], 5*r, WL, 6*r, .6, 24)); par(L, perna_ate(M, P, 'perna', 812, 880)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'pano', 'braco', .60, 4., 3.4); WL = l.WL; d = l.dw; an = np.arange(20)*18.; e_ = lambda e, a: e*g*(.86 if M.n == 'robusto' else 1.)*(.80+.20*np.cos(G(a))); f = lambda k, e: np.array([l.pt(min(k, 1.), a, e_(e, a))+d*max(k-1, 0)*(170 if M.n == 'robusto' else 110)*g for a in an])
    A = [f(.04, 2), f(.05, 17), f(.12, 26), f(.28, 37), f(.48, 44), f(.68, 45), f(.88, 41), f(1.06, 32), f(1.16, 22), f(1.17, 3)]; V, F, U = anel(np.array(A), fora=None); ax = lambda K: np.array([x-(l.J[1]+d*((x-l.J[1])@d)) for x in K]); F, U = orienta(V, F, U, ax); par(L, cola(Peca('barril', 'barril', 'uniforme', V, F, U, 1.4), WL)); ar = lambda nm, k, e, ra, rb: par(L, aro(nm, 'ouro', f(k, e), ra*g, rb*g, d, WL, 8)); ar('aro_a', .06, 19, 8.5, 7.); ar('aro_b', 1.15, 23, 8.5, 7.); par(L, l.aro_m('cuff', 'jade', 15*g, 8*g, 6*g, 4.)); return L
def botas(M, P):
    b, L, y0, yn = bota_(M, P, 862, cano_=((0, 6.), (.4, 5.), (1., 4.8))); r = P.R.r; WL = M.w_perna; yb = P.R.Y; cr = liso(P, 'creme')
    for i, (a, da, y1, y2, w, e) in enumerate(((0, 0, 916, 858, 44, 15), (62, 12, 912, 840, 46, 22), (-62, -12, 912, 836, 46, 22), (122, 10, 908, 850, 44, 18), (-122, -10, 908, 850, 44, 18), (180, 0, 908, 856, 44, 14))): C = [M.perna(yb(y1+(y2-y1)*t), a+da*t, (7+e*t**1.6)*r) for t in (0, .33, .66, 1.)]; par(L, petala(P, f'cuff{i}', C, w*r, C[1]-M.perna(yb(y1), a+180, 0), WL, cr, (.8, 1., .95, .62, .05), .26, 7, 5))
    par(L, b.aro('torn', 'ouro', yn-1, 6.4*r, 5*r, 5.6*r, lambda a: 10*max(np.cos(G(a)), 0)**2))
    c = b.pt(0, b.f+27, b.so-22*r); fr = norma(b.pt(0, b.f, b.so)-b.pt(0, b.t, b.so)); la = np.cross(UP, fr); o0 = b.pt(0, b.f+54, b.so-46*r); ponto(P, 'vieira', lambda T, g: (P.mat(T, 'creme', -.2), T.tinta(COR['creme'][1], (abs(np.mod(np.degrees(np.arctan2((T.P-o0)@la, (T.P-o0)@fr-(T.P-o0)@UP*.5))/24, 1)-.5)-.04)*24*.6, (T.n[:, 2] > -.2)*1.))); p = ovo('vieira', 'vieira', [0, 0, 0], 38*r, 36*r, 29*r, M.c.peso_pe(np.array([b.pt(0, b.f+14, b.so-30)]))[0], 16); th = np.arctan2(la[1], la[0]); c_, s_ = np.cos(th), np.sin(th); p.V = np.stack([p.V[:, 0]*c_-p.V[:, 1]*s_, p.V[:, 0]*s_+p.V[:, 1]*c_, np.maximum(p.V[:, 2], -12*r)], 1)+c; par(L, p); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
