"""423 Vespim, bebe Sombra (linha Vespardo): bolinha dentro de um abrigo creme de barra coral, com orelhas de gato, flecha verde-escura no alto, saco vinho de dobras embaixo, dois bambus em forma de presa que saem de nos verdes, rosto creme sem boca de olhos roxos grandes, dois pezinhos em bico e rabo trancado de ponta em losango.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=778)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni, vira
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
from canino_vivo import corpo, perna, olho_solto, plano, mecha, sem_espelho
from potro import casco
from voo import poli, molde, anima_voa
from preguica import Peles, SV
import rosto_vivo as rv
from tiras import *
_CR, _VI, _VE, _NO, _BA, _CO = ('feefd9', 'dcb494'), ('86245a', '4e143a'), ('294d47', '1a332f'), ('86e8a0', '4a9c62'), ('fbd070', 'c48a4c'), ('faa584', 'c87a5c')
creme, vinho, verde, nov, bambu, coral = (dupla(*c) for c in (_CR, _VI, _VE, _NO, _BA, _CO)); CR, CRE, VI, VIE, VE, VEE, CO, COE = map(c1, (*_CR, *_VI, *_VE, *_CO))
R = Regua(.0028, 1085, 449); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); I = np.interp; m = Mascote('Vespim', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
quadrupede(m, p(0, 1140, 370), p(0, 1100, 370), p(0, 1078, 372), p(56, 1026, 396), p(60, 1022, 414), p(62, 1018, 428), p(56, 1150, 396), p(58, 1151, 414), p(59, 1152, 428))
m.osso('orelha', 'cabeca', p(86, 1032, 290), True); m.osso('cauda1', 'quadril', p(0, 1186, 316)); m.osso('cauda2', 'cauda1', p(0, 1219, 274))
# ---- bola inteira: abrigo creme, rosto e saco vinho na mesma pele
YT = [215, 219, 228, 243, 262, 285, 310, 340, 370, 395, 415, 428, 436, 439]; FT = [1070, 1042, 1016, 990, 971, 958, 951, 948, 950, 958, 969, 988, 1025, 1065]; BT = [1092, 1108, 1130, 1152, 1169, 1184, 1195, 1205, 1207, 1201, 1186, 1160, 1120, 1080]; WT = [0, 28, 50, 72, 92, 106, 114, 118, 117, 111, 99, 80, 46, 0]
v_ = lambda T, Y: float(I(Y, YT, T))
def S_(g, Y, h=0.): f, b, w = v_(FT, Y), v_(BT, Y), v_(WT, Y); return (w + h) * np.sin(g), (f + b) / 2 - ((b - f) / 2 + h) * np.cos(g), Y
BRI = lambda a: 316 + .0043 * abs(a) ** 2 + .03 * abs(a)      # beira do capuz vista de frente
BAX, BAY = (1050, 1080, 1130, 1182), (346, 322, 309, 316)
def pel(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; e = t.n[..., 1] < -.55; fr = X < 1050; t.cor(VI); g = poli(X, Y, [(1040, 434), (1176, 392), (1204, 402), (1150, 440)]) | poli(X, Y, [(1040, 432), (1182, 322), (1150, 322), (1062, 350)]); t.cor(VIE, e | g & ~fr); b = np.where(fr, BRI(a), I(X, BAX, BAY)); c = Y < b; t.cor(CR, c); t.cor(CRE, c & (X > 1120) & (Y > 284 - .3 * (X - 1120))); t.cor(CO, c & (Y > b - np.where(fr, 17, 13)))
    r = fr & (Y > b) & (Y < 437 - .74 * a); t.cor(CR, r); t.cor(CRE, r & ((Y < b + 6) | (abs(a - (410 - Y) * .52) < 1.2) & (Y > 372) | (a < .8) & (Y < 372))); s = (X < 1086) & (Y < 303); t.cor(VE, s & np.where((X > 1012) & (Y < 247), a < 19 + 7 * ((X > 1030) & (X < 1046)), a < 27 * (303 - Y) / 56)); return t.img
YS = [215, 217, 221, 229, 241, 256, 272, 290, 308, 324, 340, 356, 372, 388, 402, 415, 425, 433, 438, 439]; th = np.linspace(-np.pi, np.pi, 33); G = np.array([[p(*S_(g, Y)) for g in th] for Y in YS]); Xs = R.X(G[..., 2]); a_, b_ = degrau(Xs, 1050, 1092), degrau(Xs, 1106, 1146); W = np.stack([1 - a_, a_ * (1 - b_), a_ * b_], -1)
for i in range(0, 32, 4): couro(m, ['cabeca', 'tronco', 'quadril'], G[:, i:i + 5], W[:, i:i + 5], pel, 2.4, tuple(p(0, 1080, 350))); m.pecas[-1].update(par=False, livre=True)
# ---- beira do capuz saltada
gg = np.linspace(-1.12, 1.12, 19); L = []
for d, h in ((-19, 1.), (-12, 4.5), (-5, 8), (0, 9.5), (3, 7)): L.append([p(*S_(g, BRI(v_(WT, 340) * np.sin(g)) + d, h * np.cos(g * .95) + 1.)) for g in gg])
chapa(m, 'cabeca', L, 3 * K, lambda t: (t.cor(CO), t.cor(COE, t.r > .93), t.img)[-1], (0, .3, 1), False, 2.4)
# ---- orelhas de gato
def ore(t): c = abs(t.c * 2 - 1); t.cor(CR); q = (t.c > .50) & (t.c < .50 + .46 * (1 - .4 * t.r)) & (t.r > .06); t.cor(CRE, q); return t.img
def base(f): q = SV([(57, 1040, 247), (65, 1004, 276), (86, 1008, 306), (104, 1044, 328)], 4); i = f * (len(q) - 1); j = int(min(i, len(q) - 2)); return q[j] * (1 - i + j) + q[j + 1] * (i - j)
TI = np.array((116, 1074, 231.)); GO = [[p(*(base(f) * (1 - r) + TI * r + np.array((0, -7 * np.sin(np.pi * f), 0)) * np.sin(np.pi * r))) for f in np.linspace(0, 1, 9)] for r in (0, .2, .42, .64, .84, .985)]; chapa(m, 'orelha', GO, 4 * K, ore, (.2, .2, 1), True, 2.4); forro(m, 'orelha', np.array(GO), (.2, .2, 1), 5.4 * K, creme, True)
# ---- bambus e nos
def solo(X, Y, h): f, b, w = v_(FT, Y), v_(BT, Y), v_(WT, Y); return (w + h) * np.sqrt(max(0, 1 - ((X - (f + b) / 2) / ((b - f) / 2 + h)) ** 2)), X, Y
M.fio('cabeca', SV([(121, 1052, 344), (112, 1026, 372), (90, 1000, 402), (66, 982, 422), (44, 972, 434)], 2), I(range(9), (0, 3, 6, 8), (8, 7.4, 4.6, .4)), bambu, True, 9); M.no('cabeca', (108, 1021, 377), uni(V(.5, 1, -.8)), 8.4, bambu, True, 1)
M.fio('cabeca', [solo(X, Y, 3.) for X, Y in ((1054, 343), (1070, 329), (1085, 321), (1096, 317))], 6.8, bambu, True, 8); M.fio('tronco', [solo(X, Y, 3.) for X, Y in ((1088, 320), (1105, 314), (1130, 309), (1152, 310), (1170, 312), (1186, 315), (1196, 316), (1199.5, 316))], 7, bambu, True, 8); M.no('tronco', solo(1130, 309, 3.), (0, 0, 1), 8.2, bambu, True, 1)
M.no('cabeca', (121, 1051, 345), uni(V(.2, 1, -.9)), 13, nov, True, 2, .8); M.no('quadril', (0, 1196, 316), (1, 0, 0), 12, nov, False, 3, .9)
# ---- pezinhos em bico (os de tras, vinho, ficam escondidos sob a bola)
for os_, c, X, cor in ((('braco', 'antebraco', 'mao'), 58, 1018, creme), (('coxa', 'canela', 'pe'), 54, 1150, vinho)): perna(m, R, os_, [(a * K, x, Y, u * K, v * K) for a, x, Y, u, v in ((c, X + 6, 404, 12, 13), (c + 1, X + 4, 418, 14, 15), (c + 3, X, 430, 13, 13), (c + 6, X - 4, 441, 9, 9), (c + 8, X - 6, 449, 3, 3))], (412, 424), cor, 1.8, 8)
# ---- rabo
M.tranca('cauda1', SV([(0, 1196, 318), (0, 1206, 322), (0, 1213, 312), (0, 1217, 296), (0, 1219, 280)], 3), 9, (verde, nov), 5); M.no('cauda2', (0, 1219, 271), (0, 1, 0), 10.6, nov, False, 2, .8)
D = lambda X, Y: ((X - 1229) * .8, X, Y); mix = lambda a, b, f: tuple(np.array(a) * (1 - f) + np.array(b) * f)
def los(t): t.cor(CR); t.cor(CO, t.c < .24); t.cor(CRE, t.c > .9); q = (t.r > .20) & (t.r < .82) & (abs(t.c - .5) < .27); t.cor(VE, q); return t.img
chapa(m, 'cauda2', [[p(*mix(a, b, c)) for c in (0, .25, .5, .75, 1)] for a, b in ((D(1213, 264), D(1226, 264)), (D(1207, 241), D(1240, 247)), (D(1201, 219), D(1258, 230)), (D(1218, 199), D(1256, 206)), (D(1236, 180), D(1254, 184)), (D(1253, 160), D(1254, 161)))], 4 * K, los, (.8, 0, .6), False, 2.6)
# ---- movimento
anima_quadrupede(m, 14, bote='mordida', nuca=.25, queda='lado', marcha='trote', deitado={'quadril': (0, 0, 64), 'cabeca': (-8, 0, 6)}, mexe={'orelha': (5, 0, 3), 'cauda1': (3, 7, 0), 'cauda2': (6, 9, 0)}, tempos=dict(espera=2.2, andar=.65, ataque=1.1))
rv.separa_forro(m); rv.margem(m); ge = float(np.arcsin(38 / v_(WT, 363))); s3 = lambda g, Y: V(*p(*S_(g, Y))); OC = s3(ge, 363); NO = uni(np.cross(s3(ge + .15, 363) - s3(ge - .15, 363), s3(ge, 352) - s3(ge, 374))); print('olho', OC, NO); NO = uni(NO * V(.85, .4, 1.1)); OC = OC + NO * 1.2 * K; A, B, GIRO = 28 * K, 19 * K, 32
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'c04cc4', _CR[0], '1a0e18', (-.018, .0012, .0024, .0034, .0040))
MED = rv.medidas('vespim', OC, NO, KO, iris=[[232, 140, 232], [190, 66, 192], [112, 26, 116]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 20, .0040)
CARAS = rv.caras(dict(abre=2., bravo=.7, pupila=.6, boca=0, sorriso=0), feliz=dict(bravo=0), bravo=dict(bravo=1.4, abre=1.7), assustado=dict(abre=2.3, bravo=0, pupila=.45), triste=dict(bravo=0), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # a arte nao tem boca
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
