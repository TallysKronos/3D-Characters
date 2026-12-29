"""Set Hipolanterna, pela prancha refs/mage-10/08-*: elmo de cavalo-marinho com cabinho de abobora, gola de morcego, panos de asa nos bracos, saia-lanterna de nervuras douradas, cauda enrolada e botas de bico."""
from mage import *
COR = dict(pano=('FC7511', 'B8480C', 'FFB060'), elmo=('FC7511', 'B8480C', 'FFB060'), vinho=('712134', '42121D', 'A84A60'), creme=('FDE0B9', 'D6AC7C', 'FFFFFF'), amar=('FDC41C', 'E08E0C', 'FFEE80'), ouro=('F2B52E', 'B4781A', 'FFEA9C'), bronze=('8A571E', '57340E', 'C08C48'), gola=('FC7511', 'B8480C', 'FFB060'), sola=('F2B52E', 'B4781A', 'FFEA9C'), noite=('42121D', '260A10', '712134'))
class Pinta(Mage):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14)
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.forma(T, sdf(B, [(-4, 290), (22, 316), (29, 346), (20, 392), (24, 446), (-4, 446)]), 'amar', fr); s.tira(T, B, [(22, 316), (29, 346), (20, 392), (24, 446)], 2.4, 'ouro', fr); s.tira(T, B, [(10, 300), (9, 446)], 1.8, 'ouro', fr); s.tira(T, B, [(0, 372), (20, 366)], 0, 'amar', fr); s.tira(T, B, [(0, 290), (20, 340), (44, 372), (56, 410)], 2.4, 'ouro', 1-fr); s.forma(T, sdf(B, [(-4, 290), (16, 336), (30, 360), (20, 400), (-4, 420)]), 'vinho', 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'creme', -.22); a, y = s.na_perna(T); s.forma(T, (abs(np.mod(a+22.5, 45)-22.5)-11)*.7, 'vinho')
    def p_bota(s, T): s.mat(T, 'bronze', -.2); a, y = s.na_perna(T); s.forma(T, (abs(a)*.62/11+abs(y-884)/17-1)*8, 'pano')
    def p_pe(s, T): s.mat(T, 'bronze', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, np.maximum(abs(X)-22, abs(Y-.52*L)-.22*L), 'vinho'); s.risco(T, Y-.28*L-X**2*.004, 'ouro', 2.6)
    def p_braco(s, T): s.mat(T, 'bronze', -.2)
    def p_mao(s, T): s._mao = ('vinho', 'vinho', None); Dobra.p_mao(s, T)
MATERIAIS = ('casco:laca barba:laca tronco:tronco manga:manga gola:couro bacia:tecido perna:calca saia:tecido lanterna:seda asa:seda pluma:laca mao:couro cano:metal pe:couro', 'ouro:ouro creme:laca bronze:metal vinho:tecido amar:laca noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 12, 30, 50, 64, 80, 100, 130, 180], [e-40*k, e-46*k, e-48*k, e-42*k, e-20*k, e-6*k, e+8*k, e+30*k, e+30*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=32, feminino=14, robusto=26)[M.n], 0., 112)
def capacete(M, P):
    S = Cupula(M, [(-130, 1, 1, 1), (-126, 24, 26, 30), (-114, 47, 48, 56), (-92, 62, 62, 76), (-62, 68, 67, 84), (-30, 69, 66, 84), (0, 67, 62, 78), (30, 60, 56, 66), (62, 54, 50, 58)]); q = S.q; f = q.f; L = []
    h0 = curva([0, 20, 40, 56, 70, 90, 130, 180], [-40, -48, -48, -34, 6, 42, 58, 60]); hem = lambda a: float(h0(abs(a)))
    def pt(T, a, dy, fa):
        P.mat(T, 'pano', -.2); X = np.stack([a*1.05, dy], 1); T.tinta(P.C['pano'][1], np.maximum(abs(np.mod(a+15, 30)-15)*.9-1.2, dy+84))
        P.forma(T, sdf(X, [(-64, -66), (-30, -62), (0, -58), (22, -60), (52, -62), (72, -84), (54, -82), (44, -98), (28, -88), (10, -106), (0, -90), (-24, -88), (-50, -78)]), 'vinho'); P.forma(T, sdf(X, [(-16, -76), (4, -90), (22, -84), (10, -74)]), 'amar'); T.tinta(TINTA, sdf(X, [(2, -87), (9, -84), (8, -77), (3, -78)])); P.forma(T, np.maximum(fa-9, abs(a)-72), 'creme')
    be = casca_c(M, P, L, 'casco', S, -129, hem, pt, 'noite', 40, 13); L.append(cano('casco_o', 'ouro', be(0, 72), 3.6*f, 3.6*f, UP, 7, H1, 1.5, volta=True))
    # focinho de tubo para a direita da pessoa
    C = [q(x, y, d*f) for x, y, d in ((14, -74, -52), (-12, -70, -68), (-46, -62, -82), (-86, -54, -88), (-116, -52, -88))]; L.append(chifre('focinho', 'focinho', C, 23*f, H1, (1., .95, .66, .48, .42, .44), 16, 12)); d = norma(C[-1]-C[-2]); ponto(P, 'focinho', lambda T, g=None: (P.mat(T, 'pano', -.3), T.tinta(P.C['vinho'][0], (.10-T.n[:, 2])*20), T.tinta(TINTA, abs(T.n[:, 2]-.10)*20-1.2)))
    L.append(torno('focinho_b', 'bronze', C[-1], d, UP, [(-7*f, 10*f), (-2*f, 13*f), (4*f, 13*f), (5*f, 9*f), (1*f, 7*f)], H1, 14, tampa=False)); L.append(torno('focinho_c', 'noite', C[-1], d, UP, [(1*f, 8*f), (1.6*f, .6)], H1, 12))
    L += petala(P, 'barba_m', [q(34, -86, -58*f), q(12, -98, -69*f), q(-10, -90, -76*f), q(-34, -76, -80*f)], 26*f, [0, -1, .3], H1, liso(P, 'vinho'), (.1, .9, 1., .6, .04), .3, 8, 5); L.append(ovo('olho', 'amar', q(6, -91, -77*f), 10*f, 4*f, 6.4*f, H1, 12)); L.append(ovo('olho_p', 'noite', q(4, -91, -80*f), 3*f, 2*f, 4.6*f, H1, 9))
    # barbatanas claras e cabinho
    for i, (C, w) in enumerate((([(30, -62, -62), (46, -72, -58), (60, -92, -46), (66, -124, -34)], 36), ([(16, -58, -68), (34, -66, -68), (54, -66, -58), (76, -74, -42)], 32), ([(20, -52, -66), (40, -52, -62), (58, -46, -50), (70, -34, -36)], 24))): L += petala(P, f'barba{i}', [q(x, y, d_*f) for x, y, d_ in C], w*f, [.3, -1, .3], H1, liso(P, 'creme'), (.6, 1., .9, .55, .04), .26, 8, 5)
    L.append(chifre('cabo', 'bronze', [q(8, -120, 4*f), q(8, -136, 2*f), q(9, -152, 0), q(10, -160, 0)], 13*f, H1, (1.7, 1., .9, 1.), 8, 9))
    for s in (1, -1): L.append(chifre(f'cabo{s}', 'bronze', [q(10+s*x, y, 0) for x, y in ((0, -150), (12, -166), (32, -180), (52, -176), (60, -160), (52, -146), (38, -148), (36, -160))], 6.6*f, H1, (1.2, 1., .9, .8, .7, .6, .5, .35), 24, 8))
    for i, dy in enumerate((-78, -56, -34, -12, 10, 32)): a0 = 74 if dy > -40 else 58; L.append(cano(f'anel{i}', 'ouro', np.array([S(a, dy+10*np.sin(G((a-a0)/(360-2*a0)*180)), 2) for a in np.linspace(a0, 360-a0, 25)]), 3.8*f, 3.8*f, UP, 7, H1, 1.5))
    rosto_(M, L, q, 'creme', [(62, -30), (76, -30), (84, -6), (82, 18), (74, 38), (62, 48), (64, 24), (70, 0)], 6., 'ouro', 1.5); return L
def morc(P, w=11.):
    """membrana de morcego: miolo vinho, meias-luas claras na beira de fora"""
    def f(T, X, g): P.mat(T, 'vinho', -.5); T.tinta(P.C['vinho'][1], abs(np.mod(g['u']*4, 1)-.5)*g['h']*.4-1.); P.forma(T, g['fim']-w*1.25, 'creme'); T.tinta(TINTA, g['fim']-4.); T.tinta(P.C['ouro'][0], g['fim']-3.); T.tinta(TINTA, g['d']-1.)
    return f
def _asa(P, L, nome, Q, A, bicos, dep, W, w, rr=3.6, f_=.2):
    B = arcos(bicos, -f_, 5); par(L, recorte(P, nome, Q, np.repeat([A], len(B), 0) if np.ndim(A) == 1 else A, B, dep, W, morc(P, w), 8, None, np.ndim(A) != 1)); r = P.R.r
    for i, b in enumerate(bicos): a = np.asarray(A if np.ndim(A) == 1 else np.asarray(A)[min(i, len(A)-1)], float); b = np.asarray(b, float); m = (a+b)/2+np.array([0, -abs(b-a)[0]*.10]); par(L, fio_(f'{nome}_f{i}', 'ouro', [Q(*p, dep(*p)-1.5) for p in (a, m, b)], rr*r, W, 6, 9)); par(L, bola(f'{nome}_b{i}', 'ouro', Q(*b, dep(*b)-1.5), 7*r, W, 9))
def peitoral(M, P):
    L = tronco_(M, P, (15, 28, 13.)); R = P.R; r = R.r; T3 = no_tronco(P); o = Ombro(M); QT = Quadro(M, P); QF = Quadro(M, P, y=T3(0, 312, 15)[1]); QM = Quadro(M, P, y=o.o[1])
    _asa(P, L, 'asa_g', QM, (40, 292), [(66, 262), (134, 178), (170, 266), (136, 348), (84, 334)], lambda x, y: 20+x*.06, CH, 26, 4., .24)
    _asa(P, L, 'asa_f', QF, (4, 286), [(20, 268), (90, 240), (104, 292), (62, 322), (16, 296)], lambda x, y: 2+x*.10+x*x*.0028, CH, 13, 3.4, .20); _asa(P, L, 'asa_t', QT, (4, 292), [(18, 270), (92, 242), (108, 296), (72, 342), (16, 312)], lambda x, y: 9-x*.10-x*x*.0024, CH, 14, 3.4, .20)
    for z, c in (('f', T3(0, 286, 20)), ('t', QT(0, 292, 13))): L.append(bola(f'botao{z}', 'ouro', c, 11*r, CH, 12))
    # panos de asa que caem do ombro por fora do braco
    W = {'Chest': .65, 'RightUpperArm': .35}; A = [(84, 330), (92, 338), (98, 346), (92, 356)]; B = arcos([(214, 504), (168, 478), (202, 594), (150, 500), (96, 404)], -.16, 5); dp = lambda x, y: 34+(y-330)*.05; par(L, recorte(P, 'asa_p', QM, linha(A, len(B)), B, dp, W, morc(P, 20), 9)); 
    for i, (a, b) in enumerate((((84, 330), (214, 504)), ((98, 346), (202, 594)))): m = ((a[0]+b[0])/2+8, (a[1]+b[1])/2-12); par(L, fio_(f'asa_pf{i}', 'ouro', [QM(*p, dp(*p)-2) for p in (a, m, b)], 3.6*r, W, 6, 11)); par(L, bola(f'asa_pb{i}', 'ouro', QM(*b, dp(*b)-2), 7*r, W, 9))
    return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_vestido(M, V); L = calcao(M, P, 'perna', [(585, 6), (650, 12), (720, 20), (780, 26), (820, 22), (842, 12), (852, 4)], 1.5, 2.2)
    S = Cone(M, P, [(430, 4, 4), (470, 16, 12), (510, 48, 34), (560, 92, 68), (610, 112, 86), (660, 112, 86), (710, 94, 72), (760, 66, 50)]); S2 = Cone(M, P, [(430, 6, 6), (500, 44, 30), (560, 98, 60), (640, 130, 78), (720, 134, 80), (790, 114, 66), (840, 96, 58)])
    def lt(T, g): P.mat(T, 'amar', -.5); T.tinta(P.C['amar'][2], (np.hypot((g['u']-.5)*1.5, g['v']-.50)-.34)*60); T.tinta(P.C['amar'][1], abs(np.mod(g['v']*7+.35*np.sin(np.pi*g['u']), 1)-.5)*g['L']/7-1.); T.tinta(P.C['amar'][1], (np.minimum(g['u'], 1-g['u'])-.10)*g['h']*1.2); T.tinta(TINTA, np.minimum(g['u'], 1-g['u'])*2*g['h']-5.6); T.tinta(TINTA, g['fim']-5.); T.tinta(P.C['ouro'][0], g['fim']-4.)
    for i in range(8):
        a0 = 45*i; L += painel(M, P, S, f'lanterna{i}', [(a0, y) for y in (456, 540, 620, 696)], [(a0+45, y) for y in (456, 540, 620, 696)], 6, W, lt, 7, 13, tras='vinho', barra=lambda u: 58*(1-abs(2*u-1))**.9); L.append(fio_(f'nerv{i}', 'ouro', [S(y, a0, 9*r) for y in (470, 505, 545, 590, 640, 696)], 4*r, W, 7, 16)); L.append(bola(f'nerv_b{i}', 'ouro', S(696, a0, 9*r), 8*r, W, 9)); L.append(bola(f'nerv_c{i}', 'ouro', S(754, a0+22.5, 7*r), 6.6*r, W, 9))
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; q = lambda C: [(vi(a), y) for a, y in C]; pn = lambda nm, E, D, e, p, nu=9, nv=12, tr='vinho': par(L, painel(M, P, S2, nm+f, *((q(E), q(D)) if not ft else (q(D), q(E))), e, W, p, nu, nv, tras=tr)); lb = lambda g, d=not ft: np.minimum((g['u'] if d else 1-g['u'])*2*g['h'], g['fim'])
        pn('saia_a', [(20, 450), (34, 520), (54, 590), (66, 680), (62, 760), (50, 800)], [(97, 450), (97, 540), (97, 620), (97, 700), (97, 770), (92, 818)], 7-2*ft, bordo(P, 'pano', 'ouro', 5., None, lb)); pn('saia_b', [(12, 446), (24, 490), (44, 530), (66, 566)], [(97, 446), (97, 490), (97, 530), (92, 580)], 13-2*ft, bordo(P, 'pano', 'ouro', 4.6, None, lb), 9, 7)
        z = 0 if not ft else 180; L += painel(M, P, S2, f'saia_m{f}', [(z-15, 444), (z-14, 480), (z-19, 520)], [(z+15, 444), (z+14, 480), (z+19, 520)], 10, W, bordo(P, 'amar', 'ouro', 4.), 6, 6, tras='vinho')
    # cinto
    for j, (y, c, a, b) in enumerate(((436, 'vinho', 14, 5), (420, 'ouro', 3.6, 4.6), (452, 'ouro', 3.6, 4.6))): L.append(aro(f'cinto{j}', c, np.array([S(y, a_, (9+2*(j > 0))*r) for a_ in np.arange(0, 360, 12)]), a*r, b*r, UP, w_saia if False else (lambda V: w_saia(M, V)), 8))
    c = S(436, 0, 18*r); fr = norma((S(436, 0, 40)-S(436, 0, 0))*[1, 1, 0]); L += [torno('fivela_f', 'vinho', c, fr, UP, [(-5*r, 13*r), (1*r, 13*r), (2*r, 1)], HP, 16), roda('fivela', 'ouro', c+fr*r, fr, UP, 15*r, 4.6*r, HP, 20)[0]]
    # cauda enrolada: gruda na lanterna
    c0 = S(566, 24, 24*r); n0 = norma((S(566, 24, 40)-S(566, 24, 0))*[1, 1, .3]); q, _, _, _ = plano(c0, n0, UP); lad = 1 if q(1, 0)[0] > q(0, 0)[0] else -1
    sp = [(x, y) for t in np.linspace(0, 1, 15) for h in [38*(1-t)**.8+6] for an in [70-560*t] for x, y in [(h*np.cos(G(an)), h*np.sin(G(an)))]]; X = [S(456, 6, 24*r), S(476, 9, 26*r), S(500, 14, 24*r)]+[q(lad*x*r, y*r, 0) for x, y in sp]; C = linha(X, 60); rr = np.interp(np.linspace(0, 1, 60), [0, .12, .28, .5, .75, 1], [6, 9, 15, 15, 9, 3.4])*r; L.append(cano('cauda', 'cauda', C, rr, rr*.9, n0, 9, W, 1.6))
    ponto(P, 'cauda', lambda T, g=None: (lambda i: (P.mat(T, 'vinho', -.3), T.tinta(P.C['pano'][0], np.where(np.mod(i, 6) < 2.2, -1.5, 1.5))))(((T.P[:, None]-C[None])**2).sum(2).argmin(1)))
    for i in range(4, 58, 5): d = norma(C[min(i+1, 59)]-C[i-1]); L.append(roda(f'cauda_a{i}', 'ouro', C[i], d, n0, rr[i]*1.04, 2.2*r, W, 12)[0])
    b0 = q(0, -46*r, 4*r); L += [bola(f'cauda_c{i}', 'ouro', S(608+i*9, 24, 25*r), (5.4-.6*i)*r, W, 8) for i in range(3)]
    for s, cor in ((1, 'creme'), (-1, 'pano')): L += petala(P, f'pluma{s}', [S(y, 24+s*lad*d_, 26*r) for y, d_ in ((632, 1), (650, 5), (670, 8), (696 if s < 0 else 688, 9))], 26*r, n0, W, lambda T, g, cor=cor: (P.mat(T, cor, -.24), P.risco(T, g['x'], cor, 0), T.tinta(P.C[cor][1], abs(np.mod(g['v']*6-abs(g['x'])*.05, 1)-.5)*10-.8), T.tinta(TINTA, g['d']-1.2)), (.3, .9, 1., .7, .04), .2, 7, 5)
    return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'mao', 'braco', .42, 6., 4.6); par(L, l.aro_m('punho', 'ouro', -4, 8*g, 6*g, 5.)); [par(L, l.aro(f'an{i}', 'ouro', k, (7.6-i)*g, 6*g, 5.)) for i, k in enumerate((.42, .54, .84))]; return L
def botas(M, P):
    dy = lambda a: 22*max(np.cos(G(a)), 0)**4-6*max(-np.cos(G(a)), 0); b, L, y0, yn = bota_(M, P, 846, 'sola', 2., 17, ((0, 9.), (.4, 4.6), (1., 5.)), dy, bico=4); r = P.R.r; par(L, b.aro('boca', 'ouro', y0, 6*r, 5*r, 9*r, dy)); par(L, b.aro('torn', 'ouro', yn-4*r, 6.4*r, 5*r, 7*r, lambda a: 14*np.cos(G(a))**3)); bico_curvo(M, P, b, L, 'bronze'); return L
TEX = dict(capacete=1024, peitoral=1536, calca=1536)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
