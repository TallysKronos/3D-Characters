"""310 Grifote, crianca: filhote de grifo azul e creme, juba de penas em ponta, bico aberto, vareta amarela que contorna o ombro e segue pelas costas, no laranja com duas asinhas curtas, punhos dobrados creme, garras na frente e patas de leao atras, cauda com duas folhas.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=831). A arte mostra o bico aberto: tem mandibula."""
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
_AZ, _CR, _LA, _VD, _RX = ('2250d8', '1a3a9c'), ('fcead0', 'd8bb98'), ('f0954e', 'b8632e'), ('86f0b0', '4cb87c'), ('423e96', '2c2a6c')
azul, creme, lara, verd, roxo = (dupla(*c) for c in (_AZ, _CR, _LA, _VD, _RX)); AZ, AZE, CR, CRE, LA_, LAE, VD, VDE, RX, RXE, TINTA, BOCA, GOELA, LING = map(c1, (*_AZ, *_CR, *_LA, *_VD, *_RX, '16122e', '8c2c3a', '3c0e1a', 'f08c80'))
_AM = ('ffc65a', 'c98a2c'); amar = dupla(*_AM)
R = Regua(.0043, 1105, 426); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Grifote', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1160, 330), p(0, 1080, 322), p(0, 1044, 270), p(38, 1064, 318), p(43, 1062, 364), p(43, 1050, 404), p(42, 1172, 334), p(60, 1190, 374), p(68, 1200, 408))
m.osso('asa', 'tronco', p(5, 1102, 266), True); m.osso('cauda1', 'quadril', p(0, 1196, 318)); m.osso('cauda2', 'cauda1', p(0, 1228, 322)); m.osso('fita1', 'cauda2', p(0, 1247, 300))
CP = [(1206, 326, 1206, 326, 0), (1199, 310, 1200, 350, 30), (1182, 295, 1182, 368, 45), (1150, 280, 1148, 374, 50), (1115, 273, 1112, 368, 48), (1080, 274, 1076, 366, 47), (1050, 282, 1046, 358, 42), (1030, 296, 1028, 346, 30), (1018, 318, 1018, 318, 0)]
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AZ); t.cor(AZE, t.n[..., 1] < -.4); q = poli(X, Y, [(1050, 372), (1080, 348), (1115, 330), (1150, 308), (1188, 297), (1166, 316), (1150, 344), (1154, 384), (1080, 384)]) | (X < 1050) & (a < 34); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.6)); return t.img
corpo(m, R, [(*q[:4], q[4] * K) for q in CP], (2.2, 3.8), (90, 91), pele, 1.4)
# ---- pernas: braco azul com punho dobrado e garras; perna azul com faixa creme
def per(t): Y = R.Y(t.y); s = t.n[..., 0] * np.sign(t.x) < -.5; t.cor(AZ); t.cor(AZE, s); q = Y > 374; t.cor(CR, q); t.cor(CRE, q & s); return t.img
def pet(t): X, Y = R.X(t.z), R.Y(t.y); s = t.n[..., 0] * np.sign(t.x) < -.5; t.cor(AZ); t.cor(AZE, s); q = abs(Y - 378 + .25 * (X - 1190)) < 6; t.cor(CR, q); t.cor(CRE, q & s); return t.img
membro(('braco', 'antebraco', 'mao'), [(30, 1066, 296, 15, 22), (41, 1065, 318, 21, 26), (44, 1063, 342, 20.5, 22), (43, 1060, 364, 18.5, 20), (43, 1055, 386, 15.5, 17), (43, 1050, 404, 16.5, 18), (43, 1047, 414, 17, 19)], (364, 402), per)
membro(('coxa', 'canela', 'pe'), [(26, 1172, 304, 15, 26), (45, 1172, 328, 23, 33), (54, 1177, 352, 23, 31), (61, 1188, 374, 20, 24), (67, 1196, 394, 18, 20), (68, 1199, 410, 19, 21)], (374, 404), pet)
patao('mao', 43, 1068, 994, 398, 26, creme, creme); patao('pe', 69, 1224, 1162, 398, 23, azul, creme); garras('mao', 43, 996, 17, 425, 5.4, roxo)
def pun(t): t.cor(CR); t.cor(CRE, (t.v > .84) | (t.v < .16)); return t.img
m.tubo('antebraco', [(*p(43, X, Y), r * K, (r + 1) * K) for X, Y, r in ((1063, 356, 18), (1063, 357, 23.5), (1061, 362, 25), (1057, 375, 25), (1055, 380, 23), (1055, 379, 17))], pun, 12, (0, 0, 1), True, 1.6, tampa=False)
# ---- vareta amarela, no laranja e asinhas
fio(m, 'tronco', [p(*q) for q in SV([(0, 1102, 267), (26, 1094, 269), (46, 1080, 282), (54, 1064, 298), (52, 1046, 312)], 2)], 4.8 * K, amar, True, 7); COS = SV([(0, 1102, 268), (0, 1125, 268), (0, 1150, 276), (0, 1176, 291), (0, 1198, 313)], 1); fio(m, 'tronco', [p(*q) for q in COS[:3]], 4.8 * K, amar, False, 7); fio(m, 'quadril', [p(*q) for q in COS[2:]], 4.8 * K, amar, False, 7)
elip(m, 'tronco', p(0, 1102, 265), (14 * K, 11 * K, 12 * K), lara, False, 10)
for a, X in ((8, 1094), (8, 1110)): elip(m, 'tronco', p(a, X, 264), (8.6 * K, 9.6 * K, 8 * K), lara, True, 8)
TO = SV([(6, 1103, 262), (20, 1118, 240), (38, 1140, 222), (58, 1170, 210), (80, 1208, 203)], 1); BX = [(8, 1112, 266), (22, 1130, 264), (38, 1150, 258), (62, 1184, 254), (80, 1207, 204.5)]
def asi(t): t.cor(CR); t.cor(AZ, t.r < .30); t.cor(CRE, (abs(t.c - .55) < .02) & (t.r > .3) | (t.r > .3) & (t.r < .37)); return t.img
G = [[p(*(np.array(a, float) * (1 - r) + np.array(b, float) * r + np.array([4 * np.sin(np.pi * r), 0, 0]))) for a, b in zip(TO, BX)] for r in (0, .33, .66, 1)]; chapa(m, 'asa', G, 2.6 * K, asi, (1, 0, .3), True, 1.8); fio(m, 'asa', [p(*q) for q in TO], np.linspace(4.4, 1.2, len(TO)) * K, amar, True, 7)
# ---- cauda
Q = SV([(0, 1194, 314), (0, 1212, 324), (0, 1228, 322), (0, 1240, 312), (0, 1247, 298)], 2); k = 4; fio(m, 'cauda1', [p(*q) for q in Q[:k + 1]], 6.6 * K, azul, False, 8); fio(m, 'cauda2', [p(*q) for q in Q[k:]], 6.4 * K, azul, False, 8)
anel_('cauda1', (0, 1197, 317), (0, 1201, 319), 11, verd, 10, 6, False); anel_('fita1', (0, 1246, 301), (0, 1248, 294), 10.4, verd, 10, 5.4, False)
for q, f in (([(0, 1247, 298, 2), (-6, 1249, 270, 16), (-9, 1270, 243, 15), (-10, 1306, 222, .3)], azul), ([(1, 1248, 298, 2), (8, 1268, 283, 14), (12, 1294, 276, 15), (14, 1327, 256, .3)], creme)): lamina(m, 'fita1', [(*p(*x[:3]), x[3] * K) for x in SV(q, 2)], 4 * K, f, (.8, .3, .5), 4 * K, False, 1.6)
# ---- cabeca com bico e mandibula
LB = y_(248); Kr = rv.Cranio([rv.massa((0, y_(228), z_(1026)), (45 * K, 33 * K, 34 * K, 37 * K, 36 * K), 2.2), rv.massa((0, y_(239), z_(992)), (21 * K, 17 * K, 18 * K, 32 * K, 34 * K), 1.9)], y_(242), LB, z_(1000), ceu=5 * K, solda=7); OV, KO = [], 122 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.55); olho_solto(t, OV, KO, '2a90ec', '16122e'); t.cor(TINTA, (X < 1022) & risco(a, Y, [(15, 209, .5), (23, 202, 2.2), (36, 200, .5)])); q = (X < 1002) & ((a / 23) ** 2 + ((Y - 246) / 23) ** 2 < 1); t.cor(RX, q); t.cor(RXE, q & (t.n[..., 1] < -.25)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 990)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1060, 1054, 1044, 1033, 1022, 1012, 1004, 997, 990, 982, 975, 969, 964)], 3.); m.pecas[-1]['P'][0] = p(0, 1062, 228); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1006, 248))
def queixo(t): X = R.X(t.z); t.cor(RX); t.cor(RXE, t.n[..., 1] < -.35); t.cor(CR, (X > 994) & (t.n[..., 1] < .3)); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 9 * K) & (X < 990)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1002, 997, 991, 985, 979, 974)], 2.2, fundo=5 * K)
m.tubo('cabeca', [(*p(0, X, Y), w * K, h * K) for X, Y, w, h in ((986, 233, 14, 11), (971, 237, 12, 11), (962, 246, 8, 8), (965, 262, 0, 0))], roxo, 9, (0, 1, 0), livre=True, tampa=False, dens=1.4)
mc = lambda q, f=creme, h=.5, v=1, o='cabeca': mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, None, 6, 1.3, v)
# juba: topo, lados, nuca azul e gola
for q in ([(0, 1004, 210, 14), (0, 1014, 184, 22), (0, 1034, 160, 18), (0, 1066, 134, 0)], [(22, 1012, 208, 13), (35, 1024, 188, 18), (48, 1042, 170, 14), (60, 1072, 150, 0)], [(38, 1018, 216, 12), (54, 1030, 208, 16), (68, 1046, 199, 12), (84, 1064, 186, 0)], [(40, 1016, 236, 13), (58, 1028, 236, 16), (74, 1044, 233, 12), (92, 1066, 227, 0)], [(38, 1018, 252, 13), (50, 1032, 258, 13), (60, 1046, 266, 9), (68, 1064, 276, 0)],
    [(28, 1048, 236, 16), (32, 1066, 238, 14), (34, 1094, 244, 0)], [(20, 1044, 218, 16), (24, 1070, 214, 14), (24, 1104, 209, 0)], [(24, 1040, 262, 14), (32, 1052, 270, 13), (36, 1070, 284, 0)], [(8, 1020, 268, 14), (6, 1012, 284, 11), (7, 1000, 308, 0)], [(0, 1024, 276, 17), (0, 1016, 302, 15), (0, 1008, 332, 0)], [(20, 1026, 272, 15), (26, 1022, 296, 13), (30, 1022, 326, 0)], [(32, 1036, 268, 14), (46, 1036, 282, 12), (58, 1042, 302, 0)], [(28, 1046, 274, 15), (36, 1052, 292, 12), (40, 1062, 312, 0)]): mc(q)
for q in ([(0, 1026, 204, 16), (0, 1056, 184, 24), (0, 1092, 168, 18), (0, 1134, 152, 0)], [(16, 1040, 206, 14), (28, 1064, 190, 18), (42, 1098, 176, 0)], [(0, 1050, 226, 20), (0, 1080, 222, 18), (0, 1108, 214, 12), (0, 1133, 206, 0)], [(0, 1052, 246, 20), (0, 1074, 252, 17), (0, 1098, 260, 0)], [(14, 1052, 252, 16), (20, 1072, 262, 13), (24, 1090, 276, 0)]): mc(q, azul)
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1034, 246, 30, 26), (1040, 266, 33, 28), (1048, 288, 34, 28), (1056, 306, 26, 22))], lambda t: (t.cor(CR), t.cor(AZ, t.n[..., 2] < -.2), t.img)[-1], 12, livre=True, tampa=False, dens=1.4)
# ---- movimento: salto curto, com as asas dobrando cedo
bat = lambda z, y=0: par('asa', 0, y, z)
anima_quadrupede(m, 22, nuca=.7, bote='garra', queda='barriga', deitado={**par('braco', -62, 0, 16), **par('antebraco', -4), **par('mao', 60), **par('coxa', 56, 0, 18), **par('canela', 6), **par('pe', -56), 'cabeca': (4, 10, 5)}, marcha='trote', mexe={'asa': (0, 3, 6), 'cauda1': (3, 5, 0), 'cauda2': (4, 7, 0), 'fita1': (5, 0, 5)}, extra=dict(vitoria=lambda f: bat(26 * np.sin(6 * np.pi * f)), ataque=lambda f: bat(26 * np.sin(np.pi * np.clip(f / .36, 0, 1)) - 26 * np.sin(np.pi * np.clip((f - .34) / .4, 0, 1))), dano=lambda f: bat(18 * np.sin(np.pi * f))), tempos=dict(espera=2.3, andar=.75, ataque=1.15))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 30 * K, y_(224), 7 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.85, .4, 1))
MED = rv.medidas('grifote', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(16 * K, 4), fim=round(z_(994), 4), k=.21, teto=round(LB + 5 * K, 4), pintada=0), iris=[[130, 214, 255], [42, 146, 236], [16, 72, 170]], longe=4.6); MED['olho'] = plano(OV, 12)
CARAS = rv.caras(dict(abre=1.6, bravo=.45, pupila=.7, boca=1., sorriso=0), feliz=dict(boca=1., sorriso=0), animado=dict(boca=1.1, sorriso=0), bravo=dict(boca=.7, bravo=1.4, sorriso=0), assustado=dict(boca=.7, pupila=.4, bravo=0), piscadinha=dict(boca=.8, sorriso=0), triste=dict(boca=0, bravo=0), dormindo=dict(boca=0, arco=.4), desconfiado=dict(boca=0), ferido=dict(boca=.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
