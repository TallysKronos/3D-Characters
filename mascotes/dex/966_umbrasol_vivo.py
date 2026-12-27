"""966 Umbrasol, adulto: lorde dragao do eclipse. Quatro bracos grandes de garra de ouro, quatro maozinhas brancas segurando o sol negro no peito, dois pares de asas de morcego, chifres em anel, juba lilas, casaca de pontas e cauda trancada com dois pingentes. Boca so em traco.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=835)."""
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
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from voo import poli, molde
from preguica import Peles, SV
import rosto_vivo as rv
from tiras import *
from lorde import *
R = Regua(.0095, 1075, 331); K = R.k; m = Mascote('Umbrasol', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; I = np.interp
_NO, _RX, _MG, _LI, _OR, _VR = ('3b2263', '241242'), ('7a1a92', '4f1068'), ('c4187e', '860e5c'), ('e2cdf2', 'b394d6'), ('f8b830', 'bd741c'), ('dc2030', '981026')
NO_, NOE, RX, RXE, MG, MGE, LI, LIE, OR, ORE, VR, VRE, CM, CME, TI, AM = map(c1, (*_NO, *_RX, *_MG, *_LI, *_OR, *_VR, 'fdecd0', 'dcb698', '160a26', 'fff0a0')); noite, roxo, mag, lilas, our, verme, crem, branca = (dupla(*c) for c in (_NO, _RX, _MG, _LI, _OR, _VR, ('fdecd0', 'dcb698'), ('fdf6fa', 'd2bcdc')))
bipede(m, p(0, 1075, 166), p(0, 1074, 146), p(0, 1074, 92), p(26, 1074, 122), p(66, 1070, 128), p(106, 1062, 143), p(14, 1074, 172), p(26, 1068, 216), p(33, 1078, 284))
for a, b, c in (('braco2', 'tronco', (28, 1074, 102)), ('antebraco2', 'braco2', (62, 1070, 104)), ('mao2', 'antebraco2', (98, 1062, 105)), ('maozinha', 'tronco', (20, 1062, 122)), ('asa', 'tronco', (16, 1092, 100)), ('ponta', 'asa', (60, 1127, 76)), ('asa2', 'tronco', (14, 1090, 140)), ('aba', 'quadril', (12, 1082, 168))): m.osso(a, b, p(*c), True)
m.osso('sol', 'tronco', p(0, 1050, 122)); m.osso('juba1', 'cabeca', p(0, 1088, 84)); m.osso('juba2', 'juba1', p(4, 1112, 112)); m.osso('pano', 'quadril', p(0, 1054, 162)); m.osso('fita1', 'quadril', p(0, 1094, 162))
for n_, pai, c in (('cauda1', 'quadril', (0, 1092, 178)), ('cauda2', 'cauda1', (6, 1130, 214)), ('cauda3', 'cauda2', (22, 1170, 246)), ('pingos', 'cauda3', (24, 1144, 264))): m.osso(n_, pai, p(*c))
# ---- tronco escuro com faixas creme
TR = [(192, 1076, 1070, 0), (170, 1094, 1056, 23), (144, 1089, 1058, 17), (130, 1092, 1058, 23), (116, 1095, 1056, 30), (104, 1095, 1058, 32), (96, 1090, 1061, 22), (78, 1080, 1062, 10)]; fr_ = rente_(TR, -1); tr_ = rente_([(q[0], q[2], q[1], q[3]) for q in TR], 1)
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1075; t.cor(NO_); t.cor(NOE, t.n[..., 1] < -.5); t.cor(CM, f & (Y < 108) & (a < 5 + .5 * (108 - Y)) & (a > .55 * (Y - 92))); t.cor(CM, f & risco(a, Y, [(30, 97, 3), (22, 103, 4), (12, 106, 3), (4, 112, .5)])); t.cor(CM, f & (Y > 134) & (Y < 156) & (a < (Y - 134) * .34)); t.cor(CM, f & risco(a, Y, [(24, 122, .5), (18, 132, 2.6), (13, 146, 2.4), (13, 154, .5)]))
    t.cor(CM, ~f & risco(a, Y, [(0, 138, .6), (3, 130, 3), (9, 120, 3), (15, 113, .5)])); return t.img
tronco_(m, R, TR, (162, 142), pele, 1.8)
# ---- pernas de dragao, corda no tornozelo e patas de garra
def per(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = t.n[..., 2] > .1; c = I(Y, [170, 216, 260, 285], [16, 27, 31, 33]); t.cor(NO_); t.cor(NOE, t.n[..., 0] * np.sign(t.x) < -.6); t.cor(CM, f & risco(a - c, Y, [(7, 176, .5), (6, 192, 2.4), (2, 206, 1.6), (0, 214, .5)])); q = f & (Y > 210) & (Y < 262) & (abs(a - c) < I(Y, [210, 222, 236, 246, 262], [9, 8, 9, 4, 2])); t.cor(CM, q); t.cor(RX, f & (abs(a - c) / 4 + abs(Y - 232) / 9 < 1)); t.cor(CM, (t.n[..., 0] * np.sign(t.x) > .5) & risco(X, Y, [(1064, 214, .5), (1074, 226, 3), (1080, 244, 2.4), (1078, 262, .5)])); return t.img
tubo_(P, ['coxa', 'canela'], [(13, 1074, 168, 13, 18), (18, 1072, 184, 14.6, 17), (23, 1068, 202, 12.4, 14), (27, 1067, 218, 9.8, 11.4), (29, 1072, 236, 10.6, 12), (31, 1078, 256, 8.4, 9.6), (33, 1078, 284, 11, 12)], per, 12, cortes=(.44,), par=True, dens=1.6)
argola(P, 'canela', elipse_((32, 1078, 275), (13, 0, 0), (0, 14, 0), 10), 3.6, our, True); aro(P, 'canela', elipse_((32.4, 1077, 284), (15, 0, 0), (0, 16, 2), 10), 4.6, True, 12, 6, 1); bolota(P, 'canela', (31, 1061, 283), 6, None, True, 7, 5)
def pata(t): t.cor(NO_); t.cor(NOE, t.n[..., 1] < -.3); t.cor(CM, (abs(abs(t.x) / K - 35) < 2.2) & (t.n[..., 1] > .1)); return t.img
tubo_(P, ['pe'], [(33, 1090, 304, 14, 13), (34, 1080, 302, 19, 18), (35, 1066, 309, 22, 15), (36, 1053, 316, 21, 11), (37, 1046, 320, 15, 7)], pata, 12, (0, 1, 0), par=True, ini=True, dens=1.6)
for a, X, x1, w in ((17, 1058, 1034, 7), (30, 1050, 1022, 8.4), (45, 1052, 1026, 8.4), (58, 1064, 1042, 7)): P.mc('pe', [(a, X + 8, 312, w * .7), (a, X, 311, w), (a + (a - 36) * .12, X - (X - x1) * .55, 318, w * .74), (a + (a - 36) * .2, x1, 330.4, 0)], our, 1., 6, True, 1)
P.mc('pe', [(33, 1092, 303, 5), (33, 1097, 306, 6.4), (33, 1101, 318, 4), (33, 1096, 330, 0)], our, 1., 6, True, 1)
# ---- quatro bracos grandes
def bra(t): t.cor(NO_); t.cor(NOE, t.n[..., 1] < -.45); q = (t.s < .44) & (t.n[..., 1] > .28 - .5 * (t.s < .2)); t.cor(CM, q); t.cor(CME, q & (t.n[..., 2] < -.6)); t.cor(RX, (t.s > .50) & (t.s < .60) & (t.n[..., 1] > .2)); return t.img
tubo_(P, ['braco2', 'antebraco2'], [(18, 1075, 102, 10, 11), (32, 1073, 99, 12, 12), (48, 1071, 101, 9.4, 9.4), (62, 1070, 104, 7.4, 7.4), (76, 1067, 104, 9, 9), (90, 1064, 104.6, 7.6, 7.6), (100, 1062, 105, 6.4, 6.4)], bra, 10, (0, 0, 1), (.52,), True, dens=1.6)
tubo_(P, ['braco', 'antebraco'], [(16, 1075, 120, 9, 10), (32, 1073, 122, 11, 11), (50, 1071, 126, 9, 9), (66, 1070, 128, 7.6, 7.6), (82, 1067, 133, 9.6, 9.6), (96, 1064, 139, 8.4, 8.4), (108, 1062, 144, 7, 7)], bra, 10, (0, 0, 1), (.54,), True, dens=1.6)
for o, c, e, r in (('antebraco2', (95, 1063, 105), (0, 1), 9), ('antebraco', (103, 1063, 142), (-.38, 1), 10)): argola(P, o, elipse_(c, (e[0] * r, 0, e[1] * r), (0, r, 0), 8), 2.8, our, True, 6); argola(P, o, elipse_((c[0] - 5, c[1], c[2] - 5 * (o == 'antebraco') * .4), (e[0] * r, 0, e[1] * r), (0, r, 0), 8), 2.4, verme, True, 6)
P.fio('antebraco', [(76 + 7 * np.cos(g) * (1 - g / 11), 1056.4, 132 - 7 * np.sin(g) * (1 - g / 11)) for g in np.linspace(0, 7, 9)], 1.7, our, True, 4, False); P.fio('antebraco2', [(76 + 6 * np.cos(g) * (1 - g / 11), 1057, 104 - 6 * np.sin(g) * (1 - g / 11)) for g in np.linspace(0, 7, 8)], 1.5, our, True, 4, False)
elip(m, 'mao2', p(108, 1060, 105), (10 * K, 9 * K, 7 * K), noite, True, 9); dedos(P, 'mao2', (108, 1059, 104), [(122, 1040, 84), (136, 1044, 98), (134, 1046, 118), (118, 1036, 128)], 4.4, noite, our, (4, 3, -1))
elip(m, 'mao', p(117, 1060, 149), (11 * K, 10 * K, 7.6 * K), noite, True, 9); dedos(P, 'mao', (117, 1059, 148), [(130, 1040, 126), (150, 1046, 144), (147, 1046, 166), (128, 1038, 178)], 4.8, noite, our, (4, 3, -1))
# ---- maozinhas brancas em volta do sol negro
for Y0, Y1, a1 in ((112, 108, 24), (128, 136, 25)):
    P.mc('maozinha', [(22, 1074, Y0, 6), (32, 1062, (Y0 + Y1) / 2, 5.6), (a1 + 5, 1052, Y1, 4), (a1 + 2, 1049, Y1, 3)], branca, 1., 6, True, 1); esfera(P, 'maozinha', (a1, 1046, Y1), 5.2, branca, True, 8, 6); s = 1 if Y1 > 122 else -1
    for j in range(4): P.mc('maozinha', [(a1 - 1, 1044, Y1 + s * (j * 2.2 - 3), 2), (a1 - 5, 1040, Y1 + s * (j * 2.6 - 5), 1.9), (a1 - 10, 1042, Y1 + s * (j * 2.8 - 7), .5)], branca, 1., 5, True, 1)
def cor_(t): t.cor(OR); t.cor(AM, t.r < .55); t.cor(ORE, t.r > .86); return t.img
n_ = 28; an = np.linspace(0, 2 * np.pi, n_ + 1); GC = [[p(r * np.sin(g) * (1 + (k * (.30 if i % 4 else .52) if i % 2 else -.06 * k)), X, 122 - r * np.cos(g) * (1 + (k * (.30 if i % 4 else .52) if i % 2 else -.06 * k))) for i, g in enumerate(an)] for r, X, k in ((14, 1043, 0), (18, 1043.4, .0), (21, 1045, .5), (22, 1047, 1.))]; chapa(m, 'sol', GC, 4 * K, cor_, (0, 0, 1), False, 2.6)
def negro(t): d = np.hypot(t.x / K, R.Y(t.y) - 122); t.cor(c1('120818')); t.cor(c1('5a2410'), (d > 14.6)); return t.img
elip(m, 'sol', p(0, 1046, 122), (16.4 * K, 16.4 * K, 10 * K), negro, False, 20, 'z', 1.6)
# ---- asas de morcego, dois pares
def asa_(o, A, B, C, estrela, dens=1.9):
    """A: vara de ouro; B: beira recortada; C: nervuras (indices em A, B)."""
    A, B = SV(A, 2), np.array(B, float); s = np.linspace(0, 1, 13); em = lambda Q: np.array([I(s, np.linspace(0, 1, len(Q)), Q[:, k]) for k in range(3)]).T; A, B = em(A), em(B)
    def f(t):
        a, Y = abs(t.x) / K, R.Y(t.y); t.cor(RX); t.cor(MG, (t.r > .72)); t.cor(RXE, (t.r < .22)); x, y = a - estrela[0], Y - estrela[1]; g = np.arctan2(y, x); d = np.hypot(x, y); rr = estrela[2] * (.30 + 1.25 * abs(np.cos(3.5 * g + .5)) ** 9 * (.62 + .38 * np.cos(g - .9))); t.cor(CM, d < rr); t.cor(AM, d < rr * .42); return t.img
    vela(P, o, A, B, f, 1.8, (.3, 0, 1), True, (0, .33, .67, 1), 0, dens); Molde(m, R).fio(o, [tuple(q) for q in A], I(np.linspace(0, 1, 13), [0, .1, .8, 1], [3, 3.4, 2.4, .4]), our, True, 5)
    for i in C: Molde(m, R).fio(o, [tuple(A[C[0] if o == 'asa2' else 0] * (1 - q) + B[i] * q + np.array((0, -1.4, -5 * np.sin(np.pi * q)))) for q in (.02, .35, .7, .97)], [1.8, 1.6, 1.3, .5], our, True, 5)
asa_('ponta', [(49, 1117, 22), (72, 1130, 32), (98, 1152, 50), (120, 1176, 72), (135, 1199, 96)], [(56, 1122, 48), (60, 1126, 74), (58, 1130, 92), (76, 1140, 82), (90, 1150, 98), (100, 1162, 80), (112, 1176, 84), (124, 1190, 82), (135, 1199, 96)], (6, 3), (72, 58, 17))
P.mc('ponta', [(50, 1118, 24, 3), (43, 1112, 19, 3), (34, 1106, 15, 0)], our, 1., 6, True, 1); esfera(P, 'ponta', (49, 1117, 22), 4.8, our, True, 9, 7)
P.mc('asa', [(12, 1088, 102, 5), (34, 1108, 92, 4.4), (58, 1126, 77, 3.6), (52, 1120, 46, 2.6), (49, 1117, 24, 2)], roxo, 1., 6, True, 2); bolota(P, 'ponta', (60, 1125, 75), 6.4, None, True, 8, 6)
for L in ([(60, 1125, 78, 2), (66, 1126, 88, 3.4), (70, 1128, 100, 0)], [(59, 1125, 78, 2), (56, 1124, 90, 3.4), (58, 1126, 104, 0)]): petala(m, p, K, 'ponta', L, verme, (.2, 0, 1), True, 2, 2, 1.2)
asa_('asa2', [(12, 1090, 138), (46, 1106, 146), (82, 1134, 164), (112, 1162, 196), (135, 1188, 246)], [(20, 1096, 152), (36, 1106, 160), (46, 1114, 178), (56, 1124, 178), (67, 1134, 200), (80, 1146, 184), (98, 1160, 190), (118, 1176, 212), (135, 1188, 246)], (2, 6), (74, 172, 17)); bolota(P, 'asa2', (46, 1105, 146), 4.6, None, True, 7, 5)
# ---- casaca: pontas que abrem para os lados, painel da frente e laco vermelho
def cas(t): t.cor(RX); t.cor(RXE, t.c < .22); t.cor(MG, (t.r > .62) & (t.c > .42)); t.cor(CM, (abs(t.c - .5 - .22 * np.sin(5 * t.r)) < .085 * (1 - t.r) + .03) & (t.r > .10) & (t.r < .84)); return t.img
petala(m, p, K, 'aba', [(16, 1070, 166, 9), (32, 1084, 200, 14), (60, 1096, 234, 18), (96, 1104, 264, 13), (127, 1106, 300, 0)], cas, (.35, .5, .8), True, 3, 5, 1.7); petala(m, p, K, 'aba', [(12, 1080, 168, 9), (24, 1096, 212, 13), (46, 1108, 252, 15), (80, 1116, 284, 12), (100, 1118, 317, 0)], cas, (.35, .5, .8), True, 3, 5, 1.7)
petala(m, p, K, 'aba', [(14, 1086, 170, 8), (24, 1100, 216, 11), (42, 1108, 252, 9), (60, 1108, 276, 0)], mag, (.3, .3, .8), True, 3, 4, 1.4); petala(m, p, K, 'fita1', [(0, 1092, 168, 10), (0, 1102, 212, 15), (0, 1110, 254, 13), (0, 1116, 300, 0)], cas, (0, .2, -1), False, 3, 5, 1.6)
def pai_(t): t.cor(CM); b = abs(t.c - .5) * 2; t.cor(RX, b < .62); y = R.Y(t.y); t.cor(OR, (b > .62) & (y > 192)); t.cor(CM, (b < .34 * (1 - abs(y - 180) / 13) * 2)); t.cor(RX, b < .34 * (1 - abs(y - 180) / 7)); return t.img
petala(m, p, K, 'pano', [(0, 1066, 190, 9), (0, 1062, 220, 9), (0, 1062, 246, 7), (0, 1066, 274, 0)], roxo, (0, 0, 1), False, 3, 3, 1.5); petala(m, p, K, 'pano', [(0, 1051, 160, 7), (0, 1048, 176, 10), (0, 1047, 194, 8), (0, 1049, 226, 0)], pai_, (0, 0, 1), False, 3, 3, 2.2)
petala(m, p, K, 'quadril', [(15, 1055, 164, 8), (20, 1050, 184, 8), (21, 1050, 200, 0)], lambda t: (t.cor(RX), t.cor(CM, abs(t.c - .5) > .30), t.img)[-1], (.4, 0, 1), True, 3, 3, 1.6)
aro(P, 'quadril', elipse_((0, 1074, 157), (22, 0, 0), (0, 21, 0), 10), 5, False, 14, 6, 1); no_redondo(P, 'quadril', (0, 1049, 157), 6.4, 4.2, verme); bolota(P, 'quadril', (0, 1098, 157), 7, None, False, 8, 6)
for o, L, z in (('pano', [(4, 1050, 157, 2), (18, 1047, 160, 4.4), (32, 1050, 168, 4), (41, 1055, 184, 1)], 1), ('pano', [(4, 1050, 159, 2), (14, 1046, 166, 4), (26, 1048, 178, 3.6), (30, 1052, 192, 1)], 1), ('fita1', [(3, 1098, 157, 2), (18, 1103, 160, 4.4), (32, 1108, 172, 4), (40, 1110, 190, 1)], -1), ('fita1', [(3, 1099, 160, 2), (10, 1106, 170, 4.4), (17, 1112, 186, 4), (20, 1112, 202, 1)], -1)): P.mc(o, L, verme, .6, 5, True, 1)
# ---- cauda trancada com pingentes
Q = SV([(0, 1088, 176), (2, 1106, 194), (8, 1130, 212), (15, 1154, 226), (22, 1172, 246), (25, 1168, 262), (24, 1148, 265)], 2); corda_(P, ['cauda1', 'cauda2', 'cauda3'], [(*q, I(i, [0, 12], [7, 4.4])) for i, q in enumerate(Q)], 5, _RX[0], _OR[0], 17, (.34, .70)); no_redondo(P, 'pingos', (24, 1143, 264), 5.4, 3.6, verme)
def pin(c, e):
    def f(t): t.cor(c); t.cor(OR, (t.v < .16) | (abs(t.n[..., 0]) < .30)); d = V(0, 0, 0); return t.img
    return f
for a, X, c in ((20, 1137, CM), (29, 1150, RX)): P.fio('pingos', [(24, 1143, 266), (a, X, 274)], 1.4, verme, False, 5, False); esfera(P, 'pingos', (a, X, 276), 2.6, our, False, 7, 5); pingente(P, 'pingos', (a, X, 278), (a + 1, X + 3, 314), 7.6, pin(c, 0), .4, 3.4, (0, 0, 1))
# ---- cabeca de dragao, chifres em anel e juba
C = Riso(P, [((0, 74, 1072), (12.6, 12, 13, 15, 13), 2.1), ((0, 81, 1059), (7.6, 7, 7.6, 14, 16), 2.2)], 1074., 1036., ([1052, 1074], [82, 76]), (86, 6, 3)); C.alto = 1.
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(NO_); t.cor(NOE, t.n[..., 1] < -.5); f = X < 1070; t.cor(CM, f & risco(a, Y, [(1, 84, .4), (2.6, 77, 1.), (4.4, 71, 1.3), (8.6, 66, 1.1), (12, 63, .4)])); t.cor(CM, (X > 1062) & risco(X, Y, [(1060, 88, .4), (1066, 85, 1.6), (1073, 80, 2.4), (1080, 76, .6)])); yl = 86.4 - .10 * a; t.cor(TI, (X < 1064) & (abs(Y - yl) < .55)); t.cor(TI, (X < 1049) & (np.hypot((a - 3.4) / 1.5, (Y - 80.4) / .8) < 1)); return t.img
C.pele((C.costas(), 1084, 1080, 1075, 1070, 1065, 1060, 1055, 1051, 1048, 1046, C.ponta()), cara, 4.6)
def chi(t): w = t.w; t.cor(CM); t.cor(OR, (w > 112) & (w < 248)); t.cor(RX, (w < 62) | (w > 298)); t.cor(RXE, (w < 20) | (w > 340)); t.cor(ORE, (w > 200) & (w < 248)); return t.img
tubo_(P, ['cabeca'], [(5, 1060, 68, 3.6, 3.6), (14, 1053, 62, 5, 4.6), (25, 1049, 52, 6.4, 5), (29, 1052, 41, 6.4, 5), (25.6, 1060, 30, 5.2, 4.2), (17, 1069, 21, 3.4, 3), (7, 1078, 15, 0, 0)], chi, 8, (0, 0, 1), par=True, v=2, dens=2.6, fim=False)
P.mc('cabeca', [(0, 1056, 70, 4), (0, 1058, 64, 4.6), (0, 1064, 52, 0)], roxo, .8, 6, False, 1); P.mc('cabeca', [(11, 1070, 70, 4), (17, 1078, 65, 3.6), (22, 1088, 58, 0)], noite, .6, 6, True, 1)
def ju(t): t.cor(LI); t.cor(LIE, (t.n[..., 1] < -.35) | (t.n[..., 0] * np.sign(t.x + 1e-6) < -.72)); return t.img
tubo_(P, ['cabeca', 'juba1', 'juba2'], [(0, 1068, 66, 10, 6), (0, 1080, 69, 17, 12), (0, 1092, 78, 24, 15), (2, 1102, 94, 28, 16), (5, 1110, 112, 28, 15), (9, 1118, 130, 23, 13), (15, 1128, 146, 13, 9), (22, 1138, 157, 0, 0)], ju, 14, (0, .7, -.7), (.22, .55), v=2, dens=1.6, fim=False)
mj = lambda o, L, par=True: P.mc(o, L, ju, .62, 6, par, 2)
for L in ([(9, 1072, 72, 5), (20, 1076, 72, 7), (33, 1082, 74, 6), (45, 1086, 63, 0)], [(10, 1074, 78, 5), (22, 1078, 82, 7), (36, 1084, 84, 6), (52, 1092, 76, 0)], [(9, 1076, 84, 5), (20, 1082, 91, 7), (34, 1092, 95, 5), (46, 1102, 90, 0)], [(7, 1074, 66, 5), (13, 1086, 62, 6), (22, 1098, 64, 5), (30, 1108, 58, 0)]): mj('cabeca', L)
for L in ([(16, 1094, 84, 8), (30, 1106, 98, 9), (38, 1122, 108, 6), (46, 1140, 106, 0)], [(18, 1102, 100, 8), (30, 1114, 116, 9), (36, 1130, 128, 6), (46, 1146, 126, 0)]): mj('juba1', L)
for L, q in (([(-8, 1110, 116, 9), (-20, 1118, 134, 9), (-26, 1130, 148, 6), (-34, 1142, 150, 0)], 0), ([(16, 1114, 118, 9), (30, 1124, 138, 9), (38, 1136, 150, 6), (48, 1146, 148, 0)], 0), ([(0, 1112, 126, 9), (-4, 1122, 146, 8), (-2, 1132, 160, 5), (-10, 1142, 168, 0)], 0), ([(-10, 1106, 92, 7), (-16, 1118, 110, 9), (-10, 1128, 128, 8), (-16, 1140, 142, 0)], 0), ([(10, 1106, 90, 7), (6, 1120, 108, 9), (14, 1130, 126, 8), (10, 1142, 140, 0)], 0)): mj('juba2', L, False)
# ---- movimento: abre os quatro bracos, junta o eclipse e fecha as garras de cima para baixo
cs, fs = repouso(m); B2 = lambda y, z, x=0: {**par('braco2', x, y, z), **par('antebraco2', 0, y * .8, 0)}
def eclipse(Z, pn):
    arma = {**dois(m, (.86, .10, -.50), (.80, .42, -.20)), **pes((.10, 0, .10, 0), (.12, 0, -.24, 8)), 'baixa': .16, 'leva': -.05, 'tronco': (-14, 0, 0), 'cabeca': (10, 0, 0), **B2(26, 38), **par('asa', 0, 14, 20), **par('asa2', 0, 10, 14), 'sol': (0, 0, -50), 'cauda1': (10, 0, 0)}
    bate = {**dois(m, (.55, -.22, .80), (-.30, -.25, .92)), **pes((.10, 0, .40, 0), (.12, 0, -.42, 22)), 'baixa': .24, 'leva': .11, 'tronco': (16, 0, 0), 'cabeca': (-12, 0, 0), **B2(-58, -16), **par('asa', 0, -22, -18), **par('asa2', 0, -16, -12), 'sol': (0, 0, 130), 'cauda1': (-12, 0, 0)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'baixa': .22, 'tronco': (-17, 0, 0), 'sol': (0, 0, -80)}), (.47, bate, 'bate'), (.60, {**bate, 'leva': .13, 'sol': (0, 0, 220)}), (.84, {**Z, 'baixa': .12, 'sol': (0, 0, 340)}), (1, {**Z, 'sol': (0, 0, 360)}))
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=20, pesado=.4, cenas=dict(ataque=eclipse), troca=dict(vitoria=lambda f: {**dois(m, (.86, .42, .15), (.70, .70, .20)), **B2(0, 30), **par('asa', 0, 0, 10 * S(f, 2)), **par('asa2', 0, 0, 8 * S(f, 2, .1))}, queda=cede(m, cs, fs, (.90, -.35, .10), (.80, -.50, .30), -14)), tempos=dict(espera=2.8, andar=1., ataque=1.5), mexe={'asa': (0, 5, 4), 'ponta': (0, 3, 3), 'asa2': (0, 5, 4), 'braco2': (2, 2, 4), 'antebraco2': (0, 4, 2), 'maozinha': (1, 2, 0), 'aba': (3, 0, 3), 'pano': (3, 0, 0), 'fita1': (3, 0, 2), 'juba1': (2, 0, 2), 'juba2': (3, 0, 3), 'cauda1': (2, 0, 3), 'cauda2': (2, 4, 3), 'cauda3': (3, 5, 4), 'pingos': (5, 0, 5)})
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 26, 5.6 * K, 3.1 * K; o_ = C.sup(7.2, 73.6, .5); OC = V(*o_); q_ = [V(*C.sup(a, Y)) for a, Y in ((8.4, 73.6), (6., 73.6), (7.2, 72.4), (7.2, 74.8))]; NO = uni(np.cross(q_[0] - q_[1], q_[2] - q_[3])); NO = uni((NO if NO[2] > 0 else -NO) * V(1, .5, 1.2)); print('olho', OC, NO)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'ffd21a', _NO[0], '160a26', (-.02, .0012, .0022, .0032, .0040))
MED = rv.medidas('umbrasol', OC, NO, KO, iris=[[255, 240, 120], [255, 206, 30], [230, 140, 20]], longe=5.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 14, .0040)
CARAS = rv.caras(dict(abre=1.5, bravo=1., pupila=.35, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(bravo=0, abre=1.9), triste=dict(bravo=.1), animado=dict(bravo=.4), dormindo=dict(arco=.2))
for c_ in CARAS.values(): c_['boca'] = 0      # a boca da arte e so um traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
