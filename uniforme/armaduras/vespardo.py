"""Set Vespardo, pela prancha refs/dobracula-e-companhia/09-*: capuz de concha com ziguezague verde, lenco roxo, ombreiras de besouro, tunica clara de gemas, abdome de vespa nas costas com corda trancada, calcao bufante e botas de sola grossa."""
from dobra import *
COR = dict(pano=('FFEFDC', 'E0C3AA', 'FFFFFF'), elmo=('FFEFDC', 'E0C3AA', 'FFFFFF'), creme=('FFEFDC', 'E0C3AA', 'FFFFFF'), verde=('1E5C4E', '103A32', '3E8A78'), oliva=('4F7D24', '335612', '8FC052'), vinho=('8E2D5E', '611A3E', 'BE5A8C'), roxo=('A44CC4', '743093', 'D48AEE'), gema=('A04CD0', '6E2C98', 'E0B0FF'), lima=('7CE05C', '4CA838', 'C4FFA8'), rosa=('F2806C', 'C45A4C', 'FFB4A4'), ouro=('FAC850', 'C98F28', 'FFEBA6'), gola=('1E5C4E', '103A32', '3E8A78'), sola=('1E5C4E', '103A32', '3E8A78'), noite=('4A1632', '300C20', '8E2D5E'))
class Pinta(Dobra):
    def __init__(s, M): super().__init__(M, COR)
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1)
        for o in (fr, 1-fr): s.forma(T, sdf(B, [(80, 280), (40, 280), (52, 318), (60, 350), (90, 350)]), 'verde', o); s.tira(T, B, [(40, 284), (52, 320), (62, 352)], 2.4, 'ouro', o); s.tira(T, B, [(62, 362), (44, 372), (30, 392), (17, 440)], 5.4, 'verde', o)
    def p_manga(s, T): s.mat(T, 'creme', -.22)
    def p_perna(s, T): s.mat(T, 'vinho', -.22); a, y = s.na_perna(T); s.risco(T, (abs(np.mod(a+22, 44)-22))*.6-9.6, 'vinho', 0, .8, (y < 690)*1.)
    def p_bota(s, T): s.mat(T, 'creme', -.2); a, y = s.na_perna(T); s.forma(T, abs(a)*.6-9, 'vinho'); s.risco(T, (abs(a)-60)*.6-6*np.sin(y*.06), 'creme', 0, .8)
    def p_pe(s, T): s.mat(T, 'vinho', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, Y-.52*L, 'verde'); s.forma(T, Y-.36*L-X**2*.004, 'creme'); [s.risco(T, X-k*11, 'creme', 0, .9, (Y < .36*L)*1.) for k in (-1, 1)]
    def p_braco(s, T): s.mat(T, 'vinho', -.2)
MATERIAIS = ('capuz:tecido lenco:tecido tronco:tronco manga:manga antebraco:pele gola:couro ombro:casco abdome:casco corda:tecido bacia:tecido perna:tecido barra:tecido canela:pele aba:tecido garra:osso mao:couro punho:tecido cano:tecido pe:couro', 'ouro:ouro creme:tecido lima:casco gema:gema roxo:tecido oliva:casco noite:nada sola:liso')
class Capuz:
    """casca grande aberta na frente: a = rumo em volta do rosto (0 = alto), v = 0 na beira e 1 no fundo"""
    AB = 126
    def __init__(s, M): q = s.q = Topo(M); s.d = curva([0, .2, .45, .7, .9, 1], [-66, -30, 24, 72, 97, 103]); s.x = curva([0, .2, .45, .7, .9, 1], [101, 109, 107, 82, 38, 2]); s.y = curva([0, .2, .45, .7, .9, 1], [102, 113, 110, 82, 36, 2])
    def __call__(s, a, v, e=0.):
        c = np.cos(G(a)); x, y = float(s.x(v)), float(s.y(v)); k = 1+e/95; ab = max(-c, 0); return s.q(np.sin(G(a))*x*k*(1-.05*ab), -14-c*(y*(1. if c > 0 else .80))*k, (float(s.d(v))-14*max(c, 0)*(1-v)+24*ab*(1-v)+(e*(v-.2) if v > .2 else 0)))
def cabelo(M, m):
    """o cabelo so encosta no lado de dentro do capuz"""
    C = Capuz(M); q = C.q; V, W = m['V'].copy(), list(m['W']); tp = np.array([m['tipos'][i] for i in m['TP']]); k = np.unique(m['T'][np.isin(tp, CABELO)]); o = q(0, -14, 16)
    for i in k:
        p = (V[i]-o)/np.array([90*q.f, 78, 86*q.k]); n = np.linalg.norm(p)
        if V[i][1] > o[1]-52 and p[2] > -.75: W[i] = {'Head': 1.}; V[i] = o+(V[i]-o)*min(1, .93/max(n, 1e-6))
    return V, W
def capacete(M, P):
    C = Capuz(M); q = C.q; f = q.f; W = {'Head': 1.}; L = []; nu, nv = 27, 11; AB = C.AB; sup = lambda u, v, e: C((u*2-1)*AB, v, e)
    A = lambda e: np.array([[sup(u, v, e) for u in np.linspace(0, 1, nu)] for v in np.linspace(0, .97, nv)]); cen = q(0, -14, 20)
    def cz(T, g):
        """ziguezague verde nos dois lados e a costura dourada"""
        P.mat(T, 'creme', -.24); a, v = (g['u']*2-1)*AB, g['v']; s = abs(a); z = v-.42-.085*np.sign(np.sin(G(s*6.2)))*np.minimum(abs(np.sin(G(s*6.2)))*1.5, 1); P.forma(T, np.maximum(abs(z)*190-9, np.maximum(16-s, s-104)*1.3), 'verde'); P.forma(T, v*190-11, 'rosa'); 
    X = A(0); V, F, U = anel(X, fecha=False, fora=None); F, U = orienta(V, F, U, lambda K: K-cen); L.append(cola(Peca('capuz', 'capuz', 'uniforme', V, F, U, 1.5), W)); P.liga('capuz', X, nv, nu, 0, cz); X = A(-5); V, F, U = anel(X, fecha=False, fora=None); F, U = orienta(V, F, U, lambda K: cen-K); L.append(cola(Peca('capuz_v', 'vinho', 'uniforme', V, F, U, .8), W))
    rim = np.array([C(a, 0, -2) for a in np.linspace(-AB, AB, 31)]); L.append(cano('beira', 'rosa', rim, 5*f, 5*f, FR, 8, W, 1.5)); r2 = np.array([C(a, .10, 2) for a in np.linspace(-AB, AB, 31)]); L.append(cano('friso', 'ouro', r2, 4.4*f, 4.4*f, FR, 7, W, 1.5)); L.append(cano('fundo', 'ouro', np.array([C(s*AB, v, -1) for s, vs in ((-1, np.linspace(0, .96, 10)), (1, np.linspace(.96, 0, 10))) for v in vs]), 3.6*f, 3.6*f, UP, 7, W, 1.4))
    for i, a in enumerate((-62, 0, 62)): L.append(cano(f'nervura{i}', 'ouro', np.array([C(a, v, 2) for v in np.linspace(.10, .96, 12)]), 3.8*f, 3.8*f, UP, 7, W, 1.4))
    n = norma(np.array([0, -1., .42])); c = C(0, .07, 4); L += losango('gema', 'gema', c+n*4*f, n, UP, 30*f, 30*f, 25*f, W, .62)
    t = C(0, .46, 7); flor5(P, L, 'no_t', 'lima', t, [0, -.2, 1], 15*f, W, 5, FR)
    for s in (1, -1): p = C(s*(AB-4), .06, 6); flor5(P, L, f'no{s}', 'lima', p, [s, -.7, -.1], 14*f, W, 4)
    return L
def peitoral(M, P):
    R = P.R; r = R.r; ch = {'Chest': 1.}; T3 = no_tronco(P); o = Ombro(M); k = o.k; L = camisa(M, P, 'camisa', None, 0., 3, 'manga', 9.); par(L, antebraco(M, .24)); par(L, barra_braco(M, P, 'punho_m', 'vinho', .20, .42, 8.)); L += [p for p in gola(M, P, 6, 20, 14) if p.nome != 'beira_gola']
    L.append(rolo(M, P, 'lenco_a', 'roxo', -10, 1.62, 13, 15, ch, 3, 12)); L.append(rolo(M, P, 'lenco_b', 'roxo', 4, 1.38, 11, 14, ch, 3, 7)); L += petala(P, 'lenco_c', [T3(-30, 292, 20), T3(-14, 306, 22), T3(4, 316, 20), T3(20, 318, 17)], 30*r, FR, ch, liso(P, 'roxo'), (.7, 1., .8, .05), .3, 6, 5)
    # gola em V dourada com a gema
    for s in (1, -1): L.append(corda_(f'v{s}', 'ouro', [T3(s*x, y, 7) for x, y in ((40, 304), (20, 318), (0, 352))], 4*r, ch, 9))
    L += losango('gema', 'gema', T3(0, 333, 10), FR, UP, 24*r, 27*r, 17*r, ch, .60)
    # ombreiras de besouro
    d = norma(np.array([-.52, -.04, .85])); c = o(6, 0, 2); X = [torno('ombro', 'oliva', c, d, FR, [(-10*k, 45*k), (-2*k, 46*k), (10*k, 42*k), (21*k, 32*k), (28*k, 18*k), (31*k, 1)], o.W, 18, 1.12)]; u = norma(FR-d*(FR@d)); v = np.cross(u, d); X.append(aro('ombro_f', 'ouro', np.array([c-d*10*k+(v*np.sin(x)*1.12+u*np.cos(x))*46*k for x in G(np.arange(20)*18.)]), 6*k, 5*k, d, o.W, 8)); par(L, X)
    # abdome de vespa: cinco gomos encaixados, das costas ate abaixo da cintura
    y = R.f(0, 340, 0, True)[1]; q = lambda x, yy, dd: np.array([x*r, y+dd*r, R.Z(yy)]); CC = linha([q(0, 296, 14), q(0, 350, 46), q(0, 420, 66), q(0, 490, 74), q(0, 566, 66)], 41); at = lambda t: np.array([np.interp(t*40, np.arange(41), CC[:, j]) for j in range(3)]); ta = lambda t: norma(at(min(t+.02, 1))-at(max(t-.02, 0))); WA = {'Chest': .65, 'Spine': .35}; an = np.arange(18)*20.
    def an_(t, rr): e = ta(t); a_ = np.array([1., 0, 0]); b_ = np.cross(e, a_); return [at(t)+(a_*np.sin(G(a))*rr*1.06+b_*np.cos(G(a))*rr*.92)*r for a in an]
    for i, (t0, t1, r0, r1, rf, c) in enumerate(((0, .24, 34, 56, 30, 'creme'), (.18, .46, 50, 68, 46, 'verde'), (.40, .66, 58, 68, 50, 'creme'), (.60, .84, 50, 56, 40, 'vinho'), (.78, 1., 38, 36, 10, 'oliva'))): m = t0+(t1-t0)*.55; L.append(aneis(f'abdome{i}', c, [an_(t0, r0*.6), an_(t0+.01, r0), an_(m, r1), an_(t1-.02, r1*.98 if i < 4 else 20), an_(t1, rf)], WA, 1.4)); i < 4 and L.append(aro(f'abdom_o{i}', 'ouro', np.array(an_(t1-.02, r1*1.0)), 4.4*r, 4*r, ta(t1), WA, 7))
    return L
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); WF = w_frente(M, 60); H = {'Hips': 1.}; L = calcao(M, P, 'perna', [(585, 12), (615, 22), (645, 27), (670, 26), (688, 18), (694, 9)], 3., 2.6); par(L, barra(M, P, 'barra', 'vinho', 686, 716, 9.)); par(L, canela(M, 700, 885, 12)); S = Cone(M, P, [(430, 4, 4), (500, 20, 12), (580, 44, 24), (640, 58, 30)])
    C = np.array([S(449, a, 9*r) for a in np.arange(0, 360, 15)]); L.append(aro('cinto', 'vinho', C, 13*r, 5*r, UP, W, 8)); flor5(P, L, 'no', 'lima', S(450, 0, 22*r), FR, 17*r, H, 6); flor5(P, L, 'not', 'lima', S(450, 180, 20*r), [0, 1, 0], 14*r, H, 6)
    # corda trancada e o ferrao em losango
    y = R.f(0, 340, 0, True)[1]; q = lambda x, yy, dd: np.array([x*r, y+dd*r, R.Z(yy)]); WA = H; C = linha([q(0, 474, 4), q(0, 530, 44), q(2, 580, 70), q(8, 632, 80), q(40, 690, 86), q(96, 726, 86), q(142, 706, 80)], 34); L.append(tranca('corda', 'verde', C, 7*r, WA, 7, 1.6, 6)); L.append(tranca('cord2', 'lima', C+np.array([0, 0, 2.6*r]), 5*r, WA, 7, 1.6, 6)); flor5(P, L, 'corda_n', 'lima', C[-1], [.2, -1, .2], 10*r, WA, 5); d = norma(np.array([.55, 0, .83])); p = C[-1]+d*42*r
    L.append(sinal('ferrao_o', 'roxo', p, FR, d, [(0, 40*r), (17*r, 6*r), (0, -32*r), (-17*r, 6*r)], WA, (-6*r, 3*r, 5*r), .9)); [L.append(sinal(f'ferrao{j}', 'creme', p+FR*j*4.6*r, FR*j, d, [(0, 28*r), (11*r, 5*r), (0, -21*r), (-11*r, 5*r)], WA, (0, 1*r, 1.6*r), .9)) for j in (1, -1)]
    tv = lambda T, g: (bordo(P, 'creme', 'ouro', 5.4)(T, g), P.forma(T, abs(g['topo']-26-abs(g['x'])*-.9)-0.1-5*(1-g['v']*0), 'verde', (g['d'] > 7.4)*1.))
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; q = lambda C: [(vi(a), y) for a, y in C]; pn = lambda nm, E, D, e, pt, nu=8, nv=8: par(L, painel(M, P, S, nm+f, *((q(E), q(D)) if not ft else (q(D), q(E))), e, W, pt, nu, nv, tras='vinho')); z = 180 if ft else 0; w = W if ft else WF
        pn('aba_a', [(14, 464), (22, 510), (36, 560), (58, 600)], [(94, 464), (94, 510), (92, 550), (78, 604)], 4, lambda T, g: (P.mat(T, 'creme', -.24), P.risco(T, g['fim']-11, 'creme', 0, .9))); pn('aba_b', [(12, 460), (26, 480), (46, 500), (68, 516)], [(94, 460), (94, 480), (93, 500), (90, 520)], 10, bordo(P, 'creme', 'ouro', 4.4, lambda T, g: P.forma(T, abs(g['fim']-14)-4, 'verde'), lambda g: g['fim']))
        L += painel(M, P, S, f'aba_c{f}', [(z-7, 462), (z-15, 530), (z-13, 566), (z-.4, 602)], [(z+7, 462), (z+15, 530), (z+13, 566), (z+.4, 602)], 15, w, bordo(P, 'creme', 'ouro', 5.4), 7, 8, tras='vinho')
        c = S(552, z, 21*r); L += losango(f'gema{f}', 'gema', c, S(552, z, 40)-S(552, z, 0), UP, 22*r, 24*r, 15*r, w, .62)
    return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'vinho', None); L.clear(); par(L, l.mao('vinho', 5.*g)); par(L, l.tubo('braco', .58, 6., None, 12, 6.)); par(L, l.aro('punho_c', 'creme', .60, 11*g, 9*g, 7*g)); par(L, l.aro_m('punho', 'ouro', -2, 6*g, 5.6*g, 6.)); d = l.dw; o = norma(l.pt(.9, 0, 9)-l.pt(.9, 180, 9)); c = l.m(1., -2, 8)[0]; X = []; flor5(P, X, 'no', 'lima', c+o*3*g, o, 11*g, l.WL, 5); par(L, X); J = l.J[2]
    # manopla: concha vinho sobre os dedos, beira dourada ondulada e tres garras
    s = np.cross(d, o); q = lambda x, y, z: J+d*y*g+s*x*g+o*z*g; HW = {'RightHand': 1.}; A = [[q(np.sin(G(a))*w, y, np.cos(G(a))*h-2) for a in np.arange(0, 360, 24)] for y, w, h in ((4, 15, 13), (16, 24, 18), (34, 27, 20), (48, 25, 18), (52, 21, 14))]; par(L, aneis('manopla', 'vinho', A, HW, 1.6)); par(L, aro('manop_o', 'ouro', np.array([q(np.sin(G(a))*26, 48+4*np.cos(G(a*3)), np.cos(G(a))*19-2) for a in np.arange(0, 360, 20)]), 4.4*g, 4*g, d, HW, 7))
    for i, x in enumerate((-15, 0, 15)): par(L, garra(f'garra{i}', 'creme', [q(x, 40, 4), q(x*1.2, 62, 7), q(x*1.25, 86, 3), q(x*1.1, 110, -9)], 12*g, s, HW, 9, 9, (.8, 1.05, 1., .72, .36, .04)))
    return L
def botas(M, P):
    dy = lambda a: 30*max(np.cos(G(a)), 0)**3; b, L, y0, yn = bota_(M, P, 756, 'sola', 5., 30, ((0, 13.), (.16, 11.), (.42, 8.), (.62, 11.), (.86, 10.), (1., 7.)), dy, bico=14, gomo_=9.); r = P.R.r; WL = M.w_perna; yb = P.R.Y; q = desvira(solado2(b, 'creme', 37, 7., 14, 0.)); lim = 21*r
    for v in q.V: v[2] = max(v[2], lim)
    q.nome = 'vira'; par(L, q); par(L, b.aro('boca', 'creme', y0, 8*r, 6.4*r, 12.5*r, dy)); par(L, b.aro('fita', 'ouro', yb(806), 5.6*r, 5*r, 11.5*r)); X = []; c = M.perna(yb(806), 0, 17*r); flor5(P, X, 'no', 'lima', c, c-M.perna(yb(806), 180, 0), 13*r, WL, 6); par(L, X); par(L, b.aro('torn', 'ouro', yb(888), 7*r, 6*r, 11*r, lambda a: 6*np.cos(G(a))))
    w0 = M.c.peso_pe(np.array([b.pt(0, b.f+14, b.so-30)]))[0]; par(L, corda_('pe_o', 'ouro', [b.pt(x*r, b.f+p*r, b.so-h*r) for x, p, h in ((-39, 66, 36), (-33, 60, 52), (-14, 54, 62), (14, 54, 62), (33, 60, 52), (39, 66, 36))], 5.4*r, w0, 13, 7)); [par(L, ovo(f'dedo{i}', 'creme', b.pt(x*24*r, b.f+(24+5*abs(x))*r, b.so-43*r), 13.5*r, 23*r, 15*r, w0, 12)) for i, x in enumerate((-1, 0, 1))]; return L
ESCONDE = {}
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
