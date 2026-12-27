"""308 Grifarca, adulto: grifo azul e creme de armadura cobre, cristal-pipa lilas no peito com cruz e no verde-agua, asas de vareta com penas listradas, garras de aguia na frente e patas de leao atras, cauda com duas folhas. A arte mostra o rugido: o bico abre.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=850)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from vivo import *
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from voo import poli, molde
import rosto_vivo as rv
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
def anel_(o, a, b, r, cor, n=10, w=2.2, par=True): a, b = V(*p(*a)), V(*p(*b)); e = uni(b - a); m.tubo(o, [(*(a + e * h * K), q * K, q * K) for h, q in ((-w, r - 1.4), (-w * .5, r), (w * .5, r), (w, r - 1.4))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
def risco(u, v, L):
    """Traco de largura variavel: L = (u, v, meia largura)."""
    q = np.zeros(u.shape, bool)
    for (a, b, w), (c, d, z) in zip(L, L[1:]): s = np.clip(((u - a) * (c - a) + (v - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2 + 1e-9), 0, 1); q |= np.hypot(u - a - s * (c - a), v - b - s * (d - b)) < w + s * (z - w)
    return q
def tranca(o, Q, r, cores, n):
    """Rabo de corda: um fio por dentro e gomos inclinados que alternam de lado."""
    P = np.array([p(*q) for q in Q]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Tg = uni(np.gradient(P, axis=0)); h_ = s[-1] / n / K * .95; fio(m, o, [tuple(q) for q in P[::2]], r * .7 * K, cores[0], False, 6)
    for i in range(n):
        f = s[-1] * (i + .5) / n; c = np.array([np.interp(f, s, P[:, k]) for k in range(3)]); tg = uni(np.array([np.interp(f, s, Tg[:, k]) for k in range(3)])); e = 1 if i % 2 else -1; up = uni(np.cross(tg, V(1, 0, 0))); d = uni(tg + V(e * .55, 0, 0) + up * .25 * e); m.tubo(o, [(*(c + V(e * r * .33 * K, 0, 0) + d * h * h_ * K), q * r * K, q * r * K) for h, q in ((-1, 0), (-.55, .78), (0, 1), (.55, .78), (1, 0))], cores[i % 2], 7, (0, 1, 0), livre=True, tampa=False, tang=[tuple(d)] * 5)
def patao(osso, a, X0, X1, topo, w, cor, dedo, D=(-1, 0, 1)):
    """Pata grossa: calcanhar em X0, ponta em X1, dedos redondos de outra cor."""
    H = (0, 1, 0); L = X0 - X1; h = R.Y0 - topo; q = lambda a, f, y: p(a, X0 - L * f, R.Y0 - y); m.tubo(osso, [(*q(a, 0, h * .46), w * .68 * K, h * .44 * K), (*q(a, .24, h * .53), w * .93 * K, h * .53 * K), (*q(a, .54, h * .50), w * .96 * K, h * .50 * K), (*q(a, .76, h * .40), w * .85 * K, h * .38 * K)], cor, 12, H, True)
    for d in D: elip(m, osso, q(a + d * w * 1.28 / len(D) * 1.5, .74 - .04 * abs(d), h * .45), (w * 1.13 / len(D) * K, h * .45 * K, L * .27 * K), dedo, True, 10)
SV = lambda L, n=2: suave(np.array(L, float), n)
def lado(X, Y, f=0.):      # meia largura do corpo nesse ponto do perfil
    C = np.array(CP[::-1]); yt, yb, w = (np.interp(X, C[:, 0], C[:, i]) for i in (1, 3, 4)); v = np.clip((Y - (yt + yb) / 2) / ((yb - yt) / 2), -1, 1); return w * (1 - v * v) ** .45 + f
def pano_(o, T_, M_, B_, ol, pinta, verso, par=True, esp=4, dens=1.6):
    """Pano em tres curvas: beira de cima, barriga e beira de baixo."""
    T_, M_, B_ = (np.array(q, float) for q in (T_, M_, B_)); G = [[p(*(a * (1 - r) ** 2 + (2 * c - (a + b) / 2) * 2 * r * (1 - r) + b * r * r)) for a, c, b in zip(T_, M_, B_)] for r in (0, .3, .55, .8, 1)]; chapa(m, o, G, esp * K, pinta, ol, par, dens); forro(m, o, np.array(G), ol, (esp + 1) * K, verso, par)
def membro(os_, L, J, pinta, d=1.5): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, pinta, d)
def garras(o, a, X, w, Y, r, cor, D=(-1, 0, 1)):
    for d in D: b, x = a + d * w, X + 2.4 * abs(d); m.tubo(o, [(*p(b, x + 1.7 * r, Y - 3.2 * r), r * K, r * K), (*p(b, x, Y - 2.9 * r), 1.1 * r * K, 1.15 * r * K), (*p(b, x - 1.2 * r, Y - 1.8 * r), .8 * r * K, .9 * r * K), (*p(b, x - 1.6 * r, Y), 0, 0)], cor, 7, (0, 1, 0), True, 1.2, tampa=False)
_AZ, _CR, _CO, _VD, _LI, _RX = ('2444b8', '17297e'), ('fbe8cc', 'd3b48e'), ('e88a52', 'b45c2e'), ('7cecb4', '44b482'), ('b884f4', '8250cc'), ('3e2e64', '281d44')
azul, creme, cobre, verd, lilas, roxo = (dupla(*c) for c in (_AZ, _CR, _CO, _VD, _LI, _RX)); AZ, AZE, CR, CRE, CO, COE, VD, VDE, LI, LIE, RX, RXE, TINTA, BOCA, GOELA, LING, LIC = map(c1, (*_AZ, *_CR, *_CO, *_VD, *_LI, *_RX, '120e26', '8c2c3a', '3c0e1a', 'e88490', 'd8b4ff'))
R = Regua(.0080, 1085, 476); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Grifarca', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1145, 355), p(0, 1060, 345), p(0, 1040, 288), p(32, 1050, 338), p(40, 1050, 386), p(40, 1045, 448), p(28, 1150, 352), p(38, 1164, 402), p(42, 1181, 446))
m.osso('asa', 'tronco', p(36, 1062, 302), True); m.osso('asa2', 'asa', p(66, 1142, 214), True); m.osso('cauda1', 'quadril', p(0, 1170, 344)); m.osso('cauda2', 'cauda1', p(0, 1206, 376)); m.osso('fita1', 'cauda2', p(0, 1240, 344))
CP = [(1178, 354, 1178, 354, 0), (1171, 336, 1173, 384, 25), (1150, 329, 1150, 398, 36), (1120, 326, 1118, 392, 38), (1090, 320, 1086, 394, 41), (1060, 306, 1056, 398, 43), (1032, 302, 1028, 394, 40), (1012, 312, 1010, 374, 28), (1002, 340, 1002, 340, 0)]
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AZ); t.cor(AZE, (t.n[..., 1] < -.35)); t.cor(CR, (X > 1134) & poli(X, Y, [(1134, 372), (1158, 340), (1176, 350), (1176, 390), (1150, 398)])); return t.img
corpo(m, R, [(*q[:4], q[4] * K) for q in CP], (2.2, 3.8), (90, 91), pele, 1.2)
# ---- pernas: garras de aguia na frente, patas de leao atras
def per(t): Y = R.Y(t.y); s = (t.n[..., 1] < -.5) | (t.n[..., 0] * np.sign(t.x) < -.5); t.cor(AZ); t.cor(AZE, s); q = (Y < 380) & (Y > 346) | (Y > 440); t.cor(CR, q); t.cor(CRE, q & s); return t.img
def pet(t): X, Y = R.X(t.z), R.Y(t.y); s = (t.n[..., 1] < -.5) | (t.n[..., 0] * np.sign(t.x) < -.5); t.cor(AZ); t.cor(AZE, s); q = poli(X, Y, [(1128, 372), (1140, 344), (1176, 352), (1186, 384), (1160, 408), (1158, 388)]); t.cor(CR, q); t.cor(CRE, q & s); return t.img
membro(('braco', 'antebraco', 'mao'), [(28, 1050, 326, 13, 24), (37, 1050, 350, 16, 22), (40, 1050, 376, 13.5, 16), (40, 1048, 402, 12, 13), (40, 1046, 428, 11.4, 12.4), (40, 1044, 448, 11.6, 12.6), (40, 1043, 460, 12, 13)], (386, 446), per, 1.3)
membro(('coxa', 'canela', 'pe'), [(22, 1148, 342, 13, 26), (31, 1150, 366, 18, 30), (36, 1156, 390, 16.4, 22), (39, 1168, 410, 12.6, 14.6), (41, 1177, 430, 11.4, 12.4), (42, 1181, 448, 12, 13), (42, 1180, 460, 12, 13)], (400, 446), pet, 1.3)
for dx, dz, g in ((-.62, .86, .84), (.02, 1., 1.), (.66, .84, .84), (.05, -1., .46)):
    d = uni(V(dx, 0, dz)); c = V(*p(40, 1042, 466)); q = lambda s, h, r: (*(c + d * s * g * K + V(0, h * K, 0)), r * K, r * K); m.tubo('mao', [q(0, 3, 9.4), q(14, 4, 8.8), q(26, 1, 7.6), q(35, .6, 7.8), q(41, -.4, 6)], creme, 7, (0, 1, 0), True, 1.2); m.tubo('mao', [q(36, 1.6, 6), q(45, 3, 5.8), q(54, .4, 4), q(61, -9, 0)], roxo, 6, (0, 1, 0), True, 1.2, tampa=False)
patao('pe', 43, 1206, 1148, 448, 24, roxo, creme)
def gre(t): r = t.r; t.cor(AZ); t.cor(AZE, t.c > .62); q = (r < .16) | ((r > .46) & (r < .58)) | (r > .88); t.cor(CO, q); t.cor(COE, q & (t.c > .62)); return t.img
cano(m, p, K, 'antebraco', (40, 1050, 384), (40, 1045, 442), ((-.10, 20, 10), (.10, 18, 4), (.30, 15.4, -2), (.52, 15.6, -4), (.72, 14, -1), (.90, 14.4, -5), (1.04, 16, -8)), (-160, 160), 3, gre, 13, 1.7); no_bola(m, 'antebraco', p(40, 1030, 413), 5.4 * K, *_VD, (0, 0, 1), True, .8)
cano(m, p, K, 'canela', (38, 1167, 406), (42, 1180, 444), ((-.16, 20, 10), (.12, 17, 4), (.40, 14.6, -2), (.62, 14.6, -4), (.90, 14.6, -5), (1.06, 16.4, -8)), (-160, 160), 3, gre, 13, 1.7); no_bola(m, 'canela', p(42, 1161, 431), 5 * K, *_VD, (0, 0, 1), True, .8)
# ---- peito: faixa creme em V, ombreiras, cristal e moldura
def fai(t): t.cor(CR); t.cor(CRE, (t.r > .66) & (t.c > .3)); t.cor(CO, t.r < .16); return t.img
pano_('tronco', [(0.01, 996, 366), (18, 1000, 354), (40, 1014, 342), (52, 1044, 344), (54, 1072, 350)], [(0.01, 998, 386), (20, 1000, 368), (46, 1012, 350), (60, 1044, 350), (60, 1074, 356)], [(0.01, 1010, 404), (22, 1010, 384), (48, 1018, 358), (64, 1046, 358), (62, 1080, 370)], (.6, 0, .8), fai, lambda t: t.cor(CRE).img, esp=3)
def omb(t): t.cor(AZ); t.cor(AZE, t.c > .6); q = (t.beira < 5 * K); t.cor(CO, q); t.cor(COE, q & (t.r > .9)); return t.img
pano_('tronco', [(26, 1010, 304), (33, 1034, 296), (35, 1064, 298), (30, 1092, 310)], [(46, 1006, 312), (56, 1032, 306), (58, 1066, 308), (48, 1096, 318)], [(44, 1004, 330), (66, 1030, 330), (72, 1066, 346), (54, 1100, 336)], (.8, .5, .2), omb, lambda t: t.cor(COE).img, esp=4)
CX = [(296, 0.5, 1003, 1003), (311, 14, 1004, 994), (327, 28, 1004, 983), (349, 14, 1003, 990), (372, .5, 998, 998)]
def cri(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(LI); t.cor(LIE, (t.x > 0) ^ (Y > 327)); t.cor(LIC, (t.x < 0) & (Y < 327)); t.cor(VD, (a < 1.7) | (abs(Y - 327) < 1.5)); return t.img
chapa(m, 'tronco', [[p(w * s, Xb + (Xf - Xb) * (1 - abs(s)), Y) for s in (-1, -.5, 0, .5, 1)] for Y, w, Xb, Xf in CX], 7 * K, cri, (0, 0, 1), False, 2.2); no_bola(m, 'tronco', p(0, 981, 327), 6 * K, *_VD, (0, 0, 1), False, .8)
fio(m, 'tronco', [p(*q) for q in SV([(20, 1000, 310), (31, 998, 316), (38, 1000, 327), (31, 998, 340), (22, 994, 352), (8, 990, 370), (.01, 989, 378)], 1)], 4 * K, cobre, True, 6); lamina(m, 'tronco', [(*p(0, X, Y), w * K) for X, Y, w in ((990, 366, .6), (988, 374, 7), (990, 382, 6), (996, 394, .4))], 4 * K, cobre, (0, 0, 1), 2 * K, False, 1.2)
fio(m, 'tronco', [p(*q) for q in ((22, 1002, 312), (28, 1006, 296), (36, 1022, 286), (42, 1044, 286), (42, 1062, 296))], 4.6 * K, cobre, True, 6); fio(m, 'tronco', [p(*q) for q in ((26, 994, 344), (40, 999, 337), (48, 1003, 322), (44, 1012, 302))], 2.4 * K, lilas, True, 6); no_bola(m, 'tronco', p(31, 992, 341), 4.6 * K, *_VD, (.3, 0, 1), True, .8)
CI = [(1070, 384), (1090, 366), (1112, 350), (1132, 338), (1148, 331), (1158, 346), (1170, 364)]; fio(m, 'tronco', [p(lado(X, Y, 2.) if Y > 332 else 24, X, Y - 1) for X, Y in CI[:4]], 3.2 * K, dupla('ecc488', 'b88c50'), True, 6); fio(m, 'quadril', [p(max(lado(X, Y, 2.), 22), X, Y - 1) for X, Y in CI[3:]], 3.2 * K, dupla('ecc488', 'b88c50'), True, 6)
# ---- asas: vareta creme com aneis cobre e penas listradas
vr = dupla('f6dcb0', 'c49c64'); TO = SV([(36, 1060, 302), (48, 1070, 286), (56, 1082, 268), (62, 1112, 238), (66, 1142, 214), (80, 1172, 200), (98, 1206, 196), (112, 1236, 202), (121, 1262, 214)], 1); BX = [(34, 1084, 322), (62, 1104, 326), (86, 1152, 376), (84, 1150, 312), (112, 1200, 340), (104, 1186, 276), (123, 1242, 290), (114, 1226, 240), (121, 1262, 215)]
BO = np.array(BX, float); n = 25; tt = np.linspace(0, 1, n); I = lambda Q: np.stack([np.interp(tt, np.linspace(0, 1, len(Q)), np.array(Q)[:, i]) for i in range(3)], -1); TT, BB = I(TO), I(BO); j = 12      # j = coluna da junta do meio
def pena(c0, c1_):
    def f(t): c = c0 + (c1_ - c0) * t.c; q = c * 8 - .9 * (1 - t.r) * (1 - c); s = q % 2; t.cor(AZ); t.cor(CR, (s < .95)); t.cor(CRE, (s < .95) & (s > .72)); t.cor(AZE, (s > 1.72)); return t.img
    return f
for o, a, b in (('asa', 0, j), ('asa2', j, n - 1)):
    G = [[p(*(TT[i] * (1 - r) + BB[i] * r + np.array([5 * np.sin(np.pi * r), 0, 0]))) for i in range(a, b + 1)] for r in (0, .33, .66, 1)]; f = pena(a / (n - 1), b / (n - 1)); chapa(m, o, G, 2.4 * K, f, (1, 0, .3), True, 1.5)
k = 4; fio(m, 'asa', [p(*q) for q in TO[:k + 1]], 4.6 * K, vr, True, 7); fio(m, 'asa2', [p(*q) for q in TO[k:]], np.linspace(4.6, 1.4, len(TO) - k) * K, vr, True, 7)
for o, i, r in (('asa', 2, 8), ('asa', 4, 8.6), ('asa2', 6, 7)): a, b = TO[i], TO[min(i + 1, len(TO) - 1)]; e = (b - a) / np.linalg.norm(b - a); anel_(o, a - e * 3, a + e * 3, r, cobre, 9, 4.4)
fio(m, 'asa', [p(56, 1082, 268), p(50, 1066, 284), p(44, 1050, 300)], 3 * K, vr, True, 6); no_bola(m, 'asa', p(43, 1058, 296), 6 * K, *_VD, (.7, 0, .7), True, .8)
# ---- cauda com nos e duas folhas
Q = SV([(0, 1168, 342), (0, 1182, 354), (0, 1194, 368), (0, 1208, 377), (0, 1224, 373), (0, 1235, 360), (0, 1240, 344)], 2); k = len(Q) // 2; fio(m, 'cauda1', [p(*q) for q in Q[:k + 1]], 6 * K, azul, False, 8); fio(m, 'cauda2', [p(*q) for q in Q[k:]], 5.6 * K, azul, False, 8)
anel_('cauda2', (0, 1203, 375), (0, 1210, 377), 8.4, verd, 10, 4, False); anel_('fita1', (0, 1239, 350), (0, 1240.6, 342), 8.4, verd, 10, 4, False)
def fol(t): t.cor(CR); t.cor(CRE, (t.r < .3) & (t.c > .5)); t.cor(AZ, (t.r > .34) & (t.c > .46)); return t.img
for q in ([(0, 1240, 344, 1), (-5, 1236, 320, 12), (-8, 1245, 296, 12), (-10, 1265, 267, .3)], [(0, 1241, 344, 1), (7, 1254, 328, 10), (11, 1268, 317, 9), (14, 1284, 303, .3)]): lamina(m, 'fita1', [(*p(*x[:3]), x[3] * K) for x in SV(q, 1)], 4 * K, fol, (.8, .3, .5), 3 * K, False, 1.6)
# ---- pescoco de penas e cabeca de aguia
def pes_(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.3); q = t.n[..., 2] < -.35; t.cor(AZ, q); t.cor(AZE, q & (t.n[..., 1] < -.3)); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1026, 246, 17, 18), (1032, 264, 19, 21), (1038, 282, 24, 27), (1042, 300, 29, 31), (1046, 318, 22, 24))], pes_, 12, livre=True, tampa=False, dens=1.4)
mc = lambda q, f=creme, h=.5, v=1, o='cabeca': mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, None, 6, 1.3, v)
for q in ([(0, 1008, 270, 10), (0, 1002, 284, 9), (0, 998, 304, 0)], [(11, 1012, 268, 10), (14, 1006, 284, 9), (14, 1003, 302, 0)], [(19, 1022, 266, 10), (24, 1020, 284, 9), (26, 1022, 306, 0)], [(20, 1034, 270, 11), (29, 1036, 288, 9), (33, 1042, 306, 0)]): mc(q)
for q in ([(0, 1042, 250, 11), (0, 1056, 262, 9), (0, 1074, 280, 0)], [(12, 1040, 258, 11), (18, 1054, 270, 9), (22, 1072, 290, 0)]): mc(q, azul)
LB = y_(259.4); Kr = rv.Cranio([rv.massa((0, y_(245), z_(1018)), (22.6 * K, 16 * K, 18 * K, 21 * K, 26 * K), 2.3), rv.massa((0, y_(254), z_(1002)), (9.6 * K, 9 * K, 10 * K, 17 * K, 24 * K), 1.9)], y_(254), LB, z_(1008), ceu=3.4 * K, solda=6); OV, KO = [], 60 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.55); t.cor(AZ, (X > 1018) & poli(X, Y, [(1018, 256), (1032, 248), (1046, 240), (1046, 262), (1032, 262)])); olho_solto(t, OV, KO, '2a90e4', '120e26'); t.cor(TINTA, (X > 996) & risco(a, Y, [(6, 246, .5), (12, 240.4, 1.8), (21, 235, .5)])); q = X < 998 - .10 * a + .3 * (Y - 252); t.cor(RX, q); t.cor(RXE, q & (t.n[..., 1] < -.25)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 1003)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1043, 1039, 1032, 1024, 1016, 1009, 1004, 999, 995, 991, 988)], 3.6); m.pecas[-1]['P'][0] = p(0, 1045, 245); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1012, 259))
def queixo(t): t.cor(RX); t.cor(RXE, t.n[..., 1] < -.35); d = (t.u < .297) & (t.z < Kr.zl - 1.2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 4.4 * K) & (R.X(t.z) < 1004)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1009, 1005, 1001, 997, 993)], 2.4, fundo=3 * K)
m.tubo('cabeca', [(*p(0, X, Y), w * K, h * K) for X, Y, w, h in ((997, 250, 7.6, 6), (990, 252, 6.4, 5.8), (985, 258, 4.4, 4.4), (983, 270, 0, 0))], roxo, 8, (0, 1, 0), livre=True, tampa=False, dens=1.4)
for q, f in (([(16, 1010, 238, 6), (22, 1014, 234, 5.4), (29, 1022, 229, 0)], creme), ([(19, 1014, 248, 7), (25, 1022, 249, 6), (31, 1034, 250, 0)], creme), ([(18, 1012, 256, 7), (24, 1018, 260, 6), (30, 1028, 264, 0)], creme), ([(17, 1028, 250, 8), (22, 1042, 250, 7), (25, 1062, 256, 0)], azul), ([(9, 1008, 232, 6), (12, 1014, 224, 5), (15, 1022, 214, 0)], creme), ([(0, 1000, 236, 6), (0, 1004, 227, 5), (0, 1012, 217, 0)], creme)): mc(q, f)
def cr1(t): t.cor(AZ); t.cor(AZE, t.c > .7); return t.img
def cr2(t): t.cor(AZ); t.cor(CR, (t.r > .30) & (t.c > .30) & (t.c < .30 + 1.6 * (t.r - .3)) & (t.r < .86)); return t.img
for q, f in (([(0, 1012, 234, 5), (0, 1026, 217, 9), (0, 1044, 207, 8), (0, 1069, 196, .3)], cr1), ([(0, 1022, 236, 6), (0, 1050, 224, 13), (0, 1078, 215, 13), (0, 1110, 193, .3)], cr2)): lamina(m, 'cabeca', [(*p(*x[:3]), x[3] * K) for x in SV(q, 1)], 7 * K, f, (1, 0, 0), 2 * K, False, 1.6)
for s in (1,): lamina(m, 'cabeca', [(*p(*x[:3]), x[3] * K) for x in SV([(5, 1020, 234, 5), (9, 1036, 222, 8), (12, 1054, 214, 7), (15, 1080, 200, .3)], 1)], 5 * K, cr1, (.9, .1, -.1), 2 * K, True, 1.4)
# ---- movimento: abre as asas, salta e crava as garras
bat = lambda z, y=0: {**par('asa', 0, y, z), **par('asa2', 0, 0, z * .35)}; ra = lambda f, a, b: float(np.clip((f - a) / b, 0, 1))
anima_quadrupede(m, 21, nuca=.6, bote='garra', queda='barriga', deitado={**par('braco', -62, 0, 16), **par('antebraco', -4), **par('mao', 60), **par('coxa', 56, 0, 18), **par('canela', 6), **par('pe', -56), 'cabeca': (4, 10, 5)}, marcha='passo', mexe={'asa': (0, 2, 4), 'asa2': (0, 2, 3), 'cauda1': (3, 5, 0), 'cauda2': (4, 7, 0), 'fita1': (5, 0, 5)}, extra=dict(vitoria=lambda f: bat(24 * np.sin(4 * np.pi * f)), ataque=lambda f: bat(32 * np.sin(np.pi * np.clip(f / .42, 0, 1)) - 24 * np.sin(np.pi * np.clip((f - .40) / .3, 0, 1))), dano=lambda f: bat(16 * np.sin(np.pi * f)), queda=lambda f: bat(-22 * ra(f, .4, .2))), tempos=dict(espera=2.6, andar=1.0, ataque=1.3))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 13 * K, y_(246.5), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.85, .3, 1))
MED = rv.medidas('grifarca', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(8 * K, 4), fim=round(z_(1006), 4), k=.08, teto=round(LB + 3.4 * K, 4), pintada=0), iris=[[130, 214, 255], [42, 144, 228], [16, 70, 150]], longe=5.4); MED['olho'] = plano(OV, 20)
CARAS = rv.caras(dict(abre=1.05, bravo=1.1, pupila=.5, boca=0, sorriso=0), feliz=dict(boca=.3, bravo=.2), animado=dict(abre=1.3, boca=.7, bravo=.4), bravo=dict(boca=1., bravo=1.6), assustado=dict(abre=1.6, bravo=0, boca=.4), dormindo=dict(boca=0, arco=.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
