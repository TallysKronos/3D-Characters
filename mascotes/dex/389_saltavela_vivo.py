"""389 Saltavela, jovem Vento (linha Caramastro): bisao de juba castanha em mechas, peito e pernas da frente amarelos, traseiro vinho, chifres e barba creme, e uma vela laranja presa numa verga creme que nasce na nuca, com arco nos ombros, no na garupa e rabiola de pano. A arte so mostra a boca fechada: nao tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=727)."""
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
_CA, _VI, _AM, _CR, _LA, _CS = ('c4622a', '8c3f1a'), ('7c2f40', '521c2a'), ('fbb80a', 'cc8406'), ('fde8c6', 'd2b48c'), ('fc8c08', 'c05e06'), ('6a4030', '452820')
cast, vinho, amar, creme, laran, casca_ = (dupla(*c) for c in (_CA, _VI, _AM, _CR, _LA, _CS)); CA, CAE, VI, VIE, AM, AME, CR, CRE, LA, LAE, CS, CSE, TINTA = map(c1, (*_CA, *_VI, *_AM, *_CR, *_LA, *_CS, '1a0e10'))
R = Regua(.0046, 1040, 477); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Saltavela', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
quadrupede(m, p(0, 1112, 285), p(0, 990, 285), p(0, 958, 214), p(38, 968, 296), p(40, 966, 364), p(47, 950, 440), p(34, 1114, 292), p(38, 1144, 362), p(46, 1168, 440))
m.osso('vela', 'tronco', p(0, 1004, 142)); m.osso('fita1', 'quadril', p(0, 1139, 211)); m.osso('fita2', 'fita1', p(0, 1226, 226)); m.osso('cauda1', 'quadril', p(0, 1122, 264))
mc = lambda o, L, cor, h=.6, par=True, n=7, v=2: P.mc(o, L, cor, h, n, par, v)
def pele(t): t.cor(VI); t.cor(VIE, t.n[..., 1] < -.35); return t.img
corpo(m, R, [(1138, 298, 1124, 318, 0), (1131, 276, 1108, 336, 36 * K), (1112, 260, 1084, 334, 42 * K), (1080, 250, 1054, 324, 42 * K), (1040, 242, 1020, 330, 44 * K), (1000, 232, 986, 338, 46 * K), (962, 234, 950, 326, 38 * K), (938, 262, 938, 290, 0)], (2.2, 4.), (30, 31), pele, 1.5)
def pf(t): t.cor(AM); t.cor(AME, t.n[..., 0] * np.sign(t.x) < -.5); return t.img
def pt_(t): t.cor(VI); t.cor(VIE, t.n[..., 0] * np.sign(t.x) < -.5); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((36, 976, 290, 20, 28), (38, 974, 320, 19, 26), (38, 969, 346, 16, 19), (39, 967, 364, 16.4, 17), (41, 960, 384, 14, 13), (43, 956, 404, 14, 12), (45, 952, 424, 17, 16), (47, 948, 442, 21, 20), (48, 946, 452, 22, 22))], (362, 436), pf, 1.5, 12)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((28, 1110, 290, 18, 28), (33, 1112, 318, 19, 28), (36, 1128, 342, 16, 21), (38, 1144, 361, 14, 16), (41, 1154, 382, 12.6, 13), (43, 1160, 404, 13, 13), (45, 1165, 424, 16, 17), (47, 1168, 442, 20, 20), (48, 1168, 452, 21, 22))], (360, 436), pt_, 1.5, 12)
for o, X in (('mao', 940), ('pe', 1166)):
    casco(m, R, o, 48 * K, X, 444, 477, (29 * K, 30 * K), lambda t: (t.cor(CS), t.cor(CSE, t.n[..., 0] * np.sign(t.x) < -.3), t.cor(TINTA, (abs(abs(t.x) - 48 * K) < 1. * K) & (t.n[..., 2] > .3)), t.img)[-1], 9 * K)
    c = amar if o == 'mao' else vinho
    for d, f in ((0, -18), (-14, -8), (14, -8)): mc(o, [(48 + d, X + 6 + f * .7, 438, 10), (48 + d, X + 2 + f, 447, 7), (48 + d * 1.1, X + f * 1.25, 459, 0)], c, .6, True, 6)
# ---- juba: peito com V amarelo e mechas que caem para tras
def jub(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CA); t.cor(CAE, (t.n[..., 1] < -.5) & (X > 940)); q = (X < 965) & (Y > 252 + .3 * abs((a % 18) - 9)) & (Y < 350 - 1.05 * a) & (a < 42); t.cor(AM, q); t.cor(AME, q & (Y > 332 - 1.05 * a)); return t.img
m.tubo('tronco', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((154, 980, 0, 0), (160, 980, 26, 22), (184, 980, 50, 40), (206, 980, 60, 46), (234, 982, 72, 56), (264, 980, 80, 62), (294, 974, 74, 56), (320, 962, 54, 42), (340, 950, 28, 22), (354, 944, 0, 0))], jub, 20, livre=True, dens=2., tampa=False)
cs = lambda t: (t.cor(CA), t.cor(CAE, t.n[..., 1] < -.5), t.img)[-1]
for q in ([(40, 1012, 224, 30), (54, 1044, 236, 22), (46, 1086, 242, 0)], [(48, 1010, 250, 30), (62, 1046, 260, 20), (54, 1084, 276, 0)], [(56, 998, 266, 28), (70, 1030, 282, 17), (64, 1056, 293, 0)], [(62, 984, 270, 27), (80, 994, 292, 17), (76, 1010, 320, 0)], [(34, 976, 216, 27), (74, 984, 230, 18), (98, 992, 240, 0)], [(64, 970, 250, 27), (86, 968, 272, 17), (92, 968, 296, 0)], [(52, 956, 284, 25), (68, 948, 308, 16), (66, 944, 334, 0)], [(22, 976, 190, 23), (60, 986, 194, 16), (86, 996, 194, 0)]): mc('tronco', q, cs, .55)
for q in ([(0, 1016, 220, 34), (0, 1052, 232, 23), (0, 1094, 250, 0)], [(0, 996, 196, 30), (0, 1020, 200, 20), (0, 1046, 214, 0)], [(0, 940, 338, 13), (0, 938, 348, 9), (0, 938, 364, 0)]): mc('tronco', q, cs, .6, False)
for q in ([(44, 940, 268, 14), (44, 926, 292, 11), (36, 920, 322, 0)], [(26, 936, 312, 13), (24, 928, 330, 9), (14, 928, 350, 0)], [(34, 930, 226, 16), (36, 914, 246, 11), (32, 902, 272, 0)]): mc('tronco', q, cs, .55)
# ---- cabeca: testa larga, focinho creme curto
C = Riso(P, [((0, 182, 938), (39, 29, 36, 32, 42), 2.3), ((0, 206, 912), (22, 17, 21, 28, 34), 2.3)], 940., 850., ([898, 936], [205, 186]), (226, 14, 8)); OV, KO = [], 62 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 936; t.cor(CA); t.cor(CAE, (t.n[..., 1] < -.6) | (X > 966)); q = (X < 921) & (Y > I(a, [0, 8, 16, 24], [197, 196, 200, 214])); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.6)); t.cor(CR, f & poli(a, Y, [(-1, 148), (7, 156), (4, 163), (8, 166), (-1, 178)])); n = (X < 906) & (a < 13 - .45 * abs(Y - 193)) & (Y > 188) & (Y < 200); t.cor(CS, n); t.cor(TINTA, n & (np.hypot((a - 8) / 4., (Y - 195.4) / 2.) < 1))
    t.cor(TINTA, f & risco(a, Y, [(8, 192, .6), (18, 184, 2.6), (32, 177, .8)])); t.cor(TINTA, (X < 912) & risco(a, Y, [(0, 216, 1.1), (8, 217.6, 1.1), (16, 223, .5)])); t.cor(TINTA, (X < 900) & (a < .7) & (Y > 200) & (Y < 216)); olho_solto(t, OV, KO, '2cb0c0', '1a0e10'); return t.img
C.pele((C.costas(), 979, 974, 964, 952, 942, 932, 923, 914, 906, 899, 893, 888, 885, 883.8, C.ponta()), cara, 3.4)
for q in ([(0, 895, 222, 13), (0, 896, 236, 10), (0, 900, 257, 0)], [(8, 899, 223, 10), (10, 903, 234, 7), (9, 908, 248, 0)]): mc('cabeca', q, creme, .7, q[0][0] > 0)
for q in ([(32, 930, 206, 13), (42, 940, 216, 9), (44, 952, 232, 0)], [(24, 916, 216, 11), (30, 924, 228, 8), (30, 936, 242, 0)], [(20, 934, 160, 15), (24, 954, 146, 10), (24, 978, 134, 0)], [(32, 944, 166, 10), (45, 956, 163, 7), (56, 966, 160, 0)]): mc('cabeca', q, cs, .55)
for q in ([(0, 922, 158, 17), (0, 942, 146, 13), (0, 956, 126, 0)], [(0, 946, 158, 24), (0, 972, 148, 17), (0, 1002, 148, 0)]): mc('cabeca', q, cs, .7, False)
mc('cabeca', [(30, 950, 178, 13), (50, 951, 182, 14), (66, 949, 174, 13.4), (73, 943, 159, 10.6), (66, 936, 147, 7), (44, 930, 138, 0)], creme, .95, True, 10, 3)
# ---- verga, arco dos ombros e vela em tenda
P.fio('vela', [(0, 1000, 140), (0, 1080, 98), (0, 1160, 62), (0, 1210, 45)], 6.4, creme, False, 8, False); mc('vela', [(0, 1204, 47, 6.4), (0, 1218, 42, 5), (0, 1228, 38, 0)], creme, 1., False, 8); P.bola('vela', (0, 1002, 142), 11, creme, False, 10)
P.fio('tronco', [(5, 1003, 142), (28, 1014, 158), (52, 1022, 184), (70, 1022, 210), (79, 1012, 232)], 9, creme, True, 9, 2); m.tubo('tronco', [(*p(a, X, Y), r * K, r * K) for a, X, Y, r in ((75, 1016, 224, 9), (75.6, 1015, 225, 13), (81, 1006, 242, 14), (81.6, 1005, 243.4, 9))], creme, 10, par=True, livre=True)
TIP, QQ = (0, 1216, 46), (120, 1122, 189); ROD = SV([(0, 1010, 141), (0, 1060, 112), (0, 1110, 88), (0, 1160, 66), TIP], 3); u = np.linspace(0, 1, 2 * len(ROD) - 1)
B1, B2 = SV([(4, 1014, 152), (42, 1046, 156), (82, 1084, 166), QQ], 3), SV([QQ, (88, 1142, 148), (46, 1174, 97), TIP], 3); BE = np.vstack([B1, B2[1:]]); i_ = lambda Q, s: np.array([I(s, np.linspace(0, 1, len(Q)), Q[:, k]) for k in range(3)]).T; s_ = np.linspace(0, 1, 15)
def lon(t): t.cor(LA); t.cor(LAE, t.c > .95); return t.img
vela(P, 'vela', i_(ROD, s_), i_(BE, s_), lon, 2.4, (.4, 1, .3), True, (0, .25, .5, .75, 1), 0, 1.7, 1, lambda t: t.cor(LAE).img)
TR = SV([TIP, (0, 1172, 100), (0, 1140, 160), (0, 1137, 204)], 3); LQ = SV([TIP, (46, 1174, 97), (88, 1142, 148), QQ], 3); vela(P, 'vela', TR, LQ, lambda t: (t.cor(LA), t.cor(LAE, (t.r > .72) & (t.c > .2)), t.img)[-1], 2.2, (.5, -.3, -1), True, (0, .33, .67, 1), 0, 1.6)
vela(P, 'vela', [(0, 1010, 150), (0, 1050, 160), (0, 1095, 180), (0, 1135, 206)], [(0, 1020, 200), (0, 1052, 186), (0, 1095, 188), (0, 1135, 210)], lambda t: t.cor(LAE).img, 2.4, (1, 0, 0), False, (0, .5, 1), 0, 1.5, 2)
P.bola('quadril', (0, 1139, 211), 11, dupla('ee7c08', 'b45606'), False, 11); mc('quadril', [(0, 1078, 252, 9), (0, 1106, 250, 7), (0, 1126, 238, 5), (0, 1137, 219, 4)], lambda t: (t.cor(CR), t.cor(VI, R.X(t.z) < 1110), t.img)[-1], .9, False, 7)
def fit(t): t.cor(LA); t.cor(LAE, (R.X(t.z) > 1185) & (R.Y(t.y) > 226) & (R.Y(t.y) < 272)); return t.img
cobra(P, ('quadril', 'fita1', 'fita2'), [(0, 1142, 210, 5), (0, 1172, 204, 8), (0, 1204, 203, 12), (0, 1228, 218, 12.6), (0, 1218, 246, 10), (0, 1194, 266, 11), (0, 1200, 288, 13), (0, 1232, 300, 13), (0, 1254, 322, 10), (0, 1248, 351, 0)], (.10, .42), fit, 8, .2, (1, 0, 0))
for q in ([(0, 1116, 260, 14), (0, 1138, 276, 14), (0, 1153, 309, 0)], [(6, 1118, 262, 12), (8, 1130, 282, 11), (6, 1134, 306, 0)]): mc('cauda1', q, cs, .6, q[0][0] > 0)
# ---- movimento: trote, salto com a vela e testada
anima_quadrupede(m, 22, nuca=.25, bote='mordida', queda='barriga', marcha='trote', deitado={'quadril': (4, 0, 0), **par('braco', -48, 0, 14), **par('antebraco', -12), **par('mao', -10), **par('coxa', 60, 0, 16), **par('canela', 8), **par('pe', -42), 'cabeca': (6, 6, 4)}, mexe={'vela': (1, 0, .8), 'cauda1': (3, 6, 0), 'fita1': (3, 7, 0), 'fita2': (4, 10, 0)}, extra=dict(vitoria=lambda f: {'vela': (-5 * abs(S(f)), 0, 0)}), tempos=dict(espera=2.6, andar=.9, ataque=1.2))
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 20 * K, y_(190), 5 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .4, 1))
MED = rv.medidas('saltavela', OV[0], OV[1], KO, iris=[[130, 230, 234], [44, 176, 192], [16, 100, 116]], longe=5.); MED['olho'] = plano(OV, 14)
CARAS = rv.caras(dict(abre=1.3, bravo=1., pupila=.8, boca=0, sorriso=0), bravo=dict(bravo=1.5), assustado=dict(abre=1.8, bravo=0), animado=dict(bravo=.3), triste=dict(bravo=.1), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so de traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
