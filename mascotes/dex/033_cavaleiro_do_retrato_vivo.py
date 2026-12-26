"""033 Cavaleiro do retrato, refeito do zero pela ficha: esgrimista esguio de elmo de serpente, gola alta, ombreiras de cabeca de cobra, casaca de duas abas com vara de bambu, florete, cauda de serpente e o retrato em pipa; sem boca.
Medidas lidas na ficha com regua. O retrato e pintado como na ficha (o espelho ao vivo fica no 033 original). Do original so vem as animacoes; ele nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from guerreiro_vivo import *
_VD, _CR, _OU, _NG, _VI = ('1f5540', '143a2c'), ('fdf0d2', 'dcc6a0'), ('f0b440', 'b87a20'), ('45414c', '2c2933'), ('962446', '641430'); verde, creme, ouro, negro, vinho = (dupla(*c) for c in (_VD, _CR, _OU, _NG, _VI)); VD, VDE, CR, CRE, OU, OUE, NG, NGE, VI, VIE, TINTA = map(c1, (*_VD, *_CR, *_OU, *_NG, *_VI, '100e14'))
R = Regua(.00118, 835, 922); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); H = ReguaD(.00118, 842, 922); h_ = lambda a, X, Y: tuple(H.p(a * K, X, Y)); m = Mascote('Cavaleiro do retrato', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 832, 400), p(0, 830, 345), p(0, 842, 160), p(76, 838, 205), p(110, 838, 325), p(152, 820, 440), p(32, 832, 420), p(46, 834, 615), p(50, 838, 862))
m.osso('saia', 'quadril', p(30, 838, 362), True); m.osso('espada', 'mao_D', p(-160, 806, 480)); m.osso('gola', 'tronco', p(0, 838, 185))
fr = lambda t, k, s=None: (t.cor(OU, k), t.cor(OUE, k & s) if s is not None else None)
# ---- corpo de tunica verde com peito creme
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VD); t.cor(VDE, t.n[..., 1] < -.25); f = X < 836; w = np.interp(Y, [180, 215, 330], [42, 38, 7]); t.cor(CR, f & (a < w)); t.cor(CRE, f & (a < 1.2) & (Y < 330)); t.cor(CRE, f & (a < w) & (a > w - 5)); fr(t, f & (abs(a - w - 9 - (Y - 215) * .10) < 1.8) & (Y > 235)); fr(t, ~f & (abs(a - np.interp(Y, [190, 330], [50, 8])) < 2)); t.cor(NG, Y > 405); t.cor(NGE, (Y > 405) & (t.n[..., 1] < -.3)); return t.img
tronco_(m, R, [(476, 832, 832, 0), (458, 856, 808, 20), (425, 870, 794, 42), (392, 868, 796, 45), (355, 858, 802, 36), (322, 856, 802, 31), (285, 864, 790, 42), (245, 868, 780, 56), (212, 866, 784, 58), (190, 860, 800, 40), (172, 858, 818, 22), (140, 860, 824, 17)], (385, 335), corpo_, 1.8)
B = [p(a, X, Y) for a, X, Y in ((44, 790, 196), (40, 778, 232), (24, 780, 280), (10, 790, 326))]; friso(m, 'tronco', B, 4.6 * K, ouro, True, 6); [aneis(m, 'tronco', suave(np.array(B), 2), i, 7 * K, ouro) for i in (2, 4)]
# ---- gola alta de duas pontas
def gola(t): t.cor(VD); t.cor(VDE, t.c > .5); fr(t, (t.r > .82) | (t.c < .10), t.c > .5); t.cor(VI, t.c > .995); return t.img
chapa(m, 'gola', [[p(a, X, Y) for a, X, Y in l] for l in ([(8, 794, 206), (26, 804, 190), (30, 838, 184), (22, 868, 184), (0, 874, 184)], [(14, 790, 184), (32, 802, 172), (35, 838, 166), (25, 870, 166), (0, 877, 166)], [(26, 788, 158), (40, 800, 148), (40, 838, 148), (28, 872, 148), (0, 880, 148)])], 5 * K, gola, (.3, .1, 1), True, 1.6)
def nolaco(o, c, r): no_laco(m, o, c, r * K, r * .26 * K, vinho, (0, 0, 1), 4); bola(m, o, tuple(V(*c) + V(0, 0, -.2 * r * K)), r * .55 * K, vinho, n=7)
petala(m, p, K, 'gola', [(0, 792, 172, 9), (0, 782, 196, 12), (0, 774, 236, 0)], folha_(*_VI), (0, 0, 1), False, 4, 3); nolaco('gola', p(0, 774, 198), 15)
# ---- ombreiras de cabeca de cobra
def omb(k): return lambda t: (t.cor(VD), t.cor(VDE, t.r > .62), fr(t, (t.r > .82) | (t.c < .09) | (t.c > .91), (t.r > .82) & (t.c > .5)), fr(t, k and (abs(t.r - .44 - .55 * abs(t.c - .5)) < .035)), t.cor(OU, (abs(t.r - .60) < .045) & (abs(abs(t.c - .5) - .25) < .05)) if k else None, t.cor(VDE, t.c > .995), t.img)[-1]
chapa(m, 'braco', [[p(*q) for q in l] for l in ([(86, 800, 232), (96, 806, 216), (102, 838, 206), (96, 872, 216), (86, 880, 232)], [(108, 798, 256), (118, 806, 240), (124, 838, 234), (118, 872, 240), (108, 880, 256)], [(110, 806, 280), (120, 814, 266), (132, 838, 262), (120, 864, 266), (110, 872, 280)])], 5 * K, omb(False), (.7, .8, 0), True, 1.5)
chapa(m, 'braco', [[p(*q) for q in l] for l in ([(38, 796, 198), (44, 806, 180), (48, 838, 172), (44, 872, 180), (38, 882, 198)], [(74, 788, 204), (84, 802, 178), (90, 838, 166), (84, 876, 178), (74, 890, 204)], [(100, 788, 220), (114, 802, 194), (122, 838, 180), (114, 876, 194), (100, 890, 220)], [(106, 796, 232), (126, 808, 214), (146, 838, 198), (126, 868, 214), (106, 882, 232)])], 7 * K, omb(True), (.6, 1, 0), True, 1.7)
# ---- bracos
def pele(t): t.cor(NG); t.cor(NGE, volta(t, 235) > .4); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((64, 838, 202, 18, 22), (80, 838, 222, 20, 24), (94, 838, 262, 16, 19), (108, 838, 318, 12.5, 15), (122, 834, 356, 15, 17), (140, 825, 408, 11, 12), (152, 820, 440, 9.5, 11), (155, 816, 456, 10, 12))], (325, 440), pele, 1.4, 11)
def man(t): e = t.c > .55; t.cor(VD); t.cor(VDE, e); t.cor(CR, abs(t.c - .42) < .075 - .05 * t.r); b = (t.r < .11) | (t.c < .06) | (t.c > .94); fr(t, b, e); t.cor(CR, t.r > .88); t.cor(VI, t.c > .995); return t.img
cano(m, p, K, 'antebraco', (110, 838, 325), (152, 820, 440), ((-.04, 24, 28), (.22, 24, 6), (.60, 17, 0), (.86, 15, 0), (.97, 20, 0)), (-115, 240), 5, man)
fecha(m, p(-160, 806, 480), K, 1.0, -1, negro, negro); dedos(m, p(157, 814, 458), K, 1.02, 1, negro, negro)
# ---- florete de guarda de serpente
e0, dE = V(*p(-160, 806, 480)), uni(V(-.30, -.90, .22)); u1 = uni(np.cross(dE, V(0, 0, 1))); w1 = np.cross(dE, u1); P_ = lambda a, b, c=0.: tuple(e0 + (dE * a + u1 * b + w1 * c) * 1.12)
m.tubo('espada', [(*P_(-.060, 0), .0085, .0085), (*P_(.034, 0), .0085, .0085)], verde, 7, livre=True); m.tubo('espada', [(*P_(-.084, 0), 0, 0), (*P_(-.072, 0), .013, .013), (*P_(-.058, 0), .007, .007)], ouro, 7, livre=True)
friso(m, 'espada', [P_(-.058, .004), P_(-.040, .038), P_(-.004, .046), P_(.032, .034), P_(.044, 0), P_(.036, -.034), P_(.022, -.054)], .0060, ouro, False, 6); m.tubo('espada', [(*P_(.028, -.046), .007, .007), (*P_(.020, -.062), .012, .009), (*P_(.028, -.080), .009, .007), (*P_(.034, -.092), 0, 0)], ouro, 7, livre=True); friso(m, 'espada', [P_(.040, .012, .004), P_(.062, .026, .004), P_(.076, .012, .006), P_(.066, -.010, .006)], .0046, ouro, False)
m.tubo('espada', [(*P_(.034, 0), .0085, .005), (*P_(.24, 0), .0055, .004), (*P_(.470, 0), 0, 0)], creme, 4, livre=True, tampa=False, dens=1.2); bola(m, 'espada', P_(.062, 0), .012, ouro, n=7)
# ---- pernas longas, joelheira de cobra, greva e sapato
def cal(t):
    Y = R.Y(t.y); t.cor(NG); t.cor(NGE, volta(t, 240) > .4); g = Y > 640; q = g & (volta(t, 62) > .05 - .5 * (Y > 700)); t.cor(VD, q); t.cor(VDE, q & (volta(t, 120) > .6)); t.cor(CR, g & (Y < 850) & (volta(t, 6) > .984)); fr(t, g & (abs(Y - 672 - 34 * np.clip(volta(t, 0), 0, 1)) < 3) & (volta(t, 0) > -.2)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((26, 832, 412, 24, 36), (36, 830, 450, 28, 39), (40, 828, 520, 25, 34), (46, 832, 600, 18, 22), (46, 836, 640, 20, 24), (45, 842, 700, 19, 24), (46, 842, 780, 14, 18), (50, 838, 850, 12, 15), (51, 836, 872, 15, 18))], (615, 862), cal, 1.7, 13)
def joe(t): e = t.c > .5; t.cor(VD); t.cor(VDE, e); fr(t, (t.r > .80) | (t.c < .09) | (t.c > .91), e); fr(t, abs(t.r - .50 + .4 * abs(t.c - .5)) < .05); d = np.hypot((t.r - .22) / .15, (t.c - .5) / .15); fr(t, d < 1); t.cor(VDE, d < .6); return t.img
chapa(m, 'canela', [[p(*q) for q in l] for l in ([(16, 818, 592), (30, 796, 578), (46, 788, 574), (62, 796, 578), (74, 818, 592)], [(12, 818, 606), (26, 786, 598), (46, 774, 594), (66, 786, 598), (80, 818, 606)], [(14, 820, 622), (28, 788, 630), (46, 776, 628), (64, 788, 630), (78, 820, 622)], [(22, 822, 632), (34, 800, 644), (46, 792, 656), (58, 800, 644), (70, 822, 632)])], 6 * K, joe, (0, 0, 1), True, 1.7)
meia(m, p, K, 'canela', [(50, 838, 848, 18, -14), (51, 837, 872, 25, -14)], (-165, 165), 5, lambda t: (t.cor(CR), t.cor(CRE, t.c > .6), t.img)[-1], 13)
def sap(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K - 56; t.cor(VD); t.cor(VDE, t.n[..., 1] < -.2); d = X - 806 - abs(a) * 1.0; t.cor(NG, (d > 4) & (X < 846)); fr(t, abs(d) < 3.4); t.cor(CR, Y > 914); return t.img
m.tubo('pe', [(*p(a, X, Y), w * K, h * K) for a, X, Y, w, h in ((52, 866, 892, 12, 14), (53, 854, 886, 18, 22), (55, 826, 892, 22, 24), (58, 798, 904, 27, 17), (61, 774, 911, 20, 10), (63, 752, 916, 4, 4))], sap, 12, (0, 1, 0), True, 1.6); m.tubo('pe', [(*p(52, 854, 900), 15 * K, 14 * K), (*p(52, 855, 922), 13 * K, 12 * K)], creme, 8, (0, 0, 1), True)
# ---- cinto, no, fitas, bicos e aba curta
for y, k in ((334, 1), (348, 1.06)): aro(m, 'quadril' if y > 340 else 'tronco', p(0, 830, y), 36 * k * K, 34 * k * K, 5.4 * K, vinho, 13, (0, 1, 0))
nolaco('quadril', p(0, 788, 342), 20); [friso(m, 'quadril', [p(3 * s, 792, 356), p(8 * s, 786, 384), p(12 * s, 784, 424)], 4 * K, vinho, False, 5) for s in (1, -1)]
petala(m, p, K, 'quadril', [(10, 794, 372, 8), (26, 786, 424, 15), (27, 784, 512, 0)], folha_(*_CR), (.2, 0, 1), True, 4, 4)
def curta(t): t.cor(VD); t.cor(VDE, t.c > .55); fr(t, (t.r > .88) | (t.c < .10), t.c > .55); t.cor(VI, t.c > .995); return t.img
chapa(m, 'quadril', [[p(*q) for q in l] for l in ([(10, 792, 352), (30, 798, 350), (38, 832, 350), (28, 864, 350), (0, 870, 350)], [(38, 786, 384), (56, 800, 384), (60, 834, 388), (42, 874, 392), (0, 882, 392)], [(66, 790, 412), (78, 804, 420), (80, 836, 424), (50, 880, 440), (0, 888, 470)])], 5 * K, curta, (.6, 0, .3), True, 1.5)
# ---- casaca: painel de bambu por fora e pano vinho por dentro
G = [[(24, 822, 366), (34, 832, 362), (42, 846, 364)], [(60, 822, 500), (78, 848, 505), (98, 876, 512)], [(94, 838, 640), (122, 876, 655), (152, 918, 670)], [(122, 852, 750), (164, 906, 776), (206, 966, 800)], [(140, 862, 815), (196, 942, 856), (258, 1024, 906)]]; G = [[p(*q) for q in l] for l in G]; O_ = V(*p(174, 922, 768))
def aba(t):
    d = t.c > .5; t.cor(CR); t.cor(CRE, d & (t.r > .5) & (t.c > .86)); q = t.c > .16 + .95 * t.r; t.cor(VD, q | (t.r < .16)); t.cor(VDE, (q | (t.r < .16)) & (t.c > .80)); s, u = (t.r - .775) / .135, (t.c - .46) / .30; e = np.hypot(s + .25 * u, u); fr(t, e < 1.16); t.cor(VD, e < 1); t.cor(VDE, (e < 1) & (u > .35)); fr(t, t.r > .955); fr(t, t.c < .05); t.cor(VI, t.c > .995); return t.img
def verso(t): t.cor(VI); t.cor(VIE, t.c > .5); return t.img
chapa(m, 'saia', G, 4 * K, aba, (.3, .1, 1), True, 2.1); G_ = np.array(G, float); N_ = uni(np.cross(np.gradient(G_, axis=1), np.gradient(G_, axis=0))); N_ = N_ * np.sign(N_ @ V(-.3, -.1, -1))[..., None]; chapa(m, 'saia', [[tuple(q) for q in l] for l in G_ + N_ * 6 * K], 3 * K, aba, (-.3, -.1, -1), True, 1.6)      # as costas da aba repetem o desenho da frente
V_ = [l[2] for l in G]; friso(m, 'saia', V_, 6 * K, ouro, True, 7); [aneis(m, 'saia', suave(np.array(V_), 3), i, 9.5 * K, ouro) for i in (3, 6, 8, 10)]; friso(m, 'saia', [V_[-1], G[-1][1], G[-1][0]], 4.5 * K, ouro, True, 5)
chapa(m, 'saia', [[p(*q) for q in l] for l in ([(3, 874, 372), (20, 870, 370), (38, 856, 368)], [(6, 900, 510), (36, 890, 508), (66, 872, 508)], [(12, 924, 640), (50, 912, 646), (90, 880, 660)], [(30, 944, 766), (66, 926, 784), (106, 876, 812)])], 5 * K, lambda t: (t.cor(VI), t.cor(VIE, t.c > .45), t.cor(VD, t.c > .995) if 0 else None, t.img)[-1], (.1, 0, 1), True, 1.2)
# ---- cauda de serpente
def cob(t):
    t.cor(VD); t.cor(VDE, t.n[..., 1] < -.4); b = np.cos(t.u * 2 * np.pi - 3.9) > .30; t.cor(CR, b); t.cor(CRE, b & (t.n[..., 1] < -.4)); fr(t, abs(np.cos(t.u * 2 * np.pi - 3.9) - .30) < .10)
    for s0 in (.30, .78): d = np.hypot((t.v - s0) / .15, (np.cos(t.u * 2 * np.pi - .6) - 1) / .42); fr(t, d < 1); t.cor(VDE, d < .72)
    return t.img
cauda(m, [(*p(a, X, Y), r * K) for a, X, Y, r in ((14, 862, 396, 16), (50, 888, 416, 22), (104, 926, 428, 24), (164, 960, 440, 25), (204, 988, 476, 25), (212, 996, 522, 23), (194, 976, 562, 18), (206, 984, 596, 9))], cob, (0, 3), 11, dens=1.6); q = p(208, 988, 602); no(m, 'cauda2', q, 13 * K, vinho, (0, 1, 0), False, 8)
for d, L in ((-1, 118), (1, 128)): petala(m, p, K, 'cauda2', [(208 + d * 3, 988, 608, 4), (208 + d * 18, 990 + d * 10, 656, 15), (208 + d * 32, 990 + d * 20, 602 + L, 0)], folha_(*_VI), (.3, 0, 1), False, 4, 4)
# ---- retrato em pipa
C_ = [p(*q) for q in ((30, 862, 350), (80, 900, 378), (150, 948, 388), (214, 990, 372), (246, 1010, 338), (250, 1014, 300))]; m.osso('fita1', 'tronco', C_[0]); m.osso('fita2', 'fita1', C_[3]); friso(m, 'fita1', suave(np.array(C_[:4]), 2), 5 * K, vinho, False, 7); friso(m, 'fita2', suave(np.array(C_[3:]), 2), 5 * K, vinho, False, 7); no(m, 'fita2', C_[-1], 10 * K, vinho, (0, 1, 0), False, 8)
c0 = V(*p(250, 1014, 152)); F = [c0 + V(x, y, 0) * K for x, y in ((0, 134), (72, 0), (0, -134), (-72, 0))]
def ret(t):
    d = (t.p - c0) / K; x, y = d[..., 0], d[..., 1]; t.cor(CR)
    def P(q, c=None):
        q = np.array([(a - 508, 158 - b) for a, b in q], float)
        if c is not None: o = q.mean(0); t.cor(TINTA, poli(x, y, [tuple(o + (v - o) * 1.09) for v in q])); t.cor(c, poli(x, y, [tuple(v) for v in q]))
        return poli(x, y, [tuple(v) for v in q])
    P([(462, 220), (470, 196), (492, 180), (524, 180), (546, 196), (554, 220), (530, 236), (508, 250), (484, 236)], VD); P([(494, 184), (522, 184), (508, 230)], CR); P([(470, 142), (546, 142), (530, 162), (508, 186), (486, 162)], CR); P([(462, 140), (474, 120), (508, 108), (542, 120), (554, 140), (508, 156)], VD); e = np.hypot(x / 15, (y - 34) / 6.5); t.cor(OU, e < 1); t.cor(VD, e < .6)
    t.cor(TINTA, P([(478, 146), (502, 160), (488, 157)]) | P([(538, 146), (514, 160), (528, 157)])); e = np.hypot(x, y + 40); t.cor(TINTA, e < 11); t.cor(VI, e < 9.5); t.cor(CR, e < 3)
    for q in ([(500, 88), (512, 78), (514, 66), (524, 58), (518, 68), (516, 80)], [(556, 190), (566, 176), (560, 170), (572, 156), (564, 172), (570, 178)], [(492, 262), (504, 252), (500, 246), (512, 236), (504, 247), (508, 253)]): t.cor(VI, P(q))
    return t.img
for s in (1, -1): m.placa('fita2', [q + V(0, 0, .002 * s) for q in F], ret, None, (0, 0, s), False, 3., livre=True)
friso(m, 'fita2', F, 7 * K, verde, False, 5, True); friso(m, 'fita2', [c0 + (q - c0) * .93 + V(0, 0, 2.4 * K) for q in F], 2.6 * K, ouro, False, 4, True); [m.tubo('fita2', [(*(q + V(0, 21 * K, 0)), 0, 0), (*q, 14 * K, 11 * K), (*(q - V(0, 21 * K, 0)), 0, 0)], ouro, 4, livre=True) for q in F]
# ---- elmo de serpente sobre mascara em bico
def elmo(t):
    X, Y, a = H.X(t.z), H.Y(t.y), abs(t.x) / K; f = X > 826; e = np.where(f, np.minimum(84 + 25 * np.clip(1 - a / 46, 0, 1), 140), np.interp(X, [757, 800, 826], [84, 80, 84])); cap = Y < e
    t.cor(CR); t.cor(CRE, (X < 826 + .75 * (Y - 84)) | (t.n[..., 1] < -.75)); t.cor(CRE, f & (abs(a - np.interp(Y, [108, 146], [28, 4])) < .9) & (Y > 108)); t.cor(NG, (Y > 103) & (X < np.interp(Y, [103, 113, 150], [786, 806, 872]))); u_, v_ = (a - 27) * .90 - (Y - 96) * .44, (a - 27) * .44 + (Y - 96) * .90
    t.cor(OU, (Y < e + 4.5) & ~cap); t.cor(VD, cap); t.cor(VDE, cap & (t.n[..., 1] < .35) & (t.n[..., 2] < .1)); d = np.hypot((X - 856) / 30, a / 24); u = cap & (Y < 80); t.cor(OU, u & (d < 1)); t.cor(VD, u & (d < .74)); t.cor(OU, u & (abs(a - np.interp(X, [770, 800, 828], [6, 26, 23])) < 1.9) & (X < 830)); t.cor(TINTA, f & (abs(v_) < 11 * np.clip(1 - np.abs(u_ / 23) ** 1.75, 0, 1))); return t.img
G = []
for Y, b, f, l in ((52, 822, 846, 0), (54, 806, 860, 22), (61, 788, 876, 42), (71, 770, 890, 56), (83, 755, 904, 65), (96, 766, 899, 57), (108, 776, 894, 50), (113, 792, 892, 44), (126, 828, 890, 30), (139, 864, 888, 13), (150, 884, 886, 0)): c, d = (b + f) / 2, (f - b) / 2; G.append([H.p(l * K * np.sin(g) ** 1.12 if 0 < g < 3.14 else 0, c + d * np.cos(g), Y) for g in np.linspace(0, np.pi, 13)])
molde(m, 'cabeca', G, elmo, 3.6); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
for s in (1, -1): m.tubo('cabeca', [(*h_(48 * s, 806, 104), 6 * K, 5 * K), (*h_(52 * s, 784, 112), 5 * K, 4 * K), (*h_(54 * s, 768, 113), 0, 0)], creme, 4, tampa=False, livre=True)
src = open(AQUI + '/033_cavaleiro_do_retrato.py', encoding='utf8').read(); exec(compile(src[src.index('mao_peito = lambda'):src.index('m.espelho.update')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 26, .0205, .0088; OC, NO = rv.pousa(m, elmo, 27 * K, H.p(0, 0, 96)[1], .010); NO = uni(NO * V(1, .5, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'fcce58', '1f5540', '100e14', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('cavaleiro do retrato', OC, NO, KO, iris=[[255, 240, 176], [252, 206, 88], [206, 134, 30]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8, sobe=.0045)
CARAS = rv.caras(dict(abre=1.45, bravo=.35, pupila=.3, boca=0, sorriso=0), bravo=dict(bravo=1.3), assustado=dict(abre=1.5), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # mascara sem boca
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
