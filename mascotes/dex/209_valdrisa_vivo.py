"""209 Valdrisa, adulta: guerreira dragao de armadura viva, corpo roxo de filetes de ouro e turquesa, elmo de prata com cristas e leques de barbatana, caras de dragao de prata no peito, nos ombros e nos joelhos, velas em asa de varetas de ouro, foice de meia-lua, garras de prata e rabiola de tres cristais. Rosto de elmo, sem boca.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=824)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import tronco_, cranio
from dragao_pipa import rente_
from corpos import *
from general_vivo import borda, gola
from guerreiro_vivo import dedos
from potro import mecha
_RX, _PT, _OU, _TU, _CR = ('54205e', '36123f'), ('d2ccd8', '948ca6'), ('f4b636', 'b87a1c'), ('80e0d6', '48aaa8'), ('f6eae2', 'd2bfba')
roxo, prata, ouro, turq, creme = (dupla(*c) for c in (_RX, _PT, _OU, _TU, _CR)); RX, RXE, PT, PTE, OU, OUE, TU, TUE, CR, CRE, TINTA = map(c1, (*_RX, *_PT, *_OU, *_TU, *_CR, '170a1e'))
R = Regua(.0055, 1040, 448); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Valdrisa', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1036, 288), p(0, 1032, 256), p(0, 1034, 204), p(37, 1046, 224), p(53, 1050, 260), p(73, 1048, 298), p(23, 1036, 294), p(35, 1024, 352), p(38, 1040, 414))
m.osso('asa', 'tronco', p(20, 1064, 232), True); m.osso('asa_b', 'asa', p(57, 1114, 203), True); m.osso('foice', 'mao_D', p(-76, 1044, 306)); m.osso('cauda1', 'quadril', p(0, 1056, 314)); m.osso('cauda2', 'cauda1', p(-40, 1140, 352))
# ---- corpo fino de filetes
TR = [(332, 1034, 1034, 0), (320, 1044, 1026, 10), (302, 1054, 1018, 24), (286, 1056, 1016, 25), (270, 1048, 1015, 17), (256, 1046, 1014, 14.5), (242, 1052, 1011, 20), (228, 1058, 1009, 27), (217, 1056, 1014, 25), (210, 1048, 1021, 13), (203, 1045, 1026, 8.5), (190, 1044, 1026, 8)]; fr = rente_(TR, -1)
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.3) | (X > 1050)); f = X < 1038
    t.cor(OU, f & (Y > 240) & (Y < 300) & (abs(a - np.interp(Y, [240, 256, 272, 300], [15, 8.5, 11, 3])) < 1.5)); q = f & (Y > 244) & (Y < 296) & (a < np.interp(Y, [240, 256, 272, 296], [13, 7, 9.5, 2])); t.cor(TU, q); t.cor(TUE, q & (Y > 272)); t.cor(CR, f & (Y > 240) & (Y < 262) & (a < 3.2)); t.cor(OU, abs(Y - 206 - .6 * a * (X < 1036)) < 1.6); return t.img
tronco_(m, R, TR, (288, 252), corpo_, 1.9)
dr = lambda o, C, n, k, par=False: mascara(m, o, C, n, k, *_PT, '241030', '80e0d6', 'dragao', par, 2.2, .010)
dr('tronco', p(0, 1003, 228), (0, .06, 1), .86)
for L in ([(9, 1015, 213, 2.4), (22, 1010, 211.5, 3.2), (34, 1020, 206, .5)], [(18, 1008, 225, 2.6), (29, 1014, 221, 3.4), (38, 1026, 214, .5)]): petala(m, p, K, 'tronco', L, folha_(*_OU), (.3, .4, 1), True, 4, 4)
# cintura em V e placas do quadril
gd = lambda t: (t.cor(OU), t.cor(RX, (t.r > .24) & (t.r < .8)), t.cor(TU, (t.r > .42) & (t.r < .62)), t.cor(OUE, t.c > .995), t.img)[-1]
grade(m, p, K, 'quadril', [[(a, fr(a, Y0_ - .55 * a, 4) if a < 15 else np.interp(a, [15, 27], [1022, 1036]), Y0_ - .55 * a) for a in (0, 7, 14, 21, 28)] for Y0_ in (282, 288, 295)], gd, (.3, 0, 1), 4, 1.8)
petala(m, p, K, 'quadril', [(0, 1011, 286, 8), (0, 1010, 300, 9), (0, 1014, 314, 6), (0, 1022, 330, 0)], folha_(*_RX, *_OU, .2), (0, 0, 1), False, 4, 5, 2.)
for L, c in (([(24, 1026, 280, 7), (35, 1024, 286, 9), (43, 1030, 300, 6), (47, 1036, 318, 0)], folha_(*_RX, *_OU, .2)), ([(22, 1052, 280, 8), (33, 1058, 290, 10), (40, 1060, 312, 0)], folha_(*_PT, *_OU, .18))): petala(m, p, K, 'quadril', L, c, (.9, .2, .3 if L[0][1] < 1040 else -.4), True, 4, 5, 1.6)
# ---- ombreiras: cabeca de dragao com chifre de ouro
fera(m, 'braco', p(42, 1042, 226), (.52, -.50, .70), .36 * K, *_PT, '241030', '80e0d6', 'dragao', (0, 1, .1), 2.4)
for L in ([(38, 1046, 214, 5.5), (45, 1052, 204, 4.6), (44, 1054, 192, 0)], [(30, 1038, 216, 5), (27, 1038, 206, 4.2), (31, 1040, 196, 0)]): mecha(m, 'braco', R, [(a * K, X, Y, r) for a, X, Y, r in L], ouro, .8, True, 7, 1.4)
# ---- bracos: faixa de ouro, manopla de prata, garras
def bra(t): Y = R.Y(t.y); s = volta(t, 235) > .4; t.cor(RX); t.cor(RXE, s); b = abs(Y - 246 - 3 * volta(t, 60)) < 4.6; t.cor(CR, b); b2 = abs(abs(Y - 246 - 3 * volta(t, 60)) - 4.4) < 1.5; t.cor(OU, b2); t.cor(OUE, b2 & s); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((26, 1042, 222, 9, 11), (38, 1046, 226, 11, 12), (45, 1048, 242, 10, 11), (52, 1050, 258, 7.5, 8.5), (58, 1050, 270, 9, 10), (66, 1049, 285, 8, 9), (72, 1048, 297, 6, 7), (74, 1048, 303, 6.5, 7.5))], (258, 296), bra, 1.8, 11)
pl = borda(*_PT, *_OU, .14, som=.6); cano(m, p, K, 'antebraco', (53, 1050, 260), (73, 1048, 298), ((.06, 11, 10), (.45, 12, 0), (.90, 8.6, -4)), (-125, 165), 3, pl, 11, 1.5)
for L in ([(63, 1056, 272, 4), (69, 1061, 264, 4), (71, 1066, 252, 0)], [(68, 1054, 284, 3.5), (75, 1058, 277, 3.5), (78, 1062, 267, 0)]): petala(m, p, K, 'antebraco', L, folha_(*_PT), (1, 0, .3), True, 3, 3)
no(m, 'antebraco', p(73, 1048, 299), 7.6 * K, ouro, (.35, -1, 0), True, 9); dedos(m, p(74, 1047, 302), K, .56, 1, prata, roxo, prata); punho_v(m, p(-76, 1044, 306), K, .52, -1, prata, prata)
# ---- pernas: coxa forte de arcos, joelho de dragao, canela de prata
def per(t):
    Y = R.Y(t.y); s = volta(t, 235) > .5; f = volta(t, 40); t.cor(RX); t.cor(RXE, s); u = Y - 306 + 22 * f; c = (Y < 344) & (f > -.45)
    for d, k, ks, w in ((0, OU, OUE, 2.0), (6, TU, TUE, 4.), (12, OU, OUE, 1.8), (27, OU, OUE, 1.8), (32, CR, CRE, 3.4)): b = c & (abs(u - d) < w); t.cor(k, b); t.cor(ks, b & (f < .1))
    b = Y > 362; t.cor(PT, b); t.cor(PTE, b & (volta(t, 200) > .3)); v = Y - 372 - 9 * volta(t, 0); t.cor(OU, b & (abs(v) < 2.2)); t.cor(RX, b & (abs(v - 7) < 4.8)); t.cor(OU, b & (abs(v - 14) < 2.)); t.cor(RX, (Y > 398) & (abs(volta(t, 90)) < .35) & (volta(t, 0) < 0)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((17, 1038, 284, 15, 20), (25, 1034, 300, 19, 23), (31, 1030, 320, 17.5, 21), (35, 1026, 340, 12, 15), (36, 1027, 356, 10.5, 12), (36, 1034, 370, 11, 12.5), (37, 1040, 388, 8, 9), (38, 1041, 406, 7, 8), (39, 1040, 418, 8, 9))], (352, 412), per, 1.8, 13)
dr('canela', p(35, 1010, 346), (.10, .06, 1), .52, True)
for L in ([(45, 1026, 350, 6), (50, 1032, 334, 6), (50, 1036, 314, 0)], [(45, 1030, 360, 5), (49, 1040, 352, 5), (50, 1050, 338, 0)], [(37, 1042, 366, 6), (39, 1053, 366, 5), (40, 1066, 360, 0)]): petala(m, p, K, 'canela', L, folha_(*_PT), (1, .1, .2), True, 4, 4)
cano(m, p, K, 'canela', (38, 1041, 404), (39, 1040, 420), ((0, 9.6, 6), (.6, 10.5, 0), (1.1, 13, -4)), (-172, 172), 3, pl, 13, 1.4)
m.tubo('pe', [(*p(39, 1044, 418), 9 * K, 9 * K), (*p(39, 1040, 428), 11 * K, 13 * K), (*p(39, 1038, 438), 11 * K, 14 * K), (*p(39, 1038, 444), 9 * K, 11 * K)], prata, 10, (0, 0, 1), True, tampa=True)
for dx, dz in ((-.80, .62), (0, 1.), (.80, .62), (.10, -.86)):
    d = uni(V(dx, 0, dz)); c = V(*p(39, 1038, 434)); g = 1. if dz > 0 else .78; q = lambda s, h, r: (*(c + d * s * g * K + V(0, h * K, 0)), r * g * K, r * g * K)
    m.tubo('pe', [q(5, 1, 7.4), q(16, 2, 7.6), q(20, 1.4, 6.6)], roxo, 8, (0, 1, 0), True); m.tubo('pe', [q(17, 2, 6), q(17, 2, 8.6), q(22, 1.6, 8.6), q(22, 1.6, 6)], ouro, 9, (0, 1, 0), True, tang=[tuple(d)] * 4); m.tubo('pe', [q(21, 1.6, 7.2), q(30, 0, 6.4), q(38, -5, 4.2), q(45, -13.4, 0)], prata, 8, (0, 1, 0), True, 1.4, tampa=False)
# ---- velas em asa: L1 a L4 = linhas da raiz a ponta, da beira de cima para a de baixo
L1 = [(60, 1122, 163), (92, 1156, 172), (119, 1180, 190), (136, 1193, 217), (147, 1198, 252), (146, 1192, 298), (134, 1167, 350)]; L2 = [(59, 1121, 166), (75, 1140, 181), (91, 1156, 197), (102, 1163, 217), (111, 1167, 238), (125, 1172, 290), (134, 1167, 351)]
L3 = [(57, 1114, 203), (75, 1131, 214), (93, 1146, 230), (106, 1157, 250), (118, 1166, 276), (129, 1172, 314), (134, 1167, 352)]; L4 = [(38, 1062, 258), (62, 1084, 254), (84, 1105, 257), (103, 1125, 270), (119, 1145, 290), (130, 1159, 318), (134, 1167, 353)]
Q = [suave(np.array(l, float), 2) for l in (L1, L2, L3, L4)]; bo = lambda a, b, f, h=0: [(x + y) / 2 * 1. + np.array([h * s, 0, 0]) for x, y, s in zip(a, b, np.sin(np.pi * np.linspace(0, 1, len(a))))]
def vela(t):
    y, x = t.r * 3, t.c; t.cor(CR); q = (y > 1) & (y < 2); t.cor(TU, q); t.cor(TUE, q & (x > .52)); q = (y <= 1) & (x > .30) & (x < .62) & (y > .5); t.cor(TU, q); t.cor(CRE, (y <= 1) & (x > .74)); q = (y >= 2) & (y < 2.35); t.cor(TU, q & (x < .7)); t.cor(CRE, (y >= 2.35) & (x > .55)); t.cor(RX, (y > 2.93)); return t.img
G = [[p(*v) for v in l] for l in (Q[0], bo(Q[0], Q[1], 0), Q[1], bo(Q[1], Q[2], 0), Q[2], bo(Q[2], Q[3], 0), Q[3])]
g_ = chapa(m, 'asa_b', G, 1.6 * K, vela, (0, 0, 1), True, 1.5); forro(m, 'asa_b', g_, (0, 0, 1), 2.4 * K, lambda t: (t.cor(RX), t.cor(RXE, (t.r > .33) & (t.r < .66)), t.img)[-1], True)
tb = lambda o, L, r, c, n=7: m.tubo(o, [(*p(*q), k * K, k * K) for q, k in zip(L, r)], c, n, (.13, .31, .94), True)
tb('asa', [(17, 1058, 230), (30, 1078, 227), (44, 1096, 216), (57, 1114, 203)], (7, 6, 5, 5), roxo); tb('asa_b', [(57, 1114, 203), (62, 1118, 186), (57, 1115, 168), (55, 1113, 157)], (5.4, 5, 5.2, 5), roxo); elip(m, 'asa_b', p(55, 1113, 154), (7.4 * K,) * 3, ouro, True, 9)
fz = V(0, 0, 1.2 * K)
for l, r in ((Q[0][:-2], np.linspace(3.4, 1.2, 11)), (Q[1][:-2], np.linspace(2.8, 1, 11)), (Q[2][:-3], np.linspace(2.6, 1, 10))): tb('asa_b', [tuple(v) for v in l], r, ouro, 6)
for a, b, h in (((91, 1156, 197), (137, 1193, 219), -9), ((111, 1167, 238), (147, 1198, 256), -7)): tb('asa_b', [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2 + h), b], (2.4, 2, 1.6), ouro, 6); no(m, 'asa_b', p(*a), 4.4 * K, ouro, (.6, -.7, 0), True, 7); no(m, 'asa_b', p(*b), 3 * K, ouro, (.2, -1, 0), True, 6)
no(m, 'asa_b', p(57, 1114, 203), 7.6 * K, ouro, (.3, .9, -.3), True, 9); no(m, 'asa_b', p(60, 1121, 165), 6 * K, ouro, (.8, -.6, 0), True, 8); no(m, 'asa', p(31, 1079, 226), 7.6 * K, ouro, (.6, .4, -.7), True, 8)
# ---- foice de meia-lua em pe ao lado (h = pontos acima da mao)
q_ = lambda h, r, x=0: (*p(-76 + x, 1044, 306 - h), r * K, r * K)
m.tubo('foice', [q_(-130, 2.8), q_(150, 2.8)], roxo, 8, (0, 0, 1), livre=True)
for h, r in ((-122, 4.4), (-22, 4.2), (24, 4.2), (126, 4.8), (146, 5.4)): m.tubo('foice', [q_(h - 4, r * .8), q_(h - 3, r), q_(h + 3, r), q_(h + 4, r * .8)], ouro, 9, (0, 0, 1), livre=True)
m.tubo('foice', [q_(-128, 3), q_(-134, 5), q_(-141, 0)], turq, 6, (0, 0, 1), livre=True, tampa=False)
FO = suave(np.array([(24, 176), (2, 184), (-24, 178), (-44, 158), (-53, 128), (-48, 92)], float), 2); FI = suave(np.array([(24, 176), (4, 172), (-14, 160), (-26, 142), (-34, 120), (-48, 92)], float), 2)
lam = lambda t: (t.cor(PT), t.cor(PTE, t.r > .52), t.cor(TINTA, abs(t.r - .52) < .02), t.img)[-1]
chapa(m, 'foice', [[p(-76 + (a + (b - a) * f)[0], 1044 - 2.4 * np.sin(np.pi * f), 306 - (a + (b - a) * f)[1]) for a, b in zip(FO, FI)] for f in (0, .5, 1)], 3 * K, lam, (0, 0, 1), False, 2.)
m.placa('foice', [p(-76, 1042, 306 - 134), p(-76 - 29, 1042, 306 - 128), p(-76 - 22, 1042, 306 - 152), p(-76 - 4, 1042, 306 - 166)], lambda t: t.cor(TU).img, lambda t: t.cor(TUE).img, (0, 0, 1), False, 1.4, livre=True)
for L in ([(0, 132, 4), (-14, 128, 4), (-28, 124, 3), (-40, 116, 0)], [(0, 150, 4), (-4, 160, 4), (-10, 168, 3), (-20, 174, 0)], [(2, 140, 4), (13, 146, 4.4), (20, 158, 0)]): lamina(m, 'foice', [(*p(-76 + x, 1043, 306 - h), max(w, .3) * K) for x, h, w in L], 5 * K, folha_(*_OU), (0, 0, 1), 1.6 * K, False, 1.6)
# ---- cauda de placas e rabiola de cristais
C = suave(np.array([(0, 1050, 308, 15), (0, 1072, 326, 14), (-8, 1098, 340, 12), (-24, 1124, 348, 10), (-46, 1148, 358, 8), (-70, 1166, 372, 6), (-92, 1175, 388, 4.4), (-104, 1178, 402, 3.4)], float), 2)
def cau(n0, n1):
    def f(t):
        s = n0 + (n1 - n0) * t.v; t.cor(RX); b = t.n[..., 1] < .12; t.cor(CR, b); t.cor(TU, b & (abs((s * .5) % 1 - .5) < .22)); t.cor(CRE, t.n[..., 1] < -.72); t.cor(OU, abs((s * .5) % 1 - .06) < .07); return t.img
    return f
for o, a, b in (('cauda1', 0, 7), ('cauda2', 6, 14)): m.tubo(o, [(*p(*q[:3]), q[3] * K, q[3] * K) for q in C[a:b + 1]], cau(a, b), 9, (0, 1, .2), livre=True, dens=1.5, tampa=False)
for i in range(1, 13):
    q = C[i]; d = C[i + 1] - C[i - 1]; d = d[:3] / np.linalg.norm(d[:3]); r = q[3]; e = V(q[0], q[1], q[2] - r * .72); mecha(m, 'cauda1' if i < 7 else 'cauda2', R, [(v[0] * K, v[1], v[2], w) for v, w in ((e - d * 5, r * .42), (e + d * 5 + V(0, 0, -r * .26), r * .36), (e + d * 14 + V(0, 0, -r * .46), 0))], prata, .8, False, 5, 1., 1)
elip(m, 'cauda2', p(-106, 1178, 406), (7.4 * K,) * 3, ouro, False, 10)
for dx, h in ((-12, 39), (0, 42), (12, 38)):
    a, b = V(*p(-106 + dx * .3, 1178, 410)), V(*p(-106 + dx, 1178 + dx * .5, 410 + h - 4)); v = b - a; fio(m, 'cauda2', [tuple(a), tuple(a + v * .36)], 1.3 * K, ouro, False); m.tubo('cauda2', [(*(a + v * s), r * K, r * .55 * K) for s, r in ((.30, 0), (.62, 5.2), (1, 0))], lambda t: (t.cor(TU), t.cor(TUE, (t.u > .25) & (t.u < .75)), t.img)[-1], 4, (.4, 0, 1), livre=True, tampa=False)
# ---- elmo de dragao
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(PT); t.cor(PTE, (X > 1026) | (t.n[..., 1] < -.5)); g = poli(X, Y, [(985, 203), (1002, 200.4), (1014, 199.4), (1026, 196), (1027, 199.4), (1015, 203), (1002, 204), (985, 206)]); t.cor(RXE, g)
    t.cor(TINTA, (a > 2.6) & poli(X, Y, [(1001.5, 197.4), (1006, 191), (1014, 187.6), (1021, 187), (1017, 192.6), (1009, 197)])); t.cor(PTE, (a < 1.6) & (Y < 190) & (X < 1012)); t.cor(TINTA, (a > 1.2) & (np.hypot(X - 995.5, Y - 196.6) < .8)); return t.img
cranio(m, R, [(181, 1022, 1022, 0), (183.5, 1032, 1008, 6.5), (188, 1035, 1000.5, 9.8), (194, 1035, 994, 10.2), (200, 1034, 992, 8.8), (206, 1031, 996.5, 7), (211, 1026, 1000, 4.6), (214, 1012, 1012, 0)], cara, 4.6)
mecha(m, 'cabeca', R, [(0, 1002, 191.5, 3.8), (0, 994, 194, 3), (0, 988.5, 198, 2), (0, 988, 203.5, 0)], prata, .9, False, 7, 2.); mecha(m, 'cabeca', R, [(0, 1008, 208, 4), (0, 1000, 211, 3), (0, 997, 216.5, 0)], prata, .9, False, 6, 2.)
for a, L, c, f in ((0, [(0, 1008, 187, 3.4), (0, 1016, 178, 3.4), (0, 1026, 168, 0)], roxo, None), (1, [(3, 1016, 185, 4.2), (4, 1032, 173, 4.4), (5, 1050, 160, 3), (6, 1064, 151, 0)], roxo, True), (1, [(8, 1012, 187, 3), (11, 1024, 182, 3.2), (12, 1036, 176, 0)], prata, True), (1, [(8, 1022, 206, 3), (10, 1032, 207, 3), (11, 1042, 211, 0)], prata, True)): mecha(m, 'cabeca', R, [(x * K, X, Y, r) for x, X, Y, r in L], c, .7, f, 6, 1.6)
raiz = np.array([(9, 1026, 188), (9.6, 1028, 191), (9.6, 1029, 194), (9, 1029, 197)], float); pont = np.array([(20, 1064, 166), (17, 1052, 175), (22, 1066, 179), (17, 1050, 187), (20, 1058, 193), (13, 1044, 199)], float)
rz = np.array([[np.interp(s, [0, 1 / 3, 2 / 3, 1], raiz[:, i]) for i in range(3)] for s in np.linspace(0, 1, 6)])
chapa(m, 'cabeca', [[p(*(a + (b - a) * f)) for a, b in zip(rz, pont)] for f in (0, .5, 1)], 1.4 * K, lambda t: (t.cor(TU), t.cor(TUE, t.r > .72), t.img)[-1], (1, .1, .2), True, 2.4)
for i in (0, 2, 4, 5): friso(m, 'cabeca', [p(*rz[i]), p(*(rz[i] + (pont[i] - rz[i]) * 1.03))], 1.1 * K, ouro, True, 4, ponta=False)
# ---- movimento: foice em pe ao lado, golpe em arco com as velas abertas
cs, fs = repouso(m); FD = lambda b=0.: aponta(m, 'D', (.40, -.90, .10 + .03 * b), (.42, -.70, .58)); firme = lambda f=0., b=0.: {**aponta(m, 'E', (.46, -.88, -.10 + .03 * b), (.36, -.90, .24)), **FD(b)}
def arco_(Z, pn):
    Z = {**Z, **firme()}; L = lambda c, f, pose: mira(m, pose, 'D', c, f)
    arma = {**mira(m, L((.80, .20, -.56), (.30, .90, .20), {**pes((.06, 0, .22, 0), (.10, 0, -.28, 8)), 'baixa': .24, 'leva': -.04, 'quadril': (0, -18, 0), 'tronco': (-6, -22, 0), 'cabeca': (4, 36, 0)}), 'E', (.45, -.45, .77), (-.30, .25, .92)), 'foice': (-38, 0, 0), **par('asa', 0, 16, 0), 'cauda1': (10, 0, 0)}
    bate = {**mira(m, L((.15, -.30, .94), (-.10, -.25, .96), {**pes((.06, 0, .56, 0), (.10, 0, -.48, 28)), 'baixa': .34, 'leva': .10, 'quadril': (4, 20, 0), 'tronco': (16, 28, 0), 'cabeca': (-16, -44, 0)}), 'E', (.80, -.45, -.38), (.50, -.70, .20)), 'foice': (98, 0, 0), **par('asa', 0, -16, 12), 'cauda1': (24, 0, 0)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'baixa': .30, 'foice': (-50, 0, 0)}), (.48, bate, 'bate'), (.66, {**bate, 'leva': .11}), (.86, {**Z, 'baixa': .14}), (1, Z))
cai_ = lambda f: min(1, max(0, (f - .12) / .22))
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=20, pesado=.3, cenas=dict(ataque=arco_), troca=dict(espera=lambda f: firme(f, S(f)), andar=lambda f: {**FD(S(f, 2)), 'foice': (16, 0, 0)}, dano=lambda f: {**FD(), 'foice': (40 * np.sin(np.pi * min(1, max(0, f))) ** .6, 0, 0)}, vitoria=lambda f: par('asa', 0, -12 * abs(S(f)), 8 * abs(S(f))), queda=lambda f: {**FD(), 'foice': (72 * cai_(f), 0, 0), 'cauda1': (34 * cai_(f), 0, 0), **par('asa', 0, 24 * cai_(f), 10 * cai_(f))}), tempos=dict(ataque=1.5), mexe={'asa': (1, 4, 3), 'asa_b': (0, 3, 2)})
nivela(m, 'foice')
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 20, 4.6 * K, 2.1 * K; OC, NO = rv.pousa(m, cara, 7.6 * K, R.p(0, 0, 192.4)[1], .008); NO = uni(NO * V(1, .3, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'a8f4f0', 'd2ccd8', '170a1e', (-.018, .0014, .0026, .0038, .0046))
MED = rv.medidas('valdrisa', OC, NO, KO, iris=[[214, 255, 252], [128, 228, 226], [56, 160, 168]], longe=4.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 12, .0045)
CARAS = rv.caras(dict(abre=1.5, bravo=.8, pupila=.30, boca=0, sorriso=0), bravo=dict(bravo=1.4), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # elmo sem boca
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
