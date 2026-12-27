"""386 Rugikor, adulto: leao de fogo de patas da frente enormes e traseiro miudo, juba vermelha em labaredas que cobre o peito, lamina-vela vermelha com vareta creme na nuca, rosetas de onca no dorso arqueado, focinho e patas marrons, orelhas redondas e rabo de duas folhas. A arte mostra a boca aberta: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=719)."""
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
_LR, _MR, _VM, _CR = ('fcac3e', 'c47c26'), ('4e393c', '32242a'), ('d83c40', '942a30'), ('feeed2', 'dcbc90')
laran, marr, verm, creme = (dupla(*c) for c in (_LR, _MR, _VM, _CR)); LR, LRE, MR, MRE, VM, VME, CR, CRE, TINTA, BOCA, GOELA, LING = map(c1, (*_LR, *_MR, *_VM, *_CR, '1c1014', '7a2430', '34121a', 'ee7c84'))
R = Regua(.0062, 1040, 494); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Rugikor', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
quadrupede(m, p(0, 1172, 380), p(0, 1060, 290), p(0, 950, 272), p(56, 1034, 312), p(63, 1014, 398), p(66, 984, 452), p(23, 1178, 424), p(26, 1194, 448), p(28, 1192, 474))
m.osso('queixo', 'cabeca', p(0, 928, 292)); m.osso('crista', 'tronco', p(0, 985, 250)); m.osso('cauda1', 'quadril', p(0, 1202, 418))
mc = lambda o, L, cor, h=.6, par=True, n=8, v=2: P.mc(o, L, cor, h, n, par, v)
# ---- corpo em arco que afina ate o traseiro, com rosetas
def ros(X, Y, cx, cy, rx, ry, gir=0., k=.52):
    d = np.hypot((X - cx) / rx, (Y - cy) / ry); g = np.arctan2((Y - cy) / ry, (X - cx) / rx) + gir; return d < 1 + .10 * np.cos(6 * g), d < k * (1 + .06 * np.cos(5 * g + 1))
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(LR); t.cor(LRE, t.n[..., 1] < -.35)
    for q in ((1080, 275, 32, 27, .2), (1143, 313, 21, 27, .5), (1176, 355, 14, 21, .3)): f, d = ros(X, Y, *q); s = a > 14; t.cor(MR, f & s); t.cor(LR, d & s)
    f, _ = ros(X, Y, 1122, 246, 24, 12, 0); t.cor(MR, f & (a > 8)); t.cor(MR, poli(X, Y, [(1040, 326), (1052, 314), (1072, 316), (1064, 326), (1062, 346), (1048, 336)])); t.cor(MR, (X > 1180) & (Y > 384) & (Y < 404)); return t.img
corpo(m, R, [(a, b, c, d, w * K) for a, b, c, d, w in [(1186, 440, 1172, 442, 0), (1194, 416, 1160, 424, 21), (1191, 374, 1150, 392, 30), (1182, 324, 1126, 358, 45), (1152, 270, 1094, 348, 60), (1108, 240, 1056, 352, 70), (1062, 228, 1020, 366, 72), (1014, 228, 984, 372, 64), (976, 246, 960, 360, 46), (956, 290, 954, 310, 0)]], (3., 7.), (30, 31), pele, 1.8)
# ---- patas da frente enormes
def perf(t): X, Y = R.X(t.z), R.Y(t.y); b = I(X, [940, 968, 988, 1000, 1010, 1022, 1036, 1056, 1080], [398, 388, 388, 398, 412, 392, 362, 350, 356]); d = Y > b; t.cor(LR); t.cor(LRE, t.n[..., 0] * np.sign(t.x) < -.6); t.cor(MR, d); t.cor(MRE, d & ((t.n[..., 0] * np.sign(t.x) < -.6) | (Y > 486))); t.cor(MRE, (Y > 450) & (X < 960) & (abs(abs(abs(t.x) / K - 66) - 17) < 1.3)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((54, 1036, 288, 26, 36), (60, 1038, 324, 34, 43), (63, 1030, 360, 37, 45), (64, 1012, 396, 38, 45), (65, 994, 430, 39, 43), (66, 980, 456, 46, 47), (66, 974, 474, 52, 52), (66, 974, 488, 51, 51), (66, 976, 494, 44, 44))], (396, 450), perf, 1.8, 16)
for d in (-34, 0, 34): X0 = 974 - 50 * np.cos(np.radians(d * 1.15)); a = 66 + d; mc('mao', [(66 + d * .92, X0 + 9, 464, 5), (a, X0 + 1, 473, 9.6), (a, X0 - 4, 483, 8.4), (66 + d * 1.04, X0 - 5, 494, 0)], creme, .8, True, 8)
# ---- traseiro miudo
def pert(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(LR); t.cor(MR, Y > 455 + .12 * (X - 1190)); t.cor(MR, np.hypot(X - 1182, Y - 424) < 6); t.cor(MR, np.hypot(X - 1190, Y - 440) < 4); t.cor(LRE, (Y < 455) & (t.n[..., 1] < -.5)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((20, 1178, 412, 15, 17), (25, 1178, 426, 18, 21), (27, 1181, 440, 18, 21), (28, 1190, 453, 12.4, 13), (28, 1195, 464, 10, 11), (28, 1192, 476, 11.6, 14), (28, 1184, 486, 14, 22), (28, 1183, 493, 12.4, 20))], (446, 470), pert, 1.6, 11)
for d in (-8, 0, 8): mc('pe', [(28 + d, 1166 + abs(d) * .3, 482, 3.4), (28 + d, 1161 + abs(d) * .3, 487, 3.6), (28 + d * 1.1, 1158 + abs(d) * .3, 494, 0)], creme, .8, True, 6)
# ---- juba: peito macico e labaredas dos lados
def jub(t): t.cor(VM); t.cor(VME, (t.n[..., 1] < -.45) & (R.X(t.z) > 925)); return t.img
m.tubo('tronco', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((232, 996, 34, 30), (250, 990, 58, 48), (278, 988, 78, 58), (308, 988, 88, 50), (338, 982, 84, 54), (366, 964, 68, 56), (394, 954, 44, 42), (418, 946, 21, 24), (437, 940, 0, 0))], jub, 18, livre=True, dens=1.5, tampa=False)
for q in ([(58, 972, 338, 36), (92, 976, 330, 32), (116, 984, 304, 21), (110, 994, 264, 0)], [(52, 974, 350, 28), (84, 980, 358, 18), (109, 994, 347, 0)], [(46, 980, 284, 26), (74, 988, 286, 20), (92, 998, 278, 11), (88, 1008, 260, 0)], [(24, 936, 366, 26), (42, 934, 384, 17), (48, 938, 410, 0)], [(8, 926, 350, 25), (10, 902, 368, 16), (10, 888, 394, 0)], [(6, 930, 348, 18), (8, 904, 356, 11), (6, 878, 366, 0)],
    [(48, 1000, 306, 40), (72, 1016, 306, 30), (76, 1032, 288, 16), (66, 1034, 264, 0)], [(34, 994, 258, 34), (52, 1024, 256, 26), (50, 1052, 240, 15), (34, 1080, 226, 0)], [(56, 1000, 340, 32), (78, 1014, 352, 18), (82, 1034, 350, 0)]): mc('tronco', q, jub, .55)
mc('tronco', [(0, 990, 244, 40), (0, 1026, 226, 30), (0, 1062, 219, 16), (0, 1094, 221, 0)], jub, .6, False)
# ---- lamina-vela com vareta: cada linha = vareta, beira de cima, beira de baixo (X, Y)
LV = [((975, 262), (926, 244), (992, 262)), ((986, 240), (926, 214), (1010, 250)), ((993, 226), (940, 194), (1030, 238)), ((999, 217), (956, 181), (1045, 226)), ((1003, 210), (953, 200), (1058, 214)), ((1007, 205), (966, 208), (1064, 210)), ((1012, 199), (988, 197), (1070, 202)), ((1018, 193), (990, 176), (1078, 197)), ((1024, 187), (971, 168), (1088, 194)), ((1034, 179), (985, 146), (1098, 194)), ((1048, 170), (1012, 124), (1107, 197)),
    ((1064, 162), (1045, 113), (1116, 184)), ((1078, 156), (1082, 111), (1126, 176)), ((1088, 153), (1058, 126), (1136, 171)), ((1096, 151), (1056, 141), (1144, 169)), ((1106, 149), (1072, 135), (1152, 168)), ((1122, 147), (1096, 127), (1164, 168)), ((1142, 147), (1128, 125), (1178, 170)), ((1162, 150), (1162, 137), (1192, 176)), ((1190, 166), (1195, 161), (1204, 183)), ((1217, 194), (1218, 195), (1218, 196))]
lad = lambda X: (X - 985) * .62; g3 = lambda L, d=0: [(lad(X) + d, X, Y) for X, Y in L]; SP = np.array([(lad(s[0]), *s) for s, _, _ in LV]); LO = np.array([(lad(l[0]), *l) for _, _, l in LV]); NV = (.85, 0, .53)
def lam(t): t.cor(VM); return t.img
def lam2(t): t.cor(VM); t.cor(VME, (t.c > .55) & (t.r > .55) & (t.r < .80)); return t.img
vela(P, 'crista', g3([(980, 250), (984, 224), (990, 200), (1002, 178), (1018, 160), (1036, 148), (1056, 139), (1076, 132), (1100, 126), (1128, 125), (1160, 136), (1194, 160), (1218, 195)]), g3([(990, 256), (994, 232), (1000, 216), (1010, 203), (1022, 189), (1036, 177), (1052, 168), (1070, 159), (1092, 152), (1122, 147), (1154, 149), (1188, 165), (1218, 196)]), lam, 3.4, NV, False, (0, .5, 1), 0, 1.6, 2); vela(P, 'crista', SP, LO, lambda t: t.cor(VME).img, 3.4, NV, False, (0, .5, 1), 0, 1.4)
vela(P, 'crista', g3([(970, 169), (975, 158), (984, 146), (997, 133), (1012, 124), (1028, 117), (1045, 113), (1064, 110), (1083, 111)], -2), g3([(970, 170), (985, 166), (993, 178), (998, 200), (1020, 188), (1040, 168), (1054, 148), (1059, 126), (1083, 112)], -2), lam2, 3.6, NV, False, (0, .33, .67, 1), 0, 1.6, 2)
vela(P, 'crista', g3([(972, 318), (938, 286), (925, 256), (925, 222), (932, 202), (943, 188), (957, 180)], -58), g3([(976, 318), (992, 286), (990, 256), (976, 230), (964, 210), (955, 198), (957, 181)], -52), lam, 3.6, NV, False, (0, .5, 1), 0, 1.6, 2)
P.fio('crista', [(a, X, Y) for a, X, Y in SP[:19:2]], 5, creme, False, 7, False); mc('crista', [(*SP[18], 5), (*SP[19], 2.4), (*(SP[19] * .5 + SP[20] * .5), 0)], creme, 1., False, 6)
# ---- cabeca
LB = y_(296); EX = y_(281); Kr = rv.Cranio([rv.massa((0, y_(264), z_(928)), (42 * K, 31 * K, 42 * K, 29 * K, 32 * K), 2.2), rv.massa((0, EX, z_(899)), (32 * K, 14 * K, 36 * K, 30 * K, 42 * K), 2.5)], EX, LB, z_(930), ceu=5 * K, solda=7); OV, KO = [], 78 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 930; t.cor(LR); t.cor(LRE, (t.n[..., 1] < -.6) | (X > 946)); d = f & (Y > I(a, [0, 9, 18, 30, 44], [262, 268, 277, 278, 272])) | (X >= 930) & (Y > 276); t.cor(MR, d); t.cor(MRE, d & (t.n[..., 1] < -.45)); t.cor(MR, f & (abs(Y - 258 + 1.3 * a) < 4.4 - .06 * a) & (a < 18)); t.cor(TINTA, f & risco(a, Y, [(6, 270, .8), (17, 262, 2.2), (33, 252, .6)]))
    t.cor(TINTA, (X < 880) & (np.hypot((a - 9 + .5 * (Y - 278)) / 4., (Y - 278) / 2.6) < 1)); olho_solto(t, OV, KO, '26b0ac', '1c1014'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 910)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (958, 953, 945, 936, 927, 918, 910, 902, 894, 886, 879, 873)], 3.4); m.pecas[-1]['P'][0] = p(0, 960, 266); m.pecas[-1]['espelho'] = True
def queixo(t): t.cor(MR); t.cor(MRE, t.n[..., 1] < -.5); d = (t.u < .292) & (t.z < Kr.zl - 4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 15 * K) & (R.X(t.z) < 914)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (932, 926, 917, 908, 899, 890, 882, 875)], 2.2, fundo=9 * K)
def lado_(X): f = Kr.fatia(z_(X)); return f[np.argmin(abs(f[:, 1] - LB) + 9 * (f[:, 0] < .001)), 0] / K
def dente(o, X, y0, y1, r): a = lado_(X) - r * (1.05 if o == 'cabeca' else 1.5); m.tubo(o, [(*p(a, X, y0), r * K, r * K), (*p(a, X, y0 * .55 + y1 * .45), r * .84 * K, r * .84 * K), (*p(a - .5, X + .8, y1), 0, 0)], creme, 7, par=True, tampa=False)
dente('cabeca', 906, 292, 314, 6.4); dente('cabeca', 884, 292, 306, 4.); dente('queixo', 892, 304, 287, 4.6)
mc('cabeca', [(32, 914, 288, 7), (40, 920, 284, 11), (47, 930, 272, 8), (46, 938, 250, 0)], lambda t: t.cor(VM).img, .8)
disco(P, 'cabeca', (49, 958, 243), (.42, .05, 1), (23, 27), marr, laran, 8)
# ---- rabo de duas folhas
P.fio('cauda1', [(0, 1194, 420), (0, 1206, 416)], 7, laran, False, 7, False)
def fol(t): t.cor(VM); t.cor(VME, t.c > .70); return t.img
for L in ([(0, 1203, 418, 4), (-4, 1210, 396, 13), (-7, 1222, 370, 19), (-9, 1238, 348, 12), (-10, 1254, 329, 0)], [(0, 1204, 418, 4), (4, 1222, 404, 14), (8, 1244, 391, 20), (10, 1266, 376, 12), (11, 1287, 361, 0)]): P.folha('cauda1', L, (.8, .3, .5), fol, 4., 3, False, 1.8)
# ---- movimento: passo pesado e patada
anima_quadrupede(m, 26, nuca=.15, bote='garra', queda='barriga', marcha='passo', deitado={'quadril': (4, 0, 0), **par('braco', -58, 0, 10), **par('antebraco', -8), **par('mao', -8), **par('coxa', 40, 0, 16), **par('canela', 10), **par('pe', -40), 'cabeca': (4, 8, 4)}, mexe={'crista': (1.2, 0, 1.6), 'cauda1': (4, 7, 0)}, tempos=dict(espera=2.8, andar=1.2, ataque=1.3))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 21 * K, y_(264), 5 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .4, 1))
MED = rv.medidas('rugikor', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(20 * K, 4), fim=round(z_(912), 4), k=.30, teto=round(LB + 5 * K, 4), pintada=0), iris=[[120, 230, 222], [38, 176, 172], [14, 100, 104]], longe=6.); MED['olho'] = plano(OV, 16)
CARAS = rv.caras(dict(abre=1.4, bravo=1., pupila=.75, boca=.9, sorriso=0), feliz=dict(boca=.5), animado=dict(boca=1., bravo=.3), bravo=dict(boca=1.1, bravo=1.5), assustado=dict(abre=1.8, boca=.6, bravo=0), triste=dict(boca=.1), dormindo=dict(boca=0, arco=.4), desconfiado=dict(boca=.1), ferido=dict(boca=.4), piscadinha=dict(boca=.6))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
