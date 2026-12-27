"""417 Velaruta, Terra: dromedario jovem todo enfaixado, faixas creme sobre pano laranja e azul, pescoco em espiral com tracejado de estrada, orelhas compridas caidas, asa-pipa de bambu no lugar da corcova, joelheiras em losango, ombreiras laranja de rebite, potinho no peito e rabo trancado que termina em pipa. A arte so mostra a boca fechada: nao tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=802)."""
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
from canino_vivo import corpo, perna, olho_solto, plano, mecha, sem_espelho
from potro import casco
from voo import poli, molde, anima_voa
from preguica import Peles, SV
import rosto_vivo as rv
from tiras import *
_CR, _LA, _AZ, _BA, _MR = ('fbdeba', 'd0ae90'), ('e5582e', 'ae3e26'), ('302e84', '1e1c58'), ('eca04e', 'b06c30'), ('6a3040', '41182a')
creme, lara, azul, bambu, marr = (dupla(*c) for c in (_CR, _LA, _AZ, _BA, _MR)); CR, CRE, LA, LAE, AZ, AZE, BA, BAE, MR, TINTA = map(c1, (*_CR, *_LA, *_AZ, *_BA, _MR[0], '1c1018'))
R = Regua(.0041, 1090, 512); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Velaruta', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
quadrupede(m, p(0, 1165, 312), p(0, 1080, 308), p(0, 994, 282), p(38, 1062, 318), p(42, 1057, 402), p(43, 1060, 474), p(36, 1180, 318), p(43, 1208, 400), p(44, 1224, 474))
m.osso('orelha', 'cabeca', p(15, 990, 134), True); m.osso('asa', 'tronco', p(12, 1130, 246), True); m.osso('pote', 'tronco', p(0, 962, 302)); m.osso('cauda1', 'quadril', p(0, 1206, 308)); m.osso('cauda2', 'cauda1', p(4, 1280, 290))
def tres_(t, q, b):      # faixa creme sobre pano de duas cores; q = onde e azul, b = onde e faixa
    e = t.n[..., 1] < -.4; t.cor(LA); t.cor(LAE, e); t.cor(AZ, q); t.cor(AZE, q & e); t.cor(CR, b); t.cor(CRE, b & e)
# ---- corpo enfaixado
def pele(t):
    X, Y = R.X(t.z), R.Y(t.y); s = (X + .75 * (Y - 300)) / 44; b = risco(X, Y, [(1076, 250, 12), (1098, 296, 12), (1096, 364, 12)]) | risco(X, Y, [(1098, 332, 11), (1140, 306, 11), (1184, 262, 11)]) | risco(X, Y, [(1150, 262, 7), (1180, 292, 9), (1214, 312, 9)]) | risco(X, Y, [(1050, 262, 9), (1026, 302, 10), (1030, 364, 10)]) | risco(X, Y, [(1104, 360, 7), (1150, 338, 7), (1176, 300, 6)]); tres_(t, s % 1 < .5, b); return t.img
corpo(m, R, [(a, b, c, d, w * K) for a, b, c, d, w in [(1212, 314, 1212, 314, 0), (1207, 292, 1204, 340, 30), (1186, 270, 1180, 350, 47), (1150, 256, 1148, 354, 54), (1110, 251, 1108, 360, 57), (1070, 255, 1066, 363, 58), (1035, 261, 1030, 361, 55), (1008, 268, 1002, 346, 45), (990, 282, 986, 326, 29), (980, 304, 980, 304, 0)]], (2., 3.6), (90, 91), pele, 2.)
# ---- pescoco em espiral: volta inteira, porque a faixa sobe de um lado so
NK = SV([(146, 988, 13, 15), (164, 990, 20, 19), (182, 989, 23, 22), (202, 984, 24, 25), (225, 977, 26, 28), (248, 978, 29, 30), (270, 986, 35, 35), (292, 997, 42, 40), (314, 1008, 42, 38), (332, 1016, 26, 24)], 2); th = np.linspace(-np.pi, np.pi, 21); G = np.array([[p(a * np.sin(g), X - d * np.cos(g), Y) for g in th] for Y, X, a, d in NK]); cx = lambda Y: I(Y, NK[:, 0], NK[:, 1])
wn = degrau(NK[:, 0], 252, 304)
def pes_(t):
    X, Y = R.X(t.z), R.Y(t.y); g = np.arctan2(t.x / K, cx(Y) - X) / (2 * np.pi); f = ((Y + 64 * g - 192) / 64) % 1; b = f < .54; tres_(t, f > .77, b); t.cor(AZ, b & (abs(f - .27) < .035) & ((g * 9) % 1 < .55) & (Y < 290)); return t.img
couro(m, ['cabeca', 'tronco'], G, np.repeat(np.stack([1 - wn, wn], -1)[:, None], len(th), 1), pes_, 2.8, tuple(p(0, 985, 230))); m.pecas[-1].update(par=False, livre=True)
# ---- pernas enfaixadas
def per(X0):
    def f(t): X, Y = R.X(t.z), R.Y(t.y); s = (Y + (X - X0) * .8) / 34; tres_(t, s % 2 < 1, s % 1 < .52); n = t.n[..., 0] * np.sign(t.x) < -.55; b = s % 1 < .52; t.cor(CRE, b & n); return t.img
    return f
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((34, 1064, 296, 22, 34), (42, 1063, 326, 27, 33), (43, 1061, 354, 22, 26), (42, 1059, 382, 16, 18), (42, 1058, 404, 15, 16), (42, 1059, 428, 13, 14), (43, 1060, 454, 13.6, 14.6), (44, 1059, 480, 16, 17))], (402, 472), per(1060), 2., 12)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((32, 1180, 296, 22, 36), (42, 1183, 328, 27, 34), (43, 1189, 354, 21, 26), (43, 1200, 380, 15, 18), (43, 1209, 402, 14, 15.6), (43, 1214, 428, 12.6, 13.6), (44, 1221, 454, 13, 14), (45, 1224, 480, 16, 17))], (400, 472), per(1200), 2., 12)
def argola(o, c, e, L, cor, n=12, dens=1.2):
    c, e = V(*p(*c)), uni(V(*e)); m.tubo(o, [(*(c + e * h * K), u * K, v * K) for h, u, v in L], cor, n, (0, 0, 1), True, dens, tang=[tuple(e)] * len(L), tampa=False)
def reb(t): t.cor(LA); t.cor(LAE, t.r > .76); return t.img
for o, o2, a, X, Xk, ak, Xp, i in (('braco', 'mao', 43, 1062, 1043, 42, 1059, 0), ('coxa', 'pe', 43, 1184, 1194, 43, 1224, 1)):
    arc = lambda g, r, f=0.: (a - 6 + (36 + 5 * r + f) * np.cos(g), X - (38 + 5 * r + f) * np.sin(g), (299 + 44 * (abs(g) / 1.75) ** 2) * (1 - r) + (334 + 20 * (abs(g) / 1.75) ** 1.6) * r); chapa(m, o, [[p(*arc(g, r)) for g in np.linspace(-1.75, 1.75, 13)] for r in (0, .3, .7, 1)], 5 * K, reb, (1, 0, 0), True, 2.)
    for g, r_ in ((.95, .5), (-.32, .28), (-.32, .62), (-1.0, .5)): elip(m, o, p(*arc(g, r_, .6)), (3 * K, 5 * K, 5 * K), dupla('f28a58', _LA[1]), True, 8)
    def los(t): t.cor(LA); t.cor(LAE, (t.n[..., 1] < -.2) | (t.n[..., 0] < -.5)); t.cor(c1('f2794a'), (t.n[..., 1] > .2) & (t.n[..., 0] > .1)); return t.img
    oj = 'antebraco' if i == 0 else 'canela'; m.tubo(oj, [(*p(ak, Xk + (3 if i == 0 else 0), 406 + h), u * K, v * K) for h, u, v in ((-25, 0, 0), (-1, 20, 20 if i else 17), (25, 0, 0))], los, 4, par=True, dens=1.6, tampa=False)
    for h, r in ((456, 17.4), (470, 19)): argola(o2 if h > 460 else o2, (44, Xp - (1 if i == 0 else 3) + (h - 470) * (.3 if i else 0), h), (0, -1, .12), ((-8, r - 3, r - 2), (-6, r, r + 1), (5, r + .6, r + 1.6), (8, r - 3, r - 2)), creme, 12)
    def cas(t, X0=Xp): X, Y, a_ = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.2); t.cor(AZ, X > X0 + 3); t.cor(TINTA, (X < X0) & (abs(a_ - 47) < 1.)); return t.img
    m.tubo(o2, [(*p(47, X_, Y), u * K, v * K) for Y, X_, u, v in ((478, Xp - 1, 15, 17), (486, Xp - 4, 20, 22), (496, Xp - 7, 25, 27), (506, Xp - 8, 27.6, 30), (512, Xp - 8, 27, 29.4))], cas, 16, par=True, dens=1.5)
# ---- cabeca comprida de dromedario
C = Riso(P, [((0, 156, 975), (28, 27, 30, 32, 27), 2.3), ((0, 177, 932), (18.5, 17, 19, 25, 46), 2.4)], 972., 860., ([905, 965], [178, 160]), (189, 15, 8)); OV, KO = [], 58 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; e = t.n[..., 1] < -.55; t.cor(CR); t.cor(CRE, e); q = X > 966 + 10 * np.sin((Y - 130) / 16); t.cor(AZ, q); t.cor(LA, (X > 980) & ((Y + X * .5) % 26 < 13)); f = Y < 150 - .15 * a; t.cor(LA, f & (X > 948) & (Y < 143 + (X - 948) * .10)); t.cor(CR, f & (abs(X - 968 + .3 * a) < 5)); t.cor(AZ, (X > 954) & (Y > 160 + (966 - X) * .8) & (Y < 172) & (X < 976))
    t.cor(TINTA, risco(X, Y, [(921, 164.6, 1.2), (925, 163, 1.9), (929, 161, 1.)]) & (a > 5)); L = 187.6 - 2.6 * abs(np.sin(np.clip(a, 0, 14) / 14 * np.pi)) * (X < 915) - (X > 922) * (X - 922) * .42; t.cor(TINTA, (X < 938) & (abs(Y - L) < 1.05)); olho_solto(t, OV, KO, '3c9ade', '1c1018'); return t.img
C.pele((C.costas(), 1001, 996, 988, 978, 968, 959, 950, 941, 932, 924, 917, 912, 909, C.ponta()), cara, 4.)
# ---- orelhas caidas: creme por fora, laranja de ponta azul por dentro
def orf(t): q = t.c > .70 - .10 * np.sin(np.pi * t.r); t.cor(CR); t.cor(LA, q & (t.r > .16)); t.cor(AZ, q & (t.r > .60)); return t.img
def orv(t): t.cor(LA); t.cor(AZ, t.r > .60); return t.img
OL = (.62, .34, .70); GE = lamina(m, 'orelha', [(*p(*q[:3]), q[3] * K) for q in SV([(13, 988, 138, 9), (21, 995, 121, 14), (34, 1010, 115, 18), (50, 1032, 127, 20.5), (66, 1053, 145, 18), (82, 1074, 167, .8)], 1)], 3.4 * K, orf, OL, 3 * K, True, 1.8); forro(m, 'orelha', np.array(GE), OL, 4.8 * K, orv)
# ---- asa-pipa de bambu: arco com ponta na frente e ponta atras, e armacao presa no dorso
A_ = [(80, 1052, 230), (70, 1075, 205), (56, 1108, 180), (40, 1148, 160), (22, 1190, 141), (23, 1224, 134), (26, 1252, 134), (28, 1266, 137), (30, 1277, 142)]; B_ = [(77, 1058, 232), (56, 1084, 231), (24, 1104, 248), (10, 1135, 237), (10, 1177, 262), (15, 1194, 224), (20, 1226, 210), (24, 1239, 174), (29, 1270, 148)]
def pan(t): d = t.c + .10 * np.sin(t.r * 9); q = (t.r < .44) & (d > .52) | (t.r > .50) & (d > .36) & (d < .74); t.cor(AZ); t.cor(AZE, (t.r > .44) & (t.r < .50)); t.cor(LA, q); t.cor(LAE, q & (d > .66) & (t.r > .5) | (t.r < .44) & (d > .86)); return t.img
vela(P, 'asa', A_, B_, pan, 2.6, (.8, .5, .1), True, (0, .25, .5, .75, 1), 0., 2.2)
SP = SV([(84, 1045, 238), (70, 1075, 204), (56, 1108, 179), (40, 1148, 159), (22, 1190, 140), (23, 1224, 132), (26, 1252, 133), (31, 1283, 142)], 2); u = np.linspace(0, 1, len(SP)); M.fio('asa', [tuple(q) for q in SP], I(u, [0, .06, .94, 1], [1.5, 5.2, 4.8, 1.5]), bambu, True, 7); M.fio('asa', [(10, 1135, 238), (13, 1148, 202), (18, 1170, 168), (22, 1190, 140)], 4.6, bambu, True, 7)
no_ = lambda o, c, e, r, par=True: M.no(o, c, e, r, creme, par, 3, .66)
tg = uni(np.gradient(np.array([p(*q) for q in SP]), axis=0))
for f, r in ((.075, 6.6), (.24, 6.2), (.40, 6.2), (.93, 6.2)): i = int(round(f * (len(SP) - 1))); M.no('asa', tuple(SP[i]), tuple(tg[i]), r, creme, True, 1)
no_('asa', (22, 1190, 141), (0, .3, -1), 9.4); no_('asa', (10, 1135, 237), (0, .3, -1), 9.4)
AR = [(40, 1012, 290), (32, 1046, 273), (22, 1076, 258), (13, 1106, 247), (10, 1135, 237), (11, 1158, 247), (11, 1178, 264), (9, 1194, 286), (5, 1207, 308)]; M.fio('tronco', AR, 4.8, bambu, True, 7)
no_('tronco', (40, 1012, 290), (0, .5, -1), 8.6); no_('tronco', (13, 1106, 248), (0, .3, -1), 8.6); no_('tronco', (11, 1178, 264), (0, -.8, -1), 8.); no_('quadril', (0, 1207, 309), (0, -.7, -1), 9, False)
# ---- cordao e potinho do peito
M.fio('tronco', SV([(41, 1012, 290), (42, 990, 292), (28, 966, 296), (8, 952, 300), (0, 950, 301)], 2), 4.4, creme, True, 7); no_('pote', (0, 951, 301), (0, 1, 0), 8, False)
def pot(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.45); t.cor(MR, Y < 319); g = np.arctan2(a, 962 - X) / np.pi; t.cor(LA, abs(Y - 327 - 8 * abs((g * 5) % 1 - .5)) < 2.6); t.cor(TINTA, (X < 962) & ((a / 15) ** 2 + ((Y - 341) / 4) ** 2 < 1)); return t.img
m.tubo('pote', [(*p(0, 954, Y), r * K, r * K) for Y, r in SV([(306, 6), (309, 12), (314, 14), (318, 12.6), (324, 20), (333, 25), (342, 24.4), (351, 17), (356, 6)], 1)], pot, 16, livre=True, dens=2.)
# ---- rabo trancado, pipa e duas fitas
BR = SV([(0, 1208, 312), (0, 1222, 326), (1, 1240, 334), (2, 1258, 330), (3, 1272, 314), (4, 1280, 294)], 3); M.tranca('cauda1', BR, 7.4, (lara, azul), 10)
D = lambda X, Y: (4 + (X - 1282) * .62, X, Y); T0, E0, F0, B0, C0 = D(1296, 194), D(1250, 238), D(1326, 246), D(1281, 290), D(1288, 239); NP = tuple(uni(np.cross(V(*p(*F0)) - V(*p(*E0)), V(*p(*T0)) - V(*p(*B0))))); mix = lambda a, b, f: tuple(np.array(a) * (1 - f) + np.array(b) * f)
def pip(t): t.cor(AZ); t.cor(AZE, t.c > .6); q = t.r > .5; t.cor(LA, q); t.cor(LAE, q & (t.c > .6)); return t.img
chapa(m, 'cauda2', [[p(*mix(a, b, c)) for c in (0, .25, .5, .75, 1)] for a, b in ((mix(T0, E0, .02), mix(T0, F0, .02)), (mix(T0, E0, .5), mix(T0, F0, .5)), (E0, F0), (mix(E0, B0, .5), mix(F0, B0, .5)), (mix(E0, B0, .98), mix(F0, B0, .98)))], 2.6 * K, pip, NP, False, 2.)
for a, b in ((T0, B0), (E0, F0)): M.fio('cauda2', [mix(a, b, f) for f in (-.05, .33, .67, 1.02)], 3.6, bambu, False, 6)
M.no('cauda2', C0, NP, 8, creme, False, 1); M.no('cauda2', B0, (0, 1, 0), 8.4, creme, False, 3, .66)
for L, c in (([(3, 1281, 296, 4), (0, 1288, 318, 6), (-4, 1282, 340, 7.4), (-10, 1268, 358, 8), (-12, 1263, 384, 8)], creme), ([(5, 1283, 296, 4), (14, 1300, 312, 6), (24, 1316, 334, 7.4), (24, 1312, 358, 8), (20, 1300, 382, 8)], azul)): M.fita('cauda2', SV(L, 2), NP, c)
# ---- movimento
bat = lambda z: par('asa', 0, 0, z)
anima_quadrupede(m, 22, bote='garra', nuca=.45, queda='lado', marcha='passo', mexe={'orelha': (5, 0, 4), 'asa': (0, 1, 2), 'pote': (6, 0, 4), 'cauda1': (2, 5, 0), 'cauda2': (4, 8, 4)}, extra=dict(vitoria=lambda f: bat(6 * abs(np.sin(2 * np.pi * f)))), tempos=dict(espera=2.7, andar=1.1, ataque=1.2))
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 23 * K, y_(154), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.85, .3, 1))
MED = rv.medidas('velaruta', OV[0], OV[1], KO, iris=[[150, 220, 255], [60, 154, 222], [24, 84, 150]], longe=6.); MED['olho'] = plano(OV, 10)
CARAS = rv.caras(dict(abre=1.4, bravo=.8, pupila=.65, boca=0, sorriso=0), feliz=dict(bravo=0), animado=dict(abre=1.6, bravo=.1), bravo=dict(bravo=1.5), assustado=dict(abre=1.8, bravo=0), triste=dict(bravo=0), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so de traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
