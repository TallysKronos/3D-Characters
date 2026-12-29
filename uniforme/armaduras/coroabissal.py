"""Set Coroabissal, pela prancha refs/mage-10/06-*: chapeu de concha com ondas, gaiola de corda atras, antenas, murca de espuma, no vermelho com leque, mangas largas de forro vinho, casaco azul e saia de laminas claras."""
from mage import *
COR = dict(pano=('1E2D6F', '121A42', '4458A8'), elmo=('1E2D6F', '121A42', '4458A8'), roxa=('2A2560', '18153C', '4C4490'), creme=('FDF2DB', 'D9BFA2', 'FFFFFF'), verm=('A31F4D', '64102E', 'DC5C84'), ouro=('FDD07D', 'CC9440', 'FFF0C0'), gola=('1E2D6F', '121A42', '4458A8'), sola=('1E2D6F', '121A42', '4458A8'), noite=('121A42', '0B1028', '1E2D6F'))
def ondas_(P, T, X, L, ink=.9):
    """ondas de espuma: L = [(x, y, tamanho, lado)]"""
    for x, y, r, s in L: P.listra(T, X, np.array([(x-s*r*1.5, y+r*1.05), (x-s*r*.3, y+r*.75), (x+s*r*.72, y+r*.1), (x+s*r*.55, y-r*.72), (x-s*r*.10, y-r*.80), (x-s*r*.36, y-r*.26), (x-s*r*.02, y-r*.06)]), r*.33, 'creme', None, (.05, .9, 1.15, 1., .85, .7, .4), ink)
class Pinta(Mage):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14)
    def p_camisa(s, T): s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.tira(T, B, [(10, 280), (12, 330), (0, 372)], 2.2, 'ouro', fr); s.tira(T, B, [(60, 384), (40, 420), (26, 446)], 2.2, 'ouro', fr); s.risco(T, A[:, 0], 'pano', 0, .8, 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'roxa', -.22)
    def p_bota(s, T): s.mat(T, 'pano', -.2)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, Y-.44*L-X**2*.004, 'creme'); [s.risco(T, X*(1-.004*Y)-k*11, 'creme', 0, .7, (Y < .42*L)*1.) for k in (-2, -1, 0, 1, 2)]; s.risco(T, Y-.46*L-X**2*.004, 'ouro', 2.6)
    def p_braco(s, T): s.mat(T, 'creme', -.2); k, a = s.no_braco(T); s.risco(T, (np.mod(a+11, 22)-11)*.5, 'creme', 0, .8)
    def p_mao(s, T): s._mao = ('roxa', 'roxa', None); Dobra.p_mao(s, T)
MATERIAIS = ('chapeu:laca costela:laca bola:laca tronco:tronco manga:manga gola:couro bacia:tecido perna:calca casaco:capa saia:tecido murca:tecido espuma:laca sino:tecido leque:tecido mao:couro cano:couro pe:couro', 'ouro:ouro creme:laca verm:tecido noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 12, 30, 50, 64, 80, 100, 130, 180], [e-46*k, e-50*k, e-50*k, e-44*k, e-30*k, e-12*k, e+4*k, e+10*k, e+10*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=32, feminino=14, robusto=26)[M.n], 0., 112)
def capacete(M, P):
    S = Cupula(M, [(-152, 1, 1, 1), (-147, 38, 30, 34), (-132, 74, 58, 64), (-110, 100, 76, 88), (-84, 116, 86, 102), (-56, 123, 88, 110), (-30, 121, 85, 108), (-6, 112, 80, 100), (14, 100, 72, 90)]); q = S.q; f = q.f; L = []
    h0 = curva([0, 25, 50, 75, 100, 140, 180], [-52, -46, -30, -12, -2, 6, 8]); hem = lambda a: float(h0(abs(a)))+4.5*abs(np.cos(G(a*4.5)))
    def pt(T, a, dy, fa):
        P.mat(T, 'pano', -.2); m = np.interp(abs(a), [0, 60, 120, 180], [-92, -78, -58, -54])+7*abs(np.sin(G(a*3.4+30))); X = np.stack([a*1.15, dy], 1); P.forma(T, fa-24-5*abs(np.sin(G(a*4.5))), 'creme'); T.tinta(TINTA, abs(fa-26-5*abs(np.sin(G(a*4.5))))-3.6); T.tinta(P.C['ouro'][0], abs(fa-26-5*abs(np.sin(G(a*4.5))))-2.6); P.forma(T, abs(dy-m)-3.4, 'ouro')
        for x0 in (0, 104, 207, -104): ondas_(P, T, X-[x0, 0], [(4, -114, 23, 1)])
        for x0 in (-62, 58, 160, -160): P.listra(T, X, [(x0-26, -100), (x0, -112), (x0+22, -128)], 6, 'creme', None, (.1, 1., .2), .9)
        P.risco(T, dy+140, 'ouro', 2.6)
    be = casca_c(M, P, L, 'chapeu', S, -151, hem, pt, 'creme', 48, 13); L.append(cano('chapeu_o', 'ouro', be(-1, 80), 3.4*f, 3.4*f, UP, 7, H1, 1.5, volta=True))
    # concha canelada que fecha dos lados e na nuca
    S2 = Cupula(M, [(-40, 108, 78, 96), (-10, 92, 66, 88), (20, 74, 58, 76), (50, 60, 48, 62)]); casca_c(M, P, L, 'costela', S2, lambda a: -34 if abs(a) > 84 else -34+0*a, lambda a: float(np.interp(abs(a), [58, 80, 120, 180], [44, 48, 50, 50])), lambda T, a, dy, fa: (P.mat(T, 'creme', -.3), T.tinta(P.C['creme'][1], abs(np.mod(a, 13)-6.5)*.9-1.5)), 'creme', 34, 7, 1., a0=60, a1=300)
    for s in (1, -1): L.append(fio_(f'costela_o{s}', 'creme', [S2(s*60, dy, 0) for dy in (-34, -10, 16, 44)], 3.6*f, H1))
    # gaiola de corda atras, a esquerda da pessoa
    c = q(84, -112, 78*f); R_ = 56*f; fr = norma(np.array([.42, -.88, .22])); qq, _, up, la = plano(c, fr, UP); L.append(bola('bola', 'bola', c, R_*.95, H1, 18))
    def bo(T, g): v = (T.P-c)/R_; x, y, z = v@la, v@up, v@fr; a = np.degrees(np.arctan2(x, y)); h = np.degrees(np.arccos(np.clip(z, -1, 1))); P.mat(T, 'pano', -.3); P.forma(T, np.maximum(abs(np.mod(a, 72)-36)-17, 28-h), 'creme'); P.forma(T, h-30, 'verm'); P.forma(T, h-16, 'creme')
    ponto(P, 'bola', bo); L.append(roda('gaiola', 'creme', c, fr, up, R_*1.04, 3.8*f, H1, 30)[0]); L.append(roda('gaiola_m', 'creme', c+fr*R_*.80, fr, up, R_*.60, 3*f, H1, 22)[0])
    for i in range(8): a = 45*i; d = lambda h: c+(la*np.sin(G(a))*np.sin(G(h))+up*np.cos(G(a))*np.sin(G(h))+fr*np.cos(G(h)))*R_*1.03; L.append(fio_(f'gaiola{i}', 'creme', [d(h) for h in (18, 50, 90, 130, 168)], 2.8*f, H1, 6)); L.append(ovo(f'no{i}', 'verm', d(90), 7*f, 7*f, 7*f, H1, 8)); L.append(ovo(f'nob{i}', 'verm', d(38), 4.6*f, 4.6*f, 4.6*f, H1, 7))
    for i, C in enumerate(([(104, -34, 20), (140, -28, 14), (176, -44, 8), (196, -70, 4), (205, -96, 2)], [(104, -26, 20), (150, -18, 14), (196, -28, 8), (220, -54, 4), (231, -80, 2)])): X = [q(x, y, d*f) for x, y, d in C]; L += [fio_(f'antena{i}', 'creme', X, 3.4*f, H1, 7, 18), bola(f'antena_b{i}', 'ouro', X[-1], 9*f, H1, 11)]
    L.append(ovo('no_a', 'verm', q(106, -30, 20*f), 9*f, 8*f, 9*f, H1, 9)); return L
def no_flor(L, nome, c, fr, r, W, cor='verm'):
    """no de corda em flor: cinco lacadas"""
    q, _, _, _ = plano(c, fr, UP)
    for i in range(5): a = G(72*i); L.append(roda(f'{nome}{i}', cor, q(np.sin(a)*r*.60, np.cos(a)*r*.60, (i % 2)*r*.10), fr, UP, r*.40, r*.13, W, 14)[0])
    L.append(ovo(nome+'m', cor, q(0, 0, r*.1), r*.24, r*.2, r*.24, W, 8))
def leque_(P, L, nome, Tq, W, up):
    """fitas em leque sob o no: vinho por fora, laminas claras no meio"""
    for i, (x0, x1, y1, c, e) in enumerate(((-34, -12, 432, 'verm', 9), (12, 34, 432, 'verm', 9), (-20, 20, 446, 'creme', 11))): G_ = [[Tq((x0+(x1-x0)*u)*(.18+.82*v), 346+(y1-346+((8 if c == 'verm' else 12*(1-abs(2*u-1)))))*v, e+2*np.sin(u*9)) for u in np.linspace(0, 1, 9)] for v in np.linspace(0, 1, 6)]; L += tela(P, f'{nome}{i}', G_, W, pregas(P, c, 5 if c == 'creme' else 2, 'ouro' if c == 'verm' else None, 3.), None, 1.7, up)
def peitoral(M, P):
    L = tronco_(M, P, (16, 28, 13.)); R = P.R; r = R.r; T3 = no_tronco(P); o = Ombro(M); k = o.k; wo = w_ombro(M); lq = lambda a: a if a <= 180 else a-360
    b = lambda a: .93+.10*np.cos(G(a))+.46*np.exp(-((a+52)/40)**2)
    def mg(T, g): P.mat(T, 'pano', -.24); X = np.stack([g['a'], g['v']*130], 1); ondas_(P, T, X, [(14, 72, 27, 1), (104, 80, 20, 1), (-74, 70, 24, -1), (-140, 80, 18, 1)]); e = g['fim']-6; T.tinta(TINTA, e-1.); T.tinta(P.C['ouro'][0], e)
    q, s_ = sino(M, P, 'sino', .08, b, [(0, 5), (.3, 11), (.7, 19), (1, 24)], lambda a: 58*max(np.cos(G(a+10)), 0)**1.1+16*abs(np.sin(G(a))), mg, 'verm', 31, 11, amp=3., ondas=5); par(L, q)
    # murca com espuma
    y2 = curva([0, 30, 60, 90, 130, 180], [338, 350, 362, 362, 356, 358]); sc = lambda a: 6*np.sin(G(a*5+40)); mu = lambda T, g: (P.mat(T, 'pano', -.24), T.tinta(P.C['pano'][1], abs(np.mod(g['u']*9, 1)-.5)*28-1.4), T.tinta(TINTA, np.minimum(g['fim'], g['lado'])-7.), T.tinta(P.C['ouro'][0], np.minimum(g['fim'], g['lado'])-6.)); L += manto(M, P, 'murca', 'murca', 10, 350, lambda a: float(y2(abs(lq(a)))), wo, mu, 'verm', nu=41, nv=8, larg=lambda a: .80, e0=9.)[0]
    y3 = lambda a: 326+13*np.sin(G(abs(lq(a))*6.2))+5*np.sin(G(abs(lq(a))*3)); L += manto(M, P, 'espuma', 'espuma', 34, 326, y3, wo, lambda T, g: (P.mat(T, 'creme', -.24), T.tinta(P.C['pano'][0], (g['v']-.42-.13*np.sin(g['u']*29))*60), T.tinta(TINTA, abs(.42+.13*np.sin(g['u']*29)-g['v'])*60-1.), T.tinta(TINTA, g['d']-1.4)), 'creme', nu=61, nv=8, larg=lambda a: .84, e0=13.)[0]
    sj = capa_base(M, P, lambda a: 352, lambda a: .9, 12.)
    for i, (a, v, z) in enumerate(((44, .96, 15), (78, .84, 19), (112, .86, 19), (148, .98, 16))):
        b0 = sj(-a, v, 8); d = np.array([-np.sin(G(a)), -np.cos(G(a)), 0]); par(L, chifre(f'espuma_c{i}', 'creme', [b0-d*z*1.5*r+UP*z*.5*r, b0-d*z*.3*r+UP*z*.9*r, b0+d*z*.8*r+UP*z*.75*r, b0+d*z*1.15*r-UP*z*.05*r, b0+d*z*.65*r-UP*z*.55*r, b0+d*z*.2*r-UP*z*.15*r], 8.6*r, wo, (.5, 1.1, 1.15, .9, .7, .4), 14, 8))
    Tb = lambda x, y, z: R.f(x, y, z*r, True)
    for z, Tq, fr, up in (('f', T3, FR, [0, -1, .1]), ('t', Tb, np.array([0, 1., 0]), [0, 1, .1])):
        leque_(P, L, f'leque{z}', Tq, CH, up); no_flor(L, f'nof{z}', Tq(0, 340, 23 if z == 'f' else 33), fr, 27*r, CH)
        for s in (1, -1): L += [fio_(f'cord{z}{s}', 'ouro', [Tq(s*8, 346, 14), Tq(s*22, 372, 13), Tq(s*44, 384, 10), Tq(s*62, 366, 8)], 3.4*r, CH), fio_(f'corv{z}{s}', 'ouro', [Tq(s*6, 334, 17), Tq(s*20, 316, 17), Tq(s*30, 296, 18)], 3.4*r, CH)]
    return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = WF = lambda V: w_vestido(M, V); L = pernas(M, 'perna'); S = Cone(M, P, [(430, 4, 4), (500, 22, 14), (600, 54, 30), (740, 96, 50), (880, 128, 68)])
    def cs(ft):
        def f(T, g0): g = g0 if not ft else dict(g0, u=1-g0['u'], x=-g0['x']); P.mat(T, 'pano', -.24); T.tinta(P.C['pano'][1], abs(np.mod(g['u']*3+.2, 1)-.5)*g['h']*.6-1.); X = np.stack([g['u']*2*np.maximum(g['h'], 20), g['v']*g['L']], 1); H = g['L']; ondas_(P, T, X, [(50, H*.38, 31, 1), (72, H*.72, 36, 1), (118, H*.52, 25, 1)]); P.forma(T, g['fim']-20-9*np.sin(g['u']*15), 'creme'); e = np.minimum(g['u']*2*g['h'], g['fim'])-6.5; T.tinta(TINTA, e-1.); T.tinta(P.C['ouro'][0], e)
        return f
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; q = lambda C: [(vi(a), y) for a, y in C]; pn = lambda nm, E, D, e, p, nu=8, nv=11, tr='verm': par(L, painel(M, P, S, nm+f, *((q(E), q(D)) if not ft else (q(D), q(E))), e-3*ft, W, p, nu, nv, tras=tr))
        E = [(20, 456), (34, 560), (52, 680), (68, 780), (84, 858)] if not ft else [(2, 456), (4, 560), (12, 680), (28, 770), (70, 826)]; pn('casaco_a', E, [(97, 456), (97, 560), (97, 680), (97, 780), (90 if not ft else 97, 860)], 10, cs(ft), 11, 13)
        pn('casaco_b', [(12, 452), (24, 490), (46, 524), (70, 540)] if not ft else [(4, 452), (16, 490), (42, 530), (70, 548)], [(97, 452), (97, 490), (96, 520), (92, 552)], 15, bordo(P, 'pano', 'ouro', 5., None, lambda g, d=not ft: np.minimum((g['u'] if d else 1-g['u'])*2*g['h'], g['fim'])), 9, 7)
        # laminas claras por baixo
        for i, (a0, a1, a2, y1, e) in enumerate(((3, 40, 24, 752, 6), (20, 58, 38, 838, 2), (46, 88, 68, 884, 0), (0, 30, 14, 800, 1))): pn(f'saia_l{i}', [(a0, 466), (a0+2, 640), (a0+4, y1-46), (a2-.5, y1)], [(a1, 466), (a1, 640), (a1-2, y1-50), (a2+.5, y1)], e, sombra(P, 'creme', 17.), 9, 9, 'creme')
    for z, fn, w in ((0, 'f', WF), (180, 't', W)): L += painel(M, P, S, f'saia_m{fn}', [(z-6, 470), (z-7, 700), (z-6, 830), (z-.4, 862)], [(z+6, 470), (z+7, 700), (z+6, 830), (z+.4, 862)], 9, w, pregas(P, 'creme', 2), 6, 10, tras='creme')
    L += painel(M, P, S, 'saia_e', [(-8, 440), (-15, 500), (-17, 552), (-.4, 616)], [(8, 440), (15, 500), (17, 552), (.4, 616)], 17, WF, sombra(P, 'creme', 14.), 10, 8, tras='creme'); L += painel(M, P, S, 'saia_et', [(172, 440), (166, 500), (165, 540), (179.6, 590)], [(188, 440), (194, 500), (195, 540), (180.4, 590)], 17, W, pregas(P, 'verm', 4, 'ouro', 4.), 8, 7, tras='verm')
    L.append(aro('cinto', 'ouro', np.array([S(448, a, 14*r) for a in np.arange(0, 360, 12)]), 4.6*r, 4*r, UP, W, 7)); par(L, perna_ate(M, P, 'perna', 812, 880)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'mao', 'braco', .30, 5., 3.6); par(L, l.aro_m('punho', 'ouro', -4, 7*g, 5.4*g, 4.4)); par(L, l.aro('meio', 'ouro', .30, 4.6*g, 4*g, 5.)); X = []
    for i, (a, k1, h, w) in enumerate(((0, .02, 22, 34), (52, .16, 15, 30), (-52, .16, 15, 30))): X += lamina_braco(P, l, f'costela{i}', a, [(.92, 5*g), (.62, 9*g), (k1, h*g)], w*g, l.W, bordo(P, 'creme', 'ouro', 3.2, lambda T, g: T.tinta(TINTA, abs(np.mod(g['u']*4, 1)-.5)*g['h']*.5-.7)), (.8, 1., .10), 7, .22)
    par(L, X); return L
def botas(M, P):
    dy = lambda a: 28*max(np.cos(G(a)), 0)**4; b, L, y0, yn = bota_(M, P, 814, 'sola', 2.4, 17, ((0, 9.), (.4, 4.6), (1., 4.6)), dy, bico=8); r = P.R.r; par(L, b.aro('boca', 'ouro', y0, 5.6*r, 4.6*r, 9*r, dy)); par(L, b.aro('torn', 'ouro', yn-10*r, 6.4*r, 5*r, 6.4*r, lambda a: 12*np.cos(G(a)))); X = []
    for s in (1, -1): p = lambda a, y, z: M.perna(P.R.Y(y), a*s, z*r); X.append(chifre(f'espuma{s}', 'creme', [p(20, 936, 13), p(40, 916, 14), p(66, 902, 13), p(82, 914, 14), p(66, 924, 15)], 5.4*r, M.w_perna, (.3, 1., 1.1, .8, .3), 12, 7))
    par(L, X); return L
TEX = dict(peitoral=1536, calca=1536)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
