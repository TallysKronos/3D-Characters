"""240 Botolume, crianca: boto-cor-de-rosa saltando, bico comprido, papo creme e barriga verde-agua, coroa de galhos com nos e uma vela de pano creme esticada entre a ponta de cima, os dois galhos e a ponta de tras. A ficha mostra a boca aberta no quadro Alegre, por isso tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=710)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from vivo import *
from voo import anima_voa, molde, poli
import rosto_vivo as rv
_RS, _CR, _VD, _GA = ('ee7fa0', 'c25f80'), ('fdeede', 'dcc3b0'), ('4f9490', '35706e'), ('8a7a3e', '5c5026')
rosa, creme, verd, galho = (dupla(*c) for c in (_RS, _CR, _VD, _GA)); RS, RSE, CR, CRE, VD, VDE, GA, GAE, TINTA, BOCA, GOELA, LING = map(c1, (*_RS, *_CR, *_VD, *_GA, '24101c', 'b04058', '5c1630', 'f490a0'))
R = Regua(.0025, 1040, 490); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Botolume', (1024, 1024), 15000, min_tri=300)
m.osso('corpo', None, p(0, 1050, 275)); m.osso('cabeca', 'corpo', p(0, 985, 245)); m.osso('asa', 'corpo', p(48, 1030, 274), True); m.osso('cauda1', 'corpo', p(0, 1118, 312)); m.osso('cauda2', 'cauda1', p(0, 1172, 382)); m.osso('vela', 'cabeca', p(0, 955, 196))
# ---- divisas da pintura no perfil: creme abaixo da primeira, verde abaixo da segunda
CX = ([880, 905, 935, 962, 980, 992, 1003, 1014, 1050, 1095, 1130, 1160, 1190], [262, 252, 247, 243, 233, 234, 246, 264, 282, 306, 334, 364, 398]); VX = ([968, 976, 990, 1012, 1050, 1090, 1130, 1165, 1190], [300, 285, 283, 292, 302, 324, 351, 383, 402])
def tinge(t): X, Y = R.X(t.z), R.Y(t.y); c = Y > np.interp(X, *CX); v = (Y > np.interp(X, *VX)) & (X > 968); t.cor(RS); t.cor(RSE, ~c & (X > 1000) & (Y > np.interp(X, *CX) - 7) & (X > 1060)); t.cor(CR, c & (X > 880)); t.cor(CRE, c & ~v & (t.n[..., 1] < -.62) & (X > 900)); t.cor(VD, v); t.cor(VDE, v & (t.n[..., 1] < -.80)); return X, Y
# ---- corpo: uma pele so, do pescoco a cauda
CO = suave(np.array([(938, 214, 930, 256, 27), (962, 200, 950, 270, 40), (990, 195.5, 975, 289, 47.5), (1022, 199, 1003, 310, 53), (1056, 212, 1036, 328, 53), (1090, 234, 1066, 337, 49), (1119, 262, 1096, 344, 42), (1143, 298, 1124, 356, 32), (1161, 336, 1148, 373, 22), (1174, 368, 1165, 388, 13), (1186, 392, 1178, 402, 8), (1193, 404, 1190, 408, 1)], float), 2)
def anel(q, n=17): return [p(q[4] * np.sin(g) ** .94 if 0 < g < 3.14 else 0, (q[0] + q[2]) / 2 + (q[0] - q[2]) / 2 * np.cos(g), (q[1] + q[3]) / 2 + (q[1] - q[3]) / 2 * np.cos(g)) for g in np.linspace(0, np.pi, n)]
s = np.r_[0, np.cumsum(np.hypot(*np.diff((CO[:, :2] + CO[:, 2:4]) / 2, axis=0).T))]; a_, b_ = 1 - degrau(s, 30, 85), degrau(s, 150, 215); W = np.stack([a_, 1 - a_ - b_, b_], -1)
def pele(t): tinge(t); return t.img
couro(m, ('cabeca', 'corpo', 'cauda1'), [anel(q) for q in CO], np.repeat(W[:, None], 17, 1), pele, 1.9, p(0, 1050, 275))
# ---- cabeca com bico e mandibula
LB = y_(250.5); Kr = rv.Cranio([rv.massa((0, y_(237), z_(966)), (43 * K, 41 * K, 37 * K, 64 * K, 44 * K)), rv.massa((0, y_(247), z_(905)), (14 * K, 12.5 * K, 11 * K, 78 * K, 50 * K), 2.6)], y_(247), LB, z_(932), ceu=3 * K, solda=7)
def cara(t):
    X, Y = tinge(t); a = abs(t.x) / K; t.cor(TINTA, (X > 928) & (X < 944) & (abs(Y - 249 + .28 * (X - 928)) < .8) & (a > 10)); t.cor(TINTA, (abs(a - 5) < 1.4) & (abs(X - 906) < 2.4) & (Y < 240) & (Y > 200) & False); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 915)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1008, 1000, 988, 975, 962, 950, 940, 931, 922, 914, 907, 900, 888, 874, 858, 844, 836)], 2.6); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 934, 250))
def queixo(t): tinge(t); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 6 * K) & (R.X(t.z) < 910) & (R.X(t.z) > 850)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (931, 922, 912, 900, 884, 866, 848, 837)], 2., fundo=3.4 * K)
# ---- nadadeiras, barbatana e cauda
def nada(t): t.cor(RS); t.cor(RSE, (t.c > .78) & (t.r > .1)); return t.img
NL, NT = [(44, 1004, 262), (62, 1006, 276), (77, 1014, 296), (88, 1030, 319), (92, 1050, 338), (88, 1072, 352), (85, 1080, 355)], [(42, 1050, 274), (48, 1060, 288), (55, 1068, 303), (63, 1074, 319), (72, 1080, 333), (80, 1085, 345), (84, 1083, 354)]
chapa(m, 'asa', [[p(*(np.array(a, float) * (1 - f) + np.array(b, float) * f + V(4, -2, -2) * np.sin(np.pi * f))) for f in (0, .25, .5, .75, 1)] for a, b in zip(NL, NT)], 7 * K, nada, (1, .3, .3), True, 1.8)
D0, D1 = [(1040, 214), (1060, 224), (1080, 238), (1096, 252), (1108, 266)], [(1048, 206), (1076, 208), (1101, 216), (1118, 234), (1128, 258)]
for s_ in (1, -1): chapa(m, 'corpo', [[p(s_ * w * (1 - f) + s_ * .4, X0 * (1 - f) + X1 * f, Y0 * (1 - f) + Y1 * f) for (X0, Y0), (X1, Y1) in zip(D0, D1)] for f, w in ((0, 6), (.5, 5), (1, 0))], 2 * K, lambda t: (t.cor(RS), t.cor(RSE, t.c > .86), t.img)[-1], (s_, .2, 0), False, 1.4)
def leque(t): t.cor(RS); t.cor(VD, t.c > .46 + .1 * np.sin(5 * t.r)); t.cor(VDE, t.c > .9); return t.img
LL, LT = [(6, 1174, 378), (16, 1192, 388), (29, 1216, 397), (39, 1238, 414), (41, 1255, 436), (35, 1265, 460), (28, 1267, 480)], [(0, 1180, 406), (2, 1186, 424), (8, 1198, 444), (16, 1216, 458), (23, 1236, 467), (27, 1254, 476), (27.6, 1267, 482)]
chapa(m, 'cauda2', [[p(*(np.array(a, float) * (1 - f) + np.array(b, float) * f + V(0, 2, -4) * np.sin(np.pi * f))) for f in (0, .33, .66, 1)] for a, b in zip(LL, LT)], 6 * K, leque, (0, 1, .5), True, 1.8)
# ---- coroa de galhos
fz = lambda o, L, r, par=True, ponta=False: friso(m, o, [p(*q) for q in suave(np.array(L, float), 2)], r * K, galho, par, 7, ponta=ponta)
CA = suave(np.array([(0, 925, 209), (17, 931, 206), (28, 944, 201), (32, 960, 195), (26, 976, 189), (13, 987, 184), (0, 991, 182)], float), 2); friso(m, 'vela', [p(-a, X, Y) for a, X, Y in CA[:0:-1]] + [p(*q) for q in CA], 3.6 * K, galho, False, 7)
def raiz(o, L, rs, par): Q = np.array([p(*q) for q in L]); m.tubo(o, [(*q, r * K, r * K) for q, r in zip(Q, rs)], galho, 7, (.3, .2, 1), par, livre=not par, tang=list(uni(np.gradient(Q, axis=0))))
raiz('vela', [(0, 924, 213), (0, 929, 196), (0, 937, 176), (0, 953, 157), (0, 974, 137)], (4.4, 4.2, 4.6, 3.6, 2.2), False); raiz('vela', [(0, 938, 175), (0, 948, 172), (0, 961, 170)], (3, 2.6, 1.4), False)
raiz('vela', [(32, 957, 197), (36, 984, 184), (45, 1022, 172), (59, 1072, 158), (76, 1124, 143), (96, 1180, 127)], (4.4, 4.6, 3.8, 3.2, 2.8, 2.6), True); raiz('vela', [(37, 988, 183), (43, 992, 173), (47, 999, 162)], (3.4, 2.8, 1.2), True); raiz('vela', [(56, 1060, 162), (58, 1070, 168), (60, 1078, 178)], (2.6, 2.4, 3), True)
def nozinho(c, e, r, par):
    c, e = V(*c), uni(V(*e))
    for i in (-1, 1): b = c + e * r * .5 * i; m.tubo('vela', [(*(b + e * r * h), r * w, r * w) for h, w in ((-.46, .7), (-.2, 1), (.2, 1), (.46, .7))], galho, 8, (.3, .2, 1), par, livre=not par, tang=[tuple(e)] * 4, dens=.8)
nozinho(p(0, 926, 205), (0, 1, -.35), 6.4 * K, False); nozinho(p(32, 960, 195.5), (.1, .3, -1), 6 * K, True)
# ---- vela de pano
T = np.array((0, 1089, 64.)); BD = suave(np.array([(0, 966, 164), (24, 990, 169), (48, 1040, 164), (72, 1112, 147), (97, 1181, 127), (78, 1168, 150), (50, 1157, 178), (23, 1153, 194), (0, 1153, 201)], float), 2); C0 = np.array((0, 1085, 160.))
def vela(t): t.cor(CR); q = abs(t.c - .5) < .012 + .03 * (1 - t.r); t.cor(RS, (t.r > .94) | (t.r < .05)); t.cor(RS, q); t.cor(CRE, (t.c > .52) & (t.r > .5) & (t.c < .66)); return t.img
GV = chapa(m, 'vela', [[p(*(T * (1 - r) + b * r + (C0 - (T + b) / 2) * .22 * np.sin(np.pi * r))) for b in BD] for r in (0.02, .2, .4, .6, .8, 1)], 2.6 * K, vela, (0, 1, 0), True, 1.6)
def ponta(c, d, par): c, d = V(*c), uni(V(*d)); m.tubo('vela', [(*(c + d * h * K), r * K, r * K) for h, r in ((-5, 3), (0, 4.4), (6, 7), (11, 5.6), (14, 0))], rosa, 9, (.2, .3, 1), par, tampa=False, livre=not par, tang=[tuple(d)] * 5)
ponta(p(0, 1089, 66), (0, 1, 0), False); ponta(p(96, 1179, 127), (.75, .1, -.5), True); ponta(p(0, 1152, 199), (0, -.8, -.5), False)
# ---- movimento: nada no ar e mergulha de bico
anima_voa(m, .20, bate=15., golpe='mergulho', queda='costas', deita={'corpo': (36, -16, 12), 'cabeca': (-14, 12, 6), 'cauda1': (-8, 0, 0), 'cauda2': (-10, 0, 0), **par('asa', 0, 0, 24)}, mexe={'vela': (3, 0, 2)})
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 6, 15 * K, 11.4 * K; OC, NO = rv.pousa(m, cara, 32 * K, y_(226.5), 6 * K); print('olho', OC, NO); NO = uni(NO * V(1, .4, 1.05))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'a44cb4', 'f59cb6', '24101c', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('botolume', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(12 * K, 4), fim=round(z_(930), 4), k=.08, teto=round(LB + 3 * K, 4), pintada=0), iris=[[214, 140, 226], [156, 74, 172], [92, 34, 108]], longe=4.8); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 4, .004)
CARAS = rv.caras(dict(abre=1.8, bravo=.15, pupila=.9, boca=0, sorriso=0), feliz=dict(boca=.8, arco=.8, sorriso=0), animado=dict(boca=1., sorriso=0), bravo=dict(boca=.6, sorriso=0), piscadinha=dict(boca=.3, sorriso=0), dormindo=dict(boca=0, arco=.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
