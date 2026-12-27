"""343 Miralcaide, adulto (linha Miralis): raposa-chacal vermelha de patas creme, elmo azul de friso cobre com olho ciano, brincos de fita, peitoral em V, ombreira e garupa em pontas, manto verde em leques virados para tras, caneleiras, aneis de jade e canhao comprido armado no lombo por quatro suportes; rabo trancado com duas fitas.
Medidas lidas na ficha com regua (perfil para a direita; frente com centro em X=795). A arte mostra a boca aberta com dentes: tem mandibula."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from cenas import *
from corpos import *
from vivo import *
from canino_vivo import corpo, perna, olho_solto, plano, ReguaD
from potro import mecha as pmecha
from maka import Molde, risco
from voo import molde
import rosto_vivo as rv
SV = lambda L, n=2: suave(np.array(L, float), n)
_VM, _CR, _AZ, _LJ, _VD, _JD = ('bc4236', '7c2a22'), ('fbedd4', 'd8b890'), ('274450', '162a34'), ('ec9a66', 'a85c38'), ('5e6c4c', '37422e'), ('b4cf98', '7a9a68')
verm, creme, azul, cobre, verde, jade = (dupla(*c) for c in (_VM, _CR, _AZ, _LJ, _VD, _JD)); VM, VME, CR, CRE, AZ, AZE, LJ, LJE, VD, VDE, JD, JDE, TINTA, BOCA, GOELA, LING, FIOS, CIANO = map(c1, (*_VM, *_CR, *_AZ, *_LJ, *_VD, *_JD, '1a1418', '8c2c3a', '3c0e1a', 'e88490', 'e8502e', '38c8dc'))
unha = dupla('3a3444', '1e1a26'); dente = dupla('fff6ec', 'd8c4b4')
R = ReguaD(.0058, 1095, 480); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Miralcaide', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
quadrupede(m, p(0, 1015, 285), p(0, 1100, 285), p(0, 1212, 240), p(30, 1178, 292), p(31, 1168, 345), p(31, 1167, 424), p(38, 1010, 300), p(47, 1026, 345), p(50, 992, 424))
m.osso('canhao', 'tronco', p(0, 1050, 175)); m.osso('orelha', 'cabeca', p(15, 1228, 194), True); m.osso('fitab', 'cabeca', p(21, 1240, 214), True); m.osso('cauda1', 'quadril', p(0, 978, 282)); m.osso('cauda2', 'cauda1', p(0, 925, 312))
def mj(o, L, pinta, ach=.8, par=True, n=7, dens=1.3, v=2): pmecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in L], pinta, ach, par, n, dens, v)
def cil(o, L, cor, n=10, dens=1., par=False, tampa=True):      # cano reto: L = (a, X, Y, raio)
    P = np.array([p(*q[:3]) for q in L]); T = uni(np.gradient(P, axis=0) + 1e-9); T[:] = uni(P[-1] - P[0]); f = (0, 1, 0) if abs(T[0][1]) < .8 else (0, 0, 1); m.tubo(o, [(*q, w[3] * K, w[3] * K) for q, w in zip(P, L)], cor, n, f, par, dens, livre=not par, tang=[tuple(t) for t in T], tampa=tampa)
def aro_(o, c, r, h, cor, par=True, n=8): a, X, Y = c; cil(o, [(a, X, Y + d * h, r + e) for d, e in ((-1, -2.4), (-.55, 0), (.55, 0), (1, -2.4))], cor, n, 1., par)
# ---- corpo e pernas
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VM); t.cor(CR, (Y > 319 + .06 * (X - 1040)) & (X < 1170) | (X > 1190) & (Y > 236)); t.cor(CR, (abs(X + 1.1 * (Y - 290) - 1078) < 6) & (Y > 280)); t.cor(CRE, (t.n[..., 1] < -.75)); return t.img
corpo(m, R, [(968, 284, 968, 284, 0), (976, 272, 982, 318, 26 * K), (1000, 264, 1004, 328, 36 * K), (1035, 263, 1036, 325, 34 * K), (1072, 262, 1074, 328, 35 * K), (1112, 258, 1116, 340, 39 * K), (1152, 252, 1156, 350, 42 * K), (1184, 243, 1200, 346, 40 * K), (1200, 228, 1230, 312, 32 * K), (1212, 210, 1244, 268, 22 * K), (1220, 200, 1246, 236, 16 * K), (1236, 212, 1238, 216, 0)], (1.6, 3.4), (7.4, 9.4), pele, 1.4)
def per(xc):
    def f(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(VM); t.cor(CR, (Y > 400) | (X - xc > 9 - .30 * (Y - 320)) & (Y < 352) & (t.n[..., 2] > 0)); t.cor(CRE, (Y > 400) & (t.n[..., 1] < -.4)); return t.img
    return f
def membro(os_, L, J, xc): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, per(xc), 1.3)
membro(('braco', 'antebraco', 'mao'), [(26, 1178, 276, 14, 24), (30, 1177, 300, 17, 25), (31, 1172, 325, 15, 19), (31, 1168, 348, 13, 15), (31, 1167, 375, 11.6, 13), (31, 1167, 402, 10.6, 12), (31, 1168, 424, 11.4, 13), (31, 1170, 446, 13, 15)], (345, 422), 1174)
membro(('coxa', 'canela', 'pe'), [(28, 1006, 276, 14, 26), (34, 1008, 298, 18, 28), (41, 1018, 322, 17, 22), (46, 1022, 344, 13.6, 16), (48, 1006, 366, 11.4, 13), (49, 995, 388, 10.6, 12), (50, 992, 410, 10.6, 12), (50, 993, 430, 11.4, 13), (50, 995, 448, 13, 15)], (346, 422), 1012)
def pata(o, a, X0, X1, w):
    H = (0, 1, 0); L = X1 - X0; q = lambda a_, f, y: p(a_, X0 + L * f, 480 - y); m.tubo(o, [(*q(a, 0, 14), w * .62 * K, 13 * K), (*q(a, .25, 18), w * .86 * K, 18 * K), (*q(a, .55, 15), w * .98 * K, 15 * K), (*q(a, .78, 11), w * .9 * K, 10.4 * K)], creme, 11, H, True)
    for d in (-1, 0, 1):
        c = (a + d * w * .62, X0 + L * (.84 - .05 * abs(d)), 480 - 9.4); elip(m, o, p(*c), (w * .37 * K, 9.6 * K, L * .20 * K), creme, True, 9); mj(o, [(c[0], c[1] + L * .10, 469, 4.4), (c[0], c[1] + L * .20, 472, 3.8), (c[0], c[1] + L * .31, 479, 0)], unha, 1., True, 6)
pata('mao', 31, 1152, 1212, 23); pata('pe', 50, 977, 1037, 23)
# ---- caneleiras em V, aneis de jade e de cobre
def can(t):
    Y = R.Y(t.y); h = Y > 0; tras = t.z < z_(1090); ac, xc = np.where(tras, 49, 31), np.where(tras, np.where(Y < 402, 1009 - (Y - 362) * .42, 992), 1167); g = np.arctan2(abs(t.x) / K - ac, R.X(t.z) - xc); d = Y - 11 * abs(np.sin(g * 2)) + 4; t.cor(AZ); t.cor(AZE, abs(g) > 2.4); t.cor(CR, (d > 383) & (abs(g) < .62)); t.cor(LJ, abs(d - 380) < 3.6); t.cor(LJ, t.v < .09); return t.img
for o, a, X, dx in (('antebraco', 31, lambda Y: 1167, 0), ('canela', 49, lambda Y: 1009 - (Y - 362) * .42 if Y < 402 else 992, 0)):
    Yt = 358 if o == 'antebraco' else 366; L = [(Yt, 15.6, 17), (374, 14.6, 16), (390, 12.8, 14.2), (407, 12.4, 13.8)]; m.tubo(o, [(*p(a, X(Y), Y), u * K, v * K) for Y, u, v in L], can, 12, (0, 0, 1), True, 2.2, tampa=False)
    for s, c in ((-1, 0), (1, 0)): lamina(m, o, [(*p(a + s * 11, X(Yt) + 9, Yt + 10), 7 * K), (*p(a + s * 15, X(Yt) + 7, Yt - 4), 6 * K), (*p(a + s * 19, X(Yt) - 1, Yt - 20), .3 * K)], 2.6 * K, cobre, (s * .7, 0, .7), 1.5 * K, True, 1.)
    lamina(m, o, [(*p(a, X(Yt) + 18, Yt + 18), .4 * K), (*p(a, X(Yt) + 17.6, Yt + 8), 7 * K), (*p(a, X(Yt) + 16, Yt - 2), 9 * K)], 2.6 * K, cobre, (0, 0, 1), 2 * K, True, 1.); x = X(412); aro_(o, (a, x, 412), 16, 5, jade); aro_('mao' if o == 'antebraco' else 'pe', (a + .4, x + 1, 424), 19, 6.4, cobre)
# ---- manto verde: telhado e leques virados para tras
def manto_(t): t.cor(VD); t.cor(VDE, (abs(t.c - .5) < .012) | (t.r < .10)); t.cor(CR, t.r > .955); return t.img
G = chapa(m, 'tronco', [[p(w * np.sin(g), X - 16 * abs(np.sin(g * .8)), Y + h * (1 - np.cos(g))) for g in np.linspace(-1.35, 1.35, 11)] for X, Y, w, h in ((1204, 222, 24, 30), (1180, 224, 38, 34), (1150, 231, 46, 36), (1115, 239, 50, 38), (1080, 246, 52, 38))], 3.4 * K, manto_, (0, 1, 0), False, 1.6)
def leq(t): t.cor(VD); t.cor(VDE, (t.c > .52) & (t.c < .995)); t.cor(CR, (t.c < .13) | (abs(t.c - .52) < .022) & (t.r > .12)); return t.img
for base, meio_, ponta, w, inc in (((14, 1206, 212), (40, 1178, 192), (68, 1138, 190), 17, .55), ((24, 1190, 222), (62, 1140, 206), (96, 1076, 208), 21, .75), ((32, 1172, 232), (76, 1116, 222), (106, 1040, 232), 23, .95), ((38, 1158, 244), (80, 1098, 242), (98, 1018, 262), 21, 1.15)):
    L = SV([base, meio_, ponta], 4)[::2]; T = uni(np.gradient(L, axis=0)); G = []; s = np.linspace(0, 1, len(L)); W = w * np.interp(s, [0, .25, .6, .85, 1], [.72, 1, .82, .42, .02])
    for q, t_, w_ in zip(L, T, W): lado = np.array((np.cos(inc), 0, np.sin(inc))); lado = lado - t_ * (lado @ t_); lado /= np.linalg.norm(lado); G.append([p(*(q + lado * w_ * c + np.array((0, 0, -4 * (1 - c * c) * w_ / w)))) for c in (-1, -.5, 0, .5, 1)])
    chapa(m, 'tronco', G, 3.2 * K, leq, (.5, .85, 0), True, 1.5)
# ---- peitoral em V, de duas camadas
def pei(t): a = abs(t.c - .5) * 2; r = t.r; t.cor(AZ); t.cor(CR, (r > .30) & (r < .50) & (a > .10)); t.cor(AZE, (a < .02)); t.cor(LJ, (r < .13) | (r > .86) | (t.c < .045) | (t.c > .955)); t.cor(LJE, t.c > .998); return t.img
CA = (-46, -36, -24, -12, 0, 12, 24, 36, 46)
def peito(f0, y0, y1, k0, k1, pin): return chapa(m, 'tronco', [[p(a, f0 - .017 * a * a + 6 * np.sin(np.pi * r) - 8 * r * r, (y0 - k0 * abs(a)) * (1 - r) + (y1 - k1 * abs(a)) * r) for a in CA] for r in (0, .25, .5, .75, 1)], 3.6 * K, pin, (0, 0, 1), False, 2.)
G = peito(1242, 304, 356, .52, 1.10, pei); forro(m, 'tronco', np.array(G), (0, 0, 1), 5 * K, lambda t: t.cor(AZE).img, False); CA = tuple(q * .92 for q in CA); peito(1250, 268, 306, .62, .72, pei)
for q in ([(42, 1216, 262, 10), (52, 1222, 276, 8), (58, 1232, 300, 0)], [(44, 1210, 284, 9), (52, 1216, 300, 7), (55, 1226, 324, 0)]): mj('tronco', q, azul, .4)
# ---- papo creme e gola em pontas
for q in ([(0, 1252, 226, 11), (0, 1258, 244, 10), (0, 1258, 268, 0)], ): mj('cabeca', q, creme, .7, False)
for q in ([(10, 1248, 228, 9), (15, 1254, 244, 8), (15, 1255, 262, 0)], [(18, 1236, 224, 9), (27, 1238, 238, 8), (30, 1238, 256, 0)], [(18, 1222, 214, 10), (30, 1214, 220, 8), (42, 1200, 224, 0)], [(20, 1222, 228, 10), (33, 1216, 238, 8), (42, 1206, 250, 0)]): mj('cabeca', q, creme, .5)
# ---- ombreira em duas camadas de pontas, losango e suporte
def omb(t): t.cor(AZ); t.cor(CR, (t.r > .34) & (t.r < .54) & (abs(t.c - .5) > .07)); t.cor(LJ, (t.r > .82) | (t.r < .09) | (t.c < .04) | (t.c > .96)); t.cor(LJE, t.c > .998); return t.img
def pontas(o, T, B, f, bojo, pinta, esp=3.4):
    T, B = SV(T, 2), np.array(B, float); G = [[p(*(a * (1 - r) + b * r + np.array((bojo, 0, 0)) * np.sin(np.pi * r))) for a, b in zip(T, B)] for r in (0, .25, .5, .75, 1)]; return chapa(m, o, G, esp * K, pinta, f, True, 1.9)
pontas('braco', [(43, 1112, 268), (47, 1145, 256), (47, 1178, 254), (43, 1206, 266)], [(80, 1084, 328), (68, 1106, 314), (61, 1124, 304), (61, 1142, 300), (62, 1160, 304), (62, 1176, 304), (59, 1190, 302), (57, 1202, 308), (56, 1214, 326)], (1, .2, .1), 6, omb)
G = pontas('braco', [(36, 1118, 246), (42, 1145, 238), (42, 1172, 238), (36, 1198, 246)], [(86, 1078, 304), (72, 1104, 288), (61, 1124, 278), (62, 1140, 277), (64, 1158, 288), (62, 1174, 277), (60, 1188, 276), (57, 1202, 282), (55, 1216, 300)], (1, .4, .1), 9, omb)
XS = 1150
def dia(t): q = np.maximum(0, abs(t.c - .5) * 2); r_ = abs(t.r - .5) * 2; d = r_; t.cor(LJ); t.cor(CR, (d < .62) & (q < .70)); t.cor(AZ, (d < .40) & (q < .45)); t.cor(CR, (d < .16) & (q < .22)); return t.img
chapa(m, 'tronco', [[p(62 + 10 * (Y - 216) / 54, XS + u * w, Y) for u in (-1, -.5, 0, .5, 1)] for Y, w in ((216, .5), (227, 10), (238, 20), (252, 11), (270, .5))], 4 * K, dia, (1, .3, 0), True, 2.6)
aro_('tronco', (61, XS - 1, 216), 9.6, 4.6, jade); M.fio('tronco', SV([(61, XS - 1, 218), (60, XS - 5, 203), (49, XS - 16, 184), (30, XS - 28, 171)], 2), 5.4, cobre, True, 8)
# ---- garupa em pontas e suporte de tras
pontas('quadril', [(16, 1040, 256), (22, 1018, 252), (22, 992, 255), (14, 970, 266)], [(48, 1050, 296), (54, 1036, 300), (61, 1024, 306), (64, 1012, 320), (62, 1002, 346), (62, 992, 320), (57, 983, 306), (48, 974, 300), (38, 966, 306)], (1, .5, 0), 13, omb)
aro_('quadril', (24, 982, 255), 11, 5, cobre); M.fio('quadril', SV([(24, 982, 254), (30, 972, 240), (32, 972, 226), (30, 980, 204), (26, 990, 184)], 2), 5.6, cobre, True, 6); aro_('quadril', (32, 971, 233), 9.6, 4.4, jade)
# ---- canhao
YC = lambda X: 150 - .047 * (X - 1040); ex = lambda L, cor, n=12, dens=1.2, a=0: cil('canhao', [(a, X, YC(X), r) for X, r in L], cor, n, dens)
def cone(t): t.cor(AZ); t.cor(CR, abs(t.u * 12 % 2 - 1) < .16); t.cor(LJ, (t.v < .10) | (t.v > .92)); return t.img
ex([(950, 8), (954, 13), (966, 13), (970, 9)], cobre); ex([(968, 10), (978, 11), (1000, 17), (1012, 19)], cone); aro = lambda X0, X1, r: ex([(X0, r - 5), (X0 + 2, r), (X1 - 2, r), (X1, r - 5)], cobre, 16)
aro(1008, 1027, 29); aro(1068, 1084, 26)
def bob(t): t.cor(VM); t.cor(FIOS, (t.v * 11 % 1) < .55); return t.img
ex([(1025, 22), (1070, 22)], bob, 16, 1.6); ex([(1082, 15), (1100, 17), (1130, 15), (1152, 13)], cone, 12, 1.5)
for q in ([(0, 1004, 128, 7), (0, 996, 122, 5), (0, 988, 116, 0)],): mj('canhao', q, azul, .7, False)
def tubo_(t): X = R.X(t.z); t.cor(CR); t.cor(CRE, t.n[..., 1] < -.45); t.cor(CIANO, (abs(R.Y(t.y) - YC(X)) < 1.7) & (X > 1160)); return t.img
ex([(1148, 11.4), (1220, 11.2), (1290, 11)], tubo_, 12, 1.5)
def bico(t): t.cor(LJ); t.cor(AZ, t.v > .70); t.cor(TINTA, t.v > .84); return t.img
ex([(1286, 11), (1287, 14.4), (1303, 14.4), (1304, 9), (1296, 8), (1295.6, .4)], bico, 14, 1.4)
def seta(t): t.cor(AZ); t.cor(CR, abs(t.r - .5) < .10); t.cor(LJ, (t.r < .16) | (t.r > .84)); t.cor(LJE, t.c > .998); return t.img
for s, T in ((1, [(1090, 146, 146), (1115, 128, 141), (1140, 118, 134), (1165, 110, 124), (1194, 103, 103.6)]), (-1, [(1090, 146, 146), (1115, 162, 148), (1140, 168, 153), (1162, 172, 160), (1186, 177, 176.4)])):
    chapa(m, 'canhao', [[p(17 - 7 * i / 4, X, a * (1 - r) + b * r) for i, (X, a, b) in enumerate(T)] for r in (0, .5, 1)], 4 * K, seta, (1, 0, 0), True, 1.8)
    lamina(m, 'canhao', [(*p(0, 1100, 138 if s > 0 else 158), 15 * K), (*p(0, 1140, 126 if s > 0 else 162), 12 * K), (*p(0, 1190, 104 if s > 0 else 176), .4 * K)], 4 * K, azul, (0, s, .1), 1.5 * K, False, 1.)
elip(m, 'canhao', p(0, 1102, 116), (11 * K, 10 * K, 9 * K), cobre, False, 10); cil('canhao', [(0, 1102, YC(1102) - 12, 7), (0, 1102, 118, 7)], cobre, 8)
def luneta(t): t.cor(AZ); t.cor(LJ, (t.v < .16) | (t.v > .60) & (t.v < .84)); t.cor(CIANO, t.v > .90); return t.img
cil('canhao', [(0, 1108, 112, 8), (0, 1124, 111, 9), (0, 1131, 110.6, 10), (0, 1132, 110.6, 7.6), (0, 1132.4, 110.6, .4)], luneta, 10, 1.6); mj('canhao', [(0, 1096, 115, 7), (0, 1082, 113, 5), (0, 1066, 110, 0)], azul, .8, False)
M.fio('canhao', [(28, 984, 178), (28, 1050, 175), (28, 1118, 172)], 4.4, creme, True, 7)
for X, Y in ((988, 178), (1121, 171)): elip(m, 'canhao', p(28, X, Y), (9 * K, 9 * K, 10 * K), cobre, True, 9); M.no('canhao', (28, X + (11 if X < 1000 else -11), Y), (0, 0, 1), 7, jade, True, 1)
M.fio('canhao', [(27, 984, 176), (22, 970, 168), (10, 962, YC(962) + 6)], 4.6, cobre, True, 7); M.fio('canhao', [(28, 1121, 170), (25, 1118, 158), (15, 1112, YC(1112) + 4)], 4.8, cobre, True, 7); M.no('canhao', (25, 1118, 157), (0, 1, .2), 7, jade, True, 1)
# ---- rabo trancado e fitas
RB = SV([(0, 982, 284), (0, 962, 286), (0, 943, 297), (0, 925, 312)], 3); M.tranca('cauda1', RB, 11, (verm, dupla('a83428', '6c221c')), 6); M.no('cauda2', (0, 925, 313), (0, -.7, -.7), 13, jade, False, 1)
M.tranca('cauda2', SV([(0, 920, 318), (0, 906, 330), (0, 895, 343), (0, 890, 356)], 3), 7.4, (verm, dupla('a83428', '6c221c')), 5)
def fit(t): t.cor(CR); t.cor(CRE, t.c > .54); return t.img
for L in ([(-7, 922, 322, 5), (-13, 902, 350, 13), (-17, 888, 388, 13), (-16, 884, 430, .4)], [(7, 926, 322, 5), (13, 924, 354, 13), (15, 920, 396, 13), (12, 908, 456, .4)]):
    L = SV(L, 2); lamina(m, 'cauda2', [(*p(*q[:3]), max(q[3], .3) * K) for q in L], 2.6 * K, fit, (.8, .2, -.6), 1.5 * K, False, 1.5)
# ---- cabeca comprida com mandibula
LB = y_(218.6); Kr = rv.Cranio([rv.massa((0, y_(208), z_(1234)), (20.5 * K, 14 * K, 14 * K, 25 * K, 20 * K)), rv.massa((0, y_(213), z_(1254)), (9.4 * K, 8.4 * K, 9.6 * K, 37 * K, 30 * K), 2.1)], y_(213), LB, z_(1252), ceu=3 * K, solda=6); OV, KO = [], 50 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VM); t.cor(CR, Y > 212.6 - .04 * (X - 1240)); t.cor(CRE, (Y > 213) & (t.n[..., 1] < -.7)); olho_solto(t, OV, KO, '38c8dc', '1a1418', 'eafcff'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X < 1262)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1215, 1219, 1226, 1235, 1244, 1252, 1260, 1268, 1276, 1283)], 3.6); m.pecas[-1]['P'][0] = p(0, 1213, 210); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1246, 217))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 4 * K) & (R.X(t.z) > 1258)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1251, 1258, 1265, 1272, 1279)], 2.4, fundo=2.6 * K)
for o, a, X, Y0, Y1 in (('cabeca', 4.6, 1283, 217.6, 223), ('cabeca', 7, 1270, 217.6, 221), ('queixo', 4, 1280, 220, 214.6), ('queixo', 6.4, 1266, 220, 216)): m.tubo(o, [(*p(a, X, Y0), 1.3 * K, 1.3 * K), (*p(a, X + .3, Y1), 0, 0)], dente, 6, par=True, tampa=False)
elip(m, 'cabeca', p(0, 1289, 211.4), (3.6 * K, 3 * K, 3.6 * K), lambda t: t.cor(TINTA).img, False, 10)
# ---- elmo: testeira azul de friso cobre, com bico entre os olhos
def elm(t): t.cor(AZ); t.cor(LJ, (t.r > .80) | (t.r < .08)); t.cor(CR, (abs(t.c - .5) < .05) & (t.r < .8)); t.cor(LJE, t.c > .998); return t.img
TE = [(-24, 1210, 202), (-23, 1222, 196), (-19, 1234, 193), (-10, 1243, 191), (0, 1246, 190), (10, 1243, 191), (19, 1234, 193), (23, 1222, 196), (24, 1210, 202)]; BE = [(-25, 1212, 214), (-24, 1226, 210), (-20.6, 1240, 206), (-11, 1252, 202.4), (0, 1272, 204.6), (11, 1252, 202.4), (20.6, 1240, 206), (24, 1226, 210), (25, 1212, 214)]
chapa(m, 'cabeca', [[p(*(np.array(a) * (1 - r) + np.array(b) * r + np.array((0, 1, -3)) * np.sin(np.pi * r))) for a, b in zip(TE, BE)] for r in (0, .33, .67, 1)], 2.6 * K, elm, (0, .7, .6), False, 3.)
for q in ([(22, 1222, 198, 8), (29, 1212, 192, 6), (35, 1199, 181, 0)], [(23, 1220, 208, 8), (30, 1210, 208, 6), (35, 1198, 212, 0)]): mj('cabeca', q, azul, .5)
lamina(m, 'cabeca', [(*p(0, 1262, 201), .4 * K), (*p(0, 1250, 195), 5 * K), (*p(0, 1238, 186), .4 * K)], 3 * K, cobre, (0, .7, .7), 2 * K, False, 1.2)
def ore(t): X = R.X(t.z); t.cor(VM); t.cor(VME, t.n[..., 2] < -.2); f = (t.n[..., 2] > .25); t.cor(c1('5c1c1a'), f & (t.v > .12) & (t.v < .86) & (abs(t.u * 2 % 1 - .5) > .30)); return t.img
OR = SV([(14, 1229, 197), (17, 1228, 184), (21, 1227, 168), (24, 1226, 146)], 2); P_ = np.array([p(*q) for q in OR]); w = np.interp(np.linspace(0, 1, len(OR)), [0, .35, .7, 1], [10, 9.6, 5.6, 0]) * K; m.tubo('orelha', [(*q, r, r * .55) for q, r in zip(P_, w)], ore, 10, (.35, 0, 1), True, 2.4, tang=uni(np.gradient(P_, axis=0)), tampa=False)
# ---- brinco e fitas
cil('cabeca', [(17, 1234, 211.6, 6.4), (23, 1234, 211.6, 6.4), (25, 1234, 211.6, 4.4)], cobre, 12, 1.4, True); cil('cabeca', [(24.6, 1234, 211.6, 3.8), (26, 1234, 211.6, 3)], creme, 10, 1., True)
for L in ([(23.6, 1235, 216, 2.6), (25, 1235, 236, 6), (25, 1239, 250, 7.4), (24, 1246, 264, .4)], [(21, 1246, 216, 2.4), (20, 1254, 236, 5), (19, 1259, 248, 5.6), (17, 1264, 258, .4)]): lamina(m, 'fitab', [(*p(*q[:3]), max(q[3], .3) * K) for q in SV(L, 2)], 2. * K, fit, (1, 0, .35), 1 * K, True, 1.5)
# ---- movimento: firma as patas, mira e dispara; o tranco empurra o corpo para tras
def dispara(Z, pn, P):
    mira = {**P((.05, 0, .12, 0), None, (.05, 0, -.08, 0)), 'pos': (0, 0, -.05 * pn.L), 'baixa': .22, 'quadril': (4, 0, 0), 'tronco': (3, 0, 0), 'cabeca': (6, 0, 0), 'canhao': (2, 0, 0)}; solta = {**mira, 'pos': (0, 0, -.24 * pn.L), 'baixa': .17, 'quadril': (-6, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (-20, 0, 0), 'canhao': (-7, 0, 0)}
    return cena((0, Z), (.24, mira), (.42, {**mira, 'baixa': .25, 'canhao': (3, 0, 0)}), (.48, solta, 'bate'), (.56, {**solta, 'canhao': (2, 0, 0)}), (.66, {**solta, 'canhao': (-1, 0, 0), 'cabeca': (-14, 0, 0)}), (1, Z))
anima_quadrupede(m, 17, nuca=.5, queda='barriga', deitado={**par('braco', -62, 0, 14), **par('antebraco', -4), **par('mao', 60), **par('coxa', 50, 0, 16), **par('canela', 8), **par('pe', -52), 'cabeca': (6, 10, 5)}, marcha='passo', mexe={'fitab': (5, 0, 3), 'orelha': (3, 0, 3), 'cauda2': (5, 0, 5)}, cenas=dict(ataque=dispara), tempos=dict(espera=2.8, andar=1.1, ataque=1.5))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 12.6 * K, y_(207.4), 2.2 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.72, .3, 1))
MED = rv.medidas('miralcaide', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(7 * K, 4), fim=round(z_(1262), 4), k=.06, teto=round(LB + 3 * K, 4), pintada=0), iris=[[130, 236, 246], [56, 200, 220], [16, 108, 136]], longe=5.4); MED['olho'] = plano(OV, 26)
CARAS = rv.caras(dict(abre=1.25, bravo=1.35, pupila=.75, boca=0, sorriso=0), feliz=dict(boca=.5, arco=.8), animado=dict(boca=.8, bravo=.4), bravo=dict(bravo=1.4, boca=.8), assustado=dict(boca=.5, bravo=0), dormindo=dict(arco=.3), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
