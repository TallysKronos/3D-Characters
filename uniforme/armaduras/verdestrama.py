"""Set Verdestrama, pela prancha refs/mage-10/03-*: tiara de petalas com antenas de folha, asas de borboleta listradas, broche de bagas, mangas de petala, saia de folhas com pingentes de cristal e botas de botao de flor."""
from mage import *
COR = dict(pano=('2B6A20', '143F12', '4C9434'), elmo=('FDF5C6', 'DCCB8C', 'FFFFFF'), creme=('FDF5C6', 'E0D08E', 'FFFFFF'), lima=('AEDB1C', '6FAE10', 'DDF56A'), folha=('72B710', '3F7F0C', 'AEE048'), ouro=('F6C02E', 'BE8414', 'FFEC9C'), verm=('E8262C', '9E1118', 'FF8C7C'), gema=('2E9A34', '14601C', '9CEB7C'), gola=('2B6A20', '143F12', '4C9434'), sola=('F6C02E', 'BE8414', 'FFEC9C'), noite=('1B4A14', '103008', '2B6A20'))
def raiada(P, n=2.4, t=.42, fase=.0, inc=.7, borda=None, w=3.):
    """petala creme com ondas verde-lima ao comprido"""
    def f(T, g):
        P.mat(T, 'creme', -.24); u = (g['u']-.5)*n+fase+inc*np.sin(g['v']*3.1+.4)*.6; d = (abs(np.mod(u, 1)-.5)-t/2*(.35+1.1*np.sin(np.pi*np.clip(g['v'], 0, 1))))*2*g['h']/n; T.tinta(P.C['folha'][0], d-1.); T.tinta(P.C['lima'][0], d); T.tinta(TINTA, g['d']-1.3)
        if borda: e = g['d']-w; T.tinta(TINTA, e-.9); T.tinta(P.C[borda][0], e)
    return f
def folh(P, c='lima'): return lambda T, g: (P.mat(T, c, -.24), T.tinta(P.C[c][1], g['x']), T.tinta(TINTA, g['d']-1.3))
class Pinta(Mage):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14)
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.forma(T, sdf(B, [(0, 330), (9, 340), (6, 390), (0, 440)]), 'lima', fr); s.listra(T, B, [(20, 322), (14, 380), (4, 440)], 3.4, 'creme', fr, (.5, 1., .3)); s.listra(T, B, [(62, 330), (40, 372), (20, 440)], 4.4, 'creme', fr, (.4, 1., .5)); s.listra(T, B, [(66, 390), (48, 412), (34, 446)], 3., 'lima', fr)
        o = 1-fr; s.forma(T, sdf(B, [(0, 330), (52, 292), (62, 300), (40, 352), (0, 408)]), 'creme', o); s.listra(T, B, [(56, 300), (30, 340), (0, 372)], 5., 'lima', o, (.5, 1., .6)); s.forma(T, sdf(B, [(0, 322), (12, 300), (20, 296), (0, 346)]), 'pano', o)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T):
        s.mat(T, 'pano', -.22); a, y = s.na_perna(T); A = np.stack([a*.62, y], 1)
        for C in ([(-30, 650), (-6, 740), (4, 800), (-2, 880)], [(34, 690), (22, 740), (2, 790)], [(-40, 760), (-20, 800), (0, 850)], [(40, 780), (24, 820), (2, 868)], [(80, 660), (96, 760), (108, 870)], [(-84, 680), (-100, 770), (-108, 860)]): s.listra(T, A, C, 3.8, 'creme', None, (.3, 1., .7))
    def p_bota(s, T): s.mat(T, 'pano', -.2)
    def p_pe(s, T): s.mat(T, 'pano', -.2)
    def p_braco(s, T): s.mat(T, 'pano', -.2); k, a = s.no_braco(T); A = np.stack([np.mod(a+k*200, 360)*.5, (k-1)*100], 1); s.risco(T, abs(A[:, 0]-90)-0, 'lima', 2.2, .8)
    def p_mao(s, T): s._mao = ('pano', 'pano', None); Dobra.p_mao(s, T)
MATERIAIS = ('tiara:laca asa:seda tronco:tronco manga:manga gola:couro bacia:tecido perna:calca saia:folha petala:folha sino:folha mao:couro cano:couro pe:couro', 'ouro:ouro creme:laca lima:folha folha:folha gema:gema verm:laca noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 10, 24, 38, 50, 60, 70, 84, 100, 130, 180], [e-42*k, e-50*k, e-60*k, e-60*k, e-52*k, e-42*k, e-36*k, e-30*k, e-28*k, e-28*k, e-28*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=32, feminino=14, robusto=26)[M.n], 0., 62)
def capacete(M, P):
    q = Topo(M); f = q.f; L = capacho(M, P, _B(M), ('ouro', 3.6))[0]; b = _B(M)[1]; bb = lambda a: (float(b(abs(a)))-q.e)/q.k; s_ = q.sup
    # petalas creme e folhas deitadas para tras, da testa ate a nuca
    for i, (C, w, c) in enumerate((([(3, bb(3)+3, 9), (18, bb(18)-10, 13), (40, -80, 17), (66, -86, 30)], 34, 'creme'), ([(26, bb(26)+1, 9), (48, -66, 14), (68, -66, 20), (88, -72, 40)], 30, 'creme'), ([(52, bb(52)+2, 9), (66, -50, 14), (84, -46, 22), (100, -50, 42)], 26, 'creme'), ([(64, bb(64)+4, 8), (78, -22, 14), (94, -16, 22), (108, -16, 36)], 24, 'folha'), ([(74, -26, 8), (88, -4, 14), (102, 6, 20), (114, 8, 32)], 24, 'creme'))): dois(M, L, petala(P, f'petala_a{i}', [s_(*p) for p in C], w*f, norma(s_(C[1][0], C[1][1], 30)-s_(C[1][0], C[1][1], 0)), H1, liso(P, 'creme') if c == 'creme' else folh(P, 'lima'), (.6, 1., .95, .6, .04), .18, 8, 5))
    for i, (C, w, c) in enumerate((([(10, -84, -52), (26, -100, -52), (40, -108, -44), (54, -110, -34)], 24, 'lima'), ([(6, -86, -54), (14, -108, -54), (24, -124, -46), (34, -136, -38)], 24, 'folha'), ([(16, -80, -50), (36, -88, -46), (54, -92, -36), (72, -92, -22)], 22, 'folha'))): dois(M, L, petala(P, f'petala_b{i}', [q(x, y, d*f) for x, y, d in C], w*f, [.1, -1, .3], H1, folh(P, c), (.5, 1., .9, .5, .04), .26, 7, 5))
    for j, (dy, h) in enumerate(((-92, 40), (-64, 42), (-34, 40))):
        for i, x in enumerate((-36, -12, 12, 36) if j % 2 else (-46, -24, 0, 24, 46)): z = np.sqrt(max(1-(x/64)**2, .1)); t = (58 if j else 44)*z+8; L += petala(P, f'petala_t{j}{i}', [q(x, dy-8, (t-10)*f), q(x*1.12, dy+h*.25, (t+4)*f), q(x*1.22, dy+h*.75, (t+9)*f), q(x*1.32, dy+h*1.2, (t+22)*f)], 32*f, [x*.012, 1, .1], H1, liso(P, 'creme') if (i+j) % 2 else folh(P, 'lima'), (.7, 1., .95, .6, .04), .24, 6, 5)
    c = q(0, -92, -62*f); L += losango('cristal', 'gema', c, [0, -1, .15], UP, 36*f, 24*f, 13*f, H1)
    for s in (1, -1): L.append(fio_(f'antena{s}', 'ouro', [q(s*x, y, d*f) for x, y, d in ((14, -104, -48), (22, -134, -44), (36, -160, -38), (58, -174, -32))], 2.8*f, H1, 7, 16)); e = q(s*82, -182, -24*f); L.append(torno(f'antena_f{s}', 'lima', e, norma(np.array([s*.93, .1, .28])), FR, [(-25*f, 2.6*f), (-14*f, 8.4*f), (-2*f, 10.4*f), (10*f, 7.4*f), (27*f, .6)], H1, 9, dens=2.))
    rosto_(M, L, q, 'creme', [(62, -30), (76, -30), (86, -8), (84, 18), (74, 38), (60, 48), (62, 26), (68, 0)], 6., None); return L
def peitoral(M, P):
    L = tronco_(M, P, (15, 28, 13.)); R = P.R; r = R.r; T3 = no_tronco(P); o = Ombro(M); k = o.k; wo = w_ombro(M); Q = Quadro(M, P)
    # asas: faixas em leque a partir do ombro
    raiz = np.array([54, 284.])
    def le(n, a0, a1, fa=0.):
        def f(T, X, g):
            v = X-raiz; h = np.hypot(*v.T); a = np.degrees(np.arctan2(v[:, 0], -v[:, 1])); P.mat(T, 'creme', -.5); t = (a-a0)/(a1-a0)*n+fa+.0022*(h-60)*np.sin(a*.05+1); d = (abs(np.mod(t, 1)-.5)-.24)*np.radians(abs(a1-a0)/n)*h; T.tinta(P.C['folha'][0], d-1.4); T.tinta(P.C['lima'][0], d); T.tinta(TINTA, g['d']-1.5)
        return f
    d1 = lambda x, y: 26+(x-50)*.16; A = [(54, 286), (76, 226), (124, 160), (176, 112), (211, 66)]; B = [(54, 286), (112, 272), (160, 240), (194, 190), (206, 130), (211, 66)]; B = linha(B, 17); par(L, recorte(P, 'asa_a', Q, A, B, d1, CH, le(3.2, 28, 92, .1), 8))
    d2 = lambda x, y: 20+(x-50)*.14; A2 = [(54, 286), (96, 298), (150, 292), (207, 284)]; B2 = np.concatenate([[(54, 286)], linha([(66, 316), (100, 370), (150, 398), (190, 426), (218, 470)], 12), linha([(218, 470), (222, 400), (216, 340), (207, 284)], 5)[1:]]); A2 = np.concatenate([linha(A2, 13), np.repeat([[207, 284]], 4, 0)]); par(L, recorte(P, 'asa_b', Q, A2, B2, d2, CH, le(2.6, 86, 150, .4), 8, None, False))
    par(L, fio_('asa_va', 'ouro', [Q(x, y, d1(x, y)-3) for x, y in A], 4.4*r, CH, 7, 18)); par(L, fio_('asa_vb', 'ouro', [Q(x, y, d2(x, y)-3) for x, y in ((54, 286), (96, 298), (150, 292), (207, 284))], 4.4*r, CH, 7, 18)); par(L, [bola('asa_ba', 'ouro', Q(211, 62, d1(211, 0)), 9*r, CH, 10), bola('asa_bb', 'ouro', Q(211, 284, d2(211, 0)), 9*r, CH, 10)])
    # ombro: petala de beira dourada, botao e manga aberta
    X = abs(o.o[0])
    for i, (a, w) in enumerate(((0, 60), (56, 56), (-52, 56))): b0 = np.array([-X*.62, o.o[1]-np.sin(G(a))*21*r, o.o[2]+18*r]); m2 = M.braco(.24, a, 14*r); par(L, petala(P, f'petala_o{i}', [b0, M.braco(.05, a, 11*r), m2, M.braco(.50, a, 27*r)], w*r, m2-M.braco(.26, a+180, 0), o.W, raiada(P, 1.6, .4, .2, .5, 'ouro', 3.4), (.6, .98, 1., .8, .10), .2, 8, 6, 'lima'))
    b = lambda a: .98+.42*np.exp(-((a+14)/34)**2)+.10*np.exp(-((a-80)/30)**2)
    q, s_ = sino(M, P, 'sino', .20, b, [(0, 4), (.3, 8), (.7, 13), (1, 16)], lambda a: 34*max(np.cos(G(a)), 0)**1.2+12*abs(np.sin(G(a))), lambda T, g: raiada(P, 5, .44, .1, .8)(T, dict(g, d=g['fim'])), 'lima', 29, 10, amp=3.5, ondas=6); par(L, q)
    for s in (1, -1): L.append(bola(f'botao{s}', 'ouro', T3(s*57, 296, 14), 10.5*r, CH, 11)); L += petala(P, f'petala_g{s}', [T3(s*52, 292, 12), T3(s*38, 304, 11), T3(s*22, 310, 11), T3(s*8, 308, 12)], 26*r, FR, CH, raiada(P, 1.4, .3, .3, .3, 'ouro', 2.6), (.4, 1., 1., .5), .2, 7, 5)
    # broche: folhas e quatro bagas
    for i, (x, y) in enumerate(((-36, 322), (36, 322), (-22, 344), (22, 344), (0, 350), (-30, 302), (30, 302))): L += petala(P, f'petala_b{i}', [T3(0, 314, 13), T3(x*.4, 314+(y-314)*.4, 16), T3(x*.75, 314+(y-314)*.75, 14), T3(x, y, 9)], 19*r, FR, CH, folh(P, 'lima' if i % 2 else 'folha'), (.4, 1., .9, .5, .04), .22, 6, 5)
    for i, (x, y) in enumerate(((0, 302), (0, 326), (-12, 314), (12, 314))): L.append(bola(f'baga{i}', 'verm', T3(x, y, 21), 9.4*r, CH, 11))
    return L
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); WF = w_frente(M, 60); L = pernas(M, 'perna'); S = Cone(M, P, [(430, 4, 4), (500, 26, 14), (600, 58, 30), (740, 86, 46), (870, 108, 62)])
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; q = lambda C: [(vi(a), y) for a, y in C]; pn = lambda nm, E, D, e, pt, nu=8, nv=11, tr='lima': par(L, painel(M, P, S, nm+f, *((q(E), q(D)) if not ft else (q(D), q(E))), e-3*ft, W, pt, nu, nv, tras=tr))
        fl = lambda p: (lambda T, g: p(T, g if not ft else dict(g, u=1-g['u'], x=-g['x'])))
        pn('saia_a', [(8, 460), (22, 540), (48, 660), (76, 780), (87, 868)], [(97, 460), (97, 560), (97, 680), (95, 790), (89, 868)], 6, fl(raiada(P, 2.6, .46, .1, 1.))); pn('saia_b', [(4, 460), (7, 540), (20, 630), (44, 718)], [(62, 460), (66, 550), (62, 640), (46, 722)], 11, fl(raiada(P, 2., .46, .35, .9)), 8, 9)
        pn('saia_c', [(30, 470), (36, 600), (44, 720), (56, 800)], [(74, 470), (74, 600), (70, 720), (58, 800)], 0, folh(P, 'lima'), 6, 9); ft and pn('saia_d', [(6, 470), (8, 600), (14, 720), (26, 812)], [(40, 470), (42, 600), (40, 720), (28, 812)], -2, folh(P, 'lima'), 6, 9)
        # drapeado da cintura, com cordao dourado
        for i, (y0, y1, e) in enumerate(((478, 540, 21), (462, 506, 25))): pn(f'saia_e{i}', [(5, 448), (12, 456)], [(5, 452), (12, 460)], e, liso(P, 'creme')) if False else par(L, painel(M, P, S, f'saia_e{i}{f}', [(vi(a), y) for a, y in (((3, 450), (40, 456), (97, 462)))], [(vi(a), y) for a, y in (((4, 456), (40, y0+18), (97, y1)))], e-6, W, (lambda T, g: (P.mat(T, 'creme' if i else 'lima', -.24), T.tinta(P.C['creme' if i else 'lima'][1], abs(g['u']-.5)*2*g['h']-1.))), 5, 9, tras='lima')); par(L, fio_(f'corda{i}{f}', 'ouro', [S(y, vi(a), (e-3)*r) for a, y in ((4, 456), (22, 464+i*-2), (40, y0+18), (68, (y0+y1)/2+12), (97, y1))], 3.4*r, W, 7, 16))
    for z, fn, w in ((0, 'f', WF), (180, 't', W)):
        L += painel(M, P, S, f'saia_m{fn}', [(z-15, 462), (z-15, 530), (z-.4, 612)], [(z+15, 462), (z+15, 530), (z+.4, 612)], 5, w, bordo(P, 'pano', 'ouro', 4.6, lambda T, g: P.forma(T, g['d']-9.5, 'creme')), 6, 8); L += painel(M, P, S, f'saia_n{fn}', [(z-18, 470), (z-22, 620), (z-14, 730), (z-.4, 802)], [(z+18, 470), (z+22, 620), (z+14, 730), (z+.4, 802)], -4, w, folh(P, 'lima'), 7, 10, tras='folha')
        L += painel(M, P, S, f'saia_o{fn}', [(z-3, 452), (z-9, 476), (z-.4, 524)], [(z+3, 452), (z+9, 476), (z+.4, 524)], 24, w, folh(P, 'lima'), 5, 6, tras='folha'); L.append(bola(f'no{fn}', 'ouro', S(449, z, 25*r), 9.5*r, HP, 11))
        for s in (1, -1): L.append(fio_(f'ponta{fn}{s}', 'ouro', [S(449, z, 24*r), S(438, z+s*14, 22*r), S(426, z+s*22, 20*r)], 3.6*r, HP, 7))
    L.append(aro('cinto', 'ouro', np.array([S(449+4*np.cos(G(a*2)), a, 17*r) for a in np.arange(0, 360, 12)]), 4.4*r, 4.4*r, UP, W, 7))
    a_, C = S(560, 88, 20*r), None; k = r; p = [S(536, 90, 16*r), S(566, 88, 26*r), S(596, 88, 48*r), S(640, 88, 60*r)]; X = [fio_('ping', 'folha', p, 3.6*k, W, 7, 16), bola('ping_b', 'ouro', p[-1]-UP*4*k, 8.4*k, W, 10)]+[cristal('ping_c', 'ping_c', p[-1]-UP*46*k, UP, [1, 0, 0], 36*k, -36*k, 19*k, 14*k, W)]
    ponto(P, 'ping_c', lambda T, g: (P.mat(T, 'lima', -.5), T.tinta(P.C['folha'][1], T.n[:, 0]*20), T.tinta(TINTA, abs(T.n[:, 0])*9-.4)))
    L += [q for x in X for q in (x, x.espelho(x.nome+'_e'))]; return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'mao', 'braco', .10, 3.6, 3.); par(L, l.aro_m('punho', 'lima', -3, 5*g, 4.4*g, 3.4)); par(L, lamina_braco(P, l, 'petala_l', 10, [(.96, 5*g), (.74, 9*g), (.50, 17*g)], 26*g, l.W, folh(P, 'lima'), (.6, 1., .05), 6, .22)); par(L, lamina_braco(P, l, 'petala_m', 70, [(.98, 5*g), (.80, 8*g), (.60, 14*g)], 22*g, l.W, liso(P, 'creme'), (.6, 1., .05), 6, .22)); return L
def botas(M, P):
    b, L, y0, yn = bota_(M, P, 870, 'sola', 3., 17, ((0, 5.), (.5, 4.), (1., 4.6)), None, bico=6); r = P.R.r; coroa_perna(P, M, L, 'petala_a', 'creme', 918, 856, 50, 7, 34, 4, 45, larg=(.8, 1., .8, .45, .04)); coroa_perna(P, M, L, 'petala_b', 'lima', 910, 842, 30, 7, 20, 4, 0)
    # botao de flor no bico: cinco petalas abracando o pe
    w0 = M.c.peso_pe(np.array([b.pt(0, b.f+14, b.so-30)]))[0]; A = [[b.pt(np.sin(G(a))*w*r, b.f+p*r, b.so-6*r-max(np.cos(G(a)), -.04)*h*r) for a in np.arange(0, 360, 20)] for p, w, h in ((66, 34, 50), (46, 38, 52), (22, 38, 47), (0, 30, 36), (-14, 17, 22), (-21, 2, 10))]; X = aneis('petala_p', 'petala_p', A, w0, 2.); fv = norma(b.pt(0, b.f, b.so)-b.pt(0, b.t, b.so)); lv = np.cross(UP, fv); c0 = b.pt(0, b.f, b.so)
    def bt(T, g): v = T.P-c0; x, y, h = abs(v@lv)/r, -(v@fv)/r, v[:, 2]/r; P.mat(T, 'folha', -.2); P.forma(T, np.maximum(x-3-16*np.sin(np.clip((y+20)/86, 0, 1)*np.pi), 12-h), 'creme'); P.forma(T, np.maximum(abs(x-26)-10*np.clip((y+4)/60, 0, 1), 4-h), 'lima'); T.tinta(TINTA, np.maximum(x-.8, 14-h))
    ponto(P, 'petala_p', bt); par(L, X); return L
TEX = dict(peitoral=1024, calca=1024, botas=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
