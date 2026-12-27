"""325 Lunafauce, adulto: serpente-marinha em pe, magra e alta, pescoco longo em curva, corpo vinho-escuro com garganta e barriga creme e riscos azul-petroleo, duas guelras-vela enormes em meia-lua armadas em varetas de bambu com nos, varetas nas costas, maos e pes de garras (pe com membrana em vitral) e cauda de fita de triangulos. A arte mostra as presas: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=768)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import tronco_, cranio
from dragao_pipa import rente_
from corpos import *
from anima import cena, S
from vivo import *
from voo import molde, poli
from potro import mecha, perna
from general_vivo import borda, gola, grade
from guerreiro_vivo import cano
from lobo_vivo import folha_, petala, volta, meia
from alado_vivo import punho_v
import rosto_vivo as rv
from canino_vivo import olho_solto, plano
from corpos import dois      # o vivo tem outra funcao com este nome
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
SV = lambda L, n=2: suave(np.array(L, float), n)
_VI, _CR, _AZ, _OU = ('42273d', '2c1829'), ('fcedd7', 'dcc3a6'), ('247382', '174c5a'), ('eec88c', 'b48c58')
vin, creme, azul, ouro = (dupla(*c) for c in (_VI, _CR, _AZ, _OU)); VI, VIE, CR, CRE, AZ, AZE, OU, OUE, TINTA, BOCA, GOELA, LING = map(c1, (*_VI, *_CR, *_AZ, *_OU, '180c16', '9c3448', '3c0c1c', 'e88490'))
R = Regua(.0049, 1022, 500); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Lunafauce', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1022, 290), p(0, 1022, 252), p(0, 1024, 184), p(32, 1032, 206), p(68, 1040, 250), p(90, 1036, 296), p(24, 1016, 302), p(36, 1010, 372), p(43, 1022, 462))
m.osso('asa', 'tronco', p(22, 1030, 194), True); m.osso('cauda1', 'quadril', p(0, 1044, 290)); m.osso('cauda2', 'cauda1', p(-128, 1142, 388)); m.osso('cauda3', 'cauda2', p(-10, 1118, 440))
# ---- corpo fino: barriga creme que desce da garganta
TR = [(320, 1034, 1006, 0), (308, 1042, 998, 15), (292, 1047, 992, 28), (274, 1045, 994, 26), (256, 1041, 1000, 19), (240, 1042, 1000, 19), (222, 1046, 996, 24), (206, 1046, 996, 26), (194, 1042, 1000, 22), (182, 1036, 1006, 15)]
def risc(t, X, Y, a, f):
    t.cor(AZ, f & (risco(a, Y, [(23, 214, .4), (17, 232, 2.6), (14, 252, 2.2), (18, 270, .3)]) | risco(a, Y, [(24, 262, .3), (22, 278, 2.4), (15, 296, .3)])))
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1018; t.cor(VI); t.cor(VIE, (t.n[..., 1] < -.4) | (X > 1040)); q = f & (a < np.interp(Y, [180, 196, 208, 222, 240, 256, 276, 292, 308], [9, 11, 17, 13, 8.5, 9, 14, 12, 5])); t.cor(CR, q); t.cor(CRE, q & ((abs(Y - 212 - .012 * a * a) < 1.1) & (a > 3) | (Y > 298))); risc(t, X, Y, a, f & ~q); return t.img
tronco_(m, R, TR, (284, 256), corpo_, 1.7)
# ---- pescoco em curva
PC = SV([(1022, 198, 20, 22), (1027, 182, 15, 19), (1040, 166, 13.5, 18), (1056, 150, 13.5, 18), (1062, 134, 14, 18), (1054, 119, 15.5, 17), (1040, 113, 18, 15.5), (1026, 114, 19, 14)], 3); PP = np.array([p(0, X, Y) for X, Y, _, _ in PC]); TP = uni(np.gradient(PP, axis=0))
def pes_(t):
    q3 = np.stack([t.x, t.y, t.z], -1); j = np.argmin(((q3[..., None, :] - PP) ** 2).sum(-1), -1); N = uni(np.cross(TP, V(1, 0, 0))); d = ((q3 - PP[j]) * N[j]).sum(-1) / (PC[j, 3] * K); lado = abs(t.x) / (PC[j, 2] * K); t.cor(VI); q = -d if SGN < 0 else d; t.cor(VIE, q < -.86); t.cor(CR, (q > .34)); t.cor(AZ, (abs(q + .28 + .22 * np.sin(t.v * 9)) < .13 * np.sin(np.pi * np.clip(t.v * 1.1, 0, 1)))); return t.img
SGN = np.sign(np.cross(TP[4], V(1, 0, 0)) @ V(0, 0, 1)); m.tubo('cabeca', [(*q, w * K, h * K) for q, (_, _, w, h) in zip(PP, PC)], pes_, 14, (0, -.42, .91), livre=True, dens=1.8, tang=list(TP))
# ---- cabeca com mandibula
LB = y_(127.5); Kr = rv.Cranio([rv.massa((0, y_(117), z_(1018)), (22 * K, 14 * K, 19 * K, 30 * K, 24 * K)), rv.massa((0, y_(122.5), z_(984)), (12.5 * K, 9.5 * K, 14 * K, 22 * K, 46 * K), 2.2)], y_(122.5), LB, z_(1003), ceu=3.4 * K, solda=6)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VI); t.cor(VIE, t.n[..., 1] < -.6); q = Y > np.interp(X, [962, 975, 1000, 1030], [125, 124, 122, 116]) ; t.cor(CR, q); t.cor(AZ, risco(X, Y, [(976, 114, .3), (992, 108, 1.8), (1014, 105, 2.2), (1036, 107, 1)]) & (a > 4)); t.cor(CR, risco(X, Y, [(986, 119.5, .3), (1000, 120, 1.2), (1020, 113, 1.4), (1036, 111, .5)]) & (a > 9)); t.cor(TINTA, (np.hypot(a - 4.6, Y - 117.5) < 1.5) & (X < 970)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 994)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1040, 1034, 1024, 1014, 1005, 999, 992, 985, 978, 972, 967)], 4.); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1010, 128))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.35); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 6 * K) & (R.X(t.z) < 996)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1003, 997, 990, 983, 976, 970)], 2.4, fundo=3.2 * K); br = dupla('fff8ec', 'dccab4')
for o, a, X, Y0, Y1 in (('cabeca', 5, 965.5, 126, 136), ('cabeca', 9, 970, 126.5, 134), ('cabeca', 11, 978, 126.5, 132), ('cabeca', 12.4, 987, 126.5, 131), ('queixo', 5.4, 968, 130, 121.5), ('queixo', 9.4, 975, 130, 124)): m.tubo(o, [(*p(a, X, Y0), 1.8 * K, 1.8 * K), (*p(a * 1.02, X - .6, Y1), 0, 0)], br, 6, par=True, tampa=False)
mecha(m, 'cabeca', R, [(0, 1006, 110, 8), (0, 1022, 100, 8.5), (0, 1040, 92, 6), (0, 1056, 84, 0)], lambda t: (t.cor(VI), t.cor(AZ, abs(t.n[..., 0]) > .8), t.img)[-1], .85, False, 8, 1.6, 2)
# ---- bracos longos, maos de garras
def bra(t): t.cor(VI); t.cor(VIE, volta(t, 225) > .5); t.cor(CR, volta(t, 95) > np.interp(t.v, [.5, .72, .93], [1.02, .88, 1.02])); t.cor(CR, volta(t, 60) > np.interp(t.v, [.04, .14, .30], [1.02, .93, 1.02])); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((22, 1030, 198, 9, 13), (33, 1032, 206, 11, 13), (46, 1036, 222, 9.5, 11), (60, 1040, 240, 8, 9), (69, 1041, 252, 8, 8.5), (77, 1040, 268, 8.5, 9), (85, 1038, 286, 6, 6.6), (90, 1036, 299, 5.6, 6.2), (94, 1034, 308, 8, 8))], (250, 296), bra, 1.6, 10)
elip(m, 'mao', p(95, 1033, 313), (10 * K, 11 * K, 9 * K), vin, True, 9)
def dedo(o, L, r, par=True):
    P = SV([p(*q) for q in L], 2); n = len(P); k = int(n * .62); W = np.interp(np.arange(n), [0, k * .5, k, n - 1], [r, r * 1.12, r * .95, r * .8]) * K; T = uni(np.gradient(P, axis=0)); m.tubo(o, [(*q, w, w) for q, w in zip(P[:k + 1], W)], vin, 7, (1, 0, .2), par, 1.2, tang=T[:k + 1]); q = P[k:]; w = np.interp(np.arange(len(q)), [0, len(q) - 1], [r * 1.0 * K, 0]); m.tubo(o, [(*a, b, b) for a, b in zip(q, w)], creme, 7, (1, 0, .2), par, 1.2, tampa=False, tang=T[k:])
for L in ([(102, 1030, 314), (113, 1018, 324), (114, 1006, 340), (104, 1000, 354)], [(98, 1027, 319), (105, 1012, 332), (103, 1000, 348), (92, 998, 360)], [(92, 1030, 321), (94, 1018, 336), (91, 1008, 350), (81, 1006, 360)], [(88, 1032, 311), (77, 1020, 314), (71, 1008, 324), (74, 1000, 338)]): dedo('mao', L, 4.2)
# ---- pernas
def per(t):
    t.cor(VI); t.cor(VIE, volta(t, 235) > .45); Y = R.Y(t.y); t.cor(CR, (volta(t, -20) > np.interp(Y, [296, 330, 372, 400, 452], [.80, .86, .96, .93, .985]))); t.cor(AZ, (volta(t, 52) > np.interp(Y, [296, 312, 345, 366, 400, 440], [1.1, .95, .93, 1.1, .97, 1.1]))); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((18, 1018, 290, 14, 25), (25, 1014, 308, 20, 29), (30, 1010, 330, 20, 27), (34, 1008, 352, 16.5, 21), (36, 1009, 372, 14.5, 18), (38, 1014, 390, 13, 16), (40, 1021, 410, 10.5, 12.5), (42, 1026, 432, 8, 9.5), (43, 1025, 452, 7.5, 9), (44, 1021, 468, 9, 11))], (372, 458), per, 1.6, 12)
# pe em leque com membrana de vitral
TO = [(17, 994, 496), (34, 966, 497), (62, 954, 497), (90, 970, 496), (110, 994, 496)]; AN = (45, 1018, 466)
for i, (a, X, Y) in enumerate(TO): dedo('pe', [AN, (45 + (a - 45) * .42, 1018 + (X - 1018) * .42, 484), (45 + (a - 45) * .78, 1018 + (X - 1018) * .78, 493), (a, X, Y), (45 + (a - 45) * 1.2, 1018 + (X - 1018) * 1.2, 499.4)], 3.9)
dedo('pe', [(45, 1026, 474), (47, 1038, 488), (48, 1048, 495), (49, 1060, 499.4)], 4.6)
CO = np.linspace(0, 4, 17); TA = np.array(TO, float)
def mem(t): c = (t.c * 4) % 1; r = t.r; e = abs(c - .5) * 2; t.cor(VI); t.cor(AZ, (e < .74) & (r > .14) & (r < .93)); t.cor(CR, ((e / .44) ** 2 + ((r - .66) / .20) ** 2 < 1)); return t.img
chapa(m, 'pe', [[p(*(np.array((45, 1014, 470)) * (1 - f) + np.array([np.interp(c, range(5), TA[:, k]) for k in range(3)]) * f * (1 - .13 * np.sin(np.pi * (c % 1))) + np.array((45, 1014, 470)) * f * .13 * np.sin(np.pi * (c % 1)) + np.array((0, 0, -7 * np.sin(np.pi * f) - 2)))) for c in CO] for f in (.12, .4, .7, .97)], 2.6 * K, mem, (0, 1, .3), True, 2.6)
# ---- guelras-vela: varetas, nos e pano em meia-lua
B0, J1, J2, JM = (22, 1030, 194), (50, 1077, 156), (97, 1110, 184), (52, 1076, 184); TA_ = [(30, 1040, 58), (56, 1070, 70), (68, 1086, 92), (64, 1088, 122), J1]; TB = [J2, (119, 1120, 202), (131, 1124, 226), (130, 1121, 254)]
IN = np.concatenate([SV(TA_, 3), SV([J1, ((50 + 97) / 2, 1094, 169), J2], 2)[1:], SV(TB, 3)[1:]]); NI = len(IN); OUT = SV([(30, 1040, 57), (74, 1072, 62), (112, 1112, 84), (140, 1144, 122), (151, 1160, 162), (147, 1152, 208), (130, 1121, 255)], 4); so = np.linspace(0, 1, len(OUT)); si = np.linspace(0, 1, NI)
def gv(i, r): s = si[i]; o_ = np.array([np.interp(s, so, OUT[:, k]) for k in range(3)]); return IN[i] * (1 - r) + o_ * r + np.array((6, 0, 0)) * np.sin(np.pi * r) * np.sin(np.pi * s)
def pano(t):
    s, r = t.c, t.r; t.cor(CR); t.cor(VI, risco(s, r * .55, [(.03, .20, .02), (.16, .20, .075), (.30, .13, .055), (.42, .02, .02)])); t.cor(AZ, risco(s, r * .55, [(.10, .50, .01), (.24, .43, .055), (.37, .31, .085), (.47, .17, .06), (.52, .02, .02)])); t.cor(VI, risco(s, r * .55, [(.60, .52, .01), (.68, .38, .07), (.76, .20, .075), (.84, .02, .05)])); t.cor(VI, s > .93 - .10 * r); t.cor(CRE, (abs(s - .5 + .05 * r) < .004) & (r > .1)); return t.img
GV = [[p(*gv(i, r)) for i in range(NI)] for r in (0, .25, .5, .75, 1)]; chapa(m, 'asa', GV, 2.6 * K, pano, (.5, 0, 1), True, 1.9)
ps = lambda L, n=3: [p(q[0], q[1] - 1, q[2]) for q in SV(L, n)]; fio(m, 'asa', ps(TA_), [w * K for w in np.linspace(2.4, 4.4, 13)], ouro, True, 8); fio(m, 'asa', ps(TB), [w * K for w in np.linspace(4.4, 1.8, 10)], ouro, True, 8)
for a, b in ((B0, J1), (J1, J2), (B0, JM), (JM, J2), (J1, JM)): fio(m, 'asa', [p(*(np.array(a) * (1 - f) + np.array(b) * f + np.array((0, .01 * f * f, 0)))) for f in (0, .33, .67, 1)], (4.2 if a != J1 or b != JM else 3) * K, ouro, True, 8)
for c, r in ((J1, 7), (J2, 6), (JM, 5.2)): elip(m, 'asa', p(*c), (r * K,) * 3, ouro, True, 9)
for L, i in (((TA_[1], TA_[2]), .5), ((TB[0], TB[1]), .8), ((TB[1], TB[2]), .8)): a, b = (np.array(q, float) for q in L); anel_('asa', tuple(a * .55 + b * .45), tuple(a * .45 + b * .55), 5.6, ouro, 8, 2)
def bolc(t): t.cor(CR); x, y = abs(t.x) / K - 22, R.Y(t.y) - 194; t.cor(VI, (abs(x - y * .4) < 1.) | (abs(y + x * .4) < 1.)); t.cor(CRE, t.n[..., 1] < -.5); return t.img
elip(m, 'tronco', p(22, 1026, 194), (10.5 * K, 10.5 * K, 11 * K), bolc, True, 11, dens=2.)
# ---- varetas finas das costas, ate a cauda
for L in ([(20, 1046, 210), (26, 1078, 250), (28, 1106, 272)], [(18, 1046, 214), (20, 1076, 262), (22, 1106, 298), (18, 1120, 330)], [(16, 1046, 218), (18, 1070, 268), (16, 1078, 304)]): fio(m, 'tronco', [p(*q) for q in SV(L, 2)], 2.2 * K, ouro, True, 6); elip(m, 'tronco', p(*L[-1]), (4 * K,) * 3, ouro, True, 7)
fio(m, 'tronco', [p(28, 1106, 272), p(25, 1107, 285.1), p(22, 1106, 298)], 2 * K, ouro, True, 6)
# ---- cauda de fita em triangulos
CA = SV([(0, 1036, 284, 9), (-14, 1056, 302, 15), (-44, 1086, 326, 18), (-88, 1116, 350, 19), (-124, 1140, 376, 20), (-133, 1152, 404, 20), (-108, 1152, 428, 18), (-62, 1138, 438, 15), (-12, 1118, 441, 14), (40, 1096, 438, 14), (84, 1076, 426, 15), (118, 1062, 418, 14), (140, 1056, 430, 9), (146, 1054, 456, .5)], 3); CP = np.array([p(*q[:3]) for q in CA]); CT = uni(np.gradient(CP, axis=0)); CN = [uni(V(0, 1, 0) - CT[0] * CT[0][1])]
for t_ in CT[1:]: CN.append(uni(CN[-1] - t_ * (CN[-1] @ t_)))      # a largura acompanha a curva sem virar
CN = np.array(CN); CL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(CP, axis=0), axis=1))] / K
FN = uni(np.cross(CT, CN)); ES = 2.6 * K; anel = [[CP[k] + CN[k] * s * CA[k, 3] * K + FN[k] * d * ES * min(1, CA[k, 3] / 6) for s, d in ((-1, 0), (-.93, 1), (-.33, 1), (.33, 1), (.93, 1), (1, 0), (.93, -1), (.33, -1), (-.33, -1), (-.93, -1), (-1, 0))] for k in range(len(CP))]
def fita_(t):      # t.u da a volta: uma face, depois a outra
    c = np.where(t.u < .5, t.u * 2, 2 - t.u * 2); s = t.v * CL[-1] / 74; n_ = np.floor(s); q = s - n_; tri = abs(q - .5) * 2 < 1 - c; t.cor(CR); t.cor(CRE, (t.u > .5) & (c > .97)); t.cor(VI, tri & (n_ % 2 == 0)); t.cor(AZ, tri & (n_ % 2 == 1)); return t.img
ks = np.arange(len(CP)); d1, d2 = degrau(ks, 11, 16), degrau(ks, 23, 28); WT = np.stack([1 - d1, d1 * (1 - d2), d1 * d2], -1)[:, None].repeat(11, 1); couro(m, ('cauda1', 'cauda2', 'cauda3'), anel, WT, fita_, 1.5, (0, .7, 0)); m.pecas[-1].update(par=False, livre=True)
# ---- movimento: arma as guelras e desce as garras
cs, fs = repouso(m); bat = lambda z, y=0: par('asa', 0, y, z); jan = lambda f, a, b: np.sin(np.pi * np.clip((f - a) / (b - a), 0, 1)); ra = lambda f, a, b: float(np.clip((f - a) / (b - a), 0, 1))
anima_bipede(m, (cs, fs), 'garra', 'joelho', passo=22, extra=dict(ataque=lambda f: bat(9 * jan(f, 0, .5), -16 * jan(f, .35, .8)), vitoria=lambda f: bat(8 * abs(np.sin(2 * np.pi * f))), queda=lambda f: bat(-16 * ra(f, .1, .5), 10 * ra(f, .1, .5)), espera=lambda f: bat(2.5 * np.sin(2 * np.pi * f))), mexe={'cauda1': (1, 2, 1), 'cauda2': (2, 3, 2), 'cauda3': (3, 5, 3)}, tempos=dict(espera=2.8, ataque=1.2))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 16, 7.6 * K, 4.2 * K; OC, NO = rv.pousa(m, cara, 15.5 * K, y_(116.5), 3.4 * K); print('olho', OC, NO); NO = uni(NO * V(.85, .4, 1)); OC = OC + NO * .8 * K
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, '3cc0d0', '5a3854', '180c16', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('lunafauce', OC, NO, KO, dict(y=round(LB - .001, 4), z=round(float(Kr.ponta()), 4), l=round(10 * K, 4), fim=round(z_(1000), 4), k=.08, teto=round(LB + 3.4 * K, 4), pintada=0), iris=[[150, 236, 240], [56, 184, 204], [20, 92, 120]], longe=5.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 12, .004)
CARAS = rv.caras(dict(abre=1.6, bravo=.8, pupila=.45, boca=.5, sorriso=0), feliz=dict(boca=.35, bravo=.2, arco=.8), animado=dict(abre=1.6, boca=.85, bravo=.4), bravo=dict(boca=1., bravo=1.4), assustado=dict(abre=1.9, bravo=0, boca=.6, pupila=.3), piscadinha=dict(boca=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
