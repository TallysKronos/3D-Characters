"""252 Canticripta, adulta: louva-a-deus roxo-escuro de armadura creme e cobre, cristal lilas com estrela verde no peito, olhos magenta, foices de papel com raio verde, quatro asas de vitral, quatro pernas de garra e cauda de corda com folha. A arte so tem mandibulas: boca nao abre.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=820). As costas da ficha mostram cinco pernas; as outras vistas, quatro: ficou com quatro."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from canino_vivo import corpo, perna
from voo import poli, molde, anima_voa
import rosto_vivo as rv
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
_ES, _RX, _CR, _CB, _VD, _LL = ('35234f', '20133a'), ('7a1f86', '4c0f58'), ('fdebcb', 'd8b48e'), ('f0965a', 'b85c30'), ('2fc06a', '1c8248'), ('cf8cf2', 'a65fd0')
escuro, roxo, creme, cobre, verde, lilas = (dupla(*c) for c in (_ES, _RX, _CR, _CB, _VD, _LL)); ES, ESE, RX, RXE, CR, CRE, CB, CBE, VD, VDE, LL, LLE = map(c1, (*_ES, *_RX, *_CR, *_CB, *_VD, *_LL))
R = Regua(.0055, 1090, 465); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Canticripta', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
quadrupede(m, p(0, 1150, 340), p(0, 1060, 340), p(0, 984, 246), p(34, 998, 350), p(52, 992, 388), p(69, 982, 442), p(36, 1152, 350), p(52, 1163, 390), p(59, 1179, 442))
m.osso('garra', 'tronco', p(25, 991, 298), True); m.osso('garra2', 'garra', p(46, 976, 291), True); m.osso('foice', 'garra2', p(48, 961, 214), True); m.osso('asa', 'tronco', p(14, 1040, 302), True); m.osso('asa2', 'tronco', p(17, 1078, 312), True); m.osso('antena', 'cabeca', p(9, 982, 210), True); m.osso('cauda1', 'quadril', p(0, 1214, 355)); m.osso('cauda2', 'cauda1', p(0, 1219, 291))
def tira(o, F, D, pinta=None, par=True, esp=2.4, olha=(.2, 0, 1), meio=1.5, dens=1.7, n=1):
    """Placa de armadura entre duas linhas: F = beira de fora (cobre), D = de dentro."""
    F, D = (SV(q, n) if n > 1 else np.array(q, float) for q in (F, D)); o_ = uni(V(*olha)); return chapa(m, o, [[V(*p(*(a * (1 - r) + b * r))) + o_ * meio * K * np.sin(np.pi * r) for a, b in zip(F, D)] for r in (0, .3, .65, 1)], esp * K, pinta or armad, olha, par, dens)
def armad(t): t.cor(CR); t.cor(CB, t.r < .32); t.cor(CBE, t.r < .10); t.cor(CRE, t.r > .82); return t.img
def anel_(o, a, X, Y, r, d=(0, 1, 0), cor=None, n=9, par=True):
    e = uni(V(*d)); c = V(*p(a, X, Y))
    for h in (-2.6, 2.6): m.tubo(o, [(*(c + e * (h + s) * K), q * K, q * K) for s, q in ((-2.2, r - 1.6), (-1, r), (1, r), (2.2, r - 1.6))], cor or verde, n, (0, 0, 1) if abs(e[2]) < .8 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
# ---- abdome com setas creme
def abd(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(ES); t.cor(ESE, t.n[..., 1] < -.35); s = X + .95 * abs(Y - 347)
    for x0, w in ((1072, 5.5), (1103, 5.5), (1132, 5), (1158, 4.5), (1180, 4), (1198, 3)): q = (abs(s - x0) < w) & (X > 1006); t.cor(CR, q); t.cor(CRE, q & (Y > 352))
    return t.img
corpo(m, R, [(1222, 354, 1222, 354, 0), (1206, 347, 1207, 362, 9 * K), (1180, 336, 1181, 371, 23 * K), (1145, 323, 1145, 379, 37 * K), (1102, 312, 1102, 384, 46 * K), (1060, 305, 1058, 384, 46 * K), (1026, 301, 1022, 374, 37 * K), (1002, 308, 1000, 362, 25 * K), (990, 334, 990, 334, 0)], (2.4, 3.6), (90, 91), abd, 1.6)
# ---- torax em pe, pescoco e armadura
def torax(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(ES); t.cor(ESE, t.n[..., 2] < -.2); t.cor(CB, (abs(a - 15 - .16 * (Y - 290)) < 1.5) & (t.n[..., 2] > 0) & (Y > 296) & (Y < 322)); return t.img
m.tubo('tronco', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((248, 985, 11, 11), (262, 987, 17, 14), (278, 990, 24, 18), (298, 994, 28, 21), (318, 998, 27, 22), (338, 1000, 24, 21), (356, 1000, 15, 14), (370, 998, 0, 0))], torax, 14, livre=True, dens=1.6)
m.tubo('cabeca', [(*p(0, X, Y), a * K, a * K) for Y, X, a in ((256, 986, 8.5), (244, 984, 8), (232, 982, 8))], roxo, 10, livre=True, tampa=False)
tira('tronco', [(8, 973, 246), (32, 984, 250), (25, 978, 266), (28, 976, 284)], [(5, 971, 254), (19, 974, 256), (15, 969, 268), (19, 968, 288)]); tira('tronco', [(10, 1002, 244), (32, 984, 250), (27, 1004, 268), (24, 1012, 288)], [(7, 1002, 254), (22, 992, 256), (19, 1006, 270), (15, 1012, 290)], olha=(.4, 0, -1))
tira('tronco', [(39, 984, 310), (33, 978, 328), (18, 971, 350), (0, 967, 374)], [(27, 970, 308), (22, 967, 320), (11, 964, 338), (0, 962, 354)]); tira('tronco', [(41, 1006, 318), (56, 1012, 338), (36, 1000, 354), (12, 986, 368)], [(34, 994, 326), (40, 1002, 338), (28, 991, 348), (9, 981, 359)], olha=(.7, 0, .7))
for X, Y, a in ((1030, 296, 20), (1052, 299, 24)): tira('tronco', [(0, X + 10, Y - 6), (a * .6, X + 4, Y - 3), (a + 12, X - 4, Y + 16)], [(0, X - 4, Y - 3), (a * .6, X - 8, Y + 2), (a + 8, X - 14, Y + 20)], olha=(.3, 1, 0), par=True)
def cristal(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(LL); t.cor(LLE, (Y > 286) & (a > 3 + .22 * (346 - Y)) | (Y < 284) & (a > .62 * (Y - 260))); d = abs(Y - 284); t.cor(VD, (a < 2.2 * np.clip(1 - np.where(Y > 284, d / 58, d / 22), 0, 1)) | (d < 2.4 * np.clip(1 - a / 23, 0, 1)) | (a + d < 6.4)); t.cor(VDE, (a + d < 6.4) & (np.minimum(abs((a + d) - 3.2), abs(a - d)) < .7)); return t.img
chapa(m, 'tronco', [[p(w * s, 963 + 5 * abs(s) + dx, Y) for s in (-1, -.5, 0, .5, 1)] for Y, w, dx in ((259, 1, 5), (272, 13, 2), (284, 23, 0), (300, 18, 0), (318, 14.5, 0), (321, 11.5, 0), (347, 1, 1))], 4 * K, cristal, (0, 0, 1), False, 3.)
tira('tronco', [(25, 972, 273), (32, 972, 285), (26, 969, 303)], [(19, 963, 277), (24.5, 963, 285), (20, 963, 300)], cobre); elip(m, 'tronco', p(28, 975, 291), (6 * K, 2.6 * K, 5 * K), verde, True, 8); elip(m, 'tronco', p(28, 975, 297), (6 * K, 2.6 * K, 5 * K), verde, True, 8); tira('tronco', [(9, 966, 336), (8, 964, 346), (0, 963, 358)], [(5, 961, 338), (4, 960, 345), (0, 959, 350)], cobre)
# ---- cabeca triangular
def cara(t): t.cor(ES); t.cor(ESE, t.n[..., 1] < -.4); return t.img
molde(m, 'cabeca', [[p(20 * np.sin(l) * np.sin(v), 981 - 21 * np.cos(l), 225 - 17 * np.sin(l) * np.cos(v)) for v in np.radians(np.linspace(0, 180, 11))] for l in np.radians([179.9, 150, 120, 95, 70, 45, 22, .1])], cara, 2.4); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
NO = uni(V(.62, .02, .80)); OB = V(*p(18, 974, 223)); m.tubo('cabeca', [(*(OB + NO * h * K), r * 1.28 * K, r * K) for h, r in ((-9, 0), (-6, 8.5), (0, 11.5), (4, 11), (6.6, 8.6), (6.9, 0))], lambda t: t.cor(c1('9c1478')).img, 14, (0, 1, 0), True, tampa=False, tang=[tuple(NO)] * 6)
tira('cabeca', [(33, 985, 198), (22, 968, 208), (10, 958, 220), (0, 954, 226)], [(26, 978, 211), (17, 963, 219), (7, 956, 231), (0, 951, 246)], olha=(.3, .3, 1)); chapa(m, 'cabeca', [[p(w * s, X + 2 * abs(s), Y) for s in (-1, 0, 1)] for Y, w, X in ((204, 1, 966), (214, 5, 959), (226, 7, 954), (238, 6, 951), (250, 1, 951))], 3 * K, lambda t: (t.cor(CR), t.cor(CRE, abs(t.c - .5) > .36), t.img)[-1], (0, 0, 1), False, 2.4)
lamina(m, 'cabeca', [(*p(0, 976, 216), 9 * K), (*p(0, 975, 206), 7 * K), (*p(0, 978, 196), .5 * K)], 5 * K, escuro, (0, 0, 1), 2 * K, False, 1.6)
fio(m, 'cabeca', [p(*q) for q in SV([(6, 957, 241), (10, 952, 246), (10.5, 949, 252), (8, 948, 258), (5, 948, 261)])], np.linspace(2.6, .5, 9) * K, creme, True, 7)
AN = SV([(9, 982, 212), (13, 990, 188), (15, 996, 170), (22, 1008, 150), (36, 1026, 137), (50, 1044, 136), (60, 1056, 145), (65, 1064, 160)]); fio(m, 'antena', [p(*q) for q in AN], np.linspace(2.1, .7, len(AN)) * K, creme, True, 6); anel_('antena', 14.5, 995, 172, 4.6, V(*p(*AN[5])) - V(*p(*AN[3])))
# ---- bracos de louva-a-deus
def br(o, L, cor=None): fio(m, o, [p(*q) for q in SV(L)], 8.4 * K, cor or roxo, True, 10)
br('garra', [(20, 994, 299), (33, 985, 301), (46, 976, 292)]); br('garra2', [(45, 978, 296), (47, 971, 274), (48, 966, 248), (48, 962, 218)]); elip(m, 'garra', p(27, 990, 299), (12 * K, 13 * K, 13 * K), escuro, True, 10); elip(m, 'garra2', p(46, 976, 293), (10.5 * K, 10.5 * K, 10.5 * K), roxo, True, 10); anel_('garra', 37, 982, 300, 10, V(*p(46, 976, 292)) - V(*p(30, 988, 301)), cobre)
tira('garra2', [(38, 960, 280), (32, 962, 262), (38, 956, 240), (42, 952, 226)], [(46, 960, 288), (43, 957, 264), (48, 952, 244), (50, 950, 230)], olha=(-.3, 0, 1)); tira('garra2', [(60, 984, 286), (62, 978, 262), (58, 972, 238)], [(50, 966, 282), (52, 960, 260), (53, 956, 240)], olha=(.8, 0, .6))
def foi(t):
    t.cor(CR); t.cor(CRE, t.r < .26); z = .56 + .13 * (abs(((t.c * 3.6) % 1) * 2 - 1) * 2 - 1); t.cor(VD, (abs(t.r - z) < .085) & (t.c > .10) & (t.c < .86)); t.cor(CB, t.r > .93); return t.img
I_, F_ = SV([(40, 949, 214), (45, 946, 238), (51, 944, 270), (61, 940, 310), (71.5, 938, 360)], 3), SV([(66, 971, 204), (83, 976, 228), (91, 974, 264), (86, 962, 314), (73, 939, 360)], 3)
GF = chapa(m, 'foice', [[p(*(a * (1 - r) + b * r + V(3, -6, 0) * np.sin(np.pi * r) * np.sin(np.pi * min(1, .1 + i / 12)))) for i, (a, b) in enumerate(zip(I_, F_))] for r in (0, .25, .5, .75, 1)], 5 * K, foi, (.3, 0, 1), True, 2.)
def capa_(t): t.cor(CB); t.cor(CBE, t.r > .75); t.cor(CR, (t.r > .30) & (t.r < .55)); return t.img
tira('foice', [(33, 964, 206), (47, 962, 194), (64, 968, 200), (76, 976, 222)], [(37, 951, 220), (48, 947, 214), (60, 951, 220), (68, 960, 238)], capa_, meio=5, olha=(.1, .5, 1), n=2); tira('foice', [(33, 964, 206), (47, 962, 194), (64, 968, 200), (76, 976, 222)], [(38, 978, 222), (49, 980, 214), (62, 984, 220), (72, 984, 238)], cobre, meio=4, olha=(.2, .5, -1), n=2)
# ---- quatro pernas de inseto com garras de tres dedos
def pata(o, a, X, Y0=465):
    elip(m, o, p(a, X, 455), (9 * K, 7 * K, 9.5 * K), cobre, True, 10)
    for g, L in ((-42, 1.), (0, 1.1), (42, 1.), (180, .7)):
        s, c = np.sin(np.radians(g)), np.cos(np.radians(g)); q = lambda d, Y: p(a + s * d * L, X - c * d * L, Y); m.tubo(o, [(*q(d, Y), w * K, h * K) for d, Y, w, h in ((3, 455, 4, 4), (12, 455, 6, 5.6), (20, 458, 5, 4.6), (34, 464.6, 0, 0))], creme, 7, (0, 1, 0), True, tampa=False)
def per(t): Y = R.Y(t.y); t.cor(RX); t.cor(RXE, t.n[..., 0] * np.sign(t.x) < -.4); q = (Y > 394) & (Y < 430 + 6 * t.n[..., 2]); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 0] * np.sign(t.x) < -.2)); t.cor(CB, abs(Y - 394.5) < 2); return t.img
def membro(os_, L, J):
    perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, per, 1.6, 10); I = lambda Y: [np.interp(Y, [q[2] for q in L], [q[i] for q in L]) for i in (0, 1)]
    for o, Y, r in ((os_[1], 388, 11), (os_[2], 444, 8.6)): a, X = I(Y); b, Z_ = I(Y + 6); anel_(o, a, X, Y, r, V(*p(b, Z_, Y + 6)) - V(*p(a, X, Y)))
membro(('braco', 'antebraco', 'mao'), [(26, 1000, 342, 12, 13), (38, 997, 350, 14, 14), (47, 993, 364, 11.5, 12), (52, 992, 382, 8.6, 9), (56, 991, 398, 11, 12), (62, 987, 418, 9, 9.6), (68, 983, 436, 6.4, 7), (71, 981, 452, 7, 8)], (386, 440)); pata('mao', 72, 980)
membro(('coxa', 'canela', 'pe'), [(27, 1150, 342, 15, 17), (38, 1155, 352, 15, 16), (47, 1160, 367, 11.5, 12), (52, 1163, 384, 8.6, 9), (54, 1167, 400, 11, 12), (57, 1173, 420, 9, 9.6), (59, 1178, 438, 6.4, 7), (60, 1180, 452, 7, 8)], (388, 440)); pata('pe', 60, 1179)
tira('braco', [(24, 984, 330), (46, 976, 322), (64, 984, 348), (70, 994, 378)], [(30, 978, 348), (45, 971, 342), (54, 976, 358), (62, 986, 376)], meio=4, olha=(.4, .2, 1)); tira('coxa', [(26, 1132, 334), (48, 1140, 326), (66, 1154, 350), (72, 1168, 380)], [(33, 1132, 354), (47, 1138, 346), (57, 1146, 362), (64, 1158, 380)], meio=4, olha=(1, .2, .4))
# ---- asas: beira creme em degraus, membrana verde e gomos creme
def asa_(t):
    c, r = t.c, t.r; t.cor(VD); t.cor(ES, (c > .80 + .25 * (1 - r)) | (r > .93)); t.cor(CB, (r > .885) & (r <= .93) & (c < .84))
    for i in range(4): u = c - .22 * (r - .5) - (.17 + .18 * i); q = (u / .082) ** 2 + ((r - .56) / .30) ** 2; t.cor(CBE, q < 1.18); t.cor(CR, q < 1)
    t.cor(CR, r < .19); t.cor(CB, (r >= .15) & (r < .19)); t.cor(CRE, (r < .05)); return t.img
def aza(o, L, T, a0, a1):      # linhas retas, para a beira ficar em degraus
    lin = lambda Q: np.array([[np.interp(x, range(len(Q)), np.array(Q, float)[:, i]) for i in (0, 1)] for x in np.linspace(0, len(Q) - 1, 2 * len(Q) - 1)]); L, T = lin(L), lin(T); n = len(L); s = np.linspace(0, 1, n); al = lambda i, r: (a0 + 10 * r) * (1 - s[i]) + a1 * s[i] ** .8 + 26 * r * np.sin(np.pi * s[i]) ** .8
    G = [[p(al(i, r), *(L[i] * (1 - r) + T[i] * r + V(0, 0, 0)[:2])) for i in range(n)] for r in (0, .16, .5, .8, 1)]; H = chapa(m, o, G, 2.4 * K, asa_, (.8, .2, .5), True, 1.9); forro(m, o, H, (.8, .2, .5), 6.5 * K, asa_, True, 1.4)
aza('asa', [(1030, 300), (1034, 266), (1050, 238), (1054, 216), (1070, 204), (1074, 193), (1117, 168)], [(1046, 306), (1064, 298), (1080, 284), (1086, 266), (1106, 246), (1110, 218), (1119, 170)], 11, 72); aza('asa2', [(1066, 309), (1082, 272), (1106, 244), (1112, 218), (1138, 204), (1146, 185), (1202, 164)], [(1092, 318), (1116, 308), (1140, 297), (1148, 278), (1170, 262), (1186, 236), (1204, 166)], 21, 98)
# ---- cauda de corda e folha
ct = lambda t: (t.cor(ES), t.cor(CB, abs(t.v * 6 % 1 - .5) < .10), t.img)[-1]
CU = SV([(0, 1214, 355), (0, 1236, 351), (0, 1250, 338), (0, 1252, 320), (0, 1238, 307), (0, 1222, 298), (0, 1218, 288)]); fio(m, 'cauda1', [p(*q) for q in CU], 4.4 * K, ct, False, 8)
for i, c in ((0, cobre), (3, verde), (7, verde), (11, verde)): j = min(i + 1, len(CU) - 1); anel_('cauda1', 0, *CU[i][1:], 7.4, V(*p(*CU[j])) - V(*p(*CU[j - 1])), c, par=False)
def fol(t): t.cor(CR); t.cor(CRE, t.r > .8); z = .42 + .12 * (abs(((t.c * 3) % 1) * 2 - 1) * 2 - 1); t.cor(VD, (abs(t.r - z) < .10) & (t.c > .12) & (t.c < .92)); return t.img
FL, FT_ = np.array([(1217, 290), (1224, 268), (1238, 248), (1258, 232), (1284, 216)], float), np.array([(1224, 296), (1262, 289), (1265, 274), (1286, 258), (1286, 218)], float); chapa(m, 'cauda2', [[p((-14 + 28 * r) * np.sin(np.pi * min(1, .15 + i / 5)), *(a * (1 - r) + b * r)) for i, (a, b) in enumerate(zip(FL, FT_))] for r in (0, .33, .67, 1)], 3 * K, fol, (1, 0, 0), False, 2.)
# ---- movimento: ergue as foices, abre as asas e corta
def corta(Z, pn, P):
    f_ = lambda g, g2, f: {**par('garra', g), **par('garra2', g2), **par('foice', f)}; w = lambda z: {**par('asa', 0, -z * .6, z), **par('asa2', 0, -z * .6, z)}
    arma = {**P((.05, 0, .06, 0), None, (.05, 0, .05, 0)), 'pos': (0, 0, -.12), 'baixa': .16, 'quadril': (-6, 0, 0), 'tronco': (-10, 0, 0), 'cabeca': (10, 0, 0), **f_(-34, -30, -36), **w(-20)}; bate = {**P((.08, 0, .24, 0), None, (.05, 0, -.10, 0)), 'pos': (0, 0, .10), 'leva': .08, 'baixa': .24, 'quadril': (7, 0, 0), 'tronco': (12, 0, 0), 'cabeca': (-14, 0, 0), **f_(38, 34, 8), **w(14)}
    return cena((0, Z), (.24, arma), (.36, {**arma, 'tronco': (-13, 0, 0), **f_(-40, -34, -42)}), (.45, bate, 'cai'), (.53, {**bate, **f_(24, 14, -20), 'tronco': (6, 0, 0)}, 'bate'), (.61, {**bate, **f_(42, 38, 10)}, 'cai'), (.74, bate), (1, Z))
cai_ = lambda f: float(np.clip((f - .25) / .4, 0, 1))
anima_quadrupede(m, 17, nuca=.5, queda='barriga', marcha='passo', deitado={**par('braco', -10, 0, 34), **par('antebraco', 0, 0, 30), **par('mao', 6, 0, -40), **par('coxa', 14, 0, 34), **par('canela', 0, 0, 30), **par('pe', 0, 0, -40), 'cabeca': (10, 8, 6)}, mexe={'antena': (4, 0, 4), 'cauda1': (0, 8, 0), 'cauda2': (0, 10, 0), 'garra': (3, 0, 1), 'foice': (4, 0, 0), 'asa': (0, 5, 3), 'asa2': (0, 5, 3)}, extra=dict(vitoria=lambda f: {**par('garra', -30 - 8 * S(f, 2)), **par('foice', -20 - 14 * S(f, 2)), **par('asa', 0, 0, -12 * abs(S(f, 2))), **par('asa2', 0, 0, -12 * abs(S(f, 2)))}, queda=lambda f: {**par('garra', 30 * cai_(f), 0, 26 * cai_(f)), **par('garra2', 34 * cai_(f)), **par('foice', -22 * cai_(f)), **par('asa', 0, 0, -26 * cai_(f)), **par('asa2', 0, 0, -26 * cai_(f))}), cenas=dict(ataque=corta), tempos=dict(espera=2.6, andar=1., ataque=1.4))
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 24, 13 * K, 9.6 * K; OC = OB + NO * 7 * K
pinta, KO, OLHO = amendoa(m, 'cabeca', OC, NO, A, B, GIRO, 'ee2ea8', '6a1268', '1a0a20', (-.022, .0015, .0028, .0042, .0050), oval=True)
MED = rv.medidas('canticripta', OC, NO, KO, iris=[[255, 120, 214], [236, 40, 168], [160, 14, 122]], longe=5.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14, .003, oval=True)
CARAS = rv.caras(dict(abre=1.9, bravo=.5, pupila=.25, boca=0, sorriso=0), bravo=dict(bravo=1.1), feliz=dict(arco=.7), dormindo=dict(arco=.3), animado=dict(pupila=.4), triste=dict(pupila=.4))
for q in CARAS.values(): q['boca'] = 0      # so mandibulas
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
