"""329 Makaronda, jovem (linha Makareu): monstro marinho esguio que nada no ar, tromba curta enrolada com focinho vermelho, elmo marinho de crista em lamina, chifres creme em S, orelhas-nadadeira vermelhas, ombreiras lilas de beira dourada com onda vermelha, patas palmadas de garras, vareta dourada com nos no flanco, corda trancada longa com losango e fitas e uma cauda enorme em leque. A arte mostra as presas: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=867)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from corpos import *
from vivo import *
from voo import anima_voa, molde, poli
from lobo_vivo import volta
from maka import Molde, risco
import rosto_vivo as rv
from potro import mecha as pmecha
SV = lambda L, n=2: suave(np.array(L, float), n)
_VD, _AZ, _VM, _OU, _CR, _LI = ('7fceaa', '458f7c'), ('303a70', '1d234a'), ('f56a64', 'b0444a'), ('eec088', 'b07e4c'), ('faf0dc', 'c8b090'), ('a8a2de', '7674bc')
verd, azul, verm, ouro, creme, lila = (dupla(*c) for c in (_VD, _AZ, _VM, _OU, _CR, _LI)); VD, VDE, AZ, AZE, VM, VME, OU, OUE, CR, CRE, LI, LIE, TINTA, BOCA, GOELA, LING = map(c1, (*_VD, *_AZ, *_VM, *_OU, *_CR, *_LI, '14162c', '8c2c38', '3c1020', 'ee6e6c'))
R = Regua(.0042, 1120, 478); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Makaronda', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
m.osso('corpo', None, p(0, 1100, 372)); m.osso('cabeca', 'corpo', p(0, 1046, 318)); m.osso('asa', 'corpo', p(30, 1074, 352), True); m.osso('mao', 'asa', p(46, 1062, 386), True); m.osso('cauda1', 'corpo', p(0, 1150, 364)); m.osso('cauda2', 'cauda1', p(0, 1188, 347)); m.osso('vara', 'corpo', p(0, 1150, 330)); m.osso('fita1', 'vara', p(0, 1176, 92)); m.osso('tromba', 'cabeca', p(0, 984, 303))
# ---- corpo numa pele so, do pescoco ao anel da cauda
CO = SV([(1066, 300, 1030, 322, 19), (1070, 315, 1028, 344, 22), (1080, 332, 1031, 366, 28), (1094, 345, 1046, 389, 33), (1110, 349, 1078, 404, 35), (1128, 347, 1108, 409, 34), (1145, 340, 1138, 403, 31), (1160, 333, 1163, 389, 25), (1175, 329, 1183, 375, 20), (1187, 328, 1196, 366, 17)])
def anel(q, n=17): return [p(q[4] * np.sin(g) ** .92 if 0 < g < 3.14 else 0, (q[0] + q[2]) / 2 + (q[0] - q[2]) / 2 * np.cos(g), (q[1] + q[3]) / 2 + (q[1] - q[3]) / 2 * np.cos(g)) for g in np.linspace(0, np.pi, n)]
NC = len(CO) - 1; s = np.r_[0, np.cumsum(np.hypot(*np.diff((CO[:, :2] + CO[:, 2:4]) / 2, axis=0).T))]; a_, b_ = 1 - degrau(s, 6, 36), degrau(s, 92, 140); W = np.stack([a_, 1 - a_ - b_, b_], -1)
def flanco(X, g, fora=0.):      # ponto da pele no aro cujo meio passa em X; g = graus (0 costas, 180 barriga)
    c = (CO[:, 0] + CO[:, 2]) / 2; q = [np.interp(X, c, CO[:, k]) for k in range(5)]; g = np.radians(g); return (q[4] * np.sin(g) ** .92 + fora * np.sin(g), (q[0] + q[2]) / 2 + (q[0] - q[2]) / 2 * np.cos(g), (q[1] + q[3]) / 2 + (q[1] - q[3]) / 2 * np.cos(g) - fora * np.cos(g))
def pele(t):
    X, Y, g, c = R.X(t.z), R.Y(t.y), t.u * 180, t.v; t.cor(VD); t.cor(VDE, (g > 164) & (X > 1040)); q = (g < 102) & (X > 1052); t.cor(AZ, q); t.cor(AZE, q & (g > 94))
    t.cor(VD, q & risco(X, g, [(1096, 66, .5), (1116, 54, 7), (1140, 50, 10), (1166, 58, 8), (1190, 72, 1)])); t.cor(AZ, (X > 1036) & (X <= 1052) & (g < 80)); return t.img
couro(m, ('cabeca', 'corpo', 'cauda1'), [anel(q) for q in CO], np.repeat(W[:, None], 17, 1), pele, 1.9, p(0, 1105, 372))
# ---- vareta dourada do flanco com nos, anel da cauda
VX = np.linspace(1084, 1186, 11); M.fio('corpo', [flanco(X, 104, 2.4) for X in VX[:7]], 3.6, ouro, True, 7); M.fio('cauda1', [flanco(X, 104, 2.4) for X in VX[6:]], 3.6, ouro, True, 7)
for o, X in (('corpo', 1100), ('corpo', 1130), ('cauda1', 1160)): c = flanco(X, 104, 3.4); e = np.array(M.p(*flanco(X + 5, 104))) - np.array(M.p(*flanco(X - 5, 104))); M.no(o, c, e, 6.4, verd, True, 2)
M.fio('cauda1', [(20.5 * np.sin(g), 1190 - 5.5 * np.cos(g), 347 - 23 * np.cos(g)) for g in np.linspace(0, 2 * np.pi, 19)], 4.6, ouro, False, 8, True)
# ---- cabeca: focinho de crocodilo, mandibula funda
LB = y_(313.5); Kr = rv.Cranio([rv.massa((0, y_(301), z_(1026)), (29 * K, 18 * K, 23 * K, 26 * K, 26 * K)), rv.massa((0, y_(306), z_(992)), (15.5 * K, 9.6 * K, 21 * K, 23 * K, 42 * K), 2.4)], y_(306), LB, z_(1019), ceu=2.8 * K, solda=6)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VD); t.cor(VDE, (t.n[..., 1] < -.75) & (Y > 316)); b = np.interp(X, [1002, 1012, 1024, 1036, 1052], [292, 292.5, 291, 294, 300]); q = (X > 1000) & (Y < b); t.cor(AZ, q); t.cor(OU, q & (Y > b - 2.6)); t.cor(OU, q & (X < 1003 + .5 * abs(a - 8)) & (a < 20))
    c = np.interp(X, [1000, 1012, 1026, 1038, 1052], [311, 310.5, 310, 305, 303]); t.cor(OU, (X > 1000 + .2 * a) & (abs(Y - c) < 1.8) & (a > 9)); t.cor(AZ, (X > 1036) & (Y > c + 1.8) & (Y < 322)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 1008)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1051, 1047, 1040, 1032, 1026, 1020, 1014, 1008, 1001, 994, 987, 980, 974, 970)], 3.6); m.pecas[-1]['P'][0] = p(0, 1052, 301); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1024, 315))
def queixo(t): t.cor(VD); t.cor(VDE, t.n[..., 1] < -.6); d = (t.u < .297) & (t.z < Kr.zl - 1.2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 8 * K) & (R.X(t.z) < 1014)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1021, 1015, 1008, 1001, 994, 987, 980, 975)], 2.6, fundo=2.8 * K)
pmecha(m, 'queixo', R, [(0, 984, 320, 8), (0, 975, 324, 7), (0, 969, 329, 0)], verd, .8, False, 7, 1.2, 2)
def beira(X): P = Kr.fatia(z_(X)); return float(np.interp(-LB, -P[100:, 1], P[100:, 0])) / K * .90
for o, X, h, r in (('cabeca', 972.5, 7, 1.9), ('cabeca', 979, 5.4, 1.8), ('cabeca', 986, 7, 1.9), ('cabeca', 994, 5, 1.8), ('cabeca', 1002, 6, 1.8), ('cabeca', 1010, 4.4, 1.7), ('queixo', 975, -8, 2.1), ('queixo', 982, -6, 1.9), ('queixo', 991, -6.4, 1.9), ('queixo', 1001, -5, 1.7)): a = max(4.5, beira(X)); Y0 = 312.4 if h > 0 else 316; m.tubo(o, [(*p(a, X, Y0), r * K, r * K), (*p(a, X, Y0 + h * .55), r * .74 * K, r * .74 * K), (*p(a, X - .4, Y0 + h), 0, 0)], creme, 5, par=True, tampa=False, dens=.8)
# tromba curta e focinho vermelho
TB = SV([(0, 1000, 305), (0, 984, 303), (0, 972, 297), (0, 966, 287), (0, 967, 276), (0, 974, 268)], 2); TW = np.interp(np.linspace(0, 1, len(TB)), [0, .3, .6, 1], [11, 11, 9.6, 8]); P_ = np.array([p(*q) for q in TB])
def trom(t): t.cor(VD); t.cor(VDE, (volta(t, 180) > .5) | (abs((t.v * 5) % 1 - .5) < .05) & (volta(t, 180) > -.2)); return t.img
m.tubo('tromba', [(*q, w * K, w * K) for q, w in zip(P_, TW)], trom, 9, (0, .77, .64), livre=True, dens=1.6, tang=uni(np.gradient(P_, axis=0)))
NF = uni(V(0, .62, .78)); CF = V(*p(0, 974, 266)); UF = uni(np.cross(NF, V(1, 0, 0))); UF = UF if UF[1] > 0 else -UF
def foc(t): d = np.stack([t.x, t.y, t.z], -1) - CF; t.cor(VM); t.cor(VME, d @ NF < 1. * K); return t.img
m.tubo('tromba', [(*(CF + NF * h * K), 10.4 * w * K, 10 * w * K) for h, w in ((-5, .74), (-1.6, .98), (2.6, 1), (4, .9), (4.2, .02))], foc, 10, tuple(UF), livre=True, dens=2.6, tang=[tuple(NF)] * 5)
M.furo('tromba', CF + NF * 4.1 * K, NF, 3.8, 1.8, 4.4, lambda t: t.cor(TINTA).img, UF)
# sobrancelha dourada, crista em lamina e espinhos da nuca
M.fio('cabeca', SV([(4, 1000, 297), (10, 1004, 292), (18, 1011, 289.5), (25, 1021, 290), (30, 1033, 293), (32, 1048, 300)], 2), [*np.linspace(1.4, 2.8, 5), *np.linspace(2.8, .5, 6)], ouro, True, 7)
def cris(t): t.cor(AZ); t.cor(AZE, t.c > .86); t.cor(OU, (t.r > .87) | (t.c < .07)); u, v = (t.c - .46) / .20, (t.r - .45) / .28; t.cor(VD, (np.hypot(u, v) < 1) & (np.hypot((t.c - .54) / .17, (t.r - .36) / .24) > 1)); return t.img
for s_ in (1, -1): chapa(m, 'cabeca', [[p(s_ * (w * (1 - r) ** .8) + s_ * .4, X0 * (1 - r) + X1 * r, Y0 * (1 - r) + Y1 * r) for (w, X0, Y0), (X1, Y1) in zip(SV([(5, 1006, 290), (13, 1018, 285), (16, 1032, 284), (13, 1046, 286), (7, 1056, 290)], 2), SV([(1010, 281), (1018, 260), (1034, 243), (1056, 234), (1084, 235)], 2))] for r in (0, .33, .66, 1)], 2 * K, cris, (s_, .4, .3), False, 1.8)
def espi(t): t.cor(AZ); t.cor(AZE, t.n[..., 1] < -.35); t.cor(OU, (t.v > .78) | (abs(t.n[..., 0]) < .30) & (t.n[..., 1] > .2)); return t.img
pmecha(m, 'cabeca', R, [(0, 1044, 296, 13), (0, 1066, 294, 14), (0, 1084, 296, 9), (0, 1098, 302, 0)], espi, 1., False, 7, 1.4, 2); pmecha(m, 'corpo', R, [(0, 1056, 318, 12), (0, 1074, 318, 12), (0, 1088, 322, 7), (0, 1098, 330, 0)], espi, 1., False, 7, 1.4, 2); pmecha(m, 'cabeca', R, [(17 * K, 1030, 287, 5), (20 * K, 1034, 279, 4.4), (22 * K, 1040, 270, 0)], azul, 1., True, 6, 1.2, 1)
# chifres em S
def chif(t): t.cor(CR); t.cor(CRE, (volta(t, 180) > .45) | (abs((t.v * 7) % 1 - .5) < .04) & (t.v < .75)); return t.img
HC = SV([(18, 1036, 281), (29, 1044, 288), (43, 1060, 292), (56, 1080, 285), (62, 1093, 269), (57, 1094, 253), (45, 1085, 243), (31, 1073, 243)], 2); Ph = np.array([p(*q) for q in HC]); Wh = np.interp(np.linspace(0, 1, len(HC)), [0, .25, .5, .75, 1], [11, 13.5, 11, 6.4, .4])
m.tubo('cabeca', [(*q, w * K, w * K) for q, w in zip(Ph, Wh)], chif, 9, (0, 1, .3), True, 1.4, tang=uni(np.gradient(Ph, axis=0)))
# ---- orelhas-nadadeira
def orel(t): t.cor(VM); t.cor(VME, (t.f > .87) | (t.r < .15)); return t.img
M.leque('cabeca', [(27, 1034, 300), (27, 1034, 307), (25, 1030, 314), (21, 1025, 320)], [(56, 1092, 298), (65, 1076, 326), (50, 1059, 341), (33, 1042, 340)], orel, 3., por=5, recorte=.22, olha=(.1, .2, 1))
# ---- ombreiras lilas em cupula
def omb(t):
    t.cor(LI); t.cor(LIE, (t.r < .16) | (t.c > .84)); t.cor(OU, (t.r > .84) | (t.c < .07) | (t.c > .95) | (t.r < .05)); u, v = (t.c - .42) / .17, (t.r - .48) / .25; t.cor(VM, (np.hypot(u, v) < 1) & (np.hypot((t.c - .47) / .12, (t.r - .54) / .17) > 1) & ~((t.c > .5) & (t.r > .56))); t.cor(VM, risco(t.c, t.r, [(.27, .74, .01), (.36, .72, .04), (.50, .72, .005)])); return t.img
A_, B_ = SV([(18, 1044, 356), (24, 1056, 341), (26, 1076, 332), (24, 1094, 330), (22, 1110, 335)], 2), SV([(40, 1044, 381), (60, 1057, 379), (68, 1078, 372), (66, 1095, 371), (56, 1113, 375)], 2)
chapa(m, 'asa', [[p(*(A_[j] * (1 - r) + B_[j] * r + np.array((9, -1, -6)) * np.sin(np.pi * r))) for j in range(len(A_))] for r in np.linspace(0, 1, 6)], 4 * K, omb, (.8, .4, .3), True, 2.2)
# ---- bracos, punhos e patas de garras
def manga(t): t.cor(AZ); t.cor(VD, abs((t.v * 3) % 1 - .5) < .17); t.cor(AZE, (volta(t, 200) > .5) & ((abs((t.v * 3) % 1 - .5) >= .17))); return t.img
BR = SV([(27, 1074, 348), (36, 1071, 362), (43, 1066, 376), (48, 1060, 392)], 2); Pb = np.array([p(*q) for q in BR]); m.tubo('asa', [(*q, w * K, w * K) for q, w in zip(Pb, np.linspace(17, 14.5, len(Pb)))], manga, 11, (0, .3, 1), True, 1.5, tang=uni(np.gradient(Pb, axis=0)))
e_ = uni(V(*p(50, 1057, 398)) - V(*p(43, 1066, 376))); c_ = V(*p(47, 1061, 388)); m.tubo('asa', [(*(c_ + e_ * h * K), w * K, w * K) for h, w in ((-5, 15), (-3.4, 18.6), (3.4, 20), (5, 16.5))], ouro, 13, (0, .3, 1), True, 1., tang=[tuple(e_)] * 4)
def web(t): t.cor(VD); t.cor(VM, t.r > .74 + .12 * t.f); t.cor(VDE, (t.f > .9) & (t.r < .74)); return t.img
M.pata('mao', (49, 1057, 394), [(89, 1040, 441), (71, 1008, 453), (46, 1002, 457), (24, 1024, 455)], 6.4, verd, creme, web, 13., .08, 7., 12.)
# ---- corda trancada longa, losango e fitas
M.fio('corpo', [(0, 1151 + 7 * np.cos(g), 331 + 7 * np.sin(g)) for g in np.linspace(0, 2 * np.pi, 13)], 2.6, ouro, False, 6, True); M.no('vara', (0, 1149, 322), (0, 1, 0), 7.6, verd, False, 2)
CD = SV([(0, 1149, 320), (0, 1146, 298), (0, 1148, 274), (0, 1147, 250), (0, 1134, 225), (0, 1115, 204), (0, 1103, 180), (0, 1104, 156), (0, 1116, 139), (0, 1136, 128)], 4); M.tranca('vara', CD, 4.8, (verm, verd), 20)
for X, Y, e in ((1148, 270, (0, 1, 0)), (1108, 150, (0, .8, -.6)), (1135, 128, (0, .4, -.9))): M.no('vara', (0, X, Y), e, 7.4, verd, False, 2)
def pipa(t): w = np.where(t.h < .5, t.h / .5, (1 - t.h) / .5); u = (t.c - .5) * 2 * w; t.cor(CR); t.cor(VD, u < .10 + .3 * np.sin((t.h - .5) * 7)); t.cor(CR, (np.hypot((u + .02) / .30, (t.h - .56) / .16) < 1)); t.cor(VD, (np.hypot((u - .06) / .19, (t.h - .54) / .10) < 1)); t.cor(OU, (t.w > 1 - .17 / np.maximum(w, .14)) | (t.h < .10) | (t.h > .90)); return t.img
M.losango('vara', (0, 1138, 126), (.78, -.55, -.10), (.02, .60, -.80), 28, 66, .5, pipa, 4.)
def bicolor(t): t.cor(VM); t.cor(CR, t.c > .62); return t.img
M.fita('fita1', SV([(2, 1186, 92, 3.5), (8, 1202, 92, 7), (18, 1220, 80, 8), (32, 1238, 74, 7), (48, 1254, 80, 5)], 2), (.5, .6, .4), bicolor); M.fita('fita1', SV([(2, 1186, 94, 3), (12, 1202, 101, 5.5), (26, 1220, 110, 6), (42, 1240, 104, 5)], 2), (.5, .6, .4), azul)
# ---- cauda: um leque enorme de cada lado
def rabo(t):
    b = .72 + .10 * np.sin(np.pi * (t.q % 1)) ** .7; t.cor(VM); t.cor(VME, (t.f > .95) & (t.r > b)); q = (t.r < b) & (t.q > .16) & (t.q < 4.5) & ((t.q % 1 > .16) & (t.q % 1 < .86) | (t.r < .34)); t.cor(AZ, q); t.cor(AZE, q & (t.r < .16))
    for c, r, w, h in ((.55, .44, .30, .16), (2.45, .58, .36, .15)): t.cor(VD, q & (np.hypot((t.q - c) / w, (t.r - r) / h) < 1) & (np.hypot((t.q - c - .16) / (w * .86), (t.r - r + .07) / (h * .86)) > 1))
    return t.img
M.leque('cauda2', [(3, 1184, 330), (11, 1193, 336), (13, 1196, 346), (11, 1196, 356), (3, 1193, 365)], [(14, 1165, 292), (26, 1238, 226), (58, 1308, 233), (94, 1323, 333), (66, 1300, 370), (24, 1240, 419)], rabo, 4., por=5, linhas=6, olha=(-.55, .1, .8), barriga=[-.09, -.10, .10, .16, .22], cava=-10)
# ---- movimento: nada no ar em curvas, mergulha com as presas
anima_voa(m, .16, bate=13., ritmo=2, golpe='mergulho', queda='costas', deita={'corpo': (16, -14, 14), 'cabeca': (-8, 14, 6), 'cauda1': (-4, 0, 0), 'cauda2': (-6, 0, 0), **par('asa', 0, 0, 22)}, mexe={'tromba': (3, 0, 2), 'vara': (2.5, 0, 3), 'mao': (5, 0, 4), 'cauda1': (4, 3, 0), 'cauda2': (4, 5, 0)})
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 16, 9.6 * K, 7. * K; OC, NO = rv.pousa(m, cara, 19 * K, y_(301), 4 * K); print('olho', OC, NO); NO = uni(NO * V(.85, .4, 1.05)); OC = OC + NO * .8 * K
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '2cbcb4', '7fceaa', '14162c', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('makaronda', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(12 * K, 4), fim=round(z_(1016), 4), k=.08, teto=round(LB + 2.8 * K, 4), pintada=0), iris=[[150, 244, 226], [42, 184, 176], [12, 86, 98]], longe=5.2); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 12, .004)
CARAS = rv.caras(dict(abre=1.75, bravo=.7, pupila=.55, boca=1.0, sorriso=0), feliz=dict(boca=.6, bravo=0, arco=.9), animado=dict(boca=1.25, bravo=.2), bravo=dict(boca=1.25, bravo=1.35), assustado=dict(bravo=0, boca=.6, pupila=.4), piscadinha=dict(boca=.4), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=.1))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
