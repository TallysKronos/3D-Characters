"""391 Selacrabio, adulto Agua: guerreiro enfaixado de armadura turquesa e roxa com friso de ouro, elmo de chifres em crescente, mascara creme de olho rosa, dois canhoes de lacre no lugar das maos (um lacrado, um aberto), vela em meia-lua com varetas nas costas e corda trancada com medalha. Mascara sem boca.
Medidas lidas na ficha com regua (frente com centro em X=780; perfil para a esquerda)."""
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
from chas_vivo import tronco_, cranio
from dragao_pipa import rente_
from selacra import *
from lobo_vivo import folha_, petala, meia
R = Regua(.0066, 1044, 486); K = R.k; I = np.interp; m = Mascote('Selacrabio', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
E0, E1 = (91, 1074, 298), (111, 990, 332)
bipede(m, p(0, 1044, 322), p(0, 1044, 290), p(0, 1036, 212), p(66, 1050, 228), p(*E0), p(*E1), p(30, 1045, 328), p(45, 1041, 388), p(62, 1046, 462))
m.osso('vela', 'tronco', p(0, 1090, 190)); m.osso('pano', 'quadril', p(0, 1000, 308)); m.osso('pano2', 'quadril', p(0, 1084, 312)); m.osso('cauda1', 'quadril', p(38, 1040, 300)); m.osso('cauda2', 'cauda1', p(84, 1102, 414)); m.osso('cauda3', 'cauda2', p(146, 1156, 420))
# ---- tronco: peito turquesa de friso dourado, tiras cruzadas e cinta
TR = [(348, 1044, 1040, 0), (338, 1070, 1012, 15), (320, 1080, 1002, 33), (302, 1078, 1001, 34), (284, 1078, 1000, 34), (264, 1086, 991, 44), (240, 1094, 985, 54), (222, 1093, 990, 54), (209, 1080, 1008, 38), (200, 1064, 1018, 17), (190, 1060, 1016, 14)]; fr, tr = rente_(TR, -1), rente_([(q[0], q[2], q[1], q[3]) for q in TR], 1)
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1050; t.cor(RX); t.cor(RXE, t.n[..., 1] < -.35); b = I(a, [0, 14, 30, 54], [292, 274, 262, 252]); q = (Y < b) & (Y > 205); t.cor(TU, q); t.cor(TUE, q & ((t.n[..., 1] < -.18) | (a > 44))); g = q & (Y > b - 7); t.cor(OU, g); t.cor(OUE, g & (a > 40)); t.cor(OU, q & f & (a < 1.4 + .16 * (Y - 238)) & (Y > 238)); t.cor(OU, q & f & (abs(Y - 226 + .10 * a) < 2.6)); t.cor(TU, (Y > 306)); t.cor(TUE, (Y > 334)); return t.img
tronco_(m, R, TR, (318, 288), corpo_, 1.5); na = lambda a, Y, h=2.: p(a, fr(a, Y, h), Y); nb = lambda a, Y, h=2.: p(a, tr(a, Y, h), Y)
cruz(P, 'tronco', [(-47, 238), (-22, 227), (8, 217), (34, 209)], 8, lambda a, Y, h: na(a, Y, h + 1)); cruz(P, 'tronco', [(48, 214), (24, 225), (4, 244), (-8, 268), (-12, 284)], [9, 9.4, 10, 10, 9.6, 9.4, 9, 8.6, 8, 7.6, 7, 6.6, 6][:13], lambda a, Y, h: na(a, Y, h + 5.4))
cruz(P, 'tronco', [(-46, 216), (-20, 232), (10, 250), (40, 262)], 9, nb, olha=(0, 0, -1)); cruz(P, 'tronco', [(46, 216), (20, 232), (-10, 250), (-40, 262)], 9, lambda a, Y, h: nb(a, Y, h + 2.4), olha=(0, 0, -1))
for c, d, r, w, h in (((0, 1039, 291), (.20, 1, .05), 35, 15, 2.4), ((0, 1039, 299), (-.24, 1, .03), 35, 14, 4), ((0, 1040, 309), (.06, 1, .10), 35, 9, 2)): banda(P, 'quadril', c, d, r, w, creme, False, 40, h, 14)
banda(P, 'tronco', (0, 1042, 209), (.05, 1, .30), 31, 10, creme, False, 34, 2.4, 14); banda(P, 'tronco', (0, 1040, 203), (-.08, 1, .30), 23, 9, creme, False, 27, 2.4, 14)
# ---- placas do quadril, ponta da cinta e panos de tras
def quad(t): t.cor(RX); g = (abs(t.c - .5) > .33) | (t.r < .10); t.cor(OU, g); t.cor(OUE, g & (t.c > .8)); return t.img
petala(m, p, K, 'quadril', [(25, 1000, 306, 17), (26, 991, 322, 16), (26, 990, 338, 9), (26, 996, 355, 0)], quad, (.15, 0, 1), True, 4, 4, 1.8); petala(m, p, K, 'quadril', [(40, 1040, 306, 22), (50, 1040, 324, 21), (53, 1040, 340, 12), (52, 1040, 354, 0)], quad, (1, .1, 0), True, 4, 4, 1.6); petala(m, p, K, 'quadril', [(24, 1082, 306, 18), (26, 1089, 324, 17), (26, 1090, 340, 9), (26, 1086, 354, 0)], quad, (.15, 0, -1), True, 4, 4, 1.4)
petala(m, p, K, 'pano', [(-6, 997, 304, 11), (2, 990, 324, 13), (4, 986, 346, 11), (1, 990, 374, 0)], creme, (0, 0, 1), False, 3, 2, 1.4); petala(m, p, K, 'pano', [(8, 997, 304, 10), (-3, 992, 322, 10), (-8, 990, 342, 0)], creme, (0, 0, 1), False, 3, 2, 1.4)
petala(m, p, K, 'pano2', [(7, 1084, 308, 8), (12, 1094, 345, 11), (13, 1098, 392, 12), (6, 1098, 428, 0)], creme, (0, 0, -1), True, 3, 2, 1.4); banda(P, 'quadril', (0, 1086, 306), (0, 0, 1), 9, 9, creme, False, None, 1, 8, (0, 1, 0))
# ---- pernas
def per(t): Y = R.Y(t.y); t.cor(RX); t.cor(RXE, t.n[..., 0] * np.sign(t.x) < -.55); q = (Y < 354) | (Y > 396) & (Y < 420); t.cor(TU, q); t.cor(TUE, q & ((t.n[..., 0] * np.sign(t.x) < -.5) | (Y > 412) & (Y < 420))); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((26, 1045, 316, 20, 30), (36, 1044, 332, 27, 33), (41, 1042, 350, 27, 31), (43, 1040, 370, 23, 27), (46, 1040, 390, 22, 26), (50, 1044, 412, 24, 28), (55, 1047, 436, 26, 29), (60, 1047, 456, 29, 31), (63, 1046, 468, 29, 32))], (386, 458), per, 1.4, 12)
for o, c, d, r, w, h in (('coxa', (42, 1041, 362), (-.10, 1, .12), 25.6, 13, 3.4), ('coxa', (43, 1040, 371), (.16, 1, -.05), 24, 10, 2.4), ('canela', (52, 1045, 425), (-.05, 1, .10), 26, 13, 3), ('canela', (56, 1047, 438), (.16, 1, .20), 27, 11, 2.4), ('canela', (59, 1047, 449), (-.14, 1, .22), 28.6, 11, 4), ('pe', (62, 1046, 459), (.10, 1, -.06), 30, 10, 3)): banda(P, o, c, d, r, w, creme, True, r + 3, h, 11)
def joe(t): t.cor(OU); t.cor(OUE, (t.c < .14) | (t.r > .86)); return t.img
meia(m, p, K, 'canela', [(47, 1041, 384, 28, 22), (48, 1042, 392, 28.6, 25), (49, 1043, 396, 27.6, 26)], (-120, 120), 4, joe, 15, 1.4)
flor(P, 'canela', (56, 1013, 431), 5.2); anel(P, 'canela', (57, 1014, 442), (0, 1, 0), [(-6, 0), (-6, 4), (6, 4), (6, 0)], ouro, True, 6); pe_(P, 'pe', 67, 1044, 459, 486, 43, 49)
# ---- ombros e bracos enfaixados
S0, S1 = np.array((66, 1048, 226.)), np.array(E0, float); D_ = V(*p(*S1)) - V(*p(*S0)); bx = lambda k: tuple(S0 + (S1 - S0) * k)
elip(m, 'braco', p(68, 1048, 227), (30 * K, 26 * K, 33 * K), creme, True, 11); m.tubo('braco', [(*p(*bx(k)), r * K, r * 1.06 * K) for k, r in ((.1, 25), (.45, 24), (.8, 23), (1.05, 19))], roxo, 12, (0, 0, 1), True, 1.2); elip(m, 'antebraco', p(*E0), (21 * K, 21 * K, 23 * K), roxo, True, 9)
for k, d, r, w, h in ((-.16, (.75, 1, .05), 24, 13, 3), (.06, (.62, 1, -.12), 30, 14, 4.4), (.28, (.35, 1, .16), 29, 13, 3.6), (.52, (-.05, 1, -.14), 26, 12, 2.6), (.80, (-.30, 1, .16), 24, 11, 3)): banda(P, 'braco', bx(k), d, r, w, creme, True, r * 1.08, h, 11)
def cas(t): t.cor(TU); t.cor(TUE, t.n[..., 1] < -.3); t.cor(RX, t.v < .52); t.cor(RXE, (t.v < .52) & (t.n[..., 1] < -.3)); return t.img
EE = np.array([E0, E1], float); ex = lambda k: tuple(EE[0] + (EE[1] - EE[0]) * k); C_, W_ = canhao(P, 'antebraco', [(*ex(0), 20), (*ex(.3), 27), (*ex(.6), 33), (*ex(1), 40)], 47, cas, ('furo', 'lacre'))
for k, d, r, w, h in ((.12, (.1, .15, 0), 25, 13, 3), (.32, (-.12, -.16, 0), 29, 13, 3.4), (.52, (.16, .10, 0), 32.6, 12, 3)): banda(P, 'antebraco', ex(k), tuple(W_ + V(*d)), r, w, creme, True, r, h, 11, (0, 1, 0))
f_ = uni(np.cross(W_, V(1, 0, 0))); f_ = f_ if f_[1] > 0 else -f_; g_ = lambda x, y, z: C_ + (W_ * x + f_ * y + V(1, 0, 0) * z) * K
chapa(m, 'antebraco', [[g_(x, y, 10 + z) for z in (-8, 8)] for x, y in ((-62, 34), (-58, 50), (-34, 56), (-14, 50), (-10, 40))], 5 * K, ouro, tuple(f_), True, 1.3)
# ---- canos do peito e varetas da vela
P.fio('tronco', [(35, 1056, 200), (40, 1020, 201), (43, 1000, 216), (44, 990, 240), (43, 992, 262), (38, 1002, 276)], 5.4, ouro, True, 8, 2); duas_voltas(P, 'tronco', (44, 990, 240), (0, 1, .05), 8.4)
P.fio('vela', [(21, 1086, 208), (20.4, 1085, 170), (20, 1084, 130), (19.6, 1084, 96)], 6.8, ouro, True, 10, False); anel(P, 'vela', (19.6, 1084, 96), (0, 1, 0), [(-2, 6.8), (-1, 8.4), (5, 8.4), (8, 6), (9.4, 0)], ouro, True, 10)
for Y in (110, 176): duas_voltas(P, 'vela', (20, 1084.4, Y), (0, 1, 0), 10)
anel(P, 'vela', (20.4, 1085, 154), (0, 1, 0), [(-6, 6), (-5, 8.4), (5, 8.4), (6, 6)], ouro)
# ---- vela em meia-lua
AR = SV([(0, 1092, 101), (28, 1095, 103), (60, 1112, 113), (92, 1132, 132), (118, 1150, 158), (138, 1164, 190), (149, 1170, 222), (152, 1162, 252)], 2); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(AR, axis=0), axis=1))]; s_ /= s_[-1]; n = 13; u = np.linspace(0, 1, n); em = lambda Q, s, x: np.array([I(x, s, Q[:, k]) for k in range(3)]).T
AA = em(AR, s_, u); BA = np.array([(0, 1090, 212), (26, 1096, 222), (54, 1106, 236), (76, 1118, 246), (92, 1126, 240), (106, 1136, 252), (118, 1144, 264), (126, 1150, 250), (134, 1156, 262), (138, 1160, 240), (152, 1162, 252)], float); BB = em(BA, np.linspace(0, 1, len(BA)), u)
def vel(t):
    a, Y = abs(t.x) / K, R.Y(t.y); t.cor(RX); up, lo = I(a, [0, 28, 60, 100, 130, 152], [142, 146, 158, 185, 215, 250]), I(a, [0, 38, 70, 105, 135, 152], [172, 180, 192, 215, 238, 254]); t.cor(RXE, Y > lo); t.cor(TU, poli(a, Y, [(70, 143), (100, 162), (124, 188), (137, 221), (112, 194), (83, 172)])); q = (Y > up) & (Y < lo); t.cor(CR, q); t.cor(CRE, q & (a > 128)); g = t.r < .085 + .30 * np.clip((a - 138) / 14, 0, 1) * 0; t.cor(OU, g); t.cor(OUE, g & (a > 128)); return t.img
rr = (0, .10, .32, .56, .80, 1); G = chapa(m, 'vela', [[p(*(x * (1 - r) + y * r + np.array((0, 26, 0)) * np.sin(np.pi * r) * np.sin(np.pi * min(1, .25 + c)))) for x, y, c in zip(AA, BB, u)] for r in rr], 3 * K, vel, (.2, .1, 1), True, 2.1)
P.fio('vela', [tuple(q) for q in AA], 4.4, ouro, True, 5, False)
# ---- corda com medalha
P.bola('quadril', (39, 1032, 300), 9, ouro, False, 11); anel(P, 'quadril', (43, 1036, 302), (.8, -.2, -.5), [(-4, 6), (-3, 10), (3, 10), (4, 6)], ouro, False, 10, (0, 1, 0))
Q = SV([(42, 1036, 302), (54, 1062, 334), (68, 1086, 376), (84, 1102, 414), (106, 1122, 438), (130, 1142, 436), (146, 1156, 420)], 2); q_ = [p(*q) for q in Q]; i_ = len(q_) // 2; corda2(P, (('cauda1', q_[:i_ + 1]), ('cauda2', q_[i_:])), 8.6); flor(P, 'cauda3', (148, 1157, 418), 6, (.7, 0, -.7), (0, 1, 0), False); medalha(P, 'cauda3', (156, 1164, 398), (.75, 0, .66), 21, [(150, 1158, 468), (166, 1176, 462)])
# ---- cabeca: mascara creme, elmo turquesa de chifres em crescente
KH = K * 1.13; RH = Regua(KH, 1044.3, 217 + (486 - 209.5) / 1.13); PH = Peles(m, RH); ph = PH.p
CB = [(158, 1030, 1030, 0), (161, 1042, 1016, 11), (168, 1051, 1006, 18), (178, 1056, 1002, 21.6), (188, 1055, 1000, 22), (198, 1048, 998, 20), (207, 1036, 998, 14), (214, 1022, 1000, 7), (219, 1008, 1006, 0)]; fc = rente_(CB, -1)
def cara(t):
    X, Y, a = RH.X(t.z), RH.Y(t.y), abs(t.x) / KH; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.55) | (abs(a - 11 + .25 * (Y - 200)) < .5) & (Y > 199)); t.cor(RX, (X > 1032 - .3 * (Y - 190)) ); t.cor(RXE, (X > 1032) & (Y > 200)); v = 194 - .62 * a; t.cor(BREU, (Y < v + 9 - .10 * a) & (X < 1034)); t.cor(TU, Y < v - 4); return t.img
cranio(m, RH, CB, cara, 3.6); hf = lambda a, Y, h: ph(a, fc(a, Y, h), Y)
def aba(t): t.cor(OU); t.cor(OUE, (t.r > .72) | (t.c > .8)); return t.img
AB = [(0, 194), (5, 190.4), (11, 186), (17, 181.4), (21, 178)]; chapa(m, 'cabeca', [[ph(a, fc(a, Y - d, h + (4 if a == 0 else 0)), Y - d) for a, Y in AB] + [ph(23.6, 1022, 176.6 - d), ph(24, 1036, 176 - d)] for d, h in ((8.4, 1.6), (6, 4), (1.5, 5), (0, 3))], 3 * KH, aba, (.3, .2, 1), True, 2.4)
PH.mc('cabeca', [(0, 992, 187, 3), (0, 996, 176, 4.4), (0, 1006, 163, 3.4), (0, 1014, 156, 0)], ouro, .8, 6, False); PH.mc('cabeca', [(0, 1004, 164, 5), (0, 1026, 154, 7), (0, 1042, 156, 5), (0, 1052, 164, 0)], tur, .7, 7, False)
def chi(t): t.cor(TU); t.cor(TUE, t.r > .86); g = t.r < .56; t.cor(OU, g); t.cor(OUE, g & (t.c < .30)); return t.img
FO, DE = SV([(16, 1004, 183), (34, 1008, 176), (45, 1014, 167), (36, 1022, 155), (24, 1032, 146), (10, 1044, 138)], 2), SV([(12, 1006, 180), (22, 1010, 174), (27, 1014, 167), (26, 1022, 159), (20, 1032, 149), (10, 1044, 138)], 2)
chapa(m, 'cabeca', [[ph(*(a * (1 - r) + b * r - np.array((0, 3.4, 0)) * np.sin(np.pi * r))) for a, b in zip(FO, DE)] for r in (0, .34, .56, 1)], 5 * KH, chi, (.2, .1, 1), True, 2.)
anel(PH, 'cabeca', (24, 1032, 187), (1, 0, 0), [(-3, 8.4), (3, 8.4), (4, 7), (4, 4.6), (2.6, 4.4), (2.6, 0)], ouro, True, 12, (0, 1, 0))
for L in ([(8, 1050, 190, 6), (16, 1066, 196, 7), (22, 1080, 206, 0)], [(4, 1050, 196, 6), (8, 1068, 206, 7), (8, 1080, 222, 0)]): petala(m, ph, KH, 'cabeca', L, creme, (.3, .4, -1), True, 3, 2, 1.2)
# ---- movimento: guarda larga; o canhao carrega no peito e dispara de braco esticado
cs, fs = repouso(m)
def tiro(Z, pn):
    arma = {**mira(m, mira(m, {**pes((.10, 0, .16, 0), (.14, 0, -.24, 8)), 'baixa': .20, 'leva': -.05, 'quadril': (0, 10, 0), 'tronco': (-6, 16, 0), 'cabeca': (4, -24, 0)}, 'E', (.60, -.62, -.50), (-.30, .10, .95)), 'D', (.45, -.75, .45), (-.45, .10, .88)), 'vela': (-6, 0, 0)}
    bate = {**mira(m, mira(m, {**pes((.10, 0, .42, 0), (.14, 0, -.44, 24)), 'baixa': .30, 'leva': .10, 'quadril': (3, -10, 0), 'tronco': (8, -14, 0), 'cabeca': (-8, 22, 0)}, 'E', (.30, -.14, .94), (-.04, .02, 1.)), 'D', (.62, -.70, -.35), (.10, -.45, .88)), 'vela': (8, 0, 0)}
    coice = {**mira(m, bate, 'E', (.42, -.10, .86), (-.02, .30, .95)), 'leva': .03, 'tronco': (-4, -10, 0), 'vela': (-10, 0, 0)}
    return cena((0, Z), (.24, arma), (.36, {**arma, 'baixa': .27, 'tronco': (-9, 20, 0)}), (.45, bate, 'bate'), (.52, coice, 'bate'), (.66, {**bate, 'leva': .08}), (.86, {**Z, 'baixa': .12}), (1, Z))
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=17, pesado=.7, cenas=dict(ataque=tiro), troca=dict(vitoria=lambda f: {**aponta(m, 'E', (.86, -.30, .30), (.55, .72, .42)), **aponta(m, 'D', (.86, -.30, .30), (.55, .72, .42)), 'vela': (5 * abs(S(f)), 0, 0)}), tempos=dict(ataque=1.5, espera=2.8), mexe={'vela': (1.4, 0, .6), 'pano': (3, 0, 0), 'pano2': (3, 0, 2), 'cauda1': (2, 0, 3), 'cauda2': (3, 4, 4), 'cauda3': (4, 5, 5)}, extra=dict(queda=lambda f: {'pano2': (30 * min(1, max(0, (f - .15) / .25)), 0, 0)}))
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 24, 8. * KH, 4.4 * KH; OC, NO = V(*hf(11, 190.4, .6)), uni(V(.42, .05, 1)); print('olho', OC, NO)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'f684d0', '94407a', '1a0a18', (-.022, .0015, .0026, .0038, .0046))
MED = rv.medidas('selacrabio', OC, NO, KO, iris=[[255, 190, 236], [246, 128, 206], [190, 60, 150]], longe=5.); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 14, .0045)
CARAS = rv.caras(dict(abre=1.5, bravo=.9, pupila=.35, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(bravo=0), triste=dict(bravo=.1), animado=dict(bravo=.4), dormindo=dict(arco=.2))
for c_ in CARAS.values(): c_['boca'] = 0      # mascara: sem boca
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
