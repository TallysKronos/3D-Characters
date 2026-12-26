"""030 Alvacordo, refeito do zero pela ficha: lobo adulto de juba branca, couraca creme de losango verde, ombreiras de duas camadas, faixas nas costas, laminas de arco presas aos antebracos e cauda de penacho; boca so em traco, sem cavidade.
Medidas lidas na ficha com regua. Do 030 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from guerreiro_vivo import *
_PT, _CR, _TE, _OU, _RB = ('45444e', '2c2b34'), ('fbf1e6', 'd9c8ba'), ('147a72', '0c5450'), ('e0a848', 'a87428'), ('d42a24', '8e1818'); preto, creme, teal, ouro, rubi = (dupla(*c) for c in (_PT, _CR, _TE, _OU, _RB)); PT, PTE, CR, CRE, TE, TEE, TINTA = map(c1, (*_PT, *_CR, *_TE, '120e16'))
R = Regua(.0013, 940, 828); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Alvacordo', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 935, 440), p(0, 935, 375), p(0, 948, 165), p(98, 948, 215), p(126, 948, 318), p(170, 953, 425), p(46, 932, 450), p(76, 942, 588), p(86, 950, 752))
m.osso('fita', 'tronco', p(76, 1005, 225), True); m.osso('juba', 'cabeca', p(0, 975, 110)); m.osso('orelha', 'cabeca', p(28, 944, 80), True)
# ---- corpo
def corpo_(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(PT); t.cor(PTE, (t.n[..., 1] < -.25) | (Y < 196)); return t.img
tronco_(m, R, [(505, 932, 932, 0), (488, 965, 902, 28), (455, 984, 880, 52), (420, 988, 874, 61), (385, 984, 878, 56), (350, 984, 884, 49), (315, 990, 884, 55), (275, 1002, 872, 74), (238, 1004, 874, 82), (212, 994, 886, 62), (185, 978, 902, 36), (155, 972, 906, 30)], (425, 365), corpo_, 1.6)
def peito(t):
    a, Y = abs(t.x) / K, R.Y(t.y); t.cor(CR); t.cor(CRE, t.r > .80 - .3 * t.c); t.cor(CRE, abs(Y - (300 - .55 * a)) < 1.6); t.cor(CRE, (abs(Y - (222 + .30 * a)) < 1.6) & (a > 34)); t.cor(PTE, t.c > .995); return t.img
chapa(m, 'tronco', [[p(*q) for q in l] for l in ([(0, 878, 200), (30, 882, 194), (60, 902, 192), (80, 938, 204)], [(0, 862, 240), (36, 866, 236), (70, 886, 236), (88, 940, 240)], [(0, 862, 272), (36, 868, 270), (68, 890, 268), (82, 940, 272)], [(0, 868, 308), (24, 874, 302), (48, 892, 296), (62, 938, 298)], [(0, 876, 346), (5, 877, 340), (12, 880, 330), (20, 886, 318)])], 7 * K, peito, (0, 0, 1), True, 1.6)
chapa(m, 'tronco', [[p(*q) for q in l] for l in ([(0, 996, 196), (46, 992, 196), (80, 960, 206)], [(0, 1014, 240), (46, 1010, 240), (90, 962, 244)], [(0, 1012, 284), (40, 1006, 274), (78, 960, 272)], [(0, 1000, 330), (26, 998, 312), (58, 960, 294)])], 7 * K, peito, (0, 0, -1), True, 1.3)
for y, w, b in ((338, 50, 28), (368, 55, 30), (398, 60, 30)): friso(m, 'tronco' if y < 360 else 'quadril', [p(-w, 926, y - 4), p(-w * .52, 890, y + b * .46), p(0, 880, y + b), p(w * .52, 890, y + b * .46), p(w, 926, y - 4)], 4.6 * K, creme, False, 5)
for y, w, b in ((340, 48, 26), (372, 54, 28)): friso(m, 'tronco' if y < 360 else 'quadril', [p(-w, 950, y - 4), p(-w * .5, 988, y + b * .46), p(0, 992, y + b), p(w * .5, 988, y + b * .46), p(w, 950, y - 4)], 4.6 * K, creme, False, 5)
# losango, bolas e cordas do peito
gem = lambda c, w, h, e, pinta: m.tubo('tronco', [(*(V(*c) + V(0, 0, z * K)), w * f * K, h * f * K) for z, f in ((-6, 1), (e, .82), (e + 4, 0))], pinta, 4, (0, 1, 0), dens=1.4)
gem(p(0, 858, 260), 22, 36, 4, ouro); gem(p(0, 853, 260), 15, 27, 4, teal); [bola(m, 'tronco', p(0, 854, y), 4.6 * K, ouro, False, 7) for y in (224, 297)]; bola(m, 'tronco', p(65, 878, 264), 9 * K, ouro, True, 8); fio(m, 'tronco', [p(65, 874, 264), p(40, 858, 262), p(19, 853, 260)], 2.6 * K, rubi)
no(m, 'tronco', p(66, 892, 196), 12 * K, rubi, (0, 0, 1), True, 8); [fio(m, 'tronco', [p(66 + d, 884, 202), p(67 + d * 1.6, 874, 224), p(65 + d * 2, 870, 250)], 2.4 * K, rubi) for d in (-5, 0, 5)]
# ---- ombreiras
def omb(w): return lambda t: (t.cor(CR), t.cor(CRE, (t.r > w) | (t.c > .72)), t.cor(TE, (abs(t.c - .46) < .15) & (t.r > .34) & (t.r < .66)), t.cor(TEE, (abs(t.c - .46) < .15) & (t.r > .50) & (t.r < .66)), t.cor(PTE, t.c > .995), t.img)[-1]
def ombb(t): t.cor(CR); t.cor(CRE, (t.r < .55) | (t.c > .72)); t.cor(PTE, t.c > .995); return t.img
chapa(m, 'braco', [[p(*q) for q in l] for l in ([(74, 888, 214), (82, 898, 196), (86, 948, 186), (82, 996, 196), (74, 1008, 214)], [(110, 896, 240), (124, 902, 222), (132, 948, 212), (124, 992, 222), (110, 1002, 240)], [(136, 902, 262), (150, 908, 252), (180, 950, 264), (150, 990, 252), (136, 996, 262)])], 6 * K, ombb, (.6, 1, 0), True, 1.3)
chapa(m, 'braco', [[p(*q) for q in l] for l in ([(54, 892, 186), (62, 906, 166), (66, 950, 158), (62, 992, 166), (54, 1004, 186)], [(92, 888, 198), (104, 902, 170), (110, 950, 158), (104, 994, 170), (92, 1010, 198)], [(118, 894, 220), (136, 904, 200), (150, 950, 186), (136, 994, 200), (118, 1006, 220)], [(122, 902, 228), (146, 910, 220), (184, 952, 224), (146, 990, 220), (122, 1000, 228)])], 7 * K, omb(.84), (.6, 1, 0), True, 1.6)
# ---- bracos, manoplas e maos de garra
def pelo(t): t.cor(PT); t.cor(PTE, volta(t, 250) > .45); t.cor(CR, abs(volta(t, 60) - .92) < .018 * (R.Y(t.y) < 310)) if 0 else None; return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((80, 948, 206, 28, 32), (100, 948, 228, 32, 36), (116, 947, 266, 27, 31), (126, 948, 308, 21, 25), (138, 949, 344, 25, 28), (156, 951, 386, 19, 21), (170, 953, 422, 14, 16), (173, 954, 440, 14, 17))], (318, 422), pelo, 1.4, 12)
def mano(t): t.cor(CR); t.cor(CRE, t.c > .55); q = (abs(t.c - .5) < .17 - .15 * t.r) & (t.r > .14) & (t.r < .86); t.cor(TE, q); t.cor(TEE, q & (t.c > .5)); t.cor(CRE, t.r > .92); t.cor(PTE, t.c > .995); return t.img
A_, B_ = (126, 948, 318), (170, 953, 425); cano(m, p, K, 'antebraco', A_, B_, ((.10, 30, 26), (.26, 32, 10), (.62, 25, 0), (.86, 20, 0)), (-90, 230), 6, mano); cano(m, p, K, 'antebraco', A_, B_, ((.84, 21, 0), (.90, 26, 0), (1.0, 25, 0)), (-172, 172), 6, creme, 11, 1.); aneis(m, 'mao', [p(168, 953, 420), p(172, 954, 436), p(174, 954, 446)], 1, 17 * K, rubi)
dedos(m, p(176, 954, 450), K, 1.18, 1, preto, creme, dupla('fffaf2', 'd9c8ba'), True)
# ---- laminas de arco
BO = [(191, 1006, 284), (202, 1009, 302), (212, 1012, 322), (221, 1014, 350), (225, 1015, 376), (225, 1013, 380), (227, 1010, 416), (222, 1004, 448), (222, 1003, 451), (214, 992, 478), (200, 976, 504)]
FO = [(193, 1008, 280), (240, 1034, 292), (278, 1062, 322), (299, 1080, 358), (310, 1088, 402), (276, 1070, 384), (293, 1072, 430), (290, 1062, 482), (256, 1046, 458), (240, 1020, 492), (199, 976, 516)]
def asa(t): t.cor(CR); t.cor(CRE, (t.c > .52) & (t.c < .64)); q = t.c < .54; t.cor(TE, q); t.cor(TEE, t.c < .20); return t.img
chapa(m, 'antebraco', [[p(*(np.array(a) * (1 - k) + np.array(b) * k + np.array((0, -5 * np.sin(np.pi * k), 0)))) for k in (0, .33, .66, 1)] for a, b in zip(BO, FO)], 6 * K, asa, (.4, 0, 1), True, 1.7)
P_ = [p(*BO[i]) for i in (0, 2, 4, 6, 7, 9, 10)]; friso(m, 'antebraco', P_, 6 * K, dupla('f8d69a', 'c89a58'), True, 7); bola(m, 'antebraco', P_[0], 8.5 * K, ouro, True, 8); fio(m, 'antebraco', [P_[0], p(203, 990, 372), p(203, 984, 440), P_[-1]], 2.4 * K, rubi)
for Y, a0, X0, i in ((388, 172, 962, 5), (442, 178, 958, 7)): q = p(BO[i][0], BO[i][1], Y); friso(m, 'antebraco', [p(a0, X0, Y), q], 6 * K, ouro, True, 5); bola(m, 'antebraco', q, 10 * K, ouro, True, 6); bola(m, 'antebraco', p(a0, X0, Y), 8 * K, ouro, True, 7)
# ---- placas do quadril
def tas(v=False): return lambda t: (t.cor(TE if v else CR), t.cor(TEE if v else CRE, t.c > .66), t.cor(CRE, (t.r > .88) & (not v)), t.cor(PTE, t.c > .995), t.img)[-1]
for s, k in ((1, 1), (-1, .96)):
    X = lambda x: x if s > 0 else 1872 - x; o = (.7, 0, .6 * s)
    chapa(m, 'quadril', [[p(a * k, X(x), y) for a, x, y in l] for l in ([(34, 876, 396), (62, 888, 372), (78, 930, 368)], [(52, 868, 428), (84, 878, 408), (96, 928, 400)], [(88, 876, 462), (104, 890, 458), (112, 926, 452)], [(122, 890, 502), (124, 898, 502), (126, 912, 500)])], 5 * K, tas(True), o, True, 1.2)
    chapa(m, 'quadril', [[p(a * k, X(x), y) for a, x, y in l] for l in ([(18, 870, 396), (46, 874, 372), (66, 896, 362), (72, 934, 360)], [(30, 862, 420), (62, 866, 392), (84, 888, 378), (92, 934, 374)], [(64, 862, 440), (88, 870, 420), (104, 892, 408), (108, 934, 402)], [(104, 872, 452), (114, 880, 444), (120, 896, 438), (124, 930, 436)])], 6 * K, tas(), o, True, 1.4)
[bola(m, 'quadril', p(a, X, Y), 6 * K, ouro, True, 7) for a, X, Y in ((52, 866, 400), (66, 869, 406))]
# ---- pernas
def perna_(t):
    Y = R.Y(t.y); t.cor(PT); t.cor(PTE, volta(t, 250) > .5); cx = Y < 600; t.cor(TE, cx & (volta(t, 88) > .90)); t.cor(TEE, cx & (volta(t, 104) > .95)); g = 18 + 16 * np.sin((Y - 450) / 26); t.cor(CR, cx & (volta(t, g) > .990)); q = Y > 606
    t.cor(CR, q); t.cor(CRE, q & (volta(t, 235) > .45)); f = q & (volta(t, 58) > 1 - .16 * np.clip((735 - Y) / 125, 0, 1)); t.cor(TE, f); t.cor(TEE, f & (volta(t, 70) > .985)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((42, 932, 452, 34, 50), (60, 926, 480, 42, 57), (70, 922, 515, 39, 53), (76, 936, 575, 28, 36), (77, 944, 605, 34, 40), (77, 950, 650, 33, 37), (82, 953, 710, 24, 28), (86, 952, 742, 20, 24), (88, 952, 760, 24, 28))], (588, 752), perna_, 1.7, 14)
m.tubo('canela', [(*p(76, 922, 592), 36 * K, 40 * K), (*p(76, 894, 592), 36 * K, 40 * K), (*p(76, 872, 588), 0, 0)], lambda t: (t.cor(CR), t.cor(CRE, t.y < p(0, 0, 590)[1]), t.img)[-1], 4, (0, 1, 0), True, 1.4)
for Y in (643, 680): q = p(110 - (Y - 643) * .03, 952, Y); friso(m, 'canela', [p(98, 952, Y), p(120, 952, Y)], 3.4 * K, rubi, True, 5); [bola(m, 'canela', p(118, X, Y), 5.4 * K, rubi, True, 6) for X in (944, 960)]
meia(m, p, K, 'canela', [(85, 952, 736, 27, -8), (88, 952, 762, 36, -10)], (-170, 170), 6, lambda t: (t.cor(CR), t.cor(CRE, t.c > .6), t.img)[-1], 13)
patas(m, p, K, 103, 982, 838, 752, 828, 41, creme, dupla('fffaf2', 'd9c8ba'))
# ---- cabeca
OV, KO = [], .105
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.45); e = Y < np.interp(X, [868, 884, 900, 918, 940, 965, 990], [104, 104, 105, 107, 110, 116, 120]); t.cor(PT, e); t.cor(TE, e & (X > 938) & (Y > 92 + .1 * (X - 938)))
    t.cor(CR, (X < 948) & poli(a, Y, [(-1, 60), (4, 68), (7, 78), (3, 84), (6, 92), (5, 106), (-1, 108)])); t.cor(CR, poli(a, Y, [(11, 82), (20, 78), (24, 82), (15, 87)]) & (X < 930)); olho_solto(t, OV, KO, 'e88c1c', '120e16'); t.cor(TINTA, (X < 908) & (abs(Y - np.interp(X, [872, 884, 908], [116, 120, 125])) < 1.1)); return t.img
cabeca(m, R, [(X0, Y0, X1, Y1, w * K) for X0, Y0, X1, Y1, w in ((996, 105, 996, 105, 0), (985, 78, 988, 142, 30), (962, 66, 966, 154, 42), (938, 65, 942, 152, 43), (919, 73, 924, 146, 38), (905, 84, 909, 139, 28), (893, 93, 896, 135, 20), (881, 98, 884, 131, 14.5), (871, 102, 874, 124, 9), (866, 109, 866, 109, 0))], cara, 3.8)
elip(m, 'cabeca', p(0, 872, 106), (8 * K, 6 * K, 7 * K), lambda t: t.cor(TINTA).img, False, 9)
def ore(t): t.cor(PT); return t.img
orelha(m, R, (28 * K, 944, 82), (24 * K, 938, 14), 19 * K, PT, PTE, CR, (.35, 0, 1))
for c, q in ((preto, [(34, 936, 84, 9), (48, 960, 76, 11), (58, 996, 66, 0)]), (teal, [(38, 936, 98, 8), (54, 962, 98, 11), (68, 1002, 94, 0)]), (creme, [(38, 930, 112, 9), (60, 954, 114, 14), (80, 992, 122, 0)]), (creme, [(38, 924, 124, 10), (62, 944, 132, 15), (84, 976, 146, 0)]), (preto, [(28, 966, 80, 14), (40, 1000, 78, 14), (44, 1036, 78, 0)]), (preto, [(28, 972, 104, 16), (44, 1012, 106, 16), (50, 1052, 114, 0)])): mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], c, .46, True)
for q in ([(0, 938, 72, 8), (0, 966, 60, 9), (0, 1000, 58, 0)], [(0, 972, 92, 20), (0, 1014, 92, 17), (0, 1050, 100, 0)]): mecha(m, 'juba', R, q, preto, .7, False)
for L in ([(0, 968, 108, 22, 14), (0, 1000, 132, 26, 14), (0, 1022, 162, 18, 9), (0, 1036, 200, 0, 0)], [(24, 966, 112, 16, 12), (42, 996, 136, 18, 12), (50, 1014, 160, 12, 8), (52, 1030, 188, 0, 0)]):
    m.tubo('juba', [(*p(a, X, Y), r * K, s * K) for a, X, Y, r, s in L], creme, 8, (0, 0, 1), L[0][0] > 0, 1.2, tampa=False)
# juba do peito em camadas
for L in ([(0, 908, 142, 22, 12), (0, 880, 164, 30, 15), (0, 864, 192, 20, 10), (0, 858, 228, 0, 0)], [(24, 916, 140, 14, 10), (38, 892, 164, 20, 12), (42, 876, 188, 13, 8), (38, 868, 216, 0, 0)], [(34, 928, 134, 14, 10), (60, 912, 156, 19, 12), (74, 900, 178, 12, 8), (80, 896, 204, 0, 0)], [(36, 946, 136, 14, 10), (68, 944, 156, 19, 12), (92, 944, 174, 12, 8), (112, 948, 194, 0, 0)]):
    m.tubo('tronco', [(*p(a, X, Y), r * K, s * K) for a, X, Y, r, s in L], creme, 8, (0, 0, 1), L[0][0] > 0, 1.2, tampa=False)
for L in ([(0, 972, 138, 26, 14), (0, 1004, 172, 30, 14), (0, 1018, 208, 20, 9), (0, 1024, 252, 0, 0)], [(26, 972, 140, 18, 12), (44, 998, 170, 20, 12), (50, 1012, 198, 13, 8), (46, 1020, 232, 0, 0)], [(38, 962, 136, 16, 10), (68, 978, 160, 18, 11), (84, 990, 182, 11, 7), (92, 1002, 208, 0, 0)]):
    m.tubo('tronco', [(*p(a, X, Y), r * K, s * K) for a, X, Y, r, s in L], creme, 8, (0, 0, 1), L[0][0] > 0, 1.2, tampa=False)
# ---- faixas das costas e cauda de penacho
for L, c in (([(70, 1002, 222, 12), (112, 1036, 262, 19), (146, 1056, 326, 20), (150, 1062, 372, 19), (182, 1070, 424, 0)], teal), ([(62, 1008, 236, 12), (92, 1040, 286, 18), (116, 1056, 352, 19), (122, 1060, 408, 18), (150, 1066, 458, 0)], creme)): petala(m, p, K, 'fita', L, c, (.3, 0, 1), True, 4, 3)
def rab(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.3); q = (t.u > .60) & (t.u < .92); t.cor(TE, q); return t.img
Q = [(*p(a, X, Y), r * K) for a, X, Y, r in ((0, 975, 474, 24), (12, 1006, 520, 34), (50, 1050, 548, 44), (110, 1090, 552, 44), (170, 1106, 572, 37), (208, 1112, 610, 25), (220, 1114, 648, 11))]; cauda(m, Q, rab, (0, 2, 4), 10, achata=.8); X_ = V(*p(222, 1114, 656)); no(m, 'cauda3', tuple(X_), 13 * K, rubi, (0, 1, 0), False, 8)
mecha(m, 'cauda2', R, [(84 * K, 1064, 530, 28), (124 * K, 1086, 494, 24), (200 * K, 1116, 470, 0)], creme, .7, False)
for d in (-1, 1): petala(m, p, K, 'cauda3', [(222 + d * 4, 1114, 660, 5), (222 + d * 26, 1114 + d * 14, 708, 17), (222 + d * 38, 1114 + d * 26, 774, 1)], lambda t: (t.cor(CR), t.cor(CRE, t.c > .5), t.cor(TE, t.r < .45), t.img)[-1], (.3, 0, 1), False, 4, 4)
src = open(AQUI + '/030_alvacordo.py', encoding='utf8').read(); exec(compile(src[src.index('def golpe(Z, pn)'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 25 * K, R.p(0, 0, 98)[1], .009); OV[1] = uni(OV[1] * V(1, .4, 1))
MED = rv.medidas('alvacordo', OV[0], OV[1], KO, iris=[[255, 196, 84], [232, 140, 28], [140, 66, 10]], longe=4.4); MED['olho'] = plano(OV, 24)
CARAS = rv.caras(dict(abre=.80, bravo=1.05, pupila=.55, boca=0, sorriso=0), animado=dict(abre=1.25, bravo=.35, pupila=.7), bravo=dict(bravo=1.25), assustado=dict(abre=1.4, pupila=.4), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
