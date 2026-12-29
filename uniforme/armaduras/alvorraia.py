"""Set Alvorraia, pela prancha refs/mage-10/04-*: elmo com dois chifres enrolados de cogumelo, manta de arraia com volutas verdes e corais, forro de morcego, no trancado com concha, saia pregueada roxa e petalas douradas."""
from mage import *
COR = dict(pano=('423372', '271D43', '6A58A4'), elmo=('FDEDD0', 'DDBF94', 'FFFFFF'), creme=('FDEDD0', 'DDBF94', 'FFFFFF'), coral=('F96466', 'C23E48', 'FFA8A0'), verde=('28C3B8', '14857F', '84F0E4'), jade=('3FCB94', '1E8A60', 'A4F4CC'), ouro=('FDCB6A', 'CC8C34', 'FFEFB8'), pessego=('F4C99A', 'CB9468', 'FFE4C4'), prata=('D8D6E0', '9C9AAA', 'FFFFFF'), gola=('423372', '271D43', '6A58A4'), sola=('FDCB6A', 'CC8C34', 'FFEFB8'), noite=('271D43', '18122C', '423372'))
class Pinta(Mage):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14)
    def p_camisa(s, T): s.mat(T, 'pano', -.22)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'pano', -.22)
    def p_bota(s, T): s.mat(T, 'creme', -.2); a, y = s.na_perna(T); A = np.stack([a*.62, y], 1); s.listra(T, A, [(-30, 800), (-6, 840), (2, 900)], 6, 'coral', None, (.8, 1., .1)); s.listra(T, A, [(34, 806), (26, 850), (10, 898)], 8, 'verde', None, (.5, 1., .1)); s.listra(T, A, [(-60, 820), (-44, 860), (-30, 900)], 7, 'verde', None, (.5, 1., .1))
    def p_pe(s, T): s.mat(T, 'creme', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, Y-.40*L, 'pano'); s.risco(T, Y-.42*L, 'ouro', 2.6); s.forma(T, np.maximum(abs(X-14)-6, .50*L-Y), 'coral'); s.forma(T, np.maximum(abs(X+16)-6, .50*L-Y), 'pano')
    def p_braco(s, T): s.mat(T, 'creme', -.2); k, a = s.no_braco(T); A = np.stack([a*.4, (k-1)*100], 1); s.listra(T, A, [(-14, 8), (2, 40), (10, 88)], 6, 'verde', None, (.5, 1., .2)); s.listra(T, A, [(24, 4), (26, 40), (16, 80)], 5, 'coral', None, (.5, 1., .2))
    def p_mao(s, T): s._mao = ('pano', 'pano', None); Dobra.p_mao(s, T)
MATERIAIS = ('chifre:laca testa:laca manta:laca forro:seda tronco:tronco manga:manga gola:couro bacia:tecido perna:calca saia:tecido petala:laca trama:tecido concha:laca mao:couro cano:laca pe:couro', 'ouro:ouro creme:laca coral:tecido verde:laca jade:tecido pessego:laca prata:metal noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 10, 24, 38, 50, 60, 70, 84, 100, 130, 180], [e-34*k, e-42*k, e-52*k, e-54*k, e-46*k, e-38*k, e-34*k, e-32*k, e-32*k, e-32*k, e-32*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=32, feminino=14, robusto=26)[M.n], 0., 62)
def capacete(M, P):
    q = Topo(M); f = q.f; L = capacho(M, P, _B(M), ('ouro', 5.4))[0]; b = _B(M)[1]; bb = lambda a: (float(b(abs(a)))-q.e)/q.k; s_ = q.sup; el = L[0]
    def topo(T, g=None): a, y = P.az(T); y = y/q.k; A = np.stack([abs(a)*.9, y], 1); P.mat(T, 'elmo', -.14); P.listra(T, A, [(20, -100), (40, -76), (80, -58), (150, -54)], 8, 'pano', None, (.4, 1., 1., .5)); P.listra(T, A, [(30, -110), (70, -84), (150, -80)], 7, 'coral', None, (.4, 1., .5)); P.listra(T, A, [(60, -44), (100, -40), (150, -42)], 4, 'verde', None, (.2, 1., .3)); P.tira(T, A, [(16, -98), (36, -66), (76, -46), (162, -44)], 1.6, 'ouro')
    type(P).p_elmo = lambda s, T: topo(T)
    for s in (1, -1):
        S1 = lambda a, y, z, s=s: s_(a*s, y, z); L += piram(f'testa_a{s}', 'creme', S1, [(1, bb(0)-2), (14, bb(14)-3), (34, bb(34)-4), (52, bb(52)-6), (34, bb(34)-15), (14, bb(14)-15), (1, bb(0)-17)], ELMO+3*f, 3*f, H1, (16, bb(16)-9), 2, 'ouro', 2.2*f, fundo=3., fr=np.array([s*.3, -1, .3])); L += piram(f'testa_b{s}', 'coral', S1, [(3, bb(0)-24), (18, bb(18)-20), (36, bb(36)-20), (26, -84), (12, -92), (3, -98)], ELMO+3*f, 3*f, H1, (17, -80), 2, 'ouro', 2.2*f, fundo=3., fr=np.array([s*.3, -1, .4]))
        # chifre: volta larga que se enrola para dentro; a boca oca olha para baixo
        C = np.array([(50, -60, -10), (74, -66, -6), (103, -80, -2), (122, -108, 2), (112, -142, 6), (78, -158, 6), (44, -146, 4), (27, -120, 2), (36, -100, 0), (50, -102, -1), (50, -112, -2)], float); rr = np.array([9, 12, 23, 31, 29, 25, 21, 15, 10.5, 6, 2.]); n = 30; X = linha(np.array([q(s*x, y, d*f) for x, y, d in C]), n); t = np.linspace(0, 10, n); w = np.interp(t, range(11), rr)*f; T_ = norma(np.gradient(X, axis=0)); N_ = norma(np.cross(T_, FR)); A = [[x+u*np.sin(G(z))*h+FR*np.cos(G(z))*h*1.25 for z in np.arange(0, 360, 30)] for x, u, h in zip(X, N_, w)]
        def ch(T, g, s=s, X=X):
            A_ = np.stack([(T.P[:, 0]-q.c[0])*s/f, (q(0, 0)[2]-T.P[:, 2])/q.k], 1); fr = (T.n[:, 1] < .15)*1.; P.mat(T, 'creme', -.3); i = ((T.P[:, None]-X[None])**2).sum(2).argmin(1)/(n-1); P.forma(T, (.60-i)*230+.35*(A_[:, 1]+130), 'coral'); P.listra(T, A_, [(122, -112), (116, -138), (96, -150), (82, -142), (90, -132)], 6.5, 'verde', None, (.2, 1., .9, .6, .3)); P.listra(T, A_, [(134, -106), (138, -128), (126, -152)], 5, 'verde', None, (.1, 1., .1)); P.listra(T, A_, [(100, -166), (74, -172), (54, -160)], 5, 'verde', None, (.1, 1., .1))
            u, v = A_[:, 0]-112, A_[:, 1]+88; c_, s__ = np.cos(G(-28)), np.sin(G(-28)); h = np.hypot((u*c_-v*s__)/30, (u*s__+v*c_)/15); T.tinta(TINTA, (h-1.18)*17, fr); T.tinta(P.C['ouro'][0], (h-1.12)*17, fr); T.tinta(P.C['pessego'][0], (h-.86)*17, fr); T.tinta(P.C['pessego'][1], np.maximum((h-.86)*17, 3-v-u*.3), fr)
        ponto(P, f'chifre{s}', ch); L.append(aneis(f'chifre{s}', f'chifre{s}', A, H1, 2.)); L.append(fio_(f'chifre_o{s}', 'ouro', [q(s*x, y, d*f) for x, y, d in ((48, -50, -30), (70, -54, -26), (92, -58, -22), (120, -62, -16), (144, -80, -8), (154, -108, 0))], 4*f, H1, 7, 18))
    L += losango('gema', 'verde', q(0, -86, -63*f), [0, -1, .34], UP, 21*f, 25*f, 17*f, H1); L += losango('gema_m', 'ouro', q(0, -86, -60*f), [0, -1, .34], UP, 28*f, 33*f, 22*f, H1)
    rosto_(M, L, q, 'prata', [(64, -28), (78, -30), (88, -6), (84, 20), (74, 40), (62, 50), (64, 26), (70, 0)], 6., 'ouro', 1.6)
    for s in (1, -1): L.append(quilha(f'aleta{s}', 'ouro', [q(s*x, y, d*f) for x, y, d in ((56, -10, 0), (68, -26, 6), (80, -40, 12), (96, -50, 18))], 12*f, 5*f, H1, (s*.5, -.8, 0), (.9, 1., .7, .4, .03), 7, 7))
    return L
def _manta(P, costas):
    def f(T, X, g):
        P.mat(T, 'creme', -.6); L = lambda C, w, c, pt=(.3, 1., .8, .05): P.listra(T, X, C, w, c, None, pt, .8)
        P.forma(T, sdf(X, [(112, 404), (150, 372), (178, 330), (196, 318), (232, 440), (170, 420)]), 'coral'); L([(120, 392), (160, 372), (196, 378)], 5, 'creme', (.1, 1., .1))
        if costas:
            for x, w, c in ((0, 11, 'verde'), (17, 8, 'coral'), (36, 7, 'coral')): L([(x*.3, 432), (x*.8, 372), (x*1.7, 306), (x*2.2, 276)], w, c, (.2, .7, 1., .9))
            L([(58, 398), (86, 384), (118, 356), (132, 330), (116, 314), (98, 322), (104, 336)], 11, 'verde', (.1, .6, 1., 1., .8, .6, .3)); L([(22, 412), (56, 384), (78, 350), (66, 330), (54, 340)], 8, 'verde', (.1, 1., 1., .7, .3)); L([(150, 344), (168, 336), (182, 350)], 6, 'verde', (.1, 1., .1))
        else:
            L([(3, 420), (12, 376), (34, 344), (56, 336), (66, 350), (56, 360), (48, 352)], 10, 'coral', (.2, .8, 1., 1., .8, .6, .3)); L([(66, 384), (90, 366), (84, 340)], 6, 'coral', (.1, 1., .1)); L([(84, 392), (112, 380), (140, 352), (142, 326), (122, 316), (108, 328), (118, 340)], 12, 'verde', (.1, .7, 1., 1., .8, .6, .3)); L([(14, 420), (32, 398), (56, 390)], 8, 'verde', (.1, 1., .1)); [L([(8, y), (24, y-8), (42, y-4)], 3.6, 'coral', (.1, 1., .1)) for y in (300, 313, 326)]
        T.tinta(TINTA, g['fim']-7.4); T.tinta(P.C['ouro'][0], g['fim']-6.4)
    return f
def peitoral(M, P):
    L = tronco_(M, P, (15, 28, 13.)); R = P.R; r = R.r; T3 = no_tronco(P); o = Ombro(M); k = o.k; wo = w_ombro(M, .8, 1.9, .6); ym = o.o[1]; yf, yb = T3(0, 330, 17)[1], R.f(0, 330, 17*r, True)[1]
    kx = k*(1.02 if M.n == 'robusto' else 1.); A = linha([(0, 288), (30, 286), (62, 268), (100, 264), (150, 288), (190, 338), (216, 424)], 21); B = np.concatenate([linha([(0, 440), (40, 414), (84, 390), (130, 386), (170, 396)], 15), linha([(170, 396), (196, 408), (216, 426)], 7)[1:]])
    fy = [curva([284, 330, 370, 410, 445], [T3(0, max(t, 330), 17)[1] for t in (284, 330, 370, 410, 445)]), curva([284, 330, 370, 410, 445], [R.f(0, max(t, 330), 17*r, True)[1] for t in (284, 330, 370, 410, 445)])]
    def pt(x, y, w, c): F = (max(yb, float(fy[1](y))) if c else min(yf, float(fy[0](y))))-ym; return np.array([-x*kx, ym+F*np.sqrt(max(1-(x/222.)**2, 0))*w, R.Z(y)])
    for c in (0, 1):
        def gr(e): return np.array([[pt(*(a+(b-a)*v), (lambda z: z+(1-z)*np.sin(np.pi/2*min(v*1.25+e, 1)))(float(suave(84, 26, a[0]))), c) for a, b in zip(A, B)] for v in np.linspace(0, 1, 9)])
        G_ = gr(0.); nm = f'manta{c}'; mt = _manta(P, c); zz = lambda T: np.stack([abs(T.P[:, 0])/kx, R.I(M.D['sola']-T.P[:, 2])], 1); par(L, tela(P, nm, G_, wo, lambda T, g, mt=mt: mt(T, zz(T), g), 'pano', 1.7, [0, 1 if c else -1, .2]))
    par(L, fio_('vara', 'ouro', [pt(x, y-3, 0, 0) for x, y in ((40, 282), (62, 268), (100, 264), (150, 288), (190, 338), (217, 428))], 5.6*r, wo, 8, 26)); par(L, [no_(f'no{i}', 'jade', pt(x, y-3, 0, 0), np.array([-1, 0, z]), 10.5*r, 7*r, wo, 10) for i, (x, y, z) in enumerate(((98, 264, 0), (170, 311, -.9)))])
    # gola de remendo coral sobre os ombros
    for c in (0, 1): par(L, tela(P, f'aba_o{c}', [[pt(x, y, (.35+.65*v if x > 40 else 1), c)+np.array([0, (6 if c else -6)*r, 3*r]) for x, y in (np.array(a)+(np.array(b)-np.array(a))*v for a, b in zip(((38, 284), (58, 272), (78, 266), (96, 265)), ((62, 322), (66, 312), (84, 304), (94, 306))))] for v in np.linspace(0, 1, 5)], wo, bordo(P, 'coral', 'ouro', 4., lambda T, g: P.risco(T, g['x'], 'verde', 3.)), None, 1.7, [0, 1 if c else -1, .4]))
    # forro de morcego, atras do braco
    B2 = np.concatenate([linha(q, 5)[:-1] for q in ([(40, 424), (66, 408), (90, 430)], [(90, 430), (106, 420), (120, 448)], [(120, 448), (142, 436), (158, 488)], [(158, 488), (172, 440), (194, 456)], [(194, 456), (204, 428), (218, 432)])]+[np.array([(218, 432)])]); A2 = linha([(40, 300), (90, 300), (150, 310), (190, 350), (216, 424)], len(B2)); par(L, tela(P, 'forro', [[np.array([-p[0]*kx, ym+26*r*(1-p[0]/240), R.Z(p[1])]) for p in (a+(b-a)*v for a, b in zip(A2, B2))] for v in np.linspace(0, 1, 6)], wo, lambda T, g: (P.mat(T, 'pano', -.5), T.tinta(P.C['pano'][1], abs(np.mod(g['u']*5, 1)-.5)*g['h']*.4-1.), T.tinta(TINTA, g['d']-1.4)), None, 1.4)); return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = WF = lambda V: w_vestido(M, V); L = pernas(M, 'perna'); S = Cone(M, P, [(430, 4, 4), (500, 20, 12), (600, 48, 26), (740, 88, 46), (880, 124, 60)])
    pt = lambda ft: (lambda T, g0: (lambda g: (P.mat(T, 'creme', -.24), (lambda X: (P.listra(T, X, [(30, 4), (44, 18), (50, 34)], 9, 'coral', None, (1., .8, .05), .8), P.listra(T, X, [(20, 34), (52, 38), (70, 46), (66, 56), (46, 54)], 6, 'verde', None, (.1, .9, 1., .8, .3), .8), P.listra(T, X, [(40, 62), (62, 58), (76, 64)], 5, 'verde', None, (.1, 1., .1), .8), P.listra(T, X, [(20, 74), (52, 78), (62, 96)], 7, 'coral', None, (.1, 1., .1), .8)))(np.stack([g['u']*100, g['v']*100], 1)), T.tinta(TINTA, g['lado']-6.6), T.tinta(P.C['ouro'][0], g['lado']-5.6)))(g0 if not ft else dict(g0, u=1-g0['u'], x=-g0['x'])))
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; q = lambda C: [(vi(a), y) for a, y in C]; pn = lambda nm, E, D, e, p, nu=8, nv=11, tr='pano': par(L, painel(M, P, S, nm+f, *((q(E), q(D)) if not ft else (q(D), q(E))), e-3*ft, W, p, nu, nv, tras=tr))
        pn('petala_a', [(16, 462), (30, 560), (58, 700), (76, 800), (89, 872)], [(66, 462), (82, 560), (96, 700), (97, 800), (91, 872)], 10, pt(ft)); pn('petala_b', [(12, 456), (30, 500), (58, 548), (82, 566)], [(96, 456), (96, 490), (95, 530), (90, 572)], 15, bordo(P, 'pano', 'ouro', 5., None, lambda g: np.minimum((g['u'] if not ft else 1-g['u'])*2*g['h'], g['fim'])), 8, 7)
        pn('saia_a', [(10, 470), (16, 600), (24, 740), (34, 790)], [(60, 470), (64, 600), (66, 740), (62, 812)], 2, pregas(P, 'pano', 5, 'ouro', 4.), 9, 9); pn('saia_b', [(50, 470), (56, 600), (60, 740), (66, 830)], [(96, 470), (96, 600), (96, 740), (94, 800)], 0, pregas(P, 'pano', 5, 'ouro', 4.), 9, 9)
    for z, fn, w in ((0, 'f', WF), (180, 't', W)):
        L += painel(M, P, S, f'saia_m{fn}', [(z-16, 470), (z-17, 700), (z-17, 850), (z-.5, 898)], [(z+16, 470), (z+17, 700), (z+17, 850), (z+.5, 898)], 4, w, pregas(P, 'pano', 5), 8, 10, tras='noite')
        # no redondo, tranca e concha
        c = S(436, z, 26*r); fr = norma((S(436, z, 40)-S(436, z, 0))*[1, 1, 0]); qq, _, _, _ = plano(c, fr, UP); L.append(roda(f'no_o{fn}', 'ouro', c, fr, UP, 23*r, 5.4*r, HP, 22)[0])
        for j, (cor, g0) in enumerate((('coral', 45), ('jade', -45), ('coral', 0), ('jade', 90))): d = np.array([np.sin(G(g0)), np.cos(G(g0))]); p = np.array([d[1], -d[0]]); L.append(fio_(f'no{fn}{j}', cor, [qq(*(d*x*r+p*y*r), z_*r) for x, y, z_ in ((-20, 5, 0), (-8, 8, 7-j*1.4), (4, 5, 3+j*1.4), (12, 8, 7-j), (20, 5, 0))], 4.4*r, HP, 7, 12))
        C = np.array([S(y, z, (24+(y-460)*.02)*r) for y in np.linspace(462, 638, 34)]); L.append(tranca(f'trama{fn}', 'trama', C, 9.5*r, w, 5, 1.8, 7)); cR = S(646, z, 30*r); L.append(torno(f'concha_o{fn}', 'ouro', cR, UP, FR, [(-6*r, 11*r), (-3*r, 14*r), (3*r, 14*r), (6*r, 11*r)], w, 12)); qc, _, _, _ = plano(cR, fr+UP*.10, UP); th = np.linspace(-1, 1, 25); rim = lambda t: 98+16*np.exp(-(t/.22)**2)-6*abs(np.sin(t*np.pi*3.5+np.pi/2))-10*abs(t)**3
        G_ = [[qc(np.sin(G(47*t))*rim(t)*v*r, -np.cos(G(47*t))*rim(t)*v*r-4*r, (5*np.sin(np.pi*v)+2.4*np.cos(t*np.pi*7)*v)*r) for t in th] for v in np.linspace(.08, 1, 7)]
        def co(T, g): P.mat(T, 'creme', -.6); t = abs(g['u']*2-1); P.forma(T, np.maximum(.80-g['v']+.10*np.cos(t*22), -9)*g['L'], 'coral'); P.forma(T, (t-.10-.06*np.sin(g['v']*3))*g['h'], 'verde', (g['v'] < .82)*1.); P.forma(T, (.86-t)*g['h'], 'coral'); T.tinta(TINTA, abs(np.mod(g['u']*7, 1)-.5)*g['h']*.28-.6); T.tinta(TINTA, g['d']-1.4)
        L += tela(P, f'concha{fn}', G_, w, co, None, 1.8, fr)
    ponto(P, 'trama', lambda T, g: (lambda k: (P.mat(T, 'creme', -.5), T.tinta(P.C['coral'][0], np.where(k < 1, -3., 3.)), T.tinta(P.C['verde'][0], np.where(k >= 2, -3., 3.))))(np.mod(T.P[:, 2]/(17*r)+abs(T.P[:, 0])*0+T.P[:, 0]/(26*r)*np.sign(-T.P[:, 1]+R.cx), 3)))
    for j, (y, c) in enumerate(((429, 'coral'), (443, 'coral'))): L.append(aro(f'cinto{j}', c, np.array([S(y+3*np.cos(G(a*2+j*180)), a, 12*r) for a in np.arange(0, 360, 12)]), 6*r, 5*r, UP, W, 8))
    par(L, perna_ate(M, P, 'pano', 812, 880)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'mao', 'braco', .06, 5., 4.); par(L, l.aro_m('punho', 'ouro', -4, 9*g, 6*g, 5.)); X = []
    for i, (a, k0, k1, w, h, c) in enumerate(((0, .80, -.26, 40, 17, 'creme'), (0, .62, -.02, 24, 22, 'coral'), (58, .86, .10, 34, 13, 'creme'), (-58, .86, .10, 34, 13, 'creme'), (0, 1.02, .60, 38, 16, 'creme'))): X += lamina_braco(P, l, f'petala{i}', a, [(k0, 5*g), (k0*.6+k1*.4, 8*g), (k1, h*g)], w*g, l.W, bordo(P, c, 'ouro', 3.2, lambda T, g: P.forma(T, abs(g['x']-4*np.sin(g['v']*4))-g['h']*.24, 'verde') if i in (2, 3) else None), (.7, 1., .06), 7, .24)
    par(L, X); return L
def botas(M, P):
    dy = lambda a: 18*max(np.cos(G(a)), 0)**4-16*max(-np.sin(G(a)), 0)**2; b, L, y0, yn = bota_(M, P, 812, 'sola', 2., 17, ((0, 9.), (.35, 5.), (1., 4.6)), dy, bico=5); r = P.R.r; par(L, b.aro('boca', 'ouro', y0, 4.6*r, 4*r, 9*r, dy)); par(L, b.aro('torn', 'ouro', yn-3*r, 7*r, 5*r, 7*r, lambda a: 12*np.cos(G(a))))
    coroa_perna(P, M, L, 'petala_a', 'creme', 866, 800, 30, 8, 17, 2, -70, 'ouro'); coroa_perna(P, M, L, 'petala_b', 'creme', 916, 858, 24, 9, 24, 2, -80, 'ouro'); return L
TEX = dict(peitoral=1536, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
