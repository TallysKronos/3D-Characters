"""Set Vortentaculo, pela prancha refs/mage-10/10-*: chapeu de pirata com crista de concha e abas enroladas, bolero de volutas com discos trancados, mangas em gomo crescente, tentaculos na saia, calca bufante e botas de bico."""
from mage import *
COR = dict(pano=('7D2087', '4C1258', 'B054BA'), elmo=('7D2087', '4C1258', 'B054BA'), esc=('4C1C64', '2A0E36', '7A4496'), calca=('713168', '4A1C46', '9A5690'), laranja=('FD932B', 'C85E0E', 'FFC884'), creme=('FDEAB9', 'DDB878', 'FFFFFF'), ouro=('F6B94D', 'BC7C1E', 'FFEBA8'), gola=('4C1C64', '2A0E36', '7A4496'), sola=('F6B94D', 'BC7C1E', 'FFEBA8'), noite=('2A0E36', '18061F', '4C1C64'))
def disco(P, L, nome, c, fr, r, W, up=UP):
    """botao claro de corda trancada, com aro"""
    q, f, u, la = plano(c, fr, up); L.append(torno(nome, nome, c, f, u, [(-r*.36, .4), (-r*.35, r*.9), (r*.05, r), (r*.30, r*.90), (r*.36, r*.5), (r*.38, .4)], W, 18, dens=2.2)); L.append(roda(nome+'_o', 'ouro', np.asarray(c)+f*r*.12, f, u, r*.98, r*.15, W, 20)[0])
    def pt(T, g=None, c=np.asarray(c), u=u, la=la): v = T.P-c; x, y = v@la/r, v@u/r; a, b = (x+y)*2.1, (x-y)*2.1; P.mat(T, 'creme', -.5); T.tinta(P.C['ouro'][1], np.where((np.floor(a+.5)+np.floor(b+.5)) % 2 < 1, abs(np.mod(a+.5, 1)-.5), abs(np.mod(b+.5, 1)-.5))*-6+2.35); T.tinta(TINTA, abs(np.hypot(x, y)-.84)*r-.5)
    ponto(P, nome, pt)
class Pinta(Mage):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14)
    def p_camisa(s, T): s.mat(T, 'esc', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.forma(T, np.maximum(sdf(B, [(-4, 352), (16, 352), (8, 384), (0, 412), (-4, 412)]), 5-abs(B[:, 0]-4)*9), 'creme', fr); s.tira(T, B, [(18, 344), (12, 380), (0, 418)], 2., 'ouro', fr); s.risco(T, B[:, 0]-30, 'esc', 0, .8)
    def p_manga(s, T): s.mat(T, 'esc', -.22)
    def p_perna(s, T): s.mat(T, 'calca', -.22); a, y = s.na_perna(T); T.tinta(s.C['calca'][1], (abs(np.mod(a+18+6*np.sin(y*.03), 36)-18)-5*np.sin(np.clip((y-600)/220, 0, 1)*np.pi))*.6)
    def p_bota(s, T): s.mat(T, 'pano', -.2)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.risco(T, Y-.44*L-X**2*.004, 'ouro', 2.6); s.listra(T, np.stack([abs(X), Y], 1), [(0, .40*L), (14, .30*L), (30, .34*L)], 7, 'creme', None, (1., .8, .05))
    def p_braco(s, T): s.mat(T, 'esc', -.2)
    def p_mao(s, T): s._mao = ('esc', 'esc', None); Dobra.p_mao(s, T)
MATERIAIS = ('copa:couro aba:couro crista:laca tronco:tronco manga:manga gola:couro bacia:tecido perna:calca saia:tecido bolero:tecido sino:seda tent:seda mao:couro cano:couro pe:couro disco:laca', 'ouro:ouro creme:laca laranja:laca esc:tecido noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 14, 30, 46, 60, 80, 110, 150, 180], [e-36*k, e-46*k, e-52*k, e-46*k, e-38*k, e-30*k, e-22*k, e-16*k, e-14*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=32, feminino=14, robusto=26)[M.n], 0., 40)
def capacete(M, P):
    q = Topo(M); f = q.f; L = []; S = Cupula(M, [(-122, 1, 1, 1), (-119, 40, 36, 40), (-114, 82, 60, 70), (-104, 86, 65, 76), (-84, 78, 66, 76), (-60, 68, 66, 74), (-36, 65, 66, 74)])
    def cp(T, a, dy, fa):
        P.mat(T, 'pano', -.2); X = np.stack([a*1.2, dy], 1)
        for x0 in (0, 144, -144): P.listra(T, X-[x0, 0], [(-62, -74), (-34, -92), (-6, -80), (22, -94), (52, -84), (66, -98)], 5.4, 'creme', None, (.1, 1., 1., 1., 1., .1), .9)
        P.risco(T, dy+106, 'ouro', 3.)
    casca_c(M, P, L, 'copa', S, -121, lambda a: -38+4*0, cp, 'noite', 36, 9)
    # aba: bico na testa, asas compridas para os lados
    x_ = curva([0, 20, 45, 90, 135, 160, 180], [0, 26, 78, 142, 106, 44, 0]); y_ = curva([0, 20, 45, 90, 135, 180], [-28, -46, -42, -12, -14, -18]); d_ = curva([0, 20, 45, 90, 135, 180], [-90, -82, -58, 4, 64, 92]); sg = lambda a: (1 if a <= 180 else -1, min(a % 360, 360-a % 360)); fo = lambda a: (lambda s, z: q(s*float(x_(z)), float(y_(z)), float(d_(z))*f))(*sg(a % 360))
    aba_c(M, P, L, 'aba', lambda a: S(a, -62, 1), fo, lambda T, g: (P.mat(T, 'pano', -.6), T.tinta(P.C['pano'][1], abs(np.mod(g['u']*14, 1)-.5)*20-1.4)), 'esc', 'ouro', 4.4, 57, 7, lambda a: 9*f)
    for s in (1, -1):
        C = [q(s*x, y, d*f) for x, y, d in ((112, -26, 2), (142, -14, 0), (172, -18, -4), (194, -40, -6), (200, -72, -8), (184, -98, -8), (158, -106, -8), (146, -98, -8))]; L.append(chifre(f'aba_c{s}', 'pano', C, 17*f, H1, (.6, 1., 1.05, 1., .82, .55, .3, .04), 26, 11)); L.append(chifre(f'aba_d{s}', 'creme', [c+FR*8*f+np.array([-s*0, 0, 0]) for c in C[2:]], 10*f, H1, (.2, 1., 1.05, .8, .5, .05), 20, 9)); disco(P, L, f'disco{s}', q(s*194, -56, -21*f), [s*.1, -1, .05], 11*f, H1)
        L.append(chifre(f'aba_e{s}', 'ouro', [q(s*x, y, d*f) for x, y, d in ((104, -14, 0), (142, 4, -2), (180, 0, -5), (212, -30, -7), (219, -70, -9), (200, -106, -9), (166, -116, -9))], 4.2*f, H1, (.4, 1., 1., 1., .8, .5, .05), 24, 7))
    # crista de concha, atravessada
    A = [(-96, -100), (-50, -104), (0, -106), (50, -110), (92, -118)]; B = [(-122, -80), (-92, -122), (-52, -150), (-46, -166), (-14, -176), (-8, -192), (40, -204), (128, -212)]; n = 21; A = linha(np.array(A, float), n); B = np.stack([np.interp(np.linspace(0, 1, n), np.linspace(0, 1, 8), np.array(B, float)[:, j]) for j in (0, 1)], 1); kx = lambda v, u: u*0+(1-v)*0
    def pr(u, v, e): a, b = A[int(round(u*(n-1)))], B[int(round(u*(n-1)))]; p = a+(b-a)*v; p = p-np.array([26*np.sin(np.pi*v)*max(u-.55, 0)/.45, 0]); return q(p[0], p[1], (e+18*np.sin(np.pi*u)*(.4-v))*f)
    def ct(T, g):
        P.mat(T, 'esc', -.4); X = np.stack([(T.P[:, 0]-q.c[0])/f, (q(0, 0)[2]-T.P[:, 2])/q.k], 1); X[:, 0] *= np.sign(q(1, 0)[0]-q.c[0])
        for C, w in (([(-34, -128), (-4, -132), (18, -148), (12, -166), (-2, -164), (-4, -152)], 7), ([(22, -132), (50, -140), (66, -160), (56, -178), (40, -174), (40, -160)], 7.6)): P.listra(T, X, C, w, 'creme', None, (.1, .9, 1.1, 1., .7, .4), .9)
        T.tinta(TINTA, g['d']-1.3)
    G2 = [[pr(u, v, 0) for u in np.linspace(0, 1, n)] for v in np.linspace(0, 1, 8)]; L += tela(P, 'crista', G2, H1, ct, None, 1.9); L.append(cano('crista_o', 'laranja', np.array([pr(u, 1., 0) for u in np.linspace(0, 1, n)]), 8*f, 11*f, UP, 8, H1, 1.5)); L.append(cano('crista_p', 'ouro', np.array([pr(u, .96, -8) for u in np.linspace(0, 1, n)]), 3*f, 3*f, FR, 7, H1, 1.5)); L.append(fio_('crista_q', 'ouro', [pr(1., v, 0) for v in np.linspace(1, 0, 8)], 3.6*f, H1))
    # borla a esquerda da pessoa
    c = q(112, -128, -26*f); disco(P, L, 'disco_t', c, [.1, -1, .05], 17*f, H1); L.append(tranca('borla', 'ouro', linha([q(126, -136, -22*f), q(144, -142, -20*f), q(164, -156, -18*f)], 14), 6*f, H1, 5, 1.6, 7)); L.append(tranca('borla2', 'ouro', linha([q(106, -114, -30*f), q(96, -102, -34*f), q(92, -86, -36*f)], 10), 5*f, H1, 4, 1.6, 7)); L.append(tranca('borla3', 'ouro', linha([q(114, -112, -30*f), q(116, -100, -32*f), q(112, -84, -34*f)], 10), 5*f, H1, 4, 1.6, 7))
    for i, (C, cor) in enumerate((([(162, -154), (184, -178), (212, -184), (246, -164)], 'pano'), ([(164, -152), (186, -166), (210, -160), (228, -134)], 'creme'), ([(162, -158), (176, -186), (194, -200), (222, -200)], 'esc'))): L += petala(P, f'borla_p{i}', [q(x, y, (-18-2*i)*f) for x, y in C], 24*f, FR, H1, liso(P, cor), (.4, 1., 1., .7, .04), .2, 8, 5)
    rosto_(M, L, q, 'creme', [(60, -38), (76, -38), (88, -12), (84, 16), (74, 38), (58, 50), (62, 26), (68, 0)], 6., 'ouro', 1.6)
    for s in (1, -1): disco(P, L, f'disco_f{s}', q.sup(78*s, -8, 9), norma(q.sup(78*s, -8, 30)-q.sup(78*s, -8, 0)), 12*f, H1)
    return L
def peitoral(M, P):
    L = tronco_(M, P, (17, 26, 13.)); R = P.R; r = R.r; T3 = no_tronco(P); o = Ombro(M); wo = w_ombro(M); lq = lambda a: a if a <= 180 else 360-a; sj = capa_base(M, P, lambda a: 372, lambda a: .84, 8.)
    y2 = curva([0, 16, 40, 70, 100, 140, 180], [322, 342, 376, 372, 370, 386, 408])
    def bl(T, g):
        P.mat(T, 'pano', -.24); a = abs(np.mod(g['u']*360+180, 360)-180); X = np.stack([a, g['v']*100], 1); onda(P, T, X, (40, 48), 17, 90, 330, 6.4, 'creme', None, None, .9); onda(P, T, X, (146, 52), 18, 90, -330, 7., 'creme', None, None, .9); P.listra(T, X, [(18, 60), (40, 84), (66, 74), (84, 58)], 6, 'creme', None, (.1, 1., 1., .1), .9); P.listra(T, X, [(178, 78), (158, 84), (128, 78), (110, 62)], 6, 'creme', None, (1., 1., .8, .1), .9); e = np.minimum(g['fim'], g['lado'])-6.; T.tinta(TINTA, e-1.); T.tinta(P.C['ouro'][0], e)
    L += manto(M, P, 'bolero', 'bolero', 5, 355, lambda a: float(y2(lq(a))), wo, bl, 'laranja', nu=49, nv=9, larg=lambda a: .80, e0=8., fora=11)[0]
    # gola de pontas
    for i, (a, u, h, w) in enumerate(((46, 60, 26, 44), (84, 66, 30, 46), (132, 52, 26, 46))): b0 = sj(-a, .02, 8); d = np.array([-np.sin(G(a)), -np.cos(G(a)), 0]); par(L, petala(P, f'bolero_g{i}', [b0-UP*6*r, b0+d*u*.35*r+UP*h*.35*r, b0+d*u*.75*r+UP*h*.75*r, b0+d*u*1.2*r+UP*h*1.02*r], w*r, UP*.8-d*.5, wo, bordo(P, 'pano', 'ouro', 4.), (1., 1., .8, .5, .04), .22, 7, 5, 'laranja'))
    for i, (a0, a1) in enumerate(((4, 30), (4, 176))): pass
    b = lambda a: .44+.09*np.exp(-((a+34)/20)**2)+.09*np.exp(-((a-34)/20)**2); q, s_ = sino(M, P, 'sino_o', .02, b, [(0, 7), (.4, 13), (1, 17)], lambda a: 6*max(np.cos(G(a)), 0), lambda T, g: bordo(P, 'pano', 'ouro', 5., lambda T, g: P.forma(T, g['fim']-14-7*np.sin(g['a']*.12), 'creme'), lambda g: g['fim'])(T, g), 'laranja', 33, 7, M.w_braco); par(L, q)
    disco(P, L, 'disco_p', T3(0, 324, 19), FR, 17*r, CH); X = []; disco(P, X, 'disco_o', T3(-76, 306, 17) if False else o(-10, -6, 28), [-.35, -.85, .4], 13*r, wo); L += X+[p.espelho(p.nome+'_e') for p in X]; g = P.geo if False else None
    for s in (1, -1): L += [fio_(f'cord{s}', 'ouro', [T3(s*10, 330, 15), T3(s*26, 350, 13), T3(s*52, 366, 11), T3(s*66, 356, 9)], 4*r, CH), fio_(f'corv{s}', 'ouro', [T3(s*8, 316, 16), T3(s*18, 296, 17), T3(s*24, 278, 18)], 4*r, CH)]
    return L+punho(M, 'esc', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = calcao(M, P, 'perna', [(560, 8), (620, 16), (680, 24), (740, 31), (790, 30), (814, 18), (826, 6)], 1.5, 2.2); S = Cone(M, P, [(430, 4, 4), (490, 24, 18), (540, 48, 38), (600, 92, 66), (660, 128, 90), (720, 146, 100), (780, 144, 98), (850, 122, 84)])
    def tn(T, g, z=1): x = g['x']*z; P.mat(T, 'pano', -.3); d = g['h']*np.interp(g['v'], [0, .28, .45, .8, 1], [1.3, 1.1, .34, .20, -.3])-x; P.listra(T, np.stack([-x/np.maximum(g['h'], 6)*26, g['v']*100], 1), [(20, 44), (10, 54), (-4, 62), (4, 76), (16, 92)], 7, 'creme', None, (.1, .9, 1.1, .8, .05), .9); T.tinta(P.C['laranja'][0], d); T.tinta(P.C['laranja'][1], d+g['h']*.42); T.tinta(TINTA, abs(d)-3.8); T.tinta(P.C['ouro'][0], abs(d)-2.8); e = g['lado']-6.; T.tinta(TINTA, e-1.); T.tinta(P.C['ouro'][0], e); T.tinta(TINTA, g['d']-1.)
    # tentaculos: nascem no cinto, abrem e a ponta volta para dentro
    for i, (C, w, k, dd) in enumerate((([(18, 446, 14), (22, 510, 14), (30, 590, 14), (42, 690, 12), (54, 780, 10), (50, 850, 2), (42, 884, -14)], 54, 2, (.50, .74)), ([(52, 446, 10), (60, 510, 10), (70, 570, 10), (78, 640, 10), (84, 730, 10), (80, 800, 0), (74, 836, -16)], 54, 2, (.56, .80)), ([(118, 446, 8), (114, 510, 8), (106, 580, 8), (102, 660, 10), (100, 740, 8), (104, 800, 0), (108, 834, -16)], 54, 2, (.56, .80)), ([(160, 446, 12), (156, 510, 12), (148, 590, 12), (138, 690, 12), (128, 780, 10), (132, 850, 2), (140, 884, -14)], 54, 2, (.50, .74)))):
        X = linha([S(y, -a, e*r) for a, y, e in C], 20); am = C[3][0]; n = np.array([norma((S(y, -a, 60)-S(y, -a, 0))*[1, 1, 0]+UP*.25) for a, y, e in C]); n = np.stack([np.interp(np.linspace(0, 1, 20), np.linspace(0, 1, 7), n[:, j]) for j in range(3)], 1); par(L, petala(P, f'tent{i}', X, w*r, n, W, lambda T, g, z=1 if i < 2 else -1: tn(T, g, z), (.50, .62, .80, 1., 1.06, .90, .55, .03), .42, 20, 7, 'laranja'))
        Y = []; T_ = norma(np.gradient(X, axis=0))
        for j, t in enumerate(dd): m = int(t*19); disco(P, Y, f'disco{i}{j}', X[m]+n[m]*4*r, n[m], (15-2*j)*r, W)
        m = 5; la = norma(np.cross(T_[m], n[m])); Y += [cano(f'tent_b{i}{j}', 'creme' if j == 1 else 'ouro', np.array([X[m]+T_[m]*(j-1)*8*r+la*np.sin(G(a))*19*r+n[m]*(np.cos(G(a))*10-3)*r for a in np.arange(0, 360, 24)]), (6 if j == 1 else 4)*r, (6 if j == 1 else 4)*r, T_[m], 7, W, 1.5, volta=True) for j in range(3)]; L += Y+[p.espelho(p.nome+'_e') for p in Y]; [P.geo.update({}) for _ in ()]
    # faixa drapeada do quadril e cinto duplo
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; q = lambda C: [(vi(a), y) for a, y in C]; E, D = [(4, 446), (18, 476), (44, 504), (74, 516)], [(97, 446), (97, 470), (96, 494), (90, 522)]; par(L, painel(M, P, S, 'saia_a'+f, *((q(E), q(D)) if not ft else (q(D), q(E))), 19-2*ft, W, bordo(P, 'pano', 'ouro', 5., None, lambda g, d=not ft: np.minimum((g['u'] if d else 1-g['u'])*2*g['h'], g['fim'])), 9, 7, tras='laranja'))
        z = 0 if not ft else 180; c = S(440, z, 23*r); fr = norma((S(440, z, 40)-S(440, z, 0))*[1, 1, 0]); disco(P, L, f'disco_c{f}', c, fr, 21*r, HP)
    for j, y in enumerate((431, 449)): L.append(aro(f'cinto{j}', 'creme', np.array([S(y+4*np.cos(G(a*2)), a, 14*r) for a in np.arange(0, 360, 12)]), 8.4*r, 6.4*r, UP, W, 9))
    par(L, perna_ate(M, P, 'esc', 812, 880)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'mao', 'braco', .30, 3.6, 3.); [par(L, l.aro_m(f'punho{i}', c, y, 8*g, 6*g, 5.)) for i, (c, y) in enumerate((('ouro', -4), ('creme', -15)))]
    b = lambda a: .92+.36*np.exp(-((a+4)/50)**2)
    def gm(T, g): P.mat(T, 'pano', -.24); X = np.stack([g['a'], g['v']*110], 1); [P.listra(T, X, [(x0-44, 76), (x0-20, 60), (x0+4, 66), (x0+16, 44), (x0-2, 34)], 9, 'creme', None, (.1, 1., 1.1, .8, .1), .9) for x0 in (0, 120, -120)]; e = g['fim']-7.; T.tinta(TINTA, e-1.); T.tinta(P.C['ouro'][0], e)
    q, s_ = sino(M, P, 'sino', .62, b, [(0, 5), (.16, 20), (.4, 30), (.75, 28), (1, 14)], lambda a: 6*max(np.cos(G(a)), 0), gm, 'laranja', 33, 11); par(L, q); par(L, l.aro('boca', 'ouro', .06, 7*g, 6*g, 6.)); return L
def botas(M, P):
    dy = lambda a: -12*abs(np.sin(G(a)))+10*max(np.cos(G(a)), 0)**4; b, L, y0, yn = bota_(M, P, 880, 'sola', 2., 17, ((0, 13.), (.35, 6.), (1., 5.)), dy, bico=4); r = P.R.r; par(L, b.aro('boca', 'ouro', y0, 5.6*r, 4.6*r, 13*r, dy)); par(L, b.aro('torn', 'ouro', yn-2*r, 5*r, 4.4*r, 6*r, lambda a: 6*np.cos(G(a)))); bico_curvo(M, P, b, L, 'pano'); X = []; c = M.perna(P.R.Y(908), 0, 9*r); disco(P, X, 'disco_b', c, norma(M.perna(P.R.Y(908), 0, 40)-M.perna(P.R.Y(908), 0, 0)), 14*r, M.w_perna); par(L, X)
    par(L, [aro_perna(M, P, y, 9*r, c) for y, c in ((836, 'ouro'), (850, 'creme'))]) ; return L
def aro_perna(M, P, y, e, c): r = P.R.r; return aro(f'perna_o{y}', c, np.array([M.perna(P.R.Y(y), a, e) for a in np.arange(0, 360, 18)]), 7*r, 5*r, UP, M.w_perna, 8)
TEX = dict(capacete=1024, peitoral=1536, calca=1536)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
