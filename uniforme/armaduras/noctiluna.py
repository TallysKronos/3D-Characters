"""Set Noctiluna, pela prancha refs/mage-10/01-*: capuz de gata com lua dourada, gola em lua cheia de pontas, tunica escura de cordoes dourados, mangas de sino, cauda com no vermelho e botas altas."""
from mage import *
COR = dict(pano=('422C3E', '291C27', '704C66'), elmo=('422C3E', '291C27', '704C66'), creme=('F8E6D3', 'D8BDB0', 'FFFFFF'), mag=('922552', '5E1636', 'C04C7E'), rosa=('C42A58', '861638', 'F0708E'), gema=('B8246A', '7A1246', 'F27CB0'), ouro=('F7C52E', 'C98C1C', 'FFEE9A'), gola=('422C3E', '291C27', '704C66'), sola=('422C3E', '291C27', '704C66'), noite=('291C27', '1A1119', '422C3E'))
class Pinta(Mage):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14)
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.forma(T, sdf(B, [(0, 296), (22, 316), (38, 340), (17, 372), (0, 398)]), 'creme', fr); s.forma(T, sdf(B, [(0, 372), (52, 300), (30, 296), (0, 318)]), 'creme', 1-fr); s.risco(T, B[:, 0]-30, 'pano', 0, .8, fr*(B[:, 1] > 380)); s.risco(T, A[:, 0], 'pano', 0, .8, 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'pano', -.22)
    def p_bota(s, T): s.mat(T, 'pano', -.2); a, y = s.na_perna(T); A = np.stack([abs(a)*.6, y], 1); s.tira(T, A, [(0, 790), (0, 900)], 2.2, 'creme'); s.tira(T, A, [(0, 800), (28, 752)], 2.2, 'creme'); s.risco(T, abs(a)*.6-60, 'creme', 1.4)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.risco(T, Y-.40*L-abs(X)*.2, 'creme', 2.6); s.risco(T, H-4, 'creme', 3.2)
    def p_braco(s, T): s.mat(T, 'pano', -.2)
MATERIAIS = ('capuz:tecido cowl:tecido orelha:tecido tronco:tronco manga:manga gola:couro bacia:tecido perna:calca saia:tecido sino:tecido murca:tecido lua:laca mao:couro cano:cano pe:couro cauda:pelo', 'ouro:ouro creme:tecido mag:tecido rosa:tecido gema:gema noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 12, 30, 50, 64, 80, 100, 130, 180], [e-40*k, e-48*k, e-52*k, e-42*k, e-26*k, e-6*k, e+14*k, e+26*k, e+30*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=30, feminino=14, robusto=24)[M.n], 0., 112)
def capacete(M, P):
    S = Cupula(M, [(-128, 1, 1, 1), (-122, 30, 28, 34), (-106, 52, 52, 58), (-82, 68, 66, 76), (-56, 78, 73, 88), (-30, 88, 74, 98), (0, 99, 73, 107), (24, 106, 72, 112), (46, 108, 70, 114)]); q = S.q; f = q.f; L = []
    hem = curva([0, 14, 34, 54, 70, 86, 110, 145, 180], [-34, -47, -55, -40, -14, 12, 22, 30, 40]); hm = lambda a: float(hem(abs(a)))
    def pt(T, a, dy, falta): P.mat(T, 'pano', -.2); T.tinta(P.C['pano'][1], np.maximum(abs(abs(a)-0)*.9-.9, dy+60)); P.forma(T, falta-17, 'creme'); P.risco(T, falta-28, 'creme', 1.6, .8, (abs(a) < 62)*1.)
    be = casca_c(M, P, L, 'capuz', S, -127, hm, pt, 'noite', 40, 12); L.append(cano('capuz_o', 'creme', be(-1, 60), 4.2*f, 4.2*f, UP, 7, H1, 1.5, volta=True)); L.append(fio_('capuz_c', 'creme', [S(0, y, 1) for y in (-100, -114, -124)]+[S(180, y, 1) for y in (-120, -100, -70, -30, 6, 34)], 2.6*f, H1, 6, 26))
    # segunda camada: o capuz justo que emoldura o rosto e desce ate a gola
    S2 = Cupula(M, [(-70, 62, 62, 66), (-30, 64, 62, 72), (10, 63, 60, 72), (44, 62, 56, 68), (70, 60, 52, 62)]); an = lambda y: float(np.interp(y, [-60, -20, 20, 50, 70], [58, 62, 66, 60, 46]))
    for s in (1, -1): G_ = [[S2(s*(an(y)+(180-an(y))*u), y) for u in np.linspace(0, 1, 9)] for y in np.linspace(-52, 66, 9)]; L += tela(P, f'cowl{s}', G_, H1, lambda T, g: (P.mat(T, 'pano', -.2), P.forma(T, g['u']*2*g['h']-10, 'creme')), 'noite', 1.5, [s, 0, 0]); L.append(fio_(f'cowl_o{s}', 'creme', [S2(s*an(y), y, 0) for y in (-50, -20, 10, 40, 66)], 2.6*f, H1))
    for s in (1, -1): L.append(orelha4(P, f'orelha{s}', q(43*s, -96, 2), q(70*s, -186, 8), 33*f, 17*f, H1, lambda T, x, t, fr, la: (P.mat(T, 'pano', -.2), P.forma(T, np.where(fr, (.80-abs(x))*30, 9.), 'creme')), ((0, 1.), (.30, .92), (.62, .52), (1., .02)), (-.12*s, -1, .05)))
    # lua dourada com a gema
    C = np.array([S(a, dy, 8) for a, dy in ((-47, -114), (-46, -98), (-37, -84), (-20, -74), (0, -71), (20, -74), (37, -84), (46, -98), (47, -114))]); C = linha(C, 25); n = norma((C-q(0, -80, 0))*[1, 1, .2]); L.append(fitac('lua_o', 'ouro', C, 11*f*np.interp(np.linspace(0, 1, 25), [0, .2, .5, .8, 1], [.06, .55, 1, .55, .06]), 5*f*np.interp(np.linspace(0, 1, 25), [0, .2, .5, .8, 1], [.2, .8, 1, .8, .2]), n, H1, 8)); olho_gema(L, 'gema', S(0, -80, 14), [0, -1, .22], UP, 27*f, 27*f, 13*f, H1, folga=5*f); return L
def peitoral(M, P):
    L = tronco_(M, P, (16, 32, 12.)); R = P.R; r = R.r; T3 = no_tronco(P); wo = w_ombro(M); o = Ombro(M); L = [p for p in L if p.nome != 'beira_gola']
    # murca curta de tres abas
    y2 = curva([0, 26, 60, 90, 130, 180], [330, 338, 352, 356, 350, 346]); mu = lambda T, g: (bordo(P, 'pano', 'creme', 10., None, lambda g: np.minimum(g['fim'], g['lado']))(T, g), P.tira(T, np.stack([abs(g['u']-.5)*100, g['v']*100], 1), [(25.5, 30), (25.5, 100)], .6, 'creme', None, .3)); L += manto(M, P, 'murca', 'murca', 24, 336, lambda a: float(y2(a if a <= 180 else 360-a)), wo, mu, 'noite', nu=33, nv=8, larg=lambda a: .55)[0]
    # gola em lua, na frente e nas costas, com as pontas para cima
    yf, yb = T3(0, 292, 0)[1], R.f(0, 292, 0, True)[1]; ym = o.o[1]; k = o.k
    for j, (y0, s) in enumerate(((yf, -1), (yb, 1))):
        C = [np.array([x*k, ym+(y0+s*20*r-ym)*q, R.Z(300)+(300-y)*r]) for x, y, q in ((-119, 206, .0), (-131, 232, .05), (-116, 256, .34), (-84, 272, .72), (-44, 282, .98), (0, 286, 1.06), (44, 282, .98), (84, 272, .72), (116, 256, .34), (131, 232, .05), (119, 206, .0))]; C = linha(C, 35); t = np.linspace(-1, 1, 35); w = 14*r*np.interp(abs(t), [0, .5, .8, 1], [1, .92, .62, .05]); n = norma(np.stack([C[:, 0]*.012, np.full(35, s*1.), np.full(35, .25)], 1)); L.append(fitac(f'lua{j}', 'creme', C, w, 5*r*np.sqrt(w/w.max()), n, CH, 8, 1.8))
    flor5(P, L, 'no', 'rosa', T3(0, 284, 28), FR, 17*r, CH, 6); C = linha([T3(x, y, 9) for x, y in ((-49, 308), (-38, 328), (-20, 338), (0, 341), (20, 338), (38, 328), (49, 308))], 21); L.append(fitac('lua_p', 'creme', C, 10*r*np.interp(abs(np.linspace(-1, 1, 21)), [0, .5, 1], [1, .7, .05]), 4*r, FR, CH, 8))
    L.append(fio_('cor_m', 'ouro', [T3(0, y, 7) for y in (296, 330, 360, 396, 430)], 2.6*r, M.w_tronco)); L += losango('gema', 'gema', T3(0, 396, 11), FR, UP, 13*r, 13*r, 10*r, CH)
    for s in (1, -1): L += [fio_(f'cor_a{s}', 'ouro', [T3(s*4, 296, 10), T3(s*18, 310, 8), T3(s*30, 322, 7)], 2.4*r, CH), fio_(f'cor_b{s}', 'ouro', [T3(s*60, 328, 5), T3(s*52, 340, 6), T3(s*44, 354, 6)], 2.4*r, CH), bola(f'cor_c{s}', 'ouro', T3(s*61, 327, 6), 5*r, CH, 8), bola(f'cor_d{s}', 'ouro', T3(s*46, 347, 7), 5*r, CH, 8), fio_(f'cor_t{s}', 'ouro', [R.f(s*x, y, 6*r, True) for x, y in ((50, 342), (26, 358), (0, 374))], 2.6*r, CH)]
    L += losango('gemat', 'ouro', R.f(0, 378, 9*r, True), [0, 1, 0], UP, 16*r, 18*r, 9*r, CH); L.append(fio_('cor_v', 'ouro', [R.f(0, y, 5*r, True) for y in (392, 412, 432)], 2.2*r, M.w_tronco)); return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); WF = w_frente(M, 60); L = pernas(M, 'perna'); S = Cone(M, P, [(430, 4, 4), (500, 16, 10), (600, 46, 24), (720, 82, 42), (870, 112, 62)])
    lb = lambda g: np.minimum(g['u']*2*g['h'], g['fim']); lb2 = lambda g: np.minimum(g['lado'], g['fim'])
    par(L, painel(M, P, S, 'saia_f', [(6, 452), (15, 510), (34, 580), (58, 690), (74, 790), (86, 868)], [(96, 452), (96, 510), (96, 580), (95, 690), (94, 790), (87.5, 868)], 4, W, bordo(P, 'pano', 'creme', 1., None, lambda g: lb(g)-np.interp(g['v'], [0, .12, .4, 1], [5, 13, 17, 9])), 9, 13, tras='mag'))
    par(L, painel(M, P, S, 'saia_t', [(90, 452), (90, 540), (91, 690), (92, 790), (93, 846)], [(178, 452), (176, 540), (158, 680), (132, 780), (95, 850)], 2, W, bordo(P, 'pano', 'creme', 9., None, lambda g: np.minimum((1-g['u'])*2*g['h'], g['fim'])), 10, 12, tras='mag')); par(L, painel(M, P, S, 'saia_g', [(2, 456), (6, 520), (18, 590)], [(40, 456), (42, 540), (20, 592)], 8, WF, bordo(P, 'pano', 'creme', 1., None, lambda g: lb(g)-np.interp(g['v'], [0, .3, .8, 1], [3, 9, 20, 20])), 6, 7, tras='mag'))
    for z, f, w in ((0, 'f', WF), (180, 't', W)): L += painel(M, P, S, f'saia_b{f}', [(z-13, 456), (z-13, 510), (z-.4, 578)], [(z+13, 456), (z+13, 510), (z+.4, 578)], 13, w, bordo(P, 'pano', 'creme', 6.5, lambda T, g: P.forma(T, (abs(g['x'])/6+abs(g['v']-.36)*g['L']/15-1)*5, 'creme')), 6, 7, tras='noite')
    for j, y in enumerate((428, 440)): C = np.array([S(y+2*np.cos(G(a*3)), a, 8*r) for a in np.arange(0, 360, 12)]); L.append(aro(f'cord{j}', 'rosa', C, 4.6*r, 4.4*r, UP, W, 7))
    for z, w in ((0, WF), (180, W)):
        c = S(441, z, 17*r); fr = S(441, z, 30)-S(441, z, 0)
        for j, x in enumerate((-9, 0, 9)): q, _, _, _ = plano(c, fr, UP); L.append(roda(f'no{z}{j}', 'ouro', q(x*r, 0, (j % 2)*2), fr, UP, 10*r, 2.7*r, HP, 4)[0])
        for s in (1, -1): vi = lambda a: s*a if z == 0 else 180-s*a; a_, b_ = S(488, vi(42), 11*r), S(626, vi(58), 12*r); L += [fio_(f'cv{z}{s}', 'rosa', [S(446, vi(4), 14*r), S(466, vi(24), 13*r), a_], 3*r, w), fio_(f'co{z}{s}', 'ouro', [a_, S(560, vi(50), 12*r), b_], 3*r, W), fio_(f'cs{z}{s}', 'ouro', [a_, S(512, vi(36), 13*r), S(514, vi(22), 14*r), S(492, vi(11), 15*r)], 2.8*r, w), bola(f'cb{z}{s}', 'ouro', a_, 7*r, w, 10), bola(f'cc{z}{s}', 'ouro', b_, 7.6*r, W, 10)]
    joelho_(M, P, L, 'placa_j', 'pano', [(-70, -26), (0, -66 if M.n != 'robusto' else -54), (70, -26), (46, 14), (0, 50), (-46, 14)], 6., 5., (0, -8), 'creme', 3.6); joelho_(M, P, L, 'placa_l', 'creme', [(-20, -8), (0, -34), (20, -8), (0, 20)], 11., 3.5, (0, -7), None)
    # cauda
    y = R.f(0, 470, 0, True)[1]; q = lambda x, yy, d: np.array([x*r, y+d*r, R.Z(yy)]); L.append(cano('cauda', 'pano', linha([q(4, 520, -6), q(30, 580, 26), q(84, 640, 44), q(148, 664, 48), q(196, 668, 46), q(218, 700, 44), q(208, 738, 42), q(184, 752, 40)], 26), 9.5*r, 9.5*r, [0, 1, .2], 9, HP, 1.5)); L.append(tranca('cauda_n', 'rosa', linha([q(190, 744, 40), q(180, 764, 40), q(182, 786, 40), q(174, 800, 40)], 14), 10*r, HP, 2, 1.8, 6))
    for x, c, d in ((-12, 'creme', 0), (16, 'pano', 4)): L.append(cristal(f'cauda_p{c}', c, q(176+x, 852, 40+d), UP+np.array([-x*.008, 0, 0]), [1, 0, 0], 48*r, -44*r, 14*r, 6*r, HP))
    return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'pano', 'braco', .30, 3., 2.6); par(L, l.aro_m('punho', 'creme', -4, 8*g, 5*g, 4.)); r = P.R.r
    b = lambda a: .99+.05*np.cos(G(a))+.44*np.exp(-((a+4)/26)**2)-.04*max(-np.cos(G(a)), 0)
    def pt(T, g_): P.mat(T, 'pano', -.22); e = g_['fim']; a = abs(g_['a']); P.forma(T, np.where(g_['v'] > .3, e-15, 9.), 'creme'); P.tira(T, np.stack([a*.8, g_['v']*100], 1), [(0, 6), (0, 62), (44, 92)], 2.8, 'creme'); P.forma(T, g_['topo']-6, 'creme')
    q, s_ = sino(M, P, 'sino', .47, b, [(0, 5), (.3, 8), (1, 12)], lambda a: 62*max(np.cos(G(a)), 0)**1.3+12*abs(np.sin(G(a))), pt, 'mag', 29, 10); par(L, q); par(L, bola('sino_b', 'ouro', s_(356, 1.02, 0), 7.5*r, w_manga(M), 10)); return L
def botas(M, P):
    dy = lambda a: 34*max(np.cos(G(a)), 0)**3; b, L, y0, yn = bota_(M, P, 756, 'sola', 1.6, 17, ((0, 6.), (.3, 4.6), (.7, 3.4), (1., 4.2)), dy, bico=4); r = P.R.r; par(L, b.aro('boca', 'creme', y0, 5.4*r, 4*r, 6.*r, dy)); par(L, b.aro('torn', 'creme', yn-12*r, 5.6*r, 4.4*r, 5.6*r, lambda a: 16*np.cos(G(a)))); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
