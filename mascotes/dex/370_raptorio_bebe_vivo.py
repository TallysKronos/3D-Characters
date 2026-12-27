"""370 Raptorio, bebe: semente-coruja que flutua: corpo de gema creme com quina na frente, gola marrom em ondas, capuz creme de cantos para tras que faz a sobrancelha, olho verde de pupila em fenda, bico escuro, asinhas de folha e, na bola do alto, um cabinho com folha de carvalho. O bico fica fechado em toda a ficha.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=683). O cabinho vai na diagonal: a ficha o mostra de lado na frente e no perfil."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from vivo import *
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from voo import poli, molde, anima_voa
from preguica import Peles, Rosto, SV
from maka import risco
import rosto_vivo as rv
def carvalho(c, e, n=None):
    """Folha de carvalho: metade clara, metade escura e nervura."""
    c, e = c1(c), c1(e); n = c1(n) if n else None
    def f(t): t.cor(c); t.cor(e, t.c > .52); [t.cor(n, (abs(t.c - .5) < .022) & (t.r < .9)) for _ in (1,) if n is not None]; return t.img
    return f
_CR, _MR, _VE, _BI = ('fbead2', 'd0b190'), ('8a5a3c', '5e3a24'), ('9fb45a', '6f8438'), ('54443e', '30241f')
creme, marrom, bicoc = (dupla(*c) for c in (_CR, _MR, _BI)); CR, CRE, MR, MRE, VE, VEE, TINTA = map(c1, (*_CR, *_MR, *_VE, '1c1210'))
R = Regua(0.0028, 995, 482); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Raptorio bebe', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
m.osso('corpo', None, p(0, 996, 385)); m.osso('cabeca', 'corpo', p(0, 1000, 338)); m.osso('asa', 'corpo', p(60, 1014, 368), True); m.osso('topete', 'cabeca', p(0, 1027, 222)); m.osso('fita1', 'topete', p(116, 1125, 181))
# ---- corpo de gema: quina na frente, tres facetas de cada lado
def gema(t): t.cor(CR); t.cor(CRE, (abs(t.x) / K > 30 * np.clip((482 - R.Y(t.y)) / 78, 0, 1)) & (R.Y(t.y) > 402) | (t.n[..., 2] < -.35)); t.cor(CRE, (abs(t.x) < 1. * K) & (R.Y(t.y) > 380)); return t.img
FR = [(0, 0), (.34, .16), (.72, .48), (1, 1)]; TR = [(.72, .55), (.36, .16), (0, 0)]
molde(m, 'corpo', [[p(w * a, xf + (xm - xf) * q, Y) for a, q in FR] + [p(w * a, xb - (xb - xm) * q, Y) for a, q in TR] for Y, w, xf, xm, xb in ((346, 1, 994, 996, 998), (348, 46, 957, 998, 1038), (372, 58, 950, 1000, 1045), (394, 57, 953, 1000, 1044), (412, 52, 959, 998, 1038), (446, 27, 973, 993, 1013), (481, .5, 987, 988, 989))], gema, 2.6); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- gola em ondas
GA = np.linspace(-180, 180, 41); on = lambda g: abs(np.sin(np.radians(5 * g)))
def anel_g(w, d, Y): return [p(w * np.sin(np.radians(g)), 998 - d * np.cos(np.radians(g)), Y if np.isscalar(Y) else Y[i]) for i, g in enumerate(GA)]
chapa(m, 'corpo', [anel_g(45, 42, 332), anel_g(60, 50, 343), anel_g(72, 55, 357), anel_g(73, 56, [366 + 6 * on(g) for g in GA]), anel_g(71, 55, [370 + 13 * on(g) for g in GA])], 3 * K, lambda t: (t.cor(MR), t.cor(MRE, (t.r > .82) | (t.n[..., 2] < -.4)), t.img)[-1], (0, .3, 1), False, 1.6)
# ---- cabeca facetada: em cada altura, frente, bochecha, lado, canto de tras e nuca
HT = {222: [(0, 1008), (6, 1010), (12, 1022), (10, 1034), (0, 1038)], 231: [(0, 996), (20, 1001), (38, 1026), (66, 1093), (0, 1054)], 245: [(0, 975), (34, 987), (60, 1024), (78, 1078), (0, 1056)], 260: [(0, 954), (45, 972), (77, 1020), (84, 1066), (0, 1054)], 273: [(0, 943), (50, 963), (82, 1012), (82, 1056), (0, 1052)],
      293: [(0, 931), (48, 953), (92, 1012), (83, 1068), (0, 1050)], 308: [(0, 925), (42, 949), (68, 1000), (74, 1076), (0, 1046)], 325: [(0, 927), (34, 952), (55, 996), (57, 1048), (0, 1040)], 338: [(0, 944), (26, 960), (48, 996), (46, 1032), (0, 1032)], 344: [(0, 985), (4, 986), (6, 992), (4, 998), (0, 1000)]}
HY = sorted(HT); HQ = np.array([HT[y] for y in HY], float)
def pele(Y, s): r = np.array([[np.interp(Y, HY, HQ[:, i, k]) for k in (0, 1)] for i in range(5)]); return np.array([np.interp(s, (0, .25, .5, .75, 1), r[:, k]) for k in (0, 1)])
def casca(Y, s, h): a, X = pele(Y, s); u = np.array((a, (X - 1005) * .9)); u = u / max(np.hypot(*u), 1); return p(a + u[0] * h * (a > .5), X + u[1] * h, Y - (h * .5 if Y < 250 else 0))
OV, KO = [], 176 * K; SS = np.linspace(0, 1, 13)
def cara(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.55) | (t.n[..., 2] < -.6)); t.cor(CRE, (Y < 306 - .40 * a) & (t.n[..., 2] > 0) & (R.X(t.z) < 1010)); olho_solto(t, OV, KO, '78c284', '1c1210', 'b2e4b0'); return t.img
molde(m, 'cabeca', [[p(*pele(Y, s), Y) for s in SS] for Y in (222.5, 231, 238, 245, 252, 260, 267, 273, 283, 293, 301, 308, 316, 325, 332, 338, 344)], cara, 3.2); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# capuz: a beira desce do lado ate o bico e faz a sobrancelha
BE = lambda s: float(np.interp(s, (0, .06, .14, .25, .38, .5, .75, 1), (326, 311, 294, 281, 276, 273, 270, 268)))
def capuz(t): t.cor(CR); t.cor(CRE, (abs(t.x) < 1. * K) & (R.Y(t.y) > 232) | (t.n[..., 2] < -.45)); return t.img
for S_, ol in ((np.linspace(0, .75, 11), (.3, .4, 1)), (np.linspace(.75, 1, 5), (0, .3, -1))): chapa(m, 'cabeca', [[casca(222.5 + (BE(s) - 222.5) * r, s, 6) for s in S_] for r in (0, .16, .34, .54, .76, 1)], 3.4 * K, capuz, ol, True, 2.)
m.tubo('cabeca', [(*p(0, 925, 314), 4 * K, 4 * K), (*p(0, 919, 329), 12 * K, 9 * K), (*p(0, 908, 348), 0, 0)], lambda t: (t.cor(c1(_BI[0])), t.cor(c1(_BI[1]), t.x < 0), t.img)[-1], 4, (0, 0, 1), livre=True, dens=2., tampa=False)
# ---- bola, cabinho e folha de carvalho
P.bola('topete', (0, 1027, 215), 17, creme, False, 12); CAB = SV([(0, 1030, 202), (8, 1040, 188), (26, 1056, 176), (52, 1076, 172), (78, 1096, 178), (100, 1112, 184), (120, 1128, 180)], 2); P.fio('topete', CAB, 4.6, marrom, False, 7, False)
LB_ = lambda w: [(t, max(2.6 * (t < .5), w * np.sin(np.pi * t ** .88) ** .55 * (.60 + .40 * abs(np.sin(3.5 * np.pi * t)) ** .8))) for t in np.linspace(0, 1, 34)]      # contorno de folha de carvalho
D = lambda a, b, W: [(*(np.array(a, float) + (np.array(b, float) - np.array(a, float)) * t), w) for t, w in W]
P.folha('fita1', D((116, 1126, 182), (182, 1190, 136), LB_(38)), (.7, .1, .7), carvalho(*_VE), 3.6, 3, n=1)
# ---- asinhas de folha
AO = SV([(66, 349), (84, 342), (104, 336), (128, 337), (149, 346), (151, 359), (134, 367), (121, 369), (131, 378), (131, 391), (115, 395), (101, 391), (99, 403), (87, 409), (76, 401), (66, 391)], 2); AR = np.stack([np.full(len(AO), 54.), np.linspace(354, 386, len(AO))], 1); AM = (92, 368)
def asinha(t): t.cor(VE); t.cor(VEE, (R.Y(t.y) > 366 - .12 * (abs(t.x) / K - 90)) ); return t.img
G = [[p(a, 1012 + .70 * (a - 54) - 7 * np.sin(np.pi * r), Y) for a, Y in AR * (1 - r) + AO * r] for r in (0, .3, .6, .84, 1)]; chapa(m, 'asa', G, 4 * K, asinha, (.5, 0, .85), True, 1.8)
# ---- movimento: paira, balanca o cabinho e desce de bico
anima_voa(m, .20, 20, 3, golpe='mergulho', queda='costas', deita={'corpo': (-78, 22, 0), 'cabeca': (4, 10, 6), 'topete': (34, 0, 0), 'fita1': (16, 0, 0), **par('asa', 0, -48, 6)}, mexe={'topete': (3, 0, 4), 'fita1': (5, 0, 7)}, tempos=dict(espera=2.4))
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 35 * K, y_(309), 9 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.7, .4, 1))
MED = rv.medidas('raptorioBebe', OV[0], OV[1], KO, iris=[[176, 232, 176], [120, 194, 132], [64, 128, 78]], longe=4.); MED['olho'] = plano(OV, 22)
CARAS = rv.caras(dict(abre=1.45, bravo=.9, pupila=.45, boca=0, sorriso=0), assustado=dict(abre=1.9, pupila=.3, bravo=.2), animado=dict(abre=1.7, bravo=.4, pupila=.6), bravo=dict(bravo=1.4), triste=dict(bravo=0), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # bico sempre fechado
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
