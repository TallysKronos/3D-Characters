"""403 Torvargo bebe, Sombra: porquinho-bola de papel dobrado, roxo-acinzentado, com losango creme na barriga, focinho coral em hexagono, olhos verde-agua, orelhas de aba caidas e rabiola de corda torcida com no e bandeirola coral. Sem boca na arte.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=740)."""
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
from voo import poli, molde, anima_voa
from preguica import Peles, SV
import rosto_vivo as rv
from tiras import *
_RX, _CR, _CO = ('5c5769', '3d3945'), ('fdeedd', 'ceb8a4'), ('f6756a', 'c15b55')
roxo, creme, coral = (dupla(*c) for c in (_RX, _CR, _CO)); RX, RXE, CR, CRE, CO, COE, TINTA = map(c1, (*_RX, *_CR, *_CO, '1a161e'))
R = Regua(.0024, 1048, 530); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); I = np.interp; m = Mascote('Torvargo bebe', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
m.osso('cabeca', None, p(0, 1048, 410)); m.osso('orelha', 'cabeca', p(66, 1010, 306), True); m.osso('cauda1', 'cabeca', p(4, 1156, 344)); m.osso('cauda2', 'cauda1', p(12, 1142, 224))
# ---- corpo em bola de quinas: em cada altura, frente, costas, meia largura e X do lado
YS = [262, 266, 272, 281, 292, 304, 322, 342, 364, 386, 402, 419, 436, 454, 474, 497, 511, 522, 529]; T_ = dict(f=([262, 270, 281, 292, 304, 325, 350, 385, 408, 430, 460, 480, 505, 517, 529], [1056, 1036, 1012, 988, 965, 948, 935, 924, 922, 922, 938, 953, 980, 1003, 1029]), b=([262, 270, 281, 300, 320, 337, 360, 390, 418, 440, 460, 480, 500, 515, 529], [1064, 1080, 1092, 1112, 1130, 1146, 1158, 1166, 1172, 1156, 1141, 1124, 1107, 1068, 1029]), w=([262, 270, 281, 296, 320, 350, 385, 419, 440, 460, 480, 497, 511, 522, 529], [2, 28, 50, 74, 92, 108, 121, 129, 117, 103, 89, 77, 44, 18, 0]))
v_ = lambda k, Y: float(I(Y, *T_[k]))
def anel_(Y):
    f, b, w = v_('f', Y), v_('b', Y), v_('w', Y); c = f + (b - f) * .47; o = []
    for g in np.linspace(0, np.pi, 21): s, q = np.sin(g), np.cos(g); o.append((w * max(0, s) ** .88 if 0 < g < 3.14 else 0, c - ((c - f) if q > 0 else (b - c)) * np.sign(q) * abs(q) ** .94, Y))
    return o
dn = np.array([[(w_ * np.sin(g) ** .88, c - (c - f) * np.cos(g) ** .94, Y) for g in np.linspace(0, np.pi / 2, 100)] for Y in np.linspace(264, 526, 160) for f, b, w_ in [(v_('f', Y), v_('b', Y), v_('w', Y))] for c in [f + (b - f) * .47]]).reshape(-1, 3)
def frente(a, Y, f=0.): d = np.hypot(dn[:, 0] - abs(a), dn[:, 2] - Y); i = np.argsort(d)[:4]; w = 1 / (d[i] + .05); return p(a, (dn[i, 1] * w).sum() / w.sum() - f, Y)
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.30)); b = Y > 489 - (X - 985) * .378; tras = X > 982 + (505 - Y) * .52; t.cor(CR, b & tras); t.cor(CRE, b & tras & (t.n[..., 1] < -.55)); q = (X < 1020) & poli(a, Y, [(-1, 380), (30, 391), (72, 410), (108, 432), (90, 453), (48, 490), (-1, 529)]); t.cor(CR, q); t.cor(CRE, q & (Y > 488 - .62 * a)); t.cor(RXE, poli(a, Y, [(52, 322), (76, 346), (112, 354), (135, 361), (135, 368), (104, 370), (74, 358), (52, 332)]) & (X < 1090)); t.cor(TINTA, (X > 1070) & (abs(Y - 337 - (1146 - X) * .26) < .9)); return t.img
molde(m, 'cabeca', [[p(*q) for q in anel_(Y)] for Y in YS], pele, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- focinho em hexagono
HX = [(0, 379), (22, 379), (39, 404), (39, 408), (22, 428), (0, 428)]; hx = lambda k, X0, X1: [p(a * k, X0 + (X1 - X0) * (404 + (Y - 404) * k - 379) / 49, 404 + (Y - 404) * k) for a, Y in HX]
def foc(t): Y, a = R.Y(t.y), abs(t.x) / K; f = t.n[..., 2] > .5; t.cor(CO); t.cor(COE, ~f & (t.n[..., 1] < .2) | f & (Y > 420)); t.cor(TINTA, f & (abs(a - 14) < 3.) & (abs(Y - 404) < 8.4) | f & (np.hypot(a - 14, abs(Y - 404) - 8.4) < 3.)); return t.img
molde(m, 'cabeca', [hx(.96, 940, 934), hx(1, 919, 911), hx(.93, 915.6, 907.6), hx(.5, 916, 908), hx(.02, 916, 908)], foc, 1.5); m.pecas[-1]['espelho'] = True
chapa(m, 'cabeca', [[p(q * w, 914.2 - 8 * (Y - 379) / 49, Y) for q in (-1, -.5, 0, .5, 1)] for Y in (382, 386, 391, 396, 400, 404, 408, 412, 416, 421, 425) for w in [.92 * I(Y, [379, 404, 408, 428], [22, 39, 39, 22])]], 1.4 * K, foc, (0, 0, 1), False, 4.)
# ---- orelhas de aba caida
def ore(t): t.cor(RX); t.cor(c1('6b6679')); t.cor(RX, (t.r > .80)); t.cor(RXE, t.beira < 1.6 * K); return t.img
OA = SV([(40, 978, 313), (62, 1006, 299), (92, 1042, 296)], 2); OB = SV([(76, 992, 350), (112, 1030, 357), (141, 1070, 363)], 2); G = [[p(*(a * (1 - r) + b * r + np.array((9, -7, -3)) + np.array((13, -5, -7)) * np.sin(np.pi * r * .9))) for a, b in zip(OA, OB)] for r in (0, .25, .5, .75, 1)]; chapa(m, 'orelha', G, 5 * K, ore, (.7, .5, .4), True, 2.2)
# ---- rabiola de corda torcida e bandeirola
BR = SV([(0, 1150, 346), (3, 1166, 340), (7, 1170, 318), (9, 1160, 288), (11, 1149, 258), (12, 1142, 236)], 3); M.tranca('cauda1', BR, 11, (roxo, roxo), 7); M.no('cauda2', (12, 1140, 222), uni(V(0, 1, .2)), 17, roxo, False, 3, .62)
def ban(t): t.cor(CO); t.cor(COE, abs(t.c - .5) < .012); return t.img
ch = lambda A, B, d=0: [tuple(np.array(A) * (1 - c) + np.array(B) * c + np.array((0, -d, d * .9)) * (1 - abs(2 * c - 1))) for c in (0, .25, .5, .75, 1)]
chapa(m, 'cauda2', [[p(*q) for q in l] for l in (ch((2, 1136, 210), (22, 1148, 212)), ch((-6, 1140, 186), (36, 1162, 196)), ch((-11, 1170, 162), (46, 1190, 180), 3), ch((-15, 1200, 138), (56, 1220, 164), 22))], 5 * K, ban, (.3, .3, 1), False, 2.4)
# ---- movimento: flutua baixo e da cabecada
anima_voa(m, .07, bate=0., ritmo=2, golpe='mergulho', queda='costas', deita={'cabeca': (-34, 18, 58), 'cauda1': (-10, 0, 20), 'cauda2': (0, 0, 10)}, mexe={'orelha': (3, 0, 5), 'cauda1': (4, 0, 4), 'cauda2': (6, 0, 6)})
rv.separa_forro(m); rv.margem(m); EA, EY = 49, 373; f = frente; NO = uni(np.cross(V(*f(EA + 7, EY)) - V(*f(EA - 7, EY)), V(*f(EA, EY - 7)) - V(*f(EA, EY + 7)))); NO = uni(NO * V(.85, .6, 1.1)); OC = V(*f(EA, EY)) + NO * 1.6 * K; print('olho', OC, NO); A, B, GIRO = 12.6 * K, 17 * K, 2
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'a4ecc4', _RX[0], '1a161e', (-.018, .0012, .0024, .0034, .0040), oval=True)
MED = rv.medidas('torvarguinho', OC, NO, KO, iris=[[206, 250, 224], [160, 236, 196], [96, 180, 142]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 2, .0036, oval=True)
CARAS = rv.caras(dict(abre=2., bravo=0, pupila=.75, olharY=.5, boca=0, sorriso=0), feliz=dict(arco=.9), bravo=dict(bravo=1.2, olharY=0), assustado=dict(pupila=.4), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0; c['sorriso'] = 0
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
