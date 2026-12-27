"""353 Ossirrex, jovem (linha Rexestrato): esqueleto de tiranossauro cor de osso, cranio enorme de olho ciano e dentes grandes, membrana laranja esticada entre quatro costelas, cordas cor de ferrugem na espinha, coxas grafite de faixas laranja em onda, bracinhos de garra e rabo de vertebras com dois losangos pendurados.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=829)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
from voo import molde, poli
import rosto_vivo as rv
from potro import mecha as pmecha
SV = lambda L, n=2: suave(np.array(L, float), n)
_OS, _GR, _LR, _FE = ('fce3ad', 'd9a765'), ('3a4650', '20272d'), ('fa9a08', 'd87a0c'), ('c4521c', '7c2f10')
osso, graf, laran, ferr = (dupla(*c) for c in (_OS, _GR, _LR, _FE)); OS, OSE, GR, GRE, LR, LRE, TINTA, BOCA, GOELA, LING = map(c1, (*_OS, *_GR, *_LR, '1c1a1e', '3a3238', '1c1a1e', 'c4521c')); dente = dupla('fff4d6', 'e2bd84')
R = Regua(.0064, 1140, 436); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Ossirrex', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
bipede(m, p(0, 1202, 246), p(0, 1192, 230), p(0, 1034, 196), p(45, 1078, 262), p(48, 1080, 291), p(45, 1059, 300), p(50, 1210, 262), p(54, 1182, 324), p(54, 1220, 396))
m.osso('cauda1', 'quadril', p(0, 1222, 218)); m.osso('cauda2', 'cauda1', p(0, 1262, 240)); m.osso('cauda3', 'cauda2', p(0, 1300, 236)); m.osso('pingente', 'cauda3', p(0, 1324, 232))
def mj(o, L, pinta, ach=.8, par=True, n=7, dens=1.2, v=2): pmecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in L], pinta, ach, par, n, dens, v)
def cano_(o, L, cor, n=9, par=True, dens=1., f=(0, 0, 1), tampa=True):
    """Osso liso: L = (a, X, Y, raio de lado, raio de frente)."""
    P = np.array([p(*q[:3]) for q in L]); T = uni(np.gradient(P, axis=0)); m.tubo(o, [(*q, w[3] * K, w[4] * K) for q, w in zip(P, L)], cor, n, f, par, dens, livre=not par, tang=[tuple(t) for t in T], corte=[uni(np.cross(t, V(*f) - t * (V(*f) @ t))) for t in T], tampa=tampa)
def vert(o, X, Y, ang, r, L, n=8):
    """Vertebra em carretel: ang = para onde a espinha desce, em graus."""
    e = np.radians(ang); d = np.array((0, np.cos(e), np.sin(e))); cano_(o, [(*(np.array((0, X, Y)) + d * L * h), r * w, r * w) for h, w in ((-.5, .74), (-.36, 1), (0, .74), (.36, 1), (.5, .74))], osso, n, False, .9, (1, 0, 0))
def espinho(o, X, Y, w, h, tomba, larg=5):
    """Lamina de topo reto em cima da vertebra."""
    P = [(0, X, Y + 3), (0, X + tomba * .5, Y - h * .5), (0, X + tomba, Y - h)]; m.tubo(o, [(*p(*q), larg * s * K, w * k * K) for q, s, k in zip(P, (1.2, .9, .7), (1, .78, .95))], osso, 6, (0, 0, 1), livre=True, dens=1.)
# ---- espinha, pescoco e rabo
M.fio('tronco', SV([(0, 1052, 190), (0, 1072, 196), (0, 1095, 199), (0, 1150, 198), (0, 1192, 201), (0, 1212, 210)], 2), 6.6, graf, False, 7)
cano_('tronco', SV([(0, 1040, 206, 20, 20), (0, 1056, 212, 21, 23), (0, 1074, 226, 25, 28), (0, 1088, 246, 30, 28)], 2), graf, 10, False, 1., (1, 0, 0))
for X, Y, g, r, L in ((1050, 206, 30, 27, 13), (1067, 217, 36, 31, 13)): cano_('tronco', [(0, X - L * .5 * np.cos(np.radians(g)), Y - L * .5 * np.sin(np.radians(g)), r * .93, r), (0, X, Y, r * 1.04, r * 1.1), (0, X + L * .5 * np.cos(np.radians(g)), Y + L * .5 * np.sin(np.radians(g)), r * .96, r * 1.02)], osso, 12, False, 1., (1, 0, 0))
for X, Y, w, h, d in ((1052, 180, 9, 24, 7), (1068, 187, 8, 18, 8)): espinho('tronco', X, Y, w, h, d, 7)
for X, Y, g in ((1087, 198, 6), (1112, 199, 0), (1138, 198, 0), (1164, 198, 2), (1188, 201, 10)): vert('tronco', X, Y, g, 8.6, 20)
for X, Y in ((1092, 191), (1121, 191), (1154, 190), (1187, 193)): espinho('tronco', X, Y, 8, 17, 8)
RB = SV([(1206, 208), (1224, 217), (1243, 229), (1262, 239), (1280, 241), (1296, 237), (1310, 233), (1322, 231)], 3); TR_ = np.gradient(RB, axis=0); n_ = len(RB)
for i, f in enumerate(np.linspace(.03, .97, 10)):
    j = int(round(f * (n_ - 1))); X, Y = RB[j]; o = 'quadril' if i == 0 else 'cauda1' if i < 4 else 'cauda2' if i < 7 else 'cauda3'; r = I(f, [0, .35, .7, 1], [13, 13.5, 10, 6.6]); g = np.degrees(np.arctan2(TR_[j][1], TR_[j][0])); vert(o, X, Y, g, r, 12.6, 9 if i < 7 else 7); i < 4 and espinho(o, X + 1, Y - r + 2, 8 - i, 14 - 2 * i, 8, 5)
for o, a, b in (('cauda1', 0, 13), ('cauda2', 11, 22), ('cauda3', 19, n_)): M.fio(o, [(0, *q) for q in RB[a:b:2]], 5, graf, False, 6)
# ---- caixa: membrana laranja, costelas e cordas
TX, TP, BT, WD = [1068, 1076, 1092, 1120, 1155, 1185, 1206, 1222], [236, 218, 206, 202, 202, 206, 214, 232], [262, 280, 291, 298, 298, 291, 276, 250], [16, 40, 58, 66, 66, 60, 44, 14]
CO = [(1096, 72), (1127, 76), (1157, 74), (1184, 64)]; curva = lambda X0, g: X0 + 25 * np.sin(g) - 4 * g / np.pi
def memb(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; g = np.arctan2(a, 249 - Y); u = X - 25 * np.sin(g) + 4 * g / np.pi; t.cor(LR); f = np.zeros(X.shape, bool); e = np.zeros(X.shape, bool)
    for (x0, _), (x1, _) in zip(CO, CO[1:]): c = (x0 + x1) / 2; q = (u - x0) / (x1 - x0); f |= (q > 0) & (q < 1) & (Y > 293 - 15 * np.sin(np.pi * np.clip(q, 0, 1))); e |= (q > .14) & (q < .86) & (abs(q - .5 - .30 * np.sign(q - .5) * (Y - 200) / 90) < .018 + .035 * (Y - 200) / 90)
    t.cor(LRE, e); t.cor(LRE, t.n[..., 1] < -.62); t.cor(GR, f | (X > 1200)); t.cor(GRE, (X > 1200) & (t.n[..., 1] < -.4)); return t.img
Xs = [1068, 1072, 1080, 1092, 1106, 1122, 1138, 1155, 1172, 1188, 1202, 1214, 1222]; m.tubo('tronco', [(*p(0, X, (I(X, TX, TP) + I(X, TX, BT)) / 2), I(X, TX, WD) * K, (I(X, TX, BT) - I(X, TX, TP)) / 2 * K) for X in Xs], memb, 20, (0, 1, 0), livre=True, dens=1.6)
for i, (X0, w) in enumerate(CO):
    h = 51 - 2 * (i == 3); g = np.linspace(0, 2 * np.pi, 27); P = [(w * np.sin(q), curva(X0, min(q, 2 * np.pi - q)), 249 - h * np.cos(q)) for q in g]; M.fio('tronco', P, [5.4 + 1.3 * np.sin(min(q, 2 * np.pi - q)) for q in g], osso, False, 7, True)
    for a, b in ((-8, 8), (8, -8)): M.fio('tronco', [(12 * np.sin(q), X0 + 4 + a * np.cos(q), 198 - 11.5 * np.cos(q)) for q in np.linspace(0, 2 * np.pi, 11)], 2.2, ferr, False, 5, True)
    M.no('tronco', (0, X0 + 4, 198), (0, 0, 1), 10.8, ferr, False, 1)
for L in ([(8, 1082, 206), (38, 1078, 222), (52, 1078, 246), (46, 1079, 272), (22, 1078, 288), (0, 1078, 292)],): M.fio('tronco', SV(L, 2), 5.6, osso, True, 7)      # cintura do ombro
# ---- quadril e coxas de faixa em onda
cano_('quadril', [(0, 1186, 226, 22, 16), (0, 1196, 232, 38, 24), (0, 1212, 238, 40, 26), (0, 1226, 238, 24, 20), (0, 1234, 236, 8, 8)], graf, 12, False, 1., (1, 0, 0))
def coxa(t):
    X, Y = R.X(t.z), R.Y(t.y); v = Y - 262 + .42 * (X - 1212) + 4.6 * np.sin((X - 1206) / 6.4); t.cor(GR); t.cor(GRE, t.n[..., 1] < -.5); f = (abs(v + 12) < 5.4) | (v > 26); t.cor(LR, f); t.cor(LRE, f & (t.n[..., 1] < -.35)); return t.img
elip(m, 'coxa', p(51, 1211, 262), (25 * K, 32 * K, 38 * K), coxa, True, 16, dens=1.8)
cano_('coxa', SV([(52, 1210, 274, 15, 19), (53, 1201, 291, 14, 15), (54, 1191, 306, 15, 15), (54, 1183, 318, 19, 19), (54, 1181, 327, 17, 17), (54, 1181, 332, 9, 9)], 2), osso, 11, True, 1.2); elip(m, 'coxa', p(54, 1170, 322), (13 * K, 12 * K, 8 * K), osso, True, 10)
cano_('canela', SV([(54, 1186, 328, 13, 14), (54, 1198, 337, 11.5, 12), (54, 1212, 346, 12.5, 13), (54, 1221, 353, 16, 16), (54, 1223, 359, 12, 12)], 2), osso, 10, True, 1.2); elip(m, 'canela', p(54, 1184, 329), (12 * K,) * 3, graf, True, 8); elip(m, 'canela', p(54, 1234, 347), (12 * K, 13 * K, 9 * K), osso, True, 9)
cano_('canela', [(54, 1223, 356, 13.6, 13), (54, 1223, 363, 13.6, 13)], graf, 10); cano_('canela', SV([(54, 1223, 361, 15, 14), (54, 1223, 372, 11.6, 11.5), (54, 1222, 386, 13, 12), (54, 1221, 397, 18, 15), (54, 1221, 402, 12, 11)], 2), osso, 11, True, 1.2)
elip(m, 'pe', p(54, 1218, 408), (19 * K, 13 * K, 17 * K), graf, True, 10)
for d, X1, c in ((-1, 1170, 40), (0, 1157, 0), (1, 1170, -40)):
    a = 54 + d * 20; b = np.array((a, 1202 + 5 * abs(d), 411.)); t_ = np.array((54 + d * 40, X1, 435.)); v_ = t_ - b; elip(m, 'pe', p(*b), (13.6 * K, 14 * K, 15 * K), osso, True, 10); mj('pe', [(*(b + v_ * .08 + (0, 0, 1)), 12.6), (*(b + v_ * .42 + (0, 0, -2)), 11.5), (*(b + v_ * .74 + (0, 0, -1)), 7), (*t_, 0)], dente, 1., True, 9, 1.2)
mj('pe', [(52, 1232, 404, 7), (52, 1246, 396, 6), (52, 1255, 384, 5), (52, 1251, 376, 3), (52, 1245, 378, 0)], osso, .9)
# ---- bracinhos: argola do ombro, osso curto, corda no punho e tres garras
c, w = V(*p(45, 1078, 262)), uni(V(.75, 0, .72)); u = uni(np.cross(V(0, 1, 0), w)); g = np.linspace(0, 2 * np.pi, 17); P = np.array([c + (u * np.sin(q) + V(0, 1, 0) * np.cos(q)) * 12 * K for q in g]); T = uni(np.gradient(P, axis=0)); T[0] = T[-1] = uni(P[1] - P[-2]); m.tubo('braco', [(*q, 5 * K, 5 * K) for q in P], osso, 8, tuple(w), True, 1., tang=T, corte=[uni(np.cross(t, w)) for t in T], tampa=False)
elip(m, 'braco', tuple(c - w * 1 * K), (10.4 * K,) * 3, graf, True, 9)
cano_('braco', SV([(51, 1072, 262, 7, 7), (50, 1075, 274, 6.2, 6.2), (49, 1079, 286, 7, 7), (48, 1080, 293, 8.6, 8.6), (48, 1080, 298, 5, 5)], 2), osso, 8, True, 1.2)
cano_('antebraco', SV([(48, 1078, 293, 6, 6), (47, 1069, 297, 5.4, 5.4), (45, 1059, 300, 7, 7)], 2), osso, 8, True, 1.1, (1, 0, 0)); M.no('antebraco', (46, 1061, 299), np.array(p(45, 1056, 301)) - np.array(p(47, 1068, 297)), 7.6, ferr, True, 2)
elip(m, 'mao', p(44, 1052, 304), (9 * K, 7 * K, 8 * K), osso, True, 9)
for a, b in (((50, 1048, 306), (54, 1036, 326)), ((43, 1045, 306), (42, 1031, 324)), ((37, 1050, 307), (32, 1042, 326))): a, b = np.array(a, float), np.array(b, float); elip(m, 'mao', p(*(a + (b - a) * .1)), (4.8 * K,) * 3, graf, True, 7); mj('mao', [(*(a + (b - a) * .2), 5), (*(a + (b - a) * .55 + (0, -2.4, -1)), 4.4), (*b, 0)], dente, 1., True, 7)
# ---- cordas e losangos
M.no('pingente', (0, 1324, 232), (0, 0, 1), 9.6, ferr, False, 3, .62)
def los(t): t.cor(LR); t.cor(LRE, t.c > .5); return t.img
for a, X, Y0, Y1 in ((-9, 1314, 282, 333), (9, 1327, 280, 345)):
    M.fio('pingente', SV([(a * .2, 1324, 236), (a * .7, (1324 + X) / 2 + 2, 258), (a, X, Y0 + 2)], 2), 2.6, ferr, False, 6); M.no('pingente', (a, X, Y0 - 6), (0, 1, 0), 4.6, ferr, False, 2); lamina(m, 'pingente', [(*p(a, X, Y0 + (Y1 - Y0) * f), max(.4, 14 * w) * K) for f, w in ((0, .1), (.25, .62), (.45, 1), (.72, .52), (1, 0))], 4 * K, los, (.75, 0, -.66), 1.6 * K, False, 1.6)
# ---- cranio com queixada
LB = y_(219); EX = y_(206); Kr = rv.Cranio([rv.massa((0, EX, z_(998)), (44 * K, 51 * K, 26 * K, 31 * K, 38 * K), 2.5), rv.massa((0, EX, z_(964)), (28 * K, 25 * K, 35 * K, 53 * K, 54 * K), 2.7)], EX, LB, z_(1018), ceu=5 * K, solda=7); OV = []
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(OS); t.cor(OSE, t.n[..., 1] < -.55)
    t.cor(OSE, risco(X, Y, [(944, 189, .3), (966, 184, 1.3), (984, 170, 1.6), (1000, 166, .3)]) & (a > 15)); t.cor(OSE, (Y < 178) & (X < 1000) & risco(a, Y, [(8, 150, 1.4), (9, 172, .2)])); t.cor(OSE, (Y < 180) & (X < 1000) & risco(a, Y, [(23, 156, 1.4), (17, 176, .2)]))
    if OV: d = np.stack([abs(t.x), t.y, t.z], -1) - OV[0]; u, v = d @ OV[2] / OV[4], d @ OV[3] / OV[5]; q = (abs(d @ OV[1]) < .07) & poli(u, v, [(-1.5, -.8), (-1.35, .35), (-.6, 1.15), (.6, 1.75), (1.55, 2.1), (1.7, .4), (1.2, -1.2), (0, -1.75), (-1., -1.5)]); t.cor(TINTA, q)
    s = X > 985; q = s & poli(X, Y, [(1003, 163), (1014, 165), (1018, 176), (1013, 187), (1001, 184), (999, 172)]) & (a > 20); t.cor(TINTA, q); t.cor(OSE, s & (a > 20) & poli(X, Y, [(1005, 177), (1012, 176), (1014, 186), (1004, 184)])); t.cor(TINTA, (a > 12) & (np.hypot((X - 958 + .5 * (Y - 199)) / 7.6, (Y - 199) / 4.4) < 1))
    t.cor(TINTA, (X < 950) & (np.hypot((a - 14 + .35 * (Y - 201)) / 4.4, (Y - 201) / 8.2) < 1) & (Y < 212)); t.cor(TINTA, (Y > I(X, [962, 975, 988, 1002, 1018], [221, 212, 207, 206, 203])) & (X > 962) & (X < 1022) & (a > 8)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 965)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1035, 1032, 1026, 1018, 1008, 998, 988, 978, 968, 957, 946, 935, 925)], 3.); m.pecas[-1]['P'][0] = p(0, 1036.6, 200); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1019, 212))
def queixo(t): t.cor(OS); t.cor(OSE, t.n[..., 1] < -.5); d = (t.u < .297) & (t.z < Kr.zl - 2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 11 * K) & (R.X(t.z) < 975) & (R.X(t.z) > 930)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1022, 1015, 1004, 992, 980, 968, 956, 945, 934, 924)], 2.2, fundo=6 * K)
def lado_(X): f = Kr.fatia(z_(X)); return f[np.argmin(abs(f[:, 1] - LB) + 9 * (f[:, 0] < .001)), 0] / K
for X, h, r in ((924, 11, 4.2), (934, 17, 5.2), (946, 12, 4.2), (957, 14, 4.4), (968, 9, 3.6)): a = lado_(X) - r * 1.15; m.tubo('cabeca', [(*p(a, X, 218), r * K, r * K), (*p(a, X, 222), r * .9 * K, r * .9 * K), (*p(a - .5, X + 1, 220 + h), 0, 0)], dente, 7, par=True, tampa=False)
m.tubo('cabeca', [(*p(6.4, 919, 218), 4.4 * K, 3.6 * K), (*p(6.4, 919, 222), 4 * K, 3.4 * K), (*p(6, 918, 231), 0, 0)], dente, 7, par=True, tampa=False)
for X, h, r in ((928, 13, 4), (940, 12, 4), (952, 11, 3.6), (963, 9, 3.2)): a = lado_(X) - r * 1.5; m.tubo('queixo', [(*p(a, X, 223), r * K, r * K), (*p(a, X, 218), r * .85 * K, r * .85 * K), (*p(a, X + .6, 221 - h), 0, 0)], dente, 6, par=True, tampa=False)
for q in ([(0, 984, 164, 8), (0, 1002, 153, 8), (0, 1018, 147, 6), (0, 1027, 146, 0)], ): mj('cabeca', q, osso, .7, False, 8)
for L in (((18, 1006, 162, 8, 8), (20, 1018, 150, 7, 6.6), (21, 1031, 139, 5.4, 6)), ((33, 1012, 167, 7.4, 8), (36, 1021, 157, 6.6, 6.6), (38, 1031, 151, 5, 5.4)), ((16, 980, 170, 6, 7), (17, 992, 160, 5.4, 5.4), (18, 1004, 154, 4, 4.4)), ((40, 1016, 194, 8, 9), (47, 1021, 191, 7, 7.6), (53, 1025, 190, 4, 5)), ((34, 1014, 207, 8, 8), (38, 1022, 212, 6.4, 7), (40, 1028, 217, 4, 5))): cano_('cabeca', L, osso, 7, True, 1.2, (0, 1, 0))
# ---- movimento: recolhe a membrana, gira o corpo inteiro e varre com o rabo
def giro(Z, pn):
    b = lambda y, **k: {**{o: v for o, v in Z.items() if o[0] != '@'}, 'quadril': (0, y, 0), 'tronco': (0, 0, 0), 'cabeca': (0, 0, 0), **k}; c_ = lambda v, h=0.: {'cauda1': (h, v, 0), 'cauda2': (0, v, 0), 'cauda3': (0, v, 0)}
    arma = {**Z, 'baixa': .28, 'leva': -.03, 'quadril': (0, 24, 0), 'tronco': (8, 16, 0), 'cabeca': (-8, -18, 0), **c_(14, -6)}; fundo = {**arma, 'baixa': .36, 'quadril': (0, 34, 0), 'tronco': (12, 20, 0)}; dob = {**par('coxa', -20), **par('canela', 34), **par('pe', -14)}
    return cena((0, Z), (.20, arma), (.32, fundo), (.40, b(-60, tronco=(4, -10, 0), cabeca=(0, -14, 0), salto=.10 * pn.H, **dob, **c_(-16))), (.47, b(-170, tronco=(2, -8, 0), salto=.14 * pn.H, **dob, **c_(-20)), 'reto'), (.54, b(-280, salto=.08 * pn.H, **dob, **c_(-20)), 'reto'), (.62, {**Z, 'baixa': .34, 'quadril': (0, -374, 0), 'tronco': (10, -10, 0), 'cabeca': (-6, -8, 0), **c_(-18, 6)}, 'bate'), (.76, {**Z, 'baixa': .20, 'quadril': (0, -362, 0), 'tronco': (5, 0, 0), 'cabeca': (-14, 0, 0), **c_(6)}), (1, Z))
def tomba(Z, pn):
    rec = {**Z, 'leva': -.04, 'baixa': .10, 'tronco': (-14, 6, 4), 'cabeca': (-18, -8, 6)}; tonto = {**Z, **pes((.1, 0, .05, 0), (.1, 0, -.1, 0)), 'baixa': .30, 'quadril': (4, 0, -8), 'tronco': (12, 0, -6), 'cabeca': (16, 0, -10)}
    C = {'quadril': (0, 0, 84), 'tronco': (0, 0, 4), 'cabeca': (6, 0, 12), 'coxa_E': (-20, 0, -26), 'canela_E': (30, 0, 0), 'pe_E': (16, 0, 0), 'coxa_D': (14, 0, 2), 'canela_D': (10, 0, 0), 'pe_D': (20, 0, 0), 'braco_E': (14, 0, -24), 'braco_D': (-14, 0, 0), 'cauda1': (4, 0, 3), 'cauda2': (0, 0, 4), 'cauda3': (0, 0, 2), 'pingente': (0, 0, -40)}
    return cena((0, Z), (.08, rec, 'bate'), (.24, tonto), (.36, {**tonto, 'baixa': .46, 'quadril': (6, 0, 16), 'cabeca': (10, 0, 8)}, 'cai'), (.54, {**C, 'cabeca': (0, 0, -8)}, 'cai'), (.61, {**C, 'quadril': (0, 0, 77), 'salto': .02 * pn.H}, 'bate'), (.70, C, 'cai'), (1, C))
def anda(Z, pn):
    def f(t):
        c, s = np.cos(2 * np.pi * t), np.sin(2 * np.pi * t); q = np.cos(4 * np.pi * (t - .12)); r = pn.rola(pes(pisa(t + .5, .78, .26, .6, 10, 30, 30), pisa(t, .78, .26, .6, 10, 30, 30))); return {**Z, **r, 'baixa': .12 + .04 * q, 'quadril': (0, 5 * c, -4 * s), 'tronco': (1.5 * q, -8 * c, 3 * s), 'cabeca': (-2.5 * q, 4 * c, 1 * s), 'cauda1': (0, 5 * c, 0), 'cauda2': (0, 7 * np.cos(2 * np.pi * (t - .1)), 0), 'cauda3': (0, 8 * np.cos(2 * np.pi * (t - .18)), 0)}
    return f
from anima import pisa
anima_bipede(m, repouso(m), 'garra', 'costas', passo=20, pesado=.5, mexe={'cauda1': (1.5, 3, 0), 'cauda2': (2, 4, 0), 'cauda3': (2, 4, 0), 'pingente': (4, 0, 4)}, troca=dict(dano=lambda f: {'tronco': tuple(.0 + q for q in (-9 * np.sin(np.pi * min(1, f / .34)) + 7 * np.sin(np.pi * np.clip((f - .28) / .6, 0, 1)), 6 * np.sin(np.pi * min(1, f / .4)), 0)), 'cabeca': (-14 * np.sin(np.pi * min(1, f / .34)) + 10 * np.sin(np.pi * np.clip((f - .28) / .6, 0, 1)), -8 * np.sin(np.pi * min(1, f / .5)), 0)}), cenas=dict(ataque=giro, queda=tomba, andar=anda), tempos=dict(espera=2.6, andar=1.15, ataque=1.5))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 30, 9 * K, 5.8 * K; OC, NO = rv.pousa(m, cara, 33 * K, y_(187), 4 * K); print('olho', OC, NO); NO = uni(NO * V(.95, .3, 1)); OC = OC - NO * .9 * K; OV[:] = [OC, NO, *eixos(NO, GIRO), A, B]
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '2cd4e4', _OS[0], '14181c', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('ossirrex', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(18 * K, 4), fim=round(z_(990), 4), k=.10, teto=round(LB + 5 * K, 4), pintada=0), iris=[[150, 248, 250], [44, 212, 228], [14, 118, 142]], longe=5.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14)
CARAS = rv.caras(dict(abre=1.6, bravo=.95, pupila=.5, boca=.5, sorriso=0), feliz=dict(boca=.6, arco=.8), animado=dict(boca=1., bravo=.3), bravo=dict(bravo=1.4, boca=1.), assustado=dict(boca=.8, bravo=0, pupila=.35), dormindo=dict(arco=.3, boca=.1), triste=dict(boca=.3), ferido=dict(boca=.6), desconfiado=dict(olharX=0, boca=.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
