"""Set Aurorastro, pela prancha refs/outras-areas/06-*: tiara em V, manto de petalas lilas, estrela no peito, crescente que passa por cima da cabeca, saia de petalas com fitas de estrela e botas cruzadas."""
from gala import *
COR = dict(pano=('43306A', '2C1F49', '6D569A'), elmo=('FAF1EE', 'CDBFCB', 'FFFFFF'), branco=('FAF1EE', 'CDBFCB', 'FFFFFF'), lilas=('B98BE4', '8D62BE', 'DDBDF8'), claro=('EBDCF6', 'C4AEDC', 'FFFFFF'), jade=('19B2A4', '0E7F7C', '6FE5D6'), agua=('5FE0D0', '2FB4AA', 'B6F7EE'), sola=('19B2A4', '0E7F7C', '6FE5D6'), gola=('43306A', '2C1F49', '6D569A'), ouro=('FAF1EE', 'CDBFCB', 'FFFFFF'), noite=('2A1D47', '1C1332', '43306A'))
class Pinta(Gala):
    def __init__(s, M): super().__init__(M, COR)
    def p_ouro(s, T): s.mat(T, 'branco', -.16)
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.forma(T, sdf(B, [(0, 290), (62, 300), (66, 346), (44, 380), (34, 420), (0, 470)]), 'branco', fr); s.tira(T, B, [(30, 352), (22, 392), (30, 430)], 1.1, 'claro', fr, 0); s.forma(T, sdf(B, [(0, 280), (56, 290), (62, 350), (50, 440), (0, 460)]), 'branco', 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22); k, a = s.no_braco(T); s.listra(T, np.stack([a*.4, k*100], 1), [(-6, 34), (2, 80), (10, 120)], 8, 'branco', None, (.5, 1., .6), .9)
    def p_perna(s, T): s.mat(T, 'pano', -.22); a, y = s.na_perna(T); A = np.stack([a*.6, y], 1); s.tira(T, A, [(-20, 560), (-14, 700), (14, 800), (18, 900)], 2.4, 'branco')
    def p_bota(s, T): s.mat(T, 'pano', -.2); a, y = s.na_perna(T); s.forma(T, 880-y+abs(a)*.12, 'lilas')
    def p_pe(s, T): s.mat(T, 'branco', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, .62*L-Y-abs(X)*.4, 'pano'); s.forma(T, np.maximum(abs(abs(X)-15+(Y-.3*L)*.12)-4, .16*L-Y), 'lilas', (T.n[:, 2] > -.1)*1.)
    def p_braco(s, T): s.mat(T, 'branco', -.2); k, a = s.no_braco(T); s.forma(T, sdf(np.stack([a*.42, k*100], 1), [(-4, 122), (14, 134), (6, 176), (-8, 160)]), 'jade')
MATERIAIS = ('tiara:osso lua:laca haste:osso tronco:tronco manga:manga gola:couro bacia:tecido perna:calca petala:tecido saia:tecido fita:tecido mao:couro cano:couro pe:laca bola:laca', 'branco:laca jade:laca ouro:laca noite:nada sola:liso')
def cabelo(M, m):
    """a franja passa por tras da tiara: o que estufa na altura dela recua um pouco"""
    q = Topo(M); V, W = m['V'].copy(), list(m['W']); tp = np.array([m['tipos'][i] for i in m['TP']]); k = np.unique(m['T'][np.isin(tp, CABELO)]); c = centro(M); d = V[k]-c; y = (V[k][:, 2]-q(0, -44)[2])/(17*q.k); f = np.exp(-y**2)*(d[:, 1] < 0); R = np.linalg.norm(d[:, :2], axis=1); L = q.R+13; r = np.where(R > L, 1-f*(1-L/np.maximum(R, 1e-6)), 1.); V[k, :2] = c[:2]+d[:, :2]*r[:, None]; return V, W
def capacete(M, P):
    q = Topo(M); W = {'Head': 1.}; L = []; p = [q.sup(0, -24, 13), q.sup(14, -36, 13), q.sup(32, -47, 14), q.sup(54, -50, 15), q(70, -58, -14), q(86, -78, -8), q(88, -104, -2)]; e = lambda C: [np.asarray(x)*[-1, 1, 1]+[2*M.cab.X0, 0, 0] for x in C]
    for s in (1, -1): C = linha(p if s > 0 else e(p), 16); t = np.linspace(0, 1, 16); k = 8.6*q.f*np.interp(t, [0, .12, .45, .7, .88, 1], [.75, .9, 1., .95, .6, .04]); L.append(cano(f'tiara{s}', 'branco', C, k, k*.62, UP, 8, W, 2.2))
    L.append(cristal('tiara_p', 'branco', q.sup(0, -26, 14), UP, [1, 0, 0], 13*q.f, -15*q.f, 8*q.f, 6*q.f, W)); return L
def estrela(P, c, r):
    """brilho de quatro pontas, no plano da frente"""
    return lambda T: abs(T.P[:, 0]-c[0])**.5+abs(T.P[:, 2]-c[2])**.5-r**.5
def selo(P, L, nome, c, fr, up, hu, w, W, r=1.):
    """losango branco com o miolo verde-azulado e a estrela"""
    L.append(losan(P, nome, c, fr, up, hu, w, W, 'branco', None, (-7*r, 1.5*r, 4*r), .84)); q, f, _, _ = plano(c, fr, up); L.append(sinal(nome+'_m', nome+'_m', c+f*4*r, f, up, [(0, hu*.72), (w*.36, hu*.35), (w*.72, 0), (w*.36, -hu*.35), (0, -hu*.72), (-w*.36, -hu*.35), (-w*.72, 0), (-w*.36, hu*.35)], W, (-1, .8*r, 1.4*r), .92, 2.4)); e = estrela(P, np.asarray(c, float), w*.62); ponto(P, nome+'_m', lambda T, g: (P.mat(T, 'jade', -.3), T.tinta('FFFFFF', e(T)*2.2)))
def fita_estrela(P, vc=.86, k=1.):
    def f(T, g): P.mat(T, 'jade', -.24); d = g['d']-4.6*k; T.tinta(TINTA, d-.9); T.tinta(COR['branco'][0], d); T.tinta('FFFFFF', (abs(g['x'])**.5+(abs(g['topo']-g['L']*vc)*.72)**.5-(13*k)**.5)*2)
    return f
def peitoral(M, P):
    L = tronco_(M, P, (9, 30, 15.)); R = P.R; r = R.r; ch = {'Chest': 1.}; wo = w_ombro(M); WT = M.w_tronco; k = r**.6
    cl, li, br = liso(P, 'claro'), liso(P, 'lilas'), liso(P, 'branco'); sj = capa_base(M, P, lambda a: 352, lambda a: .8, 9.)
    for i, (a, v, w) in enumerate(((40, 1.24, 62), (78, 1.5, 62), (112, 1.45, 60), (146, 1.35, 60))): par(L, pena_ombro(P, sj, f'petala_a{i}', -a, .16, v, w, 7, 24, wo, br, sobe=6))
    for i, (a, v) in enumerate(((56, 1.14), (90, 1.34), (124, 1.28), (154, 1.2))): par(L, pena_ombro(P, sj, f'petala_b{i}', -a, .06, v, 58, 14, 46, wo, li, sobe=44))
    for i, (a, h, u) in enumerate(((40, 26, 36), (74, 40, 54), (110, 44, 52), (148, 40, 42))): b0 = sj(-a, .02, 6); d = np.array([-np.sin(G(a)), -np.cos(G(a)), 0]); par(L, petala(P, f'petala_g{i}', [b0-UP*8*r, b0+d*u*.35*r+UP*h*.5*r, b0+d*u*.75*r+UP*h*.95*r, b0+d*u*1.35*r+UP*h*1.1*r], 54*r, UP*.7-d*.6, wo, cl if i % 2 == 0 else li, (.8, 1., .95, .6, .04), .22, 6, 5))
    L += [kite(P, 'esf', 'noite', 27, 330, 476, 1., WT, alto=3, vinco=4), kite(P, 'placa', 'branco', 24, 330, 472, 3., WT, alto=5, vinco=4)]; selo(P, L, 'selo', R.f(0, 326, 19), FR, UP, 44*r, 27*r, ch, r)
    # costas: selo, duas fitas com estrela e a haste do crescente
    cb = R.f(0, 316, 24, True); selo(P, L, 'selo_t', cb, [0, 1, 0], UP, 40*r, 27*r, ch, r); yb = cb[1]; WC = w_capa(M, 410, 480)
    for s in (1, -1): C = [np.array([s*x*r, yb+d*r, R.Z(y)]) for x, y, d in ((10, 338, 2), (24, 440, 22), (46, 580, 62), (66, 760, 92))]; L += petala(P, f'fita{s}', C, 37*r, [0, 1, 0], WC, fita_estrela(P, .87, r), (.5, .62, .74, .9, 1., .03), .04, 11, 5)
    q = lambda x, y, d=0: np.array([x*k, yb+d*k, M.zy(M.D['olho']['c'][1])-(y-197)*k]); C = linha([cb+np.array([10*r, 2, 0]), q(120, 292, 20), q(200, 246, 30), q(226, 180, 34), q(212, 112, 34), q(184, 78, 34)], 18); L.append(cano('haste', 'branco', C, 7*k, 7*k, [0, 1, 0], 8, ch)); b = q(227, 178, 34); L.append(bola('bola_h', 'branco', b, 15*k, ch, 12))
    def lua(nome, O, I, d, n, pinta, cheio_=12):
        O, I = linha([q(*p) for p in O], n), linha([q(*p) for p in I], n); G_ = [[o*(1-u)+i*u+np.array([0, -cheio_*k*np.sin(np.pi*u), 0]) for u in np.linspace(0, 1, 6)] for o, i in zip(O, I)]; L.extend(lamina(P, nome, G_, [0, -1, 0], ch, pinta, dens=1.5)); return O, I
    def pl(T, g):
        P.mat(T, 'agua', -9.); u, v = g['u'], g['v']; T.tinta(COR['jade'][0], (.60-u)*2*g['h']); T.tinta(COR['branco'][0], (abs(u-.60)-.035)*2*g['h']); d = np.maximum((u-.10)*2*g['h'], -9); T.tinta(COR['branco'][0], (abs(u-.02)-.02)*2*g['h']); s_ = v-.20-.12*(1-u); T.tinta(TINTA, s_*g['L']-1.); T.tinta(COR['lilas'][0], s_*g['L'])
    O, I = lua('lua', [(196, 84, 34), (150, 22, 34), (70, -14, 32), (-20, -4, 28), (-96, 58, 24), (-152, 176, 20)], [(166, 216, 36), (134, 130, 36), (84, 84, 34), (10, 62, 30), (-70, 84, 26), (-152, 176, 20)], 0, 19, pl); L.append(cano('lua_b', 'lilas', O[:8], 4*k, 4*k, [0, 1, 0], 6, ch)); L.append(cano('lua_c', 'agua', O[7:], np.linspace(3.6, .8, 12)*k, np.linspace(3.6, .8, 12)*k, [0, 1, 0], 6, ch))
    lua('lua_p', [(228, 194, 34), (262, 244, 32), (250, 322, 28), (166, 384, 24)], [(228, 194, 34), (232, 250, 32), (204, 306, 28), (166, 316, 26)], 0, 11, lambda T, g: (P.mat(T, 'agua', -9.), T.tinta(COR['jade'][0], (.62-g['u'])*2*g['h'])), 8); return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna'); WF = w_frente(M, 60); S = Cone(M, P, [(430, 4, 4), (500, 22, 12), (600, 56, 24), (700, 84, 34), (800, 100, 42), (900, 108, 46)]); cl, br = liso(P, 'claro'), liso(P, 'branco'); lb = bordo(P, 'lilas', 'claro', 5.); b2 = bordo(P, 'claro', 'lilas', 9.)
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; g4 = lambda nome, a0, a1, a2, y0, y1, e0, e1, pt, nv=9, tr='claro': par(L, gomo(M, P, S, nome+f, *([vi(a1), vi(a0)] if ft else [a0, a1]), vi(a2), y0, y1, e0, e1, W, pt, 7, nv, tr, .45))
        g4('petala_a', 40, 92, 88, 520, 884, 0, 2, lb if not ft else b2, 10); g4('petala_b', 22, 70, 60, 520, 834, -2, 0, cl, 9); g4('petala_c', 26, 92, 89, 476, 738, 6, 9, lb, 9); g4('petala_d', 50, 92, 90, 450, 620, 12, 15, liso(P, 'lilas'), 7)
        g4('petala_e', 4, 40, 22, 470, 690, 4, 5, br if not ft else b2, 8, 'branco')
        z = 180 if ft else 0; w = W if ft else WF; L += gomo(M, P, S, f'petala_f{f}', z-30, z+30, z, 446, 760 if ft else 548, 9, 9, w, b2 if ft else br, 8, 8 if ft else 6, 'claro', .6); par(L, painel(M, P, S, f'saia{f}', [(vi(a), y) for a, y in ((6, 440), (30, 470), (62, 500))], [(vi(a), y) for a, y in ((92, 440), (92, 490), (92, 520))], 14, W, liso(P, 'lilas'), 7, 5))
    for s in (1, -1): L += painel(M, P, S, f'fita{s}', *(lambda e, d: (e, d) if s > 0 else (d, e))([(s*14, 450), (s*17, 560), (s*23, 690), (s*30.6, 752)], [(s*30, 450), (s*33, 560), (s*40, 690), (s*31.4, 752)]), lambda v: 18+6*v, W, fita_estrela(P, .82, r), 6, 10, tras='jade')
    C = np.array([S(443+8*np.cos(G(a))**2, a, 17*r) for a in np.arange(0, 360, 18)]); L.append(aro('cinta', 'branco', C, 7*r, 5.5*r, UP, W, 8)); par(L, perna_ate(M, P, 'perna', 812, 905)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'pano', 'braco', .16, 6., 4.6); par(L, l.aro_m('punho', 'branco', -3, 9*g, 6*g, 3.6)); br = liso(P, 'branco')
    for i, (a, p, w) in enumerate(((0, [(.86, 5), (.52, 9), (.16, 13), (-.26, 21)], 36), (70, [(.60, 5), (.40, 7), (.20, 9), (.02, 13)], 30), (-70, [(.60, 5), (.40, 7), (.20, 9), (.02, 13)], 30))): par(L, lamina_braco(P, l, f'aba{i}', a, [(k, e*g) for k, e in p], w*g, l.W, bordo(P, 'jade', 'branco', 7*g) if i == 0 else br, (.06, .8, 1., .7, .04)))
    return L
def botas(M, P):
    dy = lambda a: 14*max(np.cos(G(a)), 0)**3-16*np.sin(G(a))**2; b, L, y0, yn = bota_(M, P, 838, cano_=((0, 8.), (.3, 6.), (1., 4.6)), dy=dy); r = P.R.r; WL = M.w_perna; par(L, b.aro('boca', 'branco', y0, 7*r, 5*r, 8*r, dy)); par(L, b.aro('boc2', 'branco', y0+30*r, 6.4*r, 4.6*r, 6.4*r, lambda a: 20*max(np.cos(G(a)), 0)**3-10*np.sin(G(a))**2)); X = []; p = M.perna(P.R.Y(884), 352, 9*r); selo(P, X, 'selo', p, [-.12, -1, .12], UP, 40*r, 18*r, WL([p])[0], r); par(L, X); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
