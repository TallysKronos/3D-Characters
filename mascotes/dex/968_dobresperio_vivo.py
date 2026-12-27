"""968 Dobresperio, adulto: lorde sino-catedral. Flutua dentro de uma saia de sino vinho com varetas de ouro e presas na beira, badalo creme em espigao, torres de orgao nos ombros, gola alta, barba branca, coroa de agulha com dois chifres em lamina, mangas de morcego em pontas, garras compridas (uma erguida e uma baixa) e, de um lado so, a corda trancada com flores, fitas e guizo. A arte nao mostra boca.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=815)."""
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
from voo import poli, molde, anima_voa
from preguica import Peles, SV
import rosto_vivo as rv
from tiras import *
from lorde import *
from polvo import aneis
R = Regua(.009, 1086, 345); K = R.k; m = Mascote('Dobresperio', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; I = np.interp
_VI, _RX, _OU, _CR, _BR, _VD, _LA = ('8a1240', '560a2e'), ('3f1f5e', '261038'), ('f4b230', 'b6701a'), ('fcebcf', 'd8b490'), ('fbf6f8', 'cdb9d2'), ('128078', '0a4c50'), ('f58a2a', 'b8541a')
vinho, roxo, our, crem, branco_, verde, laran = (dupla(*c) for c in (_VI, _RX, _OU, _CR, _BR, _VD, _LA)); VI, VIE, RX, RXE, OU, OUE, CR, CRE, BR, BRE, DEN, DENC, TI, GM, GML = map(c1, (*_VI, *_RX, *_OU, *_CR, *_BR, '3a0a2c', '5e0e34', '160a1c', 'e022b8', 'ff9ae8'))
m.osso('quadril', None, p(0, 1088, 170)); m.osso('tronco', 'quadril', p(0, 1088, 150)); m.osso('cabeca', 'tronco', p(0, 1092, 90)); m.osso('saia', 'quadril', p(0, 1087, 176)); m.osso('badalo', 'saia', p(0, 1086, 236))
for l, s in (('E', 1), ('D', -1)): m.osso('manga' + l, 'tronco', p(s * 42, 1096, 128))
m.osso('bracoE', 'tronco', p(38, 1092, 126)); m.osso('maoE', 'bracoE', p(62, 1072, 172)); m.osso('bracoD', 'tronco', p(-38, 1092, 126)); m.osso('maoD', 'bracoD', p(-78, 1062, 162)); m.osso('laco', 'tronco', p(78, 1118, 106)); m.osso('guizo', 'laco', p(132, 1112, 134))
# ---- saia de sino, com o lado de dentro, varetas, beira de ouro e presas
SA = np.array([(150, 16, 15, 1088), (164, 22, 20, 1087), (178, 34, 30, 1086), (202, 55, 47, 1086), (232, 75, 64, 1085.5), (262, 92, 79, 1085), (287, 104, 88, 1085)], float); T_ = np.radians(23)
def sai(Y, g, h=0.):
    """Ponto da saia: Y = altura do centro do anel, g = graus a partir da frente."""
    a, b, X = (I(Y, SA[:, 0], SA[:, i]) for i in (1, 2, 3)); g = np.radians(g); f = I(Y, [150, 200], [.2, 1]); z = (b + h) * np.cos(g); return (a + h) * np.sin(g), X - z * np.cos(T_ * f), Y - z * np.sin(T_ * f)
def pel(t):
    a, x = t.x / K, (1085 - R.X(t.z)); g = np.degrees(np.arctan2(t.x, t.z - R.p(0, 1086, 0)[2])); u = g / 360 * 8; q = abs((u + .5) % 1 - .5); Y = R.Y(t.y); t.cor(VI); t.cor(VIE, (np.floor(u * 2 + .5) % 2 == 1) & (q > .22)); t.cor(CR, (t.v > .30) & (abs(g) < 60) & (risco(abs(a), Y, [(3, 236, .5), (7, 222, 3.4), (13, 217, 4), (20, 223, .6)]) | risco(abs(a), Y, [(3, 224, .5), (6, 214, 2.4), (11, 211, .5)]) | risco(abs(a), Y, [(44, 250, .5), (50, 240, 4), (54, 232, .5)]))); return t.img
Y0 = [q[0] for q in SA]; G = [[sai(Y, g) for g in np.linspace(-180, 180, 33)] for Y in Y0]; aneis(P, 'saia', G, pel, 1.6)
def fora_dentro(t): g = np.degrees(np.arctan2(t.x, t.z - R.p(0, 1086, 0)[2])); t.cor(DENC); t.cor(DEN, (np.floor(g / 22.5) % 2 == 0) | (R.Y(t.y) < 262)); return t.img
DE = [[sai(286, g, -3) for g in np.linspace(-180, 180, 25)], [sai(262, g, -8) for g in np.linspace(-180, 180, 25)], [sai(238, g, -14) for g in np.linspace(-180, 180, 25)]]
GD = np.array([[P.p(*q) for q in l] for l in DE] + [[P.p(0, 1086, 226)] * 25])
def forra(G, pinta, dens):      # forro do sino: mesma grade virada para dentro
    for i in range(0, 24, 6): chapa(m, 'saia', G[:, i:i + 7], .4 * K, pinta, tuple(uni(V(*P.p(0, 1086, 250)) - G[1, i + 3])), False, dens)
forra(GD, fora_dentro, 1.2)
Molde(m, R).fio('saia', [sai(287, g, 1) for g in np.linspace(0, 360, 29)], 4.6, our, False, 6, True, 1.2)
for g in range(0, 360, 45): Molde(m, R).fio('saia', [sai(Y, g, 1.4) for Y in (168, 184, 206, 234, 262, 286)], [2, 2.4, 2.8, 3.2, 3.6, 4], our, False, 5)
for Y, r in ((164, 2.6), (203, 3.4)): Molde(m, R).fio('saia', [sai(Y, g, 1.6) for g in np.linspace(0, 360, 19)], r, our, False, 5, True)
for i in range(11):
    g = 360 / 11 * i; c = np.array(sai(288, g, 2)); k = 1.25 if i == 0 else 1.; esfera(P, 'saia', tuple(c), 7.4 * k, our, False, 7, 5); d = np.array((0, 0, 1.)); P.mc('saia', [tuple(c + (0, 0, 2)) + (6.6 * k,), tuple(c + (0, -1, 9 * k)) + (6. * k,), tuple(c + (0, 0, 17 * k - 5 * (abs(g - 180) < 100))) + (4 * k,), tuple(np.array(sai(288, g, -3)) + (0, 0, 29 * k - 11 * (abs(g - 180) < 100))) + (0,)], crem, 1., 7, False, 1)
# ---- badalo em espigao com furos
def bad(t): Y = R.Y(t.y); t.cor(CR); t.cor(CRE, t.n[..., 0] > .5); f = t.n[..., 2] > .2; [t.cor(TI, f & (np.hypot(t.x / K / 2.5, (Y - y) / 3.) < 1)) for y in (281, 292, 303, 314)]; return t.img
m.tubo('badalo', [(*p(0, 1086, Y), r * K, r * K) for Y, r in ((228, 7), (262, 9.6), (270, 9.4), (300, 7), (330, 3.4), (345, 0))], bad, 9, livre=True, dens=2.4, tampa=False); argola(P, 'badalo', elipse_((0, 1086, 266), (10, 0, 0), (0, 10, 0), 9), 3.2, our)
# ---- cintura, peito e cordoes de ouro
TR = [(172, 1104, 1072, 18), (158, 1103, 1073, 16), (146, 1104, 1074, 14.6), (134, 1108, 1071, 19), (122, 1112, 1070, 28), (110, 1112, 1073, 30), (100, 1106, 1080, 17), (88, 1101, 1084, 9), (78, 1100, 1086, 8)]; fr_ = rente_(TR, -1); na = lambda a, Y, h=1.8: (a, fr_(a, Y, h), Y)
def pei(t): t.cor(VI); t.cor(VIE, (t.n[..., 1] < -.4) | (abs(t.x) / K > 9) & (R.Y(t.y) > 128) & (t.n[..., 2] > 0)); return t.img
tronco_(m, R, TR, (166, 150), pei, 1.4)
for L, par_ in (([(-22, 124), (-12, 134), (0, 144), (12, 134), (22, 124)], False), ([(-15, 138), (-8, 147), (0, 154), (8, 147), (15, 138)], False), ([(-14, 166), (-7, 158), (0, 152), (7, 158), (14, 166)], False)): Molde(m, R).fio('tronco', [na(a, Y) for a, Y in L], 1.9, our, False, 5)
Molde(m, R).fio('tronco', [na(0, Y, 1) for Y in (144, 154, 164, 172)], 1.8, our, False, 5); gema_(P, 'tronco', na(0, 147, 3), (0, 0, 1), 4.6, 7, 2.6, ('ff9ae8', 'f05ad0', 'f05ad0', 'b01890')); gema_(P, 'saia', sai(184, 0, 3.4), (0, .3, 1), 7, 9.4, 3.4, ('ff9ae8', 'f05ad0', 'f05ad0', 'b01890')); esfera(P, 'saia', sai(168, 0, 3), 4.6, our, False, 8, 6)
# ---- gola alta em bico, barba e flor
def gola_(t): t.cor(VI); t.cor(VIE, (t.c > .30) & (t.c < .55)); t.cor(OU, (t.r > .88) | (t.c < .05)); return t.img
B0 = [(9, 1078, 116), (17, 1082, 113), (23, 1092, 111), (22, 1104, 109), (12, 1113, 108), (0, 1116, 108)]; B1 = [(15, 1073, 98), (30, 1080, 84), (45, 1096, 75), (34, 1112, 84), (18, 1121, 86), (0, 1124, 84)]
chapa(m, 'tronco', [[p(*(np.array(a) * (1 - r) + np.array(b) * r + np.array((0, 0, 3)) * np.sin(np.pi * r))) for a, b in zip(SV(B0, 2), SV(B1, 2))] for r in (0, .4, .8, 1)], 2.6 * K, gola_, (.5, .3, 1), True, 2.)
bb = lambda o, L, par=True: P.mc(o, L, branco_, .5, 6, par, 1)
bb('tronco', [(0, 1072, 98, 6), (0, 1064, 108, 8), (0, 1062, 120, 6), (0, 1064, 136, 0)], False)
for L in ([(4, 1072, 98, 5), (10, 1064, 108, 6), (12, 1063, 118, 5), (11, 1066, 131, 0)], [(6, 1072, 96, 5), (15, 1066, 103, 5.4), (21, 1066, 110, 4), (24, 1070, 121, 0)], [(6, 1072, 94, 4.4), (16, 1068, 96, 4.6), (23, 1070, 98, 3), (29, 1074, 105, 0)], [(5, 1074, 91, 4), (13, 1070, 88, 4), (20, 1072, 84, 0)]): bb('tronco', L)
rosa(P, 'tronco', (0, 1062, 95), 5.2, our, our)
# ---- ombreiras com torres de orgao
def omb(t): t.cor(RX); t.cor(RXE, t.n[..., 1] < -.6); t.cor(VI, R.Y(t.y) < 116); return t.img
m.tubo('tronco', [(*p(a, X, Y), u * K, v * K) for a, X, Y, u, v in ((57, 1128, 109, 29, 25), (56, 1127, 114, 28, 24), (52, 1122, 122, 21, 18), (44, 1112, 130, 10, 10), (40, 1106, 134, 0, 0))], omb, 13, par=True, dens=1.4)
argola(P, 'tronco', elipse_((57, 1128, 109), (30, 0, 1), (0, 26, 0), 13), 3.2, our, True); rosa(P, 'tronco', (27, 1092, 114), 6.4, our, our, True)
for a, X, topo, r, jan in ((57, 1140, 62, 6.6, 92), (44, 1130, 76, 4.8, 96), (69, 1138, 78, 4.8, 97), (78, 1126, 84, 4.6, 99), (52, 1118, 90, 4.4, 101), (65, 1116, 92, 4.4, 102), (39, 1114, 95, 4, 103)):
    def f(t, a=a, jan=jan): Y, e = R.Y(t.y), t.n[..., 0] * np.sign(t.x); t.cor(CR); t.cor(CRE, e > .5); t.cor(TI, (abs(t.n[..., 2]) > .5) & (np.hypot((abs(t.x) / K - a) / 1.7, (Y - jan) / 4.6) < 1)); return t.img
    m.tubo('tronco', [(*p(a, X, Y), r * K, r * K) for Y in (110, topo)], f, 8, par=True, dens=2., tampa=False); m.tubo('tronco', [(*p(a, X, topo + d), r * w * K, r * w * K) for d, w in ((1.5, 1.0), (0, 1.36), (-2, 1.3), (-6 - r, 0))], our, 8, par=True, dens=1.2, tampa=False)
# ---- pontas vinho do ombro, mangas de morcego, bracos e garras
def pon(t): t.cor(VI); t.cor(CR, (abs(t.c - .16) < .07) & (t.r > .1)); return t.img
petala(m, p, K, 'tronco', [(30, 1084, 122, 9), (42, 1080, 132, 11), (42, 1078, 142, 7), (34, 1078, 152, 0)], pon, (.2, .2, 1), True, 3, 4, 1.4); petala(m, p, K, 'tronco', [(42, 1092, 124, 10), (58, 1090, 132, 11), (68, 1092, 142, 6), (72, 1096, 154, 0)], pon, (.4, .4, 1), True, 3, 4, 1.4); petala(m, p, K, 'tronco', [(34, 1114, 122, 10), (46, 1122, 134, 11), (52, 1126, 146, 6), (52, 1126, 158, 0)], pon, (.3, .3, -1), True, 3, 4, 1.4)
def manga(o, s, A, B, faixa):
    def fo(t): t.cor(RX); t.cor(VI, t.r > .50); t.cor(VIE, t.r > .84); t.cor(CR, (abs(t.r - .20 - .16 * np.sin(np.pi * t.c)) < .035) & (t.c > .10) & (t.c < .86)); t.cor(OU, t.r < .035); return t.img
    def av(t): t.cor(RX); t.cor(CR, (abs(t.r - .36 + .2 * t.c) < .04) & (t.c > .06) & (t.c < .8)); t.cor(OU, t.r < .035); return t.img
    q = lambda L: [(s * a, X, Y) for a, X, Y in L]; vela(P, o, q(A), q(B), fo, 2.2, (0, .1, 1), False, (0, .25, .5, .75, 1), -8, 1.7, 2, av)
A_ = [(44, 1088, 126), (66, 1090, 142), (88, 1104, 172), (110, 1126, 208)]; B_ = [(30, 1106, 130), (36, 1122, 168), (46, 1134, 200), (62, 1144, 220)]
manga('mangaE', 1, A_, B_, 0); manga('mangaD', -1, A_, B_, 0)
def lam(c, e, bo):
    def f(t): t.cor(c); t.cor(e, t.c < .40); t.cor(bo, (abs(t.c - .5) > .42) & (t.r < .72)); return t.img
    return f
for o, s in (('mangaE', 1), ('mangaD', -1)):
    for L, q in (([(86, 1104, 172, 10), (106, 1124, 206, 14), (126, 1142, 246, 9), (138, 1152, 282, 0)], lam(RX, RXE, CR)), ([(72, 1118, 180, 13), (90, 1136, 218, 20), (106, 1148, 268, 14), (115, 1156, 321, 0)], lam(VI, VIE, RX)), ([(52, 1128, 178, 12), (66, 1138, 210, 12), (76, 1146, 232, 7), (82, 1150, 250, 0)], lam(VI, VIE, RX))): petala(m, p, K, o, [(s * a, X, Y, w) for a, X, Y, w in L], q, (0, .1, 1), False, 3, 5, 1.6)
def bra(t): t.cor(RX); t.cor(RXE, t.n[..., 1] < -.5); return t.img
def cuf(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.4); return t.img
for o, h, s, L in (('bracoE', 'maoE', 1, [(36, 1092, 126, 11), (50, 1088, 146, 11.4), (62, 1076, 168, 10), (70, 1066, 184, 7.4), (78, 1056, 198, 6)]), ('bracoD', 'maoD', -1, [(-36, 1092, 126, 11), (-52, 1086, 146, 11.4), (-66, 1074, 164, 10), (-78, 1064, 164, 7.4), (-88, 1054, 154, 6)])):
    tubo_(P, [o], [(*q[:3], q[3], q[3]) for q in L], bra, 9, (0, .3, 1), dens=1.4); D = np.array(L)[:, :3]; d = uni(D[3] - D[2]); c = D[2] + d * 1; e1 = uni(np.cross(d, (0, 0, 1.) if abs(d[2]) < .8 else (1., 0, 0))); e2 = np.cross(d, e1); argola(P, o, elipse_(tuple(c), e1 * 11.4, e2 * 11.4, 9), 3.6, cuf, n=6); d = uni(D[4] - D[3]); c = D[4]; e1 = uni(np.cross(d, (0, 0, 1.) if abs(d[2]) < .8 else (1., 0, 0))); e2 = np.cross(d, e1); argola(P, h, elipse_(tuple(c), e1 * 7.6, e2 * 7.6, 9), 3., our, n=6)
elip(m, 'maoE', p(83, 1050, 206), (8 * K, 9 * K, 7 * K), roxo, False, 9); dedos(P, 'maoE', (83, 1049, 206), [(78, 1024, 236), (89, 1022, 244), (99, 1026, 246), (108, 1036, 240), (70, 1034, 226)], 3.4, crem, crem, (3, -7, -3), .46, False)
elip(m, 'maoD', p(-95, 1048, 144), (8 * K, 9 * K, 7 * K), roxo, False, 9); dedos(P, 'maoD', (-95, 1048, 143), [(-132, 1028, 168), (-142, 1024, 150), (-138, 1026, 130), (-120, 1030, 116), (-86, 1026, 118)], 3.4, crem, crem, (-5, -7, -12), .46, False)
# ---- corda trancada com flores, fitas e guizo, so do lado esquerdo dele
corda_(P, ['laco'], [(80, 1120, 104), (92, 1118, 90), (108, 1114, 85), (124, 1110, 92), (136, 1108, 108), (138, 1108, 124), (128, 1110, 138), (110, 1112, 144), (94, 1112, 152), (76, 1110, 150)], 5, _VD[0], _OU[0], 11, v=2)
for a, X, Y in ((84, 1115, 103), (126, 1104, 136)): rosa(P, 'laco', (a, X, Y), 7, dupla('d8202e', '92101e'), dupla('d8202e', '92101e'))
fi = lambda c: (lambda t: (t.cor(c1(c)), t.cor(CR, t.c < .42), t.img)[-1])
for o, L in (('laco', [(86, 1112, 108, 2), (94, 1110, 112, 5), (106, 1110, 112, 5), (116, 1112, 111, 0)]), ('laco', [(86, 1112, 108, 2), (96, 1110, 118, 5), (108, 1112, 128, 0)]), ('laco', [(83, 1112, 110, 2), (82, 1110, 122, 5), (79, 1112, 137, 0)]), ('guizo', [(126, 1102, 142, 2), (118, 1100, 156, 6), (113, 1102, 184, 0)]), ('guizo', [(129, 1102, 142, 2), (142, 1100, 152, 6), (152, 1102, 170, 0)])): petala(m, p, K, o, L, fi(_LA[0]), (0, .1, 1), False, 2, 2, 1.4)
P.fio('guizo', [(127, 1103, 140), (132, 1102, 158), (138, 1102, 178)], 1.8, crem, False, 5)
def gui(t): Y = R.Y(t.y); t.cor(OU); t.cor(OUE, (abs(Y - 193) < 1.3) | (t.n[..., 1] < -.55)); f = abs(t.n[..., 2]) > .3; a = t.x / K; t.cor(TI, f & ((np.hypot(a - 138, Y - 197) < 2.4) | (abs(a - 138) < 1.) & (Y > 197) & (Y < 205))); return t.img
esfera(P, 'guizo', (138, 1102, 194), 12, gui, False, 13, 9); esfera(P, 'guizo', (138, 1102, 180), 4, our, False, 7, 5)
# ---- cabeca palida em bico, capuz vinho, coroa de agulha e chifres em lamina
C = Riso(P, [((0, 71, 1094), (12, 13, 11, 14, 14), 2.1), ((0, 81, 1083), (6, 11, 7, 16, 15), 1.45)], 1096., 1060., ([1078, 1094], [80, 72]), (86, 6, 3)); C.alto = 1.
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VI); t.cor(VIE, t.n[..., 1] < -.4); q = (X < 1091 - .5 * abs(Y - 76)) & (Y > 70.6 - .62 * a); t.cor(BR, q); t.cor(BRE, q & (t.n[..., 1] < -.62)); t.cor(OU, (X < 1092) & (abs(Y - 70 + .62 * a) < .9)); return t.img
C.pele((C.costas(), 1105, 1100, 1095, 1090, 1085, 1080, 1076, 1073, 1071, C.ponta()), cara, 4.6)
def cor_a(t): q = (t.u * 6) % 1; t.cor(RXE); t.cor(OU, (abs(q - .5) > .30) | (R.Y(t.y) < 41) | (R.Y(t.y) > 63)); t.cor(OUE, (R.Y(t.y) < 41) & (t.n[..., 0] > .4)); return t.img
CO = [(66, 1092, 11.6), (58, 1097, 11), (46, 1105, 9), (43, 1107, 9.6), (40, 1109, 6), (28, 1118, 3.6), (25, 1120, 4.2), (22, 1122, 2.6), (12, 1129, 0)]; m.tubo('cabeca', [(*p(0, X, Y), r * K, r * K) for Y, X, r in CO], cor_a, 8, livre=True, dens=2.8, tampa=False)
for g in range(0, 360, 60): a, d = 8.4 * np.sin(np.radians(g + 30)), 8.4 * np.cos(np.radians(g + 30)); P.mc('cabeca', [(a, 1105 - d, 47, 2.2), (a * 1.1, 1108 - d, 41, 1.8), (a * 1.1, 1111 - d * 1.1, 33, 0)], our, 1., 5, False, 1)
gema_(P, 'cabeca', (0, 1083, 57), (0, .35, 1), 3, 6, 2, ('ff9ae8', 'f05ad0', 'f05ad0', 'b01890'))
def chi(t): w = t.w; t.cor(VI); t.cor(OU, (w > 118) & (w < 242)); t.cor(OUE, (w > 196) & (w < 242)); t.cor(VIE, (w > 260) & (w < 330)); q = (w < 180); t.cor(CR, q & risco(t.s * 100, w, [(30, 46, 2), (40, 66, 14), (52, 74, 20), (62, 60, 16), (74, 72, 14), (92, 88, 2)])); t.cor(VI, q & risco(t.s * 100, w, [(46, 84, 1), (52, 66, 8), (58, 76, 6), (54, 90, 1)])); return t.img
tubo_(P, ['cabeca'], [(7, 1096, 65, 4, 4), (18, 1099, 64, 7, 4), (30, 1104, 58, 10, 4), (38, 1112, 48, 10.6, 4), (37, 1122, 37, 8.4, 3.4), (28, 1132, 27, 5.4, 2.6), (14, 1141, 18, 0, 0)], chi, 10, (.2, .3, 1), par=True, v=2, dens=3., fim=False)
for L in ([(26, 1104, 66, 5), (34, 1108, 69, 4), (40, 1112, 74, 0)], [(16, 1102, 69, 5), (22, 1106, 74, 3.4), (26, 1112, 80, 0)], [(6, 1106, 74, 6), (10, 1114, 80, 4), (12, 1122, 88, 0)]): P.mc('cabeca', L, vinho, .6, 6, True, 1)
# ---- movimento: flutua; ergue as garras, badala a saia para a frente e fecha as garras
def badala(Z):
    u = {'mangaE': (0, 0, 26), 'mangaD': (0, 0, -26), 'bracoE': (-40, 0, 46), 'bracoD': (-20, 0, -26)}; H = Z['salto']
    arma = {**u, 'quadril': (12, 0, 0), 'pos': (0, 0, -.16), 'salto': H + .16, 'tronco': (-10, 0, 0), 'cabeca': (-8, 0, 0), 'saia': (12, 0, 0), 'badalo': (22, 0, 0)}
    bate = {'mangaE': (0, -26, -10), 'mangaD': (0, 26, 10), 'bracoE': (-58, -26, 0), 'bracoD': (-24, 34, 0), 'quadril': (-22, 0, 0), 'pos': (0, 0, .26), 'salto': H + .10, 'tronco': (28, 0, 0), 'cabeca': (6, 0, 0), 'saia': (-16, 0, 0), 'badalo': (-40, 0, 0)}
    volta = {**bate, 'quadril': (-6, 0, 0), 'saia': (12, 0, 0), 'badalo': (30, 0, 0), 'salto': H + .04, 'pos': (0, 0, .20)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'salto': H + .20, 'saia': (16, 0, 0)}), (.47, bate, 'bate'), (.58, volta), (.68, {**bate, 'badalo': (-24, 0, 0), 'saia': (-9, 0, 0), 'quadril': (-14, 0, 0)}), (.84, {**Z, 'badalo': (10, 0, 0)}), (1, Z))
anima_voa(m, .10, 0, 1, golpe='mergulho', queda='costas', giro=1., deita={'quadril': (4, 0, 17), 'tronco': (34, 6, 6), 'cabeca': (4, 0, 8), 'saia': (6, 0, 0), 'badalo': (0, 0, 0), 'mangaE': (6, 0, -8), 'mangaD': (6, 0, 8), 'bracoE': (-20, 0, -6), 'bracoD': (22, 0, 16)}, cenas=dict(ataque=badala), mexe={'mangaE': (2, 3, 4), 'mangaD': (2, -3, -4), 'bracoE': (3, 0, 4), 'bracoD': (4, 0, -4), 'maoE': (3, 0, 3), 'maoD': (6, 0, 6), 'badalo': (7, 0, 5), 'saia': (2, 0, 2), 'laco': (2, 0, 3), 'guizo': (6, 0, 7)}, tempos=dict(espera=3., andar=1.4, ataque=1.6, vitoria=1.9))
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 26, 6. * K, 3.4 * K; OC = V(*C.sup(6.4, 74.6, .5)); q_ = [V(*C.sup(a, Y)) for a, Y in ((7.8, 74.6), (5., 74.6), (6.4, 73.2), (6.4, 76.))]; NO = uni(np.cross(q_[0] - q_[1], q_[2] - q_[3])); NO = uni((NO if NO[2] > 0 else -NO) * V(1, .5, 1.2)); print('olho', OC, NO)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'f03ad0', _BR[1], 'a81084', (-.02, .0012, .0022, .0032, .0040))
MED = rv.medidas('dobresperio', OC, NO, KO, iris=[[255, 190, 244], [244, 70, 216], [214, 30, 180]], longe=5.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 14, .0040)
CARAS = rv.caras(dict(abre=1.6, bravo=1., pupila=.12, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(bravo=0, abre=2.), triste=dict(bravo=.1), animado=dict(bravo=.4), dormindo=dict(arco=.2))
for c_ in CARAS.values(): c_.update(boca=0, pupila=.10)      # a arte nao tem boca, e o olho e todo aceso
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
