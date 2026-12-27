"""327 Makareu, adulto: monstro marinho encouracado que paira, corpo gordo de foca em arco, focinho de crocodilo com tromba facetada enrolada para cima, chifres de carneiro em caracol, elmo e ombreiras de beira dourada, cristal-pipa violeta no peito, duas patas palmadas de garras, varas claras com nos pelo corpo e leque de nadadeiras na cauda com corda e losango. A arte mostra as presas: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=844)."""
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
_VD, _AZ, _VM, _OU, _CR, _VI = ('72c9a6', '3f8f7a'), ('2f2f6c', '1c1f48'), ('ee5a56', 'ae373c'), ('e6a878', 'a86a48'), ('f8e5ca', 'c4a486'), ('ac8ce6', '7c5cc0')
verd, azul, verm, ouro, creme, viol = (dupla(*c) for c in (_VD, _AZ, _VM, _OU, _CR, _VI)); VD, VDE, AZ, AZE, VM, VME, OU, OUE, CR, CRE, VI, VIE, TINTA, BOCA, GOELA, LING = map(c1, (*_VD, *_AZ, *_VM, *_OU, *_CR, *_VI, '12142a', '9c2c38', '3c1020', 'e8686a'))
R = Regua(.0070, 1115, 438); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Makareu', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
m.osso('corpo', None, p(0, 1110, 340)); m.osso('cabeca', 'corpo', p(0, 1074, 232)); m.osso('asa', 'corpo', p(48, 1076, 290), True); m.osso('mao', 'asa', p(70, 1046, 366), True); m.osso('cauda1', 'corpo', p(0, 1184, 350)); m.osso('cauda2', 'cauda1', p(0, 1232, 282)); m.osso('vara', 'cauda2', p(0, 1242, 238)); m.osso('tromba', 'cabeca', p(0, 976, 188))
# ---- corpo numa pele so; t.v corre do pescoco (0) a cauda (1)
CO = SV([(1084, 196, 1046, 226, 26), (1100, 204, 1036, 256, 35), (1114, 220, 1016, 292, 47), (1126, 246, 1010, 336, 57), (1131, 272, 1030, 376, 60), (1138, 298, 1078, 401, 59), (1155, 310, 1128, 411, 55), (1180, 315, 1176, 402, 45), (1202, 306, 1216, 382, 33), (1217, 288, 1240, 344, 22), (1223, 268, 1245, 306, 14), (1228, 254, 1244, 268, 10)])
def anel(q, n=17): return [p(q[4] * np.sin(g) ** .90 if 0 < g < 3.14 else 0, (q[0] + q[2]) / 2 + (q[0] - q[2]) / 2 * np.cos(g), (q[1] + q[3]) / 2 + (q[1] - q[3]) / 2 * np.cos(g)) for g in np.linspace(0, np.pi, n)]
GR = np.array([anel(q) for q in CO]); s = np.r_[0, np.cumsum(np.hypot(*np.diff((CO[:, :2] + CO[:, 2:4]) / 2, axis=0).T))]; a_, b_ = 1 - degrau(s, 8, 50), degrau(s, 128, 190); W = np.stack([a_, 1 - a_ - b_, b_], -1)
def pele_(i, g, fora=0.):      # ponto da pele: i = anel (fracao), g = graus (0 costas, 180 barriga)
    j = min(int(i), len(CO) - 2); f = i - j; q = CO[j] * (1 - f) + CO[j + 1] * f; g = np.radians(g); return (q[4] * np.sin(g) ** .90 + fora * np.sin(g), (q[0] + q[2]) / 2 + (q[0] - q[2]) / 2 * np.cos(g), (q[1] + q[3]) / 2 + (q[1] - q[3]) / 2 * np.cos(g) - fora * np.cos(g))
IH = (12.6, 15.6, 18.2)      # aneis das tres varas de travessa
def couro_(t):
    X, Y, a, i = R.X(t.z), R.Y(t.y), abs(t.x) / K, t.v * (len(CO) - 1); g = t.u * 180; t.cor(VD); t.cor(VDE, (g > 168) & (X > 1040)); seg = np.interp(i, [6, *IH, 22], [0, 1, 2, 3, 4]); f = seg % 1
    q = (i > 7.5) & (g < 104 + 62 * f ** 1.6); t.cor(AZ, q); t.cor(AZE, q & (g > 92 + 62 * f ** 1.6) & (g > 97)); t.cor(VM, (i > 7.5) & (seg < 1) & (g > 96) & (g < 128 - 30 * f) & (X > 1086))
    fr = X < 1072; bo = 362 - 1.18 * a; t.cor(AZ, fr & (Y < bo) & (Y > np.maximum(bo - 40, 272 + .2 * a)) & (a < 46)); t.cor(OU, fr & (abs(Y - bo) < 3.2) & (a < 46) & (Y > 290)); t.cor(AZ, (i < 8.2) & (g < 82)); return t.img
couro(m, ('cabeca', 'corpo', 'cauda1'), list(GR), np.repeat(W[:, None], 17, 1), couro_, 1.9, p(0, 1110, 330))
# ---- varas claras e nos
for k, i in enumerate(IH): M.fio('corpo' if k == 0 else 'cauda1', [pele_(i, g, 2.) for g in np.linspace(1, 150, 10)], np.interp(np.linspace(0, 1, 10), [0, .85, 1], [4.6, 4.2, .6]), creme, True, 6)
LV = np.linspace(9.4, IH[0], 7); M.fio('corpo', [pele_(i, 88, 3) for i in LV], 4.8, creme, True, 7); M.fio('cauda1', [pele_(i, g, 3) for i, g in zip(np.linspace(IH[0], 21.4, 13), np.interp(np.linspace(0, 1, 13), [0, .7, 1], [88, 86, 60]))], np.linspace(4.8, 3.6, 13), creme, True, 7)
for k, i in enumerate(IH): c = pele_(i, 88, 5); e = np.array(M.p(*pele_(i, 100))) - np.array(M.p(*pele_(i, 76))); M.no('corpo' if k == 0 else 'cauda1', c, e, 9.4 - k * .9, verd, True, 3, .6)
M.fio('cauda2', [(11 * np.cos(g), 1230 + 4 * np.sin(g), 258 + 12 * np.sin(g)) for g in np.linspace(0, 2 * np.pi, 17)], 4.4, creme, False, 7, True); M.no('cauda2', (0, 1240, 245), (0, .7, -.7), 12, verd, False, 3, .55)
# ---- pescoco e nuca: placas em ponta
def esc(t): t.cor(AZ); t.cor(OU, t.r > .80); t.cor(AZE, t.r < .16); return t.img
def placa_(o, topo, beira, pinta, esp=4.4, olha=(.8, .3, .3), par=True, n=3, dens=1.5): A, B = SV(topo, 2), SV(beira, 2) if len(beira) != len(topo) else SV(beira, 2); G = [[p(*(A[j] * (1 - r) + B[j] * r + np.array((4, 0, -3)) * np.sin(np.pi * r))) for j in range(len(A))] for r in np.linspace(0, 1, n)]; chapa(m, o, G, esp * K, pinta, olha, par, dens); return G
def espi(t): t.cor(AZ); t.cor(AZE, t.n[..., 1] < -.35); t.cor(OU, (t.v > .74) | (abs(t.n[..., 0]) < .30) & (t.n[..., 1] > .2)); return t.img
for o, L in (('cabeca', [(0, 1084, 172, 16), (0, 1108, 164, 20), (0, 1134, 168, 13), (0, 1156, 184, 0)]), ('cabeca', [(0, 1096, 196, 18), (0, 1120, 196, 23), (0, 1142, 212, 14), (0, 1152, 240, 0)]), ('corpo', [(0, 1108, 226, 22), (0, 1130, 234, 27), (0, 1148, 256, 17), (0, 1154, 288, 0)])): pmecha(m, o, R, L, espi, .95, False, 6, 1.4, 2)
# ---- cabeca: focinho de crocodilo, mandibula aberta
LB = y_(209.5); Kr = rv.Cranio([rv.massa((0, y_(193), z_(1056)), (45 * K, 24 * K, 34 * K, 40 * K, 36 * K)), rv.massa((0, y_(200), z_(1002)), (27 * K, 14 * K, 28 * K, 35 * K, 66 * K), 2.5)], y_(200), LB, z_(1042), ceu=3.4 * K, solda=6)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VD); t.cor(VDE, (t.n[..., 0] * np.sign(t.x) > .86) & (X < 1010) | (t.n[..., 1] < -.7)); b = np.interp(X, [1012, 1026, 1044, 1064, 1092], [181, 184, 182, 188, 197]); q = (X > 1010) & (Y < b); t.cor(AZ, q)
    t.cor(OU, q & (Y > b - 3.6)); t.cor(OU, q & (X < 1014 + .5 * abs(a - 12)) & (a < 30)); c = np.interp(X, [966, 990, 1010, 1040, 1060, 1092], [204, 207, 205.5, 206, 201, 202]); q = (X > 1012) & (abs(Y - c) < 2.8); t.cor(OU, q); t.cor(AZ, (X > 1066) & (Y > c + 2.8)); t.cor(VI, (X > 1012) & risco(X, Y, [(1050, 193, .3), (1064, 195, 1.3), (1080, 198, .3)]) & (a > 20)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 1022)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1091, 1086, 1076, 1064, 1052, 1043, 1035, 1026, 1016, 1005, 994, 984, 976, 970)], 3.4); m.pecas[-1]['P'][0] = p(0, 1092, 195); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1048, 212))
def queixo(t): Y = R.Y(t.y); t.cor(VD); t.cor(VDE, t.n[..., 1] < -.6); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 11 * K) & (R.X(t.z) < 1034) & (R.X(t.z) > 984)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1043, 1036, 1026, 1015, 1004, 993, 983, 976)], 2.4, fundo=3.4 * K)
# queixada: friso dourado na quina de baixo, bico do queixo e placa que sobe ate a bochecha
QX = [Kr.baixo(z_(X), 3.4 * K) for X in (1041, 1032, 1022, 1011, 1000, 990, 981, 975)]; FR = [V(*r[8]) + uni(V(r[8][0], (r[8][1] - y_(214)) * 1.2, 0)) * 1.2 * K for r in QX]; tip = V(0, FR[-1][1] - 5 * K, FR[-1][2] + 6 * K); FR = [V(45 * K, y_(207), z_(1062)), V(42 * K, y_(217), z_(1052))] + FR + [(FR[-1] + tip) / 2 + V(3 * K, 0, 1 * K), tip]; T_ = uni(np.gradient(np.array(FR), axis=0)); m.tubo('queixo', [(*q, w * K, w * K) for q, w in zip(FR, np.interp(np.arange(len(FR)), [0, 2, len(FR) - 3, len(FR) - 1], [1.2, 3.6, 3.6, 2.2]))], ouro, 7, (0, 1, 0), True, .9, tang=T_)
pmecha(m, 'queixo', R, [(0, 990, 218, 13), (0, 977, 224, 12), (0, 967, 233, 0)], verd, .7, False, 8, 1.2, 2)
for o, a, X, Y0, h, r in (('cabeca', 7, 971.5, 207, 13, 3), ('cabeca', 15, 976, 207.5, 10, 2.8), ('cabeca', 19.5, 985, 207.5, 12, 3), ('cabeca', 21.5, 995, 207.5, 9, 2.8), ('cabeca', 23, 1006, 207.5, 11, 3), ('cabeca', 24.5, 1017, 207.5, 8, 2.8), ('cabeca', 26.5, 1028, 207.5, 8, 2.6), ('queixo', 7, 975, 213, -15, 3.6), ('queixo', 16, 981, 213, -12, 3.2), ('queixo', 20, 992, 213, -10, 3), ('queixo', 22, 1004, 213, -11, 3), ('queixo', 24, 1016, 213, -8, 2.8)): m.tubo(o, [(*p(a, X, Y0), r * K, r * K), (*p(a * 1.02, X, Y0 + h * .55), r * .74 * K, r * .74 * K), (*p(a * 1.02, X - .5, Y0 + h), 0, 0)], creme, 5, par=True, tampa=False, dens=.8)
# tromba facetada e focinho
TB = np.array([(0, 996, 194), (0, 976, 189), (0, 962, 177), (0, 957, 163), (0, 963, 151), (0, 976, 146), (0, 987, 147)], float); TW = (17, 16.5, 15, 13.5, 11.6, 9.6, 8.8); P_ = np.array([p(*q) for q in TB]); Tt = uni(np.gradient(P_, axis=0))
def trom(t): t.cor(VD); c = t.v * 6; e = (c + (t.u * 3 % 1) * .8) % 1; t.cor(VDE, (volta(t, 180) > .5) | (abs(e - .5) < .045)); q = R.X(t.z) > 966 + (R.Y(t.y) - 150) * .4; t.cor(VM, (volta(t, 180) > .80) & (t.v > .2) & (t.v < .9)); return t.img
m.tubo('tromba', [(*q, w * K, w * K) for q, w in zip(P_, TW)], trom, 7, (0, .77, .64), livre=True, dens=1.5, tang=Tt)
NF = uni(V(0, .62, -.78)); CF = V(*p(0, 990, 145)); UF = uni(np.cross(NF, V(1, 0, 0))); UF = UF if UF[1] > 0 else -UF
def foc(t): d = np.stack([t.x, t.y, t.z], -1) - CF; u, v = abs(d[..., 0]) / K, d @ UF / K; t.cor(VM); t.cor(VME, d @ NF < 1.2 * K); return t.img
m.tubo('tromba', [(*(CF + NF * h * K), 11.6 * w * K, 11 * w * K) for h, w in ((-5, .8), (-1.4, 1), (3.6, 1), (4.8, .9), (5, .02))], foc, 8, tuple(UF), livre=True, dens=2.4, tang=[tuple(NF)] * 5)
M.furo('tromba', CF + NF * 4.9 * K, NF, 4.2, 2., 4.8, lambda t: t.cor(TINTA).img, UF)
# sobrancelha dourada, crista do elmo e chifres em caracol
M.fio('cabeca', SV([(7, 1008, 190), (16, 1010, 184), (29, 1018, 183), (41, 1032, 183), (47, 1050, 185), (51, 1068, 189), (55, 1082, 196)], 2), [*np.linspace(2.4, 3.8, 7), *np.linspace(3.8, .6, 6)], ouro, True, 7); elip(m, 'cabeca', p(0, 1022, 172), (8 * K, 9 * K, 7 * K), viol, False, 8)
M.fio('cabeca', SV([(0, 1014, 180), (7, 1015, 172), (9, 1021, 164), (0, 1026, 157)], 2), 2.4, ouro, True, 6)
def cris(t): t.cor(VD); t.cor(VDE, t.c > .55 + .2 * t.r); t.cor(OU, (t.r > .84) | (t.c > .93) | (t.c < .06)); return t.img
for s_ in (1, -1): chapa(m, 'cabeca', [[p(s_ * (w * (1 - r) ** .8) + s_ * .4, X0 * (1 - r) + X1 * r, Y0 * (1 - r) + Y1 * r) for (w, X0, Y0), (X1, Y1) in zip(SV([(8, 1026, 174), (19, 1046, 172), (22, 1066, 172), (18, 1088, 172), (10, 1100, 172)], 2), SV([(1032, 164), (1052, 145), (1076, 136), (1100, 133.5), (1120, 136)], 2))] for r in (0, .33, .66, 1)], 2.4 * K, cris, (s_, .4, .3), False, 1.6)
def chif(t): t.cor(CR); t.cor(CRE, (volta(t, 180) > .35) | (abs((t.v * 11) % 1 - .5) < .05)); return t.img
G_ = np.linspace(-.30, 3.55 * np.pi, 23); rs = np.interp(G_, [G_[0], np.pi, G_[-1]], [24, 20, 1.5]); HC = np.array([p(np.interp(g, [G_[0], 1.2, 5, G_[-1]], [33, 44, 56, 63]), 1094 - r * np.cos(g), 192 - r * np.sin(g)) for g, r in zip(G_, rs)]); ht = uni(np.gradient(HC, axis=0))
m.tubo('cabeca', [(*q, w * K, w * K) for q, w in zip(HC, np.interp(G_, [G_[0], 1.4, 5.5, G_[-1]], [13, 14, 9, 1.6]))], chif, 7, (1, 0, 0), True, 1.3, tang=ht)
# ---- nadadeiras vermelhas do queixo
def orel(t): t.cor(VM); t.cor(VME, (t.f > .86) | (t.r < .15)); return t.img
M.leque('cabeca', [(36, 1062, 206), (36, 1060, 214), (33, 1054, 222), (28, 1046, 230)], [(80, 1082, 212), (92, 1100, 243), (70, 1088, 260), (46, 1064, 266), (34, 1048, 262)], orel, 4., por=4, recorte=.22, olha=(.1, .2, 1))
# ---- ombreiras de duas camadas
def omb(t): t.cor(AZ); t.cor(OU, (t.r > .82) | (t.c < .05)); t.cor(VI, (abs(t.r - .30 - .1 * np.sin(t.c * 6)) < .035) & (t.c > .12) & (t.c < .86)); return t.img
def omv(t): t.cor(VD); t.cor(AZ, t.r > .52); t.cor(OU, (t.r > .84) | (t.c < .05)); return t.img
placa_('corpo', [(34, 1034, 260), (46, 1052, 244), (52, 1078, 234), (50, 1104, 236), (42, 1124, 250)], [(42, 1024, 292), (64, 1040, 280), (94, 1074, 293), (88, 1108, 284), (82, 1150, 292)], omv, 5.)
placa_('asa', [(46, 1034, 282), (60, 1050, 272), (66, 1076, 268), (63, 1100, 274), (54, 1116, 286)], [(44, 1026, 314), (64, 1038, 307), (89, 1070, 322), (80, 1096, 312), (72, 1116, 322)], omb, 5.)
placa_('asa', [(50, 1040, 304), (62, 1050, 298), (68, 1070, 296), (64, 1090, 300), (54, 1100, 306)], [(46, 1034, 326), (64, 1042, 320), (82, 1064, 330), (76, 1088, 326), (60, 1104, 328)], esc, 4.4)
# ---- bracos, braceletes e patas palmadas de garras
def brac(t): t.cor(VD); t.cor(VDE, volta(t, 200) > .5); return t.img
BR = SV([(50, 1076, 288), (57, 1070, 312), (63, 1060, 336), (68, 1050, 358), (71, 1044, 374)], 2); Pb = np.array([p(*q) for q in BR]); Tb = uni(np.gradient(Pb, axis=0)); m.tubo('asa', [(*q, w * K, v * K) for q, w, v in zip(Pb, np.linspace(23, 20, len(Pb)), np.linspace(26, 19, len(Pb)))], brac, 11, (0, .3, 1), True, 1.3, tang=Tb)
def brace(t): t.cor(AZ); t.cor(AZE, volta(t, 200) > .5); t.cor(VI, (abs((t.u * 2) % 1 - .5) < .05)); t.cor(OU, (t.v < .26) | (t.v > .74)); return t.img
for (a, X, Y), w, v in (((61, 1063, 330), 27, 28), ((68, 1050, 357), 28, 27)): c_ = V(*p(a, X, Y)); e_ = Tb[int(np.argmin(np.linalg.norm(Pb - c_, axis=1)))]; m.tubo('asa', [(*(c_ + e_ * h * K), w * q * K, v * q * K) for h, q in ((-10, .84), (-9, .98), (-3, .98), (4, 1.02), (9, 1.12), (10.4, .9))], brace, 14, (0, .3, 1), True, 1.5, tang=[tuple(e_)] * 6)
def web(t): t.cor(VD); t.cor(VM, t.r > .80 + .08 * t.f); t.cor(VDE, (t.f > .9) & (t.r < .8)); return t.img
M.pata('mao', (72, 1043, 368), [(108, 1042, 405), (97, 1008, 418), (70, 984, 425), (42, 1002, 421), (30, 1032, 411)], 7.4, verd, creme, web, 15., .30, 6., 14.)
# ---- cristal-pipa do peito
def crist(t): t.cor(VI); t.cor(VIE, (t.c > .5) ^ (t.h < .60)); t.cor(VD, (abs(t.c - .5) < .035) & (t.h > .06) & (t.h < .96) | (abs(t.h - .60) < .018) & (t.w < .9)); t.cor(VD, (abs(t.c - .5) * 2.0 + abs(t.h - .60) * 2.6 < .24)); return t.img
M.losango('corpo', (0, 1002, 349), (1, 0, 0), (0, .02, -1), 23, 78, .60, crist, 9.)
elip(m, 'corpo', p(0, 1006, 356), (7 * K, 8 * K, 7 * K), ouro, False, 9)
M.fio('corpo', SV([(27, 1010, 296), (30, 1006, 303), (22, 1001, 312), (15, 1000, 324), (9, 1001, 340), (4, 1003, 352)], 2), [*np.linspace(2.4, 4, 5), *np.linspace(4, 2.4, 6)], ouro, True, 7); elip(m, 'corpo', p(29, 1008, 298), (6 * K, 6 * K, 5 * K), ouro, True, 8)
# ---- corda, losango e leque da cauda
M.tranca('vara', SV([(0, 1243, 240), (0, 1249, 226), (0, 1262, 218), (0, 1275, 213), (0, 1284, 205)], 4), 5.6, (verd, verm), 6); M.no('vara', (0, 1284, 204), (0, .6, -.8), 7, creme, False, 2)
def pipa(t): w = np.where(t.h < .4, t.h / .4, (1 - t.h) / .6); t.cor(CR); q = (t.w < 1 - .24 / np.maximum(w, .2)) & (t.h > .14) & (t.h < .84); t.cor(VDE, q); t.cor(VD, q & ((t.c - .5) * 2 * w > .5 - t.h + .12 * np.sign(np.sin(t.h * 22)))); return t.img
M.losango('vara', (0, 1287, 200), (.55, -.62, .30), (0, .60, -.80), 21, 52, .42, pipa, 4.6)
def lequ(t):
    b = .70 + .10 * np.sin(np.pi * (t.q % 1)) ** .7; t.cor(VM); t.cor(AZ, t.r < b); t.cor(AZE, (t.r < .18)); t.cor(VM, (t.f > .90) & (t.r > .22)); k = np.round(t.q - .5); t.cor(VD, (t.r < b) & ((k % 2) == t.par_) & (np.hypot((t.q % 1 - .52) / .40, (t.r - .52) / .17) < 1) & (np.hypot((t.q % 1 - .66) / .34, (t.r - .45) / .15) > 1)); return t.img
def com(k): return lambda t: (setattr(t, 'par_', k), lequ(t))[-1]
M.leque('cauda2', [(4, 1246, 236), (8, 1240, 234), (12, 1234, 238), (12, 1230, 246), (6, 1228, 252)], [(16, 1278, 163), (60, 1206, 150), (92, 1164, 182), (84, 1148, 232), (46, 1174, 274)], com(1), 4.2, por=4, linhas=4, olha=(.75, .1, .6), barriga=[-.10, .02, .16, .20], cava=-9)
M.leque('cauda2', [(5, 1246, 240), (9, 1248, 248), (9, 1246, 258), (6, 1243, 266)], [(20, 1264, 234), (66, 1312, 303), (54, 1282, 370), (16, 1244, 350)], com(0), 4.2, por=4, linhas=4, olha=(.85, .1, .5), barriga=[.10, .18, .12], cava=-7)
# ---- movimento: rema com as patas e mergulha de boca aberta
anima_voa(m, .20, bate=9., ritmo=1, golpe='mergulho', queda='frente', deita={'corpo': (10, -12, 12), 'cabeca': (12, 16, 6), 'cauda1': (4, 0, 0), 'cauda2': (6, 0, 0), **par('asa', -8, 0, 30)}, mexe={'tromba': (2, 0, 1), 'vara': (3, 0, 4), 'mao': (4, 0, 3), 'cauda1': (3, 0, 0), 'cauda2': (3, 4, 0)}, tempos=dict(espera=3.2, andar=1.6, ataque=1.5, dano=1., vitoria=2., queda=2.2))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 20, 12.6 * K, 7.6 * K; OC, NO = rv.pousa(m, cara, 31 * K, y_(194), 5 * K); print('olho', OC, NO); NO = uni(NO * V(.85, .4, 1.05)); OC = OC + NO * 1. * K
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '34c4c0', '72c9a6', '12142a', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('makareu', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(18 * K, 4), fim=round(z_(1038), 4), k=.08, teto=round(LB + 3.4 * K, 4), pintada=0), iris=[[150, 244, 232], [44, 184, 180], [12, 84, 100]], longe=5.6); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 12, .005)
CARAS = rv.caras(dict(abre=1.6, bravo=1.0, pupila=.45, boca=1.1, sorriso=0), feliz=dict(boca=.5, bravo=.2, arco=.8), animado=dict(abre=1.6, boca=1.3, bravo=.5), bravo=dict(boca=1.3, bravo=1.45), assustado=dict(abre=1.9, bravo=0, boca=.6, pupila=.3), piscadinha=dict(boca=.3), triste=dict(boca=.1), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=.15))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
