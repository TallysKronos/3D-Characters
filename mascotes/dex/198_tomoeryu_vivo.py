"""198 Tomoeryu, adulto: guerreiro dragao de armadura noturna, coral e creme, elmo de prata com chifres de bambu em argola, dragoes de prata nos ombros, no peito e nos joelhos, saiote de pontas, nos de ouro, naginata e rabiola trancada; sem boca.
Medidas lidas na ficha com regua (perfil para a direita; frente com centro em X=852)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import tronco_, cranio
from dragao_pipa import rente_
from corpos import *
from lynx import saia_segue
from etrusco import tranca
from general_vivo import borda, gola
from potro import mecha
_NV, _CR, _OU, _CO, _PR = ('2e2450', '1d1536'), ('fbe8cc', 'd6b896'), ('f0b030', 'b0761a'), ('f8584e', 'be3a3e'), ('d2d2da', '94949f')
navy, creme, ouro, coral, prata = (dupla(*c) for c in (_NV, _CR, _OU, _CO, _PR)); NV, NVE, CR, CRE, OU, OUE, CO, COE, PR, PRE, TINTA = map(c1, (*_NV, *_CR, *_OU, *_CO, *_PR, '100c18')); VERDE = '3cd47c'
R = ReguaD(.0035, 1105, 478); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Tomoeryu', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1105, 250), p(0, 1105, 215), p(0, 1108, 145), p(52, 1096, 176), p(74, 1092, 222), p(90, 1096, 262), p(32, 1104, 262), p(48, 1102, 350), p(60, 1090, 430))
m.osso('saia', 'quadril', p(40, 1104, 246), True); m.osso('pano', 'quadril', p(0, 1138, 246)); m.osso('capa', 'quadril', p(28, 1080, 244), True); m.osso('lanca', 'mao_D', p(-94, 1102, 272)); m.osso('fita1', 'quadril', p(0, 1074, 246)); m.osso('fita2', 'fita1', p(0, 1056, 330))
# ---- corpo
TR = [(286, 1105, 1105, 0), (272, 1085, 1128, 22), (250, 1078, 1134, 29), (232, 1080, 1132, 28), (212, 1082, 1130, 27), (190, 1078, 1135, 33), (168, 1076, 1140, 41), (152, 1080, 1134, 37), (142, 1088, 1126, 20), (132, 1092, 1122, 13), (118, 1094, 1120, 12)]; fr = rente_(TR, 1)
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(NV); t.cor(NVE, (t.n[..., 1] < -.3) | (X < 1094)); f = (X > 1104) & (Y > 180) & (Y < 230); l = np.interp(Y, [180, 200, 230], [22, 13, 16]); t.cor(CO, f & (a > l) & (a < l + 11)); t.cor(CR, f & (a > l + 2.5) & (a < l + 9)); return t.img
tronco_(m, R, TR, (250, 216), corpo_, 1.7)
gola(m, p, K, 1107, 1, [(128, 15, 17, -2), (140, 21, 23, 4), (152, 33, 31, 8)], borda(*_NV, *_CO, .10, 0, .20), 'tronco', 4)
grade(m, p, K, 'tronco', ([(0, 1132, 150), (22, 1130, 147), (42, 1106, 148)], [(0, 1143, 170), (26, 1139, 168), (46, 1106, 168)], [(0, 1139, 196), (20, 1137, 190), (40, 1106, 186)]), borda(*_NV, *_CO, .13), esp=5, dens=1.7)
grade(m, p, K, 'tronco', ([(0, 1074, 143), (28, 1078, 146), (42, 1104, 150)], [(0, 1068, 174), (30, 1070, 172), (46, 1104, 170)], [(0, 1072, 206), (16, 1074, 196), (40, 1104, 188)]), borda(*_NV, *_CO, .13), (0, 0, -1), 5)
mascara(m, 'tronco', p(0, 1147, 172), (0, .10, 1), .60, *_PR, '100c18', VERDE, 'dragao', False, 3.); no_bola(m, 'tronco', p(30, 1139, 159), 8.5 * K, *_OU, (.3, .1, 1))
# ---- cinto e nos
def faix(t): t.cor(CO); t.cor(COE, t.n[..., 1] < -.1); return t.img
for Y, r, c in ((226, 5.5, faix), (238, 5.5, ouro)): friso(m, 'quadril', [p((np.interp(Y, [212, 232, 250], [27, 28, 29]) + 5) * np.sin(g), 1106 + 32 * np.cos(g), Y + 5 * max(0, np.cos(g)) ** 2) for g in np.linspace(0, 2 * np.pi, 19)[:-1]], r * K, c, False, 7, True)
no_bola(m, 'quadril', p(0, 1143, 240), 14 * K, *_OU, (0, 0, 1), False); no_bola(m, 'quadril', p(35, 1108, 236), 9.5 * K, *_OU, (1, 0, .2))
for a, X, Y in ((21, 1142, 260), (40, 1124, 254)): friso(m, 'saia', [p(a * .8, X - 3, 238), p(a, X, Y)], 2.6 * K, coral, True, 5); no(m, 'saia', p(a, X + 1, Y), 6.5 * K, ouro, (0, 1, 0), True, 8)
# ---- saiote de pontas
fo, fn = folha_(*_CR, *_CO, .15), folha_(*_NV, *_CO, .13)
petala(m, p, K, 'pano', [(0, 1138, 248, 13), (0, 1148, 296, 23), (0, 1149, 322, 21), (0, 1146, 360, 0)], fo, (0, 0, 1), False, 5, 8, 1.7)
for L, c, o in (([(20, 1136, 248, 10), (38, 1140, 292, 17), (54, 1136, 336, 0)], fn, (.4, 0, 1)), ([(30, 1126, 246, 13), (62, 1128, 300, 20), (84, 1122, 344, 0)], fo, (.7, 0, .7)), ([(36, 1106, 246, 14), (74, 1104, 300, 20), (104, 1098, 344, 0)], fn, (1, .2, 0)), ([(34, 1092, 246, 15), (68, 1078, 304, 22), (92, 1062, 358, 0)], fo, (.8, .1, -.6)), ([(18, 1082, 248, 15), (36, 1060, 304, 22), (50, 1042, 360, 0)], fn, (.3, .1, -1))): petala(m, p, K, 'saia', L, c, o, True, 5, 8, 1.5)
for L in ([(26, 1080, 240, 10), (66, 1042, 268, 24), (96, 1014, 296, 20), (118, 994, 326, 0)], [(20, 1078, 246, 10), (44, 1042, 292, 22), (62, 1020, 330, 17), (74, 1008, 362, 0)]): petala(m, p, K, 'capa', L, folha_(*_CO, *_CR, .10), (.4, .6, -.7), True, 4, 6, 1.4)
# ---- ombreiras de dragao sobre placa de borda coral
placa3(m, p, K, 'braco', [(44, 1124, 164), (58, 1110, 152), (70, 1094, 150), (78, 1078, 156), (80, 1064, 168)], [(56, 1130, 180), (80, 1118, 174), (92, 1096, 174), (92, 1072, 180), (84, 1056, 190)], [(58, 1124, 194), (86, 1116, 198), (112, 1090, 210), (104, 1066, 208), (88, 1050, 212)], 6, borda(*_NV, *_CO, .20, 0, 0, .55), (.8, .4, 0), 9, dens=1.4)
ombro_dragao(m, p(78, 1102, 156), (-.70, -.30, .64), .0022, *_PR, '100c18', VERDE)
for L in ([(82, 1078, 158, 9), (100, 1062, 142, 10), (108, 1052, 116, 0)], [(64, 1072, 150, 8), (72, 1058, 138, 9), (74, 1048, 120, 0)]): petala(m, p, K, 'braco', L, folha_(*_CO, *_NV, .24), (.3, .2, 1), True, 5, 6, 1.4)
# ---- bracos
def bra(t): Y = R.Y(t.y); s = volta(t, 235) > .4; t.cor(CR); t.cor(CRE, s); q = Y > 214; t.cor(NV, q); t.cor(NVE, q & s); b = q & (volta(t, 70) > .80); t.cor(CR, b); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((52, 1096, 170, 19, 21), (61, 1095, 194, 18, 20), (70, 1093, 214, 14, 16), (77, 1092, 230, 17, 18), (84, 1094, 248, 14, 15), (90, 1096, 262, 11, 12))], (220, 260), bra, 1.6, 12)
bc = borda(*_CO, *_CR, .22, som=.6); cano(m, p, K, 'antebraco', (72, 1092, 214), (90, 1096, 262), ((.02, 20, 16), (.30, 21, 0)), (-172, 172), 5, bc, 13, 1.4); cano(m, p, K, 'antebraco', (72, 1092, 214), (90, 1096, 262), ((.78, 16, 5), (1.02, 17, 0)), (-172, 172), 5, bc, 13, 1.4)
for s in (1, -1): punho_v(m, p(94 * s, 1102, 272), K, .95, s, creme, creme)
# ---- pernas
def per(t): Y = R.Y(t.y); s = volta(t, 235) > .45; t.cor(NV); t.cor(NVE, s); w = volta(t, 60 - .5 * (Y - 300)); b = (Y < 336) & (w > .86); t.cor(CO, (Y < 336) & (w > .78)); t.cor(CR, b); b = (Y > 370) & (volta(t, 200) > .90); t.cor(CR, b); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((32, 1104, 258, 26, 32), (39, 1104, 296, 27, 31), (45, 1103, 328, 22, 25), (48, 1102, 350, 19, 21), (55, 1095, 380, 23, 26), (59, 1091, 406, 18, 20), (60, 1090, 430, 14, 15), (61, 1090, 446, 16, 17))], (350, 428), per, 1.6, 14)
meia(m, p, K, 'canela', [(48, 1102, 326, 25, -16), (50, 1102, 344, 27, 0)], (-86, 86), 5, borda(*_NV, *_CO, .16, 0, .30), 11); meia(m, p, K, 'canela', [(50, 1101, 360, 23.5, 2), (54, 1096, 380, 25.5, 10), (57, 1093, 396, 21.5, 26)], (-172, 172), 5, borda(*_CR, *_CO, .14, 0, .16, .6), 13)
mascara(m, 'canela', p(52, 1130, 352), (.16, .12, 1), .52, *_PR, '100c18', VERDE, 'dragao', True, 2.8)
meia(m, p, K, 'canela', [(60, 1090, 424, 21, -12), (61, 1090, 440, 23, -4)], (-172, 172), 6, bc, 13); no_bola(m, 'canela', p(82, 1095, 434), 8.5 * K, *_OU, (1, 0, .35)); pe_armado(m, p, K, 70, 1070, 1162, 442, 478, 30, navy, creme)
# ---- rabiola trancada
no_bola(m, 'quadril', p(0, 1070, 240), 11 * K, *_OU, (0, 0, -1), False); tranca(m, 'fita1', [p(0, 1072, 246), p(0, 1054, 288), p(0, 1048, 330)], 5.6 * K, navy, 9 * K); tranca(m, 'fita2', [p(0, 1048, 328), p(0, 1044, 366), p(0, 1040, 400)], 5.2 * K, navy, 9 * K); no(m, 'fita2', p(0, 1040, 404), 9 * K, ouro, (0, 1, 0), False, 9)
for s in (1, -1): petala(m, p, K, 'fita2', [(2 * s, 1040, 410, 3), (13 * s, 1036, 436, 11), (18 * s, 1032, 470, 0)], folha_(*_CO, *_CR, .12), (.25 * s, 0, -1), False, 4, 4, 1.5)
# ---- naginata (em pe; h = pontos acima da mao)
q_ = lambda h, r, r2=None, a=0.: (*p(-94 + a, 1102, 272 - h), r * K, (r if r2 is None else r2) * K)
m.tubo('lanca', [q_(-219, 5.2), q_(100, 5.2)], navy, 8, (0, 0, 1), livre=True)
for h, r in ((-213, 8), (-150, 7.5), (-60, 7.5), (46, 7.5), (96, 9)): m.tubo('lanca', [q_(h - 6, r * .8), q_(h - 4, r), q_(h + 4, r), q_(h + 6, r * .8)], ouro, 9, (0, 0, 1), livre=True)
def gume(t): t.cor(CR); t.cor(CRE, t.c > .72); t.cor(CO, t.c < .30); q = t.r < .22; t.cor(NV, q); t.cor(OU, abs(t.r - .22) < .025); b = t.r > .66 + .20 * t.c; t.cor(PR, b & (t.c >= .30)); return t.img
G = [(98, 5, 0), (116, 13, 2), (134, 12, 3), (142, 16, 2), (164, 17, -4), (186, 15, -15), (204, 10, -28), (222, .4, -46)]; chapa(m, 'lanca', [[p(-94 + x - w, 1102, 272 - h - .18 * w), p(-94 + x + w * .1, 1102 + 3.2 * min(1, w / 8), 272 - h), p(-94 + x + w, 1102, 272 - h + .18 * w)] for h, w, x in G], 6 * K, gume, (0, 0, 1), False, 2.2)
for x, h in ((-13, 134), (17, 134)): no(m, 'lanca', q_(h, 1, 1, x)[:3], 5.5 * K, ouro, (1, 0, 0), False, 8)
# ---- cabeca: elmo de prata, viseira funda, barbatanas e chifres de bambu
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(PR); t.cor(PRE, (t.n[..., 1] < -.35) | (X < 1104)); f = X > 1108; t.cor(TINTA, f & (Y > 113 - .10 * a) & (Y < 123.5 - .16 * a)); q = f & (Y > 124)
    for y in (129.5, 136): t.cor(TINTA, q & (abs(Y - y + .22 * a) < .8))
    t.cor(NV, (X < 1100) & (Y > 112)); return t.img
cranio(m, R, [(94, 1118, 1118, 0), (98, 1102, 1132, 10), (106, 1096, 1142, 16), (116, 1096, 1146, 17.5), (126, 1098, 1144, 17), (135, 1102, 1141, 14), (142, 1108, 1138, 8), (145, 1122, 1122, 0)], cara, 5.)
def bic(t): t.cor(PR); t.cor(PRE, t.n[..., 1] < -.1); t.cor(TINTA, (R.X(t.z) > 1144) & (abs(abs(t.x) / K - 3) < 1.1) & (t.n[..., 1] > 0)); return t.img
m.tubo('cabeca', [(*p(0, 1100, 101), 11 * K, 5 * K), (*p(0, 1118, 102), 17 * K, 7.5 * K), (*p(0, 1134, 107), 16 * K, 7 * K), (*p(0, 1147, 113), 10 * K, 6 * K), (*p(0, 1154, 117), 5 * K, 4 * K), (*p(0, 1157, 121), 0, 0)], bic, 10, (0, 1, 0), livre=True, dens=3.8)
for q in ([(0, 1120, 98, 5), (0, 1106, 90, 6), (0, 1090, 82, 0)], [(8, 1118, 100, 5), (12, 1104, 95, 5.5), (15, 1090, 90, 0)]): mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], prata, .6, q[1][0] > 0, 6, 1.5)
for L in ([(16, 1112, 112, 7), (24, 1098, 104, 8), (31, 1080, 88, 0)], [(17, 1110, 119, 6), (26, 1094, 116, 7), (33, 1080, 110, 0)], [(16, 1108, 126, 5), (23, 1096, 127, 6), (28, 1084, 128, 0)]): petala(m, p, K, 'cabeca', L, folha_(*_NV, *_CO, .22), (.7, .1, .7), True, 3.5, 4, 1.8)
HC = suave(np.array([(5, 1128, 102, 4.4), (11, 1120, 82, 4.5), (28, 1100, 66, 4.5), (47, 1080, 68, 4.3), (60, 1066, 84, 4.), (61, 1066, 104, 3.4), (50, 1076, 120, 2.6), (34, 1090, 128, 0)], float), 3); HC[:, 3] = np.maximum(HC[:, 3], 0); HP = [V(*p(*x[:3])) for x in HC]; HT = list(uni(np.gradient(np.array(HP), axis=0)))
m.tubo('cabeca', [(*q, x[3] * K, x[3] * K) for q, x in zip(HP, HC)], ouro, 7, (.13, .31, .94), True, 1.2, tang=HT, tampa=False)
for i in (3, 7, 11, 14): no(m, 'cabeca', tuple(HP[i]), HC[i][3] * 1.35 * K, ouro, tuple(HT[i]), True, 7, .8)
# ---- movimento: naginata em pe ao lado; golpe em arco
cs, fs = repouso(m); FD = lambda b=0.: aponta(m, 'D', (.36, -.90, .24 + .03 * b), (.22, -.34, .92)); firme = lambda f=0., b=0.: {**aponta(m, 'E', (.44, -.88, -.10 + .03 * b), (.22, -.92, .30)), **FD(b)}
def arco_(Z, pn):
    Z = {**Z, **firme()}; L = lambda c, f, pose: mira(m, pose, 'D', c, f)
    arma = {**mira(m, L((.80, .20, -.56), (.30, .90, .20), {**pes((.06, 0, .22, 0), (.10, 0, -.28, 8)), 'baixa': .24, 'leva': -.04, 'quadril': (0, -18, 0), 'tronco': (-6, -22, 0), 'cabeca': (4, 36, 0)}), 'E', (.45, -.45, .77), (-.30, .25, .92)), 'lanca': (-38, 0, 0), 'fita1': (24, 0, 0), 'fita2': (12, 0, 0)}
    bate = {**mira(m, L((.15, -.30, .94), (-.10, -.25, .96), {**pes((.06, 0, .56, 0), (.10, 0, -.48, 28)), 'baixa': .36, 'leva': .10, 'quadril': (4, 20, 0), 'tronco': (16, 28, 0), 'cabeca': (-16, -44, 0)}), 'E', (.80, -.45, -.38), (.50, -.70, .20)), 'lanca': (98, 0, 0), 'fita1': (34, 0, 0), 'fita2': (16, 0, 0)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'baixa': .30, 'lanca': (-50, 0, 0)}), (.48, bate, 'bate'), (.66, {**bate, 'leva': .11}), (.86, {**Z, 'baixa': .14}), (1, Z))
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=20, pesado=.4, cenas=dict(ataque=arco_), troca=dict(espera=lambda f: firme(f, S(f)), andar=lambda f: {**FD(S(f, 2)), 'lanca': (20, 0, 0)}, dano=lambda f: {**FD(), 'lanca': (46 * np.sin(np.pi * min(1, max(0, f))) ** .6, 0, 0)}, queda=lambda f: {**FD(), 'lanca': (72 * min(1, max(0, (f - .12) / .22)), 0, 0), 'fita1': (46 * min(1, max(0, (f - .12) / .25)), 0, 0), 'fita2': (26 * min(1, max(0, (f - .12) / .25)), 0, 0)}), tempos=dict(ataque=1.5), mexe={'saia': (2, 0, 2), 'pano': (3, 0, 0), 'capa': (3, 2, 3), 'fita1': (5, 0, 3), 'fita2': (7, 0, 4)})
nivela(m, 'lanca'); saia_segue(m, ['pano'], ['saia'], teto=45)
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 14, 6.4 * K, 2.6 * K; OC, NO = rv.pousa(m, cara, 9.5 * K, R.p(0, 0, 118.5)[1], .012); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, VERDE, '100c18', '100c18', (-.022, .0015, .0026, .0038, .0046))
MED = rv.medidas('tomoeryu', OC, NO, KO, iris=[[170, 255, 200], [60, 212, 124], [20, 140, 76]], longe=4.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 8, .0050)
CARAS = rv.caras(dict(abre=1.45, bravo=.8, pupila=.12, boca=0, sorriso=0), bravo=dict(bravo=1.4), dormindo=dict(arco=.2))
for c_ in CARAS.values(): c_.update(boca=0, pupila=.12)      # elmo sem boca; olho de luz
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
