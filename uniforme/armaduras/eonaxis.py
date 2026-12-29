"""Set Eonaxis, pela prancha refs/dobracula-e-companhia/03-*: elmo claro com galhada dourada e aro de losangos, gola farta de pelo, couraca de gema verde, velas roxas e verdes nos ombros com fitas, casaco comprido aberto e cascos fendidos."""
from dobra import *
COR = dict(pano=('43296E', '2C1A4C', '6A4A9C'), elmo=('F6F1F4', 'C6BDD0', 'FFFFFF'), branco=('F6F1F4', 'C6BDD0', 'FFFFFF'), creme=('FFF3E2', 'DDC6AE', 'FFFFFF'), gola=('43296E', '2C1A4C', '6A4A9C'), ouro=('FACB48', 'C98F26', 'FFEDA4'), roxo=('8038BE', '5A2290', 'B57AE8'), verde=('128A62', '0A5F44', '4ECDA0'), gema=('14A070', '0A6A4A', '8CF0CC'), casco=('4A3352', '2F1F38', '76587E'), sola=('FACB48', 'C98F26', 'FFEDA4'), noite=('2A1A44', '1B1030', '43296E'))
class Pinta(Dobra):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14)
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1)
        for o in (fr, 1-fr): s.forma(T, sdf(B, [(0, 404), (22, 372), (50, 344), (56, 366), (46, 420), (46, 470), (0, 470)]), 'branco', o); s.risco(T, abs(B[:, 0]), 'branco', 0, .7, o*(B[:, 1] > 404)); [s.tira(T, B, p, .1, 'branco', o, .8) for p in ([(0, 432), (24, 404), (50, 384)], [(6, 470), (24, 440), (48, 420)])]
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'pano', -.22)
    def p_bota(s, T): s.mat(T, 'pano', -.2)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, Y-.56*L-abs(X)*.4, 'branco'); s.risco(T, Y-.56*L-abs(X)*.4, 'ouro', 2.)
    def p_braco(s, T): s.mat(T, 'pano', -.2)
MATERIAIS = ('elmo:metal face:metal crina:laca pelo:laca tronco:tronco manga:manga gola:couro bacia:tecido perna:calca vela:seda fita:seda peito:metal casaco:capa tab:laca placa:metal mao:couro cano:metal pe:couro', 'ouro:ouro branco:metal gema:gema roxo:tecido verde:tecido casco:laca noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 10, 24, 38, 50, 60, 70, 82, 100, 130, 180], [e-40*k, e-49*k, e-58*k, e-58*k, e-50*k, e-40*k, e-32*k, e-26*k, e-26*k, e-30*k, e-32*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=34, feminino=14, robusto=26)[M.n], 0., 100)
def capacete(M, P):
    q = Topo(M); f = q.f; W = {'Head': 1.}; L = capacho(M, P, _B(M), ('ouro', 4.6))[0]; pr = liso(P, 'creme'); b = _B(M)[1]; bb = lambda a: (float(b(abs(a)))-q.e)/q.k; s_ = q.sup
    # placas da testa em V e a gema
    for s in (1, -1): L += piram(f'testa{s}', 'branco', lambda a, y, z, s=s: s_(a*s, y, z), [(2, bb(0)-8), (16, bb(16)-6), (40, bb(40)-6), (60, bb(60)-8), (46, bb(46)-26), (22, bb(22)-24), (4, bb(4)-34)], ELMO+3*f, 6*f, W, (28, bb(28)-15), 2, 'ouro', 2.6*f, fundo=3., fr=np.array([s*.5, -1, .3]))
    c = q(0, -66, -60); L += losango('gema', 'gema', c, [0, -1, .30], UP, 27*f, 24*f, 14*f, W)
    rosto_(M, L, q, 'branco', [(62, -26), (76, -30), (88, -10), (88, 18), (78, 42), (64, 54), (60, 34), (66, 8)], 6., 'ouro', 1.8)
    # galhada: vara mestra e seis pontas
    ga = lambda nm, C, r_, fm=(1., .9, .7, .4, .06), m=9: dois(M, L, chifre(nm, 'ouro', [q(*p) for p in C], r_*f, W, fm, m, 8))
    ga('galho', [(8, -78, -46), (36, -92, -36), (72, -106, -20), (108, -122, -4), (138, -138, 8), (150, -160, 14)], 8.6, (.95, 1., .92, .78, .55, .08), 16); ga('ponta_a', [(42, -94, -34), (56, -122, -30), (58, -150, -22), (46, -180, -14)], 7.2, m=11); ga('ponta_b', [(57, -138, -26), (72, -156, -20), (76, -182, -12)], 5.); ga('ponta_c', [(78, -108, -18), (94, -134, -12), (98, -160, -4), (90, -186, 4)], 6.4); ga('ponta_d', [(96, -146, -8), (110, -160, 0), (116, -178, 6)], 4.4); ga('ponta_e', [(66, -104, -24), (92, -98, -20), (116, -104, -14)], 4.8); ga('ponta_f', [(104, -120, -6), (128, -112, 2), (146, -118, 8)], 4.4); ga('ponta_g', [(24, -88, -42), (28, -112, -42), (22, -132, -38)], 4.6)
    # aro de losangos, atras da galhada
    an = np.linspace(-108, 108, 31); pt = lambda a: q(188*np.sin(G(a)), -124-36*np.cos(G(a)), 10+46*np.cos(G(a))); L.append(cano('aro', 'ouro', np.array([pt(a) for a in an]), 3.4*f, 3.4*f, UP, 7, W, 1.5))
    for i, a in enumerate((-90, 90)): L.append(cristal(f'aro_l{i}', 'ouro', pt(a), UP+np.array([.5*np.sign(a), 0, 0]), FR, 20*f, -20*f, 10*f, 10*f, W))
    L += losango('aro_g', 'roxo', pt(0)-np.array([0, 5, 0]), FR, UP, 28*f, 28*f, 17*f, W); L += losango('aro_h', 'roxo', pt(0)+np.array([0, 5, 0]), -FR, UP, 28*f, 28*f, 17*f, W)
    # crina: dos lados e por toda a nuca
    for i, (C, w) in enumerate((([(44, -62, -4), (66, -66, 4), (88, -76, 12), (104, -98, 18)], 32), ([(48, -40, 2), (74, -38, 14), (98, -42, 26), (122, -60, 36)], 36), ([(50, -16, 6), (76, -8, 18), (98, -6, 30), (124, -18, 40)], 36), ([(50, 10, 12), (68, 22, 22), (88, 28, 32), (108, 22, 40)], 32), ([(44, 30, 18), (56, 48, 26), (72, 56, 34), (88, 54, 42)], 26))): dois(M, L, petala(P, f'crina{i}', [q(*p) for p in C], w*f, [.3, -1, .3], W, pr, (.7, 1., .95, .62, .04), .28, 8, 5))
    for j, (dy, h) in enumerate(((-58, 40), (-26, 42), (6, 44))):
        for i, x in enumerate((-38, -13, 13, 38) if j % 2 else (-44, -22, 0, 22, 44)): z = np.sqrt(max(1-(x/62)**2, .1)); t = 58*z+6; L += petala(P, f'crina_t{j}{i}', [q(x, dy-10, t-10), q(x*1.12, dy+h*.25, t+4), q(x*1.25, dy+h*.75, t+10), q(x*1.36, dy+h*1.25, t+24)], 34*f, [x*.012, 1, .1], W, pr, (.7, 1., .95, .62, .04), .24, 6, 5)
    return L
def peitoral(M, P):
    L = tronco_(M, P, (14, 30, 13.)); R = P.R; r = R.r; ch = {'Chest': 1.}; wo = w_ombro(M); o = Ombro(M); k = o.k; T3 = no_tronco(P); pr = liso(P, 'creme')
    placa_t(M, P, L, 'peito_a', 'branco', [(2, 366), (16, 344), (24, 330), (46, 318), (54, 342), (30, 368), (2, 398)], 5., 5., (28, 350), 'ouro', 2.6); placa_t(M, P, L, 'peito_t', 'branco', [(1, 330), (30, 310), (52, 330), (30, 372), (1, 398)], 4., 5., (22, 344), 'ouro', 2.4, True); L += losango('gema_p', 'gema', T3(0, 334, 13), [0, -1, .04], UP, 44*r, 46*r, 25*r, ch)
    # cinturao dourado em bico
    C = np.array([M.tronco(R.Y(438+(24*np.exp(-(min(a, 360-a)/14)**2)+14*np.exp(-((a-180)/14)**2))), a, 6*r) for a in np.arange(0, 360, 10)]); L.append(aro('cinturao', 'ouro', C, 9*r, 4.6*r, UP, M.w_tronco, 8))
    # gola de pelo: tres voltas e a cascata das costas
    sj = capa_base(M, P, lambda a: 356, lambda a: .85, 9.)
    for i, (a, v) in enumerate(((22, 1.0), (46, 1.16), (72, 1.42), (102, 1.42), (134, 1.5), (164, 1.8))): par(L, pena_ombro(P, sj, f'pelo_a{i}', -a, .20, v, 58, 7, 30, wo, pr, da=-7, sobe=12))
    for i, (a, v) in enumerate(((34, .84), (60, 1.02), (88, 1.14), (118, 1.14), (150, 1.2))): par(L, pena_ombro(P, sj, f'pelo_b{i}', -a, .05, v, 56, 14, 42, wo, pr, da=-7, sobe=32))
    for i, (a, h, u) in enumerate(((46, 26, 42), (78, 32, 54), (112, 34, 50), (148, 30, 40))): b0 = sj(-a, .02, 6); d = np.array([-np.sin(G(a)), -np.cos(G(a)), 0]); par(L, petala(P, f'pelo_g{i}', [b0-UP*8*r, b0+d*u*.35*r+UP*h*.5*r, b0+d*u*.75*r+UP*h*.95*r, b0+d*u*1.25*r+UP*h*1.05*r], 50*r, UP*.7-d*.6, wo, pr, (.8, 1., .95, .6, .04), .22, 6, 5))
    y = R.f(0, 360, 6, True)[1]
    for i, (x, y0, y1, w, d) in enumerate(((0, 326, 470, 62, 12), (30, 326, 440, 56, 9), (54, 324, 408, 50, 5), (16, 316, 412, 52, 18))): par(L, petala(P, f'pelo_c{i}', [np.array([-(x+.1)*(1+.3*t)*r+(6*np.sin(t*4) if x else 0), y+(d+14*t)*r-x*.22*r, R.Z(y0+(y1-y0)*t)]) for t in (0, .33, .66, 1.)], w*r, [-.15, 1, .1], ch, pr, (.7, 1., .95, .62, .04), .18, 7, 5))
    # ombreira clara de beira dourada
    X = abs(o.o[0])
    for i, a in enumerate((0, 54, -48)): b0 = np.array([-X*.66, o.o[1]-np.sin(G(a))*21*r, o.o[2]+16*r]); m2 = M.braco(.28, a, 8*r); par(L, petala(P, f'placa_o{i}', [b0, M.braco(.06, a, 9*r), m2, M.braco(.52, a, 15*r)], 58*r, m2-M.braco(.28, a+180, 0), o.W, bordo(P, 'branco', 'ouro', 5.), (.6, .95, 1., .8, .04), .2, 7, 5, 'pano'))
    # velas: tres varas que saem do ombro, pano roxo em cima e verde embaixo
    ob = {'Chest': .45, 'RightShoulder': .55}; q = lambda x, z, d: o.o+np.array([-x*k, (24+d)*k, z*k]); a, t1, t2, t3, f0 = q(6, 6, -4), q(66, 62, 6), q(158, -36, 16), q(76, -92, 10), q(128, -148, 20)
    v_ = lambda cor: lambda T, g: (P.mat(T, cor, -.24), T.tinta(P.C[cor][1], abs(np.mod(g['u']*3, 1)-.5)*g['h']*.6-1.))
    par(L, vela(P, 'vela_r', t1, t2, t2*.6+t3*.4+UP*12*k, a, ob, v_('roxo'), 5*k, (0, -1, 0), None, 7, 6)); par(L, vela(P, 'vela_v', t3, t2, f0+np.array([-6, 0, 0])*k, f0, ob, v_('verde'), 3*k, (0, -1, 0), None, 6, 6)); par(L, vela(P, 'vela_b', a, t2*.6+t3*.4+UP*12*k, t2*.5+t3*.5, t3, ob, liso(P, 'creme'), 2*k, (0, -1, 0), None, 6, 4))
    cx = lambda nm, C, w=3.4: par(L, corda_(nm, 'ouro', C, w*k, ob, 9)); cx('vara_a', [a, (a+t1)/2+np.array([2, 0, 4])*k, t1]); cx('vara_b', [t1, t1*.5+t2*.5+np.array([5, 0, 9])*k, t2]); cx('vara_c', [a, (a+t2)/2+UP*5*k, t2], 3.); cx('vara_d', [t2, (t2+t3)/2+UP*4*k, t3]); cx('vara_e', [a, t3], 3.); cx('vara_f', [t2, t2*.4+f0*.6+np.array([6, 0, 0])*k, f0], 2.6)
    par(L, [bola('conta_a', 'ouro', t1+UP*4*k, 9.5*k, ob, 10), bola('conta_b', 'ouro', t2, 9.5*k, ob, 10), bola('conta_c', 'ouro', t3, 6*k, ob, 9)]+borla('borla', 'ouro', t2-UP*13*k, 7.5*k, 48*k, ob))
    C = [f0+np.array(p)*k for p in ((0, 0, 0), (12, 2, -28), (34, 6, -62), (18, 8, -104), (-4, 6, -142), (12, 4, -178), (22, 4, -210))]
    def fi(T, g): P.mat(T, 'roxo', -.24); T.tinta(COR['verde'][0], (abs(np.mod(g['v']*1.6+.05, 1)-.5)-.24)*g['L']*.5)
    n_ = len(C); sg = np.sign(np.asarray(C[0])[0]); C = [np.asarray(c, float)+np.array([sg*(12 if M.n == 'masculino' else 30)*k*(i/(n_-1))**1.5, 6*k*i/(n_-1), 0]) for i, c in enumerate(C)]
    par(L, fitaf(P, 'fita', C, 24*k, ob, fi, (0, 50, -40, 60, 10), nv=24)); p = C[-1]; par(L, bola('fita_c', 'ouro', p-UP*4*k, 7*k, ob, 9)); X = losango('fita_g', 'roxo', p-UP*38*k-FR*0, FR, UP, 30*k, 32*k, 18*k, ob)+losango('fita_h', 'verde', p-UP*38*k+np.array([0, 5, 0])*k, -FR, UP, 30*k, 32*k, 18*k, ob); par(L, X)
    return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna'); WF = w_frente(M, 60); S = Cone(M, P, [(430, 3, 3), (500, 18, 10), (580, 40, 20), (700, 72, 36), (800, 100, 50), (880, 118, 58)])
    lb = lambda dentro: (lambda g: np.minimum((g['u'] if dentro else 1-g['u'])*2*g['h'], g['fim']))
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; q = lambda C: [(vi(a), y) for a, y in C]; pn = lambda nm, E, D, e, pt, nu=8, nv=11, tr='roxo': par(L, painel(M, P, S, nm+f, *((q(E), q(D)) if not ft else (q(D), q(E))), e, W, pt, nu, nv, tras=tr))
        if ft: pn('casaco_a', [(-2, 452), (-1, 600), (5, 740), (22, 850)], [(44, 452), (46, 600), (42, 740), (24, 850)], 2, liso(P, 'creme')); pn('casaco_b', [(38, 452), (40, 600), (46, 740), (64, 880)], [(94, 452), (94, 600), (90, 740), (66, 880)], 4, liso(P, 'creme'))
        else: pn('casaco_a', [(30, 456), (40, 560), (56, 700), (72, 800), (84, 892)], [(94, 456), (94, 560), (94, 700), (93, 800), (86, 892)], 3, bordo(P, 'creme', 'ouro', 4.4, None, lb(True))); pn('casaco_c', [(16, 456), (24, 530), (44, 600), (74, 680)], [(92, 456), (93, 520), (93, 590), (90, 690)], 9, bordo(P, 'creme', 'ouro', 4.4, None, lambda g: np.minimum(g['u']*2*g['h'], g['fim'])), 8, 8)
        z = 180 if ft else 0; w = W if ft else WF
        for i, (w0, y0, y1, e) in enumerate(((20, 470, 600, 10), (24, 456, 540, 14))): L += painel(M, P, S, f'tab{i}{f}', [(z-w0, y0), (z-w0*.84, y0+(y1-y0)*.55), (z-.4, y1)], [(z+w0, y0), (z+w0*.84, y0+(y1-y0)*.55), (z+.4, y1)], e, w, vinco(P, 'branco', 'ouro', 4.) if i == 0 else vinco(P, 'branco', 'ouro', 3.6), 7, 7, tras='pano')
    C = np.array([S(453, a, 9*r) for a in np.arange(0, 360, 15)]); L.append(aro('cinta', 'ouro', C, 5*r, 6*r, UP, W, 8))
    joelho_(M, P, L, 'placa_j', 'branco', [(-70, 2), (-40, -14), (0, -40), (40, -14), (70, 2), (36, 14), (0, 50), (-36, 14)], 7., 9., (0, -6), 'ouro', 3.8); placa_p(M, P, L, 'placa_c', 'branco', [(-94, 756), (-50, 760), (0, 810), (50, 760), (94, 756), (60, 800), (0, 848), (-60, 800)], 5., 4., (0, 826), 'ouro', 3.); par(L, perna_ate(M, P, 'pano', 812, 895)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'pano', 'braco', .04, 4., 3.4)
    placa_b(P, l, L, 'placa_a', 'branco', [(-96, .22), (-50, .04), (0, -.22), (50, .04), (96, .22), (60, .40), (0, .52), (-60, .40)], 8., 6., None, 'ouro', 3.2, g); placa_b(P, l, L, 'placa_b', 'branco', [(-90, .54), (-40, .42), (0, .30), (40, .42), (90, .54), (70, .92), (0, .92), (-70, .92)], 5., 5., None, 'ouro', 2.6, g); par(L, l.aro_m('punho', 'ouro', -3, 8*g, 6*g, 4.)); par(L, lamina_braco(P, l, 'placa_p', 0, [(.92, 6*g), (.80, 12*g), (.66, 19*g)], 34*g, l.W, liso(P, 'ouro'), (.9, 1., .05), 5, .2)); return L
def botas(M, P):
    dy = lambda a: 22*max(np.cos(G(a)), 0)**4; b, L, y0, yn = bota_(M, P, 832, 'sola', 1.6, 15, ((0, 6.), (.4, 4.6), (1., 4.6)), dy, bico=0); r = P.R.r; casco_(M, P, b, L, 'casco', 17.5, 36, 27, 9); placa_p(M, P, L, 'placa_f', 'branco', [(-60, 826), (0, 846), (60, 826), (44, 880), (0, 912), (-44, 880)], 6., 6., (0, 866), None); placa_p(M, P, L, 'placa_g', 'branco', [(130, 836), (180, 850), (230, 836), (214, 900), (146, 900)], 5., 4., None, None)
    X = []
    for i, a in enumerate((0, 58, 116, 180, 244, 302)): p = [M.perna(P.R.Y(y), a, z*r) for y, z in ((918, 7), (902, 11), (880, 14))]; X += petala(P, f'torn_p{i}', p, 40*r, p[1]-M.perna(P.R.Y(902), a+180, 0), M.w_perna, liso(P, 'ouro'), (.9, 1., .05), .2, 5, 5)
    par(L, X); par(L, b.aro('torn', 'ouro', yn-1*r, 7*r, 5*r, 6*r, lambda a: 8*max(np.cos(G(a)), 0)**2)); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
