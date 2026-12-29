"""Set Runalce, pela prancha refs/mage-10/09-*: mascara de osso com galhada, luas de asa presas por correntes, juba e barba de mechas, capa-manga verde com galhos claros, cinto de galhos de prata e cascos."""
from mage import *
COR = dict(pano=('294A41', '14291F', '4C7A6A'), elmo=('294A41', '14291F', '4C7A6A'), creme=('F8EBDC', 'C5AFA0', 'FFFFFF'), folha=('367F64', '1F5642', '62B494'), roxo=('4F3558', '2E1D36', '7E5C8A'), lilas=('5B4A7B', '372B52', '8E7CB4'), prata=('D8D2DC', '948C9E', 'FFFFFF'), mao=('EDE4F2', 'B8A8C4', 'FFFFFF'), ouro=('C89A4A', '7E5A20', 'F4DC9C'), gola=('294A41', '14291F', '4C7A6A'), sola=('D8D2DC', '948C9E', 'FFFFFF'), noite=('14291F', '0A1711', '294A41'))
def galho(P, T, X, L, k=1., g=1.6):
    """galhada pintada: L = [(pontos, largura)]"""
    for ink in (.9, 0):
        for C, w in L: P.listra(T, X, np.asarray(C, float)*k, w*g, 'creme', None, (.7, 1., .85, .55, .06), ink)
class Pinta(Mage):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14)
    def p_camisa(s, T): s.mat(T, 'pano', -.22); A, fr = s.tronco(T); s.risco(T, abs(A[:, 0])-24, 'pano', 0, .8)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'roxo', -.22)
    def p_bota(s, T): s.mat(T, 'prata', -.2); a, y = s.na_perna(T); s.forma(T, np.maximum((abs(a)-42)*.6, (y-896)*-.6-6), 'roxo'); s.tira(T, np.stack([abs(a)*.62, y], 1), [(0, 912), (20, 884), (44, 870)], 5, 'prata')
    def p_pe(s, T): s.mat(T, 'prata', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, sdf(np.stack([abs(X), Y/L*100], 1), [(0, 40), (16, 52), (22, 76), (10, 100), (-4, 100)]), 'roxo')
    def p_braco(s, T): s.mat(T, 'prata', -.2); k, a = s.no_braco(T); s.risco(T, a*.4-20*(k-.9), 'prata', 0, .8)
    def p_mao(s, T): s._mao = ('mao', 'mao', None); Dobra.p_mao(s, T)
MATERIAIS = ('osso:laca juba:laca barba:laca tronco:tronco manga:manga gola:couro bacia:tecido perna:calca saia:tecido manto:tecido sino:tecido fita:seda asa:laca mao:couro cano:metal pe:couro casco:couro', 'ouro:ouro prata:metal creme:laca lilas:laca noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 10, 24, 38, 50, 60, 70, 84, 100, 130, 180], [e-34*k, e-44*k, e-55*k, e-55*k, e-46*k, e-36*k, e-28*k, e-14*k, e+4*k, e+10*k, e+10*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=32, feminino=14, robusto=26)[M.n], 0., 90)
def capacete(M, P):
    q = Topo(M); f = q.f; L = capacho(M, P, _B(M), ('creme', 4.6))[0]; b = _B(M)[1]; bb = lambda a: (float(b(abs(a)))-q.e)/q.k; s_ = q.sup; cr = liso(P, 'creme'); vd = liso(P, 'pano'); fo = liso(P, 'folha')
    # mascara de osso
    L += petala(P, 'osso_m', [q(0, -48, -68*f), q(0, -74, -70*f), q(0, -96, -60*f), q(0, -122, -48*f)], 34*f, [0, -1, .3], H1, lambda T, g: (cr(T, g), P.risco(T, g['x'], 'creme', 0)), (.10, .9, 1., .6, .04), .3, 9, 5)
    for i, (C, w) in enumerate((([(2, bb(2)+4, 10), (16, bb(16)-8, 15), (34, bb(34)-12, 16), (56, bb(56)-14, 26)], 34), ([(12, -62, 11), (24, -78, 16), (40, -92, 18), (62, -104, 32)], 34), ([(34, bb(34)+1, 9), (52, bb(52)-4, 15), (70, bb(70)-10, 20), (88, -50, 40)], 30), ([(54, bb(54)+4, 8), (66, -28, 15), (78, -20, 22), (92, -24, 40)], 26))): dois(M, L, petala(P, f'osso{i}', [s_(*p) for p in C], w*f, norma(s_(C[1][0], C[1][1], 30)-s_(C[1][0], C[1][1], 0)), H1, cr, (.6, 1., .95, .6, .04), .2, 8, 5))
    # galhada
    for i, (C, w, fm) in enumerate((([(26, -62, -34), (44, -84, -30), (62, -100, -24), (92, -114, -18), (120, -142, -14), (122, -172, -12), (98, -194, -12), (56, -204, -14)], 11.5, (.9, 1., 1., 1.1, 1.05, .9, .6, .04)), ([(56, -96, -26), (44, -112, -26), (32, -126, -24), (34, -144, -22), (46, -154, -20)], 8, (1., .95, .8, .5, .04)), ([(88, -112, -19), (112, -114, -16), (132, -118, -12), (152, -116, -8)], 8.4, (1.1, .9, .6, .04)), ([(116, -136, -14), (130, -142, -12), (144, -152, -10), (150, -168, -8)], 8, (1.1, .9, .6, .04)), ([(122, -166, -12), (136, -174, -10), (142, -188, -8)], 7, (1.1, .7, .04)), ([(104, -190, -12), (88, -182, -12), (76, -168, -12)], 6.6, (1.1, .7, .04)), ([(74, -106, -22), (84, -124, -20), (86, -142, -18)], 6.6, (1.1, .7, .04)))): dois(M, L, [chifre(f'osso_g{i}', 'creme', [q(x, y, d*f) for x, y, d in C], w*f, H1, fm, 18 if i == 0 else 9, 9)])
    # luas de asa e correntes
    A = linha([(146, -152), (178, -150), (208, -134), (224, -106), (220, -66), (206, -20)], 13); BB = np.concatenate([linha(k, n_)[:-1] for k, n_ in (([(146, -152), (160, -138), (152, -106)], 5), ([(152, -106), (170, -120), (184, -112)], 4), ([(184, -112), (192, -96), (196, -64), (206, -20)], 6))]+[np.array([(206, -20)])])
    def ls(T, g): P.mat(T, 'lilas', -.4); X = np.stack([abs(T.P[:, 0]-q.c[0])/f, (q(0, 0)[2]-T.P[:, 2])/q.k], 1); P.forma(T, lua(X, (196, -124), 21, -8, -8, 18), 'creme'); T.tinta(TINTA, g['fim']-1.6)
    for s in (1, -1):
        L += tela(P, f'asa{s}', [[q(s*(a+(b-a)*v)[0], (a+(b-a)*v)[1], (-6+4*np.sin(np.pi*v)*-1)*f) for a, b in zip(A, BB)] for v in np.linspace(0, 1, 6)], H1, ls, None, 1.9); L += petala(P, f'asa_p{s}', [q(s*x, y, -6*f) for x, y in ((214, -132), (228, -122), (238, -104), (244, -78))], 26*f, FR, H1, liso(P, 'lilas'), (1., .9, .6, .3, .04), .1, 6, 5); L.append(cano(f'asa_o{s}', 'lilas', np.array([q(s*x, y, -6*f) for x, y in A]), 3.4*f, 3.4*f, FR, 7, H1))
        for j, (p0, p1, h) in enumerate((((100, -112, -20), (150, -120, -6), 22), ((126, -114, -14), (176, -108, -6), 18), ((64, -92, -28), (104, -110, -18), 16))): p0, p1 = np.array(p0, float), np.array(p1, float); X = [q(s*p[0], p[1]+h*4*t*(1-t), p[2]*f-6*f) for t in np.linspace(0, 1, 7) for p in [p0+(p1-p0)*t]]; L.append(tranca(f'corrente{s}{j}', 'ouro', linha(X, 24), 3.*f, H1, 8, 1.5, 6)); L += [bola(f'corrente_b{s}{j}{i}', 'ouro', X[k], 5.4*f, H1, 8) for i, k in enumerate((0, -1))]
    # juba
    for i, (C, w) in enumerate((([(44, -84, -20), (58, -98, -10), (74, -104, 2), (92, -104, 16)], 26), ([(54, -60, -10), (72, -66, 0), (90, -66, 12), (108, -56, 26)], 28), ([(58, -40, -6), (76, -38, 6), (92, -30, 18), (106, -14, 30)], 28), ([(56, -18, -2), (72, -8, 10), (86, 6, 20), (98, 26, 30)], 28), ([(52, 4, 2), (64, 20, 12), (74, 36, 22), (84, 56, 32)], 28), ([(44, 14, 8), (50, 34, 20), (54, 52, 28), (62, 72, 36)], 28))): dois(M, L, petala(P, f'juba{i}', [q(x, y, d*f) for x, y, d in C], w*f, [.35, -1, .2], H1, vd if i % 2 else fo if i == 2 else vd, (.7, 1., .95, .6, .04), .26, 7, 5))
    for j, (dy, h) in enumerate(((-86, 48), (-56, 52), (-26, 52), (0, 56))):
        for i, x in enumerate((-36, -12, 12, 36) if j % 2 else (-46, -24, 0, 24, 46)): z = np.sqrt(max(1-(x/64)**2, .1)); t = (58 if j else 42)*z+8; L += petala(P, f'juba_t{j}{i}', [q(x, dy-8, (t-10)*f), q(x*1.12, dy+h*.25, (t+6)*f), q(x*1.22, dy+h*.7, (t+13)*f), q(x*1.34, dy+h*1.15, (t+28)*f)], 34*f, [x*.012, 1, .1], H1, fo if (i+j) % 4 == 1 else vd, (.7, 1., .95, .6, .04), .24, 6, 5)
    rosto_(M, L, q, 'prata', [(62, -28), (76, -30), (90, -14), (86, 14), (76, 36), (60, 50), (62, 26), (68, 0)], 6., None); return L
def peitoral(M, P):
    L = [p for p in tronco_(M, P, (14, 28, 13.)) if p.nome != 'beira_gola']; R = P.R; r = R.r; T3 = no_tronco(P); o = Ombro(M); wo = w_ombro(M); sj = capa_base(M, P, lambda a: 356, lambda a: .85, 9.); cr = lambda T, g: (P.mat(T, 'creme', -.24), T.tinta(P.C['creme'][1], np.maximum(abs(g['x']-g['h']*.35*np.sin(g['v']*6))-.9, g['v']-.86)), T.tinta(TINTA, g['d']-1.3)); vd = liso(P, 'pano'); fo = liso(P, 'folha')
    # capa-manga verde, de galhos claros, forro creme
    b = lambda a: .98+.52*np.exp(-((a+8)/46)**2)+.08*np.cos(G(a*2))
    def mg(T, g): P.mat(T, 'pano', -.24); T.tinta(P.C['pano'][1], abs(np.mod(g['u']*7, 1)-.5)*30-1.4); X = np.stack([g['a'], g['v']*150], 1); [galho(P, T, X-[x0, 0], [([(-34, 138), (-8, 104), (6, 72), (22, 34)], 13), ([(-8, 104), (14, 100), (34, 84)], 10), ([(6, 74), (-12, 62), (-18, 42)], 10), ([(-20, 118), (-36, 104), (-42, 84)], 9)], 1., 1.) for x0 in (0, 92, -92, 180, -180)]; P.forma(T, g['fim']-15-5*np.sin(g['u']*40), 'creme'); T.tinta(TINTA, g['fim']-1.4)
    q, s_ = sino(M, P, 'sino', .10, b, [(0, 6), (.3, 13), (.7, 22), (1, 28)], lambda a: 38*max(np.cos(G(a)), 0)**1.1+22*abs(np.sin(G(a))), mg, 'creme', 33, 11, amp=4., ondas=6); par(L, q)
    # penas verdes do ombro
    for i, (a, v, w) in enumerate(((58, 1.30, 38), (82, 1.52, 42), (106, 1.50, 42), (130, 1.36, 40))): par(L, pena_ombro(P, sj, f'juba_a{i}', -a, .30, v, w, 16, 38, wo, fo if i % 2 else vd, da=-6, sobe=6))
    # gola de mechas
    for i, (a, v, w, sb) in enumerate(((28, .92, 34, 6), (50, 1.02, 38, 20), (74, 1.10, 40, 26), (100, 1.08, 40, 24), (128, 1.02, 38, 18), (156, 1.0, 38, 8))): par(L, pena_ombro(P, sj, f'barba_a{i}', -a, .10, v, w, 22, 50, wo, cr, da=-8 if i % 2 else 6, sobe=sb))
    for i, (a, h, u) in enumerate(((36, 12, 30), (62, 20, 44), (90, 24, 50), (120, 22, 44), (150, 20, 36))): b0 = sj(-a, .02, 6); d = np.array([-np.sin(G(a)), -np.cos(G(a)), 0]); par(L, petala(P, f'barba_g{i}', [b0-UP*8*r, b0+d*u*.35*r+UP*h*.6*r, b0+d*u*.8*r+UP*h*.8*r, b0+d*u*1.25*r+UP*h*.4*r], 36*r, UP*.8-d*.5, wo, cr, (.8, 1., .95, .6, .04), .24, 6, 5))
    # barba comprida na frente e nas costas
    for z, Tq, fr in (('f', T3, FR), ('t', lambda x, y, e: R.f(x, y, e*r, True), np.array([0, 1., 0]))):
        for i, (x0, y0, x1, y1, w, e, s) in enumerate(((-34, 296, -52, 372, 30, 10, 1), (34, 296, 50, 366, 30, 10, -1), (-22, 296, -30, 398, 32, 13, -1), (24, 296, 30, 404, 32, 13, 1), (-8, 294, -10, 420, 34, 17, 1), (12, 294, 8, 436, 34, 19, -1), (0, 290, -2, 378, 34, 24, 1), (-20, 290, -24, 350, 30, 21, -1), (20, 290, 26, 346, 30, 21, 1))): C = [Tq(x0+(x1-x0)*t+s*9*np.sin(t*5.6), y0+(y1-y0)*t, e+5*np.sin(np.pi*t)+3) for t in np.linspace(0, 1, 6)]; L += petala(P, f'barba_{z}{i}', C, w*r, fr, CH, cr, (.7, 1., .95, .85, .55, .04), .26, 10, 5)
    # fitas soltas
    QM = Quadro(M, P, y=o.o[1]); fv = lambda T, g: (P.mat(T, 'folha', -.24), T.tinta(P.C['folha'][1], (g['v']-.42)*(.70-g['v'])*-90), T.tinta(TINTA, g['lado']-1.2)); par(L, fitaf(P, 'fita', [QM(x, y, d) for x, y, d in ((92, 306, 30), (124, 326, 38), (166, 372, 44), (194, 440, 46), (190, 506, 46), (196, 556, 48), (222, 604, 50))], 26*r, CH, fv, (0, 20, 60, 20, -20), nv=20, perfil=(.5, .9, 1., 1., .8, .03)))
    return L+punho(M, 'roxo', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_vestido(M, V); WS = W; L = pernas(M, 'perna'); S = Cone(M, P, [(430, 4, 4), (500, 26, 18), (600, 56, 36), (740, 98, 58), (900, 138, 78)])
    # saia pregueada fechada e estola de pontas
    for i in range(4): a0 = 90*i+45; L += painel(M, P, S, f'saia_r{i}', [(a0, y) for y in (456, 600, 740, 886)], [(a0+90, y) for y in (456, 600, 740, 886)], -2, W, pregas(P, 'roxo', 8), 17, 9, tras='noite', barra=lambda u: 5*np.sin(u*40))
    for z, fn in ((0, 'f'), (180, 't')):
        def es(T, g): P.mat(T, 'roxo', -.3); X = np.stack([abs(g['x']), g['v']*g['L']], 1); H = g['L']; [P.tira(T, X, [(0, y+26), (14, y), (30, y-22)], 5, 'creme') for y in (H*.22, H*.38)]; T.tinta(P.C['roxo'][2], abs(abs(g['x'])-g['h']*.5)-1.); P.forma(T, g['d']-5.4, 'creme'); T.tinta(TINTA, g['d']-1.3)
        L += painel(M, P, S, f'saia_m{fn}', [(z-9, 450), (z-11, 600), (z-12, 760), (z-12, 820), (z-.4, 878)], [(z+9, 450), (z+11, 600), (z+12, 760), (z+12, 820), (z+.4, 878)], 3, W, es, 9, 13, tras='roxo')
    def mt(ft):
        def f(T, g0):
            g = g0 if not ft else dict(g0, u=1-g0['u'], x=-g0['x']); P.mat(T, 'pano', -.24); T.tinta(P.C['pano'][1], abs(np.mod(g['u']*4+.2, 1)-.5)*g['h']*.5-1.4); X = np.stack([g['u']*2*np.maximum(g['h'], 24), g['v']*g['L']], 1)
            galho(P, T, X, [([(6, 330), (28, 270), (36, 200), (66, 130), (74, 70)], 10), ([(36, 206), (18, 180), (16, 146)], 7), ([(56, 150), (40, 116), (42, 84)], 7), ([(30, 262), (58, 238), (72, 204)], 7), ([(68, 124), (92, 104), (104, 74)], 6), ([(96, 380), (108, 300), (128, 240), (130, 180)], 10), ([(108, 304), (92, 280), (90, 250)], 7), ([(124, 250), (146, 224), (152, 190)], 7), ([(24, 400), (60, 360), (84, 300)], 8), ([(52, 368), (48, 336), (58, 312)], 6)]); e = np.minimum(g['u']*2*g['h']-9-7*np.sin(g['v']*17), g['fim']-6); P.forma(T, e, 'creme'); T.tinta(TINTA, g['d']-1.4)
        return f
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; q = lambda C: [(vi(a), y) for a, y in C]; pn = lambda nm, E, D, e, p, nu=8, nv=11, tr='creme': par(L, painel(M, P, S, nm+f, *((q(E), q(D)) if not ft else (q(D), q(E))), e-3*ft, WS, p, nu, nv, tras=tr))
        E = [(12, 450), (17, 560), (24, 680), (38, 800), (62, 906)] if not ft else [(1, 450), (2, 580), (8, 700), (26, 800), (58, 892)]; pn('manto_a', E, [(97, 450), (97, 560), (97, 680), (97, 800), (90, 910)], 11, mt(ft), 12, 14)
        pn('manto_f', [(12, 470), (15, 620), (20, 760), (30, 858)], [(44, 470), (46, 620), (46, 760), (33, 862)], 6, sombra(P, 'creme', 16.), 7, 10)
    # galhos de prata na cintura
    pr = lambda n, pts, w, fm=(.05, .8, 1., 1., .8, .05): chifre(n, 'prata', [S(y, a, e*r) for a, y, e in pts], w*r, HP, fm, 20, 8)
    for z, fn in ((0, 'f'), (180, 't')): L += [pr(f'cinto_a{fn}', [(z-66, 432, 18), (z-34, 448, 20), (z-6, 462, 22), (z+22, 480, 24), (z+44, 506, 26)], 6), pr(f'cinto_b{fn}', [(z+66, 430, 18), (z+34, 440, 22), (z+4, 452, 27), (z-24, 476, 24), (z-46, 504, 26)], 6), pr(f'cinto_c{fn}', [(z-72, 452, 18), (z-34, 436, 24), (z, 440, 30), (z+30, 428, 24), (z+54, 408, 22)], 5.4), pr(f'cinto_d{fn}', [(z-20, 440, 25), (z-34, 422, 24), (z-38, 406, 22)], 4.6, (1., .8, .05)), pr(f'cinto_e{fn}', [(z+18, 470, 25), (z+34, 466, 25), (z+48, 452, 23)], 4.6, (1., .8, .05))]
    for j, y in enumerate((438, 452)): L.append(aro(f'cinto{j}', 'prata', np.array([S(y+5*np.sin(G(a*3+j*120)), a, 13*r) for a in np.arange(0, 360, 12)]), 5*r, 4.6*r, UP, WS, 7))
    par(L, perna_ate(M, P, 'perna', 812, 880)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'mao', 'braco', .40, 5., 4.); placa_b(P, l, L, 'placa', 'prata', [(-84, .56), (-20, .30), (0, .16), (20, .34), (84, .56), (74, .92), (0, .98), (-74, .92)], 6., 4., None, None, 2., g); par(L, l.aro_m('punho', 'prata', -4, 7*g, 5.4*g, 5.)); return L
def botas(M, P):
    dy = lambda a: -14*max(np.cos(G(a)), 0)**3+10*abs(np.sin(G(a))); b, L, y0, yn = bota_(M, P, 856, 'sola', 2., 17, ((0, 7.), (.4, 4.4), (1., 5.)), dy, bico=6); r = P.R.r; par(L, b.aro('torn', 'prata', yn-10*r, 7*r, 5*r, 7*r, lambda a: 16*np.cos(G(a)))); coroa_perna(P, M, L, 'placa_p', 'prata', 906, 846, 34, 8, 19, 2, -90); dedos_(M, P, b, L, 'casco', 2, 19, 18, 34, 14, 'casco', 4); ponto(P, 'casco', lambda T, g=None: P.mat(T, 'roxo', -.2)); return L
TEX = dict(peitoral=1536, calca=1536)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
