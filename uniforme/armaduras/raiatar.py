"""Set Raiatar, pela prancha refs/outras-areas/05-*: capuz de gato com flor e fitas de losangos, manto de plumas brancas e rosas, laco com guizo, saia de petalas, luvas e botas de pata com garras douradas."""
from gala import *
COR = dict(pano=('6E2239', '4A1527', '99405A'), elmo=('FFF3EA', 'DFC6BC', 'FFFFFF'), branco=('FFF3EA', 'DFC6BC', 'FFFFFF'), rosa=('F47C9A', 'CF5476', 'FFB2C4'), gola=('6E2239', '4A1527', '99405A'), ouro=('F2C63A', 'C48A22', 'FFEB96'), vinho=('A01F42', '6F132C', 'CB4C6C'), sola=('5E1C31', '3F1220', '8A3850'), noite=('3C1220', '2A0C16', '6E2239'))
class Pinta(Gala):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'branco', -.14)
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.forma(T, sdf(B, [(0, 300), (32, 316), (40, 360), (62, 402), (62, 470), (0, 470)]), 'branco', fr); s.risco(T, abs(A[:, 0]), 'branco', 0, .8, fr); s.tira(T, B, [(14, 262), (12, 284), (0, 306)], 3., 'ouro', fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22); k, a = s.no_braco(T); s.risco(T, (a-40-22*np.sign(np.sin(k*7))*.6)*.4, 'ouro', 2.2, .9)
    def p_perna(s, T): s.mat(T, 'pano', -.22); a, y = s.na_perna(T); s.risco(T, (a+4)*.6, 'ouro', 2., .9, (y > 758)*1.)
    def p_bota(s, T): s.mat(T, 'pano', -.2)
    def p_solado(s, T): s.mat(T, 'sola', -.3); T.tinta(TINTA, 17.5-T.P[:, 2]); T.tinta(COR['ouro'][0], 18.5-T.P[:, 2])
    def p_pata(s, T):
        """manga de pata: raio rosa em ziguezague e um anel rosa"""
        s.mat(T, 'branco', -.2); k, a = s.no_braco(T); x = np.where(a < -90, a+360, a)-20; A = np.stack([x*.75, k*100], 1); s.forma(T, sdf(A, [(-46, 206), (6, 172), (0, 190), (48, 172), (-4, 212), (4, 192)]), 'rosa'); s.risco(T, (k-2.2)*100, 'rosa', 4., .8)
MATERIAIS = ('elmo:tecido flor:nada orelha:pelo orelha_d:tecido tufo:laca fita:tecido tronco:tronco manga:manga gola:couro bacia:tecido perna:calca pluma:laca cacho:laca painel:laca laco:tecido borla:tecido no:tecido mao:couro cano:couro pata:laca pe:laca', 'ouro:ouro branco:laca rosa:tecido vinho:tecido noite:nada sola:liso solado:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 7, 16, 30, 44, 56, 66, 78, 92, 115, 180], [e-54*k, e-58*k, e-64*k, e-66*k, e-62*k, e-55*k, e-46*k, e-36*k, e-26*k, e-10*k, e-2])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=34, feminino=14, robusto=26)[M.n])
def flor_(P, L, nome, c, fr, up, r, W, tipo='rosa', n=5):
    """flor de cinco petalas recortadas, em relevo baixo"""
    q, f, _, _ = plano(c, fr, up)
    for i in range(n): a = G(360/n*i); d = lambda x, y: (np.sin(a)*y+np.cos(a)*x, np.cos(a)*y-np.sin(a)*x); L.append(sinal(f'{nome}{i}', tipo, c, f, up, [d(x*r, y*r) for x, y in ((0, .26), (.20, .52), (.27, .82), (.12, 1.), (0, .90), (-.12, 1.), (-.27, .82), (-.20, .52))], W, (-2, 1, 1.6), .9, 2.4))
def capacete(M, P):
    q = Topo(M); W = {'Head': 1.}; L = capacho(M, P, _B(M), ('branco', 5.4))[0]; pr = liso(P, 'branco'); flor_(P, L, 'flor', q(0, -98, -60), [0, -.96, .28], UP, 22*q.f, W)
    for i, (C, w) in enumerate((([(0, -92, -26), (0, -112, -24), (0, -128, -16), (0, -152, -4)], 44), ([(20, -92, -18), (24, -108, -14), (28, -120, -6), (36, -136, 6)], 32), ([(-20, -92, -18), (-24, -108, -14), (-28, -120, -6), (-36, -136, 6)], 32))): L += petala(P, f'tufo{i}', [q(*p) for p in C], w*q.f, [0, -1, .4], W, pr, (.9, 1., .8, .5, .04), .2, 6, 5)
    for i, (C, w) in enumerate((([(48, -50, 8), (62, -52, 22), (76, -60, 36), (86, -76, 46)], 30), ([(50, -30, 12), (66, -28, 28), (84, -28, 42), (102, -34, 54)], 32), ([(48, -12, 18), (60, -4, 34), (74, 2, 48), (90, 4, 58)], 28))): dois(M, L, petala(P, f'tufl{i}', [q(*p) for p in C], w*q.f, [.4, -1, .3], W, pr, (.8, 1., .9, .56, .04), .24, 6, 5))
    X = []; a, b = q(-40, -80, 4), q(-68, -166, 10); orelha_lobo(P, X, a-[M.cab.X0, 0, 0], b-[M.cab.X0, 0, 0], 26*q.f, 12*q.f, 'branco', 'rosa', W); [setattr(p, 'V', p.V+[M.cab.X0, 0, 0]) for p in X]; L += X
    t = q(68, -166, 10); dois(M, L, bola('conta_o', 'ouro', t+UP*3, 9*q.f, W, 10)); C = [t+UP*2, q(92, -152, 14), q(120, -106, 18), q(134, -34, 20)]; dois(M, L, petala(P, 'fita', C, 19*q.f, [0, -1, .1], W, liso(P, 'rosa'), (.3, 1., 1., .7, .2), .05, 8, 4))
    for s in (1, -1): pingente(P, L, f'ping{s}', q(134*s, -28, 20), W, q.f)
    return L
def _manto(M, P, L, W, r):
    pr, rs = liso(P, 'branco'), liso(P, 'rosa'); sj = capa_base(M, P, lambda a: 356, lambda a: .8, 9.)
    for i, (a, v) in enumerate(((40, 1.3), (70, 1.72), (100, 1.7), (130, 1.65))): par(L, pena_ombro(P, sj, f'pluma_r{i}', -a, .5, v, 54, 3, 14, W, rs, sobe=0))
    for i, (a, v) in enumerate(((26, 1.18), (52, 1.42), (80, 1.6), (108, 1.58), (138, 1.62), (166, 1.9))): par(L, pena_ombro(P, sj, f'pluma_a{i}', -a, .24, v, 56, 7, 28, W, pr, sobe=8))
    for i, (a, v) in enumerate(((38, .98), (66, 1.2), (96, 1.28), (126, 1.24), (154, 1.34))): par(L, pena_ombro(P, sj, f'pluma_b{i}', -a, .06, v, 58, 14, 42, W, pr, sobe=28))
    for i, (a, h, u) in enumerate(((42, 24, 42), (72, 32, 56), (106, 36, 54), (142, 32, 44))): b0 = sj(-a, .02, 6); d = np.array([-np.sin(G(a)), -np.cos(G(a)), 0]); par(L, petala(P, f'pluma_g{i}', [b0-UP*8*r, b0+d*u*.35*r+UP*h*.5*r, b0+d*u*.75*r+UP*h*.95*r, b0+d*u*1.25*r+UP*h*1.15*r], 50*r, UP*.7-d*.6, W, pr, (.8, 1., .95, .6, .04), .22, 6, 5))
def peitoral(M, P):
    L = tronco_(M, P, (11, 26, 13.)); R = P.R; r = R.r; ch = {'Chest': 1.}; wo = w_ombro(M); WT = M.w_tronco; _manto(M, P, L, wo, r); pr = liso(P, 'branco'); WC = w_capa(M, 430, 500)
    # cascata das costas
    y = R.f(0, 360, 6, True)[1]
    for i, (x, y0, y1, w, d) in enumerate(((0, 330, 560, 74, 8), (32, 330, 520, 60, 6), (56, 330, 486, 52, 3), (20, 320, 470, 56, 13), (44, 316, 444, 52, 10))):
        C = lambda s: [np.array([s*x*(1+.45*t)*r, y+(d+16*t)*r-abs(x)*.22*r, R.Z(y0+(y1-y0)*t)]) for t in (0, .33, .66, 1.)]; [L.extend(petala(P, f'pluma_c{i}{s}', C(s), w*r, [s*.15, 1, .1], WC, pr, (.7, 1., .95, .62, .04), .16, 7, 5)) for s in ((1, -1) if x else (1,))]
    # cachos compridos na frente, laco com guizo na frente e nas costas
    for s in (1, -1): L.append(chifre(f'cacho{s}', 'branco', [R.f(s*22, 286, 20), R.f(s*44, 296, 27), R.f(s*56, 332, 24), R.f(s*52, 376, 18), R.f(s*42, 416, 13)], 12*r, ch, (.5, 1., 1., .74, .4, .03), 11, 8))
    for cs in (False, True):
        yl = 322 if not cs else 372; c = R.f(0, yl, 26 if not cs else 30, cs); fr = [0, 1. if cs else -1., .1]; o, fim = laco(f'laco{cs}', 'vinho', c, fr, UP, 31*r, ch, .5, .19, .5); L += o; n = norma(np.array(fr)); L.append(guizo(P, f'guizo{cs}', c-UP*29*r+n*7*r, 19*r, ch))
        for s in (1, -1): L += borla(f'borla{cs}{s}', 'vinho', c+np.array([s*15*r, 0, -42*r]), 10*r, 58*r, ch); L.append(chifre(f'lacof{cs}{s}', 'vinho', [c, c+np.array([s*11*r, 0, -22*r]), c+np.array([s*15*r, 0, -42*r])], 4.6*r, ch, (1, 1, 1), 5, 6))
    # espartilho branco em V
    for i, (w, y0, y1, e) in enumerate(((50, 420, 462, 0.), (38, 446, 500, 2.4))): L += [kite(P, f'esf{i}', 'noite', w+2.2, y0, y1+3, e-1.6, WT, alto=3, vinco=20), kite(P, f'painel_c{i}', 'branco', w, y0, y1, e, WT, alto=3.2, vinco=20)] if i == 0 else []
    return L+punho(M, 'ouro', 'ouro')
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna'); WF = w_frente(M, 60); S = Cone(M, P, [(430, 5, 4), (500, 22, 12), (580, 50, 24), (660, 72, 34), (740, 84, 40)]); pr, rs = liso(P, 'branco'), liso(P, 'rosa'); or_ = bordo(P, 'branco', 'ouro', 4.6)
    def fl(vc, k):
        def f(T, g):
            P.mat(T, 'branco', -.24); x, y = g['x'], g['topo']-g['L']*vc
            for i in range(5): a = G(72*i); u, v = x*np.cos(a)-y*np.sin(a), x*np.sin(a)+y*np.cos(a); T.tinta(COR['rosa'][0], np.maximum(np.hypot(u/.52, v+13.5*k)-8.5*k, 4*k-abs(np.hypot(u, v+25*k))))
        return f
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; g4 = lambda nome, a0, a1, a2, y0, y1, e0, e1, pt, nv=7: par(L, gomo(M, P, S, nome+f, *([vi(a1), vi(a0)] if ft else [a0, a1]), vi(a2), y0, y1, e0, e1, W, pt, 6, nv, 'rosa'))
        g4('pluma_l', 60, 92, 88, 500, 712, 0, 2, rs); g4('pluma_m', 36, 74, 62, 500, 690, 0, 3, rs); g4('pluma_n', 14, 54, 34, 500, 672, 2, 5, or_ if not ft else rs); g4('pluma_o', 52, 92, 84, 480, 668, 6, 9, pr); g4('pluma_p', 64, 92, 91, 456, 612, 11, 15, pr)
        g4('painel_a', 14, 62, 38, 462, 612, 10, 14, fl(.62, 1.) if not ft else pr); g4('pluma_q', 40, 84, 68, 452, 584, 15, 18, pr)
        z = 180 if ft else 0; w = W if ft else WF; L += gomo(M, P, S, f'painel_b{f}', z-(34 if ft else 26), z+(34 if ft else 26), z, 460, 724 if ft else 606, 15, 16, w, fl(.60, 1.5) if ft else liso(P, 'branco'), 9, 8, 'rosa', .7)
    C = np.array([S(447, a, 14*r) for a in np.arange(0, 360, 18)]); L.append(aro('cinta', 'branco', C, 8*r, 9*r, UP, W, 8)); L += gomo(M, P, S, 'painel_v', -44, 44, 0, 440, 506, 21, 21, WF, bordo(P, 'branco', 'pano', 7), 7, 5, 'noite', .8)
    for s in (1, -1): p = S(690, 94*s, 10*r); X = []; pingente(P, X, f'ping{s}', p, {'Hips': .4, ('Left' if s > 0 else 'Right')+'CoatSide1': .3, ('Left' if s > 0 else 'Right')+'CoatSide2': .3}, r, h=26., w=14.); L += X
    yk = M.D['juntas']['joelho'][1]; WL = M.w_perna; par(L, perna_ate(M, P, 'perna', 812, 895)); sp = lambda a, y, z: M.perna(yk+y*r, a, z*r); par(L, chapa('placa_j', 'branco', lambda y, a, e: sp(a, y, e/r), [(-90, 6), (-56, -8), (0, -50), (56, -8), (90, 6), (74, 26), (40, 26), (0, -8), (-40, 26), (-74, 26)], 9*r, WL, 1., 1.8, 'ouro', 3.2*r)); par(L, cinta_(M, P, 'placa_t', 'branco', yk+14*r, 8, 5)); return L
def cinta_(M, P, nome, tipo, y, ra, e): r = P.R.r; C = np.array([M.perna(y, a, e*r) for a in np.arange(80, 281, 20)]); return cano(nome, tipo, C, ra*r, 3.6*r, UP, 8, M.w_perna, 1.6)
def luvas(M, P):
    l, L, g = luva_(M, P, 'pano', 'pano', .10, 4., 3.); d = l.dw; WL = l.WL; par(L, l.aro('boca', 'ouro', .10, 5*g, 5*g, 5.)); an = np.arange(18)*20.; J = M.p('RightHand'); kz = np.linalg.norm(J-M.p('RightLowerArm')); f = lambda k, e: np.array([l.pt(min(k, 1.), a, e*g)+d*max(k-1, 0)*1.4*kz for a in an])
    A = [f(.30, 2), f(.26, 14), f(.34, 24), f(.55, 32), f(.80, 35), f(1.02, 36), f(1.24, 35), f(1.40, 30), f(1.46, 22), f(1.40, 14), f(1.10, 10)]; V, F, U = anel(np.array(A), fora=None); F, U = orienta(V, F, U, lambda K: np.array([x-(J+d*np.clip((x-J)@d, -kz, 40)) for x in K])); par(L, cola(Peca('pata', 'pata', 'uniforme', V, F, U, 1.4), WL)); o = norma(l.pt(.5, 0, 9)-l.pt(.5, 180, 9)); pr = liso(P, 'branco')
    # escamas de pelo na boca e as garras na ponta
    for i, (a, k1, w) in enumerate(((0, -.12, 50), (52, .06, 42), (-52, .06, 42), (110, .14, 36), (-110, .14, 36))): b = l.pt(.6, a, 9)-l.pt(.6, a, 0); n = norma(b); par(L, petala(P, f'pelo{i}', [l.pt(.70, a, 32*g), l.pt(.48, a, 35*g), l.pt(.24, a, 32*g), l.pt(max(k1, 0), a, 38*g)-d*(20*g if k1 < 0 else 0)], w*g, n, WL, pr, (.4, .9, 1., .7, .04), .3, 7, 5))
    for i, a in enumerate((-30, 14, 58)): n = norma(l.pt(1., a, 9)-l.pt(1., a, 0)); c = l.pt(1., a, 0); par(L, garra(f'garra{i}', 'ouro', [c+d*62*g+n*24*g, c+d*78*g+n*31*g, c+d*98*g+n*29*g, c+d*118*g+n*17*g], 10.5*g, np.cross(d, n), WL, 8, 8))
    return L
def botas(M, P):
    b, L, y0, yn = bota_(M, P, 878, 'sola', 9., 24, ((0, 6.), (.4, 5.), (1., 5.)), bico=20, gomo_=5.); L = [p for p in L if not p.nome.startswith('pe')]; X = []; r = P.R.r; q = b.pe('pe', 'sola', 7.); q[0].tipo = 'branco'; par(X, q[:1]); L = [p for p in L if p.nome.startswith(('cano', 'solado', 'meia'))]+X; WL = M.w_perna; pr = liso(P, 'branco'); yb = lambda y: P.R.Y(y)
    # peito do pe em tres dedos fofos com garras
    for i, (dx, p, h, k) in enumerate(((-25, 6, 30, .92), (0, -4, 33, 1.), (25, 6, 30, .92))):
        c = b.pt(dx*r, b.f+p*r+10, b.so-h*r); par(L, ovo(f'dedo{i}', 'branco', c, 17*r*k, 25*r*k, 19*r*k, M.c.peso_pe(np.array([b.pt(dx, b.f+14, b.so-30)]))[0], 11)); par(L, b.garra(f'garra{i}', 'ouro', dx*1.06*r, [(b.f+p*r-6*r, b.so-46*r), (b.f+p*r-20*r, b.so-42*r), (b.f+p*r-29*r, b.so-26*r), (b.f+p*r-27*r, b.so-8*r)], 9.5*r))
    for i, (a, da, y1, y2, w, e, c) in enumerate(((0, 0, 926, 872, 40, 12, 'branco'), (302, -30, 922, 850, 42, 20, 'branco'), (58, 30, 922, 858, 40, 18, 'branco'), (322, -26, 926, 872, 32, 12, 'rosa'), (40, 26, 926, 876, 32, 12, 'rosa'), (180, 0, 916, 852, 58, 16, 'branco'))): C = [M.perna(yb(y1+(y2-y1)*t), a+da*t, (8+e*t**1.6)*r) for t in (0, .33, .66, 1.)]; par(L, petala(P, f'pelo{i}', C, w*r, C[1]-M.perna(yb(y1), a+180, 0), WL, liso(P, c), (.7, 1., .95, .64, .04), .26, 7, 5))
    par(L, b.aro('torn', 'branco', yn-2, 11*r, 8*r, 6*r, lambda a: 10*max(np.cos(G(a)), 0)**2)); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
