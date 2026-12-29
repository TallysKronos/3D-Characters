"""Set Rabiolava, pela prancha refs/outras-areas/02-*: crista de penas vermelhas e roxas com bico creme, tunica cruzada com asas de morcego, faixa com argola, saia de panos torcidos e fitas longas com ponta de chama."""
from gala import *
COR = dict(pano=('4B2A57', '341C40', '70487C'), elmo=('FFEFD0', 'DEC094', 'FFFAEC'), creme=('FFEFD0', 'DEC094', 'FFFAEC'), verm=('E32843', 'A9182F', 'FF6A78'), lar=('FFA31E', 'D9780E', 'FFCB66'), ama=('FFD65C', 'FFA31E', 'FFEBA2'), gola=('4B2A57', '341C40', '70487C'), ouro=('F3CE78', 'C99646', 'FFECB8'), sola=('F3CE78', 'C99646', 'FFECB8'), noite=('2B1834', '1E1024', '4B2A57'))
class Pinta(Gala):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'pano', -.14)
    def p_camisa(s, T):
        """tunica creme cruzada sobre a roupa roxa, com os riscos vermelhos"""
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); x, y = A[:, 0], A[:, 1]
        P_ = [(-46, 440), (-54, 380), (-40, 322), (-6, 292), (30, 270), (46, 300), (42, 350), (38, 400), (46, 450), (0, 462)]; s.forma(T, sdf(A, P_), 'creme', fr)
        for p, r in (([(-28, 438), (-8, 408), (28, 380)], 6.5), ([(-52, 330), (-40, 300), (-22, 292)], 6.)): s.listra(T, A, p, r, 'verm', fr, (.05, 1., .1), .8)
        s.tira(T, A, [(34, 262), (12, 292), (-30, 330), (-60, 372)], 5.6, 'noite', fr, .4); s.tira(T, A, [(38, 270), (18, 299), (-26, 338), (-56, 380)], 1.6, 'ouro', fr); s.tira(T, A, [(-34, 262), (-14, 280), (0, 292)], 1.6, 'ouro', fr); s.tira(T, A, [(50, 284), (48, 330), (56, 372)], 2., 'ouro', fr)
        B = np.stack([abs(x), y], 1); s.forma(T, sdf(B, [(0, 306), (14, 340), (42, 390), (50, 450), (0, 460)]), 'creme', 1-fr); s.tira(T, B, [(44, 280), (22, 288), (0, 316)], 2., 'ouro', 1-fr)
        for p in ([(-16, 446), (-6, 410), (18, 372)], [(6, 448), (12, 418), (32, 392)]): s.listra(T, A, p, 5., 'verm', 1-fr, (.05, 1., .1), .8)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T):
        s.mat(T, 'pano', -.22); a, y = s.na_perna(T); A = np.stack([a*.6, y], 1); s.listra(T, A, [(-46, 650), (-40, 730), (-8, 790), (6, 850)], 9.5, 'lar', None, (.05, .9, .8, .05), .9); s.listra(T, A, [(-50, 700), (-46, 760), (-26, 810)], 8, 'verm', None, (.05, 1., .05), .9)
    def p_bota(s, T): s.mat(T, 'pano', -.2); a, y = s.na_perna(T); A = np.stack([a*.6, y], 1); s.forma(T, sdf(A, [(-6, 846), (18, 880), (0, 916), (-22, 880)]), 'verm'); s.listra(T, A, [(-8, 860), (2, 884), (-6, 906)], 4.5, 'creme', None, (.05, 1., .05), 0)
    def p_pe(s, T):
        s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, np.maximum(abs(X)-9-.16*np.maximum(Y-.3*L, 0), .30*L-Y), 'creme', (T.n[:, 2] > -.1)*1.)
    def p_braco(s, T):
        s.mat(T, 'pano', -.2); k, a = s.no_braco(T); A = np.stack([a*.45, k*100], 1); s.listra(T, A, [(0, 180), (3, 150), (-4, 122)], 9., 'verm', None, (.1, 1., .05), .9); s.listra(T, A, [(4, 172), (6, 150), (2, 132)], 3.4, 'creme', None, (.1, 1., .05), 0)
    def luva_(s, T, a, e): s.risco(T, e+3, 'ouro', 1.8, .8, (e < 0)*1.)
    def p_mao(s, T): s.C['luva'] = s.C['pano']; Pano.p_mao(s, T)
MATERIAIS = ('elmo:tecido bico:laca pena:folha tronco:tronco manga:manga antebraco:pele gola:couro bacia:tecido perna:calca fx:tecido saia:tecido fita:tecido chama:laca asa:seda mao:couro cano:couro pe:couro cruz:couro', 'ouro:ouro creme:laca sola:liso noite:nada verm:tecido')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 7, 16, 30, 44, 56, 66, 78, 92, 115, 180], [e-50*k, e-60*k, e-72*k, e-77*k, e-76*k, e-72*k, e-66*k, e-58*k, e-50*k, e-42*k, e-38*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=34, feminino=14, robusto=26)[M.n])
def capacete(M, P):
    q = Topo(M); W = {'Head': 1.}; b = _B(M)[1]; L = capacho(M, P, _B(M), ('ouro', 3.6))[0]; f = lambda a, dy, z: M.cabeca(a, M.linha(float(b(abs(a)))+dy*q.k), z)
    # bico creme na testa e a barra laranja que sobe para tras
    for s in (1, -1): L.append(laje(f'bico{s}', 'creme', lambda a, y, z, s=s: f(a*s, y, z), [(0, 9), (0, -26), (7, -30), (16, -20), (30, -9), (48, -6), (64, -4), (64, 3), (44, 4), (22, 3), (8, 4)], W, (4, 11, 13), .86, 1.9))
    def pena(nome, C, w, c, fr=(0, -1, .3), mais=None): L.extend(petala(P, nome, [q(*p) for p in C], w, fr, W, lambda T, g: (P.mat(T, c, -.24), mais and mais(T, g)), (.42, .9, 1., .72, .04), .20, 9, 5))
    ris = lambda T, g: P.listra(T, np.stack([g['x'], g['topo']], 1), [(0, 0), (-3, g['L']*.25), (2, g['L']*.42)], 4.4, 'creme', None, (1., .8, .05), 0)
    # penas: da testa para cima e para tras, as do lado se espelham
    pena('pena_m', [(-4, -72, -36), (-12, -108, -26), (-2, -148, 0), (34, -200, 20)], 56, 'verm', (-.2, -1, .4), ris); pena('pena_n', [(-10, -78, -22), (-34, -108, -10), (-42, -140, 10), (-26, -178, 34)], 48, 'pano', (-.5, -1, .3)); pena('pena_o', [(10, -80, -10), (28, -118, 4), (52, -148, 26), (94, -188, 46)], 52, 'pano', (.2, -1, .5))
    for i, (C, w, c) in enumerate((([(16, -76, -26), (42, -98, -4), (74, -114, 28), (116, -152, 54)], 44, 'verm'), ([(30, -70, -6), (54, -84, 18), (78, -92, 46), (108, -106, 74)], 42, 'pano'), ([(34, -62, 4), (54, -66, 28), (76, -60, 56), (92, -40, 80)], 30, 'lar'), ([(20, -84, 14), (32, -96, 44), (44, -92, 80), (52, -70, 112)], 44, 'verm'), ([(30, -50, 30), (42, -46, 58), (50, -30, 84), (56, -4, 100)], 38, 'pano'))): n = len(L); pena(f'pena{i}', C, w, c, (.5, -.6, .6)); q2 = L[n:]; [L.append(p) for p in [e for a in q2 for e in [a.espelho(a.nome+'_e')]]]; [setattr(p, 'V', p.V+np.array([2*M.cab.X0, 0, 0])) for p in L[-len(q2):]]
    L.extend(petala(P, 'pena_t', [q(0, -86, 10), q(0, -98, 48), q(0, -80, 92), q(0, -44, 122)], 50, [0, .4, 1], W, liso(P, 'pano'), (.42, .9, 1., .72, .04), .2, 9, 5))
    dois(M, L, petala(P, 'pena_c', [q(44, -30, 4), q(54, -32, 20), q(64, -40, 38), q(74, -60, 54)], 20, [.6, -1, 0], W, liso(P, 'creme'), (.7, 1., .8, .5, .04), .16, 6, 5)); return L
def _asa(M, P, L, ch):
    """asa de morcego que sai das costas: tres varetas de osso dourado e pano em gomos vermelhos, roxos, creme e laranja"""
    R = P.R; r = R.r; k = r**.8; yb = R.f(-34, 300, 4, True)[1]; ex = (abs(M.p('RightUpperArm')[0])-70)*.7; q = lambda x, y, d=0: np.array([-(ex+x*k), yb+(10+d)*k, R.Z(300)+(300-y)*k])
    a0 = q(24, 334); no = q(64, 290, 8); topo = q(118, 254, 30); g1 = q(158, 232, 40); m3 = q(182, 372, 40); m4 = q(132, 436, 26); m5 = q(66, 372, 8); B = [(g1, q(140, 304, 38)), (q(140, 304, 38), m3), (m3, q(142, 384, 32)), (q(142, 384, 32), m4), (m4, q(100, 384, 16)), (q(100, 384, 16), m5)]; G_ = []
    for a, b in B: G_ += [a*(1-t)+b*t+(UP*0) for t in (0, .34, .67)]
    G_.append(m5); H = [no*(1-t)+a0*t for t in np.interp(np.arange(19), [0, 13, 18], [0, .1, 1.])]; Q = [[a*(1-u)+b*u+np.array([0, 9*k*np.sin(np.pi*u), 0]) for u in np.linspace(.03, 1, 6)] for a, b in zip(H, G_)]; m2 = m3
    def f(T, g):
        P.mat(T, 'pano', -9.); v = g['v']*6; u = g['u']; h = 34*np.maximum(u, .12)
        for c, v0, v1 in (('verm', .45, 1.15), ('creme', 1.62, 2.0), ('verm', 2.55, 3.35), ('creme', 3.9, 4.35)): T.tinta(P.C[c][0], np.maximum(v0-v, v-v1)*h)
        d = (1-u)*2*g['h']-(12+15*abs(np.sin(v*np.pi/2)))*np.clip((v-1.2)*2, 0, 1)*r; T.tinta(TINTA, d-.8, (v > 1.2)*1.); T.tinta(P.C['lar'][0], d, (v > 1.2)*1.)
    par(L, lamina(P, 'asa', Q, [0, 1, 0], ch, f, dens=1.5)); par(L, cano('asa_v0', 'ouro', linha([a0, no, topo, g1], 9), np.linspace(7, 4.6, 9)*k, np.linspace(7, 4.6, 9)*k, [0, 1, 0], 7, ch)); par(L, cano('asa_v1', 'ouro', linha([no, (no+m2)/2+UP*12*k, m3], 8), np.linspace(5.4, 2, 8)*k, np.linspace(5.4, 2, 8)*k, [0, 1, 0], 6, ch)); par(L, cano('asa_v2', 'ouro', linha([no, (no+m4)/2+np.array([-6, 0, 6])*k, m4], 8), np.linspace(4.6, 1.6, 8)*k, np.linspace(4.6, 1.6, 8)*k, [0, 1, 0], 6, ch)); par(L, [bola('asa_n0', 'ouro', no, 12.5*k, ch, 11), bola('asa_n1', 'ouro', a0, 10*k, ch, 10), no_('asa_n2', 'ouro', no*.42+topo*.58, topo-no, 6.4*k, 5*k, ch)])
def peitoral(M, P):
    R = P.R; r = R.r; ch = {'Chest': 1.}; L = camisa(M, P, 'camisa', None, 0., 3, 'manga', 4.); par(L, antebraco(M, .20)); L += gola(M, P, 8, 20, 13); Wt = w_ombro(M, .75, 1.4, .3); o = Ombro(M); X = abs(o.o[0])
    for i, a in enumerate((0, 50, -46)): b0 = np.array([-X*.70, o.o[1]-np.sin(G(a))*20*r, o.o[2]+17*r]); m2 = M.braco(.22, a, 8*r); par(L, petala(P, f'pena_m{i}', [b0, M.braco(.05, a, 9*r), m2, M.braco(.40, a, 13*r)], 54*r, m2-M.braco(.22, a+180, 0), o.W, bordo(P, 'pano', 'ouro' if i else 'creme', 3.6 if i else 5.), (.6, .95, 1., .86, .34), .2, 7, 5, 'pano'))
    # faixa cruzada em relevo e a tira escura da cava
    L.append(cinta(M, P, 'fx_a', 'pano', [(30, 274, 3), (8, 298, 4), (-26, 330, 4), (-56, 362, 4), (-84, 392, 4), (-120, 416, 3)], 12, Wt, .2, 20)); L.append(cinta(M, P, 'fx_b', 'pano', [(-30, 270, 2), (-12, 284, 3), (4, 296, 3)], 9, Wt, .2, 10)); _asa(M, P, L, ch); return L
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = calcao(M, P, 'perna', [(585, 2), (640, 5), (700, 8), (724, 7), (760, 9), (800, 7), (840, 5), (870, 3)], 1.5, 1.4); S = Cone(M, P, [(430, 4, 4), (500, 10, 8), (600, 22, 14), (680, 30, 18)]); WF = w_frente(M, 60); H = {'Hips': 1.}
    # panos torcidos: de cada lado, tres por cima do outro
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        q = lambda C: [(vi(a), y) for a, y in C]
        par(L, painel(M, P, S, f'saia_a{f}', q([(6, 452), (18, 530), (34, 590), (52, 650)]), q([(92, 452), (92, 520), (80, 590), (54, 650)]), 1, W, bordo(P, 'pano', 'lar', 9, None, lambda g: np.minimum(g['u']*2*g['h'], g['fim'])), 7, 8))
        par(L, painel(M, P, S, f'saia_b{f}', q([(4, 448), (28, 500), (58, 560), (84, 612)]), q([(60, 448), (74, 492), (86, 550), (86, 612)]), 6, W, liso(P, 'creme'), 6, 7)); par(L, painel(M, P, S, f'saia_c{f}', q([(38, 444), (60, 480), (80, 524), (91, 560)]), q([(92, 444), (92, 474), (92, 520), (92, 560)]), 10, W, liso(P, 'creme'), 5, 6))
        z = 0 if f == 'f' else 180; w = WF if z == 0 else W; L += painel(M, P, S, f'saia_d{f}', [(z-16, 446), (z-8, 520), (z+8, 600), (z+22.6, 636)], [(z+14, 446), (z+26, 520), (z+28, 600), (z+23.4, 636)], 12, w, liso(P, 'verm'), 6, 8); L += painel(M, P, S, f'saia_e{f}', [(z-14, 446), (z-20, 510), (z-22.4, 588)], [(z+6, 446), (z-4, 510), (z-21.6, 588)], 9, w, liso(P, 'creme'), 5, 7)
    # faixa em tres voltas e a argola
    for i, (y, e, rb) in enumerate(((440, 12, 9), (453, 14, 10), (467, 13, 8.5))): C = np.array([S(y+3*np.sin(G(a*2+i*70)), a, e*r) for a in np.arange(0, 360, 14.4)]); L.append(aro(f'fx{i}', 'verm' if i else 'pano', C, 4.4*r, rb*r, fora_de(C), W, 8))
    for z, s in ((0, -1), (180, 1)): c = S(455, z, 25*r); ar, _, _ = roda(f'argola{z}', 'ouro', c, [0, s, .06], UP, 17*r, 5.6*r, H, 20); L.append(ar); L.append(bola(f'arg_n{z}', 'verm', c-np.array([0, s*5*r, 0]), 13*r, H, 10))
    # fitas longas com a ponta de chama
    k = r; B = lambda x, y, d: np.array([-x*k, S(560, 180)[1]*.25+S(560, 90)[1]*.75+d*k, R.Z(y)]); xa = abs(S(480, 90, 12*r)[0])/k; Cf = [np.array([-xa*k*.96, S(470, 112, 12*r)[1], R.Z(474)]), B(xa+10, 556, 34), B(xa+66, 628, 52), B(xa+108, 712, 58), B(xa+100, 780, 52), B(xa+62, 808, 44)]; C = linha(Cf, 15); T = norma(np.gradient(C, axis=0)); fr = np.array([-.35, -1., .15]); S_ = norma(np.cross(T, fr)); w = 21*k*np.interp(np.linspace(0, 1, 15), [0, .2, .6, .9, 1], [.7, 1., 1.05, .8, .55]); Q = [[c+s_*x*q for x in (-1, -.33, .33, 1)] for c, s_, q in zip(C, S_, w)]; par(L, lamina(P, 'fita', Q, fr, W, liso(P, 'verm'), dens=1.5)); p = C[-1]
    par(L, petala(P, 'chama', [p+np.array([12, 0, -2])*k, p+np.array([-10, -2, -24])*k, p+np.array([-6, 0, -58])*k, p+np.array([22, 2, -96])*k], 38*k, fr, W, lambda T, g: (P.mat(T, 'lar', -.3), P.listra(T, np.stack([g['x'], g['v']*100], 1), [(2, 8), (-5, 36), (5, 62), (0, 92)], 7.5, 'ama', None, (.2, 1., .8, .05), 0)), (.5, 1., .95, .55, .03), .2, 9, 5)); par(L, petala(P, 'chama_b', [p+np.array([6, 0, -8])*k, p+np.array([-2, 0, 16])*k, p+np.array([-12, 0, 36])*k, p+np.array([-6, 0, 58])*k], 25*k, fr, W, liso(P, 'lar'), (.9, .9, .7, .4, .03), .2, 7, 4))
    par(L, faixa(M, 'espiral', 'creme', [(R.Y(640), 250), (R.Y(676), 266), (R.Y(708), 292), (R.Y(732), 326), (R.Y(746), 362)], 9*r*np.interp(np.linspace(0, 1, 13), [0, .3, .7, 1], [.1, 1., .9, .1]), M.w_perna, 10*r, .34, 13)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'mao', 'braco', .20, 5., 4.2); par(L, l.aro('boca', 'ouro', .24, 4.4*g, 4.*g, 5.)); par(L, l.aro_m('punho', 'ouro', -2, 6.6*g, 5.6*g, 3.2)); c = lambda T, g_: P.mat(T, 'creme', -.24)
    for i, (a, da, p, w) in enumerate(((10, 0, [(.92, 5), (.62, 8), (.30, 14), (-.20, 24)], 21), (-34, 0, [(.98, 5), (.80, 8), (.58, 12), (.28, 22)], 19))): par(L, lamina_braco(P, l, f'fio{i}', a, [(k, e*g) for k, e in p], w*g, l.W, c, (.30, .75, 1., .72, .04)))
    par(L, l.aro('meio', 'ouro', .72, 3.6*g, 3.4*g, 5.)); return L
def botas(M, P):
    dy = lambda a: 12*max(np.cos(G(a)), 0)**3-9*np.sin(G(a))**2; b, L, y0, yn = bota_(M, P, 818, 'sola', cano_=((0, 6.), (.35, 4.4), (1., 4.2)), dy=dy); r = P.R.r; WL = M.w_perna; par(L, b.aro('boca', 'creme', y0, 5.6*r, 4.6*r, 6.5*r, dy))
    for i, v in enumerate((1, -1)): par(L, faixa(M, f'cruz{i}', 'creme', [(y, v*a) for y, a in ((y0+4, -62), (y0+26, -22), (y0+46, 14), (y0+66, 60), (y0+80, 110), (y0+84, 170))], 7.4*r, WL, (6.4+1.4*i)*r))
    par(L, b.aro('torn', 'creme', yn-6, 7.4*r, 4.6*r, 5.6*r, lambda a: 12*max(np.cos(G(a)), 0)**2)); return L
ESCONDE = {}
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
