"""250 Caligibis, jovem (linha Ibiscrito): ibis enfaixado em tiras creme, vermelhas e marinho, bico longo e curvo, topete em labareda, asas de vareta dourada com penas de pano escritas, saia de penas, pernas com punho dourado e um pergaminho pendurado numa corda torcida. A arte mostra o grito: a parte de baixo do bico abre.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=800)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from corpos import dois
from canino_vivo import perna, olho_solto, plano, mecha, sem_espelho
from voo import poli, molde
import rosto_vivo as rv
_VM, _CR, _AZ, _OU = ('ea2348', '9c1230'), ('fdf0d0', 'd9b286'), ('30326a', '1a1a40'), ('f4b43c', 'b87420')
verm, creme, azul, ouro = (dupla(*c) for c in (_VM, _CR, _AZ, _OU)); VM, VME, CR, CRE, AZ, AZE, OU, OUE, TINTA, BOCA = map(c1, (*_VM, *_CR, *_AZ, *_OU, '12122a', 'c02a44'))
R = Regua(.0037, 1050, 485); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Caligibis', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
bipede(m, p(0, 1044, 296), p(0, 1036, 274), p(0, 1031, 184), p(30, 1040, 197), p(82, 1062, 195), p(150, 1106, 228), p(14, 1048, 306), p(22, 1058, 378), p(28, 1058, 448)); m.osso('cauda1', 'quadril', p(24, 1046, 276)); m.osso('cauda2', 'cauda1', p(55, 1094, 340))
def marca(t, u, v, cx, cy, s): # tracinhos de escrita: duas barras quebradas
    for dx, dy, w in ((-8, 3, 7), (2, -1, 6), (10, -5, 5)): t.cor(AZ, (abs(u - cx - dx * s - .5 * (v - cy - dy * s)) < w * s * .55) & (abs(v - cy - dy * s) < 1.9 * s))
# ---- tronco enfaixado, sem espelho
def faixas(t):
    x, Y, X = t.x / K, R.Y(t.y), R.X(t.z); s = np.clip((1034 - X) / 9, -1, 1); u = x * s; t.cor(AZ); t.cor(VM, (np.sin((Y + .8 * u) / 5.2) > .1)); t.cor(VME, (np.sin((Y + .8 * u) / 5.2) > .1) & (Y > 262))
    for c, k, w in ((206, .55, 6.5), (232, -.72, 7.5), (262, .62, 6), (285, -.45, 7)): d = Y - c - k * u; t.cor(CR, abs(d) < w); t.cor(CRE, (d > w * .45) & (d < w)); t.cor(TINTA, abs(abs(d) - w) < .7)
    return t.img
sem_espelho(m, 'tronco', 'quadril', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((182, 1031, 11, 12), (192, 1031, 17, 16), (206, 1030, 22, 19), (224, 1029, 23.5, 20), (243, 1031, 21, 18.5), (260, 1034, 18.5, 17), (276, 1039, 18, 17), (292, 1043, 20, 20), (304, 1046, 14, 15), (308, 1047, 0, 0))], faixas, 2.2, n=16)
# ---- saia de penas
def pena(o, L, lado, cor, esp=2.2, arco=2.5, par=False, dens=2.):
    Q = SV(L); P = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); E = uni(np.cross(T, V(*lado))); N = np.cross(E, T); return chapa(m, o, [[P[k] + E[k] * max(Q[k, 3], .4) * K * h - N[k] * (1 - h * h) * arco * K for h in (-1, 0, 1)] for k in range(len(Q))], esp * K, cor, lado, par, dens)
def duas_(c, s): return lambda t: (t.cor(c), t.cor(s, (t.c > .55) & (t.r > .1)), t.img)[-1]
PV, PC, PA = duas_(VM, VME), duas_(CR, CRE), duas_(AZ, AZE)
for g, yt, w, cor, d in ((0, 342, 9, PC, 0), (24, 326, 9, PV, 1), (47, 348, 9.5, PV, 0), (72, 328, 9, PC, 1), (96, 352, 10, PV, 0), (122, 340, 9.5, PA, 1), (148, 366, 10, PV, 0), (180, 372, 11, PA, 0)):
    s, c = np.sin(np.radians(g)), np.cos(np.radians(g)); q = lambda r, Y, w: (r * s, 1043 - r * c + (Y - 284) * .10, Y, w); lado = (s, .3, c); pena('quadril', [q(15 + d, 282, 5), q(23 + d, 300, w), q(29 + d, (300 + yt) / 2 + 4, w * .9), q(35 + d, yt, .5)], lado, cor, 1.8, 2., 0 < g < 180)
# cinta e argola
cinto(m, 'quadril', [p(20.5 * np.sin(g), 1041 - 20 * np.cos(g), 283 - 6 * np.sin(g)) for g in np.linspace(0, 2 * np.pi, 19)], 4.4 * K, creme, 8, False)
aro(m, 'quadril', p(24, 1040, 276), 6.6 * K, 6.6 * K, 2.8 * K, ouro, 12, (1, 0, .5), False, (0, 1, 0))
# ---- corda torcida e pergaminho
CO = SV([(25, 1046, 276), (37, 1064, 288), (46, 1081, 310), (54, 1093, 338), (65, 1106, 362), (79, 1121, 376), (96, 1137, 381)], 3); CP = np.array([p(*q) for q in CO]); CT = uni(np.gradient(CP, axis=0))
def torcida(o, i, j, v0):
    def f(t): q = (t.u + t.v * v0) % 1; t.cor(VM); t.cor(AZ, q > .5); t.cor(TINTA, q % .5 < .07); return t.img
    m.tubo(o, [(*c, r * K, r * K) for c, r in zip(CP[i:j + 1], [4.4 + .7 * (k % 2) for k in range(j - i + 1)])], f, 9, (1, 0, 0), tampa=False, livre=True, dens=2., tang=list(CT[i:j + 1]))
torcida('cauda1', 0, 10, 4); torcida('cauda2', 9, len(CO) - 1, 4)
for i in (6, 13): m.tubo('cauda1' if i < 9 else 'cauda2', [(*(CP[i] + CT[i] * h * K), r * K, r * K) for h, r in ((-3.4, 5.4), (-1.6, 6.8), (1.6, 6.8), (3.4, 5.4))], creme, 9, (0, 1, 0), livre=True, tang=[tuple(CT[i])] * 4)
a_, b_ = V(*p(96, 1138, 381)), V(*p(148, 1190, 369)); ex = uni(b_ - a_); L_ = np.linalg.norm(b_ - a_); up = uni(V(0, 1, 0) - ex * ex[1]); fr = np.cross(up, ex); fr = fr if fr[2] > 0 else -fr
def rolo_(t):
    q = np.stack([t.x, t.y, t.z], -1) - a_; s = q @ ex / L_; t.cor(CR); t.cor(CRE, (q @ up) < -5 * K); t.cor(VM, abs(s - .52) < .15); t.cor(VME, (abs(s - .52) < .15) & ((q @ up) < -5 * K)); t.cor(OU, s < .06); n = t.n @ ex
    A, B = q @ up / (13 * K), q @ fr / (13 * K); k, g = np.hypot(A, B), np.arctan2(B, A) / (2 * np.pi); t.cor(CRE, n > .8); t.cor(c1('7a4a34'), (n > .8) & (abs((k * 2.4 - g) % 1 - .5) < .14)); return t.img
m.tubo('cauda2', [(*(a_ + ex * L_ * s), r * K, r * K) for s, r in ((0, 7), (.05, 7.4), (.06, 12), (.36, 12), (.37, 13), (.67, 13), (.68, 12), (1, 12))], rolo_, 14, tuple(up), livre=True, tang=[tuple(ex)] * 8, dens=2.4)
c_ = a_ + ex * L_ * .52
def flor(o, c, n, r, cor, par=False):
    c, n = V(*c), uni(V(*n)); u = uni(np.cross(V(0, 1, 0), n)); v = np.cross(n, u)
    for g in (45, 135, 225, 315): d = u * np.cos(np.radians(g)) + v * np.sin(np.radians(g)); aro(m, o, c + d * r * .55, r * .42, r * .42, r * .17, cor, 8, tuple(n), par, tuple(d))
fo = uni(fr + up * .2); flor('cauda2', c_ + fo * 13.4 * K, fo, 10 * K, creme); flor('cauda2', c_ - fr * 13.4 * K, -fr, 10 * K, creme)
for d, X, cor in ((-6, -8, PV), (6, 10, PA)):
    A = c_ + ex * d * .6 * K - up * 11 * K; chapa(m, 'cauda2', [[A + ex * (X * s + h * (3 + 6 * s)) * K + V(0, -(48 * s + (6 * abs(h) if s == 1 else 0)) * K, 0) + fr * 3 * K * np.sin(3 * s) for h in (-1, 0, 1)] for s in (0, .35, .7, 1)], 1.8 * K, cor, tuple(fr), False, 1.8)
# ---- pernas
def per(t): t.cor(AZ); t.cor(AZE, t.n[..., 0] * np.sign(t.x) < -.3); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((12, 1046, 300, 9, 12), (15, 1049, 318, 9.5, 11), (18, 1054, 340, 7.6, 8.4), (21, 1058, 362, 6.4, 7), (23, 1059, 384, 5.2, 5.6), (25, 1058, 410, 4.8, 5.2), (27, 1058, 436, 5, 5.6), (28, 1058, 456, 6.4, 7.4), (28, 1057, 470, 8, 9))], (378, 448), per, 1.8, 10)
m.tubo('canela', [(*p(21 + (Y - 370) * .08, 1058, Y), r * K, r * K) for Y, r in ((367, 9.6), (369, 10.6), (381, 8.6), (383, 10), (389, 9.6), (391, 7.6))], ouro, 12, par=True)
for Y in (433, 441): m.tubo('canela', [(*p(27, 1058, Y + d), r * K, r * K) for d, r in ((-4.4, 7), (-2.4, 9), (2.4, 9), (4.4, 7))], creme, 11, par=True)
for g, L in ((-34, 1.), (4, 1.12), (40, 1.), (176, .82)):
    s, c = np.sin(np.radians(g)), np.cos(np.radians(g)); q = lambda d, Y: p(28 + s * d * L, 1057 - c * d * L, Y); w = (0, 1, 0)
    m.tubo('pe', [(*q(d, Y), r * K, r * .9 * K) for d, Y, r in ((0, 466, 6.6), (12, 466, 6.6), (22, 471, 6.2), (31, 476, 5.6), (34, 477, 3))], azul, 9, w, True)
    m.tubo('pe', [(*q(d, Y), r * K, r * K) for d, Y, r in ((29, 474, 5.6), (37, 475, 4.8), (44, 479, 3), (50, 484.5, 0))], ouro, 8, w, True, tampa=False)
# ---- pescoco e cabeca enfaixados
NE = [(1032, 194, 12, 14), (1030, 180, 13.5, 15.5), (1030, 166, 13.5, 15.5), (1036, 152, 11.5, 13.5), (1045, 138, 10.5, 12.5), (1050, 126, 12, 13), (1048, 114, 13, 14)]
def gola(t):
    X, Y, x = R.X(t.z), R.Y(t.y), t.x / K; u = x * np.clip((1040 - X) / 7, -1, 1); t.cor(CR); t.cor(CRE, (X > 1050 - .1 * (Y - 130)) & (Y < 160)); d = (Y - 150 + .55 * (X - 1035) + .35 * u); t.cor(VM, abs(d) < 3.4); t.cor(VM, abs(Y - 186 - .3 * u) < 3); t.cor(TINTA, (abs(abs(d) - 3.8) < .7) | (abs(abs(Y - 186 - .3 * u) - 3.4) < .6)); return t.img
Q = SV(NE); NP = np.array([p(0, X, Y) for X, Y, _, _ in Q]); NT = uni(np.gradient(NP, axis=0)); sem = [(*c, a * K, b * K) for c, (_, _, a, b) in zip(NP, Q)]; sem_espelho(m, 'cabeca', 'tronco', sem, gola, 2.4, n=14)
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1033, 164, 13, 15), (1031, 170, 17.4, 18.6), (1029, 182, 19, 20), (1029, 183, 15, 16))], lambda t: (t.cor(CR), t.cor(CRE, R.Y(t.y) > 180), marca(t, R.X(t.z), R.Y(t.y), 1030, 173, .85), t.img)[-1], 14, livre=True, tampa=False, tang=[(0, -1, -.12)] * 4)
OV, KO = [], 62 * K; HX, HY, HR = 1035, 108, (20, 18, 27)
F1 = [(1000, 122), (1002, 108), (1012, 96), (1034, 88), (1066, 90), (1066, 98), (1044, 99), (1024, 105), (1011, 115)]; F2 = [(1010, 125), (1026, 121), (1039, 113), (1046, 100), (1070, 98), (1060, 114), (1046, 126), (1026, 130), (1010, 130)]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AZ); t.cor(VM, (X > 1046) & (Y > 100)); t.cor(VM, Y < 92)
    for F in (F1, F2): t.cor(CR, poli(X, Y, F))
    t.cor(CRE, poli(X, Y, F2) & (Y > 122)); t.cor(AZ, (X < 1020) & (a < 5) & (Y > 100 + .7 * a)); olho_solto(t, OV, KO, '4cd294', '12122a', 'f6fff4'); return t.img
molde(m, 'cabeca', [[p(HR[0] * np.sin(l) * np.sin(v), HX - HR[2] * np.cos(l), HY - HR[1] * np.sin(l) * np.cos(v)) for v in np.radians(np.linspace(0, 180, 15))] for l in np.radians([179.9, 160, 140, 120, 100, 82, 65, 50, 36, 22, 10, .1])], cara, 4.2); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# bico: em cima na cabeca, embaixo no queixo
m.osso('queixo', 'cabeca', p(0, 1016, 121))
def bico(o, L, cor): Q = SV(L); P = np.array([p(0, X, Y) for X, Y, _, _ in Q]); T = uni(np.gradient(P, axis=0)); m.tubo(o, [(*c, max(a, 0) * K, max(b, 0) * K) for c, (_, _, a, b) in zip(P, Q)], cor, 10, (0, 1, 0), livre=True, tampa=False, tang=list(T), corte=[uni(np.cross(t, V(1, 0, 0)) * (1 if np.cross(t, V(1, 0, 0))[1] > 0 else -1)) for t in T], dens=2.)
bico('cabeca', [(1018, 113, 10, 8), (1004, 115, 7.4, 6.4), (990, 121, 5.4, 4.8), (976, 132, 4.2, 3.8), (965, 146, 2.8, 2.7), (957, 162, 0, 0)], lambda t: t.cor(AZ).img); bico('queixo', [(1018, 121, 8, 4.4), (1004, 122.5, 5.4, 3.4), (990, 128, 3.8, 2.6), (977, 138.5, 2.6, 2), (968, 150, 0, 0)], lambda t: (t.cor(AZE), t.cor(BOCA, t.n[..., 1] > .55), t.img)[-1])
mc = lambda q, f: mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], f, .55, n=7, voltas=2)
mc([(0, 1016, 100, 8), (0, 1028, 84, 9), (0, 1056, 66, 0)], verm); mc([(8, 1024, 97, 7.5), (15, 1040, 85, 8), (24, 1064, 80, 0)], verm); mc([(6, 1040, 94, 8), (10, 1062, 84, 7), (13, 1094, 88, 0)], verm); mc([(13, 1044, 102, 7.5), (23, 1062, 104, 6.5), (34, 1084, 118, 0)], azul)
# ---- asas: vareta dourada, nos, penas de pano
VR = SV([(28, 1038, 199), (55, 1049, 192), (82, 1062, 195), (113, 1084, 206), (150, 1106, 228), (175, 1122, 254)]); VP = [p(*q) for q in VR]
for o, i, j in (('braco', 0, 4), ('antebraco', 4, 8), ('mao', 8, 10)): friso(m, o, VP[i:j + 1], 4.2 * K, ouro, True, 9)
for i in (2, 3, 6, 8): c = V(*VP[i]); e = uni(V(*VP[i + 1]) - V(*VP[i - 1])); m.tubo('braco' if i < 4 else 'antebraco' if i < 8 else 'mao', [(*(c + e * h * K), r * K, r * K) for h, r in ((-4.4, 5), (-2.4, 6.8), (2.4, 6.8), (4.4, 5))], creme, 9, (0, 1, 0), True, tang=[tuple(e)] * 4)
e = uni(V(*VP[10]) - V(*VP[8])); c = V(*VP[10]); m.tubo('mao', [(*(c + e * h * K), r * K, r * .7 * K) for h, r in ((-3, 4.4), (-2, 9), (3, 8.4), (22, 0))], ouro, 8, (0, 0, 1), True, tang=[tuple(e)] * 4, tampa=False)
def escrita(t): t.cor(CR); t.cor(CRE, t.c > .84); marca(t, t.r * 100, t.c * 24, 52, 11, 1.); marca(t, t.r * 100, t.c * 24, 74, 15, .7); return t.img
LD = (0, .1, 1)
for L, cor in (([(58, 1050, 203, 8), (92, 1070, 210, 13), (130, 1094, 230, 16), (164, 1116, 258, 14), (183, 1128, 294, .5)], PV), ([(58, 1053, 210, 8), (96, 1076, 230, 18), (138, 1102, 262, 21), (172, 1122, 298, 15), (188, 1131, 330, .5)], escrita), ([(56, 1055, 215, 8), (88, 1076, 246, 17), (122, 1098, 286, 19), (150, 1114, 322, 13), (166, 1123, 352, .5)], PV), ([(52, 1056, 218, 7), (76, 1072, 252, 14), (102, 1090, 290, 16), (122, 1102, 320, 10), (132, 1108, 342, .5)], PC), ([(48, 1057, 218, 6), (64, 1068, 250, 11), (80, 1079, 280, 12), (92, 1086, 314, .5)], PA), ([(44, 1053, 214, 5), (54, 1059, 238, 8), (61, 1065, 278, .5)], PV), ([(37, 1048, 210, 5), (41, 1051, 230, 7), (42, 1055, 254, .5)], PC)): pena('antebraco', L, LD, cor, 1.8, 2.4, True, 1.9)
flor('antebraco', p(60, 1046, 219), (0, .1, 1), 10 * K, creme, True); elip(m, 'antebraco', p(60, 1048, 219), (5 * K, 5 * K, 3 * K), creme, True, 8)
for L in ([(60, 1046, 217), (80, 1058, 209), (112, 1082, 209)], [(60, 1046, 216), (68, 1050, 204), (76, 1057, 197)], [(60, 1046, 216), (56, 1046, 204), (55, 1046, 195)], [(60, 1046, 217), (48, 1040, 212), (36, 1034, 210)]): friso(m, 'antebraco', [p(*q) for q in SV(L)], 1.7 * K, creme, True, 5)
# ombreiras douradas com rebite
def omb(t): t.cor(OU); t.cor(OUE, (t.r > .74) | (t.c > .93)); return t.img
chapa(m, 'tronco', [[p(*q) for q in l] for l in ([(17, 1016, 200), (26, 1016, 193), (36, 1024, 189), (42, 1036, 190)], [(17, 1011, 210), (28, 1012, 206), (40, 1021, 202), (46, 1035, 202)], [(20, 1012, 221), (30, 1014, 218), (38, 1022, 213), (44, 1036, 212)])], 3 * K, omb, (.4, .3, 1), True, 2.2)
chapa(m, 'tronco', [[p(*q) for q in l] for l in ([(16, 1050, 199), (26, 1052, 192), (36, 1050, 189), (42, 1040, 190)], [(16, 1053, 209), (28, 1055, 205), (39, 1052, 202), (46, 1040, 202)], [(18, 1052, 219), (29, 1053, 217), (38, 1050, 213), (44, 1040, 212)])], 3 * K, omb, (.4, .3, -1), True, 2.2)
elip(m, 'tronco', p(29, 1011, 206), (3 * K, 3 * K, 2 * K), creme, True, 8)
# ---- movimento: abre as asas para o alto e da a bicada
cs, fs = repouso(m); cai_ = lambda f: float(np.clip((f - .2) / .35, 0, 1)); mix = lambda a, b, w: tuple(uni(V(*a) * (1 - w) + V(*b) * w)); AL, FL = (.72, .66, -.10), (.74, .64, -.10); asas = lambda w: dois(m, mix(cs, AL, w), mix(fs, FL, w)); baixo_ = lambda w: dois(m, mix(cs, (.80, -.50, -.20), w), mix(fs, (.66, -.70, -.20), w))
def bicada(Z, pn):
    arma = {**pes((.1, 0, .10, 0), (.1, 0, -.30, 8)), **asas(.85), 'baixa': .18, 'leva': -.05, 'tronco': (-16, 0, 0), 'cabeca': (-18, 0, 0)}; bate = {**pes((.1, 0, .45, 0), (.1, 0, -.45, 26)), **baixo_(.6), 'baixa': .26, 'leva': .14, 'tronco': (34, 0, 0), 'cabeca': (14, 0, 0)}
    return cena((0, Z), (.24, arma), (.36, {**arma, 'tronco': (-20, 0, 0), **asas(1)}), (.45, bate, 'bate'), (.53, {**bate, 'cabeca': (-4, 0, 0), 'tronco': (26, 0, 0)}), (.60, bate, 'bate'), (.72, bate), (1, Z))
anima_bipede(m, (cs, fs), 'garra', 'joelho', passo=22, cenas=dict(ataque=bicada), troca=dict(espera=lambda f: asas(.07 + .07 * S(f)), andar=lambda f: asas(.10 + .10 * S(f, 2)), dano=lambda f: asas(.55 * np.sin(np.pi * min(1, max(0, f)))), vitoria=lambda f: asas(.55 + .40 * S(f, 2)), queda=lambda f: {**baixo_(cai_(f)), 'cauda1': (24 * cai_(f), 0, 0)}), tempos=dict(ataque=1.3), mexe={'cauda1': (3, 5, 3), 'cauda2': (4, 6, 4)})
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 13.5 * K, y_(112), 3 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.85, .4, 1))
MED = rv.medidas('caligibis', OV[0], OV[1], KO, dict(y=round(y_(120), 4), z=round(z_(957), 4), l=.004, fim=round(z_(940), 4), k=.08, teto=round(y_(116), 4), pintada=0), iris=[[176, 250, 210], [72, 212, 148], [22, 126, 92]], longe=5.2); MED['olho'] = plano(OV, 24)
CARAS = rv.caras(dict(abre=1.3, bravo=1., pupila=.55, boca=0, sorriso=0), feliz=dict(boca=.4, sorriso=0), animado=dict(boca=.8, sorriso=0, bravo=.4), bravo=dict(boca=1., sorriso=0, bravo=1.4), assustado=dict(boca=.6), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0), piscadinha=dict(boca=.2, sorriso=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
