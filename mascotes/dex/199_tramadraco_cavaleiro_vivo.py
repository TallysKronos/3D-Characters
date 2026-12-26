"""199 Tramadraco cavaleiro, adulto: cavaleiro dragao de armadura roxa e creme, elmo de bico com dois chifres, cristal de pipa no peito, ombreiras em asa de borda de ouro, capa rasgada, espada de no de ouro e rabiola de duas etiquetas; sem boca.
Medidas lidas na ficha com regua (perfil para a direita; frente com centro em X=828)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import tronco_, cranio
from dragao_pipa import rente_, etiqueta
from corpos import *
from general_vivo import borda, gola
from guerreiro_vivo import dedos, fecha as fecha_mao
from potro import mecha
_RX, _CR, _OU, _CO, _JU = ('3c2264', '27143f'), ('fbe4c8', 'd8b494'), ('f6b42c', 'bd7c16'), ('fb6a5e', 'c44448'), ('6a2440', '481428')
roxo, creme, ouro, coral, junta = (dupla(*c) for c in (_RX, _CR, _OU, _CO, _JU)); RX, RXE, CR, CRE, OU, OUE, CO, COE, JU, JUE, TINTA = map(c1, (*_RX, *_CR, *_OU, *_CO, *_JU, '140a1c'))
R = ReguaD(.0039, 1095, 440); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Tramadraco', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1096, 262), p(0, 1096, 225), p(0, 1104, 142), p(62, 1090, 178), p(72, 1086, 212), p(90, 1094, 266), p(26, 1098, 272), p(49, 1096, 328), p(66, 1090, 396))
m.osso('capa', 'tronco', p(50, 1062, 152), True); m.osso('capa_b', 'capa', p(92, 1030, 280), True); m.osso('espada', 'mao_D', p(-95, 1102, 284)); m.osso('fita1', 'quadril', p(-30, 1074, 262)); m.osso('fita2', 'fita1', p(-74, 1030, 296))
# ---- corpo
TR = [(302, 1100, 1100, 0), (286, 1082, 1118, 17), (262, 1074, 1130, 32), (240, 1076, 1130, 35), (222, 1078, 1130, 35), (200, 1074, 1136, 42), (175, 1072, 1140, 50), (158, 1076, 1132, 46), (146, 1084, 1122, 26), (136, 1088, 1118, 16), (122, 1090, 1118, 14)]; fr = rente_(TR, 1); tr_ = rente_([(y, f, b, l) for y, b, f, l in TR], -1)
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.3) | (X < 1088)); f = X > 1096; b = f & (abs(Y - 214 + .62 * a) < 5 - .06 * a) & (a < 40); t.cor(CR, b); b = f & (Y > 236) & (a > 15) & (a < 29) & (Y < 284); t.cor(CO, b); t.cor(COE, b & (Y > 268)); return t.img
tronco_(m, R, TR, (262, 226), corpo_, 1.7)
gola(m, p, K, 1103, 1, [(128, 19, 21, -4), (140, 24, 25, 4), (152, 34, 32, 8)], borda(*_RX, *_OU, .06, 0, .20), 'tronco', 4)
pl = lambda t: (t.cor(CR), t.cor(CRE, (t.c > .58) | (t.r > .86)), t.cor(CRE, t.c > .995), t.img)[-1]
grade(m, p, K, 'tronco', ([(0, 1134, 142), (26, 1132, 140), (48, 1112, 140), (58, 1090, 142)], [(0, 1147, 164), (28, 1142, 160), (52, 1118, 158), (62, 1090, 160)], [(0, 1147, 184), (26, 1142, 176), (48, 1118, 174), (56, 1090, 178)], [(0, 1142, 200), (20, 1139, 190), (40, 1120, 184), (52, 1090, 188)]), pl, esp=6, dens=1.8)
grade(m, p, K, 'tronco', ([(0, 1072, 146), (34, 1072, 146), (58, 1090, 146)], [(0, 1068, 172), (36, 1070, 168), (62, 1090, 168)], [(0, 1070, 200), (22, 1072, 190), (52, 1090, 186)]), pl, (0, 0, -1), 6)
grade(m, p, K, 'tronco', ([(a, fr(a, Y, 5), Y) for a, Y in ((0, 236), (20, 224), (34, 214), (37, 210))], [(a, fr(a, Y, 8), Y) for a, Y in ((0, 247), (20, 235), (34, 225), (37, 222))], [(a, fr(a, Y, 5), Y) for a, Y in ((0, 258), (20, 246), (34, 236), (37, 233))]), pl, esp=5)
petala(m, p, K, 'quadril', [(0, 1134, 248, 9), (0, 1138, 266, 13), (0, 1134, 280, 9), (0, 1126, 302, 0)], folha_(*_CR), (0, 0, 1), False, 5, 9, 1.6)
petala(m, p, K, 'quadril', [(30, 1126, 244, 10), (42, 1122, 262, 13), (52, 1112, 286, 0)], folha_(*_CR), (.6, 0, .8), True, 5, 8, 1.4); petala(m, p, K, 'quadril', [(30, 1078, 244, 12), (44, 1074, 264, 15), (54, 1074, 292, 0)], folha_(*_RX, *_CR, .22), (.6, 0, -.8), True, 5, 8, 1.4)
cristal(m, 'tronco', p(0, 1147, 166), (0, .10, 1), 17.5 * K, 25 * K, 3 * K, ('fbe4c8', 'fbe4c8', 'd8b494', 'd8b494'), creme, 1.6 * K); q = cristal(m, 'tronco', p(0, 1151, 166), (0, .10, 1), 13 * K, 19 * K, 9 * K, ('ffd24a', 'fbb42a', 'e08c14', 'b8640c'), ouro, 2.4 * K)
for L in ([(30, 1108, 150, 13), (46, 1100, 138, 11), (58, 1088, 118, 0)], [(26, 1080, 150, 14), (42, 1068, 136, 12), (56, 1054, 112, 0)]): petala(m, p, K, 'tronco', L, folha_(*_CR), (.4, .3, 1), True, 6, 8, 1.4)
# ---- ombreira em asa de borda de ouro
def omb(t): e = t.c > .56; t.cor(RX); t.cor(RXE, e); b = (t.r > .60) & (t.r < .86); t.cor(CR, b); t.cor(CRE, b & e); b = (t.r < .15 + .05 * np.sin(np.pi * t.c)) | (t.r >= .86) & (t.c < .72); t.cor(OU, b); t.cor(OUE, b & e); b = (t.r >= .86) & (t.c >= .72); t.cor(CRE, b); t.cor(RXE, t.c > .995); return t.img
placa3(m, p, K, 'braco', [(42, 1118, 170), (54, 1108, 143), (76, 1084, 123), (106, 1048, 117), (134, 1006, 142)], [(54, 1128, 164), (80, 1126, 152), (106, 1096, 152), (118, 1052, 158), (117, 1020, 170)], [(54, 1118, 172), (72, 1120, 180), (96, 1098, 194), (112, 1062, 204), (122, 1022, 217)], 7, omb, (.7, .5, .2), 9, dens=1.6)
# ---- bracos
def bra(t): Y = R.Y(t.y); s = volta(t, 235) > .4; t.cor(RX); t.cor(RXE, s); b = (Y < 200) & (abs(Y - 188 - 9 * volta(t, 60)) < 5) | (Y > 220) & (abs(((Y - 222 - 12 * volta(t, 40)) / 25) % 1 - .3) < .22); t.cor(CR, b); t.cor(CRE, b & s); j = (Y > 203) & (Y < 219); t.cor(JU, j); t.cor(JUE, j & s); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((58, 1090, 168, 21, 23), (65, 1088, 188, 22, 24), (71, 1086, 208, 15, 17), (74, 1085, 222, 20, 22), (79, 1086, 240, 24, 25), (86, 1090, 257, 17, 18), (90, 1094, 268, 13, 14))], (212, 265), bra, 1.7, 13)
cano(m, p, K, 'antebraco', (79, 1086, 238), (90, 1094, 268), ((.46, 20.5, 14), (.74, 18.5, 0), (1.02, 20, -4)), (-172, 172), 5, pl, 13, 1.4); petala(m, p, K, 'antebraco', [(92, 1078, 244, 9), (98, 1070, 226, 8), (98, 1064, 206, 0)], folha_(*_CR), (.9, 0, .3), True, 5, 6)
fecha_mao(m, p(-95, 1102, 284), K, 1.12, -1, creme, creme); dedos(m, p(93, 1097, 268), K, 1.02, 1, roxo, creme, creme)
# ---- pernas
def per(t): Y = R.Y(t.y); s = volta(t, 235) > .45; t.cor(RX); t.cor(RXE, s); b = (Y < 316) & (abs(((Y - 262 - 24 * volta(t, 50)) / 34) % 1 - .3) < .20) | (Y > 336) & (abs(((Y - 338 - 16 * volta(t, 20)) / 30) % 1 - .3) < .20); t.cor(CR, b); t.cor(CRE, b & s); j = (Y > 319) & (Y < 333); t.cor(JU, j); t.cor(JUE, j & s); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((26, 1098, 262, 25, 31), (35, 1100, 286, 28, 33), (43, 1098, 308, 22, 25), (49, 1096, 327, 17, 19), (57, 1092, 350, 23, 25), (63, 1090, 374, 19, 20), (66, 1089, 394, 14, 15), (67, 1089, 408, 16, 17))], (326, 392), per, 1.7, 14)
meia(m, p, K, 'canela', [(50, 1097, 322, 22, -18), (54, 1096, 338, 25, 0), (58, 1093, 354, 25, 18)], (-80, 120), 5, pl, 11); cristal(m, 'canela', p(60, 1122, 332), (.42, .05, .90), 12 * K, 19 * K, 5 * K, ('ff7c6c', 'fb6a5e', 'd8524e', 'c44448'), creme, 3 * K, True)
meia(m, p, K, 'canela', [(66, 1089, 384, 20.5, -16), (67, 1089, 399, 19.5, 0), (69, 1090, 414, 25, 10)], (-172, 172), 5, pl, 15); pe_armado(m, p, K, 74, 1062, 1158, 408, 440, 35, roxo, creme)
# ---- capa rasgada
capa_rasgada(m, p, K, [(0, 1058, 154), (16, 1058, 153), (34, 1057, 152), (52, 1057, 150), (68, 1056, 152), (82, 1048, 158), (94, 1040, 166), (104, 1032, 176), (112, 1026, 188)], [(0, 1048, 330), (26, 1040, 372), (52, 1028, 400), (80, 1014, 436), (106, 1000, 436), (130, 986, 420), (152, 974, 384), (172, 964, 348), (188, 956, 312)], _RX, _CR, (.70, .98, .72, 1, .80, 1, .74, 1, .92), .20, arco=10)
# ---- espada baixa, com no de ouro na guarda
H, d = V(*p(-95, 1102, 284)), uni(V(.06, -.50, .86)); lado = uni(np.cross(d, V(1, 0, 0))); lado = lado if lado[1] > 0 else -lado; e = lambda s, b=0., x=0.: tuple(H + (d * s + lado * b + V(1, 0, 0) * x) * K); TG = [tuple(d)] * 9
m.tubo('espada', [(*e(-34), 6 * K, 6 * K), (*e(28), 6 * K, 6 * K)], lambda t: (t.cor(RX), t.cor(RXE, (t.v * 7) % 1 < .35), t.img)[-1], 8, (1, 0, 0), livre=True, tang=TG[:2]); m.tubo('espada', [(*e(s), r * K, r * K) for s, r in ((-44, 5), (-41, 10), (-33, 10), (-30, 6))], ouro, 9, (1, 0, 0), livre=True, tang=TG[:4])
def lam(t): h = t.c - .5; t.cor(CR); t.cor(CRE, h > .02); b = (abs(h) < .13) & (t.r < .86); t.cor(OU, b); t.cor(RX, (abs(h) < .085) & (t.r < .82)); return t.img
lamina(m, 'espada', [(*e(s), w * K) for s, w in ((30, 13), (44, 16), (120, 14), (186, 12), (214, .4))], 6 * K, lam, (-1, 0, 0), 2.5 * K, False, 2.2)
for s in (1, -1): lamina(m, 'espada', [(*e(28 + a, b * s), w * K) for a, b, w in ((0, 4, 8), (8, 22, 8), (-4, 40, 5), (-14, 52, .4))], 7 * K, folha_(*_CR, *_OU, .16), (-1, 0, 0), 3 * K, False, 1.4)
no_laco(m, 'espada', e(30, 0, -7), 13 * K, 4 * K, ouro, (-1, 0, 0), 4); no_laco(m, 'espada', e(30, 0, 7), 13 * K, 4 * K, ouro, (1, 0, 0), 4)
# ---- rabiola de pipa
petala(m, p, K, 'fita1', [(-28, 1076, 258, 9), (-46, 1056, 272, 12), (-62, 1040, 288, 8), (-74, 1030, 296, 3)], folha_(*_RX), (-.6, .7, -.3), False, 5, 4, 1.4); no_laco(m, 'fita2', p(-76, 1028, 299), 10 * K, 3.4 * K, ouro, (-.7, 0, -.6), 4)
for x, Xf in ((-88, 1034), (-72, 1014)): friso(m, 'fita2', [p(-76, 1028, 300), p((x - 76) / 2, (Xf + 1028) / 2, 318), p(x, Xf, 330)], 2.6 * K, ouro, False, 6); etiqueta(m, 'fita2', p(x, Xf, 328), p(x, Xf, 366), 10 * K, 3 * K, (-.7, 0, -.7), 'v', RX)
# ---- cabeca: rosto roxo, elmo de bico, chifres
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (X < 1098) | (t.n[..., 1] < -.35)); f = X > 1112; t.cor(CR, f & (abs(a - 2.6 - .10 * (Y - 116)) < 1.0) & (Y > 113)); t.cor(CR, (X > 1100) & (Y > 133 - .2 * a)); t.cor(CRE, (X > 1100) & (Y > 138)); t.cor(CR, poli(X, Y, [(1092, 112), (1102, 110), (1107, 124), (1110, 134), (1104, 134), (1094, 124)])); t.cor(OU, poli(X, Y, [(1093, 113), (1099, 111), (1103, 120), (1098, 125)])); return t.img
cranio(m, R, [(100, 1106, 1106, 0), (104, 1092, 1124, 13), (112, 1088, 1134, 18), (122, 1090, 1136, 17), (131, 1096, 1132, 13), (139, 1104, 1127, 7), (143, 1116, 1116, 0)], cara, 4.6)
def bic(t): X, a = R.X(t.z), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.1); t.cor(CRE, (a < 1.2) & (X < 1130)); return t.img
m.tubo('cabeca', [(*p(0, 1088, 107), 15 * K, 5 * K), (*p(0, 1104, 103), 20 * K, 7.5 * K), (*p(0, 1122, 105), 21 * K, 7.5 * K), (*p(0, 1136, 109), 15 * K, 6.5 * K), (*p(0, 1146, 115), 8 * K, 5.5 * K), (*p(0, 1151, 126), 0, 0)], bic, 10, (0, 1, 0), livre=True, dens=3.4)
def chi(t): t.cor(RX); t.cor(RXE, t.n[..., 1] < -.3); b = t.n[..., 0] * np.sign(t.x) > .35; t.cor(CR, b & (t.v < .86)); return t.img
mecha(m, 'cabeca', R, [(9 * K, 1114, 104, 6.5), (12 * K, 1100, 99, 8), (16 * K, 1088, 90, 6.8), (18 * K, 1081, 78, 4.8), (24 * K, 1066, 64, 0)], chi, .62, True, 8, 1.8); mecha(m, 'cabeca', R, [(0, 1128, 101, 5), (0, 1112, 95, 6), (0, 1092, 90, 0)], creme, .5, False, 6, 1.6); mecha(m, 'cabeca', R, [(18 * K, 1124, 110, 4), (21 * K, 1106, 110, 5.5), (26 * K, 1086, 116, 0)], creme, .5, True, 6, 1.6)
mecha(m, 'cabeca', R, [(16 * K, 1100, 108, 5), (22 * K, 1086, 106, 6), (27 * K, 1072, 100, 0)], ouro, .6, True, 6, 1.4)
# ---- movimento: espada baixa a frente, golpe de cima para baixo
cs, fs = repouso(m); BD = lambda b=0.: aponta(m, 'D', (.42, -.90, -.10 + .03 * b), (.12, -.80, .58)); BE = lambda b=0.: aponta(m, 'E', (.40, -.90, -.14 + .03 * b), (.20, -.90, .38)); firme = lambda f=0., b=0.: {**BE(b), **BD(b)}
def corta(Z, pn):
    Z = {**Z, **firme()}; L = lambda c, f, pose: mira(m, pose, 'D', c, f)
    arma = {**mira(m, L((.80, .30, -.52), (.20, .97, -.10), {**pes((.06, 0, .20, 0), (.10, 0, -.26, 8)), 'baixa': .20, 'leva': -.04, 'quadril': (0, -16, 0), 'tronco': (-6, -20, 0), 'cabeca': (4, 32, 0)}), 'E', (.50, -.40, .76), (-.20, .20, .95)), 'espada': (-150, 0, 0)}
    bate = {**mira(m, L((.10, -.45, .89), (-.20, -.45, .87), {**pes((.06, 0, .54, 0), (.10, 0, -.46, 28)), 'baixa': .36, 'leva': .10, 'quadril': (4, 18, 0), 'tronco': (20, 26, 0), 'cabeca': (-20, -40, 0)}), 'E', (.80, -.40, -.44), (.60, -.60, .10)), 'espada': (8, 0, 0)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'baixa': .26, 'espada': (-162, 0, 0)}), (.48, bate, 'bate'), (.66, {**bate, 'leva': .11}), (.86, {**Z, 'baixa': .14}), (1, Z))
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=19, pesado=.7, cenas=dict(ataque=corta), troca=dict(espera=lambda f: firme(f, S(f)), vitoria=lambda f: {'espada': (-118, 0, 0)}, queda=lambda f: {'espada': (22 * min(1, max(0, (f - .12) / .22)), 0, 0)}), tempos=dict(ataque=1.5), mexe={'capa': (2, 2, 2), 'capa_b': (4, 2, 3), 'fita1': (4, 0, 4), 'fita2': (6, 0, 5)})
nivela(m, 'espada')
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 14, 7.6 * K, 3.6 * K; OC, NO = rv.pousa(m, cara, 10.5 * K, R.p(0, 0, 118)[1], .014); NO = uni(NO * V(1, .3, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'fcb42c', '3c2264', '140a1c', (-.022, .0018, .0032, .0046, .0056))
MED = rv.medidas('tramadraco', OC, NO, KO, iris=[[255, 214, 92], [246, 172, 36], [188, 104, 12]], longe=4.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 8, .0055)
CARAS = rv.caras(dict(abre=1.5, bravo=.7, pupila=.30, boca=0, sorriso=0), bravo=dict(bravo=1.4), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # elmo sem boca
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
