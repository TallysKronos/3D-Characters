"""381 Rexestrato, adulto: o Ossirrex crescido. Tiranossauro de osso com bocarra aberta, membrana laranja esticada em quatro costelas que correm para a frente embaixo, tres barbatanas na espinha com amarras cor de ferrugem, disco laranja de aro de osso pendurado no peito, coxas grafite de faixas em onda, pes enormes e rabo de vertebras com dois losangos.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=815)."""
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
_OS, _GR, _LR, _FE = ('fce3b2', 'dba868'), ('3e4c5a', '232b34'), ('fa920a', 'd06a0a'), ('c8501c', '80300f')
osso, graf, laran, ferr = (dupla(*c) for c in (_OS, _GR, _LR, _FE)); OS, OSE, GR, GRE, LR, LRE, TINTA, BOCA, GOELA, LING = map(c1, (*_OS, *_GR, *_LR, '1c1a1e', '34303a', '1c1a1e', 'c4521c')); dente, unha = dupla('fff8e6', 'e2bd84'), dupla('feeccc', 'd9a96c')
R = Regua(.0078, 1100, 400); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Rexestrato', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
bipede(m, p(0, 1168, 220), p(0, 1150, 196), p(0, 1012, 164), p(48, 1022, 248), p(51, 1036, 264), p(50, 1018, 272), p(56, 1174, 236), p(62, 1166, 312), p(54, 1204, 350))
m.osso('cauda1', 'quadril', p(0, 1192, 205)); m.osso('cauda2', 'cauda1', p(0, 1234, 230)); m.osso('cauda3', 'cauda2', p(0, 1276, 208)); m.osso('pingente', 'cauda3', p(0, 1312, 198)); m.osso('disco', 'tronco', p(0, 1000, 186))
mj = lambda o, L, pinta, h=.8, par=True, n=7, v=2: P.mc(o, L, pinta, h, n, par, v)
def cano_(o, L, cor, n=9, par=True, dens=1., f=(0, 0, 1), tampa=True):
    """Osso liso: L = (a, X, Y, raio de lado, raio de frente)."""
    Q = np.array([p(*q[:3]) for q in L]); T = uni(np.gradient(Q, axis=0)); m.tubo(o, [(*q, w[3] * K, w[4] * K) for q, w in zip(Q, L)], cor, n, f, par, dens, livre=not par, tang=[tuple(t) for t in T], corte=[uni(np.cross(t, V(*f) - t * (V(*f) @ t))) for t in T], tampa=tampa)
def el(o, c, r, cor, par=True, n=9): n = min(n, 8); elip(m, o, p(*c), tuple(q * K for q in r), cor, par, n)
# ---- barril: membrana laranja, costelas que correm para a frente embaixo, quilha de osso
TX, TP, BT, WD = [1026, 1038, 1062, 1100, 1140, 1168, 1188, 1204], [196, 172, 160, 158, 165, 178, 192, 214], [276, 300, 314, 320, 316, 304, 288, 258], [26, 46, 63, 69, 66, 57, 42, 12]
CO = [(1044, 7), (1080, 7.4), (1122, 7.2), (1160, 6.4)]; curva = lambda X0, g: X0 + 34 * np.sin(g) ** 1.2 - 42 * g / np.pi
def memb(t):
    X, Y = R.X(t.z), R.Y(t.y); a = abs(t.x) / K; g = np.arctan2(a, 241 - Y); g = np.clip(g, 0, np.pi); u = X - curva(0, g); t.cor(LR); f = np.zeros(X.shape, bool); e = np.zeros(X.shape, bool)
    for (x0, _), (x1, _) in zip(CO, CO[1:]): q = (u - x0) / (x1 - x0); d = (q > 0) & (q < 1); f |= d & (Y > 306 - 20 * np.sin(np.pi * np.clip(q, 0, 1))); f |= d & (Y < 163 + 8 * np.sin(np.pi * np.clip(q, 0, 1))); e |= (q > .12) & (q < .88) & (abs(q - .5 - .32 * np.sign(q - .5) * (Y - 160) / 140) < .014 + .03 * (Y - 160) / 140)
    t.cor(LRE, e | (t.n[..., 1] < -.66)); t.cor(GR, f | (X > 1186) | (u < 1044) & (Y > 268)); t.cor(GRE, (X > 1186) & (t.n[..., 1] < -.4)); return t.img
Xs = [1026, 1030, 1040, 1054, 1072, 1092, 1112, 1132, 1150, 1168, 1184, 1196, 1204]; m.tubo('tronco', [(*p(0, X, (I(X, TX, TP) + I(X, TX, BT)) / 2), I(X, TX, WD) * K, (I(X, TX, BT) - I(X, TX, TP)) / 2 * K) for X in Xs], memb, 20, (0, 1, 0), livre=True, dens=1.6)
for X0, r in CO:
    L = []
    for g in np.linspace(0, np.pi, 12): X = curva(X0, g); q = np.clip(X, 1034, 1192); c, h = (I(q, TX, TP) + I(q, TX, BT)) / 2, (I(q, TX, BT) - I(q, TX, TP)) / 2; L.append((max(0, (I(q, TX, WD) + 3) * np.sin(g)), X, c - (h + 3) * np.cos(g)))
    M.fio('tronco', L, [r * (.8 + .32 * np.sin(g)) for g in np.linspace(0, np.pi, 12)], osso, True, 6)
cano_('tronco', SV([(0, 1004, 292, 5, 5), (0, 1018, 306, 9, 8), (0, 1040, 319, 12, 9), (0, 1070, 324, 14, 10), (0, 1096, 325, 12, 9), (0, 1130, 324, 14, 9), (0, 1160, 313, 9, 7)], 2), osso, 8, False, 1., (0, 1, 0))
# ---- espinha, barbatanas e amarras em X
cano_('tronco', SV([(0, 1028, 160, 10, 9), (0, 1050, 153, 12, 9), (0, 1076, 150, 11, 8), (0, 1104, 150, 12, 9), (0, 1128, 154, 11, 8), (0, 1150, 160, 12, 9), (0, 1172, 170, 11, 8), (0, 1192, 188, 12, 10), (0, 1204, 200, 10, 9)], 2), osso, 9, False, 1., (0, 1, 0))
def barb(X, Y, w, h, d): P.folha('tronco', [(4, X, Y + 5, w), (4, X + d * .22, Y - h * .45, w * .84), (4, X + d * .62, Y - h * .82, w * .50), (4, X + d * 1.1, Y - h, .5)], (1, 0, 0), osso, 8., 0)
for q in ((1080, 147, 18, 25, 20), (1130, 152, 17, 22, 20), (1170, 166, 14, 17, 18)): barb(*q)
for X, Y in ((1064, 153), (1114, 154), (1154, 165)):
    for s in (-1, 1): M.fio('tronco', [(13.5 * np.sin(q), X + 7 * s * np.sin(q), Y + 2 - 13 * np.cos(q)) for q in np.linspace(0, 2 * np.pi, 9)], 2.8, ferr, False, 5, True)
# ---- pescoco: miolo grafite e gomos de osso
cano_('tronco', SV([(0, 1000, 160, 24, 22), (0, 1016, 172, 29, 30), (0, 1032, 192, 32, 36), (0, 1044, 216, 34, 34)], 2), graf, 12, False, 1., (1, 0, 0)); cano_('tronco', [(0, 1002, 196, 16, 14), (0, 1008, 220, 24, 20), (0, 1016, 250, 28, 20), (0, 1026, 280, 20, 16)], graf, 10, False, 1.)
for X, Y, r, a in ((1016, 140, 11, 8), (1030, 146, 11.4, 8), (1040, 156, 10, 9)): mj('tronco', [(0, X - 5, Y + 5, r), (0, X + 2, Y - 3, r * .9), (0, X + 9, Y - 11, 0)], osso, .9, False, 8)
for i, Y in enumerate((158, 175, 192, 209, 226)): cano_('tronco', SV([(20 + 2 * i, 1000 + 2 * i, Y + 7, 5, 5), (27 + i, 1008 + 2 * i, Y + 4, 8.6, 8.6), (34 + i, 1022 + i, Y - 1, 8.8, 8.8), (37 + i, 1036, Y - 8, 8, 8), (37 + i, 1043, Y - 12, 4, 4)], 1), osso, 8, True, 1., (0, 1, 0))
# ---- disco do peito: aro de osso, pano laranja com risco, clavicula e cordas
DC, DN = V(*p(0, 984, 246)), uni(V(0, .10, 1)); DU, DV = V(1, 0, 0), uni(np.cross(DN, V(1, 0, 0))); g = np.linspace(0, 2 * np.pi, 25); L = np.array([DC + (DU * np.sin(q) + DV * np.cos(q)) * 28.6 * K for q in g]); T = np.gradient(L, axis=0); T[0] = T[-1] = L[1] - L[-2]; T = uni(T); m.tubo('disco', [(*q, 6.6 * K, 6.6 * K) for q in L], osso, 7, tuple(DN), livre=True, dens=1.1, tampa=False, tang=T, corte=[uni(np.cross(t, DN)) for t in T])
def pan(t): x, y = t.x / K, R.Y(t.y) - 246; t.cor(LR); t.cor(LRE, (y < -13 + .03 * x * x)); t.cor(LRE, abs(x * .72 + y * .62) < .5 + .05 * abs(x - 10)); return t.img
couro(m, ['disco', 'tronco'], [[DC + DN * (h * K) + (DU * np.sin(q) + DV * np.cos(q)) * r * K for q in g] for r, h in ((0, 1.6), (12, 1.4), (26, 0), (26, -2.4), (0, -2.4))], [[[1, 0]] * 25] * 5, pan, 1.8, tuple(DC)); m.pecas[-1].update(par=False, livre=True)
cano_('tronco', [(25, 1006, 176, 5, 5), (29, 996, 182, 6.4, 6.4), (31, 988, 187, 5, 5), (33, 979, 192, 7, 7), (33, 974, 195, 4, 4)], osso, 8, True, 1., (0, 1, 0))
P.fio('disco', [(33, 982, 191), (32, 981, 208), (28, 981, 228)], 2.2, ferr, True, 5, False); P.fio('disco', [(27, 1003, 178), (31, 994, 204), (29, 983, 226)], 2.2, ferr, True, 6, False)
for q, r in (((28, 981, 229), 6), ((33, 983, 191), 4.6)): P.bola('disco' if r == 6 else 'tronco', q, r, ferr, True, 8)
# ---- quadril, coxa de faixas, joelho em gancho, canela e pe de tres garras
cano_('quadril', [(0, 1158, 212, 24, 22), (0, 1172, 222, 42, 34), (0, 1190, 226, 40, 34), (0, 1206, 224, 22, 22), (0, 1214, 222, 8, 8)], graf, 12, False, 1., (1, 0, 0))
def coxa(t):
    X, Y = R.X(t.z), R.Y(t.y); v = Y + 16 * np.clip((X - 1184) / 40, -1, 1) * 0 + .010 * (X - 1186) ** 2 + 2.6 * np.sin((X - 1180) / 7); t.cor(GR); t.cor(GRE, t.n[..., 1] < -.5); f = (abs(v - 246) < 4.8) | (abs(v - 263) < 4.8); t.cor(LR, f); t.cor(LRE, f & (t.n[..., 1] < -.35)); return t.img
elip(m, 'coxa', p(58, 1180, 263), (28 * K, 38 * K, 42 * K), coxa, True, 15, dens=1.8)
cano_('coxa', SV([(62, 1212, 282, 11, 11), (68, 1210, 268, 13, 13), (72, 1196, 264, 14, 14), (74, 1180, 274, 14, 14), (74, 1172, 290, 14, 14), (72, 1170, 306, 11, 11)], 2), osso, 9, True, 1.2, (1, 0, 0)); el('coxa', (72, 1156, 306), (15, 22, 13), osso, True, 10); el('coxa', (68, 1160, 290), (14, 12, 12), osso, True, 9)
el('canela', (62, 1176, 312), (13, 14, 14), graf, True, 9); cano_('canela', SV([(66, 1160, 318, 14, 14), (64, 1176, 326, 13, 12), (60, 1194, 332, 13, 12), (56, 1208, 338, 17, 16), (54, 1210, 346, 13, 13)], 2), osso, 10, True, 1.2); el('canela', (56, 1222, 334), (12, 15, 9), osso, True, 9); cano_('canela', [(62, 1188, 300, 8, 8), (60, 1196, 314, 7.4, 7.4), (58, 1206, 328, 9, 9)], osso, 8, True)
cano_('canela', [(54, 1206, 343, 15, 14), (54, 1206, 351, 15, 14)], graf, 10); cano_('pe', SV([(54, 1206, 349, 17, 15), (54, 1206, 360, 14, 13.4), (54, 1202, 372, 17, 16), (54, 1198, 381, 23, 20), (54, 1198, 386, 14, 13)], 2), osso, 11, True, 1.2)
el('pe', (54, 1196, 387), (25, 12, 21), graf, True, 11)
for d, X1 in ((-1, 1152), (0, 1137), (1, 1152)):
    b = np.array((54 + d * 23, 1184 + 7 * abs(d), 383.)); t_ = np.array((54 + d * 42, X1, 399.)); v_ = t_ - b; el('pe', tuple(b), (15.4, 14.4, 16.4), osso, True, 8); mj('pe', [(*(b + v_ * .06 + (0, 0, 1)), 14.6), (*(b + v_ * .36 + (0, 0, -3.4)), 13.6), (*(b + v_ * .70 + (0, 0, -2.4)), 8.6), (*t_, 0)], unha, 1., True, 7)
mj('pe', [(50, 1212, 384, 9), (50, 1226, 380, 8), (50, 1236, 370, 6), (50, 1234, 360, 3.6), (50, 1227, 361, 0)], osso, .9)
# ---- bracinhos
c, w = V(*p(48, 1022, 248)), uni(V(.75, 0, .72)); u = uni(np.cross(V(0, 1, 0), w)); g = np.linspace(0, 2 * np.pi, 12); L = np.array([c + (u * np.sin(q) + V(0, 1, 0) * np.cos(q)) * 9.4 * K for q in g]); T = uni(np.gradient(L, axis=0)); T[0] = T[-1] = uni(L[1] - L[-2]); m.tubo('braco', [(*q, 4.4 * K, 4.4 * K) for q in L], osso, 7, tuple(w), True, 1., tang=T, corte=[uni(np.cross(t, w)) for t in T], tampa=False); P.bola('braco', (47, 1023, 248), 9, graf, True, 9); cano_('braco', [(38, 1034, 236, 8, 8), (44, 1026, 246, 9, 9)], graf, 8)
cano_('braco', SV([(54, 1018, 249, 6, 6), (54, 1026, 256, 6, 6), (52, 1035, 263, 7.6, 7.6), (52, 1036, 269, 4.4, 4.4)], 2), osso, 8, True, 1.2); cano_('antebraco', SV([(52, 1036, 262, 6, 6), (51, 1028, 268, 5.4, 5.4), (50, 1019, 271, 7, 7)], 2), osso, 8, True, 1.1, (1, 0, 0)); M.no('antebraco', (50, 1021, 270), np.array(p(50, 1016, 272)) - np.array(p(51, 1026, 268)), 7.6, ferr, True, 2)
el('mao', (49, 1011, 275), (9, 7, 8), osso, True, 9)
for a, b in (((56, 1007, 277), (60, 998, 294)), ((49, 1004, 277), (49, 992, 293)), ((42, 1008, 278), (37, 1001, 294))): a, b = np.array(a, float), np.array(b, float); P.bola('mao', tuple(a + (b - a) * .08), 4.8, graf, True, 6); mj('mao', [(*(a + (b - a) * .18), 5), (*(a + (b - a) * .55 + (0, -2.2, -1)), 4.4), (*b, 0)], dente, 1., True, 6, 1)
# ---- rabo de vertebras e losangos
RB = SV([(1188, 202), (1206, 214), (1226, 222), (1246, 222), (1264, 214), (1282, 205), (1298, 199), (1314, 197)], 3); TR_ = np.gradient(RB, axis=0); n_ = len(RB)
for i, f in enumerate(np.linspace(.04, .95, 8)):
    j = int(round(f * (n_ - 1))); X, Y = RB[j]; o = 'quadril' if i == 0 else 'cauda1' if i < 3 else 'cauda2' if i < 6 else 'cauda3'; r = I(f, [0, .25, .5, .75, 1], [22, 19.5, 14, 10, 7.4]); e = np.arctan2(TR_[j][1], TR_[j][0]); LL = 17 if i < 4 else 14; d = np.array((0, np.cos(e), np.sin(e))); cano_(o, [(*(np.array((0, X, Y)) + d * LL * h), r * q, r * q) for h, q in ((-.52, .82), (-.38, 1), (0, .80), (.36, .92), (.5, .72))], osso, 10 if i < 5 else 8, False, .9, (1, 0, 0))
for o, a, b in (('cauda1', 0, 13), ('cauda2', 10, 19), ('cauda3', 16, n_)): M.fio(o, [(0, *q) for q in RB[a:b:2]], [I(x, [1188, 1230, 1262, 1314], [16, 13.5, 9.4, 5.4]) for x, _ in RB[a:b:2]], graf, False, 8)
for h in (-5, 1): M.no('pingente', (0, 1312 + h, 198), (.2, 0, 1), 10.4, ferr, False, 1)
P.bola('pingente', (0, 1312, 204), 7.4, ferr, False, 8)
def los(t): t.cor(c1('fde0a8')); t.cor(LR, t.c > .5); return t.img
for a, X, Y0, Y1 in ((-10, 1296, 238, 297), (10, 1322, 244, 303)):
    P.fio('pingente', [(a * .2, 1312, 204), (a * .7, (1312 + X) / 2 + 1, 222), (a, X, Y0 + 2)], 2.8, ferr, False, 5, False); M.no('pingente', (a, X, Y0 - 5), (0, 1, 0), 5.4, ferr, False, 2); lamina(m, 'pingente', [(*p(a, X, Y0 + (Y1 - Y0) * f), max(.4, 15 * w) * K) for f, w in ((0, .1), (.22, .62), (.40, 1), (.70, .52), (1, 0))], 5 * K, los, (.75, 0, -.66), 2. * K, False, 1.6)
# ---- cranio com queixada funda
LB = y_(157); EX = y_(146); Kr = rv.Cranio([rv.massa((0, EX, z_(986)), (45 * K, 31 * K, 30 * K, 30 * K, 30 * K), 2.5), rv.massa((0, EX, z_(954)), (27 * K, 17 * K, 34 * K, 47 * K, 38 * K), 2.3)], EX, LB, z_(1003), ceu=5 * K, solda=7); OV = []
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(OS); t.cor(OSE, t.n[..., 1] < -.55); t.cor(OSE, risco(X, Y, [(912, 147, .3), (930, 149, 1.2), (944, 141, 1.4), (962, 139, .3)]) & (a > 15))
    if OV: d = np.stack([abs(t.x), t.y, t.z], -1) - OV[0]; u, v = d @ OV[2] / OV[4], d @ OV[3] / OV[5]; t.cor(GR, (abs(d @ OV[1]) < .08) & poli(u, v, [(-1.6, -.9), (-1.5, .3), (-.6, 1.2), (.6, 1.8), (1.55, 2.1), (1.8, .4), (1.2, -1.4), (0, -1.9), (-1., -1.6)]))
    s = a > 20; t.cor(TINTA, s & poli(X, Y, [(991, 131), (999, 128), (1004, 136), (1001, 149), (993, 147), (989, 139)])); t.cor(TINTA, s & poli(X, Y, [(942, 142), (950, 139), (959, 142), (957, 148), (946, 149)])); t.cor(TINTA, (X < 942) & (np.hypot((X - 931 + .7 * (Y - 134)) / 6.4, (Y - 134) / 3.2) < 1) & (a > 6))
    t.cor(TINTA, (Y > I(X, [950, 964, 978, 992, 1006], [158, 151, 149, 151, 149])) & (X > 950) & (X < 1008) & (a > 8)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 948)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1015, 1012, 1006, 999, 991, 982, 973, 963, 953, 943, 933, 923, 914)], 3.); m.pecas[-1]['P'][0] = p(0, 1016.6, 145); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1000, 152))
def queixo(t): t.cor(OS); t.cor(OSE, t.n[..., 1] < -.5); d = (t.u < .297) & (t.z < Kr.zl - 2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 12 * K) & (R.X(t.z) < 966) & (R.X(t.z) > 922)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1007, 1000, 990, 979, 968, 957, 946, 936, 925, 915)], 2.2, fundo=7 * K)
def lado_(X): f = Kr.fatia(z_(X)); return f[np.argmin(abs(f[:, 1] - LB) + 9 * (f[:, 0] < .001)), 0] / K
for X, h, r in ((914, 18, 5), (924, 23, 6), (935, 17, 5), (946, 20, 5.2), (957, 14, 4.4), (967, 10, 3.6)): a = lado_(X) - r * 1.05; m.tubo('cabeca', [(*p(a, X, 155), r * K, r * K), (*p(a, X, 160), r * .92 * K, r * .92 * K), (*p(a - .6, X + 1.4, 158 + h), 0, 0)], dente, 7, par=True, tampa=False)
m.tubo('cabeca', [(*p(6.4, 910, 155), 5 * K, 4 * K), (*p(6.4, 910, 160), 4.6 * K, 3.8 * K), (*p(6, 909, 174), 0, 0)], dente, 7, par=True, tampa=False)
for X, h, r in ((918, 19, 4.6), (930, 18, 4.6), (941, 16, 4.2), (952, 15, 4), (963, 11, 3.4)): a = lado_(X) - r * 1.7; m.tubo('queixo', [(*p(a, X, 162), r * K, r * K), (*p(a, X, 156), r * .86 * K, r * .86 * K), (*p(a, X + .6, 159 - h), 0, 0)], dente, 6, par=True, tampa=False)
for L in (((20, 954, 131, 5, 5), (29, 965, 125, 7, 7), (37, 980, 119, 7.4, 7), (39, 994, 118, 4, 5)), ((14, 984, 120, 9, 9), (18, 996, 115, 9, 9), (20, 1008, 119, 6, 7)), ((34, 1002, 126, 8, 8), (38, 1010, 124, 7, 8), (40, 1016, 128, 4, 5)), ((42, 996, 152, 7, 7), (46, 1006, 148, 8, 8), (46, 1014, 142, 5, 6)), ((10, 960, 127, 5, 6), (13, 972, 121, 6, 6), (15, 984, 119, 4, 4))): cano_('cabeca', L, osso, 7, True, 1.2, (0, 1, 0))
mj('cabeca', [(0, 992, 118, 11), (0, 1006, 118, 11), (0, 1018, 124, 7), (0, 1024, 132, 0)], osso, .7, False, 8); el('queixo', (31, 996, 168), (8, 12, 10), osso, True, 9)
# ---- movimento: passada pesada, estica as membranas para tras e morde
no2 = pes((.0, 0, -.06, 0), (0, 0, .44, 0))
def parado(Z, pn): return lambda f: {**Z, **no2, 'baixa': .06 - .03 * S(f), 'tronco': (1.6 * S(f), 0, 0), 'cabeca': (-2 * S(f, 1, -.12), 4 * S(f, 1, .3), 0)}
def morde(Z, pn):
    c_ = lambda h, v=0.: {'cauda1': (h, v, 0), 'cauda2': (h * .5, v, 0)}; arma = {**Z, 'baixa': .26, 'leva': -.05, 'tronco': (-7, 0, 0), 'cabeca': (16, 0, 0), **c_(10)}; fundo = {**arma, 'baixa': .34, 'leva': -.07, 'tronco': (-9, 0, 0), 'cabeca': (20, 0, 0)}; bote = {**Z, **pes((0, 0, -.10, 20), (0, 0, .55, 0)), 'baixa': .20, 'leva': .10, 'tronco': (13, 0, 0), 'cabeca': (-14, 0, 0), **c_(-12)}
    return cena((0, Z), (.26, arma), (.36, fundo), (.45, bote, 'bate'), (.52, {**bote, 'cabeca': (4, 12, 8)}), (.60, {**bote, 'cabeca': (2, -12, -8)}), (.68, {**bote, 'cabeca': (0, 6, 4)}), (.84, {**Z, 'baixa': .12, 'leva': .03}), (1, Z))
def tomba(Z, pn):
    rec = {**Z, 'leva': -.04, 'baixa': .10, 'tronco': (-10, 6, 4), 'cabeca': (-16, -8, 6)}; tonto = {**Z, **pes((.1, 0, .05, 0), (.1, 0, -.1, 0)), 'baixa': .30, 'quadril': (4, 0, -8), 'tronco': (8, 0, -5), 'cabeca': (14, 0, -10)}
    C = {'quadril': (0, 0, 84), 'tronco': (0, 0, 2), 'cabeca': (6, 0, 10), 'coxa_E': (-20, 0, -26), 'canela_E': (30, 0, 0), 'pe_E': (16, 0, 0), 'coxa_D': (14, 0, 2), 'canela_D': (10, 0, 0), 'pe_D': (20, 0, 0), 'braco_E': (14, 0, -24), 'cauda1': (4, 0, 3), 'cauda2': (0, 0, 4), 'cauda3': (0, 0, 2), 'pingente': (0, 0, -40)}
    return cena((0, Z), (.08, rec, 'bate'), (.24, tonto), (.36, {**tonto, 'baixa': .46, 'quadril': (6, 0, 16), 'cabeca': (10, 0, 8)}, 'cai'), (.54, {**C, 'cabeca': (0, 0, -8)}, 'cai'), (.61, {**C, 'quadril': (0, 0, 78), 'salto': .02 * pn.H}, 'bate'), (.70, C, 'cai'), (1, C))
def anda(Z, pn):
    def f(t):
        c, s = np.cos(2 * np.pi * t), np.sin(2 * np.pi * t); q = np.cos(4 * np.pi * (t - .12)); r = pn.rola(pes(pisa(t + .5, .78, .26, .6, 10, 30, 30), pisa(t, .78, .26, .6, 10, 30, 30))); return {**Z, **r, 'baixa': .12 + .04 * q, 'quadril': (0, 5 * c, -4 * s), 'tronco': (1.5 * q, -8 * c, 3 * s), 'cabeca': (-2.5 * q, 4 * c, 1 * s), 'cauda1': (0, 5 * c, 0), 'cauda2': (0, 7 * np.cos(2 * np.pi * (t - .1)), 0), 'cauda3': (0, 8 * np.cos(2 * np.pi * (t - .18)), 0)}
    return f
from anima import pisa
anima_bipede(m, repouso(m), 'garra', 'costas', passo=20, pesado=.5, mexe={'cauda1': (1.5, 3, 0), 'cauda2': (2, 4, 0), 'cauda3': (2, 4, 0), 'pingente': (4, 0, 4), 'disco': (3, 0, 0)}, troca=dict(dano=lambda f: {'tronco': (-7 * np.sin(np.pi * min(1, f / .34)) + 6 * np.sin(np.pi * np.clip((f - .28) / .6, 0, 1)), 6 * np.sin(np.pi * min(1, f / .4)), 0), 'cabeca': (-12 * np.sin(np.pi * min(1, f / .34)) + 9 * np.sin(np.pi * np.clip((f - .28) / .6, 0, 1)), -8 * np.sin(np.pi * min(1, f / .5)), 0)}), cenas=dict(espera=parado, ataque=morde, queda=tomba, andar=anda), tempos=dict(espera=2.8, andar=1.3, ataque=1.5))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 28, 9.6 * K, 6.4 * K; OC, NO = rv.pousa(m, cara, 32 * K, y_(138), 4 * K); print('olho', OC, NO); NO = uni(NO * V(.85, .3, 1.2)); OC = OC - NO * .9 * K; OV[:] = [OC, NO, *eixos(NO, GIRO), A, B]
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '2cd4e4', _GR[0], '14181c', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('rexestrato', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(18 * K, 4), fim=round(z_(970), 4), k=.25, teto=round(LB + 5 * K, 4), pintada=0), iris=[[150, 248, 250], [44, 212, 228], [14, 118, 142]], longe=5.8); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14)
CARAS = rv.caras(dict(abre=1.6, bravo=1., pupila=.5, boca=.9, sorriso=0), feliz=dict(boca=.6, arco=.8), animado=dict(boca=1., bravo=.3), bravo=dict(bravo=1.4, boca=1.1), assustado=dict(boca=.8, bravo=0, pupila=.35), dormindo=dict(arco=.3, boca=.1), triste=dict(boca=.4), ferido=dict(boca=.6), piscadinha=dict(boca=.7), desconfiado=dict(olharX=0, boca=.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
