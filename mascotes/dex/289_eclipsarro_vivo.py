"""289 Eclipsarro, adulto: lobo sombrio de juba em pontas, com o disco do eclipse amarrado nas costas entre quatro presas (duas na nuca, duas nos quadris), luas no ombro e na coxa, garras claras e rabo de duas fitas rasgadas. A arte mostra os dentes: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=868). O disco fica na diagonal, para aparecer de frente, de lado e de costas."""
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
_RX, _MR, _CR, _PT, _CZ = ('41316e', '2a1e4c'), ('ad7c6b', '80564a'), ('f8e2d0', 'd0b09e'), ('2a2930', '1c1b21'), ('d8c4c0', 'a08c8e')
roxo, marr, creme, preto = (dupla(*c) for c in (_RX, _MR, _CR, _PT)); RX, RXE, MR, MRE, CR, CRE, PT, PTE, CZ, CZE, TINTA, BOCA, GOELA, LING = map(c1, (*_RX, *_MR, *_CR, *_PT, *_CZ, '16101e', '8c3440', '340e1c', 'e88490'))
R = Regua(.0060, 1125, 497); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Eclipsarro', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1200, 385), p(0, 1115, 378), p(0, 1036, 368), p(40, 1078, 372), p(47, 1084, 426), p(46, 1058, 470), p(34, 1206, 388), p(41, 1212, 426), p(43, 1254, 454))
m.osso('disco', 'tronco', p(0, 1165, 350)); m.osso('cauda1', 'quadril', p(0, 1238, 372)); m.osso('cauda2', 'quadril', p(0, 1238, 376))
lua_ = lambda X, Y, c, r: (np.hypot(X - c[0], Y - c[1]) < r) & (np.hypot(X - c[0] - r * .46, Y - c[1] + r * .16) > r * .66)
zig = lambda v, h: h * abs((v % 1) * 2 - 1)
# ---- corpo
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MR); t.cor(MRE, t.n[..., 1] < -.3); t.cor(CZ, t.n[..., 1] < -.72); t.cor(CZE, (t.n[..., 1] < -.72) & (X > 1150)); topo = np.interp(X, (1030, 1080, 1115, 1150, 1190, 1220, 1246), (346, 340, 352, 364, 368, 374, 400)); t.cor(RX, (Y < topo + 9 + zig(X / 17, 9)) | (X < 1046 - zig(Y / 14, 8))); return t.img
corpo(m, R, [(1246, 402, 1246, 402, 0), (1240, 384, 1242, 424, 22 * K), (1220, 371, 1222, 420, 35 * K), (1190, 365, 1190, 406, 36 * K), (1150, 361, 1150, 403, 36 * K), (1115, 349, 1118, 413, 43 * K), (1080, 338, 1085, 427, 49 * K), (1050, 338, 1055, 430, 45 * K), (1030, 348, 1036, 414, 33 * K), (1019, 378, 1019, 378, 0)], (2.2, 3.8), (90, 91), pele, 1.8)
# ---- pernas
def braco(t): X, Y = R.X(t.z), R.Y(t.y); f = t.n[..., 0] * np.sign(t.x); t.cor(MR); t.cor(MRE, f < -.5); q = Y > 421 - zig(t.u * 5, 17); t.cor(RX, q); t.cor(RXE, q & (f < -.5)); t.cor(RX, lua_(X, Y, (1080, 370), 17) & (f > .3)); return t.img
def coxa(t): X, Y = R.X(t.z), R.Y(t.y); f = t.n[..., 0] * np.sign(t.x); t.cor(MR); t.cor(MRE, f < -.5); q = Y > 436 - zig(t.u * 5, 12); t.cor(RX, q); t.cor(RXE, q & (f < -.5)); t.cor(RX, lua_(X, Y, (1214, 397), 13) & (f > .3)); return t.img
def membro(os_, L, J, f): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, f, 2.)
membro(('braco', 'antebraco', 'mao'), [(34, 1078, 348, 20, 30), (43, 1079, 374, 26, 33), (47, 1082, 402, 24, 28), (48, 1081, 426, 19, 22), (47, 1072, 448, 17, 19), (46, 1060, 470, 17, 19), (46, 1054, 484, 18, 20)], (426, 468), braco)
membro(('coxa', 'canela', 'pe'), [(26, 1208, 374, 18, 30), (34, 1206, 396, 23, 32), (39, 1209, 418, 21, 25), (42, 1228, 434, 15, 18), (43, 1248, 446, 12.5, 14.5), (43, 1254, 464, 12, 13.5), (43, 1251, 482, 14, 16)], (424, 450), coxa)
def pata4(o, a, X0, X1, topo, w):
    patao(o, a, X0, X1, topo, w, roxo, roxo, (-1.5, -.5, .5, 1.5)); L = X0 - X1; h = 497 - topo
    for d in (-1.5, -.5, .5, 1.5): x = a + d * w * .48; X = X1 + L * (.10 + .04 * abs(d)); m.tubo(o, [(*p(x, X + 7, 497 - h * .60), w * .15 * K, h * .17 * K), (*p(x, X - 2, 497 - h * .58), w * .14 * K, h * .17 * K), (*p(x, X - 11, 497 - h * .34), w * .09 * K, h * .11 * K), (*p(x, X - 15, 497 - .6), 0, 0)], creme, 6, (0, 1, 0), True, tampa=False)
pata4('mao', 46, 1078, 1010, 461, 29); pata4('pe', 43, 1268, 1220, 469, 22)
# ---- pelo em pontas: costas, cotovelos, coxas
mc = lambda o, q, f=roxo, h=.5, v=1: mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, n=6, voltas=v)
for a, X, Y in ((0, 1052, 338), (0, 1078, 337), (0, 1104, 346), (0, 1132, 358)): mc('tronco', [(a, X - 14, Y + 8, 19), (a, X + 8, Y - 6, 15), (a, X + 38, Y - 5, 0)], h=.6)
for a, X, Y in ((24, 1050, 342), (28, 1080, 344), (26, 1112, 356)): mc('tronco', [(a, X - 12, Y + 6, 14), (a + 8, X + 8, Y - 3, 11), (a + 14, X + 34, Y + 3, 0)])
for a, X, Y in ((0, 1216, 374), (15, 1228, 382), (12, 1238, 398)): mc('quadril', [(a, X - 10, Y + 5, 13), (a + 2, X + 6, Y + 1, 10), (a + 4, X + 26, Y + 12, 0)])
for q in ([(50, 1096, 392, 13), (54, 1112, 402, 9), (55, 1130, 414, 0)], [(49, 1092, 414, 12), (52, 1106, 426, 8), (52, 1122, 440, 0)], [(47, 1082, 440, 9), (49, 1092, 452, 7), (49, 1102, 466, 0)]): mc('antebraco' if q[0][2] > 400 else 'braco', q)
for q in ([(40, 1226, 402, 12), (43, 1242, 410, 8), (44, 1258, 424, 0)], [(42, 1246, 432, 9), (43, 1260, 436, 6), (43, 1274, 446, 0)]): mc('coxa' if q[0][2] < 420 else 'canela', q)
# ---- presas da nuca e dos quadris
def pres(t): t.cor(CR); t.cor(CRE, t.n[..., 2] < -.35); return t.img
def presa(o, L): Q = SV(L, 2); Q[-1, 3] = 0; P = np.array([p(*q[:3]) for q in Q]); m.tubo(o, [(*q, w * K, w * .9 * K) for q, w in zip(P, Q[:, 3])], pres, 9, (0, 0, 1), True, 1.2, tampa=False)
presa('tronco', [(44, 1046, 350, 12), (58, 1042, 326, 12), (65, 1050, 298, 10), (58, 1072, 270, 7), (34, 1108, 244, 0)]); presa('quadril', [(24, 1194, 388, 8), (34, 1208, 378, 10), (47, 1236, 356, 9), (55, 1258, 322, 7.4), (50, 1268, 288, 5), (36, 1262, 254, 0)])
for d in ((-3, -7), (4, 5)): elip(m, 'quadril', p(26 + d[0] * .5, 1192 + d[0], 389 + d[1] * .6), (6.5 * K,) * 3, creme, True, 8)
for o, a, b in (('tronco', (48, 1044, 344), (56, 1042, 330)), ('quadril', (32, 1206, 380), (42, 1226, 365))): anel_(o, a, b, 13.6 if o == 'tronco' else 11.6, lambda t: (t.cor(CRE), t.cor(CR, (t.v * 4) % 1 < .5), t.img)[-1], 10, 5)
# ---- disco do eclipse
DN = uni(V(.70, 0, .71)); DT = V(DN[2], 0, -DN[0]); DC = V(*p(0, 1165, 254)); RD = 90
def dis(t):
    d = np.stack([t.x, t.y, t.z], -1) - DC; u, v = d @ DT / K, d[..., 1] / K; r = np.hypot(u, v); t.cor(PT); t.cor(CR, (r < 72) & (np.hypot(u + 17, v - 3) > 64)); q = np.zeros(r.shape, bool)
    for g in np.radians((0, 45, 90, 135, 180)): q |= (abs(u * np.sin(g) - v * np.cos(g)) < 1.1) & (u * np.cos(g) + v * np.sin(g) > 0)
    t.cor(CR, q); return t.img
pt = lambda g, r, h=0: DC + (DT * np.cos(g) + V(0, 1, 0) * np.sin(g)) * r * K + DN * h * K
VG = np.linspace(0, 2 * np.pi, 33) - 2.6; chapa(m, 'disco', [[pt(g, r, 1.8) for g in VG] for r in (1, 30, 58, 85)], 3.6 * K, dis, tuple(DN), False, 2.2); chapa(m, 'disco', [[pt(g, r, 4) for g in VG] for r in (83, 92)], 8 * K, creme, tuple(DN), False, .8)
for g in np.radians((0, 45, 90, 135, 180)): m.tubo('disco', [(*pt(g, r), 5.6 * K, 6.4 * K) for r in (80, 83, 93, 96)], lambda t: (t.cor(CR), t.cor(CRE, (t.v * 4) % 1 < .4), t.img)[-1], 7, tuple(DN), livre=True, tampa=True)
for h in (-4.5, 4.5): friso(m, 'disco', [pt(g, 9, h) for g in np.arange(12) * np.pi / 6], 2.4 * K, creme, False, 5, True)
def cabo(a, b, o='disco'): a, b = V(*a), V(*b); fio(m, o, [tuple(a * (1 - f) + b * f + V(0, 1e-4 * f * f, 0)) for f in np.linspace(0, 1, 4)], 1.9 * K, creme, False, 6); e = uni(b - a); m.tubo(o, [(*(b - e * h * K), r * K, r * K) for h, r in ((20, 2), (18, 3.6), (4, 3.6), (2, 2))], lambda t: (t.cor(CR), t.cor(CRE, (t.v * 6) % 1 < .35), t.img)[-1], 7, (0, 0, 1) if abs(e[2]) < .8 else (0, 1, 0), livre=True); aro(m, o, tuple(b + e * 3 * K), 5 * K, 5 * K, 1.5 * K, creme, 9, (1, 0, 0), False, (0, 1, 0))
cabo(pt(-2.2, 9, 5), p(8, 1100, 332)); cabo(pt(-1.6, 9, 5), p(26, 1140, 347)); cabo(pt(-1.1, 9, -5), p(12, 1204, 358)); cabo(pt(-1.9, 9, -5), p(-22, 1190, 358))
mc('tronco', [(8, 1086, 344, 6), (8, 1094, 337, 5), (8, 1104, 335, 0)], creme, .8)
# ---- rabo de duas fitas rasgadas
anel_('quadril', (0, 1234, 376), (0, 1246, 370), 9.5, lambda t: (t.cor(CR), t.cor(CRE, (t.v * 4) % 1 < .35), t.img)[-1], 10, 6, False)
def fit(t): t.cor(RX); t.cor(RXE, t.c < .30); return t.img
def fita_(o, L, s):
    Q = SV(L, 2); E = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(E, axis=0)); n = uni(V(.86, 0, .5 * s)); G = []
    for i, (e, t, w) in enumerate(zip(E, T, Q[:, 3])): l = uni(np.cross(t, n)); u = i == len(E) - 1; G.append([tuple(e + l * w * K * c + t * (abs(c) ** 1.6 * 30 * K if u else 0)) for c in (-1, -.5, 0, .5, 1)])
    chapa(m, o, G, 2.6 * K, fit, tuple(n), False, 1.6); forro(m, o, np.array(G), tuple(n), 3.6 * K, fit, False)
fita_('cauda1', [(0, 1242, 370, 4), (6, 1262, 356, 6), (12, 1284, 328, 11), (16, 1306, 308, 15), (18, 1330, 306, 17)], 1); fita_('cauda2', [(0, 1242, 374, 4), (-6, 1268, 374, 7), (-12, 1296, 358, 11), (-16, 1318, 356, 15), (-18, 1338, 366, 17)], 1)
# ---- juba
def juba(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, t.n[..., 1] < -.5); t.cor(CR, (t.n[..., 2] > .1) & (Y > 390) & (a < 20)); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((322, 1036, 0, 0), (328, 1034, 22, 17), (344, 1031, 37, 26), (364, 1029, 45, 30), (386, 1028, 42, 28), (406, 1025, 29, 21), (424, 1020, 0, 0))], juba, 14, livre=True, dens=1.2, tampa=False)
for q in ([(0, 996, 348, 11), (0, 1004, 328, 10), (0, 1026, 298, 0)], [(0, 1014, 336, 14), (0, 1030, 316, 12), (0, 1058, 300, 0)], [(13, 1000, 346, 10), (19, 1012, 324, 10), (24, 1034, 296, 0)], [(26, 1018, 338, 13), (38, 1030, 320, 11), (50, 1050, 306, 0)], [(36, 1014, 352, 13), (50, 1026, 342, 11), (68, 1044, 336, 0)], [(38, 1012, 370, 13), (54, 1022, 368, 11), (70, 1038, 376, 0)], [(34, 1008, 386, 13), (48, 1016, 394, 11), (60, 1030, 412, 0)], [(24, 1004, 398, 12), (32, 1010, 414, 10), (36, 1020, 438, 0)], [(26, 994, 380, 8), (38, 1000, 386, 7), (50, 1010, 398, 0)]): mc('cabeca', q, v=2)
for q in ([(0, 994, 398, 13), (0, 1000, 420, 12), (0, 1012, 450, 0)], [(12, 996, 394, 11), (19, 1002, 410, 9), (22, 1012, 432, 0)], [(24, 996, 388, 8), (33, 1002, 400, 7), (38, 1010, 418, 0)]): mc('cabeca', q, creme, v=2)
# ---- cabeca com mandibula
LB = y_(381); Kr = rv.Cranio([rv.massa((0, y_(364), z_(1000)), (28 * K, 22 * K, 22 * K, 26 * K, 27 * K)), rv.massa((0, y_(375), z_(972)), (11.5 * K, 9.5 * K, 12.5 * K, 21 * K, 28 * K), 2.3)], y_(375), LB, z_(975), ceu=3.4 * K, solda=6); OV, KO = [], 52 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MR); t.cor(MRE, t.n[..., 1] < -.5); f = t.n[..., 1] > -.3
    t.cor(RX, f & (a < 4.6 + .10 * (X - 955)) & (X < 980) & (Y < 374)); t.cor(RX, f & (X > 976) & (abs(a * 1.0 - (X - 976) * .62) < 2.6) & (X < 1000)); t.cor(RX, f & (X > 990) & (a < 5)); t.cor(CR, risco(a, Y, [(8, 357, 1.4), (13, 352.5, 2.8), (19, 349.5, 1)]) & (X < 996)); t.cor(RX, (X > 1004) & (a > 14))
    olho_solto(t, OV, KO, '58b8e4', '16101e'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 969)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1025, 1020, 1010, 1000, 991, 984, 979, 975, 970, 965, 961, 957)], 3.6); m.pecas[-1]['P'][0] = p(0, 1027, 364); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 986, 382))
def queixo(t): t.cor(MR); t.cor(MRE, t.n[..., 1] < -.35); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 5 * K) & (R.X(t.z) < 974)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (977, 973, 969, 965, 961)], 2.4, fundo=3.4 * K); br = dupla('fff6ec', 'd8c4b4')
for o, a, X, Y0, Y1 in (('cabeca', 6.4, 958, 379.5, 387), ('cabeca', 8, 964, 380, 384.5), ('cabeca', 9, 970, 380, 384.5), ('queixo', 5.4, 959, 383, 376), ('queixo', 7.6, 967, 383, 378)): m.tubo(o, [(*p(a, X, Y0), 1.6 * K, 1.6 * K), (*p(a, X - .4, Y1), 0, 0)], br, 6, par=True, tampa=False)
elip(m, 'cabeca', p(0, 953, 370), (5 * K, 4 * K, 4.4 * K), lambda t: t.cor(TINTA).img, False, 10)
def ore(t): t.cor(MR); t.cor(CR, (abs(t.c - .5) < .27 * (1 - t.r)) & (t.r > .08)); t.cor(CRE, (abs(t.c - .42) < .07 * (1 - t.r)) & (t.r > .2)); return t.img
G = lamina(m, 'cabeca', [(*p(*q[:3]), q[3] * K) for q in SV([(20, 1004, 350, 9), (25, 1007, 336, 10), (31, 1013, 320, 6.5), (37, 1022, 303, .3)], 2)], 4 * K, ore, (.45, 0, 1), -2.4 * K, True, 2.); forro(m, 'cabeca', np.array(G), (.45, 0, 1), 6 * K, roxo)
# ---- movimento
anima_quadrupede(m, 24, bote='mordida', nuca=.5, queda='barriga', rabo=6, deitado={**par('braco', -58, 0, 16), **par('antebraco', -4), **par('mao', 56), **par('coxa', 58, 0, 18), **par('canela', 8), **par('pe', -56), 'cabeca': (2, 10, 5)}, tempos=dict(espera=2.6, andar=.85))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 13.5 * K, y_(361), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .3, 1))
MED = rv.medidas('eclipsarro', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(10 * K, 4), fim=round(z_(974), 4), k=.08, teto=round(LB + 3.4 * K, 4), pintada=0), iris=[[164, 226, 250], [88, 184, 228], [34, 104, 160]], longe=5.4); MED['olho'] = plano(OV, 22)
CARAS = rv.caras(dict(abre=1.05, bravo=1.25, pupila=.5, boca=.55, sorriso=0), feliz=dict(boca=.35, bravo=.3), animado=dict(abre=1.3, boca=.8, bravo=.4), bravo=dict(abre=1.15, boca=1., bravo=1.45), assustado=dict(abre=1.6, boca=.5), piscadinha=dict(boca=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
