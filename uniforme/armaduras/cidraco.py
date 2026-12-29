"""Set Cidraco, pela prancha refs/dobracula-e-companhia/06-*: armadura vinho, ouro e pedra clara; elmo de dois chifres, ombreiras de arena com arcos e ameias, casco em cupula nas costas, corda na cintura e grevas de coluna."""
from dobra import *
COR = dict(pano=('2B2433', '1A1522', '4C4258'), elmo=('9A2038', '661024', 'C44A5C'), vinho=('9A2038', '661024', 'C44A5C'), ouro=('F6BE38', 'C08420', 'FFE79A'), pedra=('EADFDB', 'B5A5A5', 'FFFFFF'), branco=('EADFDB', 'B5A5A5', 'FFFFFF'), gola=('EADFDB', 'B5A5A5', 'FFFFFF'), sola=('EADFDB', 'B5A5A5', 'FFFFFF'), noite=('1C1622', '120E18', '2B2433'))
class Pinta(Dobra):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14); x = T.P[:, 0]-s.M.cab.X0; s.risco(T, abs(x)-21, 'vinho', 0, .9, (T.n[:, 2] > -.1)*1.)
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1)
        for o in (fr, 1-fr): s.forma(T, sdf(B, [(40, 320), (62, 330), (56, 392), (44, 432), (30, 420)]), 'pedra', o); [s.tira(T, B, [(30, h+8), (64, h)], .1, 'pedra', o*((B[:, 0] > 34) & (B[:, 1] > 326) & (B[:, 1] < 424)), .8) for h in (350, 374, 398)]
        s.forma(T, sdf(B, [(0, 316), (34, 316), (28, 440), (0, 440)]), 'vinho', 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'pano', -.22)
    def p_bota(s, T): s.mat(T, 'vinho', -.2)
    def p_pe(s, T): s.mat(T, 'pedra', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, .74*L-Y, 'vinho'); s.risco(T, Y-.52*L-abs(X)*.1, 'pedra', 0, 1.); s.forma(T, Y-.33*L-abs(X)*.12, 'ouro'); s.risco(T, Y-.33*L-abs(X)*.12, 'ouro', 0, 1.)
    def p_mao(s, T): s.mat(T, 'pedra', -.2)
    def p_braco(s, T): s.mat(T, 'pedra', -.2)
MATERIAIS = ('elmo:casco chifre:osso face:metal placa:casco arena:casco casco:casco tronco:tronco manga:manga anel:metal gola:metal bacia:tecido perna:calca pano:tecido saia:tecido corda:tecido mao:metal tubo:metal cano:casco pe:metal greva:metal', 'ouro:ouro pedra:metal vinho:casco noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 10, 24, 38, 50, 60, 70, 82, 100, 130, 180], [e-38*k, e-46*k, e-56*k, e-56*k, e-46*k, e-32*k, e-20*k, e-6*k, e+8*k, e+16*k, e+18*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=34, feminino=14, robusto=26)[M.n], 0., 96)
def capacete(M, P):
    q = Topo(M); f = q.f; W = {'Head': 1.}; L = capacho(M, P, _B(M), ('ouro', 5.4))[0]; b = _B(M)[1]; bb = lambda a: (float(b(abs(a)))-q.e)/q.k; s_ = q.sup
    # testeira dourada em bico, com a lamina do meio
    for s in (1, -1): L += piram(f'testa{s}', 'ouro', lambda a, y, z, s=s: s_(a*s, y, z), [(0, bb(0)+4), (12, bb(11)-1), (30, bb(30)), (54, bb(54)), (72, bb(72)-2), (66, bb(66)-13), (44, bb(44)-15), (24, bb(24)-15), (10, bb(10)-20), (0, bb(0)-30)], ELMO+3*f, 5*f, W, (26, bb(26)-8), 2, None, fundo=3., fr=np.array([s*.5, -1, .3]))
    L.append(quilha('crista', 'vinho', [q(0, -70, -58), q(0, -98, -40), q(0, -106, -6), q(0, -98, 36), q(0, -68, 60)], 22*f, 20*f, W, (1, 0, 0), (.5, 1., 1., 1., .5), 13)); L.append(cano('crista_o', 'ouro', linha([q(0, -92, -60), q(0, -109, -40), q(0, -116, -6), q(0, -106, 40), q(0, -72, 68)], 13), 5*f, 4*f, [1, 0, 0], 7, W))
    for s in (1, -1): L.append(chifre(f'chifre{s}', 'pedra', [q(38*s, -68, 4), q(66*s, -78, 0), q(88*s, -98, -4), q(92*s, -130, -4), q(80*s, -160, 4), q(76*s, -190, 18), q(86*s, -212, 34)], 19*f, W, (.92, 1.05, 1., .84, .60, .34, .03), 18, 11, 1.5)); c = q(42*s, -69, 3); L.append(no_(f'chifre_b{s}', 'ouro', c, q(66*s, -78, 0)-q(38*s, -68, 4), 18*f, 5*f, W, 12))
    rosto_(M, L, q, 'pedra', [(60, -26), (76, -30), (92, -12), (92, 18), (82, 44), (62, 62), (54, 48), (64, 22), (60, 0)], 8.); return L
def arcos(P, c, e, u, z0, z1, n, larg, cor='vinho'):
    """parede com janelas em arco: c = centro, e = eixo, u = frente"""
    e = norma(e); u = norma(np.asarray(u, float)-e*(np.asarray(u, float)@e)); v = np.cross(e, u)
    def f(T, g):
        P.mat(T, cor, -.24); w = T.P-c; z = w@e; a = np.degrees(np.arctan2(w@v, w@u)); R_ = np.hypot(w@v, w@u); p = 360/n; x = (np.mod(a+p/2, p)-p/2)*np.pi/180*R_; zc = z1-larg; d = np.where(z > zc, np.hypot(x, z-zc)-larg, np.maximum(abs(x)-larg, z0-z)); P.forma(T, d-2.6, 'vinho'); T.tinta(COR[cor][2], abs(d-2.4)-1.1); T.tinta(TINTA, d); T.tinta(COR['noite'][0], d+1.)
    return f
def peitoral(M, P):
    L = tronco_(M, P, (15, 24, 15.), False); R = P.R; r = R.r; ch = {'Chest': 1.}; o = Ombro(M); k = o.k; T3 = no_tronco(P); WT = M.w_tronco
    for i, (w, y0, y1, e) in enumerate(((28, 384, 440, 0.), (34, 350, 406, 3.), (42, 314, 372, 6.), (50, 288, 338, 9.))): L += [kite(P, f'esf{i}', 'noite', w+2.2, y0, y1+4, e-1.6, WT, alto=3.2, vinco=16), kite(P, f'placa{i}', 'vinho', w, y0, y1, e, WT, alto=3.4, vinco=16)]
    L.append(corda_('gola_o', 'ouro', [T3(x, y, 16) for x, y in ((-62, 290), (-46, 296), (-20, 306), (0, 322), (20, 306), (46, 296), (62, 290))], 5.6*r, ch, 15, 7)); C = np.array([M.tronco(R.Y(424+(20*np.exp(-(min(a, 360-a)/15)**2))), a, 6*r) for a in np.arange(0, 360, 12)]); L.append(aro('cintura', 'ouro', C, 7.5*r, 5*r, UP, WT, 8))
    # ombreira em arena: parede de arcos entre dois aros, cupula e pilares em cima
    e = norma(np.array([-.24, .02, .97])); c = o(26, 0, 0); u = norma(FR-e*(FR@e)); v = np.cross(u, e); X = []; q = lambda a, rr, z: c+(u*np.cos(G(a))+v*np.sin(G(a))*1.10)*rr*k+e*z*k
    ponto(P, 'arena', lambda T, g: None); an = np.arange(24)*15.; A = np.array([[q(a, rr, z) for a in an] for z, rr in ((-34, 54), (-34, 64), (26, 59), (28, 53), (37, 42), (44, 25), (47, 2))]); pa = aneis('arena', 'arena', A, o.W, 1.7, False, True)
    cE, eE, uE = c*[-1, 1, 1], e*[-1, 1, 1], u*[-1, 1, 1]; f1, f2 = [arcos(P, a_, b_, c_, -18*k, 19*k, 13, 8.6*k) for a_, b_, c_ in ((c, e, u), (cE, eE, uE))]
    def ar(T, g): (f1 if T.P[:, 0].mean() < 0 else f2)(T, g); z = (T.P-(c if T.P[:, 0].mean() < 0 else cE))@(e if T.P[:, 0].mean() < 0 else eE); T.tinta(COR['vinho'][0], 27*k-z)
    ponto(P, 'arena', ar); X.append(pa); ring = lambda nm, rr, z, ra, rb: X.append(aro(nm, 'ouro', np.array([q(a, rr, z) for a in an]), ra*k, rb*k, e, o.W, 8)); ring('arena_a', 63, -33, 6.4, 9.); ring('arena_b', 59, 27, 5.4, 6.8); X.append(aneis('arena_v', 'noite', [[q(a, rr, z) for a in an] for z, rr in ((-33, 54), (-14, 38), (-10, 4))], o.W, .6, False, True, c-e*60*k))
    for i, a in enumerate((-60, -20, 20, 60, 100, 140, 180)): p = q(-a, 56, 30); X += [torno(f'pilar{i}', 'ouro', p, e, FR, [(-2*k, 5.4*k), (15*k, 5.*k), (16*k, 7.4*k), (21*k, 7.4*k), (26*k, 4.6*k), (27*k, .6)], o.W, 9)]
    par(L, X); par(L, tubo_b(M, P, 'anel_b', 'pedra', [(.40, 1), (.41, 6), (.56, 6), (.57, 1)])); par(L, aro('anel_o', 'ouro', np.array([M.braco(.40, a, 6*r) for a in np.arange(16)*22.5]), 4*r, 3.6*r, norma(M.braco(.6, 0)-M.braco(.3, 0)), M.w_braco, 7))
    # casco das costas: cupula de tres andares com arcada e cordas
    y = R.f(0, 340, 0, True)[1]; cz = R.Z(330); f3 = lambda x, z, d: np.array([x*r, y+d*r, cz+z*r]); th = np.linspace(-90, 90, 17)
    def dom(t, h): return [f3(np.sin(G(a))*h[0], h[1], np.cos(G(a))*h[2]-8) for a in th]
    H = [(22, 76, 16), (58, 64, 48), (80, 40, 70), (92, 10, 82), (92, -30, 82), (82, -38, 70), (44, -58, 24)]; A = np.array([dom(0, h) for h in H]); V, F, U = anel(A, fecha=False, fora=None); m = f3(0, 0, -30); F, U = orienta(V, F, U, lambda K: K-m)
    def cs(T, g):
        P.mat(T, 'vinho', -.24); x, z = T.P[:, 0]/r, (T.P[:, 2]-cz)/r; a = np.degrees(np.arctan2(x, (T.P[:, 1]-y)/r+8)); w = 24; xx = (np.mod(a+w/2, w)-w/2)*.95; [T.tinta(COR[cor][j], dd-kk) for zc in (-8,) for dd in [np.where(z > zc, np.hypot(xx, z-zc)-9, np.maximum(abs(xx)-9, zc-18-z))] for cor, j, kk in (('vinho', 2, 3.6), ('noite', 0, 0))]
    ponto(P, 'casco', cs); L.append(cola(Peca('casco', 'casco', 'uniforme', V, F, U, 1.6), ch))
    for i, h in enumerate(((62, 60, 53), (92, 11, 82), (92, -32, 82))): L.append(cano(f'casco_o{i}', 'ouro', np.array(dom(0, (h[0]+1.5, h[1], h[2]+1.5))), 5*r, 5*r, UP, 7, ch, 1.5))
    L.append(cano('casco_t', 'ouro', np.array(dom(0, (23, 76, 18))), 4*r, 4*r, UP, 7, ch)); flor5(P, L, 'corda_f', 'ouro', f3(0, 52, 60), [0, 1, .5], 24*r, ch, 5)
    for s in (1, -1): C = linha([f3(6*s, 42, 68), f3(18*s, 16, 80), f3(32*s, -16, 82), f3(34*s, -44, 80), f3(38*s, -92, 74)], 22); L.append(tranca(f'corda{s}', 'ouro', C, 8*r, ch, 7, 1.5, 6)); L += borla(f'corda_b{s}', 'ouro', C[-1]+UP*3, 7.5*r, 24*r, ch)
    return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna'); WF = w_frente(M, 60); H = {'Hips': 1.}; S = Cone(M, P, [(430, 4, 4), (500, 18, 12), (560, 34, 22), (680, 58, 34)])
    par(L, [barra(M, P, f'anel_c{i}', 'pedra', y0, y1, e) for i, (y0, y1, e) in enumerate(((520, 566, 5.), (570, 612, 5.4), (616, 652, 5.)))])
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; q = lambda C: [(vi(a), y) for a, y in C]; pn = lambda nm, E, D, e, pt, nu=7, nv=8: par(L, painel(M, P, S, nm+f, *((q(E), q(D)) if not ft else (q(D), q(E))), e, W, pt, nu, nv, tras='noite')); z = 180 if ft else 0; w = W if ft else WF
        L += painel(M, P, S, f'pano{f}', [(z-11, 466), (z-15, 540), (z-16, 590), (z-.4, 628)], [(z+11, 466), (z+15, 540), (z+16, 590), (z+.4, 628)], 12, w, bordo(P, 'vinho', 'ouro', 6.4), 8, 9)
        pn('saia_a', [(14, 460), (30, 486), (52, 512), (76, 534)], [(93, 462), (93, 490), (93, 520), (93, 540)], 9, bordo(P, 'vinho', 'ouro', 5.4, None, lambda g: np.minimum(g['fim'], g['u']*2*g['h']))); pn('saia_b', [(52, 520), (56, 580), (50, 640), (62, 684)], [(80, 520), (80, 580), (78, 620), (63, 686)], 3, bordo(P, 'vinho', 'ouro', 5.)); pn('saia_c', [(72, 520), (76, 580), (80, 640), (90, 692)], [(94, 520), (95, 580), (94, 640), (91, 692)], 0, bordo(P, 'vinho', 'ouro', 5.)); ft and pn('saia_d', [(20, 520), (24, 580), (22, 620), (32, 664)], [(58, 520), (58, 580), (54, 620), (33, 664)], -4, liso(P, 'vinho'))
    C = np.array([S(454, a, 15*r) for a in np.linspace(0, 360, 61)]); L.append(tranca('corda', 'ouro', C, 8*r, W, 18, 1.5, 6))
    for z, s in ((0, -1), (180, 1)): flor5(P, L, f'no{z}', 'ouro', S(456, z, 24*r), [0, s, .05], 19*r, H, 5)
    for s in (1, -1):
        for f, aa in (('f', 62), ('t', 118)): p = S(524, aa*s, 17*r); n = norma((p-S(524, aa*s, 0))*[1, 1, 0]); flor5(P, L, f'nol{f}{s}', 'ouro', p, n, 13*r, W, 5)
    joelho_(M, P, L, 'joelho', 'pedra', [(-86, 14), (-54, -14), (-24, -26), (0, -56), (24, -26), (54, -14), (86, 14), (70, 34), (0, 30), (-70, 34)], 8., 8., (0, -8), None); par(L, perna_ate(M, P, 'pano', 812, 880)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'mao', 'braco', .22, 6., 5.); par(L, l.aro_m('punho', 'pedra', -4, 12*g, 7.5*g, 4.6)); par(L, l.aro('boca', 'ouro', .16, 6*g, 5*g, 6.)); placa_b(P, l, L, 'placa_v', 'vinho', [(-80, .16), (-46, .02), (0, -.34), (46, .02), (80, .16), (66, .52), (0, .74), (-66, .52)], 9., 8., (0, .18), 'ouro', 4., g); placa_b(P, l, L, 'placa_o', 'ouro', [(-26, .10), (0, -.08), (26, .10), (0, .58)], 16., 5., None, None, 2., g); X = []
    for fd in ('Index', 'Middle', 'Ring', 'Little'): J = M.p(f'Right{fd}Proximal'); K = M.p(f'Right{fd}Intermediate'); d = norma(K-J); up = norma(np.cross(np.cross(d, l.pt(.9, 0, 9)-l.pt(.9, 180, 9)), d)); up = up*(1 if up@(l.pt(.9, 0, 9)-l.pt(.9, 180, 9)) > 0 else -1); X.append(ovo('nodo_'+fd, 'ouro', J*.35+K*.65+up*6*g, 6.4*g, 6.4*g, 6*g, {f'Right{fd}Proximal': 1.}, 8))
    par(L, X); return L
def botas(M, P):
    dy = lambda a: -16*max(np.cos(G(a)), 0)**4; b, L, y0, yn = bota_(M, P, 750, 'sola', 3.4, 22, ((0, 9.), (.4, 7.5), (.75, 6.), (1., 6.)), dy, bico=10); r = P.R.r; WL = M.w_perna; yb = P.R.Y; par(L, b.aro('boca', 'ouro', y0, 9*r, 7.5*r, 11.*r, dy)); par(L, b.aro('meio', 'ouro', yb(842), 7*r, 6*r, 10*r, dy))
    # nicho de arco entre duas colunas
    arc = [(-30, 838), (-30, 784), (-20, 764), (0, 752), (20, 764), (30, 784), (30, 838)]; placa_p(M, P, L, 'greva_a', 'pedra', [(-52, 838), (-52, 752), (0, 738), (52, 752), (52, 838)], 9., 0.6, None, None); placa_p(M, P, L, 'greva_n', 'noite', [(x*.92, y) for x, y in arc], 11., .5, None, None); placa_p(M, P, L, 'greva_v', 'vinho', [(x*.62, y+4 if y < 800 else y) for x, y in arc], 12., .5, None, None)
    for i, a in enumerate((-60, 60)): par(L, [cano(f'coluna{i}', 'ouro', np.array([M.perna(yb(y), a, 13*r) for y in (756, 780, 810, 836)]), 6*r, 6*r, FR, 8, WL, 1.6)]+[no_(f'colun{j}{i}', 'ouro', M.perna(yb(y), a, 13*r), UP, 6.6*r, 3*r, WL, 9) for j, y in enumerate((764, 830))])
    placa_p(M, P, L, 'greva_p', 'pedra', [(-72, 890), (-44, 866), (0, 834), (44, 866), (72, 890), (60, 908), (0, 874), (-60, 908)], 12., 3., (0, 858), None); par(L, b.aro('torn', 'pedra', yn-1*r, 11*r, 6*r, 7*r, lambda a: 10*max(np.cos(G(a)), 0)**2)); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
