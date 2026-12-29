"""Set Velocista, pela prancha refs/outras-areas/08-*: tiara de gema com argolas e fitas-antena, gola alta, capa curta em duas camadas, cinto em zigue-zague, caudas compridas nas costas e botas de asa."""
from gala import *
COR = dict(pano=('2E2B58', '1D1A3E', '524E88'), elmo=('FFF0DC', 'DCC4A8', 'FFFAF4'), creme=('FFF0DC', 'DCC4A8', 'FFFAF4'), jade=('17B5A6', '0C7F7C', '7BEADB'), gema=('17B5A6', '0C7F7C', '7BEADB'), gola=('2E2B58', '1D1A3E', '524E88'), ouro=('FFC928', 'D28F12', 'FFEC96'), sola=('FFC928', 'D28F12', 'FFEC96'), noite=('1E1B3E', '131029', '2E2B58'))
class Pinta(Gala):
    def __init__(s, M): super().__init__(M, COR)
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.forma(T, sdf(B, [(0, 372), (20, 330), (30, 296), (44, 300), (34, 346), (10, 400), (0, 438)]), 'creme', fr); s.forma(T, sdf(B, [(0, 340), (18, 300), (0, 296)]), 'jade', fr); s.tira(T, B, [(54, 344), (40, 380), (18, 420)], 3.4, 'creme', fr); s.forma(T, sdf(B, [(0, 384), (24, 320), (44, 300), (34, 350), (0, 430)]), 'creme', 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T):
        s.mat(T, 'pano', -.22); a, y = s.na_perna(T); A = np.stack([a*.6, y], 1); s.listra(T, A, [(14, 540), (0, 590), (-22, 650), (-22, 700), (-10, 722)], 7, 'jade', None, (.05, .8, 1., .5, .05), .9); s.listra(T, A, [(-52, 476), (-40, 510), (-44, 560)], 5, 'creme', None, (.05, 1., .05), .9); s.listra(T, A, [(10, 664), (18, 720), (-6, 776), (-30, 830), (-26, 880)], 7, 'creme', None, (.05, .9, 1., .8, .1), .9)
        s.listra(T, A, [(76, 560), (90, 640), (78, 720)], 6, 'jade', None, (.05, 1., .05), .9)
    def p_bota(s, T): s.mat(T, 'pano', -.2)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, Y-.42*L-abs(X)*.3, 'creme'); s.forma(T, Y-.27*L-abs(X)*.1, 'jade'); s.forma(T, np.maximum(H-20, .3*L-Y), 'jade'); s.risco(T, np.maximum(H-20, .3*L-Y), 'ouro', 1.8, .8, (Y > .4*L)*1.)
    def p_braco(s, T): s.mat(T, 'pano', -.2)
MATERIAIS = ('tiara:osso fita:tecido barbatana:osso tronco:tronco manga:manga antebraco:pele gola_a:tecido gola:couro bacia:tecido perna:calca capa:tecido cauda:tecido lamina:laca asa:laca mao:couro cano:couro pe:couro', 'ouro:ouro creme:laca gema:gema noite:nada sola:liso')
_T = lambda M: Tiara(M, dict(masculino=34, feminino=34, robusto=34)[M.n], 11, 5., 9, dict(masculino=17, feminino=20, robusto=20)[M.n], 108)
def cabelo(M, m): return _T(M).cabelo(m)
def bicolor(P, a, b, k0=.5, amp=.10):
    """fita de duas cores ao comprido, com a divisa ondulada"""
    return lambda T, g: (P.mat(T, a, -.24), P.forma(T, (k0+amp*np.sin(g['v']*5)-g['u'])*2*np.maximum(g['h'], 1), b))
def capacete(M, P):
    q = Topo(M); W = {'Head': 1.}; T = _T(M); L = [T.faixa('creme')]; c = T.pt(0, 0, 6); n = norma(np.array([0, -1., .5])); L.append(losan(P, 'tiara_g', c+n*2, n, UP, 34*q.f, 27*q.f, W, 'creme', None, (-6, 2, 4.5), .84)); L.append(cristal('gema', 'gema', c+n*5, UP-n*.5, [1, 0, 0], 25*q.f, -23*q.f, 17*q.f, 8*q.f, W))
    a = [T.pt(s*27, 0, 7) for s in (1, -1)]
    for s, p in zip((1, -1), a): ar, _, _ = roda(f'argola{s}', 'ouro', p+UP*6*q.f, [s*.25, -1, .2], UP, 9*q.f, 6.6*q.f, W, 16); L.append(ar); dois(M, [], []) if False else None
    # duas fitas-antena: nascem nas argolas, sobem e caem para a esquerda da pessoa
    for i, (p, C, w) in enumerate(((a[1], [(-46, -150, 14), (-42, -196, 26), (0, -232, 40), (62, -244, 58), (120, -238, 74)], 46), (a[0], [(48, -148, 14), (84, -184, 30), (150, -214, 54), (232, -206, 76), (304, -156, 94)], 54))): L += petala(P, f'fita{i}', [p+UP*8*q.f]+[q(*x) for x in C], w*q.f, [.25, -1, .3], W, bicolor(P, 'jade', 'creme', .62, .12), (.30, .85, 1., .95, .7, .03), .16, 13, 6)
    for i, (C, w) in enumerate((([(47, 6, -6), (58, -2, 0), (74, -14, 10), (92, -30, 20)], 22), ([(47, 16, -2), (58, 16, 6), (70, 14, 14), (84, 6, 24)], 18))): dois(M, L, petala(P, f'barbatana{i}', [q(*p) for p in C], w*q.f, [.4, -1, .2], W, liso(P, 'creme'), (.7, 1., .8, .5, .03), .2, 6, 5))
    return L
def peitoral(M, P):
    R = P.R; r = R.r; ch = {'Chest': 1.}; wo = w_ombro(M); L = camisa(M, P, 'camisa', None, 0., 3, 'manga', 5.); par(L, antebraco(M, .20)); L += gola(M, P, 9, 22, 14)
    L += gola_aberta(M, P, 'gola_a', 50, 34, 34, lambda T, d: (P.mat(T, 'pano', -.24), T.tinta(TINTA, d-12), T.tinta(COR['creme'][0], d-11)), 'creme', {'Chest': .9, 'Neck': .1})
    dp = lambda k: duplo(P, 'jade', 'ouro', 2.2*k, 'creme', 9*k)
    for s in (1, -1):
        a0, a1 = (16, 180) if s > 0 else (180, 344); dl = lambda a: a if a <= 180 else 360-a
        q, _ = manto(M, P, f'capa_b{s}', 'jade', a0, a1, lambda a: float(np.interp(dl(a), [16, 50, 90, 130, 180], [352, 384, 384, 380, 356])), wo, lambda T, g: (P.mat(T, 'jade', -.24), [T.tinta(c, d) for d in [g['fim']-13] for c, d in ((TINTA, d-.9), (COR['creme'][0], d))], T.tinta(COR['ouro'][0], g['fim']-3)), 'noite', larg=lambda a: float(np.interp(dl(a), [16, 60, 100, 180], [.15, .5, .5, .2])), nu=13, nv=6); L += q
        q, _ = manto(M, P, f'capa_a{s}', 'jade', a0, a1, lambda a: float(np.interp(dl(a), [16, 40, 84, 96, 130, 156, 180], [312, 330, 330, 330, 330, 338, 372])), wo, lambda T, g: (P.mat(T, 'jade', -.24), [T.tinta(c, d) for d in [np.minimum(g['fim'], (g['u'] if s > 0 else 1-g['u'])*2*g['h']*.8)-13] for c, d in ((TINTA, d-.9), (COR['creme'][0], d))], T.tinta(COR['ouro'][0], g['fim']-3)), 'noite', larg=lambda a: float(np.interp(dl(a), [16, 50, 88, 130, 180], [.2, .9, 1.35, .9, .3])), nu=17, nv=7, e0=12.); L += q
    for s in (1, -1): c = R.f(s*27, 305, 28); L.append(bola(f'botao{s}', 'ouro', c, 12*r, ch, 12))
    L.append(cano('barra', 'ouro', np.array([R.f(x, 305, 29) for x in (-24, 0, 24)]), 4*r, 4*r, UP, 7, ch)); return L
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna'); Wt = M.w_tronco; H = {'Hips': 1.}; T = T_(M); C = np.array([T(R.Y(449), a, 5*r) for a in np.arange(30, 331, 15)]); L.append(cano('cinto', 'ouro', C, 9*r, 5*r, UP, 8, W, 1.6)); fv = [(-36, 449), (-20, 442), (-10, 470), (0, 446), (10, 470), (20, 442), (36, 449)]; Z = np.array([np.array(fv[i])*(1-t)+np.array(fv[i+1])*t for i in range(6) for t in (0, .25, .5, .75)]+[fv[-1]]); L.append(fitac('fivela', 'ouro', [T(R.Y(y), a, 8*r) for a, y in Z], np.r_[9, np.full(len(Z)-2, 7.), 9]*r, 4.5*r, FR, W)); L.append(fitac('fivel2', 'ouro', [T(R.Y(y), a, 8*r) for a, y in ((160, 449), (170, 455), (180, 472), (190, 455), (200, 449))], 7*r, 4.5*r, [0, 1, 0], W))
    # caudas compridas das costas
    S = Cone(M, P, [(430, 4, 4), (600, 10, 10), (800, 20, 20)]); X = abs(S(480, 90)[0])/r; cy = (S(452, 172, 13*r)[1]-R.cx)/r
    cauda(M, P, L, 'cauda', [(12, 454, cy), (30, 510, cy+16), (72, 574, cy+36), (134, 640, cy+44), (176, 716, cy+42), (178, 780, cy+34), (146, 836, cy+22)], 92, [.18, 1, .25], W, bicolor(P, 'creme', 'jade', .56, .14), None, 15, 6, .16, (.20, .50, .85, 1., .95, .62, .03))
    cauda(M, P, L, 'caudb', [(16, 454, cy-3), (52, 510, cy+4), (78, 566, cy+14), (88, 632, cy+18)], 44, [.3, 1, .2], W, liso(P, 'jade'), None, 8, 5, .16, (.3, .8, 1., .7, .04))
    par(L, [bola('conta', 'ouro', S(452, 187, 13*r)*[-1, 1, 1], 12.5*r, H, 12)]) if S(452, 187)[0] > 0 else par(L, bola('conta', 'ouro', S(452, 187, 13*r), 12.5*r, H, 12)); par(L, perna_ate(M, P, 'perna', 812, 905)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'pano', 'braco', .14, 4., 3.2); par(L, l.aro_m('punho', 'ouro', -4, 8*g, 7.5*g, 4.6)); d = l.dw; o = norma(l.pt(.5, 0, 9)-l.pt(.5, 180, 9)); s = np.cross(d, o); b = lambda k, h: l.pt(max(k, 0), 0, 3)+o*h*g-d*max(-k, 0)*90
    par(L, petala(P, 'lamina', [b(.96, 2), b(.70, 10), b(.42, 17), b(.08, 26), b(-.26, 40)], 32*g, s, l.W, bicolor(P, 'creme', 'jade', .62, .1), (.35, .85, 1., .7, .03), .1, 10, 6)); par(L, lamina_braco(P, l, 'lamin2', 0, [(.94, 5), (.66, 9), (.40, 12), (.14, 18)], 38*g, l.W, liso(P, 'creme'), (.5, .9, 1., .7, .04))); par(L, lamina_braco(P, l, 'lamin3', 60, [(.94, 4), (.74, 6), (.56, 8), (.38, 12)], 26*g, l.W, liso(P, 'jade'), (.5, .9, 1., .7, .04))); return L
def botas(M, P):
    b, L, y0, yn = bota_(M, P, 870, cano_=((0, 4.6), (.4, 4.), (1., 4.4))); r = P.R.r; WL = M.w_perna; yb = P.R.Y; par(L, b.aro('boca', 'creme', y0, 5*r, 4*r, 5*r))
    for i, (a, da, y1, y2, w, e, c) in enumerate(((292, -14, 908, 812, 36, 34, 'creme'), (276, -10, 914, 840, 34, 44, 'jade'), (262, -6, 920, 868, 30, 46, 'creme'), (72, 8, 906, 826, 32, 26, 'creme'), (88, 8, 914, 858, 30, 30, 'jade'))): C = [M.perna(yb(y1+(y2-y1)*t), a+da*t, (7+e*t**1.4)*r) for t in (0, .33, .66, 1.)]; par(L, petala(P, f'asa{i}', C, w*r, [0, -1, .2], WL, liso(P, c), (.6, 1., .95, .62, .04), .2, 7, 5))
    p = M.perna(yb(900), 318, 11*r); f = norma((p-M.perna(yb(900), 138, 0))*[1, 1, 0]); ar, _, _ = roda('argola', 'ouro', p, f, UP, 9*r, 6.4*r, WL, 16); par(L, ar); par(L, b.aro('torn', 'creme', yn-3, 6*r, 4.6*r, 5*r)); return L
ESCONDE = {}
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
