"""203 Tricordio, adulto: guardiao canino de armadura ameixa, laranja, vinho e ouro; elmo de mascara clara com flor-de-lis, ombreiras em cabeca de cao (uma calada, outra rosnando), peito em coracao com turquesa, tres chaves, saiote em pontas, rabiola de losangos, lanca e escudo de pipa; sem boca.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=797)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cerbero import *
from cerbero import _LA, _VI, _OU, _AM, _CR
from chas_vivo import tronco_, cranio
from dragao_pipa import rente_
from corpos import *
from lynx import saia_segue
from etrusco import tranca
from general_vivo import borda, gola
from potro import mecha
R = Regua(.0042, 1068, 365); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Tricordio', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1070, 208), p(0, 1070, 182), p(0, 1066, 98), p(48, 1080, 118), p(64, 1082, 152), p(84, 1052, 186), p(22, 1070, 222), p(44, 1062, 275), p(58, 1066, 332))
MD, ME = (-88, 1048, 190), (82, 1046, 188)
m.osso('orelha', 'cabeca', p(17, 1076, 63), True); m.osso('saia', 'quadril', p(30, 1064, 200), True); m.osso('pano', 'quadril', p(0, 1044, 200)); m.osso('pano2', 'quadril', p(0, 1090, 198)); m.osso('lanca', 'mao_D', p(*MD)); m.osso('escudo', 'mao_E', p(82, 1030, 196)); m.osso('fita1', 'quadril', p(0, 1093, 192)); m.osso('fita2', 'fita1', p(-6, 1122, 232))
# ---- corpo
TR = [(240, 1070, 1068, 0), (228, 1088, 1048, 20), (210, 1092, 1044, 29), (195, 1090, 1044, 26), (178, 1087, 1044, 20), (150, 1097, 1034, 32), (136, 1100, 1031, 39), (122, 1098, 1038, 39), (111, 1091, 1047, 25), (94, 1082, 1050, 15)]; fr, tr = rente_(TR, -1), rente_([(q[0], q[2], q[1], q[3]) for q in TR], 1)
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AM); t.cor(AME, (t.n[..., 1] < -.3) | (X > 1086)); q = (Y > 164) & (Y < 206); l = np.interp(Y, [160, 182, 206], [30, 17, 24]); t.cor(LA, q & (a > l - 3.5) & (a < l + 4)); t.cor(LA, q & (X < 1066) & (a < np.interp(Y, [176, 186, 206], [7, 6, 9]))); return t.img
tronco_(m, R, TR, (206, 182), corpo_, 1.7)
gola_(m, p, K, 1066, -1, [(92, 18, 18, 6), (108, 23, 23, 10)], lambda t: (t.cor(LA), t.cor(OU, t.r > .80), t.img)[-1], "tronco", 4); gola_(m, p, K, 1068, -1, [(101, 23, 23, 8), (108, 29, 30, 10), (115, 34, 35, 12)], lambda t: (t.cor(AM), t.cor(OU, t.r > .74), t.cor(OUE, (t.r > .74) & (R.X(t.z) > 1068)), t.img)[-1], "tronco", 5)
# ---- peito e costas em coracao
def peito(t, x, y):
    a = abs(x); b = y < np.interp(a, [0, .25, .5, .75, 1], [.40, .58, .68, .66, .60]); s = x > .0; t.cor(LA); t.cor(LAE, (y > .5) & (a > .82)); t.cor(VI, b); t.cor(VIE, b & (a > .42)); t.cor(AME, t.c > .998); return t.img
for f_, o_ in ((lambda x, y: p(x, fr(min(abs(x), 38), 184 - y, 5) - .3, 184 - y), (0, 0, 1)), (lambda x, y: p(x, tr(min(abs(x), 38), 184 - y, 5), 184 - y), (0, 0, -1))): friso(m, 'tronco', coracao(m, 'tronco', f_, 41, 59, 5 * K, peito, o_, dens=1.3, n=6, nr=5), 2.7 * K, ouro, False, 5, True)
joia(m, 'tronco', lambda x, y: p(x, 1020.5 + .25 * abs(x), 151 - y), 11, 22, 4 * K, 1.7 * K); joia(m, 'tronco', lambda x, y: p(x, 1107 - .2 * abs(x), 151 - y), 9, 18, 4 * K, 1.5 * K, (0, 0, -1)); no_(m, 'tronco', p(41, 1052, 144), 7 * K, (.8, 0, .7), True)
# ---- cinto, nos e tres chaves
for L in ([(0, 1035, 206), (12, 1036, 201), (21, 1040, 195), (28, 1052, 190)], [(0, 1036, 196), (12, 1038, 190), (18, 1041, 182)]): fio(m, 'quadril', [p(*q) for q in L], 2.3 * K, ouro)
no_(m, 'quadril', p(0, 1033, 201), 6 * K); no_(m, 'quadril', p(20, 1038, 194), 6 * K, (.3, 0, 1), True); chave(m, 'pano', p(0, 1031, 204), 25 * K); chave(m, 'saia', p(21, 1035, 199), 23 * K, (.25, 0, 1), True)
# ---- saiote
vo, ao, lo = folha_(*_VI, *_OU, .19), folha_(*_AM, *_LA, .20), folha_(*_VI, *_LA, .24)
petala(m, p, K, 'pano', [(0, 1040, 200, 10), (0, 1035, 222, 14), (0, 1033, 244, 19), (0, 1035, 277, 0)], vo, (0, 0, 1), False, 5, 7, 1.6)
for L, c, o in (([(18, 1045, 200, 11), (33, 1039, 226, 15), (43, 1037, 252, 0)], ao, (.35, 0, 1)), ([(26, 1052, 190, 13), (54, 1056, 212, 19), (80, 1060, 238, 0)], ao, (.6, .5, .7)), ([(28, 1066, 194, 15), (58, 1074, 232, 21), (80, 1084, 270, 0)], lo, (.9, .1, .1)), ([(24, 1082, 194, 15), (46, 1096, 228, 21), (60, 1108, 262, 0)], folha_(*_LA, *_VI, .12), (.6, .2, -.9)), ([(10, 1088, 196, 14), (20, 1102, 240, 18), (26, 1110, 280, 0)], lo, (.2, .1, -1))): petala(m, p, K, 'saia', L, c, o, True, 5, 7, 1.5)
petala(m, p, K, 'pano2', [(0, 1086, 200, 12), (0, 1092, 244, 20), (0, 1090, 290, 0)], folha_(*_VI), (0, 0, -1), False, 5, 5, 1.3)
for L in ([(12, 1042, 187, 6), (30, 1050, 181, 9), (45, 1062, 186, 0)], [(26, 1060, 180, 9), (33, 1078, 184, 11), (38, 1100, 198, 0)]): petala(m, p, K, 'quadril', L, folha_(*_LA, *_OU, .12), (.6, .5, .6), True, 5, 4, 1.4)
# ---- ombreiras: colar de placa, franja e cabeca de cao
arc = lambda a, r, Y, g0, g1, n: [V(*p(a, 1083 - r * np.sin(g), Y - r * np.cos(g))) for g in np.radians(np.linspace(g0, g1, n))]
chapa(m, 'braco', [arc(33, 16, 116, -140, 140, 11), arc(40, 22, 116, -140, 140, 11), arc(47, 25, 116, -140, 140, 11)], 4 * K, borda(*_AM, *_OU, .30), (1, .3, .2), True, 1.4)
G = np.radians(np.linspace(-150, 150, 11)); cx = [(49, 21, 124), (54, 25, 133)]; zz = [151 if i % 2 else 138 for i in range(11)]
chapa(m, 'braco', [[p(a + r * np.cos(g), 1082 - r * np.sin(g), Y) for g in G] for a, r, Y in cx] + [[p(58 + (31 + 4 * (i % 2)) * np.cos(g), 1082 - (31 + 4 * (i % 2)) * np.sin(g), zz[i]) for i, g in enumerate(G)]], 4 * K, lambda t: (t.cor(LA), t.cor(LAE, (t.c * 5) % 1 > .5), t.cor(OU, (t.r > .30) & (t.r < .42)), t.cor(LAE, t.c > .995), t.img)[-1], (1, .1, 0), True, 1.5)
def pele(boca):
    def f(t):
        a, h, s = abs(t.x), t.y, t.z; t.cor(AM); t.cor(AME, h < -46); q = poli(s, h, [(66, -8), (34, 14), (14, 34), (-18, 41), (-46, 26), (-70, 12), (-44, -8), (-30, -40), (-14, -24), (20, -12), (66, -14)]); t.cor(LA, q); t.cor(LAE, q & (s < -30)); t.cor(CR, (a > 4) & poli(s, h, [(30, 12), (4, 28), (-16, 32), (2, 21)]))
        c = poli(s, h, [(70, -10), (40, -8), (4, -17), (-20, -24), (-32, -44), (-26, -70), (70, -80)]); t.cor(CR, c); t.cor(CRE, c & (t.n[..., 1] < -.55)); t.cor(TINTA, (a > 6) & poli(s, h, [(24, -5), (-18, 14), (-20, 10), (-6, -4)]))
        if boca: t.cor(GOELA, (t.n[..., 1] < -.30) & (s < 48) & (s > -16) & (h > -52) & (h < -20))
        else: t.cor(TINTA, (s > -14) & (abs(h - np.interp(s, [-14, 10, 44, 60], [-34, -40, -47, -40])) < 1.3))
        return t.img
    return f
TU_ = [(ameixa, [(40, 8, -40, 13), (52, 10, -62, 12), (56, 16, -88, 0)]), (creme, [(38, -22, -24, 14), (46, -38, -40, 12), (48, -60, -52, 0)]), (ameixa, [(34, -30, -40, 14), (42, -48, -58, 12), (44, -74, -66, 0)])]
for s_, o_, ab in ((1, 'braco_E', True), (-1, 'braco_D', False)): coloca(m, cao(m, o_, pele(ab), ab, tufos=TU_, alto=80), p(70 * s_, 1078, 109), base_((.97 * s_, -.06, .24)), .47 * K)
# ---- bracos, manoplas e maos
bra = lambda t: (t.cor(AM), t.cor(AME, volta(t, 235) > .4), t.img)[-1]
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((48, 1080, 112, 16, 18), (57, 1081, 134, 16, 17), (63, 1082, 150, 13, 14), (70, 1075, 162, 13, 15), (78, 1062, 175, 10, 12), (84, 1052, 186, 9, 10))], (152, 184), bra, 1.5, 12)
def man(t): t.cor(LA); t.cor(LAE, t.c > .55); t.cor(VI, (t.r > .44) & (t.r < .70)); t.cor(OU, (t.r < .17) | (t.r > .92)); t.cor(LAE, t.c > .995); return t.img
cano(m, p, K, 'antebraco', (64, 1082, 152), (84, 1052, 186), ((.30, 20.5, 0), (.52, 18.5, 0), (.74, 15.5, 0), (.96, 14, 0)), (-175, 175), 4, man, 13, 1.4)
punho_v(m, p(*MD), K, .84, -1, ameixa, ameixa); m.tubo('mao_D', [(*p(-79, 1041, 186), 3.4 * K, 3.4 * K), (*p(-82, 1034, 180), 3.4 * K, 3.4 * K), (*p(-86, 1031, 171), 0, 0)], creme, 6, livre=True, tampa=False)
elip(m, 'mao_E', p(82, 1046, 189), (14 * K, 8.5 * K, 12 * K), ameixa, False, 10)
for i in range(4): x = 82 + (i - 1.5) * 7.2; y = 1.6 * abs(i - 1.5); m.tubo('mao_E', [(*p(x, 1044, 187 + y), 4.4 * K, 4.4 * K), (*p(x, 1032, 186 + y), 4.6 * K, 4.6 * K), (*p(x, 1023, 191 + y), 4.4 * K, 4.4 * K), (*p(x, 1021, 199 + y), 3.6 * K, 3.6 * K)], ameixa, 7, (1, 0, 0), livre=True); m.tubo('mao_E', [(*p(x, 1021, 196 + y), 3.7 * K, 3.7 * K), (*p(x, 1019.5, 204 + y), 2.8 * K, 2.8 * K), (*p(x, 1022, 214 + y), 0, 0)], creme, 6, (1, 0, 0), livre=True, tampa=False)
m.tubo('mao_E', [(*p(69, 1046, 188), 4.4 * K, 4.4 * K), (*p(64, 1036, 192), 4 * K, 4 * K), (*p(66, 1026, 199), 0, 0)], ameixa, 7, (0, 1, 0), livre=True, tampa=False)
# ---- pernas
per = lambda t: (t.cor(AM), t.cor(AME, (volta(t, 235) > .45) | (abs(R.Y(t.y) - 262 + 8 * volta(t, 0)) < 2) & (volta(t, 10) > .2)), t.img)[-1]
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((25, 1068, 214, 21, 23), (34, 1066, 243, 23, 25), (41, 1062, 266, 18, 21), (45, 1062, 280, 17, 19), (51, 1066, 300, 17, 18), (56, 1067, 318, 14, 15), (59, 1066, 332, 13.5, 14), (60, 1066, 347, 16, 17))], (275, 332), per, 1.6, 14)
petala(m, p, K, 'canela', [(50, 1045, 310, 3), (48, 1038, 291, 12), (46, 1037, 264, 0)], folha_(*_VI, *_CR, .20), (.12, 0, 1), True, 4, 5, 1.8)
meia(m, p, K, 'canela', [(46, 1063, 276, 24, 30), (49, 1065, 290, 23.5, 21), (52, 1066, 306, 20, 9)], (-172, 172), 4, borda(*_LA, *_OU, 0, 0, .28, .6), 15, 1.4)
meia(m, p, K, 'canela', [(53, 1067, 315, 18, 0), (56, 1066, 329, 21.5, 0), (59, 1065, 342, 26, -9)], (-78, 78), 4, borda(*_LA, *_LA, 0), 7, 1.4); meia(m, p, K, 'canela', [(54, 1067, 314, 19, 4), (55, 1067, 322, 19, 4)], (-172, 172), 4, ouro, 9); no_(m, 'canela', p(52, 1042, 316), 8.5 * K, (.1, 0, 1), True)
pata3(m, p, K, 'pe', 63, 1084, 1012, 338, 365, 27, ameixa, creme)
# ---- rabiola: tranca e tres losangos
tranca(m, 'fita1', [p(0, 1092, 190), p(-1, 1108, 208), p(-6, 1123, 233)], 5.4 * K, ameixa, 9 * K); tranca(m, 'fita2', [p(-6, 1122, 231), p(-9, 1131, 248), p(-10, 1137, 276), p(-10, 1139, 302)], 4.2 * K, ameixa, 9 * K)
for c, a, b in (((-9, 1131, 250), (-12, 1132, 253), (-36, 1130, 296)), ((-10, 1137, 278), (-7, 1138, 281), (20, 1142, 326)), ((-10, 1139, 304), (-10, 1140, 307), (-16, 1146, 356))): no_(m, 'fita2', p(*c), 6 * K, (0, 0, -1)); losango_(m, 'fita2', p(*a), p(*b), 14 * K, 4 * K, (0, .15, -1))
# ---- lanca (h = pontos acima da mao)
q_ = lambda h, r=0., a=0., X=0.: (*p(MD[0] + a, MD[1] + X, MD[2] - h), r * K, r * K)
m.tubo('lanca', [q_(-160, 3.4), q_(62, 3.4)], ouro, 8, (0, 0, 1), livre=True)
for h in (-120, -55, 34): m.tubo('lanca', [q_(h - 3, 3.4), q_(h - 1.2, 4.6), q_(h + 1.2, 4.6), q_(h + 3, 3.4)], ouro, 8, (0, 0, 1), livre=True)
m.tubo('lanca', [q_(-172, 0), q_(-163, 5.2), q_(-155, 5.2), q_(-152, 3.6)], ouro, 8, (0, 0, 1), livre=True)
for h in (58, -24): no_(m, 'lanca', q_(h, 0, 0, -1.6)[:3], 6.8 * K)
friso(m, 'lanca', coracao(m, 'lanca', lambda x, y: q_(60 + y, 0, x)[:3], 12.5, 25, 5 * K, lambda t, x, y: (t.cor(VI), t.cor(VIE, x > .1), t.img)[-1], n=6, nr=5), 2.6 * K, ouro, False, 6, True)
def lam(t): h, a = MD[2] - R.Y(t.y), abs(t.x / K - MD[0]); t.cor(LA); t.cor(LAE, h < 100); j = lambda c, u, v: a / u + abs(h - c) / v < 1; t.cor(VI, j(104, 11, 24)); t.cor(CR, j(103, 5, 20)); return t.img
m.tubo('lanca', [(*q_(80)[:3], 3 * K, 3 * K), (*q_(100)[:3], 15 * K, 5 * K), (*q_(108)[:3], 13.4 * K, 5 * K), (*q_(156)[:3], 0, 0)], lam, 4, (0, 0, 1), livre=True, dens=2.2, tampa=False)
# ---- escudo de pipa
ES = lambda x, y: p(82 + x, 1030 + .10 * abs(x), 322 - y)
def esc(t, x, y): a = abs(x); q = abs(a - .47) / .47; t.cor(AM); t.cor(AME, x > 0); c = y < .90 - .17 * q ** 1.3; t.cor(LA, c); t.cor(LAE, c & (x > 0)); c = y < .77 - .15 * q ** 1.3; t.cor(VI, c); t.cor(VIE, c & ((x > 0) == (a < .5 * y / .76))); return t.img
P = coracao(m, 'escudo', ES, 42, 134, 4 * K, esc, dens=1.4, forma=PIPA, n=8, nr=6); friso(m, 'escudo', P, 3.3 * K, ouro, False, 6, True); fio(m, 'escudo', [V(*ES(0, h)) + V(0, 0, .002) for h in (4, 60, 121)], 3 * K, ouro, False); m.tubo('escudo', [(*ES(0, 12), 5 * K, 5 * K), (*ES(0, 4), 5.4 * K, 5.4 * K), (*ES(0, -10), 0, 0)], ouro, 8, livre=True, tampa=False)
for x, y in ((0, 104), (0, 10), (19, 133), (-19, 133), (41.5, 98), (-41.5, 98)):
    no_(m, 'escudo', V(*ES(x, y)) + V(0, 0, 1.6 * K), 7.4 * K)
for y in (40, 72): m.tubo('escudo', [(*ES(0, y + d), r * K, r * K) for d, r in ((-3, 3), (-1, 4.2), (1, 4.2), (3, 3))], ouro, 8, livre=True)
# ---- cabeca: elmo ameixa, mascara creme de quina, viseira laranja em asa e flor-de-lis
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AM); t.cor(AME, (t.n[..., 1] < -.35) | (X > 1078)); f = X < 1062; t.cor(OU, f & (poli(a, Y, [(-1, 57), (1.6, 60), (2.6, 68), (4.8, 66), (5.6, 61), (7.4, 67), (5, 72.5), (2.4, 74), (-1, 90)]))); t.cor(TINTA, f & (Y > 71) & (Y < 91)); return t.img
cranio(m, R, [(53, 1066, 1066, 0), (57, 1080, 1051, 11), (67, 1090, 1040, 17), (80, 1091, 1036, 18), (90, 1086, 1038, 16), (98, 1078, 1043, 11), (103, 1062, 1050, 0)], cara, 5.)
MS = [[(0, 1031, 88), (3.5, 1032.4, 86), (8, 1035, 85.5), (12, 1038.5, 84.5), (17.5, 1047, 80)], [(0, 1031.5, 94), (3.5, 1033, 92.5), (8, 1035.5, 91), (12, 1039, 89), (17, 1047, 86)], [(0, 1034, 105), (3.2, 1035.4, 103), (7, 1037.6, 100.5), (11, 1041, 98), (14.5, 1047, 96)]]
def masc(t): a, Y = abs(t.x) / K, R.Y(t.y); t.cor(CR); t.cor(CRE, (a > 12.5) | (Y > 98 - .1 * a) & (a > .8)); t.cor(TINTA, poli(a, Y, [(10.4, 86.5), (9.4, 92), (4.6, 97), (6, 90.5)])); t.cor(CRE, t.c > .995); return t.img
grade(m, p, K, 'cabeca', MS, masc, (.2, 0, 1), 3, 3.2)
VS = [[(0, 1036, 73), (5, 1037, 70), (11, 1040, 67), (18, 1046, 66), (27, 1064, 67), (36, 1098, 66)], [(0, 1031, 80), (4.6, 1034, 75), (11, 1038, 71.5), (18, 1045, 70), (27, 1063, 73), (36, 1099, 67)], [(0, 1030, 88), (3.6, 1034.5, 80), (11, 1038, 75), (18.5, 1045, 72.5), (27, 1062, 80), (36, 1100, 68)]]
def vis(t): t.cor(LA); t.cor(LAE, (t.r > .62) & (t.c > .1)); t.cor(OU, t.c < .075 - .03 * t.r); t.cor(LAE, t.c > .995); return t.img
grade(m, p, K, 'cabeca', VS, vis, (.2, .3, 1), 3.5, 2.6); friso(m, 'cabeca', [p(0, X, Y) for X, Y in ((1052, 57), (1043, 64), (1035, 73), (1029.5, 81), (1028, 90))], 1.3 * K, ouro, False, 5)
for L, c in (([(17, 1050, 82, 7), (24, 1066, 84, 9), (31, 1088, 80, 0)], folha_(*_LA)), ([(16, 1052, 91, 6), (21, 1066, 94, 8), (25, 1084, 93, 0)], folha_(*_LA, *_AM, .12)), ([(15, 1070, 76, 9), (24, 1084, 74, 8), (29, 1100, 77, 0)], folha_(*_AM))): petala(m, p, K, 'cabeca', L, c, (1, .1, .4), True, 3.5, 3, 1.8)
orelha(m, R, (17 * K, 1070, 66), (30 * K, 1092, 40), 10.5 * K, AM, AME, LA, (.45, .1, 1), .006, .62)
elip(m, 'cabeca', p(0, 1068, 53), (5.5 * K, 4.6 * K, 5.5 * K), ouro, False, 9); fl = folha_(*_VI, *_OU, .24)
petala(m, p, K, 'cabeca', [(0, 1068, 51, 2), (0, 1069, 42, 4.6), (0, 1070, 36, 4.2), (0, 1070, 27, 0)], fl, (0, 0, 1), False, 4, 2.5, 2.)
LS = suave(np.array([(1.5, 50), (4.5, 42), (9, 36.5), (14, 36), (16.6, 41), (15, 46.5), (11, 47)], float), 2); friso(m, 'cabeca', [p(a, 1069, Y) for a, Y in LS], 1.7 * K, ouro, True, 6); chapa(m, 'cabeca', [[p(a, 1069, Y) for a, Y in ((2.5, 49), (6, 42), (10, 38), (14, 37.5), (15.5, 41))], [p(a, 1069, Y) for a, Y in ((3.5, 50), (7, 46), (10, 43.5), (12.5, 43.5), (14.5, 45))]], 2.4 * K, vinho, (0, 0, 1), True, 1.5)
# ---- movimento: vigia de lanca em pe; estocada comprida com a lanca na horizontal
cs, fs = repouso(m); so = lambda c, b: (c[0], c[1], c[2] + .025 * b); firme = lambda b=0.: {**aponta(m, 'E', cs, so(fs, b)), **aponta(m, 'D', cs, so(fs, b))}; LZ, EZ = (0, 0, 3), (0, 0, 0)
def estoca(Z, pn):
    Z = {**Z, **firme(), 'lanca': LZ}
    arma = {**mira(m, {**pes((.06, 0, .20, 0), (.12, 0, -.38, 10)), 'baixa': .26, 'leva': -.05, 'quadril': (0, -24, 0), 'tronco': (4, -26, 0), 'cabeca': (-2, 48, 0)}, 'D', (.50, -.45, -.75), (.10, -.10, 1.)), 'lanca': (86, 0, 0), 'escudo': (-10, 0, 0), 'fita1': (24, 0, 0), 'fita2': (14, 0, 0)}; arma = mira(m, arma, 'E', (.25, -.55, .80), (-.10, .10, 1.))
    bate = {**mira(m, {**pes((.06, 0, .72, 0), (.12, 0, -.62, 34)), 'baixa': .46, 'leva': .13, 'quadril': (8, 18, 0), 'tronco': (20, 26, 0), 'cabeca': (-24, -42, 0)}, 'D', (.12, -.14, 1.), (-.06, .04, 1.)), 'lanca': (90, 0, 0), 'escudo': (-34, 0, 0), 'fita1': (52, 0, 0), 'fita2': (18, 0, 0), 'pano2': (24, 0, 0)}; bate = mira(m, bate, 'E', (.80, -.50, .10), (.30, -.20, .90))
    return cena((0, Z), (.26, arma), (.38, {**arma, 'baixa': .32, 'leva': -.07}), (.47, bate, 'bate'), (.68, {**bate, 'leva': .145}), (.87, {**Z, 'baixa': .14, 'lanca': (30, 0, 2)}), (1, Z))
rampa_ = lambda f, a, b: min(1, max(0, (f - a) / b))
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=19, pesado=.5, cenas=dict(ataque=estoca), troca=dict(espera=lambda f: {**firme(S(f)), 'lanca': LZ}, andar=lambda f: {**firme(S(f, 2)), 'lanca': (16, 0, 3), 'escudo': (-10, 0, 0)}, dano=lambda f: {**firme(), 'lanca': (40 * np.sin(np.pi * rampa_(f, 0, 1)) ** .6, 0, 3), 'escudo': (-26 * np.sin(np.pi * rampa_(f, 0, 1)) ** .6, 0, 0)}, vitoria=lambda f: {**aponta(m, 'D', (.80, .30, .30), (.20, 1., .20)), **aponta(m, 'E', cs, fs), 'lanca': (0, 0, 8), 'escudo': (-18, 0, 0)},
    queda=lambda f: {**firme(), 'lanca': (76 * rampa_(f, .12, .22), 0, 0), 'escudo': (-74 * rampa_(f, .12, .25), 0, 0), 'fita1': (60 * rampa_(f, .12, .25), 0, 0), 'fita2': (24 * rampa_(f, .12, .25), 0, 0), 'pano2': (40 * rampa_(f, .12, .25), 0, 0)}), tempos=dict(ataque=1.5), mexe={'saia': (2, 0, 2), 'pano': (3, 0, 0), 'pano2': (3, 0, 0), 'fita1': (5, 0, 3), 'fita2': (7, 0, 4)})
nivela(m, 'lanca'); nivela(m, 'escudo'); saia_segue(m, ['pano'], ['saia'], ['pano2'], teto=45)
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 24, 7.2 * K, 3.4 * K; OC, NO = rv.pousa(m, cara, 10.5 * K, R.p(0, 0, 81.2)[1], .010); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'ffa41c', '4e3044', '160c14', (-.022, .0015, .0026, .0038, .0046))
MED = rv.medidas('tricordio', OC, NO, KO, iris=[[255, 214, 96], [255, 164, 28], [176, 84, 12]], longe=4.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 12, .0050)
CARAS = rv.caras(dict(abre=1.45, bravo=.8, pupila=.35, boca=0, sorriso=0), bravo=dict(bravo=1.4), dormindo=dict(arco=.2))
for c_ in CARAS.values(): c_['boca'] = 0      # elmo sem boca
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
