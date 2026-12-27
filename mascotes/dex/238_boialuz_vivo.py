"""238 Boialuz, bebe: filhote de boto que e uma pipa viva. Quatro pontas com bolinhas, a de baixo em gota escura, rosto no meio e bico comprido. Panos alternados em rosa e creme, dos dois lados. Bico fechado em toda a ficha: a boca e so um risco.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=715)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from vivo import *
from voo import anima_voa, molde, poli
import rosto_vivo as rv
_RS, _CR, _GT = ('ec7680', 'c9525f'), ('fdf0e2', 'e2c6b4'), ('7c3a3e', '552829')
rosa, creme, gota = (dupla(*c) for c in (_RS, _CR, _GT)); RS, RSE, CR, CRE, TINTA = map(c1, (*_RS, *_CR, '241018'))
R = Regua(.0021, 1060, 481); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Boialuz', (1024, 1024), 15000, min_tri=300)
m.osso('cabeca', None, p(0, 1050, 262)); m.osso('asa', 'cabeca', p(62, 1085, 257), True); m.osso('cauda1', 'cabeca', p(0, 1066, 424))
def traco(u, v, pts, n=5):
    Q = suave(np.array(pts, float), n); d = np.zeros(np.shape(u), bool)
    for a, b in zip(Q, Q[1:]):
        e = b[:2] - a[:2]; k = np.clip(((u - a[0]) * e[0] + (v - a[1]) * e[1]) / (e @ e + 1e-9), 0, 1); d |= np.hypot(u - a[0] - k * e[0], v - a[1] - k * e[1]) < a[2] + k * (b[2] - a[2])
    return d
# ---- a pipa: em cada altura, (Y, meia largura, X da beira, X da frente, X das costas)
PF = np.array([(127, 4, 1060, 1056, 1065), (140, 10, 1066, 1050, 1067), (160, 24, 1071, 1039, 1069), (180, 38, 1081, 1027, 1072), (200, 57, 1092, 1015, 1076), (220, 83, 1106, 1009, 1081), (240, 114, 1125, 1009, 1086), (250, 132, 1135, 1009, 1088), (257, 144, 1142, 1009, 1088), (264, 132, 1136, 1009, 1088), (272, 116, 1127, 1006, 1087), (282, 103, 1117, 1003, 1086), (300, 84, 1105, 1003, 1084), (320, 68, 1095, 1014, 1081), (340, 54, 1087, 1027, 1078), (360, 41, 1081, 1039, 1076), (380, 30, 1077, 1048, 1073), (400, 20, 1073, 1055, 1071), (420, 9, 1070, 1061, 1070), (431, 4, 1069, 1063, 1068)], float)
YS = [127, 134, 142, 152, 162, 172, 182, 191, 200, 208, 216, 223, 230, 237, 244, 250, 254, 257, 260, 264, 270, 277, 285, 295, 306, 318, 331, 345, 360, 375, 390, 405, 419, 431]; larg = lambda Y: np.interp(Y, PF[:, 0], PF[:, 1])
FA, TR = (0, .06, .12, .185, .25, .33, .43, .58, .77, .93, 1), (.90, .60, .30, 0)
def meia(Y):
    w, Xs, Xm, Xb = (np.interp(Y, PF[:, 0], PF[:, i]) for i in (1, 2, 3, 4)); L = []
    for f in FA:
        a = w * f; s = Xm + (Xs - Xm) * f ** .85; q = 1 - (a / 44) ** 2 - ((Y - 249) / 43) ** 2; h = 1032 - 53 * np.sqrt(max(q, 0)); L.append((a, -4 * np.log(np.exp(-(s - 1000) / 4) + np.exp(-(h - 1000) / 4)) + 1000 if q > 0 else s, Y))
    return L + [(w * f, Xb + (Xs - Xb) * f ** .8, Y) for f in TR]
G, W = [], []
for Y in YS:
    H = meia(Y); H = H + [(-a, X, y) for a, X, y in H[-2::-1]]; G.append([p(*q) for q in H]); g = [float(degrau(abs(a), 46, 112)) for a, _, _ in H]; W.append([(1 - k, k * (a >= 0), k * (a < 0)) for k, (a, _, _) in zip(g, H)])
def pano(t):      # panos alternados; a divisa corre pelo meio e pela altura dos olhos
    X, Y, x = R.X(t.z), R.Y(t.y), t.x / K; a = abs(x); d = np.where(t.n[..., 2] < 0, 257, 249 + 8 * np.clip(a / 60, 0, 1)); cima = Y < d; c = cima == (x < 0); f = t.n[..., 2] > 0; t.cor(RS); t.cor(CR, c); lw = larg(Y)
    t.cor(RSE, ~c & ((a > lw - 5 - 24 * np.sin(np.pi * np.clip((Y - 257) / 165, 0, 1))) & (Y > 257))); t.cor(CRE, c & (Y > 262) & (a > lw - 13)); t.cor(RS, c & (a > lw - 5)); t.cor(RS, (X < 992) & (Y > 252) & (a < 21))
    t.cor(TINTA, f & (a > 12) & traco(X, Y, [(984, 270, .9), (995, 266.5, .9), (1006, 270, .9), (1022, 268, .8), (1036, 262, .3)])); return t.img
couro(m, ('cabeca', 'asa_E', 'asa_D'), G, W, pano, 1.8, p(0, 1050, 262)); m.pecas[-1]['par'] = False
# ---- bico
def bico(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(RS); t.cor(RSE, Y > 271); t.cor(TINTA, abs(Y - 271) < .9); return t.img
m.tubo('cabeca', [(*p(0, X, Y), ra * K, r * K) for X, Y, ra, r in ((1004, 265, 20, 18), (988, 265, 16, 14.5), (968, 266, 12, 11.5), (944, 267, 10, 9.6), (922, 268, 9, 8.6), (909, 269, 9.6, 9.2), (902, 269, 7, 6.8), (899, 269, 0, 0))], bico, 12, (0, 1, 0), livre=True, tampa=False, tang=[(0, 0, 1)] * 8, dens=2.)
# ---- bolinhas das pontas e gota
m.tubo('cabeca', [(*p(0, X, Y), r * K, r * K) for X, Y, r in ((1062, 134, 4), (1061, 128, 5), (1060, 121, 7.6), (1060, 115, 6.4), (1060, 111.5, 0))], rosa, 10, (0, 0, 1), livre=True, tampa=False)
S = [V(*p(a, X, 257)) for a, X in ((134, 1137), (142, 1141.5), (150, 1146), (156, 1149.5), (160, 1152))]; D = uni(S[-1] - S[0]); m.tubo('asa', [(*c, r * K, r * K) for c, r in zip(S, (4.6, 5.4, 8.2, 6.6, 0))], rosa, 10, (0, 1, 0), True, tampa=False, tang=[tuple(D)] * 5)
m.tubo('cauda1', [(*p(0, X, Y), r * K, r * K) for X, Y, r in ((1066, 422, 5), (1065, 434, 4.6), (1065.5, 446, 7), (1066, 458, 11), (1066, 468, 12), (1066, 476, 8.6), (1066, 481, 0))], gota, 12, (0, 0, 1), livre=True, tampa=False)
# ---- movimento: plana como pipa e mergulha de bico
anima_voa(m, .24, bate=11., golpe='mergulho', queda='costas', mexe={'cauda1': (6, 0, 6)})
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 6, 13 * K, 12.6 * K; fr = lambda a, Y: V(*p(a, np.interp(a, *zip(*[(q[0], q[1]) for q in meia(Y)[:len(FA)]])), Y)); OC = fr(26, 246); NO = uni(np.cross(fr(36, 246) - fr(14, 246), fr(26, 236) - fr(26, 256))); print('olho', OC, NO); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '8a3496', 'f59aa2', '241018', (-.022, .0015, .0028, .0042, .0050), oval=True)
MED = rv.medidas('boialuz', OC, NO, KO, iris=[[206, 120, 214], [148, 60, 160], [84, 26, 96]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 4, .004, oval=True)
CARAS = rv.caras(dict(abre=1.9, bravo=.1, pupila=.95, boca=0, sorriso=0, olharY=.15), feliz=dict(arco=.9), dormindo=dict(arco=.3))
for q in CARAS.values(): q['boca'] = 0      # boca so em risco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
