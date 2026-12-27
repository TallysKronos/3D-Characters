"""421 Vesperalito, adulto Sombra (linha Vespim / Vespardo): guardiao de quatro patas, corcunda de placas creme e verde-escuro com barra coral, espinhos no lombo, barriga lilas presa por um arco de bambu com nos verdes, peitoral em V com losango lilas de cruz verde, pernas de sino creme sobre vinho e rabo trancado de ponta em losango. A arte mostra o rugido de boca aberta: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=800)."""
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
_CR, _VI, _RO, _VE, _NO, _BA, _CO = ('fceedd', 'c9a88e'), ('86324f', '4a1a30'), ('e2a0e0', 'a569a2'), ('223f3d', '142a28'), ('8fe0a0', '4e9a62'), ('f0c070', 'b07c42'), ('ed8a68', 'b45a42')
creme, vinho, lilas, verde, nov, bambu, coral = (dupla(*c) for c in (_CR, _VI, _RO, _VE, _NO, _BA, _CO)); CR, CRE, VI, VIE, RO, ROE, VE, VEE, NO_, CO, COE, TINTA, BOCA, GOELA, LING = map(c1, (*_CR, *_VI, *_RO, *_VE, _NO[0], *_CO, '1a1018', '8c2c3a', '3c0e1a', 'f08878'))
R = Regua(.0068, 1105, 421); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Vesperalito', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
quadrupede(m, p(0, 1190, 270), p(0, 1080, 250), p(0, 990, 212), p(50, 1055, 262), p(54, 1054, 330), p(56, 1040, 392), p(42, 1212, 280), p(48, 1238, 350), p(49, 1248, 394))
m.osso('queixo', 'cabeca', p(0, 962, 236)); m.osso('cauda1', 'quadril', p(0, 1202, 274)); m.osso('cauda2', 'cauda1', p(0, 1281, 246)); m.osso('cauda3', 'cauda2', p(0, 1231, 214))
mc = lambda o, L, cor, h=.6, par=True, n=7, v=2: P.mc(o, L, cor, h, n, par, v)
def linha(X, Y, L, w):      # distancia a uma linha quebrada
    d = np.full(X.shape, 9e9)
    for (x0, y0), (x1, y1) in zip(L, L[1:]): f = np.clip(((X - x0) * (x1 - x0) + (Y - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1); d = np.minimum(d, np.hypot(X - x0 - f * (x1 - x0), Y - y0 - f * (y1 - y0)))
    return d < w
# ---- corpo vinho de dobras com barriga lilas acima do bambu
BX, BY = (1036, 1073, 1112, 1150, 1198), (200, 243, 265, 280, 283)
def pele(t):
    X, Y = R.X(t.z), R.Y(t.y); e = t.n[..., 1] < -.4; t.cor(VI); q = (Y < I(X, BX, BY)) & (X > 1052); d = poli(X, Y, [(1075, 330), (1190, 268), (1190, 300), (1110, 332)]) | poli(X, Y, [(1006, 180), (1040, 200), (1000, 262), (992, 240)]) | poli(X, Y, [(1040, 214), (1062, 232), (1016, 290), (1010, 270)]); t.cor(VIE, e | d); t.cor(RO, q); t.cor(ROE, q & (linha(X, Y, [(1096, 208), (1150, 262), (1165, 282)], 1.3) | linha(X, Y, [(1132, 212), (1170, 282)], 1.3) | (Y > I(X, BX, BY) - 9))); return t.img
corpo(m, R, [(a, b, c, d, w * K) for a, b, c, d, w in [(1207, 262, 1207, 272, 0), (1198, 236, 1192, 298, 46), (1165, 198, 1160, 322, 70), (1120, 170, 1115, 332, 82), (1075, 160, 1075, 332, 82), (1035, 162, 1035, 326, 73), (1006, 172, 1003, 302, 56), (984, 184, 988, 270, 40), (968, 194, 972, 250, 29), (956, 210, 958, 236, 0)]], (2., 3.4), (100, 101), pele, 2.)
# ---- carapaca do espinhaco ate a beira
TP = np.array([(975, 166), (1000, 152), (1024, 143), (1050, 138), (1085, 139), (1120, 150), (1155, 172), (1185, 202), (1206, 230), (1221, 254)], float); BP = np.array([(69, 1040, 196), (76, 1051, 212), (82, 1064, 219), (87, 1085, 212), (88, 1110, 208), (85, 1140, 214), (76, 1165, 228), (60, 1186, 250), (36, 1204, 266), (.6, 1220, 258)], float); s_ = np.linspace(0, 1, 10)
def ten(s, f, h=0.):
    g, f = (-1 if f < 0 else 1), abs(f); x, y = (I(s, s_, TP[:, k]) for k in (0, 1)); a, X, Y = (I(s, s_, BP[:, k]) for k in (0, 1, 2)); q = 1 - np.cos(f); r = np.array((a * np.sin(f) ** .95 if f > 0 else 0, x + (X - x) * q, y + (Y - y) * q)); d = r - np.array((0, 1100, 262.)); r = r + d / np.linalg.norm(d) * h; r[0] = g * max(r[0], 0) if f > 0 else 0; return p(*r)
def tend(t):
    X, Y = R.X(t.z), R.Y(t.y); b = abs(t.c - .5) * 2; t.cor(CR); G1 = [(1046, 130), (1086, 130), (1118, 146), (1128, 160), (1095, 166), (1080, 154), (1062, 146)]; t.cor(CRE, poli(X, Y, [(1040, 146), (1064, 158), (1050, 184), (1026, 172)]) | poli(X, Y, [(1110, 168), (1150, 178), (1128, 206), (1086, 206)])); t.cor(VE, poli(X, Y, G1) | poli(X, Y, [(1062, 180), (1096, 172), (1138, 168), (1112, 184), (1084, 204), (1064, 214), (1050, 200)]) | poli(X, Y, [(1150, 160), (1180, 188), (1224, 250), (1204, 270), (1186, 226), (1160, 190)])); t.cor(VEE, poli(X, Y, [(1180, 188), (1224, 250), (1204, 270), (1192, 214)]))
    t.cor(CO, linha(X, Y, [(1036, 134), (1066, 146), (1092, 169), (1112, 162), (1136, 162), (1160, 176)], 3.) & (b < .75)); t.cor(CO, (t.r < .045) | (b > .945)); return t.img
FS = np.linspace(0, np.pi / 2, 9); FF = np.r_[-FS[:0:-1], FS]; RS = sorted(set(list(s_) + [.045])); GT = chapa(m, 'tronco', [[ten(s, f) for f in FF] for s in RS], 6 * K, tend, (0, 1, 0), False, 2.6); forro(m, 'tronco', np.array(GT), (0, 1, 0), 7.4 * K, vinho, False, 1.)
for q in ([(0, 1012, 152, 9), (0, 1026, 138, 10), (0, 1042, 129, 6), (0, 1062, 122, 0)], [(0, 1108, 150, 9), (0, 1126, 142, 11), (0, 1144, 143, 7), (0, 1166, 145, 0)]): mc('tronco', q, creme, .8, False, 8)
# ---- arco de bambu e nos
M.fio('tronco', SV([(72, 1042, 196), (81, 1055, 222), (90, 1075, 244), (93, 1112, 266), (86, 1150, 280), (70, 1176, 284), (52, 1198, 283)], 2), 5.4, bambu, True, 8); M.fio('tronco', [((q[0]) / K, R.X(q[2]), R.Y(q[1])) for q in [ten(s, f, h) for s, f, h in ((.02, 1.57, 3), (.07, 1.35, 3), (.13, 1.12, 3), (.19, .9, 2), (.26, .7, -7))]], 4.4, bambu, True, 7)
for o, c, e, r in (('tronco', (72, 1041, 194), (0, 1, -.6), 12), ('tronco', (90, 1074, 243), (0, 1, -1), 10), ('tronco', (54, 1197, 283), (0, .2, -1), 10)): M.no(o, c, e, r, nov, True, 3, .72)
# ---- peitoral em V e losango
def pei(t):
    a, Y = abs(t.x) / K, R.Y(t.y); e = t.c * 2 - 1; t.cor(VE); t.cor(VEE, abs(e) < .12); t.cor(CR, abs(e) > .60); t.cor(CO, (abs(e) > .54) & (abs(e) < .64)); t.cor(NO_, (abs(abs(e) - .36) < .035)); return t.img
chapa(m, 'tronco', [[p(c * w, X + 30 * abs(c) ** 1.6 * w / 44, Y - 8 * abs(c)) for c in (-1, -.75, -.5, -.25, 0, .25, .5, .75, 1)] for Y, w, X in ((252, 36, 976), (272, 46, 978), (296, 38, 986), (318, 24, 994), (336, 11, 999), (354, .8, 1002))], 5 * K, pei, (0, 0, 1), False, 2.4)
def los_(t): t.cor(RO); a, Y = abs(t.x) / K, R.Y(t.y); t.cor(ROE, (t.c > .5) == (Y > 273)); t.cor(NO_, (a < 1.7 * (1 - abs(Y - 276) / 50)) | (abs(Y - 273) < 1.7 * (1 - a / 28))); return t.img
chapa(m, 'tronco', [[p(c * w, X + 14 * (abs(c) * w / 23) ** 1.4, Y) for c in (-1, -.5, 0, .5, 1)] for Y, w, X in ((249, .8, 974), (262, 14, 971), (273, 24, 969), (281, 16, 972), (290, 12, 976), (302, 7, 982), (314, .8, 988))], 4.4 * K, los_, (0, 0, 1), False, 3.)
elip(m, 'tronco', p(0, 967, 273), (4.6 * K, 4.6 * K, 3 * K), nov, False, 8)
for L in ([(20, 975, 264), (29, 982, 273), (20, 978, 283)], [(5, 984, 312), (0, 983, 320), (-5, 984, 312)]): M.fio('tronco', L, 3., coral, L[0][0] > 5, 6)
# ---- pernas da frente: sino creme e verde de barra coral
def per(L, c, yh, yv):
    def f(t):
        X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; n = t.n[..., 0] * np.sign(t.x); t.cor(VI); t.cor(VIE, n < -.45); q = Y < yh; t.cor(CR, q); t.cor(CRE, q & (n < -.4)); t.cor(VE, q & (poli(X, Y, L))); t.cor(CO, q & (Y > yh - 7)); t.cor(VI, Y < yv); return t.img
    return f
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((48, 1058, 248, 22, 32), (52, 1056, 280, 24, 29), (54, 1054, 312, 23, 26), (54, 1052, 340, 21.5, 23), (55, 1048, 360, 25, 28), (56, 1042, 385, 33, 36), (56, 1042, 387, 25, 27), (57, 1036, 402, 30, 30), (57, 1030, 412, 32, 33), (57, 1030, 421, 32, 33))], (330, 390), per([(1026, 300), (1056, 300), (1036, 334)], 54, 386, 0), 1.9, 14)
for i, L in enumerate(([(1010, 384), (1034, 346), (1062, 346), (1050, 380)],)): pass
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((36, 1208, 262, 20, 30), (41, 1214, 290, 24, 31), (44, 1218, 314, 23, 27), (46, 1228, 334, 21, 24), (48, 1242, 350, 17, 19), (48, 1246, 368, 15, 16), (49, 1250, 388, 21, 23), (49, 1250, 390, 16, 17), (50, 1246, 402, 22, 24), (50, 1241, 412, 24, 27), (50, 1241, 421, 24, 27))], (350, 392), per([(1212, 352), (1262, 336), (1256, 354), (1240, 366)], 48, 389, 330), 1.9, 13)
def omb(t): t.cor(CR); t.cor(CRE, (t.r > .3) & (t.r < .62) & (t.c > .5)); t.cor(VE, (t.c < .30) & (t.r > .2) & (t.r < .84)); t.cor(CO, t.r > .86); return t.img
def ombreira(o, c, r0, r1, yt, H, dens=2.2):      # saia arqueada em volta da perna: H = altura da barra por coluna
    n = len(H); G = []
    for k in (0, .22, .5, .78, 1): G.append([p(c[0] + (r0[0] + (r1[0] - r0[0]) * k ** .7) * np.cos(g), c[1] - (r0[1] + (r1[1] - r0[1]) * k ** .7) * np.sin(g), yt + (h - yt) * k + 7 * (1 - k) * abs(np.sin(g))) for g, h in zip(np.radians(np.linspace(118, -100, n)), H)])
    chapa(m, o, G, 4.6 * K, omb, (1, .2, 0), True, dens)
ombreira('braco', (54, 1056), (14, 17), (34, 41), 244, (312, 298, 290, 287, 286, 287, 290, 294, 300)); ombreira('coxa', (42, 1216), (12, 14), (31, 34), 258, (312, 304, 302, 306, 318, 308, 302, 303, 308), 2.)
for (o, a, X, Y, u, v) in (('antebraco', 54, 1052, 342, 24, 26), ('canela', 48, 1246, 370, 18, 19)):
    M.fio(o, [(a + u * np.sin(g), X - v * np.cos(g), Y - 3 * np.cos(g)) for g in np.linspace(0, 2 * np.pi, 15)], 4.4, creme, True, 7, True)
    for d in ((-.72, -.72), (.8, -.62)) if o == 'antebraco' else ((.7, -.72),): M.no(o, (a + d[0] * u, X + d[1] * v, Y), (1, 0, -d[0]), 7.4, nov, True, 3, .7)
for o, a, X, D, w, L in (('mao', 57, 996, (-24, 0, 24), 10.6, 30), ('pe', 50, 1216, (-17, 0, 17), 8, 25)):
    for d in D: x = X + 5 * abs(d) / 24; mc(o, [(a + d * .8, x + L * .62, 403, w * .8), (a + d, x + 6, 405, w), (a + d * 1.06, x - L * .3, 412, w * .74), (a + d * 1.06, x - L * .72, 420, 0)], creme, .95, True, 8, 2)
# ---- cabeca de placas com mandibula
LB = y_(236); EX = y_(226); Kr = rv.Cranio([rv.massa((0, y_(208), z_(958)), (29 * K, 22 * K, 43 * K, 26 * K, 32 * K), 2.2), rv.massa((0, EX, z_(934)), (13 * K, 12 * K, 27 * K, 18 * K, 30 * K), 2.1)], EX, LB, z_(958), ceu=5 * K, solda=7)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.55) | (X > 940) & (Y > 226)); f = X < 975; t.cor(VE, f & poli(a, Y, [(-1, 180), (13, 180), (9, 204), (-1, 226)])); t.cor(CO, f & (Y < 222) & (linha(a, Y, [(13.4, 180), (9.4, 204), (0, 227)], 1.2))); t.cor(CRE, (X < 950) & linha(a, Y, [(3, 236), (12, 226), (24, 222)], .9)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 948)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (989, 984, 975, 965, 955, 946, 938, 931, 925, 921, 918, 916.6)], 3.8); m.pecas[-1]['P'][0] = p(0, 990, 210); m.pecas[-1]['espelho'] = True
def larg_(z, y, ZS=np.linspace(Kr.zboca - 8 * K, Kr.ponta() - 1e-4, 40), YS=np.linspace(LB - 30 * K, LB + 2 * K, 48)):      # meia largura do cranio em cada altura: separa a parede de dentro da de fora
    if not hasattr(larg_, 'T'): larg_.T = np.array([np.interp(YS, f[::-1, 1], f[::-1, 0], left=0) for f in (Kr.fatia(q)[120:] for q in ZS)])
    i, j = np.clip((z - ZS[0]) / (ZS[1] - ZS[0]), 0, 38.99), np.clip((y - YS[0]) / (YS[1] - YS[0]), 0, 46.99); a, b = i.astype(int), j.astype(int); f, g = i - a, j - b; T = larg_.T; return (T[a, b] * (1 - g) + T[a, b + 1] * g) * (1 - f) + (T[a + 1, b] * (1 - g) + T[a + 1, b + 1] * g) * f
def queixo(t): X = R.X(t.z); t.cor(CR); t.cor(CRE, t.n[..., 1] < -.3); d = (t.u < .36) & ((t.n[..., 1] > .35) | (abs(t.x) < .955 * larg_(t.z, t.y))) & (t.z < Kr.zl - 1.6 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 8 * K) & (X < 950)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (960, 953, 945, 936, 928, 922)], 2.6, fundo=11 * K); dente = dupla('fffaf0', 'd8c4a4')
mc('queixo', [(0, 938, 243, 8), (0, 932, 251, 6), (0, 929, 261, 0)], creme, .8, False, 7)
for a, X, r, y in ((6.5, 924, 2.3, 243.5), (11, 938, 1.9, 241)): m.tubo('cabeca', [(*p(a, X, 234), r * K, r * K), (*p(a, X - .4, y), 0, 0)], dente, 6, par=True, tampa=False)
for q, c, h in (([(4, 924, 220, 5), (14, 929, 207, 7), (27, 944, 199, 7), (39, 968, 194, 0)], creme, .7), ([(11, 948, 190, 8), (13, 962, 176, 7), (15, 977, 160, 0)], creme, .6), ([(18, 954, 196, 9), (25, 966, 186, 7), (32, 982, 175, 0)], creme, .6), ([(23, 956, 210, 10), (32, 970, 203, 8), (42, 990, 194, 0)], creme, .6), ([(23, 952, 222, 11), (33, 966, 220, 9), (45, 990, 219, 0)], creme, .6), ([(18, 952, 232, 8), (27, 964, 238, 6), (34, 978, 245, 0)], creme, .6), ([(20, 984, 236, 10), (24, 1000, 246, 9), (26, 1020, 256, 0)], vinho, .6), ([(12, 978, 244, 9), (14, 992, 256, 7), (15, 1002, 268, 0)], verde, .6)): mc('cabeca', q, c, h)
# ---- rabo trancado e ponta em losango
BR = SV([(0, 1200, 270), (0, 1222, 279), (0, 1246, 286), (0, 1268, 283), (0, 1281, 268), (0, 1281, 248)], 3); M.tranca('cauda1', BR, 7.4, (nov, vinho), 9); M.tranca('cauda2', SV([(0, 1281, 248), (0, 1270, 235), (0, 1250, 227), (0, 1233, 219)], 3), 7., (nov, vinho), 6); M.no('cauda3', (0, 1231, 213), (0, 1, .1), 8.4, nov, False, 3, .66)
D = lambda X, Y: ((X - 1248) * .62, X, Y); mix = lambda a, b, f: tuple(np.array(a) * (1 - f) + np.array(b) * f)
def los(t): t.cor(RO); t.cor(ROE, t.c > .93); q = t.beira > 5.6 * K; z = .09 * abs(((t.c * 2) % 1) * 2 - 1); t.cor(CR, q); t.cor(VE, q & (t.r > .30 + z) & (t.r < .56 + z)); return t.img
chapa(m, 'cauda3', [[p(*mix(a, b, c)) for c in (0, .25, .5, .75, 1)] for a, b in ((D(1226, 208), D(1238, 209)), (D(1225, 192), D(1262, 198)), (D(1234, 176), D(1284, 199)), (D(1250, 160), D(1288, 178)), (D(1274, 152), D(1294, 159)), (D(1300, 138), D(1301, 139)))], 4 * K, los, (.8, 0, .6), False, 2.8)
# ---- movimento
anima_quadrupede(m, 17, bote='mordida', nuca=.35, queda='barriga', marcha='passo', deitado={**par('braco', -46, 0, 12), **par('antebraco', -4), **par('mao', 50), **par('coxa', 46, 0, 14), **par('canela', -36), **par('pe', -10), 'cabeca': (6, 8, 4)}, mexe={'cauda1': (2, 6, 0), 'cauda2': (3, 7, 0), 'cauda3': (4, 8, 0)}, tempos=dict(espera=3., andar=1.3, ataque=1.35))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OC, NO = rv.pousa(m, cara, 17 * K, y_(216), 4 * K); print('olho', OC, NO); NO = uni(NO * V(.85, .4, 1.1)); OC = OC + NO * 1.2 * K; A, B, GIRO = 11 * K, 7.6 * K, 24
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'a45ce0', _CR[0], '1a1018', (-.018, .0012, .0024, .0034, .0040))
MED = rv.medidas('vesperalito', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(12 * K, 4), fim=round(z_(950), 4), k=.11, teto=round(LB + 5 * K, 4), pintada=0), iris=[[214, 170, 252], [164, 92, 224], [98, 46, 160]], longe=6.5); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14, .0050)
CARAS = rv.caras(dict(abre=1.5, bravo=1.2, pupila=.6, boca=0, sorriso=0), feliz=dict(boca=.4, bravo=0), animado=dict(boca=.8, bravo=.5), bravo=dict(boca=1.2, bravo=1.6), assustado=dict(abre=1.9, boca=.5, bravo=0), dormindo=dict(arco=.3), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=3))
