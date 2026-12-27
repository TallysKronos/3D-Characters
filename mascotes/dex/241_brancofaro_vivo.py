"""241 Brancofaro, adulto: urso polar enorme de juba dupla, com duas velas de gelo presas em mastros nos ombros (argola, corda, verga e colar marinho), laminas de gelo facetadas nos antebracos, viseira marinho na testa, malhas azul-acinzentadas e patas marinho. A arte mostra o rugido: tem mandibula com presas.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=827)."""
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
_CR, _GE, _NO, _CE, _VE = ('fdf0e4', 'cbbab1'), ('5f6787', '464c6b'), ('333858', '1f2238'), ('d8e0f4', 'a9b4d2'), ('d3dcf2', '7a85a8')
creme, gelo, noite, ceu = (dupla(*c) for c in (_CR, _GE, _NO, _CE)); CR, CRE, GE, GEE, NO_, NOE, CE, CEE, VE, VEE, TINTA, BOCA, GOELA, LING, PS = map(c1, (*_CR, *_GE, *_NO, *_CE, *_VE, '12142a', '94303c', '3c0e1a', 'ee9098', 'cf9f8c'))
R = Regua(.0058, 1120, 477); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Brancofaro', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1192, 340), p(0, 1125, 325), p(0, 1062, 325), p(70, 1106, 318), p(97, 1104, 388), p(100, 1066, 452), p(44, 1190, 372), p(43, 1196, 428), p(42, 1205, 460)); m.osso('vela', 'tronco', p(43, 1077, 288), True)
# ---- corpo
def zig(v, n, h): return h * abs(((v * n) % 1) * 2 - 1)
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.5) | (t.n[..., 2] > .55) & (Y > 372)); t.cor(GE, poli(X, Y, [(1068, 250), (1096, 250), (1102, 285), (1098, 312), (1110, 340), (1092, 326), (1088, 300), (1080, 288), (1084, 272)]))
    for P in ([(1160, 300), (1178, 330), (1172, 352), (1148, 366), (1160, 338)], [(1192, 318), (1210, 326), (1200, 342), (1186, 334)]): t.cor(GE, poli(X, Y, P))
    q = (X > 1205) & (a > 14); t.cor(GE, q & (abs(Y - 366 - .35 * a + zig(a / 14, 1, 5)) < 7)); t.cor(GE, q & (abs(Y - 394 - .5 * (a - 30) + zig(a / 14, 1, 5)) < 6) & (a > 20)); return t.img
corpo(m, R, [(1247, 366, 1247, 366, 0), (1236, 336, 1238, 402, 42 * K), (1212, 314, 1214, 416, 62 * K), (1180, 294, 1182, 419, 71 * K), (1145, 276, 1148, 412, 76 * K), (1112, 263, 1115, 412, 80 * K), (1085, 257, 1088, 416, 78 * K), (1062, 256, 1066, 412, 66 * K), (1044, 268, 1048, 396, 48 * K), (1034, 320, 1034, 320, 0)], (2.4, 3.6), (90, 91), pele, 1.8)
# ---- pernas
def braco(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.55) | (t.n[..., 0] * np.sign(t.x) < -.5)); g = t.u * 8; t.cor(GE, poli(X, Y, [(1066, 366), (1082, 344), (1104, 332), (1146, 328), (1130, 339), (1136, 349), (1114, 346), (1106, 354), (1094, 350), (1082, 360)])); t.cor(GE, poli(X, Y, [(1100, 398), (1112, 382), (1136, 374), (1128, 390), (1114, 392)])); t.cor(NO_, Y > 449 - zig(g, 1, 9)); return t.img
def coxa(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.5) | (t.n[..., 0] * np.sign(t.x) < -.6)); g = t.u * 8; t.cor(GE, poli(X, Y, [(1146, 388), (1158, 366), (1184, 353), (1212, 354), (1240, 372), (1220, 366), (1222, 376), (1202, 367), (1184, 368), (1180, 378), (1166, 376)])); t.cor(GE, Y > 441 - zig(g, 1, 12)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(58 * K, 1104, 272, 14 * K, 22 * K), (70 * K, 1106, 296, 27 * K, 35 * K), (80 * K, 1107, 325, 31 * K, 38 * K), (89 * K, 1107, 356, 30 * K, 34 * K), (97 * K, 1104, 386, 26 * K, 28 * K), (102 * K, 1094, 413, 23 * K, 25 * K), (102 * K, 1078, 438, 21 * K, 24 * K), (100 * K, 1066, 466, 22 * K, 26 * K)], (390, 448), braco, 1.8)
perna(m, R, ('coxa', 'canela', 'pe'), [(38 * K, 1192, 330, 20 * K, 30 * K), (45 * K, 1193, 354, 31 * K, 42 * K), (47 * K, 1194, 382, 33 * K, 45 * K), (45 * K, 1194, 408, 29 * K, 41 * K), (42 * K, 1198, 432, 22 * K, 29 * K), (41 * K, 1206, 452, 20 * K, 24 * K), (42 * K, 1207, 467, 21 * K, 25 * K)], (424, 456), coxa, 1.8)
def patao(osso, a, X0, X1, topo, w):
    H = (0, 1, 0); L = X0 - X1; h = 477 - topo; q = lambda a, f, y: p(a, X0 - L * f, 477 - y); m.tubo(osso, [(*q(a, 0, h * .46), w * .68 * K, h * .44 * K), (*q(a, .26, h * .53), w * .95 * K, h * .53 * K), (*q(a, .54, h * .50), w * K, h * .50 * K), (*q(a, .76, h * .40), w * .9 * K, h * .38 * K)], noite, 14, H, True)
    for d in (-1.5, -.5, .5, 1.5):
        f = .80 - .045 * abs(d); elip(m, osso, q(a + d * w * .50, f, h * .41), (w * .285 * K, h * .41 * K, L * .20 * K), noite, True, 9)
patao('mao', 99, 1093, 1014, 444, 35); patao('pe', 42, 1236, 1160, 452, 25)
# ---- laminas de gelo dos antebracos: tres quinas em cima, uma embaixo, espinha marinho
def lam(t): t.cor(CE); t.cor(CEE, (t.r > .5) & (t.c > .5) | (t.r < .5) & (t.c < .5) & (t.r > .5 - .9 * t.c)); t.cor(NO_, (abs(t.c - .5) < .040 * np.clip(1.5 - t.r, .5, 1)) & (t.r < .92)); return t.img
LM = [[(94, 1080, 361), (102, 1071, 376), (110, 1066, 389), (118, 1088, 376), (126, 1114, 360)], [(67, 1066, 405), (88, 1056, 409), (109, 1050, 414), (126, 1078, 411), (143, 1108, 407)], [(87, 1053, 434), (96, 1048, 436), (107, 1041, 439), (117, 1060, 436), (125, 1080, 433)], [(103, 1040, 461), (105, 1038.5, 462), (107, 1037, 463), (109, 1040, 462), (111, 1043, 461)]]
chapa(m, 'antebraco', [[p(*q) for q in l] for l in LM], 4 * K, lam, (0, .1, 1), True, 2.)
# ---- velas
TP = np.array([(13, 1071, 166), (28, 1083, 168), (43, 1097, 170), (60, 1113, 173), (86, 1142, 188), (113, 1170, 207), (141, 1197, 230), (166, 1221, 252)], float); BX = np.array([(9, 1050, 270), (24, 1061, 282), (43, 1077, 291), (64, 1108, 296), (77, 1124, 273), (103, 1150, 254), (137, 1186, 247), (167, 1222, 256)], float)
RC = [(0, 0), (.30, 27), (.33, 12), (.54, 23), (.78, 12), (1, 0)]      # recorte da beira de dentro: linha e quanto ela entra
def vela(t):
    c, r = t.c * 7, t.r; t.cor(VE); t.cor(VEE, abs(r - .46 - .10 * np.sin(c * 1.1 + .6)) < .13 * np.clip((c - .2) / 1.2, 0, 1) * np.clip((6.6 - c) / 2, 0, 1)); t.cor(VEE, (c < 2.4) & (r > .70 + .05 * c) & (r < .88 + .02 * c)); t.cor(CEE, (abs(c - 3 - .9 * (1 - r)) < .03) & (r > .1)); return t.img
VG = []
for r, d in RC:
    L = TP * (1 - r) + BX * r; f = np.array([1, .45, 0, 0, 0, 0, 0, 0]); L[:, 0] += d * f; L[:, 1] += d * .75 * f; L[:, 1] -= 9 * np.sin(np.pi * r) * np.sin(np.pi * np.arange(8) / 7); VG.append([p(*q) for q in L])
GV = chapa(m, 'vela', VG, 2.6 * K, vela, (0, 0, 1), True, 1.8)
MA = suave(np.array([(46, 1075, 291, 7.8), (52, 1086, 262, 6.8), (57, 1098, 230, 5.6), (60, 1107, 200, 5), (60, 1111, 181, 4.4)], float), 2); m.tubo('vela', [(*p(q[0], q[1] - 2, q[2]), q[3] * K, q[3] * K) for q in MA], noite, 9, (0, 0, 1), True, livre=True)
aro(m, 'vela', p(60, 1112, 174), 5.6 * K, 8 * K, 2.2 * K, noite, 10, (1, 0, .45), True, (0, 1, 0))
friso(m, 'vela', [p(q[0], q[1] - 1, q[2] - 2) for q in TP], 1.9 * K, noite, True, 5)
ex = uni(V(*p(52, 1086, 262)) - V(*p(46, 1075, 291))); c = V(*p(47, 1077, 284)); m.tubo('tronco', [(*(c + ex * (h + 3) * K), r * K, r * K) for h, r in ((-10, 12), (-5, 16), (3, 16), (7, 10))], noite, 12, (0, 0, 1), True, tang=[tuple(ex)] * 4, livre=True)
m.tubo('tronco', [(*p(*q), 7 * K, 3.4 * K) for q in ((54, 1080, 278), (69, 1084, 276), (83, 1088, 282), (94, 1092, 294))], noite, 8, (.5, 1, .5), True, livre=True)
elip(m, 'tronco', p(92, 1092, 298), (8 * K, 10 * K, 10 * K), noite, True, 10); friso(m, 'tronco', [p(98, 1092, 298), p(106, 1110, 294), p(108, 1124, 290)], 2.4 * K, noite, True, 6); aro(m, 'tronco', p(108, 1129, 289), 5 * K, 5 * K, 1.9 * K, noite, 8, (1, 0, 0), True, (0, 1, 0)); friso(m, 'vela', [p(108, 1129, 286), p(84, 1122, 232), p(61, 1113, 178)], 1.3 * K, noite, True, 5)
# ---- juba de dentro, presa na cabeca, com mechas em ponta
def juba(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (X < 1058) & poli(a, Y, [(-1, 350), (22, 350), (30, 364), (20, 372), (22, 392), (10, 386), (6, 408), (-1, 398)])); t.cor(GE, poli(a, Y, [(8, 284), (14, 270), (26, 266), (38, 276), (50, 294), (58, 310), (46, 302), (44, 294), (32, 284), (28, 288), (20, 280)]) & (X < 1062)); t.cor(GE, poli(a, Y, [(30, 338), (40, 322), (54, 316), (70, 322), (62, 326), (64, 332), (52, 327), (48, 335), (40, 330)]) & (X < 1066)); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1052, 254, 0, 0), (1050, 260, 20, 18), (1046, 274, 32, 28), (1047, 290, 43, 33), (1053, 306, 55, 38), (1057, 324, 63, 40), (1057, 346, 64, 38), (1053, 368, 57, 34), (1048, 388, 44, 28), (1044, 406, 26, 19), (1041, 420, 9, 9), (1040, 428, 0, 0))], juba, 20, livre=True, dens=2.)
mc = lambda o, q, f=creme, h=.5: mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, n=6, voltas=2)
for q in ([(44, 1046, 300, 17), (62, 1052, 318, 13), (72, 1062, 340, 0)], [(50, 1040, 334, 20), (66, 1046, 358, 14), (71, 1054, 384, 0)], [(40, 1034, 366, 20), (52, 1038, 388, 13), (50, 1044, 412, 0)], [(20, 1030, 384, 16), (25, 1032, 404, 10), (20, 1036, 424, 0)]): mc('cabeca', q)
for q in ([(0, 1046, 284, 15), (0, 1054, 266, 13), (0, 1080, 258, 0)], [(20, 1050, 280, 14), (26, 1058, 264, 12), (31, 1080, 262, 0)], [(0, 1032, 300, 13), (0, 1025, 276, 11), (0, 1036, 251, 0)]): mc('cabeca', q)
# ---- pelo das costas, dos ombros e das patas
for a, X, Y in ((0, 1114, 263), (0, 1140, 272), (0, 1168, 285), (0, 1196, 303), (0, 1222, 326)): mc('tronco' if X < 1150 else 'quadril', [(a, X - 16, Y + 8, 22), (a, X + 8, Y + 3, 20), (a, X + 34, Y + 14, 0)], h=.55)
for a, X, Y in ((40, 1124, 276), (46, 1152, 292), (46, 1182, 309), (42, 1210, 332)): mc('tronco' if X < 1150 else 'quadril', [(a, X - 12, Y + 5, 14), (a + 6, X + 8, Y + 6, 10), (a + 9, X + 28, Y + 20, 0)])
mc('quadril', [(0, 1238, 344, 20), (0, 1252, 376, 17), (0, 1246, 412, 0)], h=.7); mc('quadril', [(16, 1236, 346, 14), (24, 1248, 372, 11), (22, 1244, 398, 0)])
for q in ([(98, 1110, 296, 13), (108, 1118, 320, 9), (108, 1126, 344, 0)], [(108, 1112, 336, 13), (119, 1120, 358, 9), (119, 1128, 380, 0)]): mc('braco', q)
mc('antebraco', [(112, 1112, 388, 11), (118, 1124, 410, 8), (114, 1126, 432, 0)]); mc('coxa', [(66, 1180, 384, 14), (75, 1176, 408, 10), (70, 1172, 434, 0)]); mc('coxa', [(60, 1212, 380, 14), (68, 1224, 404, 10), (62, 1228, 430, 0)])
# ---- cabeca com mandibula
LB = y_(338.5); Kr = rv.Cranio([rv.massa((0, y_(322), z_(1036)), (39 * K, 40 * K, 22 * K, 34 * K, 28 * K)), rv.massa((0, y_(333), z_(1010)), (16.5 * K, 11.5 * K, 13.5 * K, 16.5 * K, 26 * K), 2.3)], y_(333), LB, z_(1006.5), ceu=4 * K, solda=6); OV, KO = [], 58 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.55); t.cor(GE, (a > 26) & poli(X, Y, [(1014, 330), (1022, 318), (1036, 312), (1052, 318), (1040, 320), (1030, 324)])); olho_solto(t, OV, KO, '66a8cc', '12142a')
    d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 1002)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1062, 1056, 1046, 1035, 1025, 1017, 1011, 1006, 1002, 999, 997)], 3.6); m.pecas[-1]['P'][0] = p(0, 1064, 322); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1018, 339))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.35); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 7 * K) & (R.X(t.z) < 1007)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1008.5, 1005.5, 1003, 1000.5, 998.5)], 2.4, fundo=4 * K)
for o, a, X, Y0, Y1 in (('cabeca', 9, 1000, 336, 341.5), ('queixo', 7, 1001, 340, 333.5)): m.tubo(o, [(*p(a, X, Y0), 1.7 * K, 1.7 * K), (*p(a, X - .4, Y1), 0, 0)], creme, 6, par=True, tampa=False)
elip(m, 'cabeca', p(0, 996, 328), (6.4 * K, 4.4 * K, 4.6 * K), lambda t: t.cor(TINTA).img, False, 12)
# viseira marinho, em bico para cima nas pontas, e orelhas logo atras
def visa(t): t.cor(NO_); t.cor(NOE, t.r > .72); t.cor(GE, (t.r < .30)); return t.img
VS = [(0, 1000, 308, 320), (9, 1001, 306, 317.5), (18, 1005, 303, 313.5), (27, 1011, 300.5, 310), (36, 1019, 298, 306), (47, 1030, 295, 298)]; VI = [[p(a, X + e, Y0 + (Y1 - Y0) * f) for a, X, Y0, Y1 in VS] for f, e in ((0, 3), (.5, -1.5), (1, 0))]; VI = [[tuple(V(*q) * V(-1, 1, 1)) for q in l[:0:-1]] + l for l in VI]; chapa(m, 'cabeca', VI, 5 * K, visa, (0, .3, 1), False, 2.4)
def ouvido(t): t.cor(CR); t.cor(CRE, t.n[..., 2] < -.3); t.cor(PS, (t.n[..., 2] > .8) & (R.Y(t.y) > 290)); return t.img
m.tubo('cabeca', [(*p(a, X, Y), b * K, d * K) for a, X, Y, b, d in ((27, 1022, 304, 7, 5), (30, 1022, 296, 9, 5.5), (32, 1022, 288, 7.5, 4.5), (33, 1022, 283, 0, 0))], ouvido, 11, (.3, 0, 1), True, 2.2)
# ---- movimento: ergue a frente, abre as velas e crava as duas patas no gelo
def crava(Z, pn, P):
    arma = {**P((.05, 0, .08, 0), None, (.05, 0, .05, 0)), 'pos': (0, 0, -.12), 'baixa': .26, 'quadril': (6, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (-10, 0, 0), **par('vela', -10, 0, -8)}; alto = {**P((.06, .44, .30, 14), None, (.06, 0, -.05, 0)), 'baixa': .03, 'leva': .05, 'quadril': (-24, 0, 0), 'tronco': (-10, 0, 0), 'cabeca': (8, 0, 0), **par('vela', -16, 0, -12)}
    bate = {**P((.10, 0, .34, 0), None, (.05, 0, -.08, 0)), 'leva': .12, 'baixa': .30, 'quadril': (10, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (-14, 0, 0), **par('vela', 12, 0, 8)}
    return cena((0, Z), (.22, arma), (.36, alto, 'bate'), (.43, {**alto, 'quadril': (-26, 0, 0)}), (.52, bate, 'cai'), (.60, {**bate, 'baixa': .24, **par('vela', -4, 0, -4)}, 'bate'), (.70, bate), (1, Z))
anima_quadrupede(m, 16, nuca=.5, queda='barriga', deitado={**par('braco', -36, 0, 16), **par('antebraco', -4), **par('mao', 34), **par('coxa', 54, 0, 24), **par('canela', 8), **par('pe', -46), 'cabeca': (4, 10, 5)}, marcha='passo', mexe={'vela': (3, 0, 4)}, cenas=dict(ataque=crava), tempos=dict(espera=2.8, andar=1.1, ataque=1.5))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 15 * K, y_(320.5), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .3, 1))
MED = rv.medidas('brancofaro', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(13 * K, 4), fim=round(z_(1005.5), 4), k=.08, teto=round(LB + 4 * K, 4), pintada=0), iris=[[168, 220, 238], [98, 164, 200], [44, 96, 136]], longe=5.4); MED['olho'] = plano(OV, 18)
CARAS = rv.caras(dict(abre=1.0, bravo=1.1, pupila=.6, boca=0, sorriso=0), feliz=dict(boca=.35, sorriso=0), animado=dict(abre=1.3, boca=.8, sorriso=0, bravo=.4), bravo=dict(boca=1., sorriso=0, bravo=1.5), assustado=dict(abre=1.6, boca=.5), piscadinha=dict(sorriso=0, boca=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
