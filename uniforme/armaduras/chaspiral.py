"""Set Chaspiral Imperial, pela prancha refs/outras-areas/09-*: cartola de xicara com coroa e asa, cachos rosa em espiral, capa curta com broche de colher, casaca de abas compridas com volutas, punhos de xicara e botas de bico enrolado."""
from gala import *
COR = dict(pano=('E8447A', 'B52558', 'FF8AAE'), rosa=('E8447A', 'B52558', 'FF8AAE'), elmo=('E8447A', 'B52558', 'FF8AAE'), creme=('FFF1DE', 'E0C8AC', 'FFFCF6'), roxo=('6B2350', '471236', '96447A'), gola=('6B2350', '471236', '96447A'), jade=('10807E', '085557', '48B5AC'), ouro=('FFC928', 'D28F12', 'FFEC96'), sola=('FFC928', 'D28F12', 'FFEC96'), noite=('0C5A5C', '073E42', '10807E'))
class Pinta(Gala):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'rosa', -.14)
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.forma(T, sdf(B, [(0, 262), (16, 270), (13, 340), (14, 400), (22, 470), (0, 470)]), 'creme', fr); s.tira(T, B, [(18, 268), (15, 340), (17, 400), (28, 450)], 3., 'ouro', fr); s.tira(T, B, [(66, 412), (40, 424), (22, 446)], 3., 'ouro', fr); s.risco(T, A[:, 0], 'creme', .1, .7, fr); s.tira(T, B, [(0, 330), (0, 460)], 2.6, 'ouro', 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T):
        s.mat(T, 'creme', -.22); a, y = s.na_perna(T); A = np.stack([a*.6, y], 1); s.tira(T, A, [(-40, 600), (-14, 660), (0, 672)], 1., 'ouro'); c = np.array([-2, 716]); d = (abs(A[:, 0]-c[0])/17+abs(A[:, 1]-c[1])/38-1)*14; s.forma(T, d, 'rosa'); s.forma(T, d+5.5, 'creme', None, .8); s.listra(T, A, [c+p for p in espi((0, 0), .5, 7, 0, 430, 14)], 1.7, 'rosa', None, (1, 1, 1))
    def p_bota(s, T): s.mat(T, 'creme', -.2); a, y = s.na_perna(T); s.forma(T, 20-abs(a-20)*.6+(y-880)*.3, 'rosa')
    def p_pe(s, T): s.mat(T, 'roxo', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, .56*L-Y-abs(X)*.5, 'rosa'); s.forma(T, np.maximum(Y-.56*L-abs(X)*.3, .40*L-Y-abs(X)*.3), 'jade')
    def p_braco(s, T): s.mat(T, 'pano', -.2)
MATERIAIS = ('xicara:laca aba:laca coroa:ouro alca:ouro cacho:laca elmo:laca tronco:tronco manga:manga gola:couro bacia:tecido perna:calca capa:tecido saia:tecido cuff:laca colher:ouro mao:couro cano:couro pe:couro', 'ouro:ouro creme:tecido noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 10, 24, 40, 54, 62, 70, 80, 95, 120, 180], [e-54*k, e-52*k, e-52*k, e-44*k, e-28*k, e-10*k, e-4*k, e-14*k, e+16*k, e+44*k, e+50*k])
def cabelo(M, m):
    """o cabelo do tamer some por baixo dos cachos: recolhe para dentro da cabeca"""
    V, W = m['V'].copy(), list(m['W']); tp = np.array([m['tipos'][i] for i in m['TP']]); k = np.unique(m['T'][np.isin(tp, CABELO)]); c = centro(M); V[k] = c+(V[k]-c)*.45
    for i in k: W[i] = {'Head': 1.}
    return V, W
def capacete(M, P):
    q = Topo(M); W = {'Head': 1.}; L = [p for p in capacho(M, P, _B(M), ('rosa', 3.))[0] if p.nome != 'beira']; f = q.f; cc = lambda nm, c, fr, r, **k: cachinho(P, L, 'cacho'+nm, c, fr, r*f, W, **k)
    for s in (1, -1): cc(f'g{s}', q(98*s, -62, 22), [s*.35, -1, .05], 61, passo=.44, chato=.72, n=18); cc(f'm{s}', q(76*s, 8, 6), [s*.4, -1, 0], 23, passo=.42); cc(f'n{s}', q(60*s, 32, 14), [s*.5, -1, -.1], 19, passo=.42); cc(f'o{s}', q(96*s, 6, 24), [s*.6, -1, 0], 20, passo=.42); cc(f't{s}', q(30*s, 32, 62), [s*.3, 1, 0], 25, passo=.42); cc(f'u{s}', q(46*s, -16, 64), [s*.5, 1, .1], 30, passo=.42)
    cc('tc', q(0, 6, 72), [0, 1, 0], 28, passo=.42); cc('td', q(0, -44, 70), [0, 1, .2], 32, passo=.42)
    for i, (a, dy, r) in enumerate(((0, -46, 20), (25, -43, 18), (-25, -43, 18), (47, -32, 17), (-47, -32, 17))): cc(f'f{i}', q.sup(a, dy, 9), norma(q.sup(a, dy, 20)-q.sup(a, dy, 0))*[1, 1, .3], r, passo=.46)
    # xicara: aba, copo que abre para cima, coroa e asa; levemente tombada
    ex = norma(np.array([.10, .10, 1.])); c = q(0, -92, 2); t = lambda nome, tipo, pf, n=22, dens=1.7: L.append(torno(nome, tipo, c, ex, FR, [(z*f, r_*f) for z, r_ in pf], W, n, 1., dens, False)); t('aba_', 'creme', [(1, 50), (-3, 84), (3, 116), (8, 119), (9, 114), (5, 84), (10, 56)], 26); t('xicara', 'xicara', [(6, 57), (12, 57), (44, 63), (76, 74), (92, 82), (96, 82), (95, 77), (70, 66), (60, 5)]); la = norma(np.cross(ex, FR)); fr = np.cross(la, ex); pt = lambda a, z, r_: c+ex*z*f+(la*np.sin(G(a))+fr*-np.cos(G(a)))*-r_*f
    def xi(T, g): P.mat(T, 'creme', -.2); v = T.P-c; z = v@ex/f; a = np.degrees(np.arctan2(v[:, 0], -v[:, 1])); P.forma(T, np.maximum(abs(a+52)-19, -9)*1., 'jade'); [P.risco(T, z-h, 'roxo', w, 0) for h, w in ((14, 5.), (78, 2.2))]
    ponto(P, 'xicara', xi); an = np.arange(26)*360/26; ci = lambda z, r_: np.array([c+ex*z*f+(la*np.cos(G(a))+np.cross(ex, la)*np.sin(G(a)))*r_*f for a in an]); L.append(aro('aba_o', 'ouro', ci(7, 118), 5*f, 5*f, ex, W, 7)); L.append(aro('coroa_b', 'ouro', ci(94, 81), 5.6*f, 5*f, ex, W, 7))
    n = 5; an = np.arange(n*4)*360/(n*4)+9; zz = lambda i: (36, 17, 4, 17)[i % 4]; R_ = lambda z, r_: np.array([c+ex*z_*f+(la*np.cos(G(a))+np.cross(ex, la)*np.sin(G(a)))*rr*f for i, a in enumerate(an) for z_, rr in [((92, 80) if z == 0 else (94+zz(i), 80+zz(i)*.42)) ] for rr in [rr+r_]]); A = np.array([R_(0, 1.5), R_(1, 1.5), R_(1, -2), R_(0, -2)]); V, F, U = anel(A, fora=None); F, U = orienta(V, F, U, lambda K: np.array([(1 if np.linalg.norm((k-c)-ex*((k-c)@ex)) > (80+max(((k-c)@ex)/f-94, 0)*.42)*f else -1)*((k-c)-ex*((k-c)@ex)) for k in K])); L.append(cola(Peca('coroa', 'ouro', 'uniforme', V, F, U, 1.8), W))
    L.append(chifre('alca', 'ouro', [c+ex*z*f+np.array([1, .12, 0])*x*f for z, x in ((80, 72), (92, 100), (76, 130), (48, 130), (28, 104), (28, 60))], 10*f, W, (.8, 1., 1., 1., 1., .8), 18, 9)); return L
def _vol(P, cor, x, y, k, vira=1):
    """voluta com cauda, no centro (x, y) do pano"""
    return lambda T, g: P.listra(T, np.stack([(g['x']-x)*vira, g['topo']-g['L']*y], 1), espi((0, 0), 3*k, 26*k, 20, 520, 26), 7*k, cor, None, (.8, 1., 1., .9, .6, .1), .9)
def peitoral(M, P):
    L = tronco_(M, P, (14, 34, 14.)); R = P.R; r = R.r; ch = {'Chest': 1.}; wo = w_ombro(M); dl = lambda a: a if a <= 180 else 360-a
    def om(s):
        def f(T, g):
            P.mat(T, 'pano', -.24); u = g['u'] if s > 0 else 1-g['u']; x = u*2*g['h']; y = g['topo']; A = np.stack([x, y], 1); P.listra(T, A, espi((44*r, 40*r), 2*r, 19*r, 200, 430, 20), 4.6*r, 'creme', None, (.8, 1., 1., .7, .1), .9); m = float(np.max(g['h']))*2; P.listra(T, A, espi((m*.80, 44*r), 2*r, 21*r, 160, 430, 20), 4.8*r, 'creme', None, (.8, 1., 1., .7, .1), .9); P.listra(T, A, espi((m*.52, 46*r), 2*r, 14*r, 160, 400, 20), 4.2*r, 'creme', None, (.8, 1., 1., .7, .1), .9); d = np.minimum(g['fim'], x)-9*r; T.tinta(TINTA, d-1); T.tinta(COR['ouro'][0], d)
        return f
    for s in (1, -1): a0, a1 = (14, 180) if s > 0 else (180, 346); L += manto(M, P, f'capa{s}', 'pano', a0, a1, lambda a: float(np.interp(dl(a), [14, 26, 50, 90, 130, 160, 180], [366, 352, 336, 336, 340, 356, 372])), wo, om(s), 'jade', larg=lambda a: float(np.interp(dl(a), [14, 40, 90, 140, 180], [.05, .6, 1.0, .7, .35])), nu=19, nv=8, e0=9.)[0]
    # colher de broche
    a, b = R.f(-26, 314, 28), R.f(28, 303, 30); L.append(cano('colher', 'ouro', np.array([a, (a+b)/2+FR*3, b]), 4.4*r, 4.4*r, UP, 7, ch)); L.append(ovo('colher_a', 'ouro', a, 13*r, 8*r, 9*r, ch, 10)); L.append(ovo('colher_b', 'ouro', b+np.array([5*r, 0, 2*r]), 19*r, 9*r, 13*r, ch, 12))
    for s in (1, -1): L.append(chifre(f'lapela{s}', 'ouro', [R.f(s*18, 326, 16), R.f(s*21, 362, 12), R.f(s*30, 402, 10), R.f(s*44, 428, 9), R.f(s*62, 440, 7)], 4.6*r, ch, (.8, 1, 1, .8, .1), 10, 6))
    L.append(kite(P, 'bico', 'creme', 18, 430, 520, 6., M.w_tronco, alto=3.6, vinco=2)); return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna'); S = Cone(M, P, [(430, 5, 4), (500, 18, 10), (600, 46, 24), (700, 74, 40), (790, 88, 48), (880, 92, 50)]); B = lambda w, m=None, lado=None: bordo(P, 'pano', 'ouro', w, m, None if lado is None else (lambda g: np.minimum((g['u'] if lado > 0 else 1-g['u'])*2*g['h'], g['fim'])))
    def disco(x, y, k, v=1, cor='creme'): k = k*1.35; f = _vol(P, 'rosa', x, y, k*.72, v); return lambda T, g: (P.forma(T, np.hypot(g['x']-x, (g['topo']-g['L']*y)*.9)-31*k, cor), f(T, g))
    # abas da casaca: a frente abre em curva, as costas caem em duas folhas cruzadas
    for s in (1, -1):
        z = lambda C, s=s: [(s*a, y) for a, y in C]; E = z([(7, 446), (20, 520), (40, 610), (58, 700), (66, 770), (84, 832)]); D = z([(100, 446), (110, 540), (116, 640), (116, 740), (108, 800), (86, 840)]); L += painel(M, P, S, f'saia_a{s}', *((E, D) if s > 0 else (D, E)), lambda v: 2+3*v, W, B(9, disco(6*s*r, .70, 1.05*r, s), s), 10, 12, tras='jade')
        E, D = z([(8, 444), (24, 480), (46, 520), (66, 570)]), z([(96, 444), (98, 490), (98, 540), (72, 574)]); L += painel(M, P, S, f'saia_b{s}', *((E, D) if s > 0 else (D, E)), 11, W, B(8, None, s), 7, 6, tras='jade')
    L += painel(M, P, S, 'saia_c', [(92, 446), (98, 560), (112, 680), (128, 770), (160, 820), (196, 850)], [(196, 446), (206, 560), (222, 680), (232, 760), (224, 820), (200, 856)], 6, W, B(10, disco(4*r, .66, 1.35*r)), 15, 17, 4., tras='jade'); L += painel(M, P, S, 'saia_d', [(150, 446), (160, 540), (164, 620), (150, 680), (118, 730)], [(268, 446), (262, 540), (250, 610), (216, 676), (120, 742)], 13, W, B(9, disco(-4*r, .50, .95*r, -1)), 12, 12, 4., tras='jade')
    C = np.array([S(446, a, 14*r) for a in np.arange(14, 347, 16)]); L.append(cano('cinta', 'ouro', C, 6*r, 4.6*r, UP, 7, W, 1.6)); par(L, perna_ate(M, P, 'perna', 812, 895)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'roxo', 'braco', .02, 6., 5.); WL = l.WL; d = l.dw; an = np.arange(20)*18.; k_ = np.linalg.norm(l.J[2]-l.J[1]); f = lambda k, e: np.array([l.pt(min(k, 1.), a, e*g*(.86+.14*np.cos(G(a))))+d*max(k-1, 0)*k_ for a in an]); A = [f(.22, 2), f(.24, 17), f(.50, 21), f(.80, 27), f(1.12, 36), f(1.14, 33), f(.9, 18), f(.8, 3)]; V, F, U = anel(np.array(A), fora=None); m_ = np.array(A).reshape(-1, 3).mean(0); n = len(an)
    # a casca de dentro olha para o braco
    ax = lambda K: np.array([x-(l.J[1]+d*((x-l.J[1])@d)) for x in K]); F, U = orienta(V, F, U, ax)
    def xi(T, g_): P.mat(T, 'creme', -.2); v = T.P-l.J[1]; z = v@d/k_; a = np.degrees(np.arctan2(-v[:, 1], -v[:, 0])); P.forma(T, abs(a-28)-20, 'jade'); P.risco(T, (z-1.0)*100, 'roxo', 3., 0)
    ponto(P, 'cuff', xi); par(L, cola(Peca('cuff', 'cuff', 'uniforme', V, F, U, 1.5), WL)); par(L, aro('cuff_a', 'ouro', f(.25, 17), 6.4*g, 5.4*g, d, WL, 7)); par(L, aro('cuff_b', 'ouro', f(1.13, 34.5), 5.4*g, 4.6*g, d, WL, 7)); par(L, l.aro_m('punho', 'ouro', 4, 6*g, 5*g, 3.))
    o = norma(l.pt(.1, 40, 9)-l.pt(.1, 40, 0)); par(L, voluta('voluta', 'creme', l.pt(.06, 40, 7*g), o, -d, [(x*g, y*g) for x, y in espi((0, 0), 1.5, 17, 0, 460, 18)], 4*g, 3.4*g, l.W, (.7, 1., 1., .8, .3), 20, 6)); return L
def botas(M, P):
    dy = lambda a: 12*max(np.cos(G(a)), 0)**3-10*np.sin(G(a))**2; b, L, y0, yn = bota_(M, P, 852, 'sola', 1.6, 21, ((0, 12.), (.35, 7.), (1., 4.8)), dy, bico=10); r = P.R.r; WL = M.w_perna; par(L, b.aro('boca', 'ouro', y0, 6*r, 5*r, 12*r, dy)); par(L, b.aro('torn', 'ouro', yn-2, 5.4*r, 4.2*r, 5*r, lambda a: 16*max(np.cos(G(a)), 0)**2)); PE = M.c.peso_pe(np.array([b.pt(0, b.f+14, b.so-30)]))[0]
    C = [b.pt(0, b.f+30, b.so-15*r), b.pt(0, b.f+4, b.so-17*r), b.pt(0, b.f-24, b.so-22*r), b.pt(0, b.f-42, b.so-42*r), b.pt(0, b.f-34, b.so-64*r), b.pt(0, b.f-16, b.so-64*r), b.pt(0, b.f-13, b.so-50*r), b.pt(0, b.f-23, b.so-46*r)]; par(L, chifre('bico', 'ouro', C, 15*r, PE, (1.3, 1.25, 1., .72, .5, .36, .26, .1), 20, 9))
    p = M.perna(P.R.Y(886), 326, 12*r); f = norma((p-M.perna(P.R.Y(886), 146, 0))*[1, 1, 0]); par(L, voluta('voluta', 'rosa', p, f, UP, [(x*r, y*r) for x, y in espi((0, 0), 1.5, 11, 0, 430, 16)], 3*r, 2.6*r, WL, (.7, 1., 1., .8, .3), 18, 6)); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
