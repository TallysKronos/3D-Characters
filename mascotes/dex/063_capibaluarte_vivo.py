"""063 Capibaluarte, refeito do zero pela ficha: capivara-fortaleza de elmo menta e focinho quadrado, ombreiras em cupula, antebraco-escudo, saiote de placas, pes de quatro dedos e leque de pipa num ombro so; boca fechada, sem cavidade.
Medidas lidas na ficha com regua. Do 063 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from voo import *
from armadura import *
from cenas import *
from vivo import *
from canino_vivo import *
from chas_vivo import tronco_, cranio
from potro import perna
from voo import poli
MN, MNE, MT, MTE, CR, CRE, OU, OUE, CO, COE, TINTA = map(c1, ('34d49a', '1a9c74', '1a5048', '0d3030', 'fdebd0', 'e2c096', 'fbbb3c', 'cc8618', 'f0664c', 'b43c34', '081c1c')); menta, mato, creme, ouro, coral = duas(MN, MNE), duas(MT, MTE), duas(CR, CRE), duas(OU, OUE), duas(CO, COE)
R = ReguaD(.00145, 860, 722); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Capibaluarte', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 858, 430), p(0, 858, 385), p(0, 880, 236), p(132, 855, 288), p(212, 852, 385), p(232, 866, 466), p(84, 858, 455), p(122, 858, 572), p(140, 850, 668))
m.osso('leque', 'tronco', p(-70, 800, 240)); m.osso('saia', 'quadril', p(105, 858, 430), True); m.osso('laco', 'quadril', p(0, 948, 418)); m.osso('fita1', 'quadril', p(-196, 830, 520)); m.osso('fita2', 'fita1', p(-256, 830, 572))
# ---- tronco escuro e couraca
def corpo_(t): Y = R.Y(t.y); t.cor(MT); t.cor(MTE, (t.n[..., 1] < -.3)); t.cor(CR, (Y > 352) & (Y < 392) & (R.X(t.z) > 860)); t.cor(CRE, (Y > 384) & (Y < 392) & (R.X(t.z) > 860)); return t.img
tronco_(m, R, [(505, 858, 858, 0), (488, 792, 920, 78), (440, 776, 938, 104), (398, 782, 934, 100), (360, 780, 944, 106), (315, 770, 958, 118), (275, 775, 945, 108), (246, 800, 922, 72), (225, 830, 912, 52), (205, 850, 900, 40)], (420, 385), corpo_, 1.6)
def peito(t):
    Y, a = R.Y(t.y), abs(t.x) / K; t.cor(MN); t.cor(MNE, t.n[..., 1] < -.12); t.cor(MNE, (a > 84) & (Y > 300)); d = a / 46 + abs(Y - 300) / 46 < 1; t.cor(CR, d | ((Y > 322 + .0 * a) & (a < np.interp(Y, [322, 372], [24, 8])))); t.cor(CR, Y > 356 - .42 * a); t.cor(CRE, (Y > 356 - .42 * a) & (a > 48))
    for x, y, u, v in ((0, 283, 7, 13), (0, 317, 7, 13), (17, 300, 13, 7)): t.cor(MN, abs((a - x) / u) ** 1.4 + abs((Y - y) / v) ** 1.4 < 1)
    t.cor(TINTA, abs(Y - 356 + .42 * a) < 1.1); return t.img
G = [[p(*q) for q in l] for l in ([(0, 938, 262), (38, 934, 258), (74, 916, 256), (100, 880, 262)], [(0, 966, 294), (46, 960, 292), (88, 934, 294), (114, 880, 300)], [(0, 978, 328), (50, 970, 326), (94, 940, 326), (122, 880, 330)], [(0, 972, 362), (50, 964, 356), (92, 934, 348), (118, 880, 342)], [(0, 950, 392), (40, 948, 378), (78, 930, 364), (108, 885, 352)])]
chapa(m, 'tronco', G, 9 * K, peito, (0, 0, 1), True, 1.8); friso(m, 'tronco', [V(*q) + V(0, .004, .004) for q in G[0]], 7 * K, ouro, True, 7); friso(m, 'tronco', [V(*q) + V(.004, 0, .004) for q in [l[-1] for l in G]], 6.5 * K, ouro, True, 7)
chapa(m, 'tronco', [[p(*q) for q in l] for l in ([(0, 790, 252), (50, 794, 256), (96, 812, 268)], [(0, 758, 300), (58, 764, 302), (112, 800, 306)], [(0, 752, 372), (42, 764, 344), (80, 790, 326)])], 9 * K, lambda t: (t.cor(MN), t.cor(MNE, (t.r > .62) | (t.c > .72)), t.cor(OU, t.r > .92), t.cor(CR, t.c < .06), t.img)[-1], (0, 0, -1), True, 1.2)
for Y, r, X, z in ((250, 74, 868, 52), (232, 62, 872, 44)): chapa(m, 'tronco', [[p((r + e) * np.sin(g), X + (z + e) * np.cos(g), Y + d) for g in np.radians(np.linspace(0, 180, 9))] for d, e in ((-14, -10), (0, 2), (12, 6))], 6 * K, lambda t: (t.cor(CR), t.cor(CRE, (t.r > .7) | (t.c > .995)), t.img)[-1], (1, 0, 0), True, 1.)
# ---- cabeca: elmo menta de aba, focinho quadrado creme
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; lat = abs(t.n[..., 0]) > .55; t.cor(MN); t.cor(MNE, (t.n[..., 1] < -.3)); fo = X > np.interp(Y, [160, 178, 200, 236], [958, 930, 918, 908]); t.cor(CR, fo | (Y > 226)); t.cor(CRE, (fo & (t.n[..., 1] < -.25)) | (Y > 236))
    v = poli(X, Y, [(842, 196), (856, 186), (876, 190), (892, 206), (912, 206), (898, 218), (878, 212), (862, 200)]); t.cor(CR, v & lat); t.cor(MT, poli(X, Y, [(878, 164), (936, 172), (928, 190), (886, 184)]) & (a > 22)); t.cor(TINTA, (X > 968) & (abs(a - 10.5) < 2.6) & (abs(Y - 196) < 9)); t.cor(TINTA, (X > 905) & (abs(Y - 226 + .10 * (X - 940)) < 1.1) & (t.n[..., 1] < .5)); return t.img
m.pecas_antes = len(m.pecas)
Q = [(832, 172, 840, 214, 0), (838, 156, 836, 226, 40), (858, 145, 856, 236, 55), (884, 143, 886, 240, 57), (910, 151, 910, 240, 54), (926, 158, 926, 240, 46), (942, 164, 940, 240, 39), (960, 172, 958, 239, 38), (976, 180, 972, 236, 36), (985, 190, 980, 230, 30), (986, 210, 986, 210, 0)]
def bloco(q, n=17):
    X0, Y0, X1, Y1, w = q; a, b = R.p(0, X0, Y0), R.p(0, X1, Y1); c, s = np.cos, np.sin; pot = lambda v, e: np.sign(v) * abs(v) ** e; return [(a + b) / 2 + (a - b) / 2 * pot(c(g), .62) + V(w * K * abs(s(g)) ** .55 if 0 < g < 3.14 else 0, 0, 0) for g in np.linspace(0, np.pi, n)]
molde(m, 'cabeca', [bloco(q) for q in Q], cara, 3.6); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def aba_(A_, B_, ouro_=0): return lambda t: (t.cor(A_), t.cor(B_, (t.r > .74) | (t.c > .995)), t.img)[-1]
chapa(m, 'cabeca', [[p(*q) for q in l] for l in ([(54, 902, 186), (57, 870, 182), (50, 842, 180), (22, 826, 176), (0, 824, 176)], [(62, 900, 208), (70, 866, 206), (62, 828, 206), (28, 806, 204), (0, 802, 204)])], 6 * K, aba_(MN, MNE), (1, 0, -.4), True, 1.2); chapa(m, 'cabeca', [[p(*q) for q in l] for l in ([(50, 888, 206), (58, 862, 204), (50, 836, 202), (20, 818, 200), (0, 816, 200)], [(58, 884, 226), (70, 856, 228), (62, 816, 228), (26, 796, 226), (0, 792, 226)])], 6 * K, aba_(CR, CRE), (1, 0, -.4), True, 1.2)
chapa(m, 'cabeca', [[p(*q) for q in l] for l in ([(0, 866, 140), (26, 868, 140), (50, 872, 150)], [(0, 908, 146), (26, 910, 147), (52, 912, 160)], [(0, 948, 160), (22, 948, 162), (47, 938, 174)])], 6 * K, lambda t: (t.cor(MN), t.cor(MNE, (t.c > .72) | (t.c > .995)), t.cor(TINTA, abs(t.c - .02) < .012), t.img)[-1], (0, 1, .3), True, 1.2)
def orelha_(t): t.cor(OU); d = np.hypot(abs(t.x) / K - 40, R.Y(t.y) - 143); t.cor(MN, R.X(t.z) < 864); t.cor(CO, (R.X(t.z) > 868) & (d < 12.4)); return t.img
m.tubo('cabeca', [(*p(40, X, 143), r * K, r * K) for X, r in ((858, 0), (858, 15), (866, 19), (878, 19), (882, 15), (880, 12), (876, 11), (876, 0))], orelha_, 14, (0, 1, 0), True, 1.8, tampa=False)
m.tubo('cabeca', [(*p(9.5, X, Y), w * K, 4.5 * K) for X, Y, w in ((972, 224, 8.5), (975, 236, 8.5), (974, 250, 7.5))], creme, 8, (0, 0, 1), True)
# ---- leque de pipa no ombro direito
AR = [(-46, 886, 34), (52, 824, 42), (137, 772, 74), (215, 738, 126), (271, 716, 212), (303, 704, 366)]; H = V(*p(-70, 800, 240)); PA = suave(np.array([p(-a, X, Y) for a, X, Y in AR]), 2)
LIM = [.30, .16, .10, .05, .02, .0, .0, .02, .06, .14, .52]
def leq(t): t.cor(MN); t.cor(MNE, t.c % .2 < .035); b = np.interp(t.c, [0, .15, .5, .85, 1], [.86, .62, .52, .52, .44]); t.cor(CR, (t.r > b - .02) & (t.r < b + .20 * np.sin(np.pi * np.clip(t.c, .02, .98)))); t.cor(MT, t.r < .18); return t.img
chapa(m, 'leque', [[H + (q - H) * (l0 + (1 - l0) * f) + V(0, 0, -.02) * np.sin(np.pi * f) for q, l0 in zip(PA, [.62, .30, .06, .04, .03, .03, .03, .03, .04, .16, .50])] for f in (0, .33, .66, 1.)], 6 * K, leq, (0, 0, 1), False, 1.4)
friso(m, 'leque', PA, 6.5 * K, ouro, False, 8, ponta=True); [friso(m, 'leque', [H, (H + PA[i]) / 2 + V(0, 0, -.018), PA[i]], 4 * K, ouro, False, 7) for i in (2, 4, 6, 8)]; [bola(m, 'leque', PA[i], 10 * K, ouro, n=8) for i in (2, 4, 6, 8)]
no_flor(m, 'leque', tuple(H + V(0, 0, -.012)), 14 * K, 10 * K, coral, (0, 0, -1)); no_flor(m, 'leque', tuple(H + V(0, 0, .012)), 13 * K, 9 * K, coral, (0, 0, 1))
# ---- ombreiras em cupula
IN = [(84, 796, 288), (106, 803, 236), (130, 824, 202), (148, 862, 188), (132, 900, 202), (108, 924, 234), (86, 936, 276)]; FO = [(134, 756, 374), (204, 752, 372), (264, 790, 352), (300, 852, 326), (266, 908, 338), (206, 942, 350), (138, 948, 346)]
def cup(r0, r1, e, dy, pinta): return chapa(m, 'braco', [[V(*p(*a)) * (1 - f) + V(*p(*b)) * f + uni(V(.55, .75, (j - 3) * .28)) * (17 * max(0, np.sin(np.pi * f)) ** .8 + e) * K - V(0, dy * K, 0) for j, (a, b) in enumerate(zip(IN, FO))] for f in np.linspace(r0, r1, 6)], 8 * K, pinta, (.5, 1, 0), True, 1.5)
def om(t):
    t.cor(MN); t.cor(MNE, (abs(t.c - .5) > .40) | (t.c > .995)); s = t.c - .5; c = .46 + .13 * np.sin(s * 9); t.cor(CR, abs(t.r - c) < .085 * np.cos(np.clip(s * 4.2, -1.57, 1.57))); t.cor(CR, t.r > .82); t.cor(CRE, (t.r > .82) & (abs(t.c - .5) > .34)); t.cor(TINTA, abs(t.r - .82) < .010); return t.img
cup(.10, 1.04, -9, 12, lambda t: (t.cor(CRE), t.img)[-1]); G = cup(0, 1, 0, 0, om)
ln = [V(*p(*a)) + V(-.002, .004, 0) for a in IN]; friso(m, 'braco', ln, 8 * K, ouro, True, 8)
no_flor(m, 'tronco', p(92, 950, 282), 12 * K, 8.5 * K, coral, (.2, 0, 1), True); no_flor(m, 'tronco', p(88, 782, 286), 12 * K, 8.5 * K, coral, (.2, 0, -1), True)
# ---- bracos, antebraco-escudo e punho fechado
def braco_(t): Y = R.Y(t.y); t.cor(MT); t.cor(MTE, t.n[..., 0] < -.3); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((110, 856, 270, 40, 46), (140, 855, 296, 50, 56), (186, 853, 346, 44, 50), (212, 852, 386, 38, 44), (226, 856, 424, 40, 46), (232, 866, 462, 32, 36), (232, 872, 484, 34, 38))], (385, 466), braco_, 1.1, 12)
braceleta(m, 'braco', p(192, 853, 352), p(206, 852, 374), 53 * K, 48 * K, 7 * K, creme, True, 12, 1.08); braceleta(m, 'antebraco', p(208, 852, 378), p(216, 852, 394), 52 * K, 52 * K, 8 * K, ouro, True, 12, 1.08); braceleta(m, 'antebraco', p(230, 862, 446), p(233, 867, 464), 44 * K, 42 * K, 7 * K, ouro, True, 12, 1.05)
def esc(t):
    t.cor(MN); t.cor(MNE, (abs(t.c - .5) > .36) | (t.c > .995)); s = t.c - .5; c = .50 + .14 * np.sin(s * 9); t.cor(CR, abs(t.r - c) < .10 * np.cos(np.clip(s * 4.2, -1.57, 1.57))); t.cor(CR, t.r > .84); t.cor(CRE, (t.r > .84) & (abs(s) > .30)); t.cor(OU, (t.r < .10)); t.cor(TINTA, abs(t.r - .84) < .010); return t.img
chapa(m, 'antebraco', [[p(cx + r * np.cos(g), X + r * 1.02 * np.sin(g), Y + bi * np.cos(g) ** 3 if abs(g) < np.pi / 2 else Y) for g in np.radians(np.linspace(-104, 74, 11))] for cx, X, Y, r, bi in ((216, 852, 386, 62, -34), (220, 853, 404, 78, -18), (224, 856, 430, 82, 0), (226, 860, 456, 76, 20), (226, 864, 474, 64, 42))], 8 * K, esc, (1, 0, 0), True, 1.5)
elip(m, 'mao', p(222, 880, 502), (40 * K, 38 * K, 42 * K), mato, True, 12)
for i in range(4): c = p(193 + 19 * i, 922 - 3 * abs(i - 1.5) ** 2, 500); m.tubo('mao', [(c[0], c[1] + y * K, c[2] + z * K, 10.6 * K * r, 13 * K * r) for y, z, r in ((30, -10, .5), (21, 0, 1), (0, 6, 1.05), (-21, -1, 1), (-32, -12, .5))], creme, 8, (0, 0, 1), True)
elip(m, 'mao', p(178, 902, 492), (12 * K, 18 * K, 20 * K), creme, True, 8)
# ---- cinto, no de coral, faixas e saiote de placas
chapa(m, 'quadril', [[p((106 + e) * np.sin(g), 857 + (84 + e) * np.cos(g), Y) for g in np.radians(np.linspace(0, 180, 13))] for Y, e in ((398, 0), (416, 6), (436, 6))], 7 * K, lambda t: (t.cor(CR), t.cor(CRE, t.r > .8), t.cor(OU, (t.r > .70) | (t.r < .12)), t.img)[-1], (1, 0, 0), True, 1.1)
no_laco(m, 'laco', p(0, 954, 416), 29 * K, 5.6 * K, coral, (0, 0, 1), 4); fx = lambda t: (t.cor(CR), t.cor(MN, (t.r > .50) & (t.r < .80)), t.cor(CRE, (t.c > .66) & ((t.r <= .50) | (t.r >= .80))), t.img)[-1]
for L, par in (([(0, 953, 430, 11), (0, 962, 490, 20), (0, 960, 530, 21), (0, 957, 554, 3)], False), ([(14, 949, 430, 9), (36, 954, 484, 14), (48, 950, 524, 15), (52, 948, 536, 9)], True), ([(22, 945, 426, 8), (56, 944, 466, 12), (74, 938, 500, 13), (80, 936, 508, 8)], True)): lamina(m, 'laco', [(*p(a, X, Y), w * K) for a, X, Y, w in L], 5 * K, fx, (.2, 0, 1), 5 * K, par, 1.4)
an = [22, 40, 60, 82, 104, 128, 152, 180]; pe_ = [506, 540, 570, 566, 548, 538, 540, 546]
def sai(t):
    g = np.degrees(np.arctan2(abs(t.x), t.z - R.p(0, 857, 0)[2])); f = (R.Y(t.y) - 430) / (np.interp(g, an, pe_) - 430); s = g / 24; o = f < .36 + .16 * np.sin(s); t.cor(CR); t.cor(MN, o); t.cor(CRE, ~o & (g > 96)); t.cor(MNE, o & (g > 96)); t.cor(MN, abs(f - .72 - .07 * np.sin(s + 1)) < .06); t.cor(OU, (f > .90) | (g < 27) | (abs(g - 96) < 2.4) | (g > 176)); t.cor(TINTA, abs(f - .90) < .010); t.cor(MTE, t.c > .995); return t.img
chapa(m, 'saia', [[p((106 + (rx - 106) * f) * np.sin(g) + (0 if q < 180 else 0), 857 + (86 + (rz - 86) * f) * np.cos(g), 430 + (y - 430) * f) for q, g, y in zip(an, np.radians(an), pe_)] for f in (0, .34, .68, 1.) for rx, rz in ((214, 118),)], 7 * K, sai, (1, 0, 0), True, 1.4)
# ---- pernas: joelheira em V, canela creme, tornozelo de ouro e pe de quatro dedos
def perna_(t): Y = R.Y(t.y); t.cor(MT); t.cor(MTE, t.n[..., 0] < -.3); c = Y > 590; t.cor(CR, c); t.cor(CRE, c & (t.n[..., 2] < -.1)); t.cor(MT, c & (t.n[..., 0] > .5) & (Y < 636)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((66, 858, 428, 46, 56), (88, 858, 468, 58, 68), (108, 860, 520, 56, 62), (122, 858, 572, 48, 52), (130, 852, 612, 46, 48), (137, 848, 650, 50, 52), (141, 848, 684, 58, 62))], (572, 668), perna_, 1.2, 14)
def joe(t): t.cor(CR); t.cor(CRE, abs(t.c - .5) > .34); v = t.r - .30 * (1 - abs(t.c - .5) * 2); t.cor(MN, (t.r > .52) & (t.r < .86)); t.cor(MNE, (t.r > .52) & (t.r < .86) & (abs(t.c - .5) > .30)); t.cor(OU, t.r > .84); t.cor(MTE, t.c > .995); return t.img
chapa(m, 'canela', [[p(cx + r * np.sin(g), X + r * 1.05 * np.cos(g), Y + bi * max(0, np.cos(g)) ** 2) for g in np.radians(np.linspace(-125, 125, 11))] for cx, X, Y, r, bi in ((120, 858, 540, 56, -6), (123, 858, 566, 64, 8), (126, 856, 586, 64, 26), (128, 854, 598, 58, 34))], 7 * K, joe, (0, 0, 1), True, 1.4)
chapa(m, 'canela', [[p(cx + r * np.sin(g), X + r * 1.05 * np.cos(g), Y + bi * max(0, np.cos(g)) ** 2) for g in np.radians(np.linspace(-150, 150, 13))] for cx, X, Y, r, bi in ((137, 848, 640, 54, 4), (139, 848, 654, 66, 14), (140, 848, 666, 68, 18))], 7 * K, lambda t: (t.cor(OU), t.cor(OUE, t.r > .7), t.cor(MTE, t.c > .995), t.img)[-1], (0, 0, 1), True, 1.)
def pe(t): t.cor(MN); t.cor(MNE, (t.n[..., 2] < -.1) | (t.n[..., 1] < -.2)); return t.img
m.tubo('pe', [(*p(a, X, Y), u * K, v * K) for a, X, Y, u, v in ((146, 770, 700, 56, 20), (147, 792, 692, 74, 29), (149, 840, 682, 82, 39), (151, 890, 688, 88, 33), (152, 922, 698, 84, 23))], pe, 14, (0, 1, 0), True)
for i in range(4): d = i - 1.5; X = 922 - 7 * d * d; m.tubo('pe', [(*p(152 + d * f, X + x, Y), u * K, v * K) for x, Y, u, v, f in ((-34, 700, 20, 20, 42), (-8, 694, 24, 27, 46), (24, 700, 24, 22, 48), (46, 710, 18, 12, 49), (52, 715, 9, 6, 49))], creme, 10, (0, 1, 0), True)
# ---- rabiola de losangos
no_flor(m, 'fita1', p(-200, 846, 512), 12 * K, 9 * K, coral, (-1, 0, .5)); friso(m, 'fita1', [p(-206, 846, 514), p(-240, 842, 508), p(-256, 838, 524)], 4 * K, ouro, False, 7)
for o, Y, w, h, A_ in (('fita1', 548, 15, 18, MN), ('fita2', 596, 22, 26, MN), ('fita2', 662, 29, 38, MN)):
    c = V(*p(-256, 838, Y)); m.tubo(o, [(c[0], c[1] + h * K * y, c[2], w * K * k, 8 * K * k) for y, k in ((1, .06), (0, 1), (-1, .04))], lambda t, c=c, w=w, h=h: (t.cor(MN), t.cor(MNE, t.y < c[1] - h * K * .45), t.cor(CR, abs(t.x - c[0]) / (w * K) + abs(t.y - c[1]) / (h * K) < .62), t.cor(MN, abs(t.x - c[0]) / (w * K) + abs(t.y - c[1]) / (h * K) < .30), t.img)[-1], 4, (0, 0, 1), livre=True, dens=1.8); bola(m, o, tuple(c + V(0, h + 3, 0) * K), 6 * K, ouro, n=8)
src = open(AQUI + '/063_capibaluarte.py', encoding='utf8').read(); exec(compile(src[src.index('def palma'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 14, .0215, .0105; OC, NO = rv.pousa(m, cara, 43 * K, R.p(0, 0, 179)[1], .010); NO = uni(V(.80, .20, .56))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'b8ffe4', '1a5048', '081c1c', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('capibaluarte', OC, NO, KO, iris=[[232, 255, 246], [150, 244, 208], [60, 176, 140]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 6, sobe=.005)
CARAS = rv.caras(dict(abre=1.2, bravo=.9, pupila=.35, boca=0, sorriso=0), animado=dict(abre=1.7, bravo=.4, pupila=.5), bravo=dict(bravo=1.3), assustado=dict(abre=2., pupila=.3), dormindo=dict(arco=.2), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # boca fechada, sem mandibula
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
