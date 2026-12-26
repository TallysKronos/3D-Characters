"""207 Tufanocorte, adulto Mata Verde: cervo de vento de pelo em folhas petroleo e verdes, peito e cara creme, dois chifres enormes em roda de pipa (varetas de bambu, vela em espiral), amarras de corda, cascos fendidos claros e rabiola em redemoinho. Boca so em traco.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=813)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from cenas import *
from potro import mecha, corpo, cabeca
from feras import no
_PE, _VD, _CR, _VM, _AM, _NA, _BA = ('0f6068', '0b4048'), ('35a072', '217a5c'), ('fbeccb', 'd6bd98'), ('e85238', 'b03426'), ('f6ac34', 'ca7c1e'), ('123a58', '0c2840'), ('b98a4e', '7e5a30')
petro, verde, creme, verm, amar, naval, bambu = (dupla(*c) for c in (_PE, _VD, _CR, _VM, _AM, _NA, _BA)); PE, PEE, VD, VDE, CR, CRE, VM, VME, AM, AME, NA, NAE, BA, BAE, TINTA = map(c1, (*_PE, *_VD, *_CR, *_VM, *_AM, *_NA, *_BA, '10181e')); VC = c1('6cc48a')
R = Regua(.0045, 1085, 493); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Tufanocorte', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1130, 372), p(0, 1050, 362), p(0, 1022, 276), p(32, 1028, 372), p(30, 1032, 424), p(30, 1022, 470), p(24, 1134, 378), p(28, 1160, 426), p(28, 1172, 468))
m.osso('orelha', 'cabeca', p(19, 1012, 250), True); m.osso('chifre', 'cabeca', p(20, 1020, 246), True); m.osso('cauda1', 'quadril', p(0, 1160, 376)); m.osso('cauda2', 'cauda1', p(0, 1215, 384))
D2 = lambda c, s: folha_(c, s)
fo = dict(p=folha_(*_PE), v=folha_(*_VD), c=folha_(*_CR), r=folha_(*_VM), n=folha_(*_NA))
def bic(a, b, a2, b2):                       # folha de duas cores, com lasca clara na beira
    A, B, C, D = map(c1, (a, b, a2, b2))
    def f(t): e = t.c > .5; t.cor(A); t.cor(B, e); q = t.c < .34 - .2 * t.r; t.cor(C, q); t.cor(D, q & (t.r > .6)); return t.img
    return f
fo.update(pv=bic(*_PE, *_VD), np=bic(*_NA, *_PE), rc=bic(*_CR, *_VM))
def pena(o, k, olha, *L, esp=4, dobra=7): petala(m, p, K, o, [tuple(q) for q in suave(np.array(L, float), 2)], fo[k], olha, L[-1][0] > 0, esp, dobra, 1.2)
# ---- corpo: petroleo com losangos verdes e peito creme
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(PE); t.cor(PEE, t.n[..., 1] < -.35); l = a > 10
    for P_ in ([(1080, 340), (1112, 330), (1128, 352), (1098, 372)], [(1118, 372), (1140, 340), (1156, 366), (1138, 392)], [(1062, 372), (1084, 356), (1092, 392), (1070, 398)]): t.cor(VD, l & poli(X, Y, P_))
    c = (Y > np.interp(X, [985, 1060, 1110, 1130], [250, 402, 390, 470])) | ((X < np.interp(Y, [250, 300, 360, 410], [1024, 1020, 1008, 1030])) & (a < np.interp(Y, [255, 290, 340, 372, 410], [30, 21, 26, 20, 6]))); t.cor(CR, c); t.cor(CRE, c & (t.n[..., 1] < -.3)); return t.img
corpo(m, R, [(1166, 382, 1166, 382, 0), (1160, 362, 1158, 404, 19 * K), (1136, 348, 1130, 408, 32 * K), (1100, 340, 1096, 404, 32 * K), (1066, 326, 1062, 410, 36 * K), (1044, 304, 1022, 408, 39 * K), (1036, 284, 996, 370, 32 * K), (1036, 264, 1000, 312, 21 * K), (1030, 250, 1004, 282, 16 * K), (1014, 254, 1008, 272, 9 * K), (1008, 263, 1008, 263, 0)], (2, 3.6), (6.4, 8.2), pele, 1.6)
# ---- cabeca de cervo: focinho comprido e estreito
OV, KO = [], .30
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VD); t.cor(VC, (X < 1004) & (Y < 247 - .30 * (X - 985)) & (a < 9)); t.cor(PE, (X > 1012) & (Y < 262)); c = poli(X, Y, [(960, 268), (978, 263.5), (990, 260), (1003, 262), (1014, 258), (1030, 256), (1022, 263), (1032, 270), (1024, 285), (960, 290)]); t.cor(CR, c); t.cor(CRE, c & ((t.n[..., 1] < -.55) | (Y > 277)))
    t.cor(NA, (a > 5) & poli(X, Y, [(992, 262), (997, 256), (1004, 251), (1016, 250), (1008, 259), (1000, 264), (994, 268)])); t.cor(NA, (X < 975.5 - .5 * (Y - 262)) & (a < 7.5)); t.cor(CR, (X < 990) & (Y > 273)); t.cor(CRE, (X < 990) & (Y > 277))
    t.cor(TINTA, (X > 971) & (X < 995) & (abs(Y - np.interp(X, [971, 978, 986, 995], [272.5, 275, 274.5, 270.5])) < .75)); olho_solto(t, OV, KO, 'f06a28', '10181e'); return t.img
cabeca(m, R, [(1034, 258, 1034, 258, 0), (1030, 246, 1030, 272, 13 * K), (1020, 239, 1020, 278, 18 * K), (1008, 239, 1008, 279, 19.5 * K), (998, 244, 998, 280, 17 * K), (989, 251, 989, 281, 13 * K), (981, 257, 981, 281, 10.5 * K), (975, 262, 976, 280, 9 * K), (971.5, 266, 972, 277, 6.5 * K), (970, 271, 970, 271, 0)], cara, 2.6)
# penas da testa e da cara
pena('cabeca', 'v', (0, .7, 1), (0, 992, 250, 4), (0, 1003, 236, 7.5), (0, 1016, 222, 5), (0, 1026, 210, .5)); pena('cabeca', 'pv', (.3, .8, .6), (8, 996, 247, 4), (12, 1008, 236, 6.5), (16, 1020, 226, 4.5), (18, 1030, 218, .5)); pena('cabeca', 'p', (.3, .9, .3), (5, 1010, 240, 5), (7, 1024, 231, 7), (8, 1040, 226, .5))
pena('cabeca', 'v', (.8, .5, .2), (15, 1004, 251, 4), (22, 1016, 244, 6), (31, 1028, 236, 4), (38, 1036, 228, .5)); pena('cabeca', 'c', (1, .3, .2), (15, 1006, 264, 5), (22, 1020, 262, 6), (29, 1034, 259, .5)); pena('cabeca', 'c', (1, .1, .2), (14, 1008, 271, 5), (20, 1020, 271, 5), (24, 1033, 272, .5))
ore = lambda t: (t.cor(CR), t.cor(VM, (t.r > .25) & (abs(t.c - .5) < .26)), t.cor(PE, (t.c < .10) | (t.c > .90)), t.cor(PE, t.c > .995), t.img)[-1]
lamina(m, 'orelha', [(*p(a, X, Y), w * K) for a, X, Y, w in ((17, 1012, 252, 4), (25, 1018, 250, 7), (34, 1025, 249, 6), (43, 1032, 247, .5))], 3 * K, ore, (.25, .35, 1), -3 * K, True, 2.)
# ---- juba em folhas, em fileiras de cima para baixo
for k, L in (('v', [(12, 1030, 262, 5), (24, 1040, 268, 9), (38, 1056, 270, 6), (47, 1072, 270, .5)]), ('np', [(14, 1032, 274, 6), (28, 1044, 282, 10), (40, 1062, 285, 7), (48, 1081, 283, .5)]), ('v', [(18, 1022, 280, 5), (24, 1024, 294, 8), (26, 1024, 306, 6), (22, 1018, 322, .5)]), ('r', [(22, 1036, 288, 5), (34, 1048, 298, 8), (40, 1058, 312, 6), (44, 1070, 332, .5)]), ('p', [(20, 1038, 292, 7), (38, 1056, 302, 11), (47, 1076, 308, 7), (53, 1096, 308, .5)]), ('np', [(24, 1024, 300, 7), (34, 1026, 318, 10), (36, 1022, 336, 7), (32, 1012, 362, .5)]),
    ('c', [(26, 1050, 312, 7), (43, 1070, 322, 11), (50, 1090, 330, 7), (54, 1114, 336, .5)]), ('pv', [(26, 1044, 306, 7), (42, 1052, 324, 11), (50, 1060, 340, 8), (56, 1070, 360, .5)]), ('p', [(30, 1034, 318, 8), (45, 1036, 340, 11), (50, 1034, 358, 8), (53, 1026, 382, .5)]), ('v', [(30, 1018, 326, 7), (36, 1010, 346, 10), (35, 1004, 364, 7), (28, 998, 386, .5)]), ('np', [(32, 1046, 330, 8), (48, 1052, 352, 11), (54, 1054, 372, 8), (56, 1056, 398, .5)]), ('r', [(26, 1010, 342, 5), (30, 1000, 356, 7), (28, 995, 370, 5), (22, 992, 386, .5)])): pena('tronco', k, (1, .3, .25 if L[3][1] > 1040 else .8), *[(a * f, X, Y, w * 1.08) for (a, X, Y, w), f in zip(L, (1, 1.06, 1.16, 1.28))])
for k, L in (('p', [(0, 1030, 256, 6), (0, 1046, 256, 10), (0, 1060, 262, 7), (0, 1076, 268, .5)]), ('v', [(0, 1036, 272, 8), (0, 1056, 280, 12), (0, 1072, 290, 8), (0, 1090, 300, .5)]), ('np', [(0, 1044, 292, 9), (0, 1068, 304, 14), (0, 1090, 312, 10), (0, 1116, 314, .5)]), ('p', [(0, 1060, 312, 10), (0, 1088, 322, 15), (0, 1112, 328, 10), (0, 1142, 325, .5)]), ('np', [(0, 1080, 328, 10), (0, 1108, 336, 14), (0, 1130, 342, 9), (0, 1156, 346, .5)])): pena('tronco', k, (0, 1, .1), *L, dobra=10)
for k, L in (('c', [(12, 1072, 320, 7), (24, 1098, 330, 10), (28, 1120, 338, 7), (28, 1150, 340, .5)]), ('p', [(16, 1090, 334, 7), (28, 1116, 344, 10), (30, 1136, 352, 7), (26, 1160, 364, .5)])): pena('tronco', k, (.6, 1, 0), *L)
# ---- amarras do peito
XP = lambda Y: np.interp(Y, [300, 318, 340, 362, 385, 408], [1003, 999, 994, 991, 996, 1016]) - 2.5
corda = lambda o, L, par=True, r=1.7: fio(m, o, [p(*q) for q in L], r * K, bambu, par)
for y0, y1 in ((304, 318), (340, 360)): corda('tronco', [(24, XP(y0) + 20, y0), (13, XP((y0 + y1) / 2) + 4, (y0 + y1) / 2 + 1), (0, XP(y1), y1)]); no(m, 'tronco', p(0, XP(y1) - 1, y1), 4.2 * K, bambu, (0, 1, 0))
corda('tronco', [(0, XP(y), y) for y in (360, 372, 385, 397, 406)], False)
# ---- pernas: coxa em losangos, canela com faixas
def per(alto, X0):
    def f(t):
        X, Y = R.X(t.z), R.Y(t.y); o = volta(t, 75); t.cor(PE); t.cor(PEE, volta(t, 210) > .6); t.cor(VD, (o > -.2) & (abs(X - X0) / 24 + abs(Y - alto) / 26 < 1)); t.cor(VDE, (o > -.2) & (abs(X - X0) / 24 + abs(Y - alto) / 26 < 1) & (Y > alto + 6)); t.cor(CR, (o > .1) & (abs(X - X0 - 5) / 6 + abs(Y - alto - 4) / 20 < 1))
        b = Y > 428 + 7 * np.cos(t.u * 4 * np.pi); t.cor(CR, b); t.cor(CRE, b & (volta(t, 200) > .5)); t.cor(NA, b & (volta(t, 0) < -.55)); s = (Y - .7 * (X - X0)); t.cor(VM, b & (abs(s - 446) < 4.5) & (o > -.4)); t.cor(NA, Y > 463); return t.img
    return f
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((22, 1034, 348, 16, 26), (30, 1034, 374, 20, 25), (32, 1035, 398, 19, 22), (31, 1034, 418, 14, 17), (30, 1031, 434, 10.5, 12.5), (30, 1026, 452, 10, 11), (30, 1020, 466, 11, 12), (30, 1018, 474, 11, 12))], (422, 462), per(394, 1032), 1.6, 12)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((16, 1134, 356, 16, 32), (25, 1138, 380, 21, 33), (29, 1146, 402, 19, 27), (29, 1158, 420, 14, 18), (28, 1168, 434, 10.5, 13), (28, 1172, 450, 10, 11), (28, 1168, 464, 11, 12), (28, 1166, 474, 11, 12))], (424, 462), per(392, 1138), 1.6, 12)
def casco_(t): t.cor(CR); t.cor(TINTA, (t.n[..., 2] > .1) & (abs(abs(t.x) / K - np.where(t.z > 0, 30, 28)) < .9)); t.cor(CRE, t.n[..., 2] < -.35); t.cor(NA, t.n[..., 2] < -.75); return t.img
for o, a, X in (('mao', 30, 1016), ('pe', 28, 1164)):
    for s in (-1, 1): m.tubo(o, [(*p(a + s * 5.5, X + dx, Y), u * K, v * K) for dx, Y, u, v in ((3, 465, 5, 8), (1, 470, 7, 12), (-2, 480, 8.4, 15.5), (-4, 489, 9, 18), (-4, 493, 8.6, 17.6))], casco_, 10, (0, 0, 1), True, 1.6)
    corda(o, [(a + 12.5 * np.sin(g), X + 4 - 13 * np.cos(g), 463) for g in np.linspace(0, 2 * np.pi, 9)], True, 1.5)
for o, a, X in (('antebraco', 31, 1034), ('canela', 28, 1170)):
    for k, L in (('r', [(4, 4, 432, 4), (6, 14, 428, 7), (7, 22, 420, 0.5)]), ('np', [(3, 2, 444, 4), (4, 11, 441, 6), (5, 20, 434, .5)]), ('np', [(2, 0, 458, 4), (3, 9, 455, 6), (4, 17, 449, .5)])): pena(o, k, (1, .2, 0), *[(a + q[0], X + q[1], *q[2:]) for q in L], esp=3, dobra=3)
corda('braco', [(48, 1050, 372), (52, 1034, 368), (46, 1014, 374), (34, 1006, 382)]); no(m, 'braco', p(53, 1034, 368), 4 * K, bambu, (0, 0, 1), True); corda('coxa', [(35, 1110, 386), (45, 1126, 372), (45, 1142, 370), (33, 1160, 378)]); no(m, 'coxa', p(46, 1134, 371), 4 * K, bambu, (0, 0, 1), True)
# ---- chifres em roda de pipa: espiral de vela presa em varetas
CX, CY, nw = 71, 204, uni(V(.46, .05, 1))              # centro (a, Y) lido na frente; a roda abre para a frente e um pouco para os lados
ex, ey = uni(np.cross(V(0, 1, 0), nw)), V(0, 0, 0); ey = np.cross(nw, ex); C0 = V(*p(CX + 3, 1062, CY)); W = lambda x, y, z=0.: C0 + (ex * x + ey * y + nw * z) * K      # x para fora, y para cima, em pontos
RO = [(-20, -61), (-39, -54), (-57, -27), (-59, 4), (-51, 31), (-25, 55), (13, 71), (34, 48), (64, 20), (56, -15), (26, -52)]      # nos da roda, a partir da raiz, no sentido da ficha
RO = np.array(RO, float); PO = np.hypot(*RO.T), np.unwrap(np.arctan2(RO[:, 1], RO[:, 0])); 
g0 = PO[1][0]; VOL = 1.75; n_, f_ = 46, np.linspace(0, 1, 46); ang = g0 - 2 * np.pi * VOL * f_       # do lado de fora ate o olho do redemoinho
rf = lambda g: np.interp((g - g0) % (-2 * np.pi), np.r_[PO[1] - g0, -2 * np.pi][::-1], np.r_[PO[0], PO[0][0]][::-1])
r1 = np.array([rf(g) * np.interp(f, [0, .57, .75, .92, 1], [1, .56, .33, .12, .10]) if f > .5714 else rf(g) for f, g in zip(f_, ang)]); lar = np.interp(f_, [0, .12, .45, .60, .8, .93, 1], [16, 27, 31, 25, 15, 8, 0]); r0 = np.maximum(r1 - lar, 2.)
r1 = np.where(f_ > .5714, np.minimum(r1, np.interp(f_, [.5714, .7, .85, 1], [40, 29, 17, 8])), r1); r0 = np.where(f_ > .5714, np.maximum(r1 - lar, 1.5), r0)
zf = np.interp(f_, [0, .5, .62, 1], [0, 1, 5, 11]); PAL = [CR, AM, VM, PE, CR, NA, AM, CR, VM, NA, CR, PE, AM]
def vela(t):
    q = t.c * 17 + 1.1 * t.r; i = np.floor(q).astype(int) % 13
    for j, c in enumerate((CR, AM, NA, CR, VM, PE, AM, CR, VM, NA, CR, AM, PE)): t.cor(c, i == j)
    t.cor(VM, t.c > .95); return t.img
chapa(m, 'chifre_E', [[W(r * np.cos(g), r * np.sin(g), z + 2 * np.sin(np.pi * s)) for r, g, z in zip(r1 * (1 - s) + r0 * s, ang, zf)] for s in (0, .5, 1)], 2.2 * K, vela, tuple(nw), False, 1.3); q = m.pecas[-1]; q['osso'] = 'chifre'; q['par'] = True; q['livre'] = False
arco = [W(x, y, 1) for x, y in RO]; friso(m, 'chifre', arco, 2.1 * K, bambu, True, 5, True)
for i, q_ in enumerate(arco): no(m, 'chifre', tuple(q_), 3.6 * K, bambu, tuple(uni(arco[(i + 1) % len(arco)] - arco[i - 1])), True, 6)
for a, b in ((2, 5), (4, 6), (5, 7), (6, 9), (7, 10), (9, 0)): fio(m, 'chifre', [arco[a] + nw * 2 * K, (arco[a] + arco[b]) / 2 + nw * 3.5 * K, arco[b] + nw * 2 * K], .9 * K, bambu)
fio(m, 'chifre', [p(12, 1018, 246), p(26, 1030, 250), arco[0]], 3 * K, bambu)
# ---- rabiola em redemoinho
def cau(c):
    def f(t): s = (t.v * 1.5 + abs(((t.u + .25) % 1) * 2 - 1) * .95) % 1; t.cor(CR); [t.cor(k, (s > a) & (s <= a + .25)) for a, k in ((.25, c[0]), (.5, c[1]), (.75, c[2]))]; return t.img
    return f
ch = lambda o, c, ac, *q: mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], c, ac, None, 8, 1.3, 3)
ch('cauda1', cau((AM, VM, CR)), .8, (0, 1158, 378, 6), (0, 1185, 390, 11), (0, 1215, 398, 14), (0, 1245, 392, 11), (0, 1270, 374, 0)); ch('cauda2', cau((PE, CR, VM)), .8, (0, 1160, 374, 6), (0, 1200, 378, 13), (0, 1240, 372, 17), (0, 1268, 348, 17), (0, 1272, 318, 14), (0, 1256, 294, 9), (0, 1229, 278, 0))
ch('cauda2', cau((PE, VM, VD)), .7, (0, 1206, 374, 9), (0, 1238, 358, 14), (0, 1251, 330, 14), (0, 1238, 303, 12), (0, 1212, 297, 10), (0, 1186, 310, 7), (0, 1169, 334, 0)); ch('cauda2', cau((AM, VM, PE)), .7, (0, 1212, 368, 8), (0, 1234, 346, 11), (0, 1230, 328, 10), (0, 1212, 332, 7), (0, 1193, 359, 0)); no(m, 'cauda1', p(0, 1162, 377), 7 * K, bambu, (0, 0, 1))
# ---- movimento: corte na rajada
def rajada(Z, pn, P):
    arma = {**P((.05, 0, .10, 0), None, (.06, 0, .06, 0)), 'pos': (0, 0, -.18 * pn.L), 'baixa': .16, 'quadril': (-5, 0, 0), 'tronco': (-6, -8, 0), 'cabeca': (-20, -10, -8), 'cauda1': (10, 0, 0)}
    corta = {**P((.08, 0, .45, 0), (0, 0, .10, 0), (0, 0, -.30, 20)), 'pos': (0, 0, .16 * pn.L), 'baixa': .26, 'leva': .10, 'quadril': (8, 0, 0), 'tronco': (12, 8, 0), 'cabeca': (44, 12, 14), 'cauda1': (-12, 0, 0)}
    varre = {**corta, 'tronco': (10, -8, 0), 'cabeca': (30, -20, -18)}
    return cena((0, Z), (.24, arma), (.33, {**arma, 'cabeca': (-26, -14, -10)}), (.45, corta, 'cai'), (.56, varre, 'bate'), (.66, {**varre, 'baixa': .22}), (1, Z))
anima_quadrupede(m, 18, nuca=.5, rabo=6, marcha='passo', queda='barriga', mexe={'orelha': (4, 0, 5), 'chifre': (1, 1, 1)}, cenas=dict(ataque=rajada), tempos=dict(andar=1.1))
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 12.5 * K, R.p(0, 0, 257)[1], .014); OV[1] = uni(OV[1] * V(1, .4, 1))
MED = rv.medidas('tufanocorte', OV[0], OV[1], KO, iris=[[255, 150, 70], [236, 92, 34], [150, 44, 16]], longe=4.4); MED['olho'] = plano(OV, 20)
CARAS = rv.caras(dict(abre=.92, bravo=1.6, pupila=.6, boca=0, sorriso=0), bravo=dict(abre=1.05, bravo=2.1))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
