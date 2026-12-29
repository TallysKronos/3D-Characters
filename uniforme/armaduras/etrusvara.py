"""Set Etrusvara, pela prancha refs/outras-areas/10-*: elmo verde de orelhas de folha e discos de cobre, couraca prateada sobre malha verde, ombreira num ombro e capa curta no outro, caudas claras de ponta verde e grevas de aco."""
from gala import *
COR = dict(pano=('17734A', '0D4D31', '3BA06F'), elmo=('17734A', '0D4D31', '4FBF87'), verde=('17734A', '0D4D31', '3BA06F'), gola=('17734A', '0D4D31', '3BA06F'), prata=('C3C9D6', '838BA0', 'FFFFFF'), cobre=('DA8650', 'A2552B', 'FFC79C'), ouro=('DA8650', 'A2552B', 'FFC79C'), creme=('FFEFD6', 'DEC7A6', 'FFFAF2'), vinho=('8A2450', '5D1236', 'B34C78'), lar=('FFA51E', 'D3760C', 'FFD070'), sola=('DA8650', 'A2552B', 'FFC79C'), noite=('0B3A26', '062617', '17734A'))
class Pinta(Gala):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14); a, y = s.az(T); s.forma(T, np.maximum(-14-y, 70-abs(a)), 'prata'); s.risco(T, T.P[:, 0]-s.M.cab.X0, 'creme', 5.6, .9, ((T.n[:, 2] > -.2) & (T.y < s.M.D['olho']['c'][1]-20))*1.)
    def p_camisa(s, T):
        """malha verde com o desenho de folha clara"""
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1)
        for o in (fr, 1-fr): s.listra(T, B, [(0, 300), (0, 330)], 5.5, 'creme', o, (.05, 1., .1), .9); [s.listra(T, B, p, w, 'creme', o, (.05, .9, 1., .5), .9) for p, w in (([(27, 318), (24, 342), (8, 366), (1, 384)], 6), ([(27, 360), (22, 380), (8, 400), (1, 418)], 5.5))]
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'pano', -.22); a, y = s.na_perna(T); A = np.stack([a*.6, y], 1); s.tira(T, A, [(18, 500), (8, 600), (-2, 690)], 2.6, 'lar'); s.tira(T, A, [(-2, 740), (0, 800)], 2.2, 'lar')
    def p_bota(s, T):
        s.mat(T, 'prata', -.2); a, y = s.na_perna(T); A = np.stack([a*.6, y], 1); s.listra(T, A, [(16, 786), (6, 814), (-14, 838), (-18, 868)], 7, 'creme', None, (.05, 1., .8, .05), .9); s.risco(T, 104-abs(a), 'cobre', 2.4)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.risco(T, X, 'cobre', 2.4, .9, (T.n[:, 2] > -.1)*1.); s.forma(T, Y-.42*L-X**2*.004, 'prata'); s.risco(T, Y-.42*L-X**2*.004, 'cobre', 2.)
    def p_braco(s, T): s.mat(T, 'prata', -.2); k, a = s.no_braco(T); s.risco(T, (abs(a)-104)*.4, 'cobre', 1.8)
MATERIAIS = ('elmo:casco faixa_e:metal face:metal orelha:laca pluma:folha tronco:tronco manga:manga gola:couro bacia:tecido perna:calca placa:metal ombro:metal capa:tecido cauda:tecido tassa:metal laco:tecido borla:tecido joelho:metal mao_e:metal mao:couro tubo:metal cano:metal pe:couro', 'ouro:ouro cobre:ouro prata:metal noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 8, 20, 34, 48, 58, 66, 74, 84, 95, 120, 180], [e-42*k, e-50*k, e-58*k, e-60*k, e-54*k, e-44*k, e-34*k, e-24*k, e-12*k, e-2*k, e+8, e+8])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=34, feminino=14, robusto=26)[M.n], 0., 100)
def capacete(M, P):
    q = Topo(M); f = q.f; W = {'Head': 1.}; B = _B(M); L = capacho(M, P, B, ('cobre', 4.))[0]; s_ = lambda a, dy, z: M.cabeca(a, M.linha(q.e+dy*q.k), z); b = lambda a: (float(B[1](abs(a)))-q.e)/q.k
    # faixa prateada em volta da testa, com friso de cobre
    an = np.array([-74, -60, -46, -34, -22, -11, 0, 11, 22, 34, 46, 60, 74.]); Q = np.array([[s_(a, b(a)-h, z) for h, z in ((1, ELMO+1), (2, ELMO+4.5), (17, ELMO+4.5), (19, ELMO+1))] for a in an]); V, F, U = anel(Q, tampa0=True, tampa1=True); L.append(cola(Peca('faixa_e', 'prata', 'uniforme', V, F, U, 1.9), W)); L.append(cano('friso', 'cobre', np.array([s_(a, b(a)-20, ELMO+2) for a in an]), 3.4*f, 3*f, UP, 6, W, 1.6))
    # protetor de rosto
    for s in (1, -1): C = [(56, -34), (70, -30), (84, -14), (88, 14), (80, 40), (66, 54), (60, 36), (62, 8), (58, -12)]; L += chapa(f'face{s}', 'prata', lambda y, a, e, s=s: s_(a*s, y, e), C, 6., W, 1., 1.9, 'cobre', 1.8*f, fr=np.array([s, -.4, 0]))
    X = []; a, t = q(-46, -78, 2)-[M.cab.X0, 0, 0], q(-74, -190, 10)-[M.cab.X0, 0, 0]
    for s in (1, -1):
        C = [q(46*s, -70, 4), q(66*s, -104, 2), q(76*s, -146, 4), q(66*s, -196, 10)]; L += petala(P, f'orelha{s}', C, 58*f, [s*.25, -1, .1], W, lambda T, g: (P.mat(T, 'verde', -.24), P.forma(T, np.maximum(abs(g['x']+0*2)-15*f*np.sin(np.pi*np.clip((g['v']-.06)/.8, 0, 1))**.8, 0)-.01-(abs(g['x']) < 15*f*np.sin(np.pi*np.clip((g['v']-.06)/.8, 0, 1))**.8)*3, 'creme')), (.62, .98, 1., .66, .03), -.30, 10, 7, 'verde')
        c = q(55*s, -52, 4); e = [s, -.35, .05]; L.append(torno(f'disco{s}', 'cobre', c, e, UP, [(-8*f, 16*f), (3*f, 17*f), (6*f, 14.5*f), (4*f, 11*f), (7*f, 8*f), (9*f, 5*f), (9.4*f, .6)], W, 14))
    for i, (C, w) in enumerate((([(50, -34, 26), (68, -44, 34), (88, -58, 44), (110, -76, 54)], 28), ([(52, -18, 26), (74, -22, 38), (96, -32, 50), (124, -40, 62)], 30), ([(50, -2, 26), (70, 4, 38), (90, 6, 48), (112, 2, 58)], 28))): dois(M, L, petala(P, f'pluma{i}', [q(*p) for p in C], w*f, [.3, -1, .2], W, liso(P, 'creme'), (.6, 1., .95, .6, .04), .24, 7, 5))
    return L
def couro_(P, nome, C, e, W, sup, tipo='prata', r=2.6): return chapa(nome, tipo, lambda y, x, z: sup(x, y, z), C, e, W, 0., 1.8, 'cobre', r)
def peitoral(M, P):
    L = tronco_(M, P, (12, 26, 13.)); R = P.R; r = R.r; ch = {'Chest': 1.}; wo = w_ombro(M); WT = M.w_tronco; o = Ombro(M); k = o.k
    # couraca: placas dos lados, em tres andares, na frente e nas costas
    for cs in (False, True):
        for i, C in enumerate(([(30, 286), (58, 286), (66, 318), (60, 350), (45, 346), (40, 314)], [(45, 354), (60, 356), (57, 392), (39, 398), (38, 376)], [(37, 404), (56, 398), (53, 438), (26, 444), (30, 424)])):
            for s in (1, -1): D = [(x*s, y) for x, y in C]; D = D[::-1] if (s < 0) != cs else D; L += chapa(f'placa{i}{s}{cs}', 'prata', lambda y, x, z, cs=cs: R.f(x, y, z, cs), cheio(D, 2), 6.5*r, WT, 0., 1.8, 'cobre', 2.5*r, fr=np.array([0, 1. if cs else -1., 0]))
    # cinturao de cobre em bico
    C = np.array([M.tronco(R.Y(438+(16*np.exp(-(min(a, 360-a)/13)**2)+10*np.exp(-((a-180)/13)**2))), a, 6*r) for a in np.arange(0, 360, 12)]); L.append(aro('cinturao', 'cobre', C, 11*r, 4.6*r, UP, WT, 8))
    # ombreira direita: cupula e duas laminas
    d = norma(np.array([-.62, -.06, .78])); c = o(4, 0, 4); T_1 = torno('ombro_c', 'prata', c, d, FR, [(-4*k, 43*k), (6*k, 42*k), (18*k, 36*k), (27*k, 25*k), (32*k, 12*k), (33*k, 1)], o.W, 16, 1.12); L.append(T_1); u = norma(FR-d*(FR@d)); v = np.cross(u, d); L.append(aro('ombro_f', 'cobre', np.array([c-d*4*k+(v*np.sin(x)*1.12+u*np.cos(x))*43.5*k for x in G(np.arange(18)*20.)]), 4*k, 4*k, d, o.W, 7)); L.append(barra_braco(M, P, 'ombro_l', 'prata', .34, .50, 9.)); L.append(aro('ombro_g', 'cobre', np.array([M.braco(.50, a, 9*r) for a in np.arange(16)*22.5]), 3.4*r, 3*r, norma(M.braco(.6, 0)-M.braco(.4, 0)), o.W, 6))
    # capa curta no ombro esquerdo, com o broche e o laco
    f = lambda T, g: (P.mat(T, 'vinho', -.24), [T.tinta(cc, dd) for dd in [np.minimum(g['fim'], g['u']*2*g['h'])-9*r] for cc, dd in ((TINTA, dd-1), (COR['creme'][0], dd))]); L += manto(M, P, 'capa', 'vinho', 8, 214, lambda a: float(np.interp(a, [8, 30, 60, 100, 150, 190, 214], [326, 362, 402, 424, 412, 372, 330])), wo, f, 'vinho', larg=lambda a: float(np.interp(a, [8, 50, 95, 140, 214], [.1, 1., 1.6, 1.1, .1])), nu=23, nv=8, e0=11.)[0]
    c = R.f(12, 300, 30); L.append(torno('broche', 'cobre', c, FR, UP, [(-10*r, 12*r), (0, 13*r), (4*r, 11*r), (5*r, 7*r), (8*r, 1)], ch, 14)); c = R.f(38, 306, 33); q, fim = laco('laco', 'lar', c, [.15, -1, .1], UP, 25*r, ch, 1.8, .17, .34); L += q; [L.extend(borla(f'borla{i}', 'lar', p+UP*2, 7.5*r, 34*r, ch)) for i, p in enumerate(fim)]
    return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna'); WF = w_frente(M, 60); S = Cone(M, P, [(430, 4, 4), (500, 18, 10), (580, 46, 22), (680, 84, 34), (780, 104, 40), (860, 106, 40)])
    def rabo(k0): return lambda T, g: (P.mat(T, 'creme', -.24), T.tinta(COR['creme'][1], abs(abs(g['x'])-g['h']*.42)-.7, (g['v'] < k0-.06)*1.), P.forma(T, (k0-.07+.13*abs(np.mod(g['u']*2.5+.25, 1)-.5)*2-g['v'])*g['L'], 'verde'))
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; g4 = lambda nome, a0, a1, a2, y0, y1, e0, e1, pt, nv=9, tr='vinho', gd=.62: par(L, gomo(M, P, S, nome+f, *([vi(a1), vi(a0)] if ft else [a0, a1]), vi(a2), y0, y1, e0, e1, W, pt, 6, nv, tr, gd))
        g4('cauda_a', 46, 92, 78, 470, 812, 0, 3, rabo(.74), 11); g4('cauda_b', 28, 78, 62, 470, 690 if not ft else 760, 5, 8, rabo(.86 if not ft else .76), 9); z = 180 if ft else 0; w = W if ft else WF; L += gomo(M, P, S, f'cauda_c{f}', z-(26 if ft else 19), z+(26 if ft else 19), z, 462, 800 if ft else 694, 8, 9, w, rabo(.72), 7, 10, 'vinho', .7)
        g4('tassa_a', 26, 92, 72, 446, 552, 12, 16, bordo(P, 'prata', 'cobre', 4.6), 6, 'noite', .85); g4('tassa_b', 40, 92, 84, 444, 506, 17, 20, bordo(P, 'prata', 'cobre', 4.6), 5, 'noite', .85)
    C = np.array([S(445, a, 15*r) for a in np.arange(0, 360, 18)]); L.append(aro('cinta', 'cobre', C, 6*r, 5*r, UP, W, 8))
    yk = M.D['juntas']['joelho'][1]; WK = {'RightUpperLeg': .5, 'RightLowerLeg': .5}; WL = M.w_perna; X = []; c = M.perna(yk, 352, 9*r); n = [-.14, -1, .04]; hx = lambda k, h: [(0, h), (k*.8, h*.62), (k, -h*.1), (k*.62, -h*.7), (0, -h), (-k*.62, -h*.7), (-k, -h*.1), (-k*.8, h*.62)]; X.append(sinal('joelho_m', 'cobre', c, n, UP, hx(25*r, 33*r), WK, (-7*r, 2*r, 4*r), .86)); X.append(prisma(P, 'joelho', 'prata', c+norma(np.array(n))*3*r, n, UP, hx(18*r, 25*r), WK, 3., 9*r)); par(L, X); par(L, aro('liga', 'cobre', np.array([M.perna(yk+8*r, a, 3*r) for a in np.arange(0, 360, 22.5)]), 6*r, 3.6*r, UP, WL, 7)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'mao', 'braco', .10, 5., 3.6); L = [p for p in L if not p.nome.startswith('mao')]; m = l.mao('creme', 1.8); m.nome = 'mao'; e = l.mao('creme', 2.2).espelho('mao_e'); e.nome = 'mao_e'; e.tipo = 'prata'; e.uvde = None; L += [m, e]; d = l.dw
    par(L, l.aro_m('punho', 'cobre', -3, 9*g, 6.5*g, 4.)); par(L, l.aro_m('punh2', 'prata', 7*g, 6.5*g, 5*g, 3.))
    for i, (a, p, w) in enumerate(((0, [(.66, 5), (.42, 8), (.16, 12), (-.10, 15)], 46), (66, [(.52, 5), (.34, 7), (.18, 9), (.02, 13)], 40), (-66, [(.52, 5), (.34, 7), (.18, 9), (.02, 13)], 40))): par(L, lamina_braco(P, l, f'placa{i}', a, [(k, x*g) for k, x in p], w*g, l.W, bordo(P, 'prata', 'cobre', 4*g), (.06, .8, 1., .8, .12)))
    # mao esquerda de aco: dorso e nos dos dedos
    o = norma(l.pt(.9, 0, 9)-l.pt(.9, 180, 9)); s = np.cross(d, o); J = l.J[2]; q = laje('dorso', 'prata', lambda x, y, z: J+d*(20+y)*g+s*x*g+o*(12+z)*g, [(-15, -14), (15, -14), (17, 10), (0, 18), (-17, 10)], {'RightHand': 1.}, (-4, 1, 3), .82); q = q.espelho('dorso_e'); q.uvde = None; L.append(q); return L
def botas(M, P):
    dy = lambda a: 20*max(np.cos(G(a)), 0)**4; b, L, y0, yn = bota_(M, P, 754, cano_=((0, 8.), (.12, 7.), (.4, 5.4), (.8, 4.), (1., 4.4)), dy=dy); r = P.R.r; par(L, b.aro('boca', 'cobre', y0, 6*r, 5*r, 8*r, dy)); par(L, b.aro('boc2', 'cobre', y0+30*r, 5*r, 3.6*r, 7.*r, lambda a: 24*max(np.cos(G(a)), 0)**4)); par(L, b.aro('torn', 'cobre', yn-24*r, 5.4*r, 4*r, 5.6*r, lambda a: 18*max(np.cos(G(a)), 0)**4)); par(L, b.aro('tor2', 'prata', yn-10*r, 8*r, 4.6*r, 5.6*r, lambda a: 18*max(np.cos(G(a)), 0)**4)); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
