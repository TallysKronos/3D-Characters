"""234 Azulao Alisio, adulto: garanhao creme e azul de redemoinho na anca, crina em fitas azuis de avesso verde-agua, topete varrido para um lado, arreio de vareta dourada com bolas azuis, asas de pano com penas em bico, cauda de duas fitas presas numa bola com dois losangos. Relincha de boca aberta na ficha, por isso tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=773)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from vivo import *
from voo import molde, poli
from potro import casco
from canino_vivo import corpo, perna, olho_solto, plano
import rosto_vivo as rv
_AZ, _CR, _OU, _VD, _CA = ('1258ea', '0b389c'), ('fbeddb', 'dcc0a2'), ('f0b440', 'b0762a'), ('73d2c2', '46a294'), ('4c4a84', '2c2a56')
azul, creme, ouro, verd, cas = (dupla(*c) for c in (_AZ, _CR, _OU, _VD, _CA)); AZ, AZE, CR, CRE, OU, OUE, VD, VDE, CA, CAE, TINTA, BOCA, GOELA, LING = map(c1, (*_AZ, *_CR, *_OU, *_VD, *_CA, '14142c', '8c2c40', '4c1026', 'f08c94'))
R = Regua(.0048, 1070, 521); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Azulao Alisio', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1105, 335), p(0, 1045, 330), p(0, 1010, 215), p(24, 1003, 350), p(21, 1006, 424), p(21, 1006, 478), p(33, 1116, 352), p(38, 1143, 412), p(41, 1156, 477))
m.osso('asa', 'tronco', p(30, 1038, 302), True); m.osso('crina1', 'cabeca', p(0, 1018, 160)); m.osso('crina2', 'cabeca', p(0, 1034, 215)); m.osso('crina3', 'tronco', p(0, 1040, 262)); m.osso('cauda1', 'quadril', p(0, 1140, 343)); m.osso('cauda2', 'cauda1', p(0, 1185, 350)); m.osso('cauda3', 'cauda2', p(0, 1231, 373))
def traco(u, v, pts, n=5):      # redemoinho: curva de largura variavel; pts = (u, v, meia largura)
    Q = suave(np.array(pts, float), n); d = np.zeros(np.shape(u), bool)
    for a, b in zip(Q, Q[1:]):
        e = b[:2] - a[:2]; k = np.clip(((u - a[0]) * e[0] + (v - a[1]) * e[1]) / (e @ e + 1e-9), 0, 1); d |= np.hypot(u - a[0] - k * e[0], v - a[1] - k * e[1]) < a[2] + k * (b[2] - a[2])
    return d
# ---- corpo e pescoco numa pele so
ONDA = [(1034, 356), (1050, 338), (1075, 326), (1100, 325), (1117, 334), (1124, 350), (1121, 366), (1110, 372), (1099, 368), (1096, 380), (1104, 398), (1088, 392), (1072, 380), (1040, 377)]
def peito(X, Y, a): A, B, C = 350 - 1.2 * (a - 6), 373 - .88 * (a - 6), 385 - .88 * (a - 6); f = X < 1000; return f & (Y > A) & (Y < B), f & ((Y <= A) | (Y >= B) & (Y < C))      # faixas em V: creme, azul
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AZ); t.cor(AZE, (t.n[..., 1] < -.5) & (Y > 330) & (X < 1120)); n2 = t.n[..., 2]
    q = poli(X, Y, ONDA) & (a > 12); t.cor(CR, q); t.cor(AZ, q & traco(X, Y, [(1088, 392, 3), (1086, 370, 5), (1092, 352, 5), (1104, 346, 4.5), (1112, 353, 3.4), (1108, 361, 2.2), (1103, 359, .6)]))
    t.cor(VD, (Y > np.interp(X, [1010, 1040, 1072], [384, 371, 380])) & (X > 1010) & (X < 1078))
    b = (Y < 306) & (a < np.interp(Y, [205, 235, 275, 306], [30, 16, 9, 0])) & (n2 > -.2) & (X < 1010); t.cor(CR, b); t.cor(CRE, b & (Y < 246))
    t.cor(CR, (X < 1028) & (Y > 385 - .88 * (a - 6)) & (a > 16)); t.cor(CR, peito(X, Y, a)[0]); return t.img
corpo(m, R, [(1139, 350, 1139, 350, 0), (1135, 331, 1138, 378, 24 * K), (1120, 319, 1125, 394, 41 * K), (1098, 315, 1098, 394, 47 * K), (1070, 317, 1068, 382, 46 * K), (1046, 312, 1036, 384, 47 * K), (1042, 292, 1004, 381, 46 * K), (1042, 272, 978, 358, 41 * K), (1041, 252, 967, 326, 32 * K), (1039, 232, 970, 292, 24 * K), (1034, 212, 979, 262, 19.5 * K), (1026, 194, 988, 240, 18 * K), (1016, 182, 994, 222, 17 * K)], (3, 5), (8.6, 11.6), pele, 1.7)
# ---- pernas
def braco_(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, t.n[..., 2] < -.35); t.cor(AZ, peito(X, Y, abs(t.x) / K)[1]); t.cor(AZ, (Y < 372) & (X > 1004 + .5 * (372 - Y) * -1 + 8)); t.cor(AZ, (Y > 440) & (abs(X - 1012 + (Y - 440) * .1) < (Y - 440) * .22) & (t.n[..., 0] > 0)); return t.img
def coxa_(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, t.n[..., 2] < -.35); t.cor(AZ, (Y < 372 + .35 * (X - 1080)) | poli(X, Y, [(1095, 380), (1140, 380), (1136, 420), (1122, 404), (1104, 396)])); t.cor(AZ, (Y > 432) & (abs(X - 1160 + (478 - Y) * .12) < (Y - 432) * .20) & (t.n[..., 0] > 0))
    q = poli(X, Y, ONDA) & (t.n[..., 0] > .1); t.cor(CR, q); t.cor(AZ, q & traco(X, Y, [(1088, 392, 3), (1086, 370, 5), (1092, 352, 5), (1104, 346, 4.5), (1112, 353, 3.4), (1108, 361, 2.2), (1103, 359, .6)])); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((20, 1006, 318, 12, 22), (26, 1002, 344, 19, 26), (25, 1002, 370, 17, 21), (22, 1005, 396, 12.5, 14), (21, 1006, 422, 12, 13.5), (21, 1007, 442, 9, 9.5), (21, 1007, 464, 8, 8.5), (21, 1005, 486, 9, 10), (21, 1001, 498, 11, 13))], (424, 478), braco_, 1.7, 11)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((26, 1112, 328, 14, 24), (33, 1112, 352, 21, 30), (36, 1118, 376, 19, 25), (37, 1133, 398, 13, 16), (38, 1144, 416, 10, 12.5), (40, 1150, 438, 8.5, 9.5), (41, 1155, 462, 8, 8.8), (41, 1156, 486, 9, 10), (42, 1152, 498, 11, 13))], (412, 477), coxa_, 1.7, 11)
def casco_(t): Y = R.Y(t.y); t.cor(CA); t.cor(CAE, (t.n[..., 2] < -.35)); t.cor(CR, Y < 501 + 2.5 * t.n[..., 2]); return t.img
casco(m, R, 'mao', 21 * K, 998, 488, 521, (16.5 * K, 18 * K), casco_, 4 * K); casco(m, R, 'pe', 42 * K, 1150, 488, 521, (16 * K, 18 * K), casco_, 4 * K)
def bola(t): t.cor(AZ); t.cor(AZE, t.n[..., 1] < -.35); return t.img
for o, a, X in (('mao', 21, 1006), ('pe', 41, 1156)): elip(m, o, p(a, X, 480), (13.5 * K, 8.5 * K, 14 * K), bola, True, 11)
# ---- cabeca com mandibula
LAB = y_(233.5); Kr = rv.Cranio([rv.massa((0, y_(200), z_(1002)), (23 * K, 26 * K, 27 * K, 27 * K, 24 * K)), rv.massa((0, y_(218), z_(975)), (17 * K, 17 * K, 17 * K, 25 * K, 30 * K)), rv.massa((0, y_(227.5), z_(958)), (13.5 * K, 11.5 * K, 12 * K, 14.5 * K, 34 * K), 2.4)], y_(227.5), LAB, z_(976), ceu=3 * K, solda=8); OV, KO = [], .30
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.6) | (Y > 220 + .75 * np.maximum(0, 1002 - X)) & (X > 984) & (a > 5)); t.cor(AZ, (a < 7.5 * (1 - (Y - 176) / 27)) & (Y < 203)); t.cor(AZ, (X > 1009 - .25 * (Y - 200)) & (Y > 176)); t.cor(AZ, (Y < 184) & (a > 12))
    t.cor(TINTA, (X < 954) & (((Y - 221.5 - .5 * (a - 7)) / 2.6) ** 2 + ((a - 7.5) / 1.7) ** 2 < 1)); olho_solto(t, OV, KO, '2c9c90', '14142c', 'fffaf4'); t.cor(TINTA, (X < 962) & (abs(Y - 233.5) < .7)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 970)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1023, 1020, 1014, 1005, 996, 987, 979, 971, 964, 957, 951, 947)], 4.5); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 982, 230))
def qx(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.55); d = (t.u < .297) & (t.z < Kr.zl - 1.2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 6 * K) & (R.X(t.z) < 966)); return t.img
Kr.mandibula(m, molde, qx, [z_(X) for X in (975, 969, 963, 957, 951, 948)], 3., fundo=3 * K)
# ---- orelhas
def ore(t): t.cor(CR); f = abs(t.c - .5) < .20 * (1 - t.r); t.cor(CRE, f | (t.c > .995)); return t.img
chapa(m, 'cabeca', [[p(a + s * w * .92, X + s * w * .45 - 6 * (1 - s * s) * (w / 10) * -1, Y) for s in (-1, -.5, 0, .5, 1)] for a, X, Y, w in ((13, 1006, 182, 6), (15, 1006, 170, 9), (17.5, 1006, 157, 10.5), (18.5, 1005, 146, 6.5), (19, 1004, 134, .6))], 5 * K, ore, (.4, 0, 1), True, 2.2)
# ---- crina em fitas de avesso verde-agua
def fita_(m, o, L, verso=True, esp=2.6, giro=(1, 0, 0), dens=1.6):      # L = (a, X, Y, meia largura): folha de quem se ve o direito azul e o avesso verde
    Q = suave(np.array(L, float), 3); P = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); E = uni(np.cross(T, V(*giro)))
    def f(t): t.cor(AZ); t.cor(VD, (t.c > .66) & (t.r > .18)); t.cor(VDE, (t.c > .86) & (t.r > .18)); t.cor(VD if verso else AZE, t.c > .995); return t.img
    chapa(m, o, [[P[i] + E[i] * Q[i, 3] * K * s + V(1, 0, 0) * (1 - s * s) * Q[i, 3] * .35 * K * np.sign(L[-1][0] or 1) for s in (-1, -.33, .33, 1)] for i in range(len(Q))], esp * K, f, (np.sign(L[-1][0] or 1), .3, 0), False, dens)
CR1 = [('crina1', [(6, 1006, 166, 7), (10, 1028, 153, 13), (13, 1050, 154, 15), (12, 1064, 166, 10), (10, 1070, 178, 1)]), ('crina1', [(9, 1016, 180, 9), (16, 1036, 178, 15), (22, 1056, 188, 16), (24, 1078, 190, 12), (20, 1095, 210, 1)]), ('crina2', [(10, 1026, 204, 10), (20, 1046, 208, 16), (27, 1064, 218, 15), (28, 1080, 224, 9), (24, 1090, 240, 1)]), ('crina2', [(12, 1032, 228, 10), (22, 1048, 238, 15), (25, 1064, 244, 13), (22, 1082, 254, 1)]), ('crina3', [(14, 1036, 252, 10), (20, 1048, 262, 13), (20, 1056, 276, 9), (16, 1058, 290, 1)])]
for o, Lq in CR1: fita_(m, o, [(a * 1.55, X, Y, w) for a, X, Y, w in Lq]); fita_(m, o, [(-a * 1.55, X + 3, Y + 2, w) for a, X, Y, w in Lq])
def nuca(t): t.cor(AZ); t.cor(AZE, abs(t.n[..., 0]) > .85); return t.img
m.tubo('crina1', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1000, 172, 0, 0), (1010, 166, 10, 9), (1024, 170, 13, 12), (1036, 188, 13, 11), (1042, 210, 11, 9))], nuca, 9, (1, 0, 0), livre=True); m.tubo('crina2', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1036, 192, 11, 10), (1044, 214, 12, 10), (1048, 240, 11, 9), (1048, 264, 8, 7), (1046, 282, 0, 0))], nuca, 9, (1, 0, 0), livre=True)
for Lq in ([(1022, 156, 0), (1040, 166, 12), (1052, 184, 13), (1056, 204, 0)], [(1038, 184, 0), (1052, 198, 13), (1062, 216, 14), (1064, 238, 0)], [(1042, 218, 0), (1056, 232, 12), (1062, 248, 12), (1060, 270, 0)]):      # mechas empilhadas na nuca
    Q = suave(np.array(Lq, float), 2); m.tubo('crina1' if Lq[0][1] < 170 else 'crina2', [(*p(0, X, Y), max(r, 0) * K, max(r, 0) * .5 * K) for X, Y, r in Q], nuca, 9, (1, 0, 0), livre=True, tampa=False)
# topete varrido para um lado
def top_(t): t.cor(AZ); t.cor(AZE, (t.n[..., 1] < -.3) | (abs(t.u - .5) < .04)); return t.img
for Lq in ([(6, 1001, 165, 6), (0, 992, 166, 13), (-14, 976, 178, 12), (-30, 964, 187, 8), (-44, 954, 180, 0)], [(4, 1002, 161, 6), (-5, 993, 160, 11), (-20, 980, 168, 9), (-34, 970, 172, 0)], [(7, 996, 167, 5), (12, 987, 172, 9), (17, 980, 184, 6), (19, 978, 194, 0)]):
    Q = suave(np.array([(*p(a, X, Y), r * K) for a, X, Y, r in Lq]), 3); m.tubo('cabeca', [(*q[:3], max(q[3], 0), max(q[3], 0) * .62) for q in Q], top_, 9, (0, .8, .6), livre=True, tampa=False, dens=1.5)
# ---- arreio de vareta dourada
fz = lambda o, L, r=3.1, par=True, n=2: friso(m, o, [p(*q) for q in suave(np.array(L, float), n)], r * K, ouro, par, 7)
fz('cabeca', [(17, 1000, 172), (23, 1006, 186), (22, 1016, 204), (20.5, 1023, 220)]); fz('tronco', [(21, 1024, 222), (25, 1032, 243), (31, 1036, 262), (39, 1036, 284), (40, 1034, 300)]); fz('tronco', [(38, 992, 304), (36, 1003, 284), (31, 1016, 264), (27, 1029, 246)])
fz('tronco', [(3, 962.5, 326), (17, 965, 322), (30, 976, 312), (38, 989, 304)]); fz('tronco', [(38, 992, 304), (46, 1010, 302), (48, 1030, 303), (44, 1044, 298)]); fz('tronco', [(39, 992, 306), (47, 998, 322), (50, 1010, 342), (49, 1022, 356), (43, 1026, 372), (30, 1024, 382)])
friso(m, 'tronco', [p(0, X, Y) for X, Y in ((964, 330), (971, 346), (982, 364), (996, 379))], 3.1 * K, ouro, False, 7); fz('quadril', [(0, 1104, 312), (24, 1112, 317), (42, 1120, 330), (47.5, 1127, 350), (46, 1130, 372), (44, 1126, 392)])
elip(m, 'tronco', p(0, 962, 327), (9 * K, 9 * K, 7 * K), bola, False, 11); elip(m, 'tronco', p(39, 991, 304), (8.6 * K, 8.6 * K, 8.6 * K), bola, True, 11)
# ---- asas: pano azul e penas creme com redemoinho, penas verde-agua por baixo
TP = suave(np.array([(34, 1036, 306), (52, 1066, 268), (75, 1102, 224), (99, 1140, 210), (125, 1180, 200), (148, 1224, 194)], float), 2); cT = np.linspace(0, 1, len(TP))
BX = np.array([(0, 40, 1056, 314), (.10, 50, 1076, 306), (.20, 62, 1098, 300), (.30, 78, 1126, 300), (.40, 92, 1156, 313), (.46, 98, 1152, 293), (.56, 112, 1172, 290), (.68, 126, 1202, 276), (.73, 129, 1192, 262), (.82, 142, 1210, 254), (.92, 154, 1226, 242), (.96, 150, 1214, 238), (1, 151, 1222, 218)], float)
cc = np.unique(np.r_[np.linspace(0, 1, 11), BX[:, 0]]); borda_ = lambda c: np.array([np.interp(c, BX[:, 0], BX[:, i]) for i in (1, 2, 3)]); rod = lambda c: np.array([np.interp(c, cT, TP[:, i]) for i in range(3)])
def pt(c, r): q = rod(c) * (1 - r) + borda_(c) * r; return q + np.array((5, 0, -2)) * np.sin(np.pi * r)
def asa(t):
    c, r = np.interp(t.c, np.linspace(0, 1, len(cc)), cc), t.r; t.cor(AZ); t.cor(AZE, (r < .5) & (abs(c - .52) < .006)); q = r > np.interp(c, [0, .2, .45, .75, 1.], [.42, .40, .47, .50, .56]); t.cor(CR, q)
    t.cor(AZ, q & traco(c * 1.6, r, [(.70, .44, .03), (.88, .52, .05), (1.02, .62, .055), (1.0, .74, .05), (.90, .75, .035), (.88, .66, .02)])); t.cor(CRE, q & ((abs(c - .43) < .007) & (r > .7) | (abs(c - .70) < .007) & (r > .72) | (r > .90) & (c < .4))); e = t.c > .995; return t.img
chapa(m, 'asa', [[p(*pt(c, r)) for c in cc] for r in (0, .25, .5, .75, 1)], 2.8 * K, asa, (1, 0, .4), True, 1.8)
def pena(t): t.cor(VD); t.cor(VDE, (t.c > .5)); return t.img
for a0, a1, w in (((52, 1070, 296), (64, 1088, 330), 9), ((62, 1088, 292), (80, 1116, 326), 11), ((76, 1110, 290), (94, 1138, 318), 11)):
    A0, A1 = np.array(p(*a0)), np.array(p(*a1)); d = A1 - A0; s_ = uni(np.cross(d, V(1, 0, .5))); lin = [A0 + d * f + V(-.012, 0, 0) for f in (0, .4, .75, 1)]; chapa(m, 'asa', [[q + s_ * w * K * h * k for k in (-1, 0, 1)] for q, h in zip(lin, (.7, 1, .8, .04))], 2.4 * K, pena, (1, 0, .4), True, 1.4)
friso(m, 'asa', [p(*q) for q in TP], 4.6 * K, ouro, True, 8); elip(m, 'asa', p(*rod(.4)), (10 * K, 10 * K, 10 * K), bola, True, 11)
def junta(c, w=1.0): a, b = np.array(p(*rod(c - .02))), np.array(p(*rod(c + .02))); m.tubo('asa', [(*(a * (1 - f) + b * f), r * K, r * K) for f, r in ((0, 5), (.2, 5.9), (.8, 5.9), (1, 5))], ouro, 8, (0, 0, 1), True, dens=.8)
for c in (.2, .6, .8): junta(c)
# ---- cauda: duas fitas, bola e losangos
elip(m, 'quadril', p(0, 1137, 342), (7 * K, 7 * K, 6 * K), ouro, False, 9); elip(m, 'cauda1', p(0, 1147, 342), (10.5 * K, 10.5 * K, 10 * K), bola, False, 11)
def rabo(L, cor, som, corte=9):
    Q = suave(np.array(L, float), 4); P = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); E = uni(np.cross(T, V(1, .25, 0)))
    f = lambda t: (t.cor(cor), t.cor(som, t.c > .62), t.img)[-1]
    for o, i, j in (('cauda1', 0, corte), ('cauda2', corte, len(Q) - 1)): chapa(m, o, [[P[k] + E[k] * Q[k, 3] * K * s + V(1, 0, 0) * (1 - s * s) * 3 * K for s in (-1, 0, 1)] for k in range(i, j + 1)], 2.8 * K, f, (1, .2, 0), False, 1.7)
rabo([(4, 1150, 340, 5), (6, 1170, 325, 11), (5, 1192, 321, 13), (3, 1214, 334, 13), (0, 1230, 368, 5)], AZ, AZE); rabo([(-4, 1150, 346, 5), (-6, 1172, 356, 10), (-5, 1186, 378, 12), (-3, 1206, 390, 11), (0, 1230, 376, 5)], VD, VDE)
elip(m, 'cauda3', p(0, 1232, 373), (8.5 * K, 8.5 * K, 8.5 * K), bola, False, 11)
def lz(t): t.cor(CR); t.cor(CRE, (t.c > .55)); return t.img
for A0, A1, s_ in (((3, 1238, 370), (10, 1276, 356), 10), ((-3, 1236, 378), (-8, 1262, 416), 10)):
    a, b = np.array(p(*A0)), np.array(p(*A1)); d = b - a; n_ = uni(np.cross(d, V(1, 0, 0))); chapa(m, 'cauda3', [[a + d * f + n_ * s_ * K * h * k for k in (-1, 0, 1)] for f, h in ((0, .12), (.25, .55), (.52, 1), (1, .04))], 3 * K, lz, (1, 0, 0), False, 2.)
# ---- movimento: empina, bate as asas e avanca
bat = lambda z, y=0: par('asa', 0, y, z)
anima_quadrupede(m, 24, bote='garra', nuca=.6, rabo=8, queda='lado', mexe={'asa': (0, 3, 6), 'crina1': (0, 4, 2), 'crina2': (0, 6, 2), 'crina3': (0, 5, 2), 'cauda1': (2, 5, 0), 'cauda2': (3, 8, 0), 'cauda3': (3, 9, 0)}, extra=dict(vitoria=lambda f: bat(24 * np.sin(4 * np.pi * f)), ataque=lambda f: bat(34 * np.sin(np.pi * np.clip(f / .42, 0, 1)) - 26 * np.sin(np.pi * np.clip((f - .40) / .3, 0, 1)))))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 16.5 * K, y_(199), .016); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .4, 1.3))
MED = rv.medidas('azulao_alisio', OV[0], OV[1], KO, dict(y=round(LAB - .001, 4), z=round(float(Kr.ponta()), 4), l=round(14 * K, 4), fim=round(z_(974), 4), k=.08, teto=round(LAB + 4 * K, 4), pintada=0), iris=[[110, 220, 200], [44, 156, 144], [16, 84, 92]], longe=5.0); MED['olho'] = plano(OV, 14)
CARAS = rv.caras(dict(abre=1.35, bravo=.75, pupila=.85, sorriso=.1, boca=0), feliz=dict(boca=.6), animado=dict(boca=1), bravo=dict(boca=1.))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
