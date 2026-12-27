"""286 Dirubastiao, adulto: fera de juba, meio lobo e meio leao, com balista armada no lombo (arco de lado a lado, flecha de cristal roxo, roldana), escudos nos ombros, peitoral em V, manto com barra dourada, caneleiras presas por no e rabo de corda com estandarte.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=835). A arte mostra os dentes: tem mandibula."""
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
_VM, _OU, _PR, _CR, _RX = ('80293a', '56192a'), ('f4aa3e', 'b8761f'), ('463c48', '2e2632'), ('f6d6be', 'cfa38c'), ('b45cf6', '7a30cc')
verm, ouro, pelo, creme, roxo = (dupla(*c) for c in (_VM, _OU, _PR, _CR, _RX)); VM, VME, OU, OUE, PR, PRE, CR, CRE, RX, RXE, RXL, TINTA, BOCA, GOELA, LING, CORDA = map(c1, (*_VM, *_OU, *_PR, *_CR, *_RX, 'dca6ff', '1a1018', '8c2c3a', '3c0e1a', 'e88490', '6a1f30'))
corda = dupla('7a2436', '4c1424')
R = Regua(.0058, 1130, 448); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Dirubastiao', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1205, 270), p(0, 1125, 265), p(0, 1040, 250), p(54, 1080, 268), p(54, 1066, 344), p(51, 1050, 416), p(44, 1214, 282), p(49, 1228, 344), p(48, 1223, 416))
m.osso('balista', 'tronco', p(0, 1130, 205)); m.osso('cauda1', 'quadril', p(0, 1238, 262)); m.osso('cauda2', 'cauda1', p(0, 1283, 212)); m.osso('flamula', 'cauda2', p(0, 1308, 222))
# ---- corpo e pernas
def pele(t): t.cor(PR); t.cor(PRE, t.n[..., 1] < -.4); return t.img
corpo(m, R, [(1243, 288, 1243, 288, 0), (1236, 256, 1238, 325, 34 * K), (1215, 240, 1218, 345, 50 * K), (1180, 229, 1182, 338, 55 * K), (1140, 223, 1142, 340, 58 * K), (1100, 221, 1102, 345, 60 * K), (1066, 223, 1070, 345, 56 * K), (1040, 232, 1044, 330, 44 * K), (1026, 272, 1026, 272, 0)], (2.2, 3.6), (90, 91), pele, 1.2)
def per(t): t.cor(PR); t.cor(PRE, (t.n[..., 1] < -.5) | (t.n[..., 0] * np.sign(t.x) < -.55)); return t.img
def membro(os_, L, J): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, per, 1.3)
membro(('braco', 'antebraco', 'mao'), [(46, 1082, 250, 22, 34), (54, 1080, 282, 28, 36), (56, 1074, 312, 27, 32), (54, 1066, 342, 23, 27), (52, 1060, 370, 20, 23), (51, 1052, 398, 19, 22), (51, 1046, 420, 20, 23), (51, 1044, 436, 20, 23)], (342, 414))
membro(('coxa', 'canela', 'pe'), [(36, 1212, 264, 22, 34), (46, 1216, 290, 29, 38), (50, 1222, 318, 28, 33), (49, 1228, 345, 23, 25), (48, 1227, 372, 20, 23), (48, 1224, 398, 19, 22), (48, 1221, 420, 19, 22), (48, 1219, 436, 20, 23)], (344, 414))
patao('mao', 51, 1080, 1002, 413, 33, pelo, creme); patao('pe', 48, 1254, 1174, 415, 31, pelo, creme)
# ---- caneleiras: cano vermelho com voluta, dois aros, varas atras e nos de corda
def cano(xc):
    def f(t):
        g = (R.X(t.z) - xc) ; a = abs(t.x) / K - 50; Y = R.Y(t.y); u = np.where(abs(t.n[..., 2]) > .7, a, -g * .9); t.cor(VM); t.cor(VME, t.n[..., 2] < -.3)
        t.cor(OU, (t.n[..., 2] > -.45) & (risco(u, Y, [(-13, 396, 3.6), (-4, 390, 4.2), (5, 381, 3.6), (6, 373, 3), (0, 368, 2.6), (-6, 372, 1.4)]) | risco(u, Y, [(-2, 391, 3), (8, 393, 3), (15, 385, .8)]) | risco(u, Y, [(-16, 377, .6), (-10, 384, 2.6), (-7, 391, 2.6)]))); return t.img
    return f
for o, a, T, B in (('antebraco', 52, 1062, 1050), ('canela', 48.5, 1228, 1223)):
    X = lambda Y: T + (B - T) * (Y - 352) / 54; m.tubo(o, [(*p(a, X(Y), Y), r * K, (r + 2.6) * K) for Y, r in ((350, 25.5), (366, 24.6), (386, 23.4), (406, 23))], cano(X(378)), 12, (0, 0, 1), True, 2.2, tampa=False)
    for Y, r, h in ((351, 29, 6), (405, 26.5, 5)): m.tubo(o, [(*p(a, X(Y), Y + d * h), (r + e) * K, (r + e + 2.6) * K) for d, e in ((-1, -5), (-.8, 0), (.8, 0), (1, -5))], ouro, 12, (0, 0, 1), True, tang=[(0, -1, 0)] * 4)
    for s in (-1, 1): m.tubo(o, [(*p(a + s * 19, X(Y) + 21, Y), r * K, r * K) for Y, r in ((330, 4.6), (334, 5.4), (338, 4), (402, 4), (412, 4.6))], ouro, 7, (0, 0, 1), True)
    for s in (-1, 1):
        for Y in (354, 408): elip(m, o, p(a + s * 21, X(Y) + 23, Y), (6.4 * K, 6 * K, 6.4 * K), corda, True, 7)
    m.tubo(o, [(*p(a, X(Y) - r_, Y), u * K, v * K) for Y, r_, u, v in ((331, 24, 8, 3), (336, 25, 8, 3.4), (339, 26, 4.4, 3), (356, 31, 3.4, 3), (362, 31, .4, .4))], ouro, 6, (0, 0, 1), True)
# ---- escudos dos ombros
def esc(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(VM); t.cor(VME, (t.r > .62) & (t.c > .5) & (t.r + t.c > 1.35)); t.cor(OU, t.beira < 6.2 * K); t.cor(OUE, (t.beira < 6.2 * K) & (t.r > .9))
    t.cor(OU, risco(X, Y, [(1046, 295, .8), (1056, 283, 3), (1070, 274, 4), (1086, 270, 5), (1100, 268, 5), (1111, 259, 4), (1112, 250, 2.6), (1106, 245, .6)]) | risco(X, Y, [(1076, 272, 3), (1084, 280, 3.6), (1080, 286, .6)]) | risco(X, Y, [(1098, 270, 3), (1106, 276, 3.4), (1116, 272, .6)])); return t.img
G = chapa(m, 'braco', [[p(*q) for q in L] for L in ([(50, 1042, 262), (61, 1064, 244), (63, 1090, 228), (68, 1116, 246), (62, 1141, 262)], [(62, 1032, 281), (78, 1060, 264), (82, 1089, 252), (82, 1116, 262), (70, 1140, 272)], [(68, 1029, 297), (86, 1058, 285), (92, 1087, 280), (88, 1113, 284), (74, 1132, 288)], [(66, 1040, 324), (88, 1062, 309), (94, 1086, 303), (89, 1106, 305), (75, 1122, 314)])], 4 * K, esc, (1, .2, .3), True, 2.4); forro(m, 'braco', np.array(G), (1, .2, .3), 5 * K, lambda t: t.cor(VME).img)
# ---- peitoral em V
def pei(t):
    a, Y = abs(t.x) / K, R.Y(t.y); s = Y + 1.05 * a; t.cor(VM); t.cor(VME, (s > 328) & (s < 336)); t.cor(OU, (s > 302) & (s < 314) | (s > 336) & (s < 346) & (a < 50)); t.cor(OU, (t.r > .93) | (t.c < .035) | (t.c > .965)); return t.img
CA = (-62, -48, -32, -16, 0, 16, 32, 48, 62)
G = chapa(m, 'tronco', [[p(a, 1012 + .0125 * a * a - 5 * np.sin(np.pi * r) + 6 * r, (292 - .62 * abs(a)) * (1 - r) + (366 - 1.02 * abs(a)) * r) for a in CA] for r in (0, .33, .67, 1)], 4 * K, pei, (0, 0, 1), False, 2.); forro(m, 'tronco', np.array(G), (0, 0, 1), 6 * K, lambda t: t.cor(VME).img, False)
lamina(m, 'tronco', [(*p(20, 1040, 318), 22 * K), (*p(22, 1044, 345), 16 * K), (*p(26, 1046, 372), .4 * K)], 3 * K, lambda t: t.cor(VME).img, (.4, 0, 1), .004, True, 1.)
# ---- manto do quadril, com barra dourada
MB = [(1132, 352), (1160, 338), (1186, 325), (1194, 292), (1210, 268), (1232, 280), (1254, 302)]; MT = [(1136, 238), (1156, 238), (1176, 239), (1192, 241), (1208, 244), (1222, 249), (1236, 258)]
def man(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(VM); t.cor(VME, abs(X - 1150 - .10 * (Y - 240)) < 1); t.cor(OU, risco(X, Y, [(*q, 8) for q in MB])); return t.img
G = chapa(m, 'quadril', [[p((44 * (1 - r) + (72 if X1 > 1180 else 60) * r) + (12 if X1 > 1180 else 14) * np.sin(np.pi * r), X0 * (1 - r) + X1 * r, Y0 * (1 - r) + Y1 * r) for (X0, Y0), (X1, Y1) in zip(MT, MB)] for r in (0, .33, .67, 1)], 3 * K, man, (1, .2, 0), True, 2.); forro(m, 'quadril', np.array(G), (1, .2, 0), 4 * K, lambda t: t.cor(VME).img)
# ---- sela: manta, tiras e trilhos dourados
def arco(X, Y0, fY, w, f): return [(w * np.sin(g), X, Y0 + fY * (1 - np.cos(g))) for g in np.linspace(-f, f, 9)]
def tira(o, X, Y0, w, h, cor, f=1.25, prof=30, x2=0): chapa(m, o, [[p(a, q + x2 * abs(a) / 50, Y) for a, _, Y in arco(X, Y0, prof, w, f)] for q in (X - h, X + h)], 3.4 * K, cor, (0, 1, 0), False, 1.)
def manta(t): t.cor(VM); t.cor(VME, abs(t.r - .5) < .06); t.cor(OU, t.r > .84); return t.img
chapa(m, 'quadril', [[p(a, X, Y) for a, _, Y in arco(X, Y0, 32, w, 1.25)] for X, Y0, w in ((1184, 222, 56), (1198, 222, 57), (1214, 230, 54), (1230, 242, 46))], 5 * K, manta, (0, 1, 0), False, 1.3)
for X, Y0 in ((1112, 214), (1142, 215), (1170, 217)): tira('tronco', X, Y0, 64, 5.5, lambda t: (t.cor(OU), t.cor(VM, (abs(abs(t.c - .5) - .40) < .05) & (abs(t.r - .5) < .28)), t.img)[-1], 1.35, 34)
for Q in ([(56, 1100, 232), (60, 1130, 234), (59, 1165, 236)],): friso(m, 'tronco', [p(*q) for q in Q], 3.6 * K, ouro, True, 5)
friso(m, 'quadril', [p(*q) for q in ((59, 1166, 236), (59, 1190, 240), (54, 1214, 248), (42, 1234, 262))], 3.6 * K, ouro, True, 5)
# ---- balista
m.tubo('balista', [(*p(0, 1140, Y), a * K, b * K) for Y, a, b in ((228, 26, 30), (222, 26, 30), (216, 18, 22), (186, 15, 20))], verm, 8, (0, 0, 1))
Yh = lambda X: 156 + (X - 1090) * .12      # a mira sobe um pouco para a frente
m.tubo('balista', [(*p(0, X, Yh(X) + 17), a * K, b * K) for X, a, b in ((1048, 11, 7), (1054, 13, 9), (1190, 15, 10), (1198, 12, 8))], verm, 8, (0, 1, 0), livre=True)
for X0, X1 in ((1092, 1108), (1150, 1128)):
    m.tubo('balista', [(*p(a, X, Y), r * K, r * .8 * K) for a, X, Y, r in ((24, X0, 172, 6), (24, X0, 176, 8), (27, (X0 * 2 + X1) / 3, 194, 6), (33, X1, 226, 6.4))], ouro, 8, (1, 0, 0), True); elip(m, 'balista', p(31, X0, 178), (3 * K, 4 * K, 4 * K), corda, True, 7)
AX = V(*p(0, 1000, Yh(1000))) - V(*p(0, 1100, Yh(1100))); AX = uni(AX)
def flecha(t): t.cor(RX); t.cor(RXL, (t.n[..., 1] > .25)); t.cor(RXE, t.n[..., 1] < -.35); return t.img
def ponta(t): t.cor(RX); t.cor(RXL, (t.n[..., 1] > 0) & (t.x > 0)); t.cor(RXE, (t.n[..., 1] < 0) & (t.x > 0) | (t.n[..., 1] < 0) & (R.X(t.z) > 1022)); return t.img
m.tubo('balista', [(*p(0, X, Yh(X)), r * K, r * K) for X, r in ((1030, 6), (1100, 6), (1160, 6), (1172, 0))], flecha, 8, (0, 1, 0), livre=True); m.tubo('balista', [(*p(0, X, Yh(X)), a * K, b * K) for X, a, b in ((974, 0, 0), (1004, 9, 9.5), (1033, 18, 19), (1040, 6, 6))], ponta, 4, (0, 1, 0), livre=True, tang=[tuple(-AX)] * 4, dens=1.6)
for u_ in ((1, 0), (0, 1), (0, -1)): lamina(m, 'balista', [(*p(u_[0] * r, X, Yh(X) + u_[1] * r), w * K) for X, r, w in ((1012, 9, 4), (1034, 17, 6), (1052, 23, .3))], 3 * K, lambda t: (t.cor(RX), t.cor(RXE, t.c > .5), t.img)[-1], (u_[0], -u_[1] + .001, 0), 2 * K, u_[0] == 1, 1.2)
for X in (1076, 1122): m.tubo('balista', [(*p(0, X + d, Yh(X)), r * K, r * K) for d, r in ((-5, 7), (-4, 10), (4, 10), (5, 7))], ouro, 8, (0, 1, 0), livre=True); m.tubo('balista', [(*p(0, X, Yh(X) + d), 6 * K, 4 * K) for d in (7, 13)], ouro, 6, (0, 0, 1), livre=True)
BW = SV([(12, 1066, 172, 8), (36, 1070, 176, 8), (58, 1080, 173, 7.6), (75, 1096, 158, 7), (82, 1112, 134, 6)], 2); fio(m, 'balista', [p(*q[:3]) for q in BW], [q[3] * K for q in BW], ouro, True, 8)
for i, r in ((2, 9.6), (5, 9), (7, 8.2)): anel_('balista', BW[i][:3], BW[i + 1][:3], r, corda, 9, 5)
for d in ((-3.5, 0, -4), (4, 3, -3)): elip(m, 'balista', p(82 + d[0], 1114 + d[1], 128 + d[2]), (6 * K,) * 3, ouro, True, 8)
friso(m, 'balista', [p(82, 1114, 130), p(41, 1140, 145), p(3, 1166, Yh(1166))], 1.3 * K, lambda t: t.cor(RXE).img, True, 4)
def roda(t): d = np.hypot(R.X(t.z) - 1176, R.Y(t.y) - 172) ; t.cor(OU); t.cor(VM, (d < 16) & (d > 11.5) | (d < 5)); t.cor(OUE, (d > 19) & (t.n[..., 1] < -.3)); return t.img
m.tubo('balista', [(*p(a, 1176, 172), r * K, r * K) for a, r in ((12, 17), (13, 21), (24, 21), (25.2, 18.5), (25.8, 9), (27, 8), (27.4, 0))], roda, 16, (0, 0, 1), True, 2.2, tang=[(1, 0, 0)] * 7)
# ---- rabo de corda e estandarte
tranca('cauda1', SV([(0, 1236, 262), (0, 1254, 264), (0, 1268, 252), (0, 1275, 232), (0, 1283, 214)], 3), 9.5, (ouro, ouro), 9); tranca('cauda2', SV([(0, 1282, 215), (0, 1292, 204), (0, 1303, 204), (0, 1309, 213)], 3), 8.6, (ouro, ouro), 5)
anel_('cauda1', (0, 1240, 262), (0, 1254, 263), 11.5, corda, 10, 6, False); anel_('cauda2', (0, 1309, 213), (0, 1310, 224), 9.4, corda, 10, 5, False); aro(m, 'flamula', p(0, 1310, 229), 7.5 * K, 7.5 * K, 1.8 * K, ouro, 10, (1, 0, 0), False, (0, 1, 0))
FN = uni(V(.74, 0, .67)); FT = V(FN[2], 0, -FN[0]); F0 = V(*p(0, 1310, 0)); f_ = lambda u, Y: tuple(V(F0[0], float(R.p(0, 0, Y)[1]), F0[2]) + FT * u * K)
def est(t):
    u = ((np.stack([t.x, t.y * 0, t.z], -1) - V(F0[0], 0, F0[2])) @ FT) / K; Y = R.Y(t.y); a = abs(u); fim = 350 - 1.75 * a; t.cor(VM); t.cor(CR, (a > 15.4) | (Y > fim - 7)); t.cor(CR, (Y > 305) & (Y < 311) | (Y > 299) & (Y < 306) & ((a < 2.8) | (a > 7) & (a < 12))); t.cor(CR, (Y > 318) & (Y < 329 - 1.3 * a) & (a < 8))
    t.cor(CR, poli(u, Y, [(8, 251), (4, 256), (-1, 256), (-5, 262), (-10, 266), (-7, 268), (-11, 275), (-7, 275), (-9, 284), (-4, 281), (-2, 290), (1, 283), (4, 288), (5, 278), (3, 272), (9, 274), (6, 269), (11, 267), (10, 262), (6, 259)])); return t.img
G = [[f_(u, min(Y, 352 - 1.75 * abs(u))) for u in (-20, -10, 0, 10, 20)] for Y in (242, 268, 296, 318, 400)]; chapa(m, 'flamula', G, 2.4 * K, est, tuple(FN), False, 3.); forro(m, 'flamula', np.array(G), tuple(FN), 3.4 * K, est, False)
fio(m, 'flamula', [f_(u, 240) for u in (-26, -13, 0.01, 13, 26)], [q * K for q in (3.2, 2.8, 2.8, 2.8, 3.2)], ouro, False, 7)
for u in (-23, 23): m.tubo('flamula', [(*f_(u, Y), r * K, r * K) for Y, r in ((242, 1), (256, 1.2), (258, 3.4), (264, 3), (278, 4.4))], corda, 6, (0, 0, 1), livre=True)
# ---- juba
mc = lambda o, q, f=verm, h=.5, v=2: mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, n=6, voltas=v)
def juba(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VM); t.cor(PR, X > 1034); t.cor(CR, (t.n[..., 2] > .1) & (Y > 232) & (a < 27 - .28 * (Y - 232))); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((188, 1024, 0, 0), (192, 1024, 20, 16), (204, 1024, 36, 27), (222, 1025, 46, 33), (244, 1026, 48, 33), (266, 1026, 40, 28), (286, 1023, 24, 20), (300, 1018, 0, 0))], juba, 14, livre=True, dens=1.4, tampa=False)
for q in ([(0, 992, 200, 12), (0, 1006, 186, 11), (0, 1034, 176, 0)], [(0, 1014, 194, 14), (0, 1036, 188, 12), (0, 1066, 190, 0)], [(17, 1000, 198, 12), (24, 1018, 184, 11), (32, 1046, 178, 0)], [(30, 1010, 204, 13), (42, 1030, 196, 12), (56, 1060, 194, 0)], [(38, 1012, 216, 13), (54, 1030, 214, 12), (69, 1056, 220, 0)], [(38, 1010, 230, 13), (52, 1024, 238, 12), (62, 1044, 254, 0)], [(32, 1002, 240, 12), (40, 1012, 256, 11), (44, 1026, 280, 0)], [(20, 992, 238, 9), (25, 997, 254, 8), (25, 1004, 274, 0)]): mc('cabeca', q)
for q in ([(0, 990, 244, 14), (0, 992, 268, 13), (0, 1000, 302, 0)], [(12, 992, 244, 12), (15, 997, 264, 10), (14, 1006, 290, 0)]): mc('cabeca', q, creme)
for q in ([(42, 1040, 226, 16), (56, 1056, 238, 13), (64, 1070, 262, 0)], [(36, 1036, 250, 16), (46, 1040, 272, 13), (48, 1046, 300, 0)], [(24, 1050, 214, 16), (36, 1068, 212, 12), (46, 1090, 222, 0)]): mc('tronco', q, pelo)
def lam(q, f=ouro, o='cabeca', olha=(.5, .5, .7), e=4): lamina(m, o, [(*p(*x[:3]), max(x[3], .3) * K) for x in SV(q, 2)], e * K, f, olha, 2 * K, True, 1.6)
lam([(5, 977, 207, 3.4), (15, 984, 200, 6), (30, 999, 194, 6.4), (50, 1024, 182, 0)]); lam([(27, 992, 211, 4.4), (41, 1006, 211, 6.6), (64, 1034, 206, 0)], olha=(.6, .2, .8)); lam([(33, 1000, 226, 4), (46, 1010, 236, 6), (53, 1024, 258, 0)], olha=(.7, .1, .7)); lam([(8, 984, 198, 4), (12, 996, 186, 5), (18, 1014, 172, 0)], olha=(.2, .5, .8))
lamina(m, 'cabeca', [(*p(0, 976, 209), 2 * K), (*p(0, 980, 201), 6 * K), (*p(0, 990, 192), 6 * K), (*p(0, 1002, 178), .3 * K)], 4 * K, ouro, (0, .5, 1), 2 * K, False, 1.6)
# ---- cabeca com mandibula
LB = y_(231.5); Kr = rv.Cranio([rv.massa((0, y_(218), z_(1006)), (32 * K, 26 * K, 24 * K, 27 * K, 28 * K)), rv.massa((0, y_(224), z_(977)), (15.5 * K, 11.5 * K, 15 * K, 19 * K, 27 * K), 2.4)], y_(224), LB, z_(977), ceu=4 * K, solda=6); OV, KO = [], 56 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VM); q = (Y > 209 + .16 * np.maximum(a - 9, 0) + .10 * (X - 960)) & (X < 1004) | (Y > 222) & (X < 1010); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.55)); olho_solto(t, OV, KO, 'b06ce0', '1a1018')
    d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 972)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1031, 1026, 1016, 1005, 995, 988, 982, 977, 973, 969, 966)], 3.4); m.pecas[-1]['P'][0] = p(0, 1033, 218); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 988, 232))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.35); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 7 * K) & (R.X(t.z) < 977)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (979, 976, 973, 970, 967)], 2.4, fundo=4 * K)
for o, a, X, Y0, Y1 in (('cabeca', 9, 966, 229.5, 237), ('cabeca', 11, 973, 230, 235), ('queixo', 7, 966, 234, 226), ('queixo', 10, 971, 234, 228)): m.tubo(o, [(*p(a, X, Y0), 1.8 * K, 1.8 * K), (*p(a, X - .4, Y1), 0, 0)], dupla('fff6ec', 'd8c4b4'), 6, par=True, tampa=False)
elip(m, 'cabeca', p(0, 960, 217), (7 * K, 5 * K, 5 * K), lambda t: t.cor(TINTA).img, False, 10)
# ---- movimento: firma as patas, mira e dispara; o tranco empurra o corpo para tras
def dispara(Z, pn, P):
    mira = {**P((.05, 0, .12, 0), None, (.05, 0, -.08, 0)), 'pos': (0, 0, -.05 * pn.L), 'baixa': .26, 'quadril': (5, 0, 0), 'tronco': (3, 0, 0), 'cabeca': (8, 0, 0), 'balista': (4, 0, 0)}; solta = {**mira, 'pos': (0, 0, -.26 * pn.L), 'baixa': .20, 'quadril': (-6, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (-22, 0, 0), 'balista': (-13, 0, 0)}
    return cena((0, Z), (.24, mira), (.42, {**mira, 'baixa': .29, 'balista': (6, 0, 0)}), (.48, solta, 'bate'), (.56, {**solta, 'balista': (4, 0, 0)}), (.66, {**solta, 'balista': (-2, 0, 0), 'cabeca': (-16, 0, 0)}), (1, Z))
anima_quadrupede(m, 16, nuca=.5, queda='barriga', deitado={**par('braco', -62, 0, 16), **par('antebraco', -4), **par('mao', 60), **par('coxa', 56, 0, 18), **par('canela', 6), **par('pe', -56), 'cabeca': (4, 10, 5)}, marcha='passo', mexe={'flamula': (6, 0, 0)}, cenas=dict(ataque=dispara), tempos=dict(espera=2.8, andar=1.1, ataque=1.5))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 16 * K, y_(209), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .3, 1))
MED = rv.medidas('dirubastiao', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(13 * K, 4), fim=round(z_(976), 4), k=.08, teto=round(LB + 4 * K, 4), pintada=0), iris=[[214, 160, 246], [168, 96, 220], [104, 44, 160]], longe=5.4); MED['olho'] = plano(OV, 20)
CARAS = rv.caras(dict(abre=1.05, bravo=1.2, pupila=.6, boca=.6, sorriso=0), feliz=dict(boca=.35, bravo=.3), animado=dict(abre=1.3, boca=.8, bravo=.4), bravo=dict(boca=1., bravo=1.5), assustado=dict(abre=1.6, boca=.5), piscadinha=dict(boca=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
