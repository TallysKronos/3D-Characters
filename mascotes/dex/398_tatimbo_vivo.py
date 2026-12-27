"""398 Tatimbo, crianca Terra (linha Trancoura): tatu de manta. Carapaca de pano azul em duas camadas, com beira creme desfiada, escadinhas vinho e verde e uma aba solta atras; tiras creme com nos verdes, cabeca comprida de placa azul em faixas, orelhas grandes (a esquerda dobrada), corpo vinho em gomos e rabo de aneis com pincel. A arte so mostra a boca fechada: nao tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=823.5)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from potro import casco
from voo import poli, molde
from preguica import Peles, Rosto, SV
import rosto_vivo as rv
from tiras import *
from preguica import Casca
from recifer import segura_rosto
from canino_vivo import corpo, perna
_AZ, _VI, _CR, _VE = ('3a3c98', '272868'), ('9c2450', '6c1638'), ('fbe4c0', 'd6b48e'), ('48c898', '2a9470')
azul, vinho, creme, verde = (dupla(*c) for c in (_AZ, _VI, _CR, _VE)); AZ, AZE, VI, VIE, CR, CRE, VE, VEE, TINTA = map(c1, (*_AZ, *_VI, *_CR, *_VE, '1c0c1c'))
R = Regua(.0052, 1120, 415); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Tatimbo', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
quadrupede(m, p(0, 1185, 318), p(0, 1100, 312), p(0, 1022, 326), p(54, 1058, 330), p(57, 1060, 362), p(57, 1050, 394), p(54, 1182, 334), p(57, 1180, 364), p(57, 1176, 394))
m.osso('orelha', 'cabeca', p(27, 982, 318), True); m.osso('dobra', 'orelha_E', p(52, 1000, 252)); m.osso('manta', 'tronco', p(0, 1110, 214)); m.osso('aba', 'manta', p(0, 1172, 214)); m.osso('cauda1', 'quadril', p(0, 1232, 338)); m.osso('cauda2', 'cauda1', p(0, 1270, 326))
mc = lambda o, L, cor, h=.6, par=True, n=7, v=2: P.mc(o, L, cor, h, n, par, v)
# ---- corpo vinho em gomos
def pele(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(VI); t.cor(VIE, (t.n[..., 1] < -.55) | (abs(((X + .22 * (Y - 330)) / 21) % 1 - .5) < .05) & (X > 1040)); return t.img
corpo(m, R, [(1240, 346, 1238, 352, 0), (1228, 340, 1224, 363, 30 * K), (1196, 304, 1196, 372, 54 * K), (1150, 250, 1150, 376, 72 * K), (1096, 236, 1096, 377, 74 * K), (1050, 254, 1052, 368, 64 * K), (1020, 284, 1020, 360, 42 * K), (1000, 300, 1000, 350, 30 * K)], (2.2, 3.8), (5.4, 6.8), pele, 1.5)
def per(t): Y = R.Y(t.y); t.cor(VI); t.cor(VIE, (t.n[..., 0] * np.sign(t.x) < -.5) | (abs(Y - 372) < .8) | (abs(Y - 391) < .8)); return t.img
for os_, J, L in ((('braco', 'antebraco', 'mao'), (362, 393), ((50, 1060, 326, 18, 26), (55, 1060, 346, 23, 25), (57, 1058, 366, 21, 22), (57, 1054, 386, 19, 20), (57, 1050, 402, 20, 22), (57, 1049, 411, 20, 22))), (('coxa', 'canela', 'pe'), (364, 393), ((48, 1182, 326, 18, 30), (54, 1182, 348, 23, 29), (57, 1182, 368, 21, 24), (57, 1180, 388, 19, 21), (57, 1177, 402, 20, 22), (57, 1176, 411, 20, 22)))): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, per, 1.6, 13)
for o, X in (('mao', 1040), ('pe', 1167)):
    elip(m, o, p(57, X + 6, 405), (21.6 * K, 10 * K, 23 * K), vinho, True, 12)
    for d in (-1, 0, 1): x = 57 + d * 13; mc(o, [(x, X - 11 + 3 * abs(d), 405, 6), (x + d, X - 18 + 3 * abs(d), 405, 6.6), (x + d * 1.4, X - 26 + 3 * abs(d), 409, 4.4), (x + d * 1.4, X - 32 + 3 * abs(d), 414.6, 0)], creme, 1., True, 8, 2)
# ---- manta de baixo: beira desfiada e escadinhas
B_ = Casca(P, [(1000, 284), (1018, 252), (1040, 226), (1064, 208), (1100, 199), (1140, 200), (1174, 234), (1206, 286), (1238, 342)], [(66, 1026, 360), (90, 1040, 354), (101, 1062, 343), (106, 1090, 325), (106, 1115, 316), (103, 1142, 326), (93, 1176, 341), (70, 1210, 347), (8, 1241, 349)])
A_ = Casca(P, [(1004, 276), (1020, 248), (1041, 221), (1064, 203), (1100, 193), (1136, 192), (1172, 197), (1202, 214), (1232, 249)], [(50, 1012, 300), (68, 1034, 278), (82, 1066, 258), (88, 1100, 247), (87, 1134, 241), (80, 1164, 245), (64, 1188, 240), (38, 1212, 240), (3, 1233, 251)])
serra = lambda x, k=7., h=1.: h * (np.floor(x / k * 2.) % 2 + .6 * (np.floor(x / k * 3.1 + .7) % 2))
CV, CC, CG = [(1036, 0), (1100, 5)], None, None
def baixo(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(AZ); t.cor(AZE, t.n[..., 1] < -.4); g = Y - np.interp(X, B_.E[:, 1], B_.E[:, 2])
    q = np.floor((X - 1036) / 13); b = 322 - 10.5 * q; s = (X > 1036) & (X < 1101); t.cor(CR, s & (Y > b - 2) & (Y < b + 26)); t.cor(VI, s & (Y > b - 16) & (Y < b + 5)); t.cor(VE, s & (X > 1049) & (Y > b + 13) & (Y < b + 24))
    o = poli(X, Y, [(1130, 262), (1160, 276), (1160, 283), (1176, 290), (1180, 342), (1150, 326), (1150, 318), (1140, 306)]); t.cor(CR, o); t.cor(VI, poli(X, Y, [(1143, 281), (1160, 291), (1160, 296), (1175, 303), (1176, 330), (1166, 326), (1166, 320), (1153, 314)]))
    t.cor(CR, poli(X, Y, [(1190, 306), (1200, 311), (1200, 306), (1216, 322), (1216, 328), (1226, 334), (1226, 342), (1190, 342)])); t.cor(VI, poli(X, Y, [(1199, 322), (1207, 322), (1207, 327), (1215, 327), (1215, 336), (1206, 336), (1206, 331), (1199, 331)]))
    e = (g > -9.5 - 2.6 * serra(X)) | (t.c < .055 + .012 * serra(Y)); t.cor(CR, e); t.cor(CRE, e & ((g > -1.2) | (t.n[..., 1] < -.4))); return t.img
def manta_(C, o, us, gs, f, pin, esp=3.4, dens=2.2): return chapa(m, o, [[C.ponto(u, g, f(u, g)) for u in us] for g in gs], esp * K, pin, (.6, .8, 0), True, dens)
manta_(B_, 'tronco', np.linspace(0, 1, 15), (0, 20, 38, 54, 68, 80, 90), lambda u, g: 2 + (3 if g == 90 and int(round(u * 14)) % 2 else 0), baixo)
# ---- manta de cima, com a aba solta atras
def cima(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(AZ); t.cor(AZE, t.n[..., 1] < -.3); q = np.floor((X - 1168) / 9); b = 232 - 5 * q; s = (X > 1168); t.cor(VI, s & (Y > b - 10)); t.cor(CR, s & (Y > b + 4) | (X > 1168) & (t.r > .84 - .05 * serra(X, 9)) | (t.c > .975)); t.cor(VE, (X > 1196) & (Y > b + 14) & (t.r < .84) & (t.r > .5)); t.cor(AZE, (t.r > .96) & (X < 1168)); return t.img
us = np.linspace(0, 1, 15); W = [int(round(u * 14)) for u in us]
manta_(A_, 'manta', us[:11], (0, 18, 36, 54, 72, 90), lambda u, g: 3 + 2 * np.sin(np.radians(g)), cima); manta_(A_, 'aba', us[10:], (0, 18, 36, 54, 72, 90), lambda u, g: 3 + 2 * np.sin(np.radians(g)), cima)
# ---- tiras creme e nos verdes
def acha(C, X, Y):
    U, G = np.meshgrid(np.linspace(0, 1, 60), np.linspace(0, 90, 60)); D = [((lambda q: (q[1] - X) ** 2 + (q[2] - Y) ** 2)(C.ficha(u, g)), u, g) for u, g in zip(U.ravel(), G.ravel())]; return min(D)[1:]
def tira(o, C, L, r=4.6, f=5): P.fio(o, [C.ponto(*acha(C, *q), f) for q in L], r, dupla(*_CR, -.85), True, 7, None)
def trama(t): t.cor(VE); t.cor(VEE, (abs(t.v - .34) < .035) | (abs(t.v - .66) < .035) | (t.n[..., 1] < -.5)); return t.img
def nozinho(o, c, d, r=8.4, par=True, f=(0, 0, 1)):
    d = uni(V(*d)); c = V(*c); m.tubo(o, [(*(c + d * x * r * K), r * w * K, r * w * K) for x, w in ((-1.15, 0), (-.95, .72), (-.62, 1.02), (-.30, .84), (0, 1.12), (.30, .84), (.62, 1.02), (.95, .72), (1.15, 0))], trama, 9, f, par, 1.3, tampa=False, livre=not par, tang=[tuple(d)] * 9)
S1, S2, S3, S4 = [(1056, 207), (1074, 220), (1088, 236), (1096, 248)], [(1097, 250), (1105, 272), (1110, 294), (1112, 318)], [(1130, 192), (1147, 208), (1160, 227), (1166, 243)], [(1167, 247), (1176, 276), (1181, 308), (1184, 341)]
tira('manta', A_, S1); tira('tronco', B_, S2, f=7); tira('manta', A_, S3); tira('tronco', B_, S4, f=7)
for X, Y, o in ((1097, 249, 'manta'), (1167, 245, 'manta')): u, g = acha(A_, X, Y); c = V(*A_.ponto(u, g, 7)); nozinho(o, c, V(*A_.ponto(u, max(0, g - 14), 7)) - c, 9.4)
top = [A_.ponto(u, 0, 5) for u in np.linspace(acha(A_, 1056, 207)[0], acha(A_, 1130, 192)[0], 7)]; P.fio('manta', top, 4.2, dupla(*_CR, -.85), False, 7, None)
for c in (top[0], top[-1]): nozinho('manta', V(*c) + V(0, 2 * K, 0), (1, 0, 0), 10.6, False)
# ---- cabeca comprida
C = Riso(P, [((0, 334, 990), (42, 35, 28, 34, 30), 2.1), ((0, 359, 964), (24, 21, 15, 28, 30), 2.1), ((0, 380, 943), (11, 10, 8, 14, 30), 2.1)], 992., 900., ([940, 964, 990], [380, 359, 334]), (388, 10, 4)); OV, KO = [], 90 * K
LX, LW = [932, 946, 962, 980, 1000, 1012], [6.4, 9.6, 14, 21, 28, 30]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; w = I(X, LX, LW); cu = I(X, [932, 962, 990, 1012], [384, 356, 338, 334]); d = Y < cu; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.55)
    bo = Y > I(X, [940, 958, 985, 1012], [380, 367, 354, 347]) + serra(X, 9, 1.6); v = ~bo & (X > 948); t.cor(VI, v); t.cor(CR, d & (a < w + 8.5 + serra(X, 8, 1.4)) & (t.n[..., 1] > -.2)); pl = d & (a < w) & (t.n[..., 1] > -.1); t.cor(AZ, pl); t.cor(AZE, pl & (abs(((X + .012 * a * a) / 13.) % 1 - .5) < .045))
    t.cor(VIE, X > 1010); t.cor(TINTA, risco(X, Y, [(944, 384, .6), (957, 377.4, 1.2), (968, 369, 1.2), (975, 361, .9)])); olho_solto(t, OV, KO, '58b0e8', '1c0c1c'); return t.img
C.pele((C.costas(), 1018, 1012, 1004, 994, 984, 974, 964, 954, 945, 938, 932, C.ponta()), cara, 3.4)
elip(m, 'cabeca', p(0, 930, 382), (8.4 * K, 6.6 * K, 6.6 * K), dupla('b02c5c', '741a3e'), False, 12)
for s in (1, -1): elip(m, 'cabeca', p(s * 3.6, 924.6, 381.6), (1.5 * K, 1.2 * K, 1.2 * K), lambda t: t.cor(TINTA).img, False, 6)
# ---- orelhas: a direita em pe, a esquerda com a ponta dobrada
def ore(t): t.cor(CR); q = (abs(t.c - .5) < .30) & (t.r > .10) & (t.r < .93); t.cor(VI, q); t.cor(VIE, q & (t.c < .40)); return t.img
OL = SV([(25, 976, 325, 5), (30, 977, 306, 11), (38, 980, 284, 14.6), (47, 984, 262, 13), (54, 988, 243, 7.6), (58, 991, 227, .4)], 2)
def orelha(o, L, s, olha=(.25, .1, 1), pin=ore, ar=-4):
    T = uni(np.gradient(np.array([p(*q[:3]) for q in L]), axis=0)); E = uni(np.cross(T, V(*olha))); E = E * np.sign(E[:, :1]); G = np.array([[V(*p(*q[:3])) + e * q[3] * h * K - V(*olha) * (1 - h * h) * -ar * -1 * K * min(1, q[3] / 10) for h in (-1, -.55, 0, .55, 1)] for q, e in zip(L, E)]) * V(s, 1, 1); H = chapa(m, o, G, 3 * K, pin, tuple(V(*olha) * V(s, 1, 1)), False, 2.); forro(m, o, H, tuple(V(*olha) * V(s, 1, 1)), 4.4 * K, creme, False)
orelha('orelha_D', OL, -1); orelha('orelha_E', np.vstack([OL[:8], [(54, 990, 243, 10)]]), 1); 
dob = lambda t: (t.cor(CR), t.cor(CRE, t.r > .7), t.img)[-1]
chapa(m, 'dobra', [[p(*q) for q in l] for l in ([(50, 986, 238), (52, 987, 247), (55, 988, 256)], [(56, 997, 235), (59, 999, 243), (61, 1000, 252)], [(64, 1010, 238), (66, 1011, 246), (67, 1011, 255)], [(71, 1021, 247), (72, 1021, 254), (72, 1020, 260)], [(76, 1027, 268), (76, 1027, 268.4), (76, 1027, 269)])], 3 * K, dob, (.8, .2, .5), False, 1.8)
# ---- rabo de aneis e pincel
def rab(t): v = (t.v * 11) % 1; t.cor(AZ); t.cor(AZE, v < .16); t.cor(VE, (np.floor(t.v * 11) % 3 == 1) & (v > .2)); t.cor(VEE, (np.floor(t.v * 11) % 3 == 1) & (v > .2) & (t.n[..., 1] < -.4)); return t.img
cobra(P, ('quadril', 'cauda1', 'cauda2'), [(0, 1218, 336, 16), (0, 1236, 338, 13), (0, 1254, 337, 10.4), (0, 1268, 328, 8.6), (0, 1276, 314, 7.4), (0, 1278, 300, 6.6)], (.22, .62), rab, 10, 1., (0, 0, 1))
nozinho('cauda2', p(0, 1278, 300), V(*p(0, 1279, 290)) - V(*p(0, 1277, 306)), 6.4, False, (1, 0, 0))
for L, c in (([(0, 1278, 297, 5), (0, 1270, 280, 10), (0, 1262, 264, 0)], creme), ([(0, 1278, 297, 5), (0, 1277, 276, 11), (0, 1275, 256, 0)], vinho), ([(0, 1279, 297, 5), (0, 1286, 276, 11), (0, 1290, 255, 0)], vinho), ([(0, 1280, 297, 5), (0, 1293, 280, 10), (0, 1306, 264, 0)], creme)): mc('cauda2', L, c, .8, False)
for L, c in (([(2, 1278, 297, 5), (8, 1274, 279, 8), (13, 1270, 262, 0)], creme), ([(2, 1280, 297, 5), (8, 1286, 279, 8), (14, 1296, 262, 0)], creme)): mc('cauda2', L, c, .8)
# ---- movimento: passinho farejando; levanta a manta e da uma investida de cabeca
anima_quadrupede(m, 17, nuca=.12, bote='mordida', queda='barriga', marcha='passo', deitado={'quadril': (0, 0, 0), 'tronco': (0, 0, 0), **par('braco', -62, 0, 14), **par('antebraco', -4), **par('mao', 60), **par('coxa', 62, 0, 14), **par('canela', 4), **par('pe', -60), 'cabeca': (-24, 10, 10)}, mexe={'manta': (0, 0, .6), 'aba': (3, 0, 0), 'orelha': (3, 0, 3), 'dobra': (5, 0, 0), 'cauda1': (0, 6, 0), 'cauda2': (0, 9, 0)}, extra=dict(vitoria=lambda f: {'aba': (-12 * abs(S(f)), 0, 0)}, ataque=lambda f: {'aba': (-14 * np.sin(np.pi * f), 0, 0)}), tempos=dict(espera=2.4, andar=.85, ataque=1.15))
segura_rosto(m, .62); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 29 * K, y_(349), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.9, .4, 1))
MED = rv.medidas('tatimbo', OV[0], OV[1], KO, iris=[[150, 220, 250], [84, 172, 230], [36, 98, 170]], longe=5.); MED['olho'] = plano(OV, 16)
CARAS = rv.caras(dict(abre=1.2, bravo=.5, pupila=.9, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(abre=1.5, bravo=0), animado=dict(bravo=.1), triste=dict(bravo=.0), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so de traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
