"""326 Lunarrufo, crianca (linha Lobumbrario): filhote de lobisomem marrom com marinho nas pontas, mascara escura em volta dos olhos, orelhas enormes (a esquerda dele dobrada), luas no ombro e na coxa, uma vela em meia-lua presa por vareta creme de encaixe redondo no meio das costas e rabo de tufo com argola e fita. A arte mostra dentes e lingua: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=761)."""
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
_RX, _MR, _CR, _VL, _CZ = ('312f5d', '211f42'), ('94706c', '70595c'), ('fce7d6', 'd2b4a4'), ('e7e2e6', 'c6bfca'), ('a89fa9', '877e8c')
roxo, marr, creme, vela_ = (dupla(*c) for c in (_RX, _MR, _CR, _VL)); RX, RXE, MR, MRE, CR, CRE, VL, VLE, CZ, CZE, TINTA, BOCA, GOELA, LING = map(c1, (*_RX, *_MR, *_CR, *_VL, *_CZ, '16121e', '8c2c3c', '3c1020', 'ee6e6a'))
R = Regua(.0033, 1062, 470); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Lunarrufo', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1120, 330), p(0, 1050, 325), p(0, 984, 288), p(38, 1002, 312), p(42, 1006, 378), p(42, 978, 434), p(34, 1122, 338), p(42, 1150, 390), p(48, 1186, 436))
m.osso('vela', 'tronco', p(0, 1026, 305)); m.osso('cauda1', 'quadril', p(0, 1146, 314)); m.osso('cauda2', 'cauda1', p(0, 1203, 293)); m.osso('fita1', 'cauda1', p(0, 1210, 300)); m.osso('fita2', 'fita1', p(0, 1278, 318))
lua_ = lambda X, Y, c, r, s=1: (np.hypot(X - c[0], Y - c[1]) < r) & (np.hypot(X - c[0] - r * .42 * s, Y - c[1] + r * .06) > r * .66)
zig = lambda v, h: h * abs((v % 1) * 2 - 1)
# ---- corpo
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MR); t.cor(MRE, t.n[..., 1] < -.4); topo = np.interp(X, (980, 1035, 1100, 1130, 1150), (285, 288, 294, 302, 312)); t.cor(RX, (Y < topo + 10 + zig(X / 22, 12)) & (X < 1086)); t.cor(RX, (X < 1000 - zig(Y / 18, 10)) | (Y > 352 + zig(X / 20, 9)) & (X < 1064)); t.cor(RXE, (Y > 352 + zig(X / 20, 9)) & (X < 1064) & (t.n[..., 1] < -.6)); return t.img
corpo(m, R, [(1158, 330, 1158, 330, 0), (1152, 312, 1154, 350, 26 * K), (1132, 302, 1134, 366, 40 * K), (1104, 294, 1102, 364, 40 * K), (1072, 292, 1070, 366, 42 * K), (1040, 290, 1036, 375, 45 * K), (1008, 288, 1002, 377, 45 * K), (980, 286, 974, 368, 39 * K), (958, 292, 954, 348, 27 * K), (942, 320, 942, 320, 0)], (2.2, 3.8), (90, 91), pele, 1.7)
# ---- pernas e patas de tres dedos redondos
def braco(t): X, Y = R.X(t.z), R.Y(t.y); f = t.n[..., 0] * np.sign(t.x); t.cor(MR); t.cor(MRE, f < -.5); q = Y > 408 - zig(t.u * 4, 22); t.cor(RX, q); t.cor(RXE, q & (f < -.5)); t.cor(RX, (f > .1) & lua_(X, Y, (1003, 356), 21)); return t.img
def coxa(t): X, Y = R.X(t.z), R.Y(t.y); f = t.n[..., 0] * np.sign(t.x); t.cor(MR); t.cor(MRE, f < -.5); q = Y > 414 - zig(t.u * 4, 16); t.cor(RX, q); t.cor(RXE, q & (f < -.5)); t.cor(RX, lua_(X, Y, (1124, 350), 23) & (f > .2)); return t.img
def membro(os_, L, J, f): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, f, 1.7, 14)
membro(('braco', 'antebraco', 'mao'), [(34, 1004, 302, 14, 24), (40, 1003, 322, 19, 32), (43, 1003, 346, 20, 34), (43, 1004, 370, 20, 31), (42, 997, 394, 20.5, 29), (42, 986, 418, 21.5, 28), (42, 976, 440, 24, 29), (42, 972, 456, 26, 30)], (366, 430), braco)
membro(('coxa', 'canela', 'pe'), [(28, 1126, 314, 15, 26), (36, 1124, 334, 20, 33), (40, 1127, 356, 21, 33), (43, 1140, 378, 19, 28), (46, 1158, 398, 16, 22), (47, 1174, 418, 15, 18), (48, 1184, 438, 17, 19), (48, 1186, 456, 20, 21)], (380, 430), coxa)
def pata3(o, a, X0, X1, w, h, k):
    c = (X0 + X1) / 2; m.tubo(o, [(*p(a, c, Y), w * q * K, (X0 - X1) / 2 * q * K) for Y, q in ((470 - h * 1.02, .62), (470 - h * .86, .84), (470 - h * .5, 1), (470 - h * .14, .98), (470, .86))], roxo, 14, (0, 0, 1), True, 1.4)
    for d, s, f in ((-.64, .86, 6), (0, 1, 0), (.64, .86, 6)): elip(m, o, p(a + d * w, X1 + (9 + f) * k, 470 - h * .40 * s - .6), (w * .37 * K, h * .42 * s * K, 15 * k * K), creme, True, 10)
pata3('mao', 42, 1000, 930, 32, 37, 1.); pata3('pe', 48, 1208, 1156, 27, 30, .8)
mc = lambda o, q, f=roxo, h=.5, v=1, par=None: mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, par, 6, voltas=v)
for q in ([(52, 1022, 384, 11), (56, 1034, 396, 8), (58, 1028, 420, 0)], [(56, 1016, 372, 10), (62, 1032, 376, 7), (64, 1040, 392, 0)]): mc('antebraco', q, marr)
for q in ([(0, 1040, 296, 13), (0, 1066, 290, 10), (0, 1092, 296, 0)],): mc('tronco', q, roxo, .8, 2, False)
for q in ([(22, 1006, 294, 13), (30, 1034, 290, 11), (34, 1066, 298, 0)], [(32, 1000, 306, 12), (42, 1022, 312, 9), (46, 1046, 326, 0)]): mc('tronco', q, roxo, .5, 2)
# ---- vareta, encaixe e vela em meia-lua (uma so, abaulada para os dois lados)
O_ = SV([(0, 1000, 98), (0, 1040, 87.5), (0, 1086, 95), (0, 1126, 121), (0, 1154, 160), (0, 1169, 205)], 3); I_ = SV([(0, 1000, 98), (46, 1056, 116), (74, 1080, 152), (54, 1080, 196), (12, 1056, 240), (0, 1028, 286)], 3); VT = SV([(0, 1169, 205), (0, 1138, 189), (0, 1102, 205), (0, 1060, 244), (0, 1028, 286)], 2); NC, NR = len(O_), len(VT); cu = np.linspace(0, 1, NC)
def ve(i, j): c, r = cu[j], i / (NR - 1); h = np.array((np.sin(r * np.pi / 2), r, r)); q = O_[j] * (1 - h) + I_[j] * h; return q + (VT[i] - (O_[-1] * (1 - r) + I_[-1] * r)) * c ** 2.4 * np.array((0, 1, 1))
def vel(t): t.cor(VL); q = t.r > 1 - .42 * np.sin(np.pi * np.clip(t.c * 1.0, 0, 1)) ** .8; t.cor(CZ, q); return t.img
chapa(m, 'vela', [[p(*ve(i, j)) for j in range(NC)] for i in range(NR)], 2.6 * K, vel, (1, .3, 0), True, 1.5)
fio(m, 'vela', [p(*q) for q in SV([(0, 1024, 306), (0, 1052, 273), (0, 1086, 236), (0, 1117, 210), (0, 1144, 196), (0, 1170, 206)], 3)], [r * K for r in np.interp(np.linspace(0, 1, 16), [0, .5, 1], [9.5, 8, 2])], creme, False, 9)
elip(m, 'tronco', p(0, 1025, 293), (20 * K, 14 * K, 20 * K), creme, False, 14); fio(m, 'tronco', [p(14 * np.cos(g), 1025 + 14 * np.sin(g), 281) for g in np.linspace(0, 2 * np.pi, 15)], 3 * K, creme, False, 6, True)
# ---- rabo, argola, tufo e fita
def rab(t): t.cor(MR); t.cor(MRE, t.n[..., 1] < -.3); return t.img
m.tubo('cauda1', [(*p(0, X, Y), r * K, r * K) for X, Y, r in ((1136, 318, 16), (1154, 316, 14.5), (1174, 311, 13), (1190, 303, 11), (1200, 296, 9))], rab, 10, (1, 0, 0), livre=True, dens=1.2)
for s_ in (-1, 1): anel_('cauda2', (0, 1200 + 4 * s_, 297 - 3 * s_), (0, 1206 + 4 * s_, 292 - 3 * s_), 12.5, roxo, 11, 3.4, False)
def tuf(t): t.cor(MR); t.cor(MRE, t.n[..., 1] < -.4); t.cor(RX, R.X(t.z) > 1240 + zig(t.u * 3, 14) - .5 * (R.Y(t.y) - 250)); return t.img
for q, f, h in (([(0, 1204, 290, 9), (0, 1216, 268, 24), (0, 1240, 244, 24), (0, 1260, 226, 13), (0, 1282, 213, 0)], tuf, .72), ([(0, 1204, 284, 9), (0, 1202, 262, 13), (0, 1210, 232, 0)], marr, .7), ([(0, 1212, 288, 9), (0, 1240, 278, 15), (0, 1258, 262, 10), (0, 1271, 240, 0)], tuf, .7), ([(0, 1210, 292, 8), (0, 1230, 294, 8), (0, 1250, 292, 0)], marr, .8)): mc('cauda2', q, f, h, 2, False)
def fit(t): t.cor(RX); t.cor(RXE, t.c > .72); return t.img
def fita_(o, Q, n):
    E = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(E, axis=0)); n = uni(V(*n)); G = []
    for i, (e, t_, w) in enumerate(zip(E, T, Q[:, 3])): l = uni(np.cross(t_, n)); G.append([tuple(e + l * w * K * c) for c in (-1, -.33, .33, 1)])
    chapa(m, o, G, 2.6 * K, fit, tuple(n), False, 1.5)
F1 = SV([(0, 1208, 299, 5), (3, 1224, 312, 7), (8, 1244, 316, 8), (13, 1262, 312, 9), (17, 1278, 318, 11)], 2); F2 = SV([(17, 1278, 318, 11), (20, 1290, 340, 16), (20, 1296, 370, 20), (14, 1290, 398, 22), (6, 1274, 420, 21)], 2); fita_('fita1', F1, (.6, .5, .3)); fita_('fita2', F2, (.85, 0, .5)); fita_('fita2', SV([(14, 1290, 396, 20), (20, 1284, 418, 20), (22, 1268, 440, 18)], 2), (.85, 0, .5))
# ---- juba do pescoco e do peito
def juba(t): t.cor(RX); t.cor(RXE, t.n[..., 1] < -.5); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((262, 984, 0, 0), (266, 982, 26, 26), (284, 976, 37, 34), (304, 970, 38, 32), (326, 962, 31, 25), (346, 956, 20, 15), (360, 953, 0, 0))], juba, 14, livre=True, dens=1.2, tampa=False)
mj = lambda q, f=roxo, par=None: mc('cabeca', q, f, .5, 2, par)
for q in ([(0, 936, 300, 14), (0, 932, 322, 13), (0, 938, 352, 0)], [(0, 944, 322, 15), (0, 942, 346, 13), (0, 950, 380, 0)]): mj(q, roxo, False)
for q in ([(15, 938, 304, 12), (21, 932, 324, 10), (24, 936, 346, 0)], [(24, 946, 312, 14), (31, 944, 334, 11), (32, 950, 360, 0)], [(32, 958, 296, 14), (48, 954, 306, 11), (62, 960, 304, 0)], [(34, 974, 290, 14), (50, 984, 300, 11), (62, 998, 316, 0)], [(30, 992, 284, 14), (40, 1010, 284, 11), (48, 1030, 294, 0)]): mj(q)
branco = dupla('f4eff4', 'c9c0cc')
for q in ([(0, 929, 286, 11), (0, 922, 303, 10), (0, 928, 328, 0)], ): mj(q, branco, False)
for q in ([(7, 930, 286, 10), (12, 925, 298, 8), (15, 930, 316, 0)], ): mj(q, branco)
# ---- cabeca com mandibula
LB = y_(260.5); Kr = rv.Cranio([rv.massa((0, y_(238), z_(950)), (48 * K, 40 * K, 36 * K, 44 * K, 42 * K)), rv.massa((0, y_(253), z_(912)), (21 * K, 12 * K, 19 * K, 21 * K, 34 * K), 2.3)], y_(253), LB, z_(926), ceu=3.4 * K, solda=7); OV, KO = [], 112 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MR); t.cor(MRE, t.n[..., 1] < -.5); f = X < 960; e = (a - 30) * np.cos(.18) - (Y - 238) * np.sin(.18), (a - 30) * np.sin(.18) + (Y - 238) * np.cos(.18)
    t.cor(RX, f & ((e[0] / 23) ** 2 + (e[1] / 15.5) ** 2 < 1)); t.cor(RX, f & risco(a, Y, [(44, 238, 7), (56, 231, 3.4), (62, 226, .3)])); t.cor(RX, f & (Y < 234) & (poli(a, Y, [(-1, 200), (0, 200), (4.4, 210), (6, 214), (12, 210), (11, 218), (7, 224), (0, 231), (-1, 231)]))); t.cor(RX, (X > 962 + zig(Y / 20, 10))); t.cor(RX, (X < 899) & (Y < 252) & (a < 9))
    olho_solto(t, OV, KO, '4cc4cc', '16121e'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 915)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (992, 986, 974, 962, 950, 940, 931, 924, 917, 910, 903, 897, 892)], 3.6); m.pecas[-1]['P'][0] = p(0, 993, 238); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 930, 262))
def queixo(t): t.cor(MR); t.cor(MRE, t.n[..., 1] < -.35); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 11 * K) & (R.X(t.z) < 922)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (928, 922, 915, 907, 900, 895)], 2.2, fundo=3.4 * K); br = dupla('fffaf2', 'd8c8c0')
for o, a, X, Y0, Y1, r in (('cabeca', 9.6, 898, 259, 269, 2.6), ('cabeca', 14, 906, 259, 266, 2.2), ('queixo', 10, 900, 263, 255, 2.2)): m.tubo(o, [(*p(a, X, Y0), r * K, r * K), (*p(a, X - .4, Y1), 0, 0)], br, 7, par=True, tampa=False)
elip(m, 'cabeca', p(0, 890, 247), (9.4 * K, 6.4 * K, 6 * K), lambda t: t.cor(RXE).img, False, 11)
# ---- bochechas em tufo, topete e orelhas
for q, f in (([(43, 948, 232, 14), (60, 956, 216, 11), (74, 966, 196, 0)], roxo), ([(45, 946, 246, 15), (66, 950, 240, 12), (83, 958, 230, 0)], roxo), ([(42, 944, 262, 14), (62, 944, 268, 14), (79, 950, 277, 0)], marr), ([(34, 940, 274, 12), (48, 940, 283, 11), (60, 946, 292, 0)], marr), ([(40, 970, 250, 14), (56, 990, 246, 11), (62, 1012, 236, 0)], roxo), ([(32, 978, 262, 14), (44, 1002, 266, 10), (48, 1026, 260, 0)], roxo)): mj(q, f)
for q in ([(0, 938, 204, 10), (0, 936, 193, 8), (0, 926, 184, 0)], [(8, 940, 204, 8), (10, 944, 193, 6), (14, 946, 180, 0)], [(-8, 940, 204, 8), (-10, 944, 193, 6), (-14, 946, 182, 0)]): mj(q, marr, False)
def ore(topo):
    def f(t): t.cor(MR); t.cor(RX, t.r > topo - .10 * abs(t.c - .5)); q = (abs(t.c - .5) < .33 * np.clip((1.02 - t.r) * 1.6, 0, 1)) & (t.r > .06); t.cor(CR, q); t.cor(CRE, q & (t.c < .5 - .16 * (1 - t.r))); return t.img
    return f
def orelha(s, L, f, d=2.6): G = lamina(m, 'cabeca', [(*p(s * q[0], q[1], q[2]), q[3] * 1.14 * K) for q in SV(L, 3)], 4 * K, f, (s * .62, 0, .8), -d * K, False, 2.); forro(m, 'cabeca', np.array(G), (s * .62, 0, .8), 6 * K, lambda t: (t.cor(MR), t.cor(RX, t.r > .52), t.img)[-1], False)
orelha(-1, [(34, 946, 212, 17), (38, 952, 192, 24), (39, 958, 170, 24), (37.5, 964, 146, 16.5), (36.5, 969, 124, 8), (36, 971, 109, .4)], ore(.66)); orelha(1, [(34, 946, 212, 17), (39, 954, 192, 23), (44, 962, 172, 21), (50, 968, 154, 17), (55, 972, 143, 13.5)], ore(.80))
def aba(t): t.cor(RX); t.cor(RXE, t.c > .7); return t.img
lamina(m, 'cabeca', [(*p(*q[:3]), q[3] * K) for q in SV([(51, 974, 147, 13), (63, 970, 142, 14), (76, 964, 152, 13), (85, 960, 168, 8), (91, 958, 183, .4)], 3)], 4.4 * K, aba, (.3, .55, .8), 2.4 * K, False, 1.6)
# ---- movimento
bat = lambda z, y=0: {'vela': (z, y, 0)}; jan = lambda f, a, b: np.sin(np.pi * np.clip((f - a) / (b - a), 0, 1))
anima_quadrupede(m, 24, bote='garra', nuca=.8, queda='lado', rabo=8, mexe={'vela': (2, 0, 2), 'cauda2': (0, 6, 5), 'fita1': (4, 4, 4), 'fita2': (5, 5, 5)}, extra=dict(ataque=lambda f: bat(-10 * jan(f, 0, .42) + 12 * jan(f, .4, .75)), vitoria=lambda f: bat(8 * abs(np.sin(2 * np.pi * f)))), tempos=dict(espera=2.3, andar=.8))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 29 * K, y_(238), 7 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.75, .3, 1))
MED = rv.medidas('lunarrufo', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(16 * K, 4), fim=round(z_(924), 4), k=.08, teto=round(LB + 3.4 * K, 4), pintada=0), iris=[[176, 246, 246], [76, 196, 204], [28, 108, 128]], longe=5.0); MED['olho'] = plano(OV, 10)
CARAS = rv.caras(dict(abre=1.35, bravo=.35, pupila=.6, boca=.7, sorriso=0), feliz=dict(boca=.8, bravo=0, arco=.9), animado=dict(abre=1.5, boca=1., bravo=0), bravo=dict(abre=1.25, boca=.9, bravo=1.35), assustado=dict(abre=1.7, boca=.5, bravo=0), piscadinha=dict(boca=.5), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
