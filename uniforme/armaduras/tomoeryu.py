"""Set Tomoeryu, pela prancha refs/outras-areas/01-*: elmo branco de fendas com chifres de bambu dourado, ombreiras de penas roxas de beira vermelha, aro com tres tomoes nas costas, saia de paineis com volutas, corda vermelha e calca bufante."""
from gala import *
COR = dict(pano=('45355F', '30234A', '6B568C'), prata=('DAD3DC', 'A99FB4', 'FBF8FF'), elmo=('DAD3DC', 'A99FB4', 'FBF8FF'), gola=('45355F', '30234A', '6B568C'), ouro=('F6C940', 'CE9126', 'FFEB9E'), verm=('EF4A38', 'B72A2C', 'FF8A70'), noite=('2A2040', '1D1630', '45355F'), sola=('33284A', '241B38', '55466F'))
class Pinta(Gala):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T):
        s.mat(T, 'elmo', -.14); a, y = s.az(T); b = np.stack([abs(a), y/s.hk], 1)
        for p in ([(12, -58), (15, -76), (22, -94)], [(27, -62), (31, -78), (42, -92)], [(44, -58), (50, -72), (62, -84)]): s.listra(T, b, p, 4.2, 'noite', (T.n[:, 2] < .96)*1., (.1, 1., .1))
        s.tira(T, b, [(0, -50), (0, -98)], 1., 'prata', None, 0)
    def p_camisa(s, T): s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.tira(T, B, [(52, 372), (40, 392), (34, 440)], 2.4, 'ouro', fr); s.tira(T, B, [(30, 270), (20, 300), (0, 318)], 2.4, 'ouro', 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'pano', -.22); a, y = s.na_perna(T); s.risco(T, (a+38)*.62, 'ouro', 2.2, .9, (y > 760)*1.)
    def p_bota(s, T): s.mat(T, 'prata', -.2)
    def p_pe(s, T):
        s.mat(T, 'prata', -.2); X, Y, H, L = s.pe_xy(T); T.tinta(TINTA, np.maximum(abs(X)-.9, Y-.50*L)); s.risco(T, Y-.60*L+abs(X)*.4, 'ouro', 2.6)
    def p_solado(s, T): s.mat(T, 'sola', -.3); T.tinta(TINTA, 15-T.P[:, 2]); T.tinta(COR['ouro'][0], 16-T.P[:, 2])
    def p_braco(s, T):
        """escamas douradas em fileiras desencontradas"""
        s.p_ouro(T); k, a = s.no_braco(T); y = (k-1)*9.; i = np.floor(y); x = a/45+.5*(i % 2); u = np.mod(x, 1)-.5; d = (np.mod(y, 1)-.42-.52*np.sqrt(np.maximum(1-(u*2)**2, 0))); T.tinta(COR['ouro'][1], (abs(d)-.10)*10); T.tinta('6A4210', (abs(d)-.045)*10)
MATERIAIS = ('elmo:casco chifre:metal tronco:tronco manga:manga gola:couro bacia:tecido perna:calca pena:tecido flap:tecido corda:tecido laco:tecido borla:tecido flor:tecido painel:tecido sobre:tecido bico:tecido mao:couro pe:couro cano:couro', 'ouro:ouro braco:nada prata:laca verm:tecido noite:nada sola:liso solado:liso')
def _B(M):
    q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 7, 16, 30, 44, 56, 64, 72, 82, 95, 120, 180], [e-45*k, e-54*k, e-66*k, e-73*k, e-72*k, e-60*k, e-46*k, e-32*k, e-22*k, e-12*k, e+4, e+10])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=34, feminino=14, robusto=26)[M.n])
def capacete(M, P):
    q = Topo(M); P.hk = q.k; W = {'Head': 1.}; L = capacho(M, P, _B(M), ('prata', 4.4))[0]; m = 20
    for i, (Q, r) in enumerate(((((36, -86, 6), (47, -118, 10), (62, -148, 22), (108, -186, 48), (166, -184, 66), (204, -146, 72), (216, -80, 66)), 15.), (((-33, -86, 4), (-41, -122, 6), (-44, -156, 18), (-24, -190, 46), (10, -196, 78), (30, -170, 96), (30, -138, 100)), 14.))):
        C = linha([q(*p) for p in Q], m); k = r*np.interp(np.linspace(0, 1, m), [0, .2, .45, .7, .9, 1], [1., .98, .82, .56, .24, .04]); L += bambu(f'chifre{i}', 'ouro', C, k, W, (.10, .23, .37, .52, .68), 9, 4.4)
    for i, (dy, tx, ty, w, d) in enumerate(((-36, 104, -84, 34, 40), (-18, 122, -44, 34, 52), (0, 116, -4, 30, 56), (12, 96, 26, 24, 54))): dois(M, L, petala(P, f'pena{i}', [q(38, dy+8, 14), q(62, dy-2+(ty-dy)*.3, 26), q((62+tx)/2+4, (dy+ty)/2-2, (26+d)/2), q(tx, ty, d)], w, [.35, -1, .2], W, bordo(P, 'pano', 'verm', 4.6), (.5, .95, 1., .7, .04), .16, 7, 5))
    return L
def peitoral(M, P):
    L = tronco_(M, P, (12, 28, 14.)); R = P.R; r = R.r; ch = {'Chest': 1.}; WT = M.w_tronco; o = Ombro(M); wo = w_ombro(M)
    for i, (w, y0, y1, e) in enumerate(((17, 400, 452, 0.), (25, 366, 424, 3.), (35, 332, 392, 6.), (46, 290, 352, 9.))): L += [kite(P, f'esf{i}', 'noite', w+2.4, y0, y1+4, e-1.6, WT, alto=3.2), kite(P, f'esc{i}', 'prata', w, y0, y1, e, WT, alto=3.4, vinco=16)]
    leque_ombro(M, P, L, 'pena', [(52, -40, 26), (72, -6, 40), (56, 40, 34), (56, -46, -10), (78, 0, 6), (60, 46, -8)], 42, bordo(P, 'pano', 'verm', 4.6))
    X = abs(o.o[0])
    for i, a in enumerate((4, 52, -46)): b0 = np.array([-X*.66, o.o[1]-np.sin(G(a))*20*r, o.o[2]+18*r]); m2 = M.braco(.26, a, 9*r); par(L, petala(P, f'flap{i}', [b0, M.braco(.06, a, 10*r), m2, M.braco(.50, a, 20*r)], 56*r, m2-M.braco(.26, a+180, 0), o.W, bordo(P, 'pano', 'ouro', 4.4), (.6, .95, 1., .8, .04), .2, 7, 5, 'verm'))
    for s in (-1, 1): c = R.f(s*45, 312, 26); L += flor(f'flor{s}', 'verm', c, [s*.2, -1, .1], UP, 17*r, ch); L.append(bola(f'conta{s}', 'ouro', c-UP*24*r, 5.5*r, ch, 8)); L += borla(f'borla{s}', 'verm', c-UP*34*r, 8.5*r, 40*r, ch)
    # aro das costas com tres tomoes
    y = R.f(0, 330, 0, True)[1]+34*r; c = np.array([0, y, R.Z(296)]); k = r**.6; ar, pt, tg = roda('aro', 'ouro', c, [0, 1, 0], UP, 134*k, 6.4*k, ch, 40); L.append(ar)
    for i, a in enumerate(range(0, 360, 30)): L.append(no_(f'aro_n{i}', 'verm' if i % 3 == 0 else 'ouro', pt(a), tg(a), (6.4 if i % 3 else 8.6)*k, (4.4 if i % 3 else 9.)*k, ch, 9))
    for i in range(3): a = 60+120*i; L.append(virgula(f'tomoe{i}', 'prata', c+np.array([-np.sin(G(a)), 0, np.cos(G(a))])*62*k, [0, 1, 0], UP, 58*k, a+150, ch, 1, 9*k, 0, .44)); L.append(voluta(f'fio{i}', 'ouro', c, [0, 1, 0], UP, [(0, 0), (np.sin(G(a+40))*34*k, np.cos(G(a+40))*34*k), (np.sin(G(a+62))*82*k, np.cos(G(a+62))*82*k), (np.sin(G(a+60))*132*k, np.cos(G(a+60))*132*k)], 4*k, 4*k, ch, (1, 1, 1), 10, 6))
    L.append(cano('haste', 'ouro', np.array([R.f(0, 330, -4, True), c]), 9*k, 9*k, UP, 8, ch)); return L+punho(M, 'pano', None)
def _vol(P, k=1.):
    def f(T, g):
        A = np.stack([g['u']*100, g['v']*100], 1); y = g['topo']-g['L']*.66; A = np.stack([g['x'], y], 1); q = 1.05*k
        P.listra(T, A, espi((-22*q, 32*q), 3*q, 34*q, 40, 330), 11*q, 'prata', None, (.7, 1., .9, .6, .05), .8); P.listra(T, A, espi((-14*q, -26*q), 2*q, 24*q, 200, 300), 8.5*q, 'prata', None, (.7, 1., .8, .5, .05), .8)
    return f
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = calcao(M, P, 'perna', [(585, 6), (640, 14), (700, 21), (760, 26), (810, 27), (842, 20), (864, 8), (874, 4)], 1.5, 2.2); S = Cone(M, P, [(440, 6, 5), (520, 20, 12), (620, 48, 20), (720, 78, 28), (820, 98, 36), (900, 112, 42)]); WF = w_frente(M, 60)
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        q = lambda C: [(vi(a), y) for a, y in C]
        par(L, painel(M, P, S, f'painel_{f}', q([(12, 474), (15, 590), (24, 710), (44, 800), (80, 900)]), q([(92, 474), (92, 620), (92, 760), (86, 900)]), 2, W, bordo(P, 'pano', 'ouro', 4.6, _vol(P, 1.25), lambda g: np.minimum(g['u']*2*g['h'], g['fim'])), 9, 11, tras='verm'))
        par(L, painel(M, P, S, f'sobre_{f}', q([(8, 452), (18, 520), (44, 610), (82, 704)]), q([(92, 452), (92, 540), (92, 620), (87, 704)]), lambda v: 9+4*v, W, bordo(P, 'pano', 'prata', 12, None, lambda g: np.minimum(g['u']*2*g['h'], g['fim'])), 8, 8, tras='verm'))
        c = 0 if f == 'f' else 180; w = WF if c == 0 else W; L += painel(M, P, S, f'bico_{f}', [(c-22, 470), (c-19, 640), (c-15, 748), (c-.4, 790)], [(c+22, 470), (c+19, 640), (c+15, 748), (c+.4, 790)], 5, w, bordo(P, 'pano', 'ouro', 4.6), 7, 8, tras='verm'); par(L, painel(M, P, S, f'forro_{f}', q([(3, 620), (12, 780), (18, 880)]), q([(30, 620), (30, 780), (19, 880)]), -16, w, liso(P, 'verm'), 5, 6, tras='verm'))
    for i, (w, y0, y1, e) in enumerate(((25, 520, 592, 11), (32, 470, 548, 14))): L += painel(M, P, S, f'costela{i}', [(-w, y0), (-w*.62, y0+44), (-.4, y1)], [(w, y0), (w*.62, y0+44), (.4, y1)], e, WF, liso(P, 'prata'), 7, 5)
    par(L, [gomo_l for i in range(2) for gomo_l in painel(M, P, S, f'lado{i}', [(20+i*20, 446), (34+i*18, 500), (50+i*22, 540)], [(62+i*26, 446), (62+i*24, 500), (51+i*22, 540)], 14-i, W, liso(P, 'prata'), 5, 5)])
    H = {'Hips': 1.}; C = [np.array([S(y, a, 15*r) for a in np.arange(0, 361, 7.5)]) for y in (452, 463)]; L += [tranca(f'corda{i}', 'verm', c, 6.4*r, W, 22, 1.5, 6) for i, c in enumerate(C)]
    for s, z in ((-1, 0), (1, 180)): c = S(459, z, 24*r); fr = [0, s, .1]; o, fim = laco(f'laco{z}', 'verm', c, fr, UP, 36*r, H, .8, .17, .62); L += o; L.append(bola(f'laco_n{z}', 'verm', c+norma(np.array(fr))*5*r, 13*r, H, 10)); [pendente(P, L, S, f'corda_p{z}{i}', 'verm', z+i*8, z+i*17, 466, 566, WF if z == 0 else W, 5.6, 18, (12.5, 62)) for i in (-1, 1)]
    return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'pano', 'braco', .22, 7., 5.4); par(L, l.aro('boca', 'ouro', .30, 6*g, 5*g, 6.5)); par(L, l.aro_m('punho', 'ouro', -2, 8*g, 6.5*g, 3.4))
    for i, (a, k, w) in enumerate(((0, -.16, 40), (58, .05, 30), (-58, .05, 30))): par(L, lamina_braco(P, l, f'fio{i}', a, [(.80, 5), (.55, 8*g), (.26, 10*g), (k, 17*g)], w*g, l.W, lambda T, g_: (P.p_ouro(T), T.tinta(COR['ouro'][1], abs(g_['x'])-.9)), (.06, .7, 1., .74, .03)))
    return L
def botas(M, P):
    dy = lambda a: 13*max(np.cos(G(a)), 0)**3; b, L, y0, yn = bota_(M, P, 878, cano_=((0, 8.), (.35, 6.), (.7, 5.), (1., 5.)), dy=dy); r = P.R.r; par(L, b.aro('boca', 'ouro', y0, 5*r, 4*r, 8.*r, dy)); par(L, b.aro('torn', 'ouro', y0+34, 5*r, 3.6*r, 6.4*r, lambda a: 20*max(np.cos(G(a)), 0)**3)); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
