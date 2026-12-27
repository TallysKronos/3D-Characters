"""221 Vesperina, jovem Sombra: morceguinha flautista de rosto creme e elmo de testa em V com cristal dourado, olho amarelo, uma orelha em ponta e outra enrolada, asas de morcego em varetas de flauta, flauta-bastao na diagonal com lencinho, ombreiras e punhos de marfim, rabiola azul com guizo. Boca so em traco, sem cavidade.
Medidas lidas na ficha com regua (perfil para a direita; frente com centro em X=864)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from canino_vivo import ReguaD
from chas_vivo import tronco_, cranio
from corpos import *
from guerreiro_vivo import dedos
from general_vivo import borda, gola
from cerbero import pata3
from vivo import elip, suave
from voo import poli
_MG, _RX, _CR, _OU, _AZ, _RS = ('a8326c', '7c2354'), ('66204e', '451333'), ('fcedd1', 'dcbb98'), ('f0b93c', 'bd8628'), ('0f5a78', '053a52'), ('ee9cc0', 'c8709c')
magenta, roxo, creme, ouro, azul = (dupla(*c) for c in (_MG, _RX, _CR, _OU, _AZ)); MG, MGE, RX, RXE, CR, CRE, OU, OUE, AZ, AZE, RS, RSE, TINTA = map(c1, (*_MG, *_RX, *_CR, *_OU, *_AZ, *_RS, '1c0a16'))
R = ReguaD(.0037, 1138, 417); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Vesperina', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
bipede(m, p(0, 1140, 262), p(0, 1143, 238), p(0, 1138, 180), p(21, 1132, 204), p(31, 1127, 236), p(40, 1131, 266), p(13, 1140, 274), p(13, 1140, 322), p(14, 1135, 386))
m.osso('orelha', 'cabeca', p(20, 1126, 144), True); m.osso('asa', 'tronco', p(18, 1120, 202), True); m.osso('pano', 'quadril', p(0, 1158, 246)); m.osso('lanca', 'mao_D', p(-43, 1134, 277)); m.osso('fita1', 'quadril', p(-10, 1122, 264)); m.osso('fita2', 'fita1', p(-90, 1084, 322))
def no5(o, c, r, olha=(0, 0, 1), par=True):      # no de corda em gomos
    c, w = V(*c), uni(V(*olha)); u = uni(np.cross(V(0, 1, 0), w)); v = np.cross(w, u)
    bol = lambda q, s: m.tubo(o, [(*(q + V(0, h * s, 0)), s * k, s * k) for h, k in ((-1, 0), (-.48, .9), (.48, .9), (1, 0))], creme, 6, (0, 0, 1), par, livre=not par, tampa=False)
    for i in range(4): g = np.pi / 4 + i * np.pi / 2; bol(c + (u * np.cos(g) + v * np.sin(g)) * r * .62, r * .64)
    bol(c + w * r * .38, r * .54)
# ---- corpo
TR = [(287, 1143, 1143, 0), (278, 1126, 1157, 18), (264, 1123, 1159, 21), (252, 1127, 1158, 17), (240, 1131, 1157, 14), (226, 1127, 1159, 16.5), (212, 1122, 1160, 19.5), (202, 1122, 1156, 18.5), (195, 1126, 1150, 12), (188, 1128, 1147, 8), (174, 1128, 1147, 7.5)]
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.3) | (X < 1132)); f = X > 1138; t.cor(MG, f & (Y > 197) & (a < np.interp(Y, [197, 214, 240, 286], [19, 18, 15, 5])))
    q = f & (Y > 210 - .62 * a) & (a < np.interp(Y, [200, 212, 226, 250], [12, 14, 11.5, 0])); t.cor(CR, q); t.cor(CRE, q & ((Y > 226) & (a > 1) & (t.x > 0) | (a > 9) & (Y > 214))); t.cor(MGE, f & (Y > 197) & (Y < 209 - .62 * a) & (a < 9)); return t.img
tronco_(m, R, TR, (262, 234), corpo_, 1.8)
def tab(t): Y, a = R.Y(t.y), abs(t.c - .5) * 2; t.cor(MG); t.cor(CR, (a < .62) & (Y > 252)); t.cor(CRE, (a < .62) & (Y > 252) & (t.c > .5)); t.cor(MGE, t.c > .995); return t.img
grade(m, p, K, 'pano', ([(0, 1160, 244), (7, 1158, 243), (13, 1153, 242)], [(0, 1162.5, 258), (7, 1160.5, 257), (12, 1157, 255)], [(0, 1162.5, 274), (4.5, 1161.5, 273), (8, 1159, 271)], [(0, 1161, 294), (.4, 1161, 294), (.8, 1161, 294)]), tab, esp=2.5, dens=1.8)
gola(m, p, K, 1137, 1, [(197, 14, 13, 0), (189, 19, 17, 3), (177, 28, 22, 11)], borda(*_RX, *_MG, .14), 'tronco', 3)
def guizo(o, c, r, livre=True):
    c = V(*c)
    def f(t): q = np.stack([t.x, t.y, t.z], -1) - c; t.cor(OU); t.cor(OUE, q[..., 1] < -.35 * r); t.cor(TINTA, (q[..., 2] > 0) & ((abs(q[..., 0]) < .10 * r) & (q[..., 1] < 0) | (np.hypot(q[..., 0], q[..., 1]) < .24 * r))); return t.img
    elip(m, o, tuple(c), (r,) * 3, f, False, 11, dens=2.4)
guizo('tronco', p(0, 1157, 196), 5.4 * K)
# ---- ombreiras de duas pontas
def omb(t): t.cor(CR); t.cor(CRE, (t.c > .52) & (t.r > .30) | (t.r > .62) & (t.c > .30)); t.cor(OU, (t.r > .84) | (t.c < .06) | (t.r < .05)); t.cor(CRE, t.c > .995); return t.img
placa3(m, p, K, 'braco', [(13, 1148, 199), (20, 1150, 195), (27, 1145, 193), (30, 1134, 193), (28, 1123, 195), (21, 1116, 198)], [(16, 1154, 206), (25, 1155, 203), (34, 1149, 202), (38, 1134, 202), (35, 1120, 204), (26, 1112, 206)], [(19, 1155, 214), (28, 1156, 211), (39, 1153, 222), (43, 1134, 210), (43, 1117, 221), (29, 1110, 210)], 3, omb, (.7, .5, .3), 7, dens=1.8)
# ---- bracos, punhos e maos
def bra(t): t.cor(RX); t.cor(RXE, volta(t, 200) > .3); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((19, 1132, 201, 7, 9), (24, 1130, 214, 7, 8), (29, 1128, 229, 6, 6.6), (31, 1127, 237, 6.2, 6.8), (35, 1129, 250, 5.8, 6.4), (40, 1131, 267, 4.6, 5.2))], (235, 264), bra, 1.5, 10)
cano(m, p, K, 'antebraco', (31, 1127, 236), (40, 1131, 266), ((.44, 10.5, 5), (.70, 8.4, 0), (.96, 8, -2)), (-172, 172), 2.4, lambda t: (t.cor(CR), t.cor(CRE, t.c > .6), t.cor(OU, (t.r < .14) | (t.r > .84)), t.cor(CRE, t.c > .995), t.img)[-1], 12, 1.6)
punho_v(m, p(-43, 1134, 277), K, .70, -1, roxo, creme); dedos(m, p(41, 1132, 270), K, .40, 1, roxo, roxo, creme)
# ---- pernas, tornozeleiras de pontas e pes
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((11, 1140, 268, 10.5, 16), (13, 1140, 288, 11.5, 16), (13.5, 1141, 306, 10, 12.5), (13, 1140, 322, 8.4, 10), (13, 1137, 338, 9.2, 10.5), (14, 1135, 358, 7.4, 8.4), (14.5, 1134, 378, 6.6, 7.4), (15, 1136, 398, 8.4, 9.6))], (322, 385), bra, 1.5, 11)
meia(m, p, K, 'canela', [(14.5, 1135, 353, 12.4, 8), (14.5, 1135, 361, 10.2, 3), (14.5, 1134, 369, 9.6, -2), (15, 1134, 377, 11.4, -7)], (-172, 172), 2.6, lambda t: (t.cor(CR), t.cor(CRE, t.c > .58), t.cor(OU, (t.r < .15) | (t.r > .86)), t.cor(CRE, t.c > .995), t.img)[-1], 13, 1.6)
pata3(m, p, K, 'pe', 16, 1126, 1158, 397, 417, 12, roxo, creme)
# ---- asas de morcego em varetas de flauta
J = (72, 1092, 163); BE = [(93, 1086, 171), (114, 1079, 186), (139, 1070, 218), (155, 1064, 250), (158, 1063, 264), (141, 1067, 251), (124, 1071, 262), (107, 1074, 290), (94, 1080, 262), (79, 1087, 252), (62, 1098, 258), (50, 1105, 238), (34, 1114, 236), (20, 1119, 214)]
def memb(t): x = t.c * 13; t.cor(RX); t.cor(RXE, (x < 4) & (t.r > .45 + .06 * x) | (x > 11.6)); t.cor(CR, (x > 7) & (x < 8.8)); t.cor(CRE, (x > 8.1) & (x < 8.8)); t.cor(MG, (x > 8.8) & (x < 10.1)); t.cor(MGE, (x > 10.1) & (x < 11.6)); return t.img
leque_(m, p, K, 'asa', J, BE, (0, 0, 0), memb, (0, 0, 1), 1.6, 5, 1.3)
SP = [J, (93, 1086, 170), (114, 1079, 185), (139, 1070, 217), (155, 1064, 248)]; haste(m, p, K, 'asa', SP, 3.6, ouro); haste(m, p, K, 'asa', [J, (100, 1080, 208), (109, 1075, 248), (107, 1074, 280)], (2.4, 1.6), ouro); haste(m, p, K, 'asa', [J, (71, 1093, 206), (62, 1098, 248)], (2.2, 1.5), ouro); haste(m, p, K, 'asa', [(16, 1122, 203), (42, 1110, 196), (58, 1100, 182), J], 3.2, ouro)
for a, X, Y in ((99, 1084, 172), (109, 1081, 179), (120, 1077, 191), (129, 1073.5, 202)): elip(m, 'asa', p(a, X + 2.6, Y - .4), (1.7 * K, 1.7 * K, 1.5 * K), lambda t: t.cor(TINTA).img, True, 6)
for (a, X, Y), d, r in (((155, 1064, 246), (3, -1, 22), 5), ((107, 1074, 278), (0, 0, 16), 3.6), ((62, 1098, 246), (-1, 1, 13), 3.2)): m.tubo('asa', [(*p(a, X, Y), r * .6 * K, r * .6 * K), (*p(a + d[0] * .2, X, Y + 3), r * K, r * K), (*p(a + d[0], X + d[1], Y + d[2]), 0, 0)], ouro, 6, (0, 0, 1), True, tampa=False)
no5('asa', p(72, 1093, 163), 8.6 * K); no5('asa', p(36, 1113, 198), 5.6 * K)
# ---- flauta-bastao na mao direita, com lencinho na ponta
q_ = lambda h, r, a=0., dz=0.: (*p(-43 + a, 1134 + dz, 277 - h), r * K, r * K)
def tubo_(t): h = (t.y - p(0, 0, 277)[1]) / K; f = volta(t, 0); t.cor(OU); t.cor(OUE, volta(t, 120) > .5); t.cor(TINTA, ((h > 22) & (h < 62) | (h > 104) & (h < 130)) & (abs((h % 10) - 5) < 1.6) & (f > .74)); return t.img
m.tubo('lanca', [q_(h, 3.4) for h in (-54, -20, 40, 90, 146)], tubo_, 8, (0, 0, 1), livre=True, dens=2.4)
for h in (-52, -18, 78): m.tubo('lanca', [q_(h - 4, 3.6), q_(h - 2, 5), q_(h + 2, 5), q_(h + 4, 3.6)], ouro, 8, (0, 0, 1), livre=True, tampa=False)
elip(m, 'lanca', q_(158, 1)[:3], (6 * K,) * 3, ouro, False, 9); no5('lanca', q_(147, 1)[:3], 8 * K, (0, 0, 1), False)
CG, SG = np.cos(np.radians(44)), np.sin(np.radians(44)); fl = lambda x, y, z=0.: tuple(V(*q_(147, 1)[:3]) + V(x * CG - y * SG, x * SG + y * CG, z) * K)
def len_(n):
    def f(t): k = (t.c * n).astype(int) % 2; t.cor(CR); t.cor(MG, k > 0); t.cor(CRE, (k == 0) & (t.n[..., 2] > 0)); return t.img
    return f
for T, B, n in (([(0, 2), (12, 7), (26, 5), (38, -5), (52, -7)], [(0, -3), (12, -5), (26, -6), (38, -12), (52, -8)], 1.6), ([(1, -2), (14, -7), (27, -14), (40, -28), (55, -33)], [(-3, -4), (-1, -32), (16, -21), (34, -36), (55, -34)], 3)):
    chapa(m, 'lanca', [[fl(*(np.array(a) * (1 - f) + np.array(b) * f), 4 * np.sin(a[0] / 9.)) for f in np.linspace(0, 1, 5)] for a, b in zip(T, B)], 1.4 * K, len_(n), (0, 0, 1), False, 2.)
# ---- rabiola azul com guizo
FT = SV([(-8, 1122, 264, 4), (-34, 1112, 282, 9), (-62, 1100, 297, 9.5), (-88, 1086, 314, 9.5), (-96, 1075, 334, 9.5), (-80, 1070, 350, 9.5), (-62, 1074, 363, 9), (-64, 1084, 377, 7), (-74, 1090, 386, 3)], 2)
def fx(t): t.cor(AZ); t.cor(AZE, (t.c > .5) ^ (np.sin(t.r * 9) > .3)); return t.img
for o, a, b in (('fita1', 0, 8), ('fita2', 8, 16)): lamina(m, o, [(*p(*q[:3]), q[3] * K) for q in FT[a:b + 1]], 2 * K, fx, (.25, .35, 1), 2 * K, False, 1.3)
no5('fita2', p(-74, 1091, 387), 5.6 * K, (0, 0, 1), False); guizo('fita2', p(-76, 1091, 402), 12.5 * K)
# ---- cabeca: rosto creme no elmo
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.35) | (X < 1126) & (Y > 150)); fr = X > 1134; t.cor(MG, fr & (Y > 135) & (Y < 172)); t.cor(MGE, fr & (a > 21) & (Y > 157))
    q = fr & poli(a, Y, [(-1, 161), (4, 156.5), (12, 150), (22, 145.5), (22.5, 156), (18, 162), (17, 169), (10, 177), (4, 181), (-1, 181)]); t.cor(CR, q); t.cor(CRE, q & ((Y > 176.5 - .1 * a) | (a > 15.5) & (Y > 160)))
    b = fr & poli(a, Y, [(-1, 155), (10, 146), (21, 141), (30, 138), (27, 134), (14, 138), (6, 143), (-1, 149)]); t.cor(CR, b); t.cor(RX, fr & (Y < 148) & ~b & (Y < 142))
    t.cor(MG, fr & (a < 2.4 - .75 * (Y - 168.4)) & (Y > 168.4) & (Y < 171.6)); t.cor(c1('7a3a52'), fr & (abs(Y - 174.8 + .05 * a) < .45) & (a < 4.6)); return t.img
cranio(m, R, [(125, 1140, 1140, 0), (128, 1127, 1152, 14), (137, 1117, 1160, 23.5), (147, 1114, 1163, 27.5), (157, 1115, 1165, 28), (166, 1120, 1165, 24.5), (173, 1127, 1162.5, 17), (178, 1135, 1159, 9), (181, 1149, 1153, 0)], cara, 5.)
for s in (1, -1): m.placa('cabeca', [p(0, 1172, 139), p(s * 6.4, 1163, 139), p(0, 1155, 109)], ouro if s < 0 else (lambda t: t.cor(OUE).img), None, (s * .7, .2, .7), False, 2., livre=True); m.placa('cabeca', [p(0, 1172, 139), p(0, 1166.5, 153), p(s * 6.4, 1163, 139)], ouro if s > 0 else (lambda t: t.cor(OUE).img), None, (s * .7, -.2, .7), False, 2., livre=True); m.placa('cabeca', [p(s * 6.4, 1163, 139), p(0, 1158, 139), p(0, 1155, 109)], lambda t: t.cor(OUE).img, None, (s * .5, .1, -.9), False, 2., livre=True)
for L in ([(22, 1146, 143, 6), (28, 1140, 138, 5), (35, 1134, 132, 0)],): petala(m, p, K, 'cabeca', L, folha_(*_MG, *_CR, .22), (.35, .3, 1), True, 2.4, 2, 2.)      # pontas da testeira
# orelha em ponta (lado direito dela) e orelha enrolada (lado esquerdo)
XO = lambda Y: 1126 - .30 * (145 - Y)
def pto(t):
    X_, Y = 864 + t.x / K, R.Y(t.y); f = t.n[..., 2] < 0; t.cor(RX); t.cor(MG, f & (Y < 112)); t.cor(RXE, ~f); d = X_ - np.interp(Y, [60, 107, 128, 146], [814.6, 834, 834, 839]); q = f & (d < 0) & (Y < 134 + 1.05 * (X_ - 815)); t.cor(CR, q); t.cor(CRE, q & (Y > 112) & (d > -7)); t.cor(RS, q & (Y < 100 - .5 * (X_ - 814) + 2)); return t.img
E1 = [(162, 837, 847), (148, 826, 857), (134, 815, 857.5), (113, 817, 854), (106, 812.5, 852), (82, 813, 833.5), (58, 813.6, 815)]
G1 = chapa(m, 'orelha_D', [[tuple(R.p((x0 + (x1 - x0) * s - 864) * K, XO(Y) - 9 * (1 - (2 * s - 1) ** 2) * min(1, (Y - 58) / 40) + (9 * (1 - s) if Y > 90 else 0), Y)) for s in (0, .25, .5, .75, 1)] for Y, x0, x1 in E1], 2.6 * K, pto, (0, 0, 1), False, 2.); forro(m, 'orelha_D', G1, (0, 0, 1), 3.4 * K, roxo, False)
C2 = SV([(20, 1126, 150, 9), (20, 1124, 134, 12), (24, 1120, 119, 11.5), (32, 1116, 108, 9.6), (42, 1112, 103.5, 8), (52, 1109, 106, 6.6), (56.5, 1108, 114.5, 5.4), (53, 1108, 122.5, 4.6), (46, 1109, 123.5, 3.6), (43, 1111, 118, 2.6), (47, 1112, 115, 1.2)], 2)
def enr(t): f = t.n[..., 2] < 0; t.cor(RX); t.cor(MG, f & (t.r > .24)); t.cor(RXE, ~f); q = f & (t.c > .48) & (t.r < .52); t.cor(CR, q); t.cor(RS, q & (t.r > .34)); return t.img
G2 = lamina(m, 'orelha_E', [(*p(a, X, Y), w * K) for a, X, Y, w in C2], 2.8 * K, enr, (0, 0, 1), -2 * K, False, 2.); forro(m, 'orelha_E', G2, (0, 0, 1), 3.6 * K, roxo, False)
# ---- movimento
cs, fs = repouso(m); FD = lambda b=0.: aponta(m, 'D', (.60, -.76, -.10), (-.34, -.42 + .03 * b, .86)); FE = lambda b=0.: aponta(m, 'E', (.36, -.93, .02 + .03 * b), (.30, -.92, .24)); firme = lambda b=0.: {**FD(b), **FE(b)}; BASE = (0, 0, -44)
def flautada(Z, pn):
    Z = {**Z, **firme()}; ab = lambda q, h=0: par('asa', 0, q, h)
    chama = {**mira(m, {**pes((.06, 0, .10, 0), (.10, 0, -.26, 6)), 'baixa': .22, 'leva': -.06, 'quadril': (0, -20, 0), 'tronco': (-8, -26, 0), 'cabeca': (0, 42, 0)}, 'D', (.80, .30, -.40), (.30, .90, .05)), **aponta(m, 'E', (.55, -.30, .75), (.20, .20, .95)), 'lanca': (-50, 0, 20), **ab(-20, 16)}
    bate = {**mira(m, {**pes((.10, 0, -.50, 26), (.10, 0, .62, 0)), 'baixa': .32, 'leva': .15, 'quadril': (6, 22, 0), 'tronco': (20, 26, 0), 'cabeca': (-22, -44, 0)}, 'D', (.20, -.25, .95), (-.10, -.20, .97)), **aponta(m, 'E', (.75, -.35, -.55), (.60, -.20, -.70)), 'lanca': (82, 0, -14), 'fita1': (28, 0, 0), 'fita2': (16, 0, 0), **ab(22, -18)}
    return cena((0, Z), (.26, chama), (.38, {**chama, 'baixa': .29, 'leva': -.09}), (.47, bate, 'bate'), (.66, {**bate, 'leva': .17}), (.86, {**Z, 'baixa': .14}), (1, Z))
cai_ = lambda f: min(1, max(0, (f - .12) / .22))
anima_bipede(m, (cs, fs), 'soco', 'joelho', passo=25, pesado=0., cenas=dict(ataque=flautada), troca=dict(espera=lambda f: firme(S(f)), andar=lambda f: FD(S(f, 2)), dano=lambda f: FD(), queda=lambda f: {**FD(), **aponta(m, 'E', (.75, -.50, .30), (.75, .05, .60)), 'lanca': (0, 0, -44 - 30 * cai_(f)), 'fita1': (30 * cai_(f), 0, 0), 'fita2': (20 * cai_(f), 0, 0), **par('asa', 0, -10 * cai_(f), -20 * cai_(f))}, vitoria=lambda f: {**mira(m, {}, 'D', (.60, .62, .20), (.20, .95, .15)), **FE(), 'lanca': (0, 0, -20 + 14 * S(f, 2)), **par('asa', 0, 0, 18 * abs(S(f, 2)))}), tempos=dict(ataque=1.25), mexe={'asa': (0, 4, 3), 'pano': (3, 0, 0), 'orelha': (3, 0, 3), 'fita1': (4, 0, 4), 'fita2': (6, 0, 6)})
nivela(m, 'lanca', BASE)
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 20, 6.6 * K, 4.6 * K; OC, NO = rv.pousa(m, cara, 11.6 * K, R.p(0, 0, 161.2)[1], .010); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'f5b91f', 'fcedd1', '1c0a16', (-.022, .0015, .0026, .0038, .0046))
MED = rv.medidas('vesperina', OC, NO, KO, iris=[[255, 226, 104], [245, 185, 31], [196, 120, 16]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 10, .0050)
CARAS = rv.caras(dict(abre=1.5, bravo=.35, pupila=.62, boca=0, sorriso=0), bravo=dict(bravo=1.3), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
