"""Set Lupregente, pela prancha refs/outras-areas/04-*: tiara prateada com orelhas de lobo, juba de plumas, aro dourado de contas verdes, capa azul de losangos, saia de plumas, joelheiras de gema e botas aladas."""
from gala import *
COR = dict(pano=('453B42', '2D262C', '6A5E66'), elmo=('DEDAE0', 'A8A1B2', 'FFFFFF'), prata=('DEDAE0', 'A8A1B2', 'FFFFFF'), gola=('453B42', '2D262C', '6A5E66'), azul=('2B3CC8', '1B2587', '5A6CF0'), creme=('FFF0DC', 'DCC2A6', 'FFFAF2'), ouro=('F6CC52', 'C9912C', 'FFEBA2'), sola=('F6CC52', 'C9912C', 'FFEBA2'), verde=('17905A', '0C5F3C', '5CD69A'), gema=('17905A', '0C5F3C', '5CD69A'), noite=('241E24', '18141A', '453B42'), escuro=('453B42', '2D262C', '6A5E66'))
class Pinta(Gala):
    def __init__(s, M): super().__init__(M, COR)
    def p_camisa(s, T): s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.tira(T, B, [(58, 318), (44, 352), (40, 384)], 3., 'creme')
    def p_manga(s, T): s.mat(T, 'pano', -.22); k, a = s.no_braco(T); s.risco(T, (abs(a-20)-10-14*np.sin(k*3))*.4, 'creme', 2.2, .8, (a > 0)*1.)
    def p_perna(s, T): s.mat(T, 'pano', -.22); a, y = s.na_perna(T); A = np.stack([a*.6, y], 1); s.tira(T, A, [(16, 560), (12, 620), (-4, 672)], 2.6, 'creme'); s.tira(T, A, [(-30, 600), (-18, 640), (-6, 672)], 2.6, 'creme')
    def p_bota(s, T): s.mat(T, 'pano', -.2)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, Y-.60*L+abs(X)*.3, 'azul'); s.forma(T, Y-.40*L-X**2*.004, 'prata')
MATERIAIS = ('tiara:metal pelo:laca orelha:pelo orelha_d:pelo tronco:tronco manga:manga gola:couro bacia:tecido perna:calca juba:laca pluma:laca capa:tecido cauda:tecido painel:tecido placa:laca mao:couro cano:couro pe:laca tubo:couro', 'ouro:ouro prata:laca verde:laca gema:gema azul:laca creme:laca noite:nada sola:liso')
_T = lambda M: Tiara(M, dict(masculino=30, feminino=30, robusto=30)[M.n], 27, 7., 9, dict(masculino=17, feminino=20, robusto=20)[M.n], 100)
def cabelo(M, m): return _T(M).cabelo(m)
def joia_(P, L, nome, c, fr, up, hu, w, W, k=1.):
    """losango dourado com a gema lapidada"""
    L.append(losan(P, nome, c, fr, up, hu, w, W, 'ouro', None, (-6*k, 2*k, 4.5*k), .84)); q = norma(np.asarray(fr, float)); L.append(cristal(nome+'_g', 'gema', np.asarray(c)+q*4*k, up, np.cross(up, q), hu*.60, -hu*.60, w*.55, 5.5*k, W))
def capacete(M, P):
    q = Topo(M); W = {'Head': 1.}; T = _T(M); L = [T.faixa('prata')]; c = T.pt(0, 0, 6); n = norma(np.array([0, -1., .25])); joia_(P, L, 'joia', c+UP*8+n*4, n, UP, 27*q.f, 18*q.f, W, q.f)
    for s in (1, -1): L.append(laje(f'asa_t{s}', 'prata', lambda a, y, z, s=s: T.pt(a*s, y, z+3), [(8, -12), (26, -11), (40, -8), (52, 6), (40, 4), (34, 20), (24, 8), (14, 16), (8, 8)], W, (-2, 3, 5), .84, 1.8))
    orelha_lobo(P, X := [], T.pt(-42, -2, 2), T.pt(-42, -2, 2)+np.array([-6, 10, 88])*q.f, 23*q.f, 11*q.f, 'escuro', 'creme', W); L += X
    for i, (C, w) in enumerate((([(46, -52, 6), (62, -62, 18), (78, -74, 32), (92, -96, 42)], 24), ([(48, -36, 12), (68, -42, 26), (88, -48, 40), (108, -60, 52)], 26), ([(48, -18, 16), (66, -18, 32), (84, -18, 46), (102, -22, 58)], 24), ([(46, -2, 16), (58, 4, 32), (70, 8, 44), (82, 10, 54)], 20))): dois(M, L, petala(P, f'pelo{i}', [q(*p) for p in C], w*q.f, [.3, -1, .4], W, liso(P, 'prata'), (.6, 1., .95, .62, .04), .26, 7, 5))
    return L
def losango_(P, dentro, b1, b2, vc=.55, a=11, h=19, w1=5., w2=3.2):
    """pano azul com beira dupla e um losango claro"""
    f = duplo(P, dentro, b1, w1, b2, w2) if b2 else bordo(P, dentro, b1, w1); return lambda T, g: (f(T, g), P.forma(T, (abs(g['x'])/a+abs(g['topo']-g['L']*vc)/h-1)*a*.85, 'creme'))
def peitoral(M, P):
    L = tronco_(M, P, (10, 24, 13.), tipo='pano'); R = P.R; r = R.r; ch = {'Chest': 1.}; WT = M.w_tronco; wo = w_ombro(M)
    for i, (w, y0, y1, e) in enumerate(((44, 398, 452, 0.), (36, 356, 414, 3.), (28, 322, 372, 6.))): L += [kite(P, f'esf{i}', 'noite', w+2.4, y0, y1+4, e-1.6, WT, alto=3.2, vinco=30), kite(P, f'placa{i}', 'prata', w, y0, y1, e, WT, alto=3.4, vinco=30)]
    # capa azul: pontas curtas no ombro, duas caudas compridas e o losango das costas
    lz = losango_(P, 'azul', 'creme', None, .62, 12, 18, 5.5)
    sm = capa_base(M, P, lambda a: 380, lambda a: 1.)
    for i, (a, v1, w, sb) in enumerate(((62, 1.42, 74, 0), (100, 1.38, 78, 4))): par(L, pena_ombro(P, sm, f'capa{i}', -a, .28, v1, w, 6, 24, wo, bordo(P, 'azul', 'creme', 5.5, lambda T, g: P.forma(T, (abs(g['x'])/11+abs(g['v']-.58)*g['L']/17-1)*9, 'creme')), 0, (.7, 1., 1., .62, .04), 9, 6, None, .1, sb))
    X = abs(M.p('RightUpperArm')[0])/r; cauda(M, P, L, 'cauda', [(X-14, 330, 40), (X+22, 400, 54), (X+62, 486, 60), (X+92, 570, 58), (X+104, 656, 50)], 84, [.35, -1, .1], w_capa(M), lz, None, 12, perfil=(.7, 1., 1., .8, .04))
    y = R.f(0, 380, 13, True)[1]; WC = w_capa(M, 430, 520); S = Cone(M, P, [(430, 5, 4), (500, 18, 10), (580, 46, 20), (680, 76, 30), (780, 98, 38), (840, 104, 40)]); Q = [np.array([0, max(y+d*r, S(l, 180, 16*r)[1] if l > 420 else 0), R.Z(l)]) for l, d in ((318, 8), (400, 11), (500, 22), (580, 30), (640, 34))]; L += petala(P, 'capa_t', Q, 158*r, [0, 1, .1], WC, lambda T, g: (bordo(P, 'azul', 'creme', 6.5)(T, g), P.risco(T, (abs(g['x'])/16+abs(g['v']-.60)*g['L']/36-1)*14, 'creme', 3.2, .9)), (.5, .82, 1., .74, .03), .10, 11, 9, 'azul')
    # juba de plumas em tres voltas
    sj = capa_base(M, P, lambda a: 352, lambda a: .8, 9.); pr = liso(P, 'prata'); A = [(20, 1.0), (46, 1.28), (74, 1.5), (104, 1.5), (134, 1.5), (163, 1.75)]
    for i, (a, v) in enumerate(A): par(L, pena_ombro(P, sj, f'juba_a{i}', -a, .22, v, 58, 7, 34, wo, pr, sobe=16))
    for i, (a, v) in enumerate(((32, .86), (60, 1.1), (90, 1.22), (120, 1.2), (150, 1.25))): par(L, pena_ombro(P, sj, f'juba_b{i}', -a, .06, v, 58, 14, 46, wo, pr, sobe=34))
    L += pena_ombro(P, sj, 'juba_c', 180, .1, 1.5, 58, 14, 34, wo, pr); tb = Topo(M)
    for i, (a, h, u) in enumerate(((44, 30, 46), (76, 36, 58), (110, 38, 54), (146, 34, 44))): b0 = sj(-a, .02, 6); d = np.array([-np.sin(G(a)), -np.cos(G(a)), 0]); par(L, petala(P, f'juba_g{i}', [b0-UP*8*r, b0+d*u*.35*r+UP*h*.5*r, b0+d*u*.75*r+UP*h*.95*r, b0+d*u*1.25*r+UP*h*1.15*r], 50*r, UP*.7-d*.6, wo, pr, (.8, 1., .95, .6, .04), .22, 6, 5))
    # broche: U dourado e a gema verde
    c = R.f(0, 306, 26); L.append(losan(P, 'broche', c, FR, UP, 26*r, 21*r, ch, 'ouro', None, (-8, 2, 4), .84)); L.append(ovo('broche_g', 'verde', c+FR*4, 12*r, 7*r, 16*r, ch)); par(L, chifre('broche_u', 'ouro', [R.f(-10, 316, 24), R.f(-30, 318, 26), R.f(-48, 308, 26), R.f(-55, 290, 26)], 6.6*r, ch, (.8, 1., 1., .8, .5, .05), 9, 8)); L.append(chifre('broche_p', 'prata', [c-UP*22*r, c-UP*36*r+FR*-2, c-UP*50*r+FR*-6], 8*r, ch, (1, .8, .1), 5, 7))
    # aro com contas
    k = r**.6; y = R.f(0, 330, 0, True)[1]+44*r; c = np.array([0, y, R.Z(222)]); ar, pt, tg = roda('aro', 'ouro', c, [0, 1, 0], UP, 132*k, 6.2*k, ch, 40, -152, 152); L.append(ar)
    for i, a in enumerate((-128, -82, -36, 0, 36, 82, 128)): L.append(no_(f'conta{i}', 'verde', pt(a), tg(a), 9.4*k, 13*k, ch, 10))
    for s in (1, -1): p = pt(152*s); L.append(chifre(f'gancho{s}', 'ouro', [p, p+np.array([-np.sign(p[0])*18, -14, -10])*k, np.array([-np.sign(p[0])*-20*r, R.f(0, 330, 0, True)[1]+6, R.Z(330)])], 6.2*k, ch, (1, 1, 1), 7, 7))
    return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna'); WF = w_frente(M, 60); H = {'Hips': 1.}; S = Cone(M, P, [(430, 5, 4), (500, 18, 10), (580, 46, 20), (680, 76, 30), (780, 98, 38), (840, 104, 40)]); pr = liso(P, 'prata')
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; g4 = lambda nome, a0, a1, a2, y0, y1, e0, e1, pt, nv=7: par(L, gomo(M, P, S, nome+f, *([vi(a1), vi(a0)] if ft else [a0, a1]), vi(a2), y0, y1, e0, e1, W, pt, 6, nv))
        g4('painel_l', 34, 88, 84, 480, 806, 0, 3, bordo(P, 'azul', 'creme', 5.5, lambda T, g: P.forma(T, (abs(g['x'])/11+abs(g['v']-.60)*g['L']/22-1)*9, 'creme')), 9); g4('pluma_l', 56, 92, 90, 520, 846, -3, -1, pr, 9)
        g4('pluma_a', 34, 90, 84, 520, 688, 5, 9, pr); g4('pluma_b', 26, 88, 80, 484, 622, 9, 13, pr); g4('pluma_c', 18, 86, 72, 452, 562, 13, 17, pr); g4('painel_m', 26, 80, 66, 500, 640, 3, 6, bordo(P, 'azul', 'creme', 4.5))
        z = 180 if ft else 0; w = W if ft else WF
        if ft: L += painel(M, P, S, 'pluma_t', [(142, 470), (146, 560), (162, 660), (179.5, 742)], [(218, 470), (214, 560), (198, 660), (180.5, 742)], 8, W, bordo(P, 'azul', 'prata', 15), 9, 9, tras='azul')
        else: L += painel(M, P, S, 'painel_k', [(-28, 470), (-30, 530), (-20, 570), (-.4, 612)], [(28, 470), (30, 530), (20, 570), (.4, 612)], 17, WF, lambda T, g: (bordo(P, 'azul', 'creme', 5.5)(T, g), P.risco(T, (abs(g['x'])/9+abs(g['v']-.44)*g['L']/22-1)*8, 'creme', 2.4, .8)), 9, 8)
    C = np.array([S(449, a, 14*r) for a in np.arange(0, 360, 18)]); L.append(aro('cinta', 'prata', C, 9*r, 6*r, UP, W, 8)); joia_(P, L, 'fivela', S(458, 0, 25*r), FR, UP, 32*r, 21*r, H, r); joia_(P, L, 'fivela_t', S(458, 180, 23*r), [0, 1, 0], UP, 26*r, 17*r, H, r)
    par(L, perna_ate(M, P, 'pano', 812, 895))
    # joelheiras
    yk = M.D['juntas']['joelho'][1]; WK = {'RightUpperLeg': .5, 'RightLowerLeg': .5}; WL = M.w_perna; X = []; sp = lambda a, y, z: M.perna(yk+y*r, a, z*r); par(L, laje('placa_j', 'prata', sp, [(-58, -4), (-34, -22), (0, -58), (34, -22), (58, -4), (50, 26), (22, 34), (0, 100), (-22, 34), (-50, 26)], WL, (-1, 6, 8.5), .84, 1.7, True)); par(L, laje('placa_i', 'pano', sp, [(-28, 24), (28, 24), (0, 78)], WL, (4, 8.5, 9), .9, 1.7)); joia_(P, X, 'joelho', M.perna(yk+2, 352, 13*r), [-.14, -1, .04], UP, 38*r, 25*r, WK, r); par(L, X)
    par(L, cinta_perna(M, P, 'placa_v', 'prata', yk+16*r, 9, 5.5)); return L
def cinta_perna(M, P, nome, tipo, y, ra, e): r = P.R.r; C = np.array([M.perna(y+(-10*r)*max(-np.cos(G(a)), 0), a, e*r) for a in np.arange(0, 360, 22.5)]); return aro(nome, tipo, C, ra*r, 4*r, UP, M.w_perna, 8)
def luvas(M, P):
    l, L, g = luva_(M, P, 'pano', 'pano', .12, 4., 3.4); par(L, l.aro_m('punho', 'prata', -3, 10*g, 6*g, 3.6)); d = l.dw; o = norma(l.pt(.5, 0, 9)-l.pt(.5, 180, 9)); b = lambda k, h: l.pt(k, 4, 3)+o*h*g
    C = [b(.95, 6), b(.72, 26), b(.42, 34), b(.14, 26), b(.0, 24)-d*22*g, b(.0, 34)-d*52*g]; par(L, petala(P, 'lamina', C, 36*g, np.cross(d, o), l.W, bordo(P, 'azul', 'prata', 6*g), (.2, .8, 1., .7, .4, .02), .1, 12, 7)); par(L, petala(P, 'lamin2', [b(.86, 8), b(.62, 14), b(.34, 16), b(.08, 12)], 40*g, o, l.W, bordo(P, 'azul', 'prata', 7*g), (.3, .9, 1., .7, .03), .3, 7, 5)); par(L, chifre('arco', 'ouro', [l.pt(.30, 100, 5*g), l.pt(.16, 60, 7*g), l.pt(.20, 20, 9*g), l.pt(.06, -10, 14*g)], 5*g, l.W, (.8, 1, 1, .7, .1), 9, 7))
    J = M.p('RightHand'); c = J+d*20*g+o*11*g; q = norma(np.cross(d, o)); par(L, laje('dorso', 'prata', lambda x, y, z: c+q*x*g+d*y*g+o*(z-abs(x)*.16)*g, [(-13, -16), (13, -16), (13, 4), (0, 18), (-13, 4)], {'RightHand': 1.}, (-4, 1, 2.6), .84)); return L
def botas(M, P):
    b, L, y0, yn = bota_(M, P, 868, cano_=((0, 5.), (.4, 4.4), (1., 4.6))); r = P.R.r; WL = M.w_perna; pr = liso(P, 'prata')
    for i, (a, da, y1, y2, w, e) in enumerate(((330, -42, 906, 838, 34, 16), (30, 42, 906, 846, 30, 14), (322, -62, 922, 868, 30, 15), (38, 62, 922, 872, 28, 13))): C = [M.perna(P.R.Y(y1+(y2-y1)*t), a+da*t, (6+e*t**1.6)*r) for t in (0, .33, .66, 1.)]; par(L, petala(P, f'asa{i}', C, w*r, C[1]-M.perna(P.R.Y(y1), a+180, 0), WL, pr, (.5, 1., .95, .62, .04), .24, 7, 5))
    p = M.perna(P.R.Y(874), 352, 9*r); par(L, losan(P, 'canela', p, [-.12, -1, .1], UP, 34*r, 17*r, WL([p])[0], 'azul', None, (-6, 1, 3), .8)); par(L, b.aro('torn', 'prata', yn-4, 9*r, 5*r, 6*r, lambda a: 12*max(np.cos(G(a)), 0)**2)); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
