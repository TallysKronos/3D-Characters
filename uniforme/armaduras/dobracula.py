"""Set Dobracula, pela prancha refs/dobracula-e-companhia/01-*: elmo preto com focinho de papel dobrado e orelhas altas, gola de vampiro, capa comprida de forro vinho, laminas claras de ponta laranja nos ombros, placas facetadas e pes de garra."""
from dobra import *
COR = dict(pano=('342B45', '211A30', '574B6E'), elmo=('2C2438', '1A1424', '5A4C72'), creme=('FFECD2', 'E3C3A0', 'FFFAF0'), gola=('FFECD2', 'E3C3A0', 'FFFAF0'), lar=('FF9A10', 'CC6C08', 'FFC868'), ouro=('FF9A10', 'CC6C08', 'FFC868'), vinho=('8A1438', '5E0A26', 'B33C5C'), ambar=('FFB640', 'DE8A1C', 'FFDC94'), sola=('342B45', '211A30', '574B6E'), noite=('1C1626', '120E1A', '342B45'))
class Pinta(Dobra):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14); a, y = s.az(T); q = abs(a); s.forma(T, np.maximum(np.maximum(-2-y, 44-q), (q-84)*.8+np.maximum(y-20, 0)*.5), 'creme')
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.forma(T, sdf(B, [(56, 334), (62, 350), (44, 402), (30, 380), (44, 352)]), 'creme', fr); s.forma(T, sdf(B, [(60, 404), (62, 446), (34, 446), (44, 424)]), 'creme', fr); s.forma(T, sdf(B, [(0, 330), (40, 300), (24, 372), (0, 440)]), 'creme', 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'pano', -.22)
    def p_bota(s, T): s.mat(T, 'pano', -.2)
    def p_pe(s, T): s.mat(T, 'pano', -.2)
    def p_braco(s, T): s.mat(T, 'pano', -.2)
MATERIAIS = ('elmo:casco focinho:laca orelha:laca visor:laca tronco:tronco manga:manga gola_a:capa gola:laca bacia:tecido perna:calca capa:capa lamina:laca saia:laca mao:couro cano:couro pe:couro', 'ouro:ouro lar:ouro creme:laca vinho:laca noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 10, 24, 38, 48, 56, 62, 68, 76, 90, 120, 180], [e-42*k, e-43*k, e-44*k, e-42*k, e-30*k, e-6*k, e+24*k, e+46*k, e+40*k, e+32*k, e+34*k, e+36*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=30, feminino=14, robusto=22)[M.n], 0., 100)
def capacete(M, P):
    q = Topo(M); f = q.f; W = {'Head': 1.}; L = capacho(M, P, _B(M), ('creme', 2.6))[0]
    # focinho: aneis de seis cantos que avancam sobre a testa
    A = [[q(x*w, dy, d) for x, dy in ((-1, b), (-.86, (t+b)/2-6), (-.42, t+2), (0, t-3), (.42, t+2), (.86, (t+b)/2-6), (1, b), (0, b+3))] for d, w, t, b in ((-26, 52, -82, -42), (-48, 50, -82, -40), (-66, 41, -76, -40), (-88, 27, -67, -41), (-104, 19, -61, -43), (-109, 13, -57, -46))]
    def fo(T, g):
        P.mat(T, 'creme', -.3); x, d, y = (T.P[:, 0]-q.c[0])/f, T.P[:, 1]-q.c[1], (q(0, 0)[2]-T.P[:, 2])/q.k; T.tinta(COR['creme'][1], abs(abs(x)-.40*np.interp(-d, [48, 66, 88, 104], [50, 41, 27, 19]))-.7, (T.n[:, 2] > .1)*1.); T.tinta(COR['creme'][1], abs(d+66)-.7); T.tinta(TINTA, 99.6+d, 1.); T.tinta(TINTA, -y-44.5, (d < -60)*1.)
    ponto(P, 'focinho', fo); L.append(aneis('focinho', 'focinho', A, W, 2.)); L.append(ovo('nariz', 'noite', q(0, -55, -107), 11*f, 7*f, 7*f, W, 10)); L.append(corda_('labio', 'lar', [q(x, dy, d) for x, dy, d in ((-51, -38, -30), (-46, -38, -52), (-26, -38, -84), (0, -39, -96), (26, -38, -84), (46, -38, -52), (51, -38, -30))], 2.6*f, W, 18))
    # visor ambar logo abaixo do focinho, curto para nao cobrir os olhos
    an = np.linspace(-52, 52, 15); V, F, U = anel(np.array([[q.sup(a, dy, z) for dy, z in ((-44, 5), (-44, 8), (-30-3*np.cos(G(a*3.4)), 8), (-30-3*np.cos(G(a*3.4)), 5))] for a in an]), tampa0=True, tampa1=True); L.append(cola(Peca('visor', 'ambar', 'uniforme', V, F, U, 1.8), W))
    def pin(s):
        def g(T, x, t, fr, la):
            x = x*s; P.mat(T, 'creme', -.3); T.tinta(COR['creme'][1], abs(t-.34+.16*x)*100-.8); P.forma(T, np.where(fr, x*18+4, 9.), 'pano'); b = np.where(x > 0, (1-x)*20*f-4.4, 9.)
            if s > 0: b = np.minimum(b, (.52+.30*(1-x)-t)*110)
            P.forma(T, np.where((t > .10) & fr, b, 9.), 'lar')
        return g
    for s in (1, -1): L.append(orelha4(P, f'orelha{s}', q(33*s, -74, 2), q(46*s, -192, 6), 29*f, 17*f, W, pin(s), ((0, .62), (.36, 1.), (.62, .80), (1., .02)), (-.22*s, -1, .05)))
    disco_orelha(M, L, q, ([(-10, 24), (4, 25), (8, 23), (9, 19), (4, 17)], [(3, 18), (7, 16), (9, 9), (9.4, .6)]), ('lar', 'vinho'), 60, 0, 4); return L
def peitoral(M, P):
    L = tronco_(M, P, (14, 34, 15.)); R = P.R; r = R.r; ch = {'Chest': 1.}; wo = w_ombro(M); o = Ombro(M); k = o.k; T3 = no_tronco(P)
    # peito em facetas de papel, com friso laranja em V
    placa_t(M, P, L, 'peito_a', 'creme', [(1, 306), (24, 292), (45, 304), (40, 336), (20, 352), (1, 334)], 5., 6., (24, 318), None); placa_t(M, P, L, 'peito_b', 'creme', [(1, 338), (20, 355), (30, 366), (18, 392), (1, 424)], 4.5, 5., (9, 366), None); placa_t(M, P, L, 'cint_a', 'creme', [(26, 440), (60, 422), (62, 444), (36, 458)], 6., 4., None, 'lar', 2.2)
    for s in (1, -1): L.append(corda_(f'v{s}', 'lar', [T3(s*x, y, 8) for x, y in ((22, 284), (12, 292), (0, 304))], 3.4*r, ch, 7)); L.append(corda_(f'cord{s}', 'lar', [T3(s*x, y, z) for x, y, z in ((48, 306, 17), (30, 320, 15), (0, 336, 14), (-14, 348, 13), (-28, 360, 13))], 2.9*r, ch, 10)); flor5(P, L, f'flor{s}', 'lar', T3(s*49, 308, 20), [s*.3, -1, .2], 16*r, ch); flor5(P, L, f'florp{s}', 'lar', T3(s*29, 362, 14), [s*.2, -1, 0], 9*r, ch, 5)
    L.append(bola('conta', 'lar', T3(0, 336, 15), 6.5*r, ch, 9)); y = R.f(0, 330, 22, True)[1]
    # ombreiras em camadas e as laminas amarradas
    X = abs(o.o[0])
    for i, a in enumerate((0, 54, -50)):
        for j, (t0, t1, w, e) in enumerate(((.04, .44, 60, 8), (.02, .30, 60, 14))): b0 = np.array([-X*.62, o.o[1]-np.sin(G(a))*21*r, o.o[2]+(17+4*j)*r]); m2 = M.braco((t0+t1)/2, a, e*r); par(L, petala(P, f'ombro{j}{i}', [b0, M.braco(t0, a, (e+1)*r), m2, M.braco(t1, a, (e+5)*r)], w*r, m2-M.braco(.24, a+180, 0), o.W, vinco(P, 'creme' if j else 'pano', 'lar', 4.4, 1 if a >= 0 else -1), (.6, 1., 1., .74, .05), .2, 7, 5, 'pano'))
    lam = ponta(P, 'creme', 'lar', .66, .5)
    for i, (C, w) in enumerate((([(24, 4, 4), (52, 12, 30), (92, 24, 28), (142, 34, -30)], 36), ([(24, 6, 0), (60, 14, -8), (100, 26, -44), (140, 36, -112)], 40), ([(20, 14, 6), (40, 34, 12), (66, 60, -10), (92, 84, -62)], 34))): par(L, petala(P, f'lamina{i}', [o(*p) for p in C], w*k, [-.15, -1, .35] if i < 2 else [-.8, -.3, .5], o.W, lam, (.30, .85, 1., .92, .05), .16, 8, 5))
    par(L, no_('laco_o', 'lar', o(25, 5, 2), [1, -.1, .1], 11*k, 6*k, o.W, 10))
    # gola de vampiro: fora preta, dentro vinho, friso laranja
    c0 = np.array([0, M.yy(M.D['ym']), 0]); L += gola_aberta(M, P, 'gola_a', 66, 64, 27, lambda T, d: (P.mat(T, 'pano', -.24), T.tinta(COR['vinho'][0], ((T.P-c0)*T.n)[:, :2].sum(1)*9), T.tinta(TINTA, d-9), T.tinta(COR['lar'][0], d-8)), 'lar', {'Chest': .94, 'Neck': .06}, 29, 1.5)
    bx = [(-1, 902), (-.80, 838), (-.62, 852), (-.40, 836), (0, 876), (.40, 836), (.62, 852), (.80, 838), (1, 902)]
    def cp(T, g): P.mat(T, 'pano', -.24); d = np.minimum(g['fim'], g['lado'])-15; T.tinta(TINTA, d-1.); T.tinta(COR['lar'][0], np.maximum(d, 6-np.minimum(g['fim'], g['lado']))); T.tinta(COR['pano'][1], np.minimum(g['fim'], g['lado'])-6)
    L += capa_longa(M, P, 'capa', zigue(bx), cp, 'vinho', nu=33, nv=13, prof=((300, 8), (360, 20), (460, 62), (560, 92), (700, 98), (900, 108)) if M.n == 'feminino' else ((300, 8), (360, 18), (460, 48), (560, 72), (700, 84), (900, 100)))[0]
    q = lambda x, yy, d: np.array([x*r, y+d*r, R.Z(yy)])
    for s in (1, -1): flor5(P, L, f'flort{s}', 'lar', q(s*52, 318, 2), [0, 1, .1], 15*r, ch)
    for j, dy in enumerate((22, 36)): L.append(corda_(f'cordt{j}', 'lar', [q(x, 318+dy*(1-(x/52)**2), 4+2*(1-(x/52)**2)) for x in (-52, -36, -18, 0, 18, 36, 52)], 3.*r, ch, 14))
    return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna'); WF = w_frente(M, 60); S = Cone(M, P, [(430, 5, 4), (500, 28, 16), (580, 52, 26), (660, 66, 30)]); v1, v2 = vinco(P, 'creme', 'lar', 4.2), vinco(P, 'creme', None)
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; g4 = lambda nome, a0, a1, a2, y0, y1, e0, e1, pt, nv=7, tr='vinho', gd=.62: par(L, gomo(M, P, S, nome+f, *([vi(a1), vi(a0)] if ft else [a0, a1]), vi(a2), y0, y1-(26 if ft else 0), e0*(.3 if ft else 1), e1*(.1 if ft else 1), W, pt, 5, nv, tr, gd))
        g4('saia_a', 14, 50, 44, 462, 604, 3, 9, v1, 8, 'vinho', .5); g4('saia_b', 46, 84, 82, 458, 584, 7, 15, v2, 8, 'vinho', .5); g4('saia_e', 4, 34, 17, 470, 556, -2, 0, bordo(P, 'vinho', 'lar', 4.)); g4('saia_g', 74, 92, 92, 462, 556, 3, 9, v1, 7, 'vinho', .5); g4('saia_d', 34, 72, 62, 446, 508, 14, 24, v2, 6, 'vinho', .4)
        z = 180 if ft else 0; w = W if ft else WF; L += gomo(M, P, S, f'saia_c{f}', z-13, z+13, z, 462, 592, 10, 11, w, v2, 5, 8, 'vinho', .5)
    C = np.array([S(449, a, 13*r) for a in np.arange(0, 360, 18)]); L.append(aro('cinta', 'pano', C, 9*r, 5*r, UP, W, 8))
    for s in (1, -1): L.append(corda_(f'cinto{s}', 'lar', [S(y, a*s, 19*r) for a, y in ((4, 452), (24, 444), (52, 440), (92, 446), (140, 444), (178, 452))], 3.4*r, W, 14))
    H = {'Hips': 1.}; flor5(P, L, 'fivela', 'lar', S(455, 0, 25*r), FR, 21*r, H, 6); flor5(P, L, 'fivelt', 'lar', S(455, 180, 22*r), [0, 1, 0], 16*r, H, 6)
    # placas da coxa, joelheira e canela
    placa_p(M, P, L, 'coxa_a', 'creme', [(-92, 520), (-58, 540), (-34, 640), (-26, 676), (-62, 640), (-86, 590)], 3., 4., None, None); placa_p(M, P, L, 'coxa_b', 'creme', [(28, 560), (58, 586), (52, 640), (22, 680), (30, 620)], 3., 4., None, None)
    joelho_(M, P, L, 'joelho', 'creme', [(0, -58), (30, -26), (58, -16), (62, 6), (26, 22), (0, 44), (-26, 22), (-62, 6), (-58, -16), (-30, -26)], 7., 11., (0, -10), None); yk = M.D['juntas']['joelho'][1]; par(L, corda_('joelho_v', 'lar', [M.perna(yk+y*r, a, 8.5*r) for a, y in ((-68, 2), (-46, 16), (-22, 30), (0, 50), (22, 30), (46, 16), (68, 2))], 5.4*r, M.w_perna, 15))
    for nm, C in (('canela_a', [(-88, 740), (-52, 752), (-40, 790), (-52, 840), (-78, 868), (-96, 800)]), ('canela_b', [(56, 744), (88, 748), (86, 800), (62, 850), (48, 800)]), ('canela_c', [(-34, 748), (0, 772), (26, 752), (12, 802), (-6, 850), (-16, 800)]), ('canela_t', [(150, 740), (180, 756), (210, 740), (204, 800), (180, 850), (156, 800)])): placa_p(M, P, L, nm, 'creme', C, 3.4, 4., None, None)
    par(L, perna_ate(M, P, 'pano', 812, 895)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'creme', 'braco', .04, 4., 3.2); par(L, l.aro_m('punho', 'lar', -3, 8.5*g, 7*g, 4.6)); par(L, l.aro_m('punh2', 'pano', 9*g, 6*g, 5*g, 2.))
    placa_b(P, l, L, 'cotov', 'creme', [(-78, .10), (-44, -.10), (0, -.34), (44, -.10), (78, .10), (40, .28), (0, .50), (-40, .28)], 10., 9., (0, .06), 'lar', 3.4, g)
    for nm, C in (('ant_a', [(-60, .34), (-14, .52), (-22, .92), (-62, .92), (-84, .62)]), ('ant_b', [(14, .52), (60, .34), (84, .62), (62, .92), (22, .92)]), ('ant_c', [(120, .30), (180, .42), (240, .30), (226, .90), (134, .90)])): placa_b(P, l, L, nm, 'creme', C, 4.6, 4., None, None, 2., g)
    return L
def botas(M, P):
    dy = lambda a: 10*max(np.cos(G(a)), 0)**3; b, L, y0, yn = bota_(M, P, 872, 'sola', 1.6, 16, ((0, 5.), (.4, 4.4), (1., 4.4)), dy, bico=2); r = P.R.r; dedos_(M, P, b, L, 'creme', 3, 12.5, 25, 35, 18); WL = M.w_perna
    placa_p(M, P, L, 'torn_a', 'creme', [(-80, 860), (-48, 842), (0, 818), (48, 842), (80, 860), (50, 892), (0, 918), (-50, 892)], 9., 9., (0, 862), None); par(L, corda_('torn_v', 'lar', [M.perna(P.R.Y(y), a, z*r) for a, y, z in ((-112, 872, 7), (-84, 872, 10), (-52, 896, 11), (0, 924, 12), (52, 896, 11), (84, 872, 10), (112, 872, 7))], 4.6*r, WL, 15))
    placa_p(M, P, L, 'torn_b', 'creme', [(140, 848), (180, 862), (220, 848), (212, 900), (180, 916), (148, 900)], 6., 5., None, None); w = M.c.peso_pe(np.array([b.pt(0, b.f+14, b.so-30)]))[0]
    par(L, corda_('pe_v', 'lar', [b.pt(x*r, b.f+p*r, b.so-h*r) for x, p, h in ((-35, 62, 24), (-28, 54, 42), (-12, 46, 52), (0, 43, 54), (12, 46, 52), (28, 54, 42), (35, 62, 24))], 4.4*r, w, 13)); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
