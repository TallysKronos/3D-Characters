"""309 Grifim, bebe: pipa-passarinho que flutua: corpo em losango creme com dobra no meio, asinhas de membrana com faixa azul, arco de vareta cobre preso por dois nos, topete torcido creme e azul, bico pequeno, pezinhos e cauda de cordao com duas folhas. O bico fica fechado em toda a ficha: nao abre.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=758). Topete e cauda vao na diagonal: a ficha os mostra de lado na frente e no perfil."""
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
from voo import anima_voa, molde, poli, cobra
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
SV = lambda L, n=2: suave(np.array(L, float), n)
_AZ, _CR, _LA, _VD, _RX = ('2250d8', '1a3a9c'), ('fcead0', 'd8bb98'), ('f0954e', 'b8632e'), ('86f0b0', '4cb87c'), ('423e96', '2c2a6c')
azul, creme, lara, verd, roxo = (dupla(*c) for c in (_AZ, _CR, _LA, _VD, _RX)); AZ, AZE, CR, CRE, LA_, LAE, VD, VDE, RX, RXE, TINTA, BOCA, GOELA, LING = map(c1, (*_AZ, *_CR, *_LA, *_VD, *_RX, '16122e', '8c2c3a', '3c0e1a', 'f08c80'))
R = Regua(.0027, 1050, 440); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Grifim', (1024, 1024), 15000, min_tri=300)
m.osso('cabeca', None, p(0, 1050, 270)); m.osso('asa', 'cabeca', p(78, 1050, 250), True); m.osso('topete', 'cabeca', p(-8, 1016, 195)); m.osso('cauda1', 'cabeca', p(0, 1022, 366)); m.osso('cauda2', 'cauda1', p(20, 1044, 424)); m.osso('fita1', 'cauda2', p(90, 1112, 420))
# ---- corpo de pipa: dobra na frente, plano atras. Linhas: Y, meia largura, X da frente, X da beira, X das costas
CP = SV([(177, 2, 1038, 1042, 1046), (190, 40, 1018, 1056, 1066), (205, 82, 1003, 1072, 1080), (219, 118, 993, 1084, 1090), (245, 110, 985, 1078, 1096), (275, 94, 984, 1068, 1090), (310, 70, 993, 1060, 1074), (345, 34, 1007, 1044, 1052), (371, .6, 1018, 1021, 1023)], 2)
FR, TR = (0, .09, .19, .30, .42, .55, .70, .86, 1), (.8, .5, .22, 0)
AN = [[p(w * f, xf + (xm - xf) * f ** 1.25, Y) for f in FR] + [p(w * f, xb - (xb - xm) * f ** 1.6, Y) for f in TR] for Y, w, xf, xm, xb in CP]
OV, KO = [], 200 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; tras = t.n[..., 2] < -.1; t.cor(CR); f = ~tras; t.cor(CRE, f & (Y < 224 + .02 * a) & (Y < 183 + .36 * a)); t.cor(CRE, f & (a > 52 * np.clip((371 - Y) / 66, 0, 1)) & (Y > 300)); t.cor(CRE, f & (a < .9) & (Y > 292)); t.cor(CRE, tras & (a < 1.1)); olho_solto(t, OV, KO, '2f8fe8', '16122e'); return t.img
molde(m, 'cabeca', AN, cara, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- asinhas de membrana
RZ = SV([(120, 1082, 216), (90, 1054, 238), (62, 1028, 270), (42, 1011, 305)], 3); BR = [(181, 1131, 257), (160, 1109, 268), (142, 1092, 282), (128, 1079, 296), (117, 1069, 309), (109, 1063, 319), (103, 1059, 327)]; n = len(BR); RI = np.stack([np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(RZ)), RZ[:, i]) for i in range(3)], -1)
def mem(t):
    Y, a = R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.c > .80) | (abs(t.c - .42) < .012) & (t.r > .4)); z = poli(a, Y, [(130, 210), (146, 230), (168, 252), (130, 256), (92, 266), (62, 285), (40, 309), (30, 290), (60, 255), (96, 225)]); t.cor(AZ, z); return t.img
G = chapa(m, 'asa', [[p(*(RI[i] * (1 - r) + np.array(BR[i], float) * r + np.array([0, -5, -7 * (i / (n - 1)) ** 2]) * np.sin(np.pi * r))) for i in range(n)] for r in (0, .3, .6, 1)], 3 * K, mem, (.2, 0, 1), True, 2.); forro(m, 'asa', np.array(G), (.2, 0, 1), 4 * K, lambda t: (t.cor(CR), t.cor(CRE, t.r < .4), t.img)[-1])
# ---- arco de vareta e nos
AC = SV([(126, 1083, 206), (119, 1081, 186), (102, 1079, 164), (78, 1077, 146), (42, 1076, 132), (0, 1075, 127)], 2); AC = np.vstack([AC * (-1, 1, 1), AC[-2::-1]]); fio(m, 'cabeca', [p(*q) for q in AC], 8.6 * K, lara, False, 9)
for a in (38, 70): anel_('cabeca', (a, 1076, 131 + (a - 38) * .42), (a + 6, 1076, 133 + (a - 38) * .5), 9.8, lara, 9, 2.4)
for q0, q1, r, c in (((118, 1081, 184), (121, 1082, 191), 15, lara), ((123, 1083, 195), (127, 1084, 202), 17.5, lara), ((128, 1085, 207), (131, 1086, 213), 17, verd)): anel_('cabeca', q0, q1, r, c, 12, 7)
# ---- topete torcido, bico e pezinhos
mc = lambda o, q, f=creme, h=.6, v=1, par=False: mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, par, 9, 1.8, v)
mc('topete', [(-4, 995, 240, 1.5), (-9, 999, 216, 15), (-14, 1012, 188, 26), (-8, 1034, 156, 28), (12, 1064, 124, 21), (34, 1090, 102, 12), (58, 1119, 84, 0)], v=2)
mc('topete', [(6, 1030, 196, 14), (18, 1046, 172, 21), (36, 1070, 146, 19), (56, 1102, 122, 12), (77, 1138, 103, 0)], azul, v=2); mc('topete', [(0, 1020, 206, 15), (14, 1032, 188, 15), (28, 1046, 171, 9), (44, 1060, 156, 0)])
m.tubo('cabeca', [(*p(0, X, Y), w * K, h * K) for X, Y, w, h in ((1000, 264, 17, 19), (987, 264, 17, 19), (966, 264, .5, .5))], lambda t: (t.cor(RX), t.cor(RXE, t.n[..., 1] < 0), t.img)[-1], 4, (0, 1, 0), livre=True, dens=1.6, tampa=False)
elip(m, 'cabeca', p(29, 1044, 347), (10.5 * K, 17 * K, 11 * K), roxo, True, 9)
for d in (-7, 0, 7): elip(m, 'cabeca', p(29 + d, 1036 + abs(d) * .4, 362), (4.6 * K, 7.4 * K, 6 * K), roxo, True, 7)
# ---- cauda de cordao com duas folhas
Q = SV([(0, 1020, 364), (2, 1024, 388), (12, 1036, 412), (32, 1056, 429), (58, 1082, 434), (80, 1102, 427), (92, 1113, 419)], 2); k = 5; fio(m, 'cauda1', [p(*q) for q in Q[:k + 1]], 5.6 * K, roxo, False, 8); fio(m, 'cauda2', [p(*q) for q in Q[k:]], 5.4 * K, roxo, False, 8)
anel_('fita1', (84, 1105, 425), (88, 1109, 422), 12.5, verd, 10, 5, False); anel_('fita1', (92, 1113, 419), (96, 1117, 416), 13, verd, 10, 5, False)
def fol(q):
    def f(t): Y = R.Y(t.y); h = (t.x - R.p(0, 0, 0)[0]) / K; t.cor(CR); s = Y < q[0] + q[1] * (h - 97); t.cor(CRE, ~s & (Y < q[0] + 5 + q[1] * (h - 97))); t.cor(AZ, s); return t.img
    return f
for q, l in (([(95, 1116, 415, 3), (114, 1134, 388, 19), (142, 1161, 369, 18), (174, 1192, 350, .3)], (408, -.62)), ([(97, 1118, 418, 3), (128, 1149, 412, 19), (160, 1181, 407, 20), (196, 1215, 385, .3)], (404, -.10))): lamina(m, 'fita1', [(*p(*x[:3]), x[3] * K) for x in SV(q, 2)], 3.4 * K, fol(l), (.7, .1, .7), 3 * K, False, 2.)
# ---- movimento: flutua no vento e muda de rumo num rodopio
anima_voa(m, .20, 15, 3, golpe='giro', queda='costas', deita={'cabeca': (-80, 24, 0), 'topete': (-26, 0, 0), 'cauda1': (-62, 0, 0), 'cauda2': (-24, 0, 0), 'fita1': (0, 0, 0), **par('asa', 0, 0, -4)}, mexe={'topete': (3, 0, 4), 'cauda1': (4, 6, 0), 'cauda2': (5, 7, 0), 'fita1': (6, 0, 6)}, tempos=dict(espera=2.4))
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 40 * K, y_(246), 9 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .5, 1))
MED = rv.medidas('grifim', OV[0], OV[1], KO, iris=[[140, 220, 255], [48, 150, 236], [20, 78, 170]], longe=4.); MED['olho'] = plano(OV, 6)
CARAS = rv.caras(dict(abre=1.9, bravo=0, pupila=.85, boca=0, sorriso=0))
for c in CARAS.values(): c['boca'] = 0      # bico sempre fechado
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
