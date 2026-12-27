"""967 Brasalvor, adulto: lorde carneiro de gelo e brasa. Chifres em espiral de cristal com brasa no miolo, juba alta de labaredas, barril de corda vermelha com costelas creme e fenda de lava, ombreiras de ouro, cascos fendidos em fogo e cauda de corda com cristal pendurado. A arte mostra o rugido de boca aberta: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=783)."""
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
from potro import casco
from voo import poli, molde
from preguica import Peles, SV
import rosto_vivo as rv
from tiras import *
from lorde import *
from canino_vivo import corpo, perna, olho_solto, plano, mecha
R = Regua(.0084, 1080, 348); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Brasalvor', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; I = np.interp
_PT, _CR, _VM, _OU, _RX, _CA, _JU = ('12526a', '0a3248'), ('fbe8cc', 'd8b490'), ('d81f30', '8e0f26'), ('f4ae2c', 'b8701a'), ('4b2a86', '2c1656'), ('2b2350', '191436'), ('fdf3ea', 'b9a2dc')
petr, crem, verme, our, roxo, cara_, jub_ = (dupla(*c) for c in (_PT, _CR, _VM, _OU, _RX, _CA, _JU)); PT, PTE, CR, CRE, VM, VME, OU, OUE, RX, RXE, CA, CAE, JU, JUE, TI, BOCA, GOELA, LING, G1, G2, G3, G4, F1, F2, F3, F4 = map(c1, (*_PT, *_CR, *_VM, *_OU, *_RX, *_CA, *_JU, '140e22', '8a1626', '3a0a18', 'f06a72', 'bdeeff', '5cc2fa', '2590ea', '1562c2', 'fff27a', 'ffc02a', 'f4661c', 'a81a28'))
quadrupede(m, p(0, 1160, 205), p(0, 1050, 200), p(0, 984, 158), p(52, 1012, 212), p(50, 1006, 256), p(48, 990, 298), p(40, 1178, 212), p(44, 1214, 262), p(46, 1212, 300))
m.osso('queixo', 'cabeca', p(0, 956, 164)); m.osso('juba', 'cabeca', p(0, 1000, 100)); m.osso('pano', 'tronco', p(0, 1076, 236)); m.osso('gola', 'tronco', p(0, 968, 205))
for n_, pai, c in (('cauda1', 'quadril', (0, 1200, 196)), ('cauda2', 'cauda1', (0, 1236, 170)), ('cauda3', 'cauda2', (0, 1166, 128)), ('cauda4', 'cauda3', (0, 1204, 58)), ('pingo', 'cauda4', (0, 1240, 74)), ('fitinha', 'cauda4', (0, 1216, 64))): m.osso(n_, pai, p(*c))
# ---- corpo petroleo com o barril de corda vermelha
CO = [(1200, 188, 1196, 216, 0), (1190, 166, 1186, 234, 38), (1162, 150, 1154, 243, 55), (1120, 133, 1114, 247, 63), (1080, 121, 1074, 247, 67), (1045, 120, 1040, 244, 68), (1010, 130, 1004, 240, 66), (982, 146, 976, 230, 52), (966, 170, 962, 214, 28), (960, 184, 959, 200, 0)]
QO = np.array(CO, float)[::-1]
def casca(X, g, h=0.):      # ponto do corpo na fatia X; g = graus a partir do alto
    q = [I(X, QO[:, 0], QO[:, i]) for i in (1, 3, 4)]; c, r = (q[0] + q[1]) / 2, (q[1] - q[0]) / 2; g = np.radians(g); return ((q[2] + h) * np.sin(g) ** .92 if 0 < g < 3.14 else 0, X, c - (r + h) * np.cos(g))
LV = [(1062, 184), (1078, 190), (1092, 186), (1104, 200), (1118, 200), (1130, 212), (1146, 210)]
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(PT); t.cor(PTE, t.n[..., 1] < -.4); b = (X > 1052 + .10 * (Y - 180)) & (X < 1156 - .12 * (Y - 180)); q = ((Y + .42 * X) / 9.5) % 1; t.cor(VM, b); t.cor(VME, b & ((q < .26) | (t.n[..., 1] < -.55))); l = b & (a > 20) & risco(X, Y, [(x, y, w) for (x, y), w in zip(LV, (.5, 5, 7, 8, 7, 5, .5))]); t.cor(F3, l); t.cor(F1, b & (a > 20) & risco(X, Y, [(x, y, w) for (x, y), w in zip(LV, (.2, 2.4, 3.4, 4.4, 3.4, 2, .2))])); t.cor(OU, (abs(X - 1052 - .10 * (Y - 180)) < 2.6)); return t.img
corpo(m, R, [(a, b, c, d, w * K) for a, b, c, d, w in CO], (1.4, 3.), (30, 31), pele, 1.5)
for X0, X1, r, w in ((1052, 1080, 4.6, 14), (1082, 1104, 5, 15), (1112, 1126, 5, 12), (1138, 1146, 4.4, 8)): Molde(m, R).fio('tronco', [casca(X0 + (X1 - X0) * np.sin(np.radians(g)) + (X0 - X1) * .5 * (g > 110) * (g - 110) / 60, g, 1.6) for g in np.linspace(3, 172, 11)], I(np.linspace(0, 1, 11), [0, .5, 1], [r * .8, r, r * .55]), crem, True, 6)
# ---- ombreira e garupa: arcos creme e labaredas de ouro
def arco(o, c, r, g0, g1, w, cor, par=True, n=9, abre=0.):
    """Arco solto por fora da perna: c = (a, X, Y), r = (raio em X, raio em Y), graus de 0 (frente) a 180 (atras) por cima."""
    Molde(m, R).fio(o, [(c[0] - abre * abs(np.cos(np.radians(g))), c[1] - r[0] * np.cos(np.radians(g)), c[2] - r[1] * np.sin(np.radians(g))) for g in np.linspace(g0, g1, n)], [w * q for q in I(np.linspace(0, 1, n), [0, .2, .7, 1], [.3, 1, 1, .2])], cor, par, 6)
elip(m, 'braco', p(56, 1012, 214), (23 * K, 32 * K, 31 * K), petr, True, 13); arco('braco', (74, 1012, 218), (27, 27), -38, 205, 5.4, crem, abre=8); arco('tronco', (69, 1016, 208), (42, 36), 20, 172, 4.6, our, abre=14)
petala(m, p, K, 'tronco', [(60, 1004, 176, 6), (64, 1030, 166, 9), (62, 1050, 158, 7), (50, 1052, 132, 0)], our, (1, .3, 0), True, 3, 3, 1.2); petala(m, p, K, 'tronco', [(50, 976, 186, 6), (58, 996, 178, 8), (66, 1030, 172, 7), (68, 1066, 172, 0)], our, (1, .3, .2), True, 3, 3, 1.2)
elip(m, 'coxa', p(45, 1180, 212), (22 * K, 34 * K, 27 * K), petr, True, 12); arco('coxa', (58, 1180, 214), (30, 25), 0, 188, 5, our, abre=6); petala(m, p, K, 'quadril', [(44, 1150, 160, 7), (46, 1168, 166, 8), (44, 1184, 176, 6), (36, 1196, 188, 0)], our, (1, .5, 0), True, 3, 3, 1.2)
# ---- pernas, faixas, corda e casco fendido em fogo
def per(t): t.cor(PT); e = t.n[..., 0] * np.sign(t.x); t.cor(PTE, e < -.5); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((54, 1010, 214, 22, 30), (52, 1009, 236, 23, 26), (50, 1005, 256, 23, 24), (48, 998, 274, 19, 20), (47, 992, 294, 20, 21), (47, 987, 312, 24, 25))], (252, 300), per, 1.4, 12)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((40, 1178, 214, 22, 30), (43, 1186, 236, 21, 25), (44, 1206, 258, 16, 17), (45, 1212, 278, 14, 15), (46, 1212, 296, 18, 18), (46, 1211, 312, 22, 23))], (258, 300), per, 1.4, 11)
EX = lambda T: (lambda Y: [I(Y, [q[0] for q in T], [q[i] for q in T]) for i in (1, 2, 3, 4)])
FR, TT = EX([(236, 52, 1009, 23, 26), (256, 50, 1005, 23, 24), (274, 48, 998, 19, 20), (294, 47, 992, 20, 21), (312, 47, 987, 24, 25)]), EX([(258, 44, 1206, 16, 17), (278, 45, 1212, 14, 15), (296, 46, 1212, 18, 18), (312, 46, 1211, 22, 23)])
def volta(o, T, Y, inc, r, cor, g0=-180, g1=180, h=1.6, n=13, torce=0.):
    """Faixa em volta da perna na altura Y; inc = quanto desce na frente; torce = quanto cai de um lado para o outro."""
    L = []
    for g in np.radians(np.linspace(g0, g1, n)): yy = Y + inc * np.cos(g) + torce * np.sin(g); a, X, u, v = T(yy); L.append((a + (u + h) * np.sin(g), X - (v + h) * np.cos(g), yy))
    Molde(m, R).fio(o, L, r if g1 - g0 >= 360 else [r * q for q in I(np.linspace(0, 1, n), [0, .2, .8, 1], [.3, 1, 1, .3])], cor, True, 5, g1 - g0 >= 360)
volta('antebraco', FR, 250, -7, 5.6, crem, -150, 150, 3, 11); volta('antebraco', FR, 263, 6, 2.8, crem, -120, 150, 1.4, 9, 6); volta('antebraco', FR, 284, 2, 5, crem, h=1.4, n=11); volta('mao', FR, 299, 5, 3.6, our, h=2.4, n=11, torce=5); volta('mao', FR, 306, 5, 3.8, our, h=2, n=11, torce=-4)
volta('canela', TT, 266, -6, 3.6, crem, -140, 160, 2, 9, 5); volta('canela', TT, 286, 1, 4.8, crem, h=1.6, n=11); volta('pe', TT, 299, 4, 3.4, our, h=2.4, n=11, torce=5); volta('pe', TT, 307, 4, 3.8, our, h=2, n=11, torce=-4)
for o, c in (('mao', (47, 968, 297)), ('pe', (46, 1190, 299))): rosa(P, o, c, 6.4, verme, verme, True)
P.mc('antebraco', [(48, 974, 292, 3), (48, 975, 280, 4), (49, 978, 262, 0)], our, .7, 6, True, 1)
def cas(c0):
    def f(t): a = abs(t.x) / K; fr = t.n[..., 2] > .25; Y = R.Y(t.y); t.cor(RX); t.cor(RXE, t.n[..., 0] * np.sign(t.x) < -.5); d = abs(a - c0); q = fr & (d < 5.4); t.cor(F4, q); t.cor(F3, fr & (d < 3.8)); t.cor(F2, fr & (d < 2.6)); t.cor(F1, fr & (d < 1.5) & (Y > 326)); return t.img
    return f
casco(m, R, 'mao', 47 * K, 981, 312, 347.6, (37 * K, 36 * K), cas(47), 5 * K); casco(m, R, 'pe', 46 * K, 1208, 312, 347.6, (31 * K, 32 * K), cas(46), 4 * K)
# ---- pano com cristal sob a barriga e gola em bico
def pan(t): b = abs(t.c - .5) * 2; t.cor(RX); t.cor(VM, b > .45); t.cor(OU, b > .76); t.cor(OU, t.r > .80); return t.img
for L, s in (([(0, 1076, 232, 13), (0, 1078, 252, 14), (0, 1076, 270, 9), (0, 1072, 294, 0)], 0), ([(0, 1060, 234, 11), (0, 1056, 248, 11), (0, 1052, 267, 0)], 0), ([(0, 1092, 234, 11), (0, 1096, 250, 11), (0, 1096, 269, 0)], 0)):
    for z in (-1, 1): petala(m, lambda a, X, Y, z=z: p(a + z * 46, X, Y), K, 'pano', L, pan, (z, 0, 0), False, 3, 3, 1.4)
for z in (-1, 1): gema_(P, 'pano', (z * 50, 1077, 249), (z, 0, 0), 8.4, 14, 5, ('bdeeff', '5cc2fa', '5cc2fa', '2590ea')); rosa(P, 'tronco', (z * 50, 1077, 230), 6, verme, verme)
petala(m, p, K, 'pano', [(46, 1088, 230, 4), (52, 1108, 238, 5), (54, 1126, 254, 0)], roxo, (1, 0, 0), True, 3, 2, 1.2)
def gol(t): b = abs(t.c - .5) * 2; y = R.Y(t.y); t.cor(RX); t.cor(VM, (b > .30) & (y < 250)); t.cor(OU, (b > .70) | (abs(y - 226 + 13 * b) < 3.4)); return t.img
petala(m, p, K, 'gola', [(0, 962, 198, 28), (0, 954, 216, 24), (0, 952, 238, 14), (0, 956, 274, 0)], gol, (0, 0, 1), False, 4, 6, 1.7)
for L in ([(22, 966, 196, 7), (32, 970, 212, 8), (34, 978, 230, 0)], [(34, 972, 176, 7), (46, 980, 192, 8), (50, 988, 214, 0)]): petala(m, p, K, 'tronco', L, our, (.5, 0, 1), True, 3, 3, 1.2)
# ---- cauda de corda com no, fita e cristal
Q = SV([(0, 1194, 200), (0, 1214, 199), (0, 1234, 180), (0, 1236, 156), (0, 1218, 134), (0, 1188, 128), (0, 1160, 124), (0, 1152, 104), (0, 1166, 82), (0, 1194, 66), (0, 1222, 52), (0, 1248, 40), (0, 1268, 48), (0, 1268, 70), (0, 1246, 78)], 2); corda_(P, ['cauda1', 'cauda2', 'cauda3'], [(*q, I(i, [0, 28], [11.4, 7])) for i, q in enumerate(Q[:17])], 9, _VM[0], '20386a', 13, (.20, .66), v=1, n=8, dens=1.4); corda_(P, ['cauda3', 'cauda4'], [(*q, I(i + 16, [0, 28], [11.4, 7])) for i, q in enumerate(Q[16:])], 9, _VM[0], '20386a', 9, (.40,), v=1, n=8, dens=1.4)
bolota(P, 'cauda1', (0, 1204, 194), 13, trama(2), False, 10, 7); argola(P, 'cauda1', elipse_((0, 1220, 195), (13, 0, 0), (0, 3, 13), 9), 3.4, our); no_redondo(P, 'cauda4', (0, 1222, 53), 10, 6.6, verme); argola(P, 'cauda4', elipse_((0, 1204, 62), (10.6, 0, 0), (0, 5, 10), 8), 2.8, our)
def cri(t): d = R.X(t.z) - I(R.Y(t.y), [78, 136], [1240, 1254]); t.cor(G2); t.cor(G1, d < -4); t.cor(G3, d > 4); t.cor(CR, abs(d) > .19 * 58 * np.minimum((R.Y(t.y) - 74) / 24, (138 - R.Y(t.y)) / 40) + 1.2); return t.img
esfera(P, 'pingo', (0, 1239, 76), 5, our, False, 8, 6); pingente(P, 'pingo', (0, 1240, 80), (0, 1254, 138), 17, cri, .36, 7, (0, 0, 1)); P.mc('fitinha', [(0, 1217, 62, 3), (0, 1212, 82, 7), (0, 1206, 98, 6), (0, 1200, 116, 0)], roxo, .5, 6, False, 1)
# ---- cabeca com mandibula
LB = y_(167); EXO = y_(160); Kr = rv.Cranio([rv.massa((0, y_(147), z_(954)), (21 * K, 18 * K, 24 * K, 24 * K, 30 * K), 2.2), rv.massa((0, EXO, z_(930)), (11.4 * K, 10 * K, 14 * K, 17 * K, 30 * K), 2.2)], EXO, LB, z_(956), ceu=3 * K, solda=8)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CA); t.cor(CAE, t.n[..., 1] < -.55); te = (X > 924) & (Y < 144 - .10 * (X - 940) - .16 * a) | (X < 950) & (a < 5.6 * np.clip((158 - Y) / 16, 0, 1)); t.cor(CR, te); t.cor(OU, (X < 950) & (a < 2.6 * np.clip((157 - Y) / 14, 0, 1)) & (Y > 136)); t.cor(TI, (X < 921) & (np.hypot((a - 5) / 2.6, (Y - 158) / 1.6) < 1)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 944)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (982, 976, 968, 960, 952, 945, 938, 931, 925, 920, 916.4)], 3.2); m.pecas[-1]['P'][0] = p(0, 984, 150); m.pecas[-1]['espelho'] = True
def queixo(t): t.cor(CA); t.cor(CAE, t.n[..., 1] < -.5); d = (t.u < .30) & (t.z < Kr.zl - 2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 6.4 * K) & (R.X(t.z) < 948)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (957, 950, 942, 934, 926, 919)], 2.2, fundo=5 * K); dente = dupla('fffaf0', 'd8c4a4')
def lado_(X): f = Kr.fatia(z_(X)); return f[np.argmin(abs(f[:, 1] - LB) + 9 * (f[:, 0] < .001)), 0] / K
for o, X, y0, y1, r in (('cabeca', 921, 165, 174, 2.4), ('cabeca', 930, 165, 172, 1.8), ('queixo', 925, 170, 162, 2.2)): a = lado_(X) - r * 1.3; m.tubo(o, [(*p(a, X, y0), r * K, r * K), (*p(a, X, (y0 + y1) / 2), r * .8 * K, r * .8 * K), (*p(a, X + .4, y1), 0, 0)], dente, 6, par=True, tampa=False)
def bar(t): t.cor(JU); t.cor(JUE, (t.n[..., 1] < -.30) | (t.n[..., 2] < -.55)); return t.img
for o, L, dp in (('queixo', [(0, 938, 174, 9), (0, 940, 188, 9), (0, 944, 200, 6), (0, 946, 216, 0)], False), ('queixo', [(7, 942, 172, 8), (11, 948, 186, 8), (11, 954, 198, 5), (9, 958, 208, 0)], True), ('cabeca', [(16, 958, 164, 9), (22, 968, 178, 9), (22, 978, 190, 6), (18, 984, 206, 0)], True), ('cabeca', [(19, 962, 148, 8), (28, 976, 154, 7), (34, 990, 164, 0)], True)): P.mc(o, L, bar, .7, 7, dp, 2)
P.mc('cabeca', [(17, 948, 138, 4), (27, 954, 138, 5), (38, 962, 142, 4), (45, 966, 150, 0)], crem, .7, 6, True, 2); gema_(P, 'cabeca', (0, 929, 128), (0, .55, 1), 7, 13, 3, ('fbc24a', 'e8a02a', 'e8a02a', 'b8701a'), cima=(0, 1, -.5)); gema_(P, 'cabeca', (0, 927.4, 128), (0, .55, 1), 3.4, 7, 2.4, ('b99cf0', '8a62d8', '8a62d8', '5c38a8'), cima=(0, 1, -.5))
# ---- chifres: espiral de gelo com brasa no miolo
U_, N_ = V(.76, .65, 0), None; CE = V(60, 988, 140); pt = lambda g, r, f=0.: tuple(CE + U_ * r * np.cos(np.radians(g)) + V(0, 0, -1) * r * np.sin(np.radians(g)) + V(.65, -.76, 0) * f)
gs = np.linspace(158, -500, 23); L = [(15, 948, 124, 10, 10)]
for i, g in enumerate(gs): s = i / 22; r = I(s, [0, .25, .55, .8, 1], [31, 31, 27, 14, 3]); w = I(s, [0, .2, .5, .75, .9, 1], [13, 14.4, 13.6, 9.4, 6, 2.4]); L.append((*pt(g, r, I(s, [0, .5, 1], [-3, 2, 5])), w, w * .92))
def chi(t):
    s, w = t.s, t.w; k = (s * 15 + w / 360 * 2); b = np.floor(k) + np.floor(w / 60) * 3; q = (b * 7 % 5); t.cor(G2); t.cor(G1, q == 1); t.cor(G3, (q == 2) | (q == 4)); t.cor(G4, (w > 200) & (w < 340)); t.cor(G1, (abs(k % 1 - .5) < .05) & (w < 180)); x = s + .030 * np.sin(np.radians(w) * 3 + s * 40) + .020 * np.cos(np.radians(w))
    for a_, c_ in ((.575, c1('3c1650')), (.635, F4), (.70, F3), (.79, F2), (.90, F1)): t.cor(c_, x > a_)
    return t.img
tubo_(P, ['cabeca'], L, chi, 10, (.65, 0, .76), par=True, v=1, dens=2.4)
elip(m, 'cabeca', tuple(p(*pt(0, 0, -1))), (13 * K, 17 * K, 13 * K), dupla('ffd23a', 'f4661c'), True, 10)
# ---- juba de labaredas
def jb(t): t.cor(JU); t.cor(JUE, (t.n[..., 1] < -.25) | (t.n[..., 2] < -.72)); return t.img
def fogo(t): t.cor(F3); q = abs(t.c - .5) * 2; t.cor(F2, q < .72 - .5 * t.r); t.cor(F1, q < .42 - .55 * t.r); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((178, 1000, 30, 22), (160, 994, 44, 32), (135, 988, 50, 42), (108, 984, 52, 46), (84, 988, 48, 42), (62, 1000, 36, 32), (46, 1008, 0, 0))], jb, 14, livre=True, dens=1.2, tampa=False)
mj = lambda o, L, par=True, h=.62: P.mc(o, L, jb, h, 6, par, 2)
mj('cabeca', [(0, 946, 128, 9), (0, 944, 108, 14), (0, 964, 70, 18), (0, 992, 40, 14), (0, 1022, 24, 0)], False, .8)
for o, L in (('cabeca', [(14, 952, 112, 13), (22, 962, 84, 17), (26, 984, 52, 15), (18, 1012, 30, 8), (14, 1026, 22, 0)]), ('cabeca', [(28, 960, 112, 13), (46, 972, 90, 17), (56, 992, 66, 14), (50, 1014, 44, 7), (46, 1026, 36, 0)]), ('cabeca', [(34, 968, 108, 12), (62, 984, 96, 14), (80, 1006, 82, 11), (86, 1026, 62, 6), (80, 1040, 48, 0)]), ('cabeca', [(48, 1000, 106, 12), (72, 1020, 100, 12), (88, 1040, 92, 8), (92, 1056, 74, 0)]),
    ('juba', [(12, 1000, 66, 16), (18, 1030, 46, 17), (18, 1058, 38, 10), (12, 1084, 50, 0)]), ('juba', [(30, 1004, 84, 16), (38, 1036, 68, 17), (36, 1068, 66, 11), (28, 1102, 60, 0)]), ('juba', [(38, 1010, 110, 15), (48, 1040, 96, 15), (46, 1070, 96, 10), (38, 1100, 92, 0)]), ('juba', [(40, 1012, 134, 13), (50, 1038, 122, 13), (48, 1062, 118, 8), (42, 1086, 120, 0)])): mj(o, L)
mj('juba', [(0, 1004, 74, 17), (0, 1034, 58, 19), (0, 1066, 60, 13), (0, 1098, 74, 0)], False); mj('juba', [(0, 1010, 106, 17), (0, 1042, 90, 18), (0, 1072, 90, 12), (0, 1104, 104, 0)], False)
for o, L, dp, d in (('cabeca', [(0, 937, 118, 5), (0, 929, 98, 13), (0, 940, 78, 12), (0, 958, 56, 6), (0, 968, 44, 0)], False, (0, .3, 1)), ('cabeca', [(5, 938, 100, 5), (12, 936, 84, 7), (14, 946, 66, 0)], True, (0, .3, 1)), ('cabeca', [(60, 966, 92, 4), (68, 972, 80, 7), (72, 984, 66, 5), (78, 992, 52, 0)], True, (.4, .3, 1)), ('juba', [(36, 978, 82, 5), (46, 1000, 64, 8), (46, 1022, 56, 6), (44, 1044, 50, 0)], True, (1, .4, 0)), ('juba', [(52, 1040, 112, 5), (56, 1068, 108, 7), (54, 1096, 106, 6), (46, 1124, 92, 0)], True, (1, .3, 0))): petala(m, p, K, o, L, fogo, d, dp, 3, 3, 1.8)
# ---- movimento: empina com os dois cascos e crava os dois no chao, de boca aberta
def pisao(Z, pn, Pt):
    arma = {**Pt((.06, 0, .10, 0), None, (.06, 0, .06, 0)), 'pos': (0, 0, -.12 * pn.L), 'baixa': .18, 'quadril': (5, 0, 0), 'tronco': (3, 0, 0), 'cabeca': (12, 0, 0), 'cauda1': (6, 0, 0)}
    sobe = {'leva': .02, 'quadril': (-34, 0, 0), 'tronco': (-8, 0, 0), 'cabeca': (24, 0, 0), **par('braco', -44), **par('antebraco', 62), **par('mao', 20), **par('coxa', 30), **par('canela', 6), **par('pe', -2), 'cauda1': (18, 0, 0), 'juba': (-6, 0, 0)}
    bate = {**Pt((.08, 0, .34, 0), (.08, 0, .34, 0), (0, 0, -.24, 16)), 'pos': (0, 0, .10 * pn.L), 'baixa': .26, 'leva': .06, 'quadril': (8, 0, 0), 'tronco': (6, 0, 0), 'cabeca': (-14, 0, 0), 'cauda1': (-10, 0, 0), 'juba': (10, 0, 0)}
    return cena((0, Z), (.20, arma), (.38, sobe), (.46, {**sobe, 'quadril': (-37, 0, 0)}), (.55, bate, 'bate'), (.61, {**bate, 'baixa': .21}), (.68, bate), (.86, {**Z, 'baixa': .12}), (1, Z))
anima_quadrupede(m, 18, nuca=.3, queda='barriga', marcha='passo', deitado={**par('braco', -44, 0, 14), **par('antebraco', -6), **par('mao', 48), **par('coxa', 46, 0, 18), **par('canela', -40), **par('pe', -4), 'cabeca': (6, 8, 4)}, mexe={'juba': (2, 0, 2), 'pano': (4, 0, 0), 'gola': (2, 0, 0), 'pingo': (6, 0, 5), 'fitinha': (7, 0, 5)}, cenas=dict(ataque=pisao), tempos=dict(espera=3., andar=1.2, ataque=1.6))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 24, 6.6 * K, 3.5 * K; OV = rv.pousa(m, cara, 14.4 * K, y_(150), 3 * K); OC = V(*OV[0]); NO = uni(V(*OV[1]) * V(1, .5, 1.1)); print('olho', OC, NO)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'ff5a1e', _CA[0], '140e22', (-.02, .0014, .0026, .0036, .0044))
MED = rv.medidas('brasalvor', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(10 * K, 4), fim=round(z_(944), 4), k=.18, teto=round(LB + 3 * K, 4), pintada=0), iris=[[255, 190, 70], [255, 96, 30], [196, 30, 24]], longe=6.); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 14, .0044)
CARAS = rv.caras(dict(abre=1.5, bravo=1.1, pupila=.4, boca=0, sorriso=0), feliz=dict(boca=.6), animado=dict(boca=.9, bravo=.4), bravo=dict(boca=1.3, bravo=1.5), assustado=dict(abre=1.9, boca=.6, bravo=0), triste=dict(bravo=.1), dormindo=dict(arco=.25), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
