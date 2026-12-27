"""216 Verdestrama, adulta Mata Verde: esgrimista louva-a-deus, corpo fino creme de listras verdes, pipa em losango no peito com varetas de bambu e flor coral, dois pares de asas-folha, crista de folhas, antenas, um segundo par de bracos de mao na cintura, florete de folha e cauda-cipo com folha na ponta. Rosto de mandibulas em gancho, sem boca que abra.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=830)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import tronco_, cranio
from dragao_pipa import rente_
from corpos import *
from general_vivo import borda, gola
from vivo import elip
from potro import mecha
_LM, _VD, _ES, _CR, _OU, _CO = ('a8da2a', '78b41c'), ('3a9c2c', '1f7430'), ('1f7a34', '125226'), ('fcf3d0', 'e6cf9c'), ('f4b838', 'c07c1c'), ('f2745c', 'b84038')
lima, verde, escuro, creme, bambu, coral = (dupla(*c) for c in (_LM, _VD, _ES, _CR, _OU, _CO)); LM, LME, VD, VDE, ES, ESE, CR, CRE, OU, OUE, CO, COE = map(c1, (*_LM, *_VD, *_ES, *_CR, *_OU, *_CO))
R = Regua(.0046, 1075, 548); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Verdestrama', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1070, 386), p(0, 1070, 356), p(0, 1078, 278), p(30, 1078, 318), p(57, 1080, 349), p(92, 1070, 362), p(14, 1070, 394), p(42, 1086, 446), p(60, 1088, 524))
m.osso('asa', 'tronco', p(14, 1088, 290), True); m.osso('asa2', 'tronco', p(20, 1092, 298), True); m.osso('florete', 'mao_E', p(96, 1069, 363)); m.osso('antena', 'cabeca', p(9, 1052, 240), True); m.osso('cauda1', 'quadril', p(-4, 1086, 398)); m.osso('cauda2', 'cauda1', p(-75, 1120, 403)); m.osso('fita1', 'cauda2', p(-137, 1165, 415))
# ---- corpo fino
TR = [(408, 1070, 1070, 0), (402, 1082, 1058, 13), (390, 1090, 1052, 18), (376, 1085, 1053, 13), (358, 1089, 1051, 15), (338, 1093, 1052, 22), (320, 1094, 1057, 26), (305, 1091, 1068, 15), (292, 1088, 1075, 8), (268, 1084, 1070, 6.5)]; fr = rente_(TR, -1)
def corpo_(t): Y = R.Y(t.y); a = abs(t.x) / K; t.cor(CR); t.cor(CRE, (volta(t, 180) > .5) | (Y < 292)); q = (volta(t, 180) > -.3) & (abs((Y + a * .8) % 34 - 17) < 6) & (Y > 300); t.cor(VD, q); t.cor(OU, (Y < 290) & (volta(t, 180) < -.2)); return t.img
tronco_(m, R, TR, (386, 352), corpo_, 1.6)
# ---- pipa em losango, na frente e nas costas
def pano(verso):
    def f(t):
        a, Y = abs(t.x) / K, R.Y(t.y); t.cor(VD); t.cor(VDE, (Y > 318) & (a > .30 * (Y - 318)) | (Y > 366)); s = np.arctan2(a, np.maximum(Y - 312, .1)); t.cor(CR, (Y < 326) & (a < 5.5 + .22 * (Y - 290)) | (Y >= 326) & (s > .10) & (s < .24) | (Y < 330) & (a > 15) & (abs(Y - 324 + .5 * (a - 15)) < 4.5))
        return t.img if not verso else (t.cor(VD), t.cor(CR, (a < 4) | (abs(Y - 320 + .3 * a) < 5)), t.img)[-1]
    return f
YS, WS = (290, 304, 319, 342, 366, 392), (0, 15.5, 32, 21.5, 11, 0)
for lado, X_ in ((-1, lambda s, Y: np.interp(Y, YS, (1078, 1062, 1051, 1046, 1047, 1054)) * (1 - s ** 2) + np.interp(Y, YS, (1078, 1074, 1074, 1068, 1061, 1054)) * s ** 2), (1, lambda s, Y: np.interp(Y, YS, (1092, 1097, 1100, 1098, 1094, 1088)) * (1 - s ** 2) + np.interp(Y, YS, (1092, 1086, 1080, 1084, 1086, 1088)) * s ** 2)):
    chapa(m, 'tronco', [[p(w * s, X_(s, Y), Y) for s in (0, .3, .65, 1)] for Y, w in zip(YS, WS)], 1.6 * K, pano(lado > 0), (0, 0, -lado), True, 2.4)
    n_ = [p(0, X_(0, 290) + lado, 289), p(33, X_(1, 319) + lado, 319), p(0, X_(0, 392) + lado, 393)]
    for a, b in ((0, 1), (1, 2)): m.tubo('tronco', [(*n_[a], 3.2 * K, 3.2 * K), (*n_[b], 3.2 * K, 3.2 * K)], bambu, 7, (0, 0, 1), True, tampa=False)
    for c, par_ in ((0, False), (1, True), (2, False)):
        if lado < 0 or c != 1: m.tubo('tronco', [(*(V(*n_[c]) + V(0, h * K, -lado * 1.5 * K)), r * K, r * K) for h, r in ((-6.6, 0), (-2.4, 5.8), (2.4, 5.8), (6.6, 0))], lima, 6, (0, 0, 1), par_, 1.6, livre=not par_, tampa=False)
# flor coral de cinco petalas e duas pontas de fita
fc = V(*p(0, 1043, 325))
for g in np.arange(5) * 72: d = V(np.sin(np.radians(g)), np.cos(np.radians(g)), 0); l = np.cross(d, V(0, 0, 1)); m.tubo('tronco', [(*(fc + d * r * K), w * K, 2.2 * K) for r, w in ((2, 1.6), (6.5, 4.4), (10.5, 4.6), (13.5, 0))], lambda t, d=d: (t.cor(CO), t.cor(CR, (np.hypot((np.stack([t.x, t.y, t.z], -1) - fc) @ d / K - 8.6, (np.stack([t.x, t.y, t.z], -1) - fc) @ l / K) < 1.9)), t.img)[-1], 6, (0, 0, 1), livre=True, dens=2.6, tampa=False)
elip(m, 'tronco', tuple(fc + V(0, 0, 2 * K)), (3.4 * K, 3.4 * K, 2.4 * K), coral, False, 8); lamina(m, 'tronco', [(*p(4, 1044, 332), 2 * K), (*p(8, 1044, 341), 3.4 * K), (*p(11, 1045, 349), 2.6 * K)], 2 * K, lambda t: t.cor(COE).img, (0, 0, 1), 0, True, 1.4)
# ---- quatro asas-folha de bambu
SV = lambda L, n=2: suave(np.array(L, float), n)
def asa_(o, T, B, pinta, r0, rb, up=(0, .66, .75)):
    T, B = SV(T), SV(B); chapa(m, o, [[p(*((1 - s) * a + s * b + V(0, 5, 0) * np.sin(np.pi * s) * np.sin(np.pi * i / (len(T) - 1)))) for i, (a, b) in enumerate(zip(T, B))] for s in (.05, .35, .67, 1)], 1.4 * K, pinta, (0, 0, 1), True, 1.7)
    m.tubo(o, [(*p(*q), r * K, r * K) for q, r in zip(T, np.linspace(r0, r0 * .75, len(T)))], lambda t: (t.cor(OU), t.cor(OUE, abs((t.v * 5) % 1 - .5) < .05), t.img)[-1], 7, up, True, tampa=False); elip(m, o, p(*T[-1]), (rb * K,) * 3, bambu, True, 9)
def cima_(t): w = t.r + .05 * np.sin(t.c * 9); t.cor(LM); t.cor(CR, (w > .36 - .1 * t.c) & (w < .66)); t.cor(LME, (w >= .66) & (t.r > .84)); t.cor(VD, (t.c < .20 - .16 * abs(t.r - .5)) & (w < .4)); return t.img
def baixo_(t): t.cor(ES); t.cor(ESE, t.r > .62); t.cor(VD, (t.r < .30) & (t.c > .2)); return t.img
asa_('asa', [(14, 1088, 290), (33, 1105, 262), (59, 1126, 236), (91, 1150, 214), (125, 1175, 191), (156, 1198, 163)], [(18, 1092, 291), (42, 1108, 275), (76, 1132, 270), (112, 1160, 258), (140, 1184, 226), (155, 1198, 168)], cima_, 4.1, 6.4)
asa_('asa2', [(18, 1092, 299), (42, 1112, 286), (68, 1138, 284), (94, 1164, 281)], [(22, 1096, 303), (42, 1116, 312), (70, 1140, 317), (93, 1163, 284)], baixo_, 3.3, 4.8, (.1, .3, .95))
# ---- bracos: o par de cima e o de mao na cintura
def listra(g0, passo, meio):
    def f(t): Y = R.Y(t.y); a = abs(t.x) / K; t.cor(CR); t.cor(CRE, volta(t, 200) > .75); q = abs((Y + a) % passo - passo / 2 + 5 * volta(t, 60)) < meio; t.cor(VD, q & (volta(t, g0) > -.1)); return t.img
    return f
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((27, 1077, 314, 4, 4.5), (34, 1078, 323, 5.4, 5.8), (46, 1080, 338, 5.2, 5.6), (57, 1081, 350, 5.6, 6), (70, 1077, 356, 5.6, 5.8), (84, 1072, 360.5, 4.4, 4.6), (94, 1069, 363, 4.2, 4.4))], (346, 361), listra(90, 40, 5), 1.7, 9)
B2 = SV([(12, 1078, 348), (26, 1084, 350), (42, 1084, 360), (46, 1078, 366), (40, 1068, 373), (30, 1056, 379)]); m.tubo('tronco', [(*p(*q), r * K, r * K) for q, r in zip(B2, np.interp(np.arange(len(B2)), [0, 4, 7, 10], [4, 5, 4.6, 3.8]))], lambda t: (t.cor(CR), t.cor(VD, (abs(t.v - .45) < .10) | (t.v > .82)), t.img)[-1], 8, (0, 1, .2), True, 1.4, tampa=False)
fl = lambda t: (t.cor(LM), t.cor(VD, t.c < .5), t.cor(ESE, abs(t.c - .5) < .05), t.img)[-1]
elip(m, 'tronco', p(27, 1052, 382), (7 * K, 9 * K, 7 * K), lima, True, 9)
for L in ([(27, 1047, 384, 4), (24, 1045, 393, 4), (20, 1048, 402, 0)], [(31, 1050, 386, 3.6), (30, 1048, 396, 3.6), (27, 1050, 405, 0)], [(42, 1086, 364, 3), (50, 1092, 361, 5), (60, 1098, 358, 0)]): mecha(m, 'tronco', R, [(a * K, X, Y, r) for a, X, Y, r in L], verde, .7, True, 6, 1.2, 2)
# mao direita: folha aberta; mao esquerda: guarda de folhas e florete
i0 = len(m.pecas)
for L in ([(93, 1069, 364, 5), (112, 1064, 352, 9), (122, 1062, 334, 7.5), (124, 1064, 315, 1.2)], [(94, 1066, 362, 4), (104, 1058, 350, 6.5), (109, 1055, 336, 5.5), (110, 1056, 321, 1.2)], [(94, 1072, 365, 5), (118, 1072, 356, 8), (131, 1072, 342, 6), (136, 1073, 327, 1.2)]): lamina(m, 'mao_D', [(*p(-a, X, Y), w * K) for a, X, Y, w in SV(L)], 3 * K, fl, (.25, 0, 1), 1.8 * K, False, 1.6)
h0, df = V(*p(95, 1069, 363)), uni(V(*p(92, 1070, 362)) - V(*p(57, 1080, 349))); up = uni(V(0, 1, 0) - df * df[1]); sd = np.cross(df, up); q_ = lambda s, u=0, l=0: tuple(h0 + (df * s + up * u + sd * l) * K)
m.tubo('mao_E', [(*q_(-6), 4.4 * K, 4.4 * K), (*q_(1), 8.4 * K, 8 * K), (*q_(9), 7.6 * K, 7.4 * K), (*q_(14), 4 * K, 4 * K)], lima, 9, tuple(up), False, 1.4, livre=True)
for s in (1, -1): C = SV([(4, 0, 6 * s), (8, 9 * s, 8 * s), (15, 15 * s, 4 * s), (21, 12 * s, -3 * s), (19, 5 * s, -5 * s)]); m.tubo('florete', [(*q_(*c), r * K, r * K * .8) for c, r in zip(C, (2, 4, 5, 5.2, 5, 4.4, 3.6, 2.4, 0))], verde if s > 0 else lima, 7, tuple(sd), livre=True, tampa=False)
def gume(t): q = (np.stack([t.x, t.y, t.z], -1) - h0) @ up; t.cor(CR); t.cor(VD, q < -.2 * K); return t.img
for lad in (1, -1): m.placa('florete', [q_(14, 0, 1.6 * lad), q_(14, 5, 0), q_(60, 3.6, 0), q_(132, 0, 0)], creme, None, tuple(sd * lad), False, 1.6, livre=True); m.placa('florete', [q_(14, 0, 1.6 * lad), q_(14, -5, 0), q_(60, -3.6, 0), q_(132, 0, 0)], lima, None, tuple(sd * lad), False, 1.6, livre=True)
# ---- pernas compridas
def per(t):
    Y, g = R.Y(t.y), volta(t, 70); t.cor(CR); t.cor(CRE, volta(t, 200) > .7); q = (g > -.35) & (Y > 398) & (Y < 460) & (abs(Y - 432 + 24 * volta(t, 0)) < 17); t.cor(LM, q); t.cor(VD, q & (volta(t, 0) < .2)); q = (Y > 468) & (Y < 528) & (volta(t, 60) > .75 - .018 * (Y - 468)); t.cor(LM, q); t.cor(VD, q & (Y > 500)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((10, 1070, 384, 9, 14), (17, 1070, 400, 13.5, 17), (27, 1075, 420, 13, 15.5), (37, 1082, 438, 11, 12.5), (43, 1088, 452, 10.5, 12), (47, 1091, 468, 9.6, 11), (53, 1091, 492, 7, 8), (58, 1089, 512, 6, 7), (61, 1088, 526, 7, 8.5), (62, 1087, 536, 9, 11))], (446, 520), per, 1.7, 11)
m.tubo('pe', [(*p(63, 1102, 541), 9 * K, 6 * K), (*p(63, 1092, 536), 13 * K, 11 * K), (*p(64, 1074, 538), 15 * K, 9.6 * K), (*p(65, 1058, 541), 15 * K, 7 * K)], creme, 11, (0, 1, 0), True, 1.3)
for a, X, r in ((55, 1052, 6), (66, 1046, 6.8), (76, 1052, 6)): elip(m, 'pe', p(a, X, 548 - r * .95), (r * K, r * .95 * K, r * 1.5 * K), creme, True, 8)
# ---- ponta do abdomen em escamas e cauda-cipo
def esc_(t): Y, a = R.Y(t.y), abs(t.x) / K; u = (Y - 396 - .55 * a) / 14; t.cor(VD); t.cor(LM, u % 2 < 1); t.cor(ESE, abs(u - np.round(u)) < .06); return t.img
m.tubo('quadril', [(*p(0, 1056, 392), 7 * K, 5 * K), (*p(0, 1054, 408), 11.5 * K, 6.4 * K), (*p(0, 1056, 424), 10 * K, 5.6 * K), (*p(0, 1059, 436), 5.6 * K, 3.4 * K), (*p(0, 1062, 449), 0, 0)], esc_, 9, (0, 0, 1), livre=True, dens=1.8, tampa=False)
C = SV([(0, 1084, 396), (-18, 1094, 406), (-46, 1106, 411), (-75, 1120, 403), (-104, 1140, 394), (-126, 1156, 400), (-137, 1165, 414)])
for o, a, b in (('cauda1', 0, 6), ('cauda2', 6, 12)): m.tubo(o, [(*p(*q), 3.4 * K, 3.4 * K) for q in C[a:b + 1]], lambda t: (t.cor(LM), t.cor(VD, t.n[..., 1] < -.2), t.img)[-1], 7, (0, 1, .2), livre=True, tampa=False)
elip(m, 'cauda2', p(-138, 1165, 416), (5.6 * K,) * 3, lima, False, 9)
def fo(t): q = t.x + 138 * K; t.cor(LM); t.cor(VD, q > 0); t.cor(CR, abs(q) < .018 * np.clip(1 - abs(R.Y(t.y) - 450) / 30, 0, 1)); return t.img
for lad in (1, -1): chapa(m, 'fita1', [[p(-138 + w * s, 1166 - 4 * (1 - abs(s)) * lad * min(1, w / 9), Y) for s in (-1, -.5, 0, .5, 1)] for Y, w in ((420, 1.5), (431, 13), (444, 20), (456, 18), (470, 9), (482, 3), (490, .4))], .8 * K, fo, (0, 0, lad), False, 1.8)
# ---- cabeca de louva-a-deus
def cara(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.55) | (X > 1084)); t.cor(VD, (Y < 244 + .7 * (8 - a)) & (a < 10)); return t.img
cranio(m, R, [(236, 1070, 1070, 0), (238.5, 1085, 1057, 12), (244, 1092, 1048.5, 18.5), (252, 1093, 1044, 21.5), (260, 1088, 1042, 19.5), (267, 1081, 1041.5, 14), (274, 1073, 1045, 9), (279, 1060, 1060, 0)], cara, 4.6)
for L, c in (([(8, 1049, 266, 5), (11, 1042, 273, 4.4), (10, 1040, 281, 3), (4, 1043, 289, 0)], creme), ([(12, 1062, 267, 5), (15, 1058, 275, 4.4), (13, 1055, 283, 3), (7, 1055, 290, 0)], creme), ([(16, 1080, 246, 7), (20, 1095, 245, 5), (24, 1110, 243, 0)], creme)): mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in L], c, .8, True, 7, 1.6)
fc_ = lambda c, s: (lambda t: (t.cor(c), t.cor(s, t.c < .5), t.img)[-1])
for L, g, P2, c in (([(0, 1046, 250, 1), (0, 1052, 236, 8), (0, 1066, 220, 9), (0, 1083, 197, .4)], (0, .5, 1), False, fc_(LM, LME)), ([(0, 1062, 238, 8), (0, 1084, 222, 9.5), (0, 1102, 204, 8), (0, 1122, 184, .4)], (0, .8, 1), False, fc_(VD, ES)), ([(6, 1052, 243, 3), (15, 1064, 236, 8), (25, 1080, 229, 7.5), (33, 1096, 220, .4)], (.4, .9, .5), True, fc_(LM, VD)), ([(8, 1068, 238, 7), (16, 1086, 230, 8.5), (20, 1104, 222, 6.5), (24, 1118, 215, .4)], (.8, .8, .2), True, fc_(VD, ES))): lamina(m, 'cabeca', [(*p(*q[:3]), max(q[3], 1.3) * K) for q in SV(L)], 2.6 * K, c, g, 2.4 * K, P2, 1.6)
A_ = SV([(8, 1052, 240), (11, 1052, 220), (16, 1057, 200), (25, 1070, 183)]); m.tubo('antena', [(*p(*q), 1.5 * K, 1.5 * K) for q in A_], lima, 5, (0, 0, 1), True, tampa=False); lamina(m, 'antena', [(*p(a, X, Y), w * K) for a, X, Y, w in SV([(24, 1069, 184, 1.4), (33, 1080, 175, 7), (43, 1092, 167, 6), (54, 1106, 160, .3)])], 2.4 * K, fc_(LM, LME), (-.3, .9, .6), 1.4 * K, True, 1.5)
# ---- movimento: em guarda, e estocada com as asas para tras
cs, fs = repouso(m); FE = lambda b=0.: aponta(m, 'E', (.78, -.52, .34), (.60, .22 + .04 * b, .76)); FD = lambda b=0.: aponta(m, 'D', (.80, -.58, -.10), (.92, .06 + .05 * b, .38)); firme = lambda b=0.: {**FE(b), **FD(b)}
def estoca(Z, pn):
    Z = {**Z, **firme()}
    arma = {**mira(m, {**pes((.10, 0, .10, 0), (.10, 0, -.36, 6)), 'baixa': .26, 'leva': -.10, 'quadril': (0, -26, 0), 'tronco': (-3, -26, 0), 'cabeca': (0, 46, 0)}, 'E', (.70, -.30, -.50), (-.10, .15, .98)), **FD(), **par('asa', 0, -14, 6), **par('asa2', 0, -10, 0)}
    bate = {**mira(m, {**pes((.10, 0, .66, 0), (.10, 0, -.52, 26)), 'baixa': .34, 'leva': .16, 'quadril': (4, 22, 0), 'tronco': (12, 26, 0), 'cabeca': (-14, -44, 0)}, 'E', (.12, .02, .99), (.02, .05, .99)), **aponta(m, 'D', (.80, .10, -.60), (.70, .50, -.50)), **par('asa', 0, 22, -6), **par('asa2', 0, 16, 0), 'cauda1': (10, 0, 0)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'baixa': .31, 'leva': -.13}), (.46, bate, 'bate'), (.66, {**bate, 'leva': .18}), (.86, {**Z, 'baixa': .12}), (1, Z))
cai_ = lambda f: min(1, max(0, (f - .12) / .22))
anima_bipede(m, (cs, fs), 'soco', 'joelho', passo=24, cenas=dict(ataque=estoca), troca=dict(espera=lambda f: firme(S(f)), andar=lambda f: {**FE(S(f, 2))}, queda=lambda f: {**aponta(m, 'E', (.74, -.56, .30), (.80, .10, .58)), 'cauda1': (30 * cai_(f), 0, 0), 'fita1': (40 * cai_(f), 0, 0), **par('asa', 0, 14 * cai_(f), 0)}, vitoria=lambda f: {**par('asa', 0, -14 * abs(S(f)), 8 * abs(S(f))), **mira(m, {}, 'E', (.55, .60, .40), (.10, .98, .15))}), tempos=dict(ataque=1.3), mexe={'asa': (0, 6, 3), 'asa2': (0, 7, 3), 'antena': (4, 0, 3), 'fita1': (6, 0, 4)})
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 32, 11 * K, 6.6 * K; OC, NO = rv.pousa(m, cara, 11.5 * K, R.p(0, 0, 256)[1], .016); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '1c7a2c', '4f9e34', '0c2412', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('verdestrama', OC, NO, KO, iris=[[70, 176, 70], [26, 118, 42], [10, 62, 26]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 12, .005)
CARAS = rv.caras(dict(abre=1.55, bravo=.45, pupila=.5, boca=0, sorriso=0), bravo=dict(bravo=1.2), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # mandibulas em gancho, sem boca
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
