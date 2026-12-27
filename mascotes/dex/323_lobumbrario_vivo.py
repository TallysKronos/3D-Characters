"""323 Lobumbrario, adulto: lobo-monstro de bracos enormes e corpo baixo, pelo marrom com roxo em chamas, luas crescentes no ombro, no braco e na coxa, juba em pontas, duas velas brancas em meia-lua presas por vareta creme de encaixe redondo nos ombros, espigao roxo no meio das costas e rabo de tufo com fita. A arte mostra os dentes: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=738). A cabeca fica na altura da vista de frente."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from vivo import *
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from voo import poli, molde
import rosto_vivo as rv
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
def anel_(o, a, b, r, cor, n=10, w=2.2, par=True): a, b = V(*p(*a)), V(*p(*b)); e = uni(b - a); m.tubo(o, [(*(a + e * h * K), q * K, q * K) for h, q in ((-w, r - 1.4), (-w * .5, r), (w * .5, r), (w, r - 1.4))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
def risco(u, v, L):
    """Traco de largura variavel: L = (u, v, meia largura)."""
    q = np.zeros(u.shape, bool)
    for (a, b, w), (c, d, z) in zip(L, L[1:]): s = np.clip(((u - a) * (c - a) + (v - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2 + 1e-9), 0, 1); q |= np.hypot(u - a - s * (c - a), v - b - s * (d - b)) < w + s * (z - w)
    return q
def tranca(o, Q, r, cores, n):
    """Rabo de corda: um fio por dentro e gomos inclinados que alternam de lado."""
    P = np.array([p(*q) for q in Q]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Tg = uni(np.gradient(P, axis=0)); h_ = s[-1] / n / K * .95; fio(m, o, [tuple(q) for q in P[::2]], r * .7 * K, cores[0], False, 6)
    for i in range(n):
        f = s[-1] * (i + .5) / n; c = np.array([np.interp(f, s, P[:, k]) for k in range(3)]); tg = uni(np.array([np.interp(f, s, Tg[:, k]) for k in range(3)])); e = 1 if i % 2 else -1; up = uni(np.cross(tg, V(1, 0, 0))); d = uni(tg + V(e * .55, 0, 0) + up * .25 * e); m.tubo(o, [(*(c + V(e * r * .33 * K, 0, 0) + d * h * h_ * K), q * r * K, q * r * K) for h, q in ((-1, 0), (-.55, .78), (0, 1), (.55, .78), (1, 0))], cores[i % 2], 7, (0, 1, 0), livre=True, tampa=False, tang=[tuple(d)] * 5)
def patao(osso, a, X0, X1, topo, w, cor, dedo, D=(-1, 0, 1)):
    """Pata grossa: calcanhar em X0, ponta em X1, dedos redondos de outra cor."""
    H = (0, 1, 0); L = X0 - X1; h = R.Y0 - topo; q = lambda a, f, y: p(a, X0 - L * f, R.Y0 - y); m.tubo(osso, [(*q(a, 0, h * .46), w * .68 * K, h * .44 * K), (*q(a, .24, h * .53), w * .93 * K, h * .53 * K), (*q(a, .54, h * .50), w * .96 * K, h * .50 * K), (*q(a, .76, h * .40), w * .85 * K, h * .38 * K)], cor, 12, H, True)
    for d in D: elip(m, osso, q(a + d * w * 1.28 / len(D) * 1.5, .74 - .04 * abs(d), h * .45), (w * 1.13 / len(D) * K, h * .45 * K, L * .27 * K), dedo, True, 10)
SV = lambda L, n=2: suave(np.array(L, float), n)
_RX, _MR, _CR, _VL, _CZ = ('3d395d', '2a2742'), ('a97d72', '7e5850'), ('edceb7', 'c4a08a'), ('e7dbdf', 'c6b6c2'), ('af9da9', '8c7a8a')
roxo, marr, creme, vela_ = (dupla(*c) for c in (_RX, _MR, _CR, _VL)); RX, RXE, MR, MRE, CR, CRE, VL, VLE, CZ, CZE, TINTA, BOCA, GOELA, LING = map(c1, (*_RX, *_MR, *_CR, *_VL, *_CZ, '16121e', 'a03c48', '3c1020', 'ec8c94'))
R = Regua(.0062, 1075, 477); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Lobumbrario', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1140, 325), p(0, 1070, 318), p(0, 965, 316), p(58, 1016, 292), p(79, 1022, 374), p(66, 990, 436), p(34, 1144, 326), p(47, 1158, 380), p(53, 1207, 440))
m.osso('asa', 'tronco', p(48, 984, 290), True); m.osso('cauda1', 'quadril', p(0, 1164, 306)); m.osso('cauda2', 'cauda1', p(0, 1196, 311)); m.osso('fita1', 'cauda1', p(0, 1197, 318))
lua_ = lambda X, Y, c, r, s=1: (np.hypot(X - c[0], Y - c[1]) < r) & (np.hypot(X - c[0] - r * .46 * s, Y - c[1] + r * .06) > r * .74)
zig = lambda v, h: h * abs((v % 1) * 2 - 1)
# ---- corpo baixo, peito largo
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MR); t.cor(MRE, t.n[..., 1] < -.35); topo = np.interp(X, (960, 1015, 1050, 1085, 1118, 1148, 1172), (285, 254, 262, 288, 297, 299, 320)); t.cor(RX, Y < topo + 6 + zig(X / 26, 16)); t.cor(RX, (X < 990 - zig(Y / 20, 10)) | (t.n[..., 1] < -.55) & (X < 1090 - zig(a / 14, 16))); return t.img
corpo(m, R, [(1174, 330, 1174, 330, 0), (1167, 306, 1169, 352, 24 * K), (1148, 298, 1150, 364, 38 * K), (1118, 296, 1118, 360, 38 * K), (1085, 287, 1085, 364, 44 * K), (1050, 262, 1052, 378, 56 * K), (1015, 253, 1018, 386, 62 * K), (985, 264, 990, 384, 53 * K), (962, 285, 966, 366, 38 * K), (945, 324, 945, 324, 0)], (2.2, 3.8), (90, 91), pele, 1.7)
# ---- bracos enormes e pernas de tras
def braco(t):
    X, Y = R.X(t.z), R.Y(t.y); f = t.n[..., 0] * np.sign(t.x); t.cor(MR); t.cor(MRE, f < -.5); q = Y > 402 - zig(t.u * 5, 26); t.cor(RX, q); t.cor(RXE, q & (f < -.5)); x = abs(t.x) / K; fr = t.n[..., 2] > .45
    t.cor(RX, lua_(X, Y, (1014, 306), 20) & (f > .3) & ~fr); t.cor(RX, lua_(x, Y, (78, 302), 17, -1) & fr); t.cor(RX, risco(X, Y, [(1034, 354, .5), (1040, 368, 3.6), (1032, 386, .5)]) & (f > .3) & ~fr); t.cor(RX, risco(x, Y, [(84, 352, .5), (90, 366, 3.4), (85, 384, .5)]) & fr); return t.img
def coxa(t): X, Y = R.X(t.z), R.Y(t.y); f = t.n[..., 0] * np.sign(t.x); t.cor(MR); t.cor(MRE, f < -.5); q = Y > 404 - zig(t.u * 5, 14); t.cor(RX, q); t.cor(RXE, q & (f < -.5)); t.cor(RX, lua_(X, Y, (1138, 341), 16) & (f > .3)); return t.img
def membro(os_, L, J, f): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, f, 1.7, 14)
membro(('braco', 'antebraco', 'mao'), [(48, 1020, 262, 20, 30), (62, 1019, 284, 31, 40), (71, 1018, 312, 34, 42), (76, 1020, 340, 31, 36), (78, 1021, 366, 32, 34), (76, 1014, 392, 31, 31), (71, 1002, 418, 25, 26), (67, 991, 438, 23, 24), (65, 984, 454, 27, 27)], (374, 436), braco)
membro(('coxa', 'canela', 'pe'), [(26, 1142, 312, 20, 34), (38, 1140, 334, 27, 38), (45, 1144, 357, 26, 32), (49, 1158, 378, 19, 22), (52, 1182, 393, 14, 17), (53, 1198, 414, 13, 14.5), (53, 1207, 438, 13, 14), (53, 1208, 456, 16, 17)], (374, 432), coxa)
def pata5(o, a, X0, X1, topo, w, D, g):
    patao(o, a, X0, X1, topo, w, roxo, roxo, D); L = X0 - X1; h = R.Y0 - topo; n = len(D)
    for d in D: x = a + d * w * 1.9 / n; X = X1 + L * (.06 + .05 * abs(d)); m.tubo(o, [(*p(x, X + 13 * g, 477 - h * .52), w * .74 / n * K, h * .24 * K), (*p(x, X + 3 * g, 477 - h * .55), w * .92 / n * K, h * .30 * K), (*p(x, X - 8 * g, 477 - h * .42), w * .80 / n * K, h * .25 * K), (*p(x, X - 17 * g, 477 - h * .18), w * .42 / n * K, h * .12 * K), (*p(x, X - 21 * g, 477 - .6), 0, 0)], creme, 8, (0, 1, 0), True, tampa=False, dens=1.4)
pata5('mao', 64, 1004, 926, 441, 44, (-2, -1, 0, 1, 2), 1.15); pata5('pe', 53, 1226, 1180, 452, 23, (-1, 0, 1), .75)
mc = lambda o, q, f=roxo, h=.5, v=1, par=None: mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, par, 6, voltas=v)
for q in ([(98, 1040, 330, 13), (106, 1054, 344, 9), (108, 1066, 360, 0)], [(102, 1036, 372, 13), (112, 1046, 368, 9), (120, 1056, 360, 0)], [(100, 1024, 392, 12), (108, 1036, 398, 8), (112, 1048, 408, 0)]): mc('antebraco' if q[0][2] > 365 else 'braco', q, marr)
for q in ([(82, 1006, 262, 13), (96, 1020, 258, 9), (108, 1034, 262, 0)], [(88, 1024, 276, 13), (102, 1040, 280, 9), (110, 1054, 292, 0)]): mc('braco', q)
for q in ([(40, 1164, 340, 12), (43, 1178, 352, 8), (44, 1186, 370, 0)], [(52, 1190, 386, 9), (52, 1204, 388, 6), (52, 1216, 398, 0)]): mc('coxa' if q[0][2] < 370 else 'canela', q)
# ---- crista de pontas e espigao das costas
cr_ = lambda q, f=roxo, par=None: mc('tronco', q, f, .62, 2, par)
for q, f in (([(0, 996, 276, 20), (0, 1014, 246, 17), (0, 1040, 222, 0)], marr), ([(0, 1016, 268, 21), (0, 1042, 246, 17), (0, 1078, 238, 0)], roxo), ([(0, 1040, 278, 20), (0, 1070, 262, 15), (0, 1106, 270, 0)], roxo), ([(0, 1066, 292, 17), (0, 1094, 284, 12), (0, 1122, 296, 0)], roxo)): cr_(q, f, False)
for q, f in (([(20, 1000, 278, 18), (34, 1020, 254, 14), (48, 1046, 236, 0)], roxo), ([(30, 1024, 276, 18), (44, 1050, 262, 13), (52, 1082, 258, 0)], marr), ([(34, 1050, 290, 17), (44, 1078, 284, 12), (46, 1108, 290, 0)], roxo)): cr_(q, f, True)
mecha(m, 'tronco', R, [(a * K, X, Y, r) for a, X, Y, r in ((0, 1062, 280, 17), (-6, 1058, 240, 16), (-7, 1052, 200, 12.5), (-2, 1042, 160, 7), (6, 1030, 122, 0))], roxo, .60, False, 8, voltas=3)
# ---- velas em meia-lua com vareta de encaixe redondo
I_ = SV([(48, 970, 278), (57, 994, 246), (67, 1016, 212), (66, 1014, 176), (52, 1000, 148), (18, 974, 122)], 2); O_ = SV([(115, 1112, 268), (125, 1116, 236), (122, 1106, 200), (103, 1078, 162), (68, 1034, 132), (18, 974, 121)], 2); VT = SV([(48, 970, 280), (62, 992, 252), (82, 1026, 234), (101, 1062, 230), (112, 1092, 240), (115, 1112, 268)], 2); NC = len(VT); cs = np.linspace(0, 1, NC); NR = len(I_)
def ve(i, j): c, r = cs[j], i / (NR - 1); q = I_[i] * (1 - c) + O_[i] * c; q = q + (VT[j] - (I_[0] * (1 - c) + O_[0] * c)) * (1 - r) ** 2.2; return q + np.array((5, 0, 0)) * np.sin(np.pi * c) * np.sin(np.pi * r)
def vel(t): t.cor(VL); q = t.c < .10 + .30 * np.sin(np.pi * np.clip(t.r * 1.02, 0, 1)) ** .8; t.cor(CZ, q); t.cor(CZE, q & (t.c < .05 + .16 * np.sin(np.pi * t.r))); return t.img
GV = [[p(*ve(i, j)) for j in range(0, NC, 1)] for i in range(NR)]; GV[-1] = [tuple(np.array(GV[-1][0]) + (np.array(GV[-2][j]) - np.array(GV[-2][0])) * .04) for j in range(NC)]; GV = chapa(m, 'asa', GV, 2.8 * K, vel, (.5, 0, 1), True, 1.6)
m.tubo('asa', [(*p(*q), r * K, r * K) for q, r in zip(VT, np.interp(np.linspace(0, 1, NC), [0, .2, .8, 1], [9.5, 8.4, 6, 0]))], creme, 9, (0, 1, 0), True, tampa=False)
m.tubo('asa', [(*p(*q), r * K, r * K) for q, r in zip(I_, np.interp(np.linspace(0, 1, NR), [0, .5, 1], [4.4, 3.4, 0]))], dupla(*_CZ), 6, (0, 0, 1), True, tampa=False)
elip(m, 'tronco', p(48, 966, 288), (17 * K, 17 * K, 16 * K), creme, True, 11); e0, e1 = V(*p(48, 966, 288)), V(*p(57, 984, 262)); d_ = uni(e1 - e0); m.tubo('tronco', [(*(e0 + d_ * h * K), r * K, r * K) for h, r in ((10, 11), (14, 14), (19, 14), (21, 10))], creme, 11, (0, 0, 1), True, tang=[tuple(d_)] * 4)
# ---- rabo, tufo e fita
m.tubo('cauda1', [(*p(0, X, Y), r * K, r * K) for X, Y, r in ((1156, 312, 15), (1168, 311, 13), (1182, 312, 10.5), (1196, 311, 9))], roxo, 9, (1, 0, 0), livre=True); elip(m, 'cauda2', p(0, 1194, 311), (10.5 * K, 10.5 * K, 10 * K), roxo, False, 10)
for q, f in (([(0, 1198, 308, 9), (0, 1196, 284, 15), (0, 1204, 262, 12), (0, 1222, 242, 0)], roxo), ([(0, 1200, 306, 9), (0, 1216, 280, 17), (0, 1238, 262, 11), (0, 1254, 256, 0)], marr), ([(0, 1202, 308, 9), (0, 1224, 294, 15), (0, 1246, 280, 10), (0, 1264, 274, 0)], roxo), ([(0, 1202, 311, 8), (0, 1220, 308, 11), (0, 1234, 306, 7), (0, 1246, 298, 0)], marr)): mc('cauda2', q, f, .75, 2, False)
for q in ([(3, 1200, 306, 8), (13, 1206, 286, 12), (18, 1220, 262, 0)], [(3, 1202, 308, 8), (12, 1220, 298, 11), (16, 1242, 290, 0)]): mc('cauda2', q, roxo, .6, 2, True)
def fit(t): t.cor(RX); t.cor(RXE, t.c < .30); return t.img
Q = SV([(0, 1197, 318, 4), (4, 1214, 338, 8), (9, 1238, 362, 13), (11, 1251, 392, 16), (8, 1246, 422, 15)], 3); E = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(E, axis=0)); n = uni(V(.85, 0, .5)); G = []
for i, (e, t_, w) in enumerate(zip(E, T, Q[:, 3])): l = uni(np.cross(t_, n)); u = i == len(E) - 1; G.append([tuple(e + l * w * K * c + t_ * (abs(c) * 22 * K if u else 0)) for c in (-1, -.5, 0, .5, 1)])
chapa(m, 'fita1', G, 2.6 * K, fit, tuple(n), False, 1.6)
# ---- juba, na altura da vista de frente
D_ = 24
def juba(t): t.cor(RX); t.cor(RXE, t.n[..., 1] < -.5); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((262, 975, 0, 0), (268, 972, 20, 16), (284, 966, 34, 27), (308, 960, 43, 33), (332, 957, 44, 32), (352, 954, 36, 26), (374, 950, 22, 16), (388, 948, 0, 0))], juba, 14, livre=True, dens=1.2, tampa=False)
mj = lambda q, f=roxo, par=None: mc('cabeca', q, f, .5, 2, par)
for q, f in (([(0, 930, 306, 12), (0, 936, 282, 13), (0, 952, 246, 11), (0, 976, 212, 0)], roxo), ([(0, 950, 286, 19), (0, 964, 246, 17), (0, 996, 206, 0)], marr), ([(0, 968, 288, 20), (0, 990, 246, 17), (0, 1022, 214, 0)], roxo)): mj(q, f, False)
for q, f in (([(13, 934, 302, 9), (17, 944, 280, 10), (20, 960, 256, 0)], roxo), ([(19, 950, 288, 14), (26, 966, 250, 14), (33, 992, 214, 0)], roxo), ([(27, 964, 288, 17), (42, 986, 256, 14), (52, 1012, 230, 0)], marr), ([(34, 950, 312, 13), (50, 962, 308, 10), (66, 978, 302, 0)], roxo), ([(34, 942, 326, 12), (48, 950, 328, 9), (60, 962, 334, 0)], roxo), ([(30, 938, 340, 12), (42, 944, 350, 9), (48, 956, 366, 0)], roxo), ([(20, 936, 350, 12), (28, 938, 368, 10), (30, 948, 390, 0)], roxo), ([(24, 920, 322, 7), (33, 928, 327, 6), (41, 938, 336, 0)], marr)): mj(q, f, True)
for q in ([(0, 930, 356, 14), (0, 930, 376, 12), (0, 940, 402, 0)], [(11, 932, 352, 12), (15, 934, 372, 10), (17, 944, 394, 0)]): mj(q, roxo, q[0][0] > 0)
# ---- cabeca com mandibula
LB = y_(340.5); Kr = rv.Cranio([rv.massa((0, y_(321), z_(930)), (28 * K, 21 * K, 23 * K, 27 * K, 30 * K)), rv.massa((0, y_(334), z_(901)), (12 * K, 9.5 * K, 13 * K, 21 * K, 30 * K), 2.3)], y_(334), LB, z_(907), ceu=3.4 * K, solda=6); OV, KO = [], 56 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MR); t.cor(MRE, t.n[..., 1] < -.5); f = t.n[..., 1] > -.3; topo = Y < 322
    t.cor(RX, f & topo & (a < np.interp(Y, [298, 305, 312, 322], [15, 9, 5, 0]))); t.cor(RX, f & risco(a, Y, [(2, 326, .5), (6, 319, 1.7), (9, 311, .5)]) & (X < 925)); t.cor(RX, (X < 912) & (a < 3.4) & (Y < 334) & (Y > 326)); t.cor(RX, (X > 936) & (a > 17)); t.cor(RX, (abs(Y - 334 - .2 * a) < 1.4) & (a > 17) & (X > 915))
    olho_solto(t, OV, KO, '58d0dc', '16121e'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 900)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (958, 952, 942, 931, 922, 915, 910, 905, 899, 894, 890, 886)], 3.8); m.pecas[-1]['P'][0] = p(0, 960, 321); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 917, 341))
def queixo(t): t.cor(MR); t.cor(MRE, t.n[..., 1] < -.35); t.cor(RX, (t.n[..., 1] < .2) & (R.X(t.z) < 893)); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 5.4 * K) & (R.X(t.z) < 905)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (909, 905, 900, 895, 890)], 2.4, fundo=3.4 * K); br = dupla('fff6ec', 'd8c4b4')
for o, a, X, Y0, Y1 in (('cabeca', 6.8, 887, 339, 347.5), ('cabeca', 8.4, 893, 339.5, 344.5), ('cabeca', 9.4, 899, 339.5, 344.5), ('queixo', 5.6, 888, 343, 335.5), ('queixo', 8, 896, 343, 338)): m.tubo(o, [(*p(a, X, Y0), 1.8 * K, 1.8 * K), (*p(a, X - .4, Y1), 0, 0)], br, 6, par=True, tampa=False)
elip(m, 'cabeca', p(0, 881.5, 329), (5.8 * K, 4.4 * K, 4.6 * K), lambda t: t.cor(TINTA).img, False, 10)
def ore(t): t.cor(MR); t.cor(CR, (abs(t.c - .5) < .27 * (1 - t.r)) & (t.r > .08)); t.cor(CRE, (abs(t.c - .42) < .07 * (1 - t.r)) & (t.r > .2)); return t.img
G = lamina(m, 'cabeca', [(*p(*q[:3]), q[3] * K) for q in SV([(23, 934, 308, 9), (28, 938, 292, 11), (32, 945, 274, 7.5), (35, 954, 254, .3)], 2)], 4 * K, ore, (.35, 0, 1), -2.4 * K, True, 2.); forro(m, 'cabeca', np.array(G), (.35, 0, 1), 6 * K, roxo)
# ---- movimento: ergue as velas, salta e esmaga com as patas
bat = lambda z, y=0: par('asa', 0, y, z); jan = lambda f, a, b: np.sin(np.pi * np.clip((f - a) / (b - a), 0, 1))
anima_quadrupede(m, 22, bote='garra', nuca=.45, queda='barriga', rabo=6, deitado={**par('braco', -60, 0, 18), **par('antebraco', -4), **par('mao', 58), **par('coxa', 58, 0, 18), **par('canela', 8), **par('pe', -56), 'cabeca': (2, 8, 4)}, mexe={'asa': (0, 2, 3), 'cauda2': (0, 5, 4), 'fita1': (4, 4, 5)}, extra=dict(ataque=lambda f: bat(10 * jan(f, 0, .42) - 14 * jan(f, .4, .75)), vitoria=lambda f: bat(-10 * abs(np.sin(2 * np.pi * f))), queda=lambda f: bat(-22 * min(1, f / .5), -10 * min(1, f / .5))), tempos=dict(espera=2.7, andar=.95))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 13.5 * K, y_(322), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.75, .3, 1))
MED = rv.medidas('lobumbrario', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(10 * K, 4), fim=round(z_(905), 4), k=.08, teto=round(LB + 3.4 * K, 4), pintada=0), iris=[[176, 246, 246], [92, 212, 222], [32, 116, 148]], longe=5.4); MED['olho'] = plano(OV, 24)
CARAS = rv.caras(dict(abre=1.05, bravo=1.25, pupila=.45, boca=.55, sorriso=0), feliz=dict(boca=.35, bravo=.3), animado=dict(abre=1.3, boca=.8, bravo=.4), bravo=dict(abre=1.15, boca=1., bravo=1.45), assustado=dict(abre=1.6, boca=.5), piscadinha=dict(boca=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
