"""Set Basalto (Tigre de Basalto), pelo conceito refs/basalto_*: elmo de tigre com presas, couraca laranja com gola de pelo e asas de membrana, abas listradas, manoplas de rocha com lava, botas de garra."""
from placas import *
COR = dict(pano=('393750', '26243A', '56537A'), elmo=('393750', '26243A', '5C5985'), gola=('302E45', '211F32', '4A4768'), ouro=('FFC24A', 'D98A22', 'FFE394'), lar=('FF7A22', 'D8530F', 'FFA45C'), creme=('FFE8C8', 'E2B58E', 'FFF8EA'), pelo=('3F3C5C', '2A2842', '625E8C'), pedra=('45426A', '2C2A46', '716DA0'), noite=('1D1B2B', '14121F', '302E45'), verm=('E8322B', 'B01C1E', 'FF6B5C'), nó=('3FA763', '26784A', '74CE90'))
class Pinta(Tinta2):
    LISO = dict(pelo=('pelo', -.02, .95), creme=('creme', -.10, .95), pedra=('pedra', -.02, .90), escuro=('pano', -.20), no=('nó', -.10, .95), sola=('noite', 2.), dedo=('pelo', -.12, .93))
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T):
        s.mat(T, 'elmo', -.12, .95); a, y = s.az(T); A = np.stack([abs(a)*1.2, y], 1); k = (s.M.D['olho']['c'][1]-s.M.D['rosto'][0][0])/97
        for p, r in (([(26, -50), (38, -70), (62, -84), (84, -92)], 8.5), ([(84, -52), (108, -66), (140, -62), (176, -72)], 7.5), ([(96, -28), (120, -42), (150, -38), (188, -46)], 7.5), ([(104, -4), (126, -18), (152, -14), (186, -22)], 7.)): s.listra(T, A, np.array(p)*[1, k], r, 'lar', None, (.1, .8, 1., .7, .08), .9)
    def p_teal(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); esp_ = lambda p: p+[(-x, y) for x, y in p[::-1]]
        s.forma(T, sdf(B, esp_([(40, 366), (30, 396), (17, 410), (24, 424), (12, 440), (0, 482)])), 'creme', fr); s.forma(T, sdf(B, esp_([(99, 270), (99, 380), (54, 392), (44, 362), (30, 366), (0, 408)])), 'lar', fr); T.linha(B, [(0, 372), (0, 402)], .6, TINTA, fr); T.linha(B, [(0, 420), (0, 480)], .5, COR['creme'][1], fr); T.linha(B, [(52, 320), (45, 362)], .7, COR['lar'][1], fr)
        s.forma(T, sdf(B, esp_([(99, 350), (99, 380), (56, 420), (34, 404), (0, 450)])), 'lar', 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22); k, a = s.no_braco(T); d = abs(k-.80-.10*abs(a)/90*np.where(abs(a) > 90, 0, 1)-np.where(abs(a) > 90, .10, 0))*105-8; s.forma(T, d, 'creme')
    def p_perna(s, T): s.mat(T, 'pano', -.22)
    def p_grevas(s, T):
        s.mat(T, 'pano', -.18); a, y = s.na_perna(T); A = np.stack([abs(a)*.62, y], 1); s.listra(T, A, [(10, 806), (16, 778), (34, 752), (52, 742)], 9, 'lar', None, (.06, .7, 1., .9, .5), 1.); s.listra(T, A, [(16, 818), (26, 796), (44, 782), (60, 776)], 6.5, 'lar', None, (.06, .8, 1., .7, .1), 1.); B = np.stack([(180-abs(a))*.62, y], 1); s.listra(T, B, [(8, 822), (14, 796), (32, 772), (52, 762)], 8.5, 'lar', None, (.06, .7, 1., .9, .3), 1.)
    def p_cano2(s, T): s.mat(T, 'pano', -.18); a, y = s.na_perna(T); d = np.maximum(abs(y-893)-13, 34-abs(a)); s.forma(T, d, 'lar')
    def p_rocha(s, T): s.mat(T, 'pedra', -.05); T.tinta(COR['pedra'][2], (.62-T.n@norma([-.45, -.45, .77]))*26)
    def p_lava(s, T): T.tinta('FF9A1A', T.t*0-9); T.tinta('F0620F', (T.n@LZ+.15)*13)
P_FACETA = Pinta.p_faceta = faceta(('5B5886', '322F4C', '26243A', '45426A'))
def _bordas(M): e = M.D['olho']['c'][1]; t = M.D['rosto'][0][0]; k = ((e-t)/97)**.6; return (lambda a: t+1.5), curva([0, 12, 26, 44, 56, 63, 69, 76, 90, 115, 180], [e-25*k, e-35*k, e-43*k, e-45*k, e-26, e-2, e+22, e+32, e+34, e+26, e+14])
def fechado(M, P, B, beira=('ouro', 5.4), dens=1.7):
    """elmo que cobre o alto da cabeca, com forro e beira"""
    W = {'Head': 1.}; b = B[1]; A, th, f = concha(M, B, True, 1.6); cen = centro(M); L = []; V, F, U = anel(A, tampa0=True, fora=None); F, U = orienta(V, F, U, lambda K: K-cen); L.append(cola(Peca('elmo', 'elmo', 'uniforme', V, F, U, dens), W)); C = np.array([f(a, float(b(abs(a))), ELMO+.4) for a in th]); L.append(aro('beira', beira[0], C, beira[1]*.9, beira[1], fora_de(C), W, 7))
    D_ = np.array([[f(a, float(B[0](0))*(1-v)+float(b(abs(a)))*v, 5.) for a in th] for v in np.linspace(0, 1, 7)]); V, F, U = anel(D_, tampa0=True, fora=None); F, U = orienta(V, F, U, lambda K: cen-K); L.append(cola(Peca('forro', 'noite', 'uniforme', V, F, U, .6), W)); return L, f, th, cen
def cabelo(M, m, B=None):
    V, W = cabelo_do_elmo(M, m, concha(M, B or _bordas(M), True, 1.6), 6.5, dict(masculino=1., feminino=1., robusto=1.)); tp = np.array([m['tipos'][i] for i in m['TP']]); k = np.unique(m['T'][np.isin(tp, CABELO)]); V[k, 2] = np.minimum(V[k, 2], M.zy(M.D['rosto'][0][0])-1); return V, W
JUBA = ((180, 56, 24, .30, 1.), (154, 50, 22, .38, 1.), (-154, 50, 22, .38, 1.), (130, 40, 18, .5, .9), (-130, 40, 18, .5, .9), (167, 40, 20, .75, .8), (-167, 40, 20, .75, .8), (142, 34, 17, .9, .7), (-142, 34, 17, .9, .7))
def capacete(M, P):
    D = M.D; e0 = D['olho']['c'][1]; B = _bordas(M); L, f, th, cen = fechado(M, P, B); W = {'Head': 1.}; R = float(max(r[3] for r in D['rosto'])); hk = (e0-D['rosto'][0][0])/97
    # testeira dourada com a ponta no meio
    b = B[1]; s = lambda u, v, e: (lambda a: f(a, float(b(abs(a)))-(3+8*(1-abs(2*u-1))**.5*0+(9+26*max(1-abs(a)/13, 0)+6*max(1-abs(abs(a)-46)/10, 0)))*v, ELMO+e+3*(1-abs(v))*(abs(a) < 8)))((u-.5)*116); L.append(placa('testeira', 'ouro', s, 23, 3, 5., W, fundo=-1., dens=2.))
    # orelhas redondas
    c = np.array([-(R*.76), cen[1]-2, M.zy(D['rosto'][0][0])-4]); n = norma(np.array([-.34, -.94, .06])); par(L, torno('orelha', 'pelo', c, n, UP, [(-11, 6), (-8, 19), (0, 25), (6, 24.5), (8, 20), (5, 15)], W, 14, dens=1.6)); par(L, torno('orelha_d', 'creme', c, n, UP, [(3., 17), (8.5, 15), (9.5, 9), (9.6, 1)], W, 12, dens=1.6))
    # presas dos lados do rosto
    p = f(-64, e0+8, ELMO+4); q = norma((p-cen)*[1, 1, 0]); par(L, garra('presa', 'creme', [p+UP*13-q*2, p+q*3, p+q*3-UP*26, p-q*1-UP*50+FR*2, p-q*6-UP*70+FR*4], 10.5, q, W, 9, 10, (.45, .92, 1., .86, .55, .04)))
    return L+juba(M, f, b, JUBA, 'pelo')
def peitoral(M, P):
    L = malha_tronco(M)+gola(M, P, 12, 24, 13.); R = P.R; r = R.r; Y = R.Y; g = M.g; ch = {'Chest': 1.}; wo = w_ombro(M)
    for p in L: p.tipo = 'manga' if p.nome.startswith('manga') else p.tipo
    # pelo: mechas que saem do pescoco e caem por cima dos ombros
    o = Ombro(M); xo = abs(o.o[0]); cy = R.cx
    def fio(i, a, rx, ry0, ry1, zf, lg, y0, sub): s = M.tronco(M.yt+y0, a, 4); d = np.array([np.sin(G(a)), -np.cos(G(a))]); fim = np.array([d[0]*rx*xo, cy+d[1]*(ry0 if d[1] < 0 else ry1)*g**.8, M.zy(Y(zf))]); m = s*.5+fim*.5; m[2] = s[2]+sub; return mecha(f'pelo{i}', 'pelo', [s, s*.72+m*.28+UP*sub*.35, m, fim*.72+m*.28+UP*3, fim], lg*g**.8, 9, np.cross(norma(fim-s), UP), wo, 7, 7, 1.5, forma=(.7, 1., 1., .62, .02))
    k = 0
    for a, rx, zf, lg, y0, sub in ((36, 1.22, 326, 21, 14, -6), (55, 1.62, 324, 23, 9, 3), (74, 1.92, 316, 25, 6, 8), (92, 2.02, 308, 25, 4, 11), (110, 1.90, 314, 25, 4, 9), (129, 1.60, 328, 24, 6, 2), (150, 1.25, 340, 23, 9, -4), (46, 1.10, 304, 20, 4, 6), (66, 1.45, 298, 22, 0, 13), (88, 1.60, 292, 23, -2, 16), (110, 1.50, 296, 22, -2, 14), (134, 1.20, 308, 22, 0, 8), (160, .95, 322, 22, 2, 3)): L.append(fio(k, -a, rx, 72, 78, zf, lg, y0, sub)); L.append(fio(k+1, a, rx, 72, 78, zf, lg, y0, sub)); k += 2
    for i, (a, z, w) in enumerate(((166, 356, 22), (-166, 356, 22), (180, 372, 26))): x = np.sin(G(a))*30; L.append(mecha(f'nuca{i}', 'pelo', [M.tronco(M.yt+3, a, 7), R.f(x*1.2, 312, 13, True), R.f(x*1.3, 334, 11, True), R.f(x*.8, z, 6, True)], w*g**.8, 9, [1, 0, 0], ch, 7, 7, 1.5, forma=(.8, 1, 1., .66, .02)))
    # dragonas escuras de beira dourada, em volta do braco
    for i, (t0, t1, e0, e1, tb) in enumerate(((.02, .46, 7, 19, 5.4), (-.04, .27, 14, 26, 5.))):
        s = lambda u, v, e, t0=t0, t1=t1, e0=e0, e1=e1: (lambda a: M.braco(t0+(t1-t0)*v*(1-.30*abs(a/112)**1.4), a, (e0+(e1-e0)*v)*r+e))((u-.5)*224); par(L, [verso(f'drag{i}_v', 'noite', s, 11, 4, o.W), placa(f'drag{i}', 'escuro', s, 11, 4, 3., o.W, fundo=0., dens=1.5)]); C = np.array([s(u, 1, 2.6) for u in np.linspace(0, 1, 15)]); par(L, cano(f'drag{i}_f', 'ouro', C, tb*r, tb*.85*r, M.p('RightLowerArm')-o.o, 6, o.W, 1.6))
    # presas penduradas, corda e no verde
    b0 = [R.f(s*46, 311, 17) for s in (-1, 1)]; par(L, [bola('conta', 'creme', b0[0], 16.5*r, ch, 12), garra('presa', 'creme', [b0[0]+UP*4, b0[0]+np.array([-2, -7, -18])*r, R.f(-45, 350, 19), R.f(-40, 374, 13), R.f(-34, 396, 8)], 13*r, [1, 0, 0], ch, 9, 9, (.7, 1., .95, .76, .44, .03))])
    m = R.f(0, 316, 9); L.append(cano('corda', 'creme', linha([b0[0], b0[0]*.5+m*.5-UP*2, m, b0[1]*.5+m*.5-UP*2, b0[1]], 11), 6*r, 6*r, UP, 7, ch)); L.append(bola('conta_m', 'creme', R.f(0, 305, 10), 8*r, ch, 9)); n = R.f(0, 322, 17); L.append(bola('no', 'no', n, 9.5*r, ch, 10))
    for s in (1, -1):
        L.append(cano(f'laco{s}', 'no', np.array([n+np.array([s*(13-11*np.cos(x)), 0, 5+7.5*np.sin(x)])*r for x in G(np.arange(10)*36.)]), 5*r, 5*r, FR, 6, ch, 1.6, volta=True)); G_ = [[n+np.array([s*(3+13*v)+(u-.5)*(8+7*v), 3+1.5*v, -6-39*v])*r for u in (0, .5, 1)] for v in (0, .35, .7, 1)]; L += folha(f'fita{s}', 'no', G_, FR, ch, 1.8)
    # asas: varetas de osso em V e membrana vermelha com o raio creme
    J = [R.f(0, 398, 9, True), R.f(-38, 340, 21, True)]; yb = J[1][1]; q = r**.6; X = lambda x, y, d: np.array([-x*q*(1.18 if M.n == 'robusto' else 1), yb+d*q, J[1][2]-(Y(337)-Y(278))*0+(337-y)*q]); j2, pt = X(106, 222, 42), X(194, 184, 96); par(L, [cano('vara0', 'creme', linha([J[0]+[3, 0, 0], J[0]*.5+J[1]*.5, J[1]], 5), 6.4*q, 6.4*q, [0, 1, 0], 7, ch), cano('vara1', 'creme', np.linspace(J[1], j2, 4), np.array([7, 6.4, 5.8, 5.6])*q, 6*q, [0, 1, 0], 7, ch), garra('vara2', 'creme', [j2, X(136, 201, 60), X(166, 188, 80), pt], 7*q, [0, 1, 0], ch, 7, 8, (.95, .9, .76, .6, .36, .04)), bola('nó1', 'creme', J[1], 12.5*q, ch), bola('nó2', 'creme', j2, 11.5*q, ch)])
    t = np.linspace(0, 1, 15); at = lambda K: np.array([[np.interp(x, np.linspace(0, 1, len(K)), np.array(K)[:, i]) for i in range(3)] for x in t]); A = at([J[1], J[1]*.5+j2*.5, j2, X(150, 194, 70), pt]); Bx = [X(56, 322, 13), X(104, 296, 26), X(163, 281, 46), X(158, 254, 50), X(163, 236, 58), X(179, 206, 78), pt]; Bx = at(Bx); G_ = [[a*(1-u)+b*u for u in (0, .25, .5, .75, 1)] for a, b in zip(A, Bx)]
    def raio_(T, g): s = P; s.mat(T, 'verm', -9); z = np.interp(g['v'], [0, .10, .30, .36, .55, .62, .82, .93], [.5, .5, .62, .34, .60, .36, .52, .5]); w = np.interp(g['v'], [0, .10, .5, .85, .93, 1], [0, 0, .115, .07, 0, 0]); d = (abs(g['u']-z)-w)*2*g['h']; T.tinta(TINTA, d-1.0, (w > 0)*1.); T.tinta(COR['creme'][0], d, (w > 0)*1.)
    par(L, lamina(P, 'memb', G_, [0, 1, 0], ch, raio_, dens=1.6)); C = np.array([x[-1] for x in G_]); return L+punho(M, 'escuro', None)
def listras(P, lado=1):
    def f(T, g):
        s = P; s.mat(T, 'lar', -.30); u = g['u'] if lado > 0 else 1-g['u']; v = g['v']
        for v0, u1, w, inc in ((.20, .42, .050, .10), (.40, .34, .058, .12), (.60, .36, .055, .12), (.78, .42, .045, .10)): x = (1-u)/(1-u1); d = (abs(v-v0+inc*(1-x)*-1)-w*(1-x))*g['L']; T.tinta(COR['noite'][0], np.where(x < 1, d, 9.))
        for v0, u1, w, inc in ((.32, .46, .04, .06), (.52, .44, .04, .06)): x = u/u1; d = (abs(v-v0-inc*x)-w*(1-x))*g['L']; T.tinta(COR['noite'][0], np.where(x < 1, d, 9.))
    return f
def calca(M, P):
    L = pernas(M, 'perna'); R = P.R; r = R.r; W = lambda V: w_saia(M, V); T = T_(M); Y = R.Y; P.p_osso = lambda T_: P.mat(T_, 'creme', -.24)
    for nome, vira in (('f', lambda a: a), ('t', lambda a: 180-a)):
        q = lambda C: [(vira(a), y) for a, y in C]; o, s = aba(M, P, f'aba_{nome}', q([(18, 462), (24, 512), (36, 570), (58, 640)]), q([(88, 462), (92, 500), (84, 566), (60, 640)]), lambda v: 6+22*v**1.3, W, listras(P, 1), 9, 9); par(L, o)
        o, s = aba(M, P, f'lasca_{nome}', q([(10, 470), (20, 530), (31, 588)]), q([(34, 470), (36, 530), (32, 588)]), lambda v: 3.5+6*v, W, lambda T_, g: P.mat(T_, 'creme', -.24), 4, 6); par(L, o)
        c = 0 if nome == 'f' else 180; o, s = aba(M, P, f'ponta_{nome}', [(c-19, 462), (c-14, 500), (c, 566)], [(c+19, 462), (c+14, 500), (c+.6, 566)], lambda v: 10+4*v, w_frente(M, 60) if c == 0 else W, lambda T_, g: (P.mat(T_, 'creme', -.24), T_.tinta(COR['creme'][1], abs(g['x'])-.7)), 7, 6); L += o
        # cinta em V
        C = np.array([T(Y(y), c+a, e) for a, y, e in ((-31, 466, 15), (-18, 478, 16), (0, 494, 17), (18, 478, 16), (31, 466, 15))]); L.append(cano(f'cinta_{nome}', 'ouro', linha(C, 9), 7*r, 5*r, UP, 6, W, 1.7))
    # placas do quadril com moldura dourada
    s = lambda u, v, e: (lambda a: T(Y(436+(66+10*np.sin(np.pi*u))*v), a, 9+e+13*v))(24-6*v*0+132*u); par(L, [verso('quadril_v', 'noite', s, 13, 4, W), placa('quadril', 'escuro', s, 13, 4, 3., W, fundo=-2., dens=1.5)]); C = [s(u, 1, 3) for u in np.linspace(0, 1, 13)]+[s(1, v, 3) for v in (.66, .33)]+[s(u, 0, 3) for u in np.linspace(1, 0, 10)]+[s(0, v, 3) for v in (.33, .66)]; par(L, cano('quadril_f', 'ouro', C, 6*r, 4.6*r, fora_de(np.array(C)), 6, W, 1.6, volta=True))
    yk = M.D['juntas']['joelho'][1]; c = M.perna(yk-8, 350, 0.); par(L, piramide('joelho', c, norma(np.array([-.17, -1, .03])), 47*r, 47*r, 22*r, {'RightUpperLeg': .5, 'RightLowerLeg': .5})); return L
class Manopla:
    def __init__(s, M): J = [M.p(f'Right{x}') for x in ('LowerArm', 'Hand')]; s.j = J[0]; s.sc = np.linalg.norm(J[1]-J[0])/100; s.d = norma(J[1]-J[0]); o = np.cross(s.d, [0, 1., 0]); s.o = norma(o*(-1 if o[0] > 0 else 1)); f = np.cross(s.o, s.d); s.f = norma(f*(-1 if f[1] > 0 else 1)); s.k = dict(masculino=1., feminino=.92, robusto=1.16)[M.n]; s.R = curva([-24, -4, 18, 46, 78, 108, 132], [34, 41, 50, 57, 58, 53, 44]); s.W = {'RightLowerArm': 1.}
    def c(s, z): return s.j+s.d*z*s.sc+s.o*9*s.k*float(suave(-20, 40, z))
    def __call__(s, a, z, e=0.): return s.c(z)+(s.o*np.cos(G(a))+s.f*np.sin(G(a)))*(float(s.R(z))*s.k+e)
def luvas(M, P):
    m = Manopla(M); W = m.W; L = []; l = Luva(M); par(L, l.mao('dedo', 2.2)); an = np.arange(14)*360/14; r = m.k
    A = np.array([[m(a, z, e) for a in an] for z, e in ((-14, -14), (-16, -7), (10, -7), (46, -7), (78, -7), (108, -7), (128, -6), (134, -10), (130, -24))]); V, F, U = anel(A, tampa1=True); par(L, cola(Peca('miolo', 'sola', 'uniforme', V, F, U, 1.), W)); N = 7; w = 360/N; zz = lambda a, z, h: z+h*(abs(np.mod(a/w*2, 2)-1)*2-1)
    for i in range(N):
        c = i*w; j = c+w/2; h = .485*w
        par(L, laje(f'rA{i}', 'rocha', m, [(j-h, -10-6*np.cos(G(j-h))), (j, -14-8*np.cos(G(j))), (j+h, -10-6*np.cos(G(j+h))), (j+h, 16), (j+h*.5, 18), (j, 30), (j-h*.5, 18), (j-h, 16)], W, dens=1.6))
        par(L, laje(f'rB{i}', 'rocha', m, [(c-h, 33), (c-h*.52, 20), (c+h*.52, 20), (c+h, 33), (c+h, 60), (c, 70), (c-h, 60)], W, (-4., 2., 7.), dens=1.6))
        par(L, laje(f'rC{i}', 'rocha', m, [(c-h, 76), (c, 86), (c+h, 76), (c+h, 114), (c, 122), (c-h, 114)], W, dens=1.6))
    a_ = np.arange(2*N)*w/2; par(L, aro('lava', 'lava', np.array([m(a, 73 if i % 2 == 0 else 63.5, 2.) for i, a in enumerate(a_+0)]), 9.5*r, 5.*r, m.d, W, 6)); par(L, aro('fio_m', 'ouro', np.array([m(a, 125 if i % 2 == 0 else 116, 1.5) for i, a in enumerate(a_)]), 5*r, 4*r, m.d, W, 6)); C = np.array([m(a, -15-9*np.cos(G(a))*(1 if np.cos(G(a)) > 0 else .3)-5*(i % 2), .5) for i, a in enumerate(a_)]); par(L, aro('boca', 'ouro', C, 6*r, 4.8*r, m.d, W, 7))
    # garras grandes nas costas da mao
    for i, x in enumerate((-31, -10.5, 10.5, 31)):
        b = m.c(121)+m.o*(17-3*abs(x)/31)*r+m.f*x*r; par(L, garra(f'garra{i}', 'creme', [b, b+m.d*18*r+m.o*7*r, b+m.d*42*r+m.o*6*r, b+m.d*62*r-m.o*3*r, b+m.d*76*r-m.o*13*r], 12.5*r, m.f, W, 8, 9, (.7, 1., .98, .76, .42, .03)))
    return L
def botas(M, P):
    b = Bota(M); R = P.R; r = R.r; L = []; Y = R.Y; V_ = lambda h: (lambda a: h*max(np.cos(G(a)), 0)**3); y0 = Y(738); yn = b.yf-10; par(L, b.pe('escuro', 'sola', 1.8)); par(L, solado2(b, 'sola', 25, 4.5)); par(L, vivo_sola(b, 'ouro', 25, 5, 3.*r))
    q = b.cano('grevas', [(y0, 5.), (y0+30, 3.8), (Y(812), 3.4), (Y(846)+30, 2.2)], V_(22)); par(L, q); par(L, b.aro('boca', 'ouro', y0, 6.4*r, 5*r, 5.6, V_(24))); y1 = Y(846); par(L, b.cano('cano2', [(y1, 9.*r), (y1+16, 7*r), (Y(878), 5.4*r), (yn-6, 6.5*r), (yn+5, 1.)], V_(16))); par(L, b.aro('torn', 'ouro', y1, 6.6*r, 5*r, 9.5*r, V_(17))); par(L, b.aro('peito', 'ouro', yn-10, 5.6*r, 4.6*r, 8.*r, V_(20)))
    for i, d in enumerate((-.70, .0, .70)):
        z = 9*abs(d); X_ = d*b.w; c = b.pt(X_, b.f+20+z, b.so-37); e = norma(b.pt(X_, b.f-20, b.so-24)-c); par(L, torno(f'dedo{i}', 'dedo', c, e, UP, [(-24, 9), (-10, 17*r), (4, 18*r), (12, 14*r), (17, 7)], M.c.peso_pe, 9)); par(L, b.garra(f'garra{i}', 'creme', X_, [(b.f+22+z, b.so-42), (b.f+3+z, b.so-49), (b.f-15+z, b.so-41), (b.f-23+z, b.so-19)], 14.*r))
    return L
TEX = dict(calca=1024, luvas=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
