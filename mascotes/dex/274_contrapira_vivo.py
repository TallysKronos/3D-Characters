"""274 Contrapira, crianca: bicho de fogo com capa de casca queimada, cratera no lombo de onde sai um galho creme com chama vermelha amarrada em verde, rosto de gato escuro, sobrancelhas vermelhas, crista creme em V, bracinhos de tres garras e quatro pernas com os pes virados para tras (como o Curupira).
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=701). A chama vai na diagonal: a ficha a mostra larga na frente e no perfil."""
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
_ES, _CA, _VM, _CR, _VD = ('58332f', '3a1f1e'), ('9a4a36', '6c2e24'), ('d62c38', '90142a'), ('fde0b8', 'dcae88'), ('82ae2c', '557a18')
esc, capa_, verm, creme, verde = (dupla(*c) for c in (_ES, _CA, _VM, _CR, _VD)); ES, ESE, CA, CAE, VM, VME, CR, CRE, VD, VDE, SAL, TINTA, DEN, LING = map(c1, (*_ES, *_CA, *_VM, *_CR, *_VD, 'f0a27e', '1c0e0e', '7a1424', 'f07088'))
R = Regua(.0031, 1040, 508); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Contrapira', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
quadrupede(m, p(0, 1115, 385), p(0, 1005, 385), p(0, 962, 384), p(60, 1006, 405), p(74, 996, 455), p(74, 968, 488), p(52, 1122, 400), p(66, 1162, 446), p(64, 1152, 488))
m.osso('queixo', 'cabeca', p(0, 926, 408)); m.osso('garra', 'tronco', p(26, 940, 412), True); m.osso('chama', 'tronco', p(0, 962, 286)); m.osso('fita1', 'chama', p(82, 1170, 118)); m.osso('fita2', 'chama', p(82, 1168, 122))
linha = lambda a, Y, a0, Y0, a1, Y1: abs((a - a0) * (Y1 - Y0) - (Y - Y0) * (a1 - a0)) / np.hypot(a1 - a0, Y1 - Y0)
def bola(o, c, r, cor, par=False, n=10):
    q = np.radians([-90, -60, -25, 25, 60, 90]); m.tubo(o, [(c[0], c[1] + r * np.sin(g), c[2], r * np.cos(g) * (abs(g) < 1.5), r * np.cos(g) * (abs(g) < 1.5)) for g in q], cor, n, (0, 0, 1), par, livre=not par, tampa=False, tang=[(0, 1, 0)] * 6)
def anel_(o, a, b, r, cor, n=10, w=2.2, par=True): a, b = V(*p(*a)), V(*p(*b)); e = uni(b - a); m.tubo(o, [(*(a + e * h * K), q * K, q * K) for h, q in ((-w, r - 1.4), (-w * .5, r), (w * .5, r), (w, r - 1.4))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
# ---- corpo por baixo da capa
corpo(m, R, [(1156, 396, 1156, 396, 0), (1146, 376, 1146, 420, 36 * K), (1115, 345, 1115, 438, 60 * K), (1060, 335, 1060, 442, 64 * K), (1000, 335, 1000, 438, 60 * K), (955, 350, 955, 430, 46 * K), (930, 370, 934, 418, 26 * K), (926, 394, 926, 394, 0)], (2., 3.4), (30, 31), lambda t: (t.cor(ES), t.cor(ESE, t.n[..., 1] < -.3), t.img)[-1], 1.4)
# ---- capa de casca: niveis de cima para baixo, com barra em pontas
NC = [(281, 936, 1016, 42), (292, 928, 1078, 66), (304, 922, 1085, 81), (328, 916, 1100, 87), (350, 919, 1146, 101), (376, 928, 1168, 113)]; ng = 33; GA = np.linspace(-np.pi, np.pi, ng)
def nivel(Y, f, b, w, g, dy=0.): e = .82; s, c = np.sin(g), np.cos(g); return p(w * np.sign(s) * abs(s) ** e, (f + b) / 2 - (b - f) / 2 * np.sign(c) * abs(c) ** e, Y + dy)
PT = [0, 28, 46, 66, 90, 112, 134, 158, 180]; YP = [400, 396, 430, 398, 438, 400, 434, 392, 382]; WP = [0, 2, 8, 2, 12, 3, 12, 18, 40]      # pontas da barra: angulo, altura e quanto sai
def barra(g): d = abs(np.degrees(g)); return float(np.interp(d, PT, YP)), float(np.interp(d, PT, WP))
def topo_(g): d = abs(np.degrees(g)); return float(np.interp(d, (0, 30, 60, 90, 115, 140, 160, 180), (20, 14, 3, -3, 4, 13, 7, 14)))      # boca da cratera: baixa na frente, em bicos nos lados
def casca(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CA); t.cor(CAE, (t.n[..., 1] < -.12) | (Y > 396)); t.cor(CAE, (abs(X - 1012) < 1.2) & (Y < 320) & (a > 30) | (abs(X - 1068) < 1.2) & (Y < 318) & (a > 30)); gr = np.degrees(np.arctan2(a / 66, (976 - X) / 60)); t.cor(VM, Y < 284 + np.interp(gr, (0, 30, 60, 90, 115, 140, 160, 180), (20, 14, 3, -3, 4, 13, 7, 14)) + 2.5 * np.sin(gr * .3)); t.cor(VM, (X < 940) & (Y < 316 - .5 * a)); s = a > 40
    t.cor(SAL, s & poli(X, Y, [(1024, 316), (1034, 338), (1062, 350), (1092, 364), (1112, 388), (1086, 372), (1056, 362), (1038, 358), (1034, 372), (1014, 382), (994, 384), (980, 398), (986, 376), (1006, 366), (1024, 356), (1028, 336)])); return t.img
L6 = []
for g in GA: yb, wo = barra(g); f, b, w = 930 - wo * .3, 1158 + wo * .9, 113 + wo; L6.append(nivel(yb, f, b, w, g))
GC = [[nivel(*q, g, topo_(g) * (i == 0) + topo_(g) * .5 * (i == 1)) for g in GA] for i, q in enumerate(NC)] + [L6]; molde(m, 'tronco', [L[ng // 2:] for L in GC], casca, 1.8)      # casca sem emenda: metade espelhada
fio(m, 'tronco', GC[0], 3.4 * K, verm, False, 6, True); forro(m, 'tronco', np.array(GC), (0, .4, 1), 4 * K, lambda t: (t.cor(CAE), t.cor(c1('5e1220'), t.r < .3), t.img)[-1], False)
m.placa('tronco', [nivel(300, 934, 1070, 66, g) for g in GA[:-1]], lambda t: t.cor(c1('5e1220')).img, olha=(0, 1, 0), par=False, dens=1.)
# ---- galho creme, no verde e chama
m.tubo('chama', [(*p(0, 961, Y), r * K, r * K) for Y, r in ((322, 17), (304, 14), (290, 11.5))], verm, 9, (0, 0, 1), livre=True); fio(m, 'chama', [p(*q) for q in SV([(0, 962, 296), (0, 962, 268), (1, 964, 250), (4, 972, 234), (10, 988, 212)])], np.interp(range(9), (0, 4, 8), (11, 9.5, 5)) * K, creme, False, 9); fio(m, 'chama', [p(*q) for q in SV([(0, 960, 254), (-1, 952, 240), (-1, 953, 228), (0, 963, 213)])], np.interp(range(7), (0, 3, 6), (7.5, 6, .3)) * K, creme, False, 8)
for y in (287, 278): anel_('chama', (0, 962, y), (0, 962, y - 9), 15.5, verde, par=False, w=4.6)
SU, SL = SV([(0, 966, 250), (-17, 984, 202), (-24, 1010, 160), (-10, 1048, 129), (20, 1082, 123), (43, 1100, 138), (60, 1130, 143), (78, 1162, 126)]), SV([(5, 974, 256), (16, 1002, 253), (32, 1036, 248), (52, 1070, 250), (66, 1096, 232), (71, 1106, 202), (76, 1130, 176), (82, 1166, 138)])
def fogo(t):
    c, r = t.c, t.r; t.cor(VM); t.cor(VME, (r > .72) & (c < .50) & (r > .72 + .5 * abs(c - .25))); l = np.interp(c, (0, .12, .30, .45, .58, .72, .86, 1), (.60, .30, .24, .17, .09, .08, .10, .16)); k = np.interp(c, (0, .2, .4, .6, .8, 1), (.5, .52, .50, .56, .58, .5)); t.cor(CR, abs(r - k) < l * .62); t.cor(CR, (c > .16) & (c < .50) & (abs(r - .24 - .5 * (.5 - c)) < .30 * (.50 - c))); t.cor(VM, (c > .10) & (c < .27) & (abs(r - .40) < .62 * (.27 - c) * (c > .13))); return t.img
NG = (.86, 0, -.40); vm = lambda t: (t.cor(VM), t.cor(VME, t.r > .7), t.img)[-1]
def pano(U, L, f, n=5): G = chapa(m, 'chama', [[p(*(np.array(a) * (1 - r) + np.array(b) * r + V(0, 0, 0))) for a, b in zip(U, L)] for r in np.linspace(0, 1, n)], 3.4 * K, f, NG, False, 1.7); forro(m, 'chama', G, NG, 4.8 * K, f, False)
pano(SU, SL, fogo); pano(SV([(-10, 1048, 127), (12, 1074, 114), (30, 1096, 107), (43, 1115, 104)]), SV([(-8, 1050, 134), (16, 1078, 128), (30, 1090, 122), (42.5, 1114, 105)]), lambda t: t.cor(VM).img, 3); pano(SV([(62, 1094, 214), (75, 1112, 225), (87, 1134, 223), (99, 1157, 207)]), SV([(48, 1070, 250), (68, 1106, 250), (87, 1138, 235), (99.5, 1158, 207.5)]), vm, 3)
fio(m, 'chama', [p(*q) for q in SV([(80, 1163, 128), (86, 1176, 110), (94, 1190, 98), (106, 1212, 94)])], np.interp(range(7), (0, 3, 6), (8, 6.5, .3)) * K, verm, False, 8)
for h in (0, 1): anel_('chama', (80 + 3 * h, 1165 + 5 * h, 126 - 7 * h), (86, 1175, 112), 11, verde, par=False, w=4.4)
for o, L in (('fita1', [(82, 1172, 116, 4), (98, 1206, 114, 9), (116, 1244, 126, 10), (132, 1272, 124, 7), (140, 1288, 108, .3)]), ('fita2', [(82, 1171, 120, 4), (94, 1202, 128, 8), (106, 1224, 148, 9), (120, 1246, 158, 7), (134, 1270, 154, .3)])): G = lamina(m, o, [(*p(*q[:3]), q[3] * K) for q in SV(L)], 2.6 * K, verde, NG, .003, False, 1.6); forro(m, o, G, NG, 4 * K, lambda t: (t.cor(VD), t.cor(VDE, t.c > .6), t.img)[-1], False)
# ---- cabeca: niveis em Y, para apoiar olhos e placas na pele
YT = (330, 337, 350, 365, 380, 394, 405, 411); WT = (12, 36, 54, 62, 64, 59, 45, 20); FT = (924, 907, 892, 883, 877, 873, 878, 892); BT = (948, 960, 968, 972, 972, 968, 960, 948); ST = [934] * 8; g_ = lambda T, Y: np.interp(Y, YT, T)
def sup(a, Y, h=0.): w, s, f = g_(WT, Y), 934, g_(FT, Y); return p(a, s - (s - f) * np.sqrt(max(0, 1 - min(1, abs(a) / w) ** 2)) - h, Y)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(ES); t.cor(ESE, (X > 934) | (Y < 350)); t.cor(DEN, (t.n[..., 1] < -.8) & (X < 925)); t.cor(TINTA, (X < 900) & (abs(Y - 393 - .5 * a) < 1.2) & (a < 7)); return t.img
molde(m, 'cabeca', [[p(g_(WT, Y) * abs(np.sin(q)), 934 - ((934 - g_(FT, Y)) * np.cos(q) if q <= np.pi / 2 else (934 - g_(BT, Y)) * abs(np.cos(q))), Y) for q in np.radians(np.linspace(0, 180, 17))] for Y in YT], cara, 2.4); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def queix(t): X, a = R.X(t.z), abs(t.x) / K; t.cor(ES); d = t.n[..., 1] > .45; t.cor(DEN, d); t.cor(LING, d & (a < 11) & (X > 884)); return t.img
molde(m, 'queixo', [[p(w * abs(np.sin(q)) ** .6, X, (yt + yb) / 2 - (yb - yt) / 2 * np.cos(q)) for q in np.radians(np.linspace(0, 180, 13))] for X, w, yt, yb in ((932, 0, 406, 412), (928, 28, 402, 421), (912, 28, 404, 423), (897, 23, 405, 422), (886, 15, 405, 419), (880, 0, 408, 413))], queix, 2.6); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
m.tubo('cabeca', [(*p(20, 881, Y), r * K, r * K) for Y, r in ((398, 5.2), (406, 4.4), (416.5, 0))], creme, 7, par=True, tampa=False)
# sobrancelhas, crista e abas
def faixa(o, pares, h, esp, cor, olha=(.3, .1, 1)): chapa(m, o, [[V(*q[0]) * (1 - r) + V(*q[1]) * r for q in pares] for r in (0, .5, 1)], esp * K, cor, olha, True, 2.4)
S_ = lambda a, Y, h=4: sup(a, Y, h)
faixa('cabeca', [(S_(3, 372), S_(3, 386)), (S_(14, 362), S_(14, 383)), (S_(30, 354), S_(30, 378)), (S_(46, 349), S_(46, 373)), (S_(57, 345, 6), S_(59, 370, 5)), (p(68, 938, 338), p(69, 934, 356)), (p(82, 972, 319), p(82.5, 972, 320))], 4, 4.4, lambda t: (t.cor(VM), t.cor(VME, t.r > .82), t.img)[-1])
faixa('cabeca', [(S_(0, 366, 6), S_(0, 384, 5)), (S_(9, 354, 6), S_(11, 370, 6)), (S_(22, 342, 7), S_(26, 357, 7)), (p(34, 884, 326), p(41, 888, 342)), (p(42, 892, 306), p(50, 899, 318)), (p(48, 920, 286), p(48.6, 921, 287))], 6, 5, lambda t: (t.cor(CR), t.cor(CRE, t.r > .8), t.img)[-1])
lamina(m, 'cabeca', [(*p(58, 916, 374), 8 * K), (*p(66, 926, 384), 6 * K), (*p(69, 934, 397), .3 * K)], 4 * K, esc, (.7, 0, .7), .005, True)
# ---- bracinhos
fio(m, 'garra', [p(*q) for q in SV([(24, 944, 404), (29, 944, 424), (30, 932, 437), (28, 912, 438)])], np.interp(range(7), (0, 6), (8.4, 5.6)) * K, capa_, True, 8)
for d in (-8, 0, 8): fio(m, 'garra', [p(*q) for q in SV([(28 + d * .3, 914, 438), (28 + d, 901, 437 - abs(d) * .2 + 2), (28 + d * 1.25, 892, 448)])], np.array([4.4, 4, 3.6, 2.4, .3]) * K, capa_, True, 7)
# ---- pernas e pes virados para tras
def per(t): t.cor(ES); t.cor(ESE, (t.n[..., 0] * np.sign(t.x) < -.5) | (R.Y(t.y) < 412)); return t.img
def membro(os_, L, J): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, per, 1.5, 11)
membro(('braco', 'antebraco', 'mao'), [(58, 1006, 392, 26, 40), (72, 1018, 424, 25, 38), (76, 1006, 448, 21, 32), (74, 984, 472, 18.5, 24), (74, 968, 490, 20, 23), (74, 966, 500, 20, 22)], (455, 486)); membro(('coxa', 'canela', 'pe'), [(50, 1122, 388, 26, 40), (62, 1152, 416, 24, 36), (66, 1164, 442, 19, 27), (65, 1160, 466, 16, 20), (64, 1154, 488, 18, 20), (64, 1152, 500, 18, 19)], (446, 486))
for o, a, X in (('mao', 74, 0), ('pe', 64, 190)):
    def pes_(t, a=a, X=X): x, Y, u = R.X(t.z) - X, R.Y(t.y), abs(t.x) / K - a; t.cor(ES); t.cor(CR, (x < 966) & (u ** 2 / 15 ** 2 + (Y - 508) ** 2 / 24 ** 2 < 1)); t.cor(CR, x > 1034 + 10 * abs((u + 1) / 8)); t.cor(CRE, (x > 1034) & (t.n[..., 1] < -.2)); return t.img
    m.tubo(o, [(*p(a + da, x + X * 1., 508 - h), rx * K, h * K) for x, h, rx, da in ((940, 9, 12, 0), (944, 14, 20, 0), (962, 17, 24, 0), (985, 14, 20, 1), (1010, 10, 14, 3), (1038, 7, 9, 4), (1058, 4.4, 5, 3), (1072, .6, .4, 1))], pes_, 11, (0, 1, 0), True, 2., tampa=True, tang=[(0, 0, -1)] * 8)
# ---- movimento
anima_quadrupede(m, 22, nuca=.5, queda='barriga', marcha='trote', deitado={**par('braco', -70, 0, 14), **par('antebraco', -8), **par('mao', 72), **par('coxa', 66, 0, 14), **par('canela', 8), **par('pe', -66), 'cabeca': (6, 12, 6)}, mexe={'garra': (6, 0, 4), 'chama': (3, 3, 4), 'fita1': (0, 6, 5), 'fita2': (0, 7, -5)}, extra=dict(ataque=lambda f: {**par('garra', -40 * np.sin(np.pi * f)), 'chama': (10 * np.sin(2 * np.pi * f), 0, 0)}, queda=lambda f: {'chama': (18 * float(np.clip((f - .35) / .3, 0, 1)), 0, 0)}), tempos=dict(espera=2.2, andar=.8))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 16, 19 * K, 14 * K
OC = V(*sup(31, 383)); NO = uni(np.cross(V(*sup(41, 383)) - V(*sup(21, 383)), V(*sup(31, 376)) - V(*sup(31, 390)))); NO = uni(NO * V(.9, .8, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'c4ea58', _ES[0], '1c0e0e', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('contrapira', OC, NO, KO, iris=[[214, 246, 110], [158, 214, 52], [104, 164, 30]], longe=5.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8, .0050)
CARAS = rv.caras(dict(abre=1.6, bravo=.8, pupila=.7, boca=.35, sorriso=.4), animado=dict(abre=2., bravo=.1, boca=.8), bravo=dict(abre=1.6, bravo=1.1, boca=1.), assustado=dict(abre=2.4, bravo=0, pupila=.45, boca=.6), feliz=dict(boca=.5), piscadinha=dict(boca=.4), triste=dict(boca=0), desconfiado=dict(boca=0), dormindo=dict(arco=.3, boca=0), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
