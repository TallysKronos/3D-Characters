"""418 Velim, bebe Terra (linha Velaruta): coelhinho-casulo redondo todo enfaixado, faixas creme sobre pano laranja e roxo, capuz de faixa em volta do rosto, orelhas altas de ponta dobrada, manta roxa nas costas, argola laranja e rabo de corda com bandeirinha. A arte mostra a boca em traco: nao tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=794)."""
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
_CR, _LA, _AZ, _FO = ('feead3', 'd9b596'), ('e8552b', 'a43618'), ('42247b', '271247'), ('f99d68', 'd0784a')
creme, lara, roxo, foc_ = (dupla(*c) for c in (_CR, _LA, _AZ, _FO)); CR, CRE, LA, LAE, AZ, AZE, FO, FOE, TINTA = map(c1, (*_CR, *_LA, *_AZ, *_FO, '1c1018'))
R = Regua(.0024, 1070, 466); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); I = np.interp; m = Mascote('Velim', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
quadrupede(m, p(0, 1120, 380), p(0, 1040, 380), p(0, 1005, 330), p(42, 1018, 405), p(44, 1014, 430), p(45, 1010, 452), p(42, 1116, 405), p(44, 1117, 430), p(45, 1118, 452))
m.osso('orelha', 'cabeca', p(32, 1008, 256), True); m.osso('cauda1', 'quadril', p(0, 1166, 284)); m.osso('cauda2', 'cauda1', p(0, 1230, 306))
# ---- casulo: volta inteira, porque uma das faixas cruza de um lado so
T_ = dict(f=([256, 264, 280, 300, 325, 350, 380, 400, 420, 440, 450, 454], [1085, 1050, 1020, 990, 968, 957, 958, 965, 980, 1010, 1045, 1075]), b=([256, 264, 290, 320, 350, 375, 400, 425, 440, 450, 454], [1095, 1125, 1152, 1173, 1183, 1183, 1177, 1163, 1135, 1100, 1078]), w=([256, 264, 280, 300, 330, 365, 395, 420, 440, 450, 454], [0, 45, 68, 84, 98, 103, 100, 86, 56, 26, 0])); v_ = lambda k, Y: float(I(Y, *T_[k]))
YS = [256, 259, 265, 276, 292, 310, 330, 350, 368, 386, 403, 419, 433, 444, 451, 454]; th = np.linspace(-np.pi, np.pi, 29); G = np.array([[p(v_('w', Y) * np.sin(g), (v_('f', Y) + v_('b', Y)) / 2 - (v_('b', Y) - v_('f', Y)) / 2 * np.cos(g), Y) for g in th] for Y in YS]); Xs = 1070 - G[..., 2] / K; w1 = degrau(Xs, 1050, 1110)
def cas(t):
    X, Y, a = R.X(t.z), R.Y(t.y), t.x / K; e = t.n[..., 1] < -.42; L3 = 1042 - .37 * (Y - 262); t.cor(LA); t.cor(LAE, e); q = ((X * .8 + Y * .55) / 46) % 2 < 1; t.cor(AZ, q); t.cor(AZE, q & e)
    def fx(q): t.cor(CRE, q[0]); t.cor(CR, q[1] & ~e); t.cor(CRE, q[1] & e)
    f = lambda d, w: (abs(d) < w, abs(d) < w - 1.6)
    fx(f(Y - 414 + .36 * (X - 1100) * (X > 1040) - 22 * (X <= 1040), 15)); d = f(X - 1112 - .5 * (Y - 330), 11); fx((d[0] & (Y > 290) & (Y < 385), d[1] & (Y > 290) & (Y < 385))); fx(f(Y - 428 + .70 * (X - 975), 21)); g = f(Y - 366 + .44 * a, 17); fx((g[0] & (X < L3), g[1] & (X < L3))); fx(f(X - L3, 15)); return t.img
for i in range(0, 28, 4): couro(m, ['tronco', 'quadril'], G[:, i:i + 5], np.stack([1 - w1, w1], -1)[:, i:i + 5], cas, 2.2, tuple(p(0, 1070, 360))); m.pecas[-1].update(par=False, livre=True)      # em gomos: carta grande demora demais para pintar
def lat(X, Y): f, b, w = (v_(k, Y) for k in 'fbw'); return w * np.sqrt(max(0, 1 - ((X - (f + b) / 2) / ((b - f) / 2 + 1e-6)) ** 2))
# ---- manta roxa com barra creme
G = []
for X in np.linspace(1040, 1152, 9):
    yt = next(Y for Y in np.arange(255.5, 330, .5) if v_('f', Y) < X < v_('b', Y)); yb = I(X, [1040, 1095, 1152], [292, 334, 308]); al = I(X, [1040, 1097, 1152], [2, 7, 4]); G.append([p(lat(X, yt + (yb - yt) * r) + 3.5 if r else 0, X, yt + (yb - yt) * r - al * (1 - r)) for r in (0, .12, .3, .5, .7, .86, 1)])
def man(t): t.cor(AZ); t.cor(AZE, (t.r > .52) & (t.c < .8)); b = (t.c > .87) | (t.r < .05) | (t.r > .95); t.cor(CR, b); return t.img
chapa(m, 'quadril', G, 3.6 * K, man, (.5, .8, 0), True, 2.2)
# ---- pezinhos de dobradura
def pez(X0):
    def f(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 0] * np.sign(t.x) < -.6); q = (t.n[..., 2] > .25) & (Y > 449 + abs(a - 46) * .72); t.cor(AZ, q); t.cor(AZE, q & (a < 46)); return t.img
    return f
for os_, X in ((('braco', 'antebraco', 'mao'), 1008), (('coxa', 'canela', 'pe'), 1117)): perna(m, R, os_, [(a * K, x, Y, u * K, v * K) for a, x, Y, u, v in ((40, X + 8, 398, 14, 15), (43, X + 6, 420, 17, 18), (44, X + 3, 438, 18, 18), (45, X, 452, 21.6, 20), (46, X - 1, 463, 25, 23), (46, X - 1, 466, 24.6, 22.6))], (426, 446), pez(X), 2.2, 10)
# ---- cabeca e capuz de faixa
C = Riso(P, [((0, 306, 986), (64, 38, 46, 38, 44), 2.2), ((0, 322, 944), (28, 19, 25, 25, 40), 2.2)], 980., 890., ([918, 975], [320, 306]), (338, 27, 8)); OV, KO = [], 108 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.7); f = X < 962; q = f & (Y > 306 + .02 * a * a) & (a < 27 - .2 * np.maximum(0, 325 - Y)); t.cor(FO, q); t.cor(FOE, q & (t.n[..., 1] < -.55)); n = f & (Y > 306) & (Y < 320 - .82 * a); t.cor(LA, n)
    t.cor(TINTA, f & (abs(Y - (319 - .82 * a)) < 1.1) & (a < 14)); t.cor(TINTA, f & (a < .9) & (Y > 318) & (Y < 336)); t.cor(TINTA, f & risco(a, Y, [(0, 336, 1.1), (9, 338.6, 1.2), (19, 336, 1.1), (27, 329, .5)])); olho_solto(t, OV, KO, '2ea2e4', '1c1018'); return t.img
C.pele((C.costas(), 1024, 1016, 1004, 992, 980, 970, 962, 954, 946, 938, 931, 925, 922, C.ponta()), cara, 3.8)
def cap(r, g):
    s, X = I(r, [0, .12, .35, .6, .82, 1], [1, 1.10, 1.17, 1.12, .86, .3]), I(r, [0, .12, .35, .6, .82, 1], [0, 5, 26, 54, 78, 90]); e = -1 if g < 0 else 1; g = abs(g); return p(e * 71 * s * np.sin(g) if 0 < g < 3.14 else 0, 951 + 38 * np.sin(g) ** 1.6 + 16 * (g > 1.57) * np.cos(g) ** 2 + X * (1 - .28 * np.sin(g)), 311 - (45 if g < 1.57 else 48) * s * np.cos(g))
def capz(t): t.cor(CR); c = abs(t.c - .5) * 2; t.cor(CRE, (t.r < .11) | (t.n[..., 1] < -.45) | (abs(t.r - .44 - .16 * c) < .014)); q = (t.r > .72) & (c < .9); t.cor(AZ, q & (c > .16)); t.cor(LA, q & (c > .52)); return t.img
chapa(m, 'cabeca', [[cap(r, g) for g in np.linspace(-np.pi, np.pi, 29)] for r in (0, .1, .24, .42, .6, .78, .92, 1)], 7 * K, capz, (0, 1, 0), False, 2.2)
# ---- orelhas altas de ponta dobrada
def ore(t):
    z = .40 + .10 * abs(((t.c * 2 + .25) % 1) * 2 - 1); t.cor(CR); t.cor(CRE, (t.c > .80) & (t.r > z)); q = t.r < z; t.cor(LA, q); t.cor(LAE, q & (t.c > .74)); d = t.r > .84 - .10 * t.c; t.cor(LA, d); t.cor(AZ, d & (t.c > .55)); return t.img
OL = (.42, .52, .74); GE = lamina(m, 'orelha', [(*p(*q[:3]), q[3] * K) for q in SV([(31, 1006, 262, 12), (37, 1020, 236, 17), (45, 1042, 208, 25), (52, 1068, 184, 30.5), (55, 1094, 167, 27), (56, 1112, 158, 13)], 2)], 4.4 * K, ore, OL, -3 * K, True, 2.); forro(m, 'orelha', np.array(GE), OL, 5.8 * K, lambda t: (t.cor(AZ), t.cor(AZE, t.c > .6), t.img)[-1])
# ---- argola, corda e bandeirinha
M.fio('cauda1', [(0, 1162 + 16 * np.cos(g), 270 + 16 * np.sin(g)) for g in np.linspace(0, 2 * np.pi, 13)], 5.4, lara, False, 7, True); M.no('cauda1', (0, 1162, 299), (0, 1, .1), 13, creme, False, 3, .66); M.no('cauda1', (0, 1179, 264), (0, .2, -1), 9, creme, False, 2)
M.tranca('cauda1', SV([(0, 1184, 263), (0, 1202, 261), (0, 1218, 268), (0, 1228, 284), (0, 1231, 302)], 3), 6.6, (creme, roxo), 8); M.no('cauda2', (0, 1231, 309), (0, 1, 0), 8.6, creme, False, 2)
D = lambda X, Y: (-(X - 1231) * .8, X, Y); mix = lambda a, b, f: tuple(np.array(a) * (1 - f) + np.array(b) * f); M.fio('cauda2', [D(1222, 306), D(1234, 313), D(1246, 320), D(1259, 328)], 4.6, foc_, False, 8)
def ban(t): v = t.r - .26 * (1 - abs(2 * t.c - 1)) * -1; t.cor(LA); t.cor(LAE, t.c > .78); t.cor(CR, (v > .50) & (v < .72)); return t.img
chapa(m, 'cauda2', [[p(*(np.array(mix(a, b, c)) + (0, 0, -26 * r ** 3 * (1 - abs(2 * c - 1))))) for c in (0, .25, .5, .75, 1)] for r in (0, .2, .4, .6, .8, 1) for a, b in ((mix(D(1223, 311), D(1205, 402), r), mix(D(1252, 328), D(1253, 408), r)),)], 3.4 * K, ban, (.6, 0, .8), False, 2.4)
# ---- movimento: passinho balancado e cabecada
anima_quadrupede(m, 15, bote='mordida', nuca=.35, queda='lado', marcha='trote', mexe={'orelha': (6, 0, 3), 'cauda1': (3, 6, 0), 'cauda2': (6, 0, 6)}, tempos=dict(espera=2.2, andar=.7, ataque=1.1))
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 34 * K, y_(300), 6 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .35, 1.05))
MED = rv.medidas('velim', OV[0], OV[1], KO, iris=[[140, 220, 255], [46, 162, 228], [20, 90, 170]], longe=4.4); MED['olho'] = plano(OV, 8)
CARAS = rv.caras(dict(abre=2.1, bravo=0, pupila=.7, boca=0, sorriso=0), bravo=dict(bravo=1.2, abre=1.7), assustado=dict(abre=2.3, pupila=.45), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so de traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
