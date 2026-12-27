"""267 Cernebravio, adulto: cervo de carga com juba de labareda, mascara e couraca de carvalho, galhada com folhas, tenda verde nas costas armada em galhos, cascos enormes com polaina de musgo e tres fitas com bolotas. A ficha mostra a boca aberta no rugido: o maxilar abre.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=898)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from canino_vivo import corpo, perna
from voo import poli, molde, anima_voa
import rosto_vivo as rv
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
from potro import casco
_MA, _OU, _VD, _OL, _CS, _NZ, _BO = ('96301f', '5a1a16'), ('f09a3a', 'b4641e'), ('4b5c28', '303e1a'), ('94982c', '646a1c'), ('5c463e', '3c2c28'), ('5e4640', '40302c'), ('b06c22', '7a4614')
mar, ouro, verde, olv, casc, bol = (dupla(*c) for c in (_MA, _OU, _VD, _OL, _CS, _BO)); MA, MAE, OU, OUE, VD, VDE, OL, OLE, NZ, NZE, BO, BOE, TINTA, LG = map(c1, (*_MA, *_OU, *_VD, *_OL, *_NZ, *_BO, '1c0c0e', 'c4484a'))
R = Regua(.0070, 1135, 442); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Cernebravio', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
quadrupede(m, p(0, 1222, 300), p(0, 1130, 300), p(0, 1072, 268), p(36, 1088, 308), p(41, 1085, 352), p(42.5, 1079, 404), p(30, 1224, 312), p(35, 1244, 362), p(38, 1250, 406))
m.osso('queixo', 'cabeca', p(0, 1036, 262)); m.osso('tenda', 'tronco', p(0, 1165, 262))
for i, (a, Y) in enumerate(((0, 268), (13, 276), (-13, 284))): m.osso(f'fita{i + 1}', 'quadril', p(a * .5, 1256, Y))
# ---- corpo de uma pele so
def couro_(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(MA); t.cor(MAE, (t.n[..., 1] < -.45) | (Y > 318 + .25 * (X - 1130)) & (X < 1200)); s = X + .75 * (Y - 300); t.cor(OU, (Y > 296) & (Y < 338) & (X > 1120) & (X < 1186) & ((abs(s - 1146) < 4 * np.clip((338 - Y) / 30, 0, 1)) | (abs(s - 1166) < 4 * np.clip((334 - Y) / 30, 0, 1)) | (abs(s - 1184) < 3 * np.clip((326 - Y) / 24, 0, 1)))); return t.img
corpo(m, R, [(1252, 294, 1252, 294, 0), (1247, 278, 1248, 312, 15 * K), (1230, 270, 1230, 330, 28 * K), (1200, 268, 1196, 338, 32 * K), (1165, 262, 1160, 344, 33 * K), (1130, 254, 1125, 351, 38 * K), (1100, 242, 1092, 353, 42 * K), (1076, 232, 1064, 334, 37 * K), (1060, 225, 1048, 300, 28 * K), (1046, 224, 1038, 272, 19 * K), (1038, 246, 1038, 246, 0)], (2.4, 3.8), (6.2, 8.4), couro_, 1.5)
# ---- cabeca comprida de cervo, com o maxilar separado
HX, HW, HT, HB = (1066, 1064, 1052, 1040, 1028, 1017, 1008, 1000, 993, 989, 987), (0, 15, 21, 22, 20.5, 16.5, 13, 11, 9.6, 6.5, 0), (240, 222, 216, 217, 223, 233, 244, 253, 260, 264, 268), (242, 264, 270, 270, 268, 267, 268, 270, 273, 274, 270)
MSK = [(-1, 213), (25, 213), (27, 226), (19, 236), (9, 238), (6.5, 252), (3, 258), (0, 263), (-1, 263)]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MA); t.cor(MAE, (t.n[..., 1] < -.4) | (X > 1046)); w = np.clip((X - 990) / 50, 0, 1); t.cor(OU, (t.n[..., 1] > -.15) & (a < np.interp(X, (999, 1003, 1010, 1018, 1026, 1040), (0, 2.4, 5, 5.5, 13, 16)))); n = X < 1001 + .15 * a; t.cor(NZ, n); t.cor(NZE, n & (t.n[..., 1] < -.3)); t.cor(TINTA, ((X - 993) / 2.6) ** 2 + ((Y - 265 + .3 * (X - 993)) / 1.7) ** 2 < 1); t.cor(TINTA, (Y > np.interp(X, HX[::-1], HB[::-1]) - 1.4) & (X < 1034)); return t.img
molde(m, 'cabeca', [[p(w * abs(np.sin(q)) ** (.8 if X < 1020 else 1), X, (yt + yb) / 2 - (yb - yt) / 2 * np.cos(q)) for q in np.radians(np.linspace(0, 180, 15))] for X, w, yt, yb in zip(HX, HW, HT, HB)], cara, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def queix(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(MA); t.cor(MAE, t.n[..., 1] < -.4); t.cor(NZ, X < 1004); t.cor(c1('6e2026'), t.n[..., 1] > .85); t.cor(LG, (t.n[..., 1] > .85) & (abs(t.x) < 4.6 * K) & (X > 996) & (X < 1026)); return t.img
molde(m, 'queixo', [[p(w * abs(np.sin(q)) ** .6, X, (yt + yb) / 2 - (yb - yt) / 2 * np.cos(q)) for q in np.radians(np.linspace(0, 180, 11))] for X, w, yt, yb in ((1044, 0, 266, 268), (1042, 14, 260, 275), (1028, 14.5, 263, 276), (1014, 11, 264.5, 276), (1002, 8.6, 267, 278), (994, 6.4, 270.5, 279), (991, 0, 274.5, 276))], queix, 2.6); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- folhas de carvalho, tufos e galhos
def lob(f, W): return W * (np.sin(np.pi * min(1, f * .93 + .05)) ** .6) * (.70 + .38 * np.cos(2 * np.pi * (3 * f - .10)))
def carvalho(o, a, b, W, cor, sombra, olha, par=True, curva=0., esp=2.4, n=13, veio=True):
    """Folha de carvalho de tres lobulos, de a ate b, com a face para olha."""
    a, b, q = V(*p(*a)), V(*p(*b)), uni(V(*olha)); L = np.linalg.norm(b - a); C_, S_ = c1(cor), c1(sombra)
    def f(t): t.cor(C_); t.cor(S_, (abs(t.c - .5) < .035) & (t.r < .85) if veio else t.r < 0); return t.img
    G = lamina(m, o, [(*(a + (b - a) * h + q * curva * L * np.sin(np.pi * h)), max(.6, lob(h, W)) * K) for h in np.linspace(0, 1, n)], esp * K, f, tuple(q), .004, par, 1.8); return G
def tufo(o, L, cor, ach=.5, par=None, frente=(1, 0, 0), n=6, v=2):
    """Mecha: pontos (a, X, Y, raio); a ultima fecha em ponta."""
    Q = SV(L, v); P = np.array([p(*q[:3]) for q in Q]); r = np.maximum(Q[:, 3], 0) * K; r[-1] = 0; par = L[-1][0] > 0 if par is None else par; m.tubo(o, [(*x, w, w * ach) for x, w in zip(P, r)], cor, n, frente, par, 1.2, tampa=False, livre=not par)
def galho(o, L, par=True, n=7, cor=None): Q = SV(L, 2); fio(m, o, [p(*q[:3]) for q in Q], np.maximum(Q[:, 3], .15) * K, cor or ouro, par, n)
juba = lambda t: (t.cor(MA), t.cor(MAE, (t.v < .22) | (t.n[..., 1] < -.35)), t.img)[-1]
# ---- mascara de carvalho: crista, sobrancelhas e folhas da bochecha
G = carvalho('cabeca', (0, 1021, 230), (0, 1030, 166), 18, *_OU, (0, .25, 1), False, .06, 3.4, 15)
for L, w in (([(20, 1030, 243), (32, 1036, 240), (47, 1042, 229)], 5.4), ([(20, 1027, 250), (33, 1036, 250), (50, 1046, 242)], 5.4), ([(19, 1026, 257), (30, 1036, 260), (44, 1045, 257)], 4.8)): lamina(m, 'cabeca', [(*p(*q[:3]), q[3] * w * K) for q in SV([(*q, h) for q, h in zip(L, (.55, 1, .05))], 2)], 2.6 * K, ouro, (.35, .1, 1), .006, True, 1.8)
lamina(m, 'cabeca', [(*p(*q[:3]), q[3] * K) for q in SV([(5, 1008.5, 242, 1), (11, 1010, 235.5, 2.2), (19, 1016, 230, 3), (28, 1028, 222, .4)], 2)], 2.2 * K, ouro, (.3, .5, 1), .004, True, 1.8)
tufo('cabeca', [(17, 1040, 222, 5), (26, 1044, 212, 6), (36, 1050, 199, 0)], lambda t: (t.cor(OU), t.cor(MAE, (t.n[..., 2] > .35) & (t.v > .2) & (t.v < .75)), t.img)[-1], .45, frente=(0, 0, 1), n=8)
# ---- galhada com folhas
galho('cabeca', [(17, 1030, 229, 5), (28, 1036, 222, 5.4), (45, 1052, 214, 4.6), (59, 1068, 205, 4), (67, 1080, 190, 3.2), (69, 1084, 172, 1.6)], n=8); elip(m, 'cabeca', p(26, 1030, 226), (6.4 * K, 6.4 * K, 6 * K), ouro, True, 9)
galho('cabeca', [(56, 1065, 207, 3.4), (68, 1070, 209, 3), (78, 1078, 200, 1.4)]); galho('cabeca', [(40, 1048, 215, 3), (42, 1044, 204, 0)])
carvalho('cabeca', (66, 1080, 188), (50, 1088, 148), 12, *_OL, (-.1, .2, 1), True, .10); carvalho('cabeca', (76, 1076, 203), (86, 1090, 166), 9.5, *_OL, (.2, .1, 1), True, .06); carvalho('cabeca', (72, 1072, 208), (92, 1078, 205), 7, *_OL, (.2, .5, 1), True, .05, n=11)
# ---- juba de labareda
for L in ([(0, 1040, 222, 8), (0, 1046, 196, 9), (0, 1066, 158, 0)], [(0, 1056, 222, 11), (0, 1070, 196, 11), (0, 1098, 170, 0)], [(0, 1074, 230, 12), (0, 1092, 208, 11), (0, 1124, 190, 0)]): tufo('cabeca', L, juba, .8, n=7)
for L in ([(8, 1036, 222, 7), (12, 1040, 202, 7), (17, 1056, 172, 0)], [(12, 1050, 222, 9), (19, 1062, 200, 9), (27, 1088, 180, 0)], [(16, 1064, 230, 11), (27, 1084, 212, 10), (38, 1112, 200, 0)], [(17, 1056, 240, 11), (33, 1074, 232, 11), (54, 1100, 226, 0)], [(18, 1052, 250, 11), (38, 1064, 246, 10), (66, 1078, 238, 0)], [(24, 1066, 256, 13), (42, 1082, 254, 11), (60, 1102, 262, 0)],
          [(19, 1050, 262, 11), (38, 1056, 272, 11), (55, 1066, 286, 0)], [(26, 1064, 276, 13), (40, 1076, 288, 12), (46, 1090, 314, 0)], [(18, 1044, 274, 10), (31, 1044, 294, 11), (37, 1052, 324, 0)], [(24, 1058, 300, 11), (31, 1058, 320, 10), (27, 1068, 350, 0)]): tufo('cabeca' if L[0][2] < 270 else 'tronco', L, juba, .62, n=6)
# ---- peito de folhas de ouro em V
def peito(t): t.cor(OU); q = (t.r * 3.4 - .9 * abs(2 * t.c - 1)) % 1; t.cor(OUE, (q < .16) & (t.r > .08)); return t.img
for Y0, Y1, w, X0, X1 in ((336, 376, 21, 1044, 1060), (310, 354, 29, 1036, 1046), (282, 330, 32, 1031, 1036)):      # tres babados de folha, o de cima por fora
    chapa(m, 'tronco', [[p(w * s * (1 - .12 * r), X0 + (X1 - X0) * r * (1 - abs(s)) + 13 * abs(s) ** 1.6, Y0 + 3 * abs(s) + r * ((Y1 - Y0) * (1 - .62 * abs(s)) - 7 * (i % 2))) for i, s in enumerate(np.linspace(-1, 1, 9))] for r in (0, .35, .7, 1)], 5 * K, peito, (0, 0, 1), False, 1.8)
for L in ([(12, 1038, 278, 7), (20, 1033, 296, 7), (27, 1036, 322, 0)], [(26, 1044, 292, 7), (34, 1043, 312, 7), (32, 1052, 340, 0)]): tufo('tronco', L, ouro, .5)
# ---- pernas: coxa de pelo, couraca de galho, polaina de musgo e casco
pe_ = lambda t: (t.cor(MA), t.cor(MAE, (t.n[..., 0] * np.sign(t.x) < -.35) | (t.n[..., 1] < -.5)), t.img)[-1]
def membro(os_, L, J): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, pe_, 1.5, 12)
membro(('braco', 'antebraco', 'mao'), [(32, 1092, 288, 15, 20), (38, 1090, 308, 19, 23), (41, 1088, 332, 17, 19), (42, 1086, 356, 14, 16), (42.5, 1083, 378, 14.5, 16), (42.5, 1080, 398, 17, 19), (42.5, 1078, 414, 20, 22)], (352, 402)); membro(('coxa', 'canela', 'pe'), [(20, 1218, 284, 17, 24), (27, 1222, 304, 21, 28), (32, 1229, 330, 17, 22), (35, 1241, 352, 12, 14), (36.5, 1250, 368, 9.5, 11), (37.5, 1251, 386, 8.8, 9.5), (38, 1251, 402, 11, 12), (38, 1250, 416, 15, 16)], (356, 402))
casc_ = lambda t: (casc(t), t.cor(c1('3c2c28'), abs(abs((t.u + .5) % 1 - .5) - .085) < .006), t.img)[-1]
casco(m, R, 'mao', 42.5 * K, 1078, 410, 442, (32 * K, 34 * K), casc_, 3 * K); casco(m, R, 'pe', 38 * K, 1250, 414, 442, (22 * K, 23 * K), casc_, 2 * K)
def polaina(o, a, X, Y0, Y1, r0, r1, n=9, pr=1.06):
    g = np.radians(np.linspace(0, 360, 2 * n + 1)); z = np.array([1. if i % 2 else 0. for i in range(2 * n + 1)]); f = lambda u: [p(a + (r0 + (r1 - r0) * h) * np.sin(x), X - pr * (r0 + (r1 - r0) * h) * np.cos(x), Y0 + (Y1 - Y0) * h) for x, k in zip(g, z) for h in (u * (.66 + .34 * k),)]; P = [f(u) for u in (0, .4, .75, 1)]
    P += [[p(a + (r0 - 3) * np.sin(x), X - pr * (r0 - 3) * np.cos(x), Y0 + 8) for x in g]]; m.pecas.append(dict(osso=o, P=np.array(P), n=2 * n, pinta=lambda t: (t.cor(OL), t.cor(OLE, t.n[..., 1] < -.2), t.img)[-1], par=True, dens=1.3, tampa=False, livre=False))
polaina('mao', 42.5, 1078, 390, 424, 16, 34); polaina('pe', 38, 1251, 396, 425, 9.5, 24, 8)
tufo('canela', [(35, 1248, 362, 6), (36, 1258, 358, 5), (37, 1264, 346, 0)], juba, .6, n=6)
cil = lambda a, X, r, g, Y, pr=1.1: p(a + r * np.sin(np.radians(g)), X - pr * r * np.cos(np.radians(g)), Y)
def coura(t): t.cor(OU); t.cor(OUE, (t.beira < .012) | (abs(t.c - .5) < .02) & (t.r > .25)); return t.img
GR = np.linspace(-78, 100, 9)
chapa(m, 'antebraco', [[cil(42, X, r + 1.5 * np.cos(np.radians(2 * g)), g * k, Y + d) for g, d in zip(GR, D_)] for Y, X, r, k, D_ in ((332, 1087, 21, 1.02, (8, 0, -4, 2, 8, 2, -5, 0, 8)), (344, 1086, 22, 1.06, (8, 2, -2, 0, 3, 0, -2, 3, 10)), (357, 1085, 18.5, .80, (4, 2, 0, 0, 0, 0, 0, 2, 5)), (374, 1083, 18.5, .72, (0,) * 9), (390, 1081, 21, .84, (3, 0, -5, 0, 5, 0, -5, 0, 3)), (398, 1080, 24, .92, (8, 0, -12, 0, 10, 0, -12, 0, 8)))], 3.4 * K, coura, (.35, 0, 1), True, 1.8)
def ombro_(t): t.cor(OU); t.cor(OUE, (t.c > .70 - .25 * t.r) | (abs(t.c - .16 - .16 * t.r) < .035) & (t.r > .2) | (t.r > .93)); return t.img
chapa(m, 'braco', [[p(*q) for q in L] for L in ([(70, 1086, 258), (70.4, 1087, 258), (70.8, 1088, 258), (71, 1089, 258)], [(61, 1074, 284), (67, 1078, 281), (70, 1086, 281), (67, 1096, 284)], [(48, 1064, 303), (60, 1064, 301), (68, 1078, 300), (68, 1098, 301)], [(38, 1060, 316), (54, 1058, 320), (68, 1072, 322), (69, 1098, 316)], [(42, 1062, 330), (53, 1059, 338), (68, 1074, 336), (69, 1094, 330)])], 4 * K, ombro_, (.7, .1, .8), True, 1.8)
tufo('antebraco', [(52, 1092, 334, 9), (57, 1108, 338, 9), (55, 1122, 364, 0)], ouro, .5, n=7)
# ---- tenda: varas de galho, pano verde e folha de ouro
galho('tenda', [(50, 1092, 300, 6), (51, 1098, 284, 6.4), (50, 1118, 266, 6), (46, 1146, 256, 5.4), (36, 1176, 258, 5), (20, 1198, 270, 4.6), (7, 1210, 278, 4)], n=8); galho('tenda', [(48, 1096, 286, 5), (43, 1102, 258, 4.4), (38, 1106, 230, 3.6), (33, 1110, 206, 2.6)]); galho('tenda', [(6, 1208, 278, 4.6), (22, 1226, 266, 4.4), (38, 1240, 246, 3.8), (52, 1250, 220, 2.6)])
elip(m, 'tenda', p(50, 1093, 299), (7.5 * K,) * 3, ouro, True, 9); elip(m, 'tenda', p(0, 1210, 279), (10 * K,) * 3, ouro, False, 10); elip(m, 'tenda', p(52, 1250, 220), (4.6 * K,) * 3, ouro, True, 8); elip(m, 'tenda', p(0, 1180, 150), (8.6 * K,) * 3, ouro, False, 12)
FOL = lambda X, Y, x0, y0, x1, y1, W: (lambda u, v: (u > 0) & (u < 1) & (abs(v) < W * np.sin(np.pi * np.clip(u * .93 + .05, 0, 1)) ** .6 * (.68 + .40 * np.cos(2 * np.pi * (3 * u - .10)))))(((X - x0) * (x1 - x0) + (Y - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), ((X - x0) * (y1 - y0) - (Y - y0) * (x1 - x0)) / np.hypot(x1 - x0, y1 - y0))
def lona(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(VD); t.cor(VDE, (abs((t.c * 9) % 3 - 1.5) > 1.45) | (t.r > .88)); t.cor(OU, FOL(X, Y, 1156, 249, 1184, 176, 25) | (abs(X - 1156 + .5 * (Y - 249)) < 1.8) & (Y > 242) & (Y < 254)); t.cor(OUE, (abs((X - 1156) * -73 - (Y - 249) * 28) / 78 < .9) & (Y > 188) & (Y < 248)); return t.img
def lona2(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(VD); t.cor(VDE, t.r > .90); t.cor(OU, FOL(a, Y, 0, 258, 0, 170, 26)); t.cor(OUE, (a < .9) & (Y > 182) & (Y < 256)); return t.img
AP = V(0, 1180, 156); leque_ = lambda B, f: [[p(*(AP * (1 - r) + V(*q) * r + V(*f) * np.sin(np.pi * r))) for q in B] for r in (.02, .27, .52, .77, 1)]
chapa(m, 'tenda', leque_([(0, 1108, 214), (18, 1108, 211), (33, 1110, 206), (39, 1105, 232), (46, 1108, 262), (47, 1140, 255), (36, 1174, 257), (20, 1197, 268), (13, 1211, 274), (25, 1228, 262), (39, 1241, 244), (52, 1250, 220)], (0, 0, 7)), 2.2 * K, lona, (1, .5, 0), True, 1.7)
chapa(m, 'tenda', leque_([(52 * q, 1250 - 26 * (1 - abs(q)), 220 + 48 * (1 - abs(q))) for q in np.linspace(-1, 1, 9)], (0, 0, 3)), 2.2 * K, lona2, (0, .4, -1), False, 1.7)
galho('tenda', [(0, 1180, 156, 1.6), (18, 1144, 184, 1.8), (33, 1110, 206, 2.2)], n=6); galho('tenda', [(0, 1180, 156, 1.6), (28, 1217, 190, 1.8), (52, 1250, 220, 2.2)], n=6)
carvalho('tenda', (44, 1104, 262), (50, 1122, 226), 10, *_OL, (1, .1, .5), True, .05); carvalho('tenda', (52, 1250, 219), (46, 1254, 186), 9.5, *_OL, (.6, 0, -.8), True, .05); carvalho('tenda', (53, 1252, 220), (70, 1268, 200), 8, *_OL, (.7, .3, -.7), True, .05, n=11)
# ---- garupa de ouro, no e fitas com bolotas
for L in ([(14, 1236, 280, 6), (24, 1244, 290, 6), (30, 1252, 312, 0)], [(26, 1216, 284, 6), (32, 1230, 294, 6), (34, 1240, 314, 0)]): tufo('quadril', L, ouro, .5)
no_bola(m, 'quadril', p(0, 1254, 277), 11 * K, *_MA, (0, .1, -1), False, .9)
def fit(t): t.cor(MA); t.cor(MAE, t.r > .80); w = (t.c * 4.2) % 1; t.cor(OU, (((w - .5) / .24) ** 2 + ((t.r - .5) / .24) ** 2 < 1) & (t.c > .12) & (t.c < .95)); return t.img
for i, (a, L) in enumerate(((0, [(1256, 270), (1276, 256), (1292, 232), (1310, 218), (1330, 222)]), (13, [(1257, 276), (1276, 276), (1294, 262), (1312, 256), (1331, 264)]), (-13, [(1256, 282), (1274, 296), (1292, 302), (1310, 298), (1328, 304)]))):
    o = f'fita{i + 1}'; Q = SV([(a * min(1, .5 + j * .35), *q) for j, q in enumerate(L)], 2); P = np.array([p(*q) for q in Q]); T = uni(np.gradient(P, axis=0)); N_ = V(.86, .1, -.50); L_ = uni(np.cross(T, N_)); L_ = L_ * np.sign(L_[:, 1:2]); n = len(Q); W = np.interp(np.linspace(0, 1, n), (0, .2, .6, .9, 1), (3, 7, 9, 5, 1.6)); G = chapa(m, o, [[P[k] + L_[k] * W[k] * s * K for k in range(n)] for s in (1, 0, -1)], 2 * K, fit, tuple(N_), False, 1.8); forro(m, o, G, tuple(N_), 3.4 * K, fit, False)
    e = Q[-1]; m.tubo(o, [(*p(e[0], e[1] + d, e[2] + y), r * K, r * K) for d, y, r in ((0, 0, 1.6), (1, 5, 2), (1, 7, 7), (1, 11, 11), (1, 16, 11.6), (1, 17, 9))], bol, 10, (1, 0, 0), livre=True, tampa=False, tang=[(0, -1, 0)] * 6); m.tubo(o, [(*p(e[0], e[1] + 1, e[2] + y), r * K, r * K) for y, r in ((15, 9.6), (22, 9.4), (29, 7), (34, 3), (38, 0))], ouro, 10, (1, 0, 0), livre=True, tampa=False, tang=[(0, -1, 0)] * 5)
# ---- movimento: empina e crava os cascos
anima_quadrupede(m, 15, nuca=.45, queda='barriga', marcha='passo', deitado={**par('braco', -78, 0, 12), **par('antebraco', -6), **par('mao', 10), **par('coxa', 74, 0, 12), **par('canela', 6), **par('pe', 12), 'cabeca': (4, 8, 4)}, mexe={'tenda': (1, 0, 1), 'fita1': (5, 6, 0), 'fita2': (5, 7, 0), 'fita3': (5, -7, 0)}, tempos=dict(espera=2.8, andar=1.1, ataque=1.4))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 20, 8.4 * K, 5. * K
OC = V(*p(15.4, 1014.5, 243)); NO = uni(V(.80, .12, .62))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'fffaf0', _MA[1], '1c0c0e', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('cernebravio', OC, NO, KO, iris=[[214, 214, 96], [170, 172, 44], [110, 114, 22]], longe=6.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 4, .0030)
CARAS = rv.caras(dict(abre=1.5, bravo=.8, pupila=.45, boca=0, sorriso=0), animado=dict(abre=1.9, boca=.4), bravo=dict(abre=1.4, bravo=1.1, boca=1.), assustado=dict(abre=2.3, pupila=.35, boca=.6), feliz=dict(boca=0), piscadinha=dict(boca=0), triste=dict(boca=0), desconfiado=dict(boca=0), dormindo=dict(arco=.3, boca=0), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
