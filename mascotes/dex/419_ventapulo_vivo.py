"""419 Ventapulo, jovem Vento (linha Saci / Saciventim): diabrete que voa, corpo redondo escuro com caracol creme que desce para o rabo de vento, asas de morcego vermelhas de vareta creme, gorro-pipa enorme jogado para um lado, tufos dos lados, espiral vermelha na bochecha e riso de duas presas.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=750)."""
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
_PR, _VM, _CR = ('543b37', '3a2622'), ('d7383b', '9d2a2c'), ('fce7cf', 'dcb698')
preto, verm, creme = (dupla(*c) for c in (_PR, _VM, _CR)); PR, PRE, VM, VME, CR, CRE, TINTA, GOELA, LING, FOR = map(c1, (*_PR, *_VM, *_CR, '1a0e0e', '8a1c20', 'f05c56', '6e1c1e'))
R = Regua(.0034, 1025, 440); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Ventapulo', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
m.osso('corpo', None, p(0, 1027, 274)); m.osso('cabeca', 'corpo', p(0, 1022, 226)); m.osso('queixo', 'cabeca', p(0, 1018, 204)); m.osso('gorro', 'cabeca', p(0, 1018, 156)); m.osso('asa', 'corpo', p(48, 1048, 240), True); m.osso('cauda1', 'corpo', p(22, 1042, 338)); m.osso('cauda2', 'cauda1', p(-8, 1014, 381))
mc = lambda o, L, cor, h=.6, par=True, n=7, v=2: P.mc(o, L, cor, h, n, par, v)
# ---- corpo em bola com caracol creme de um lado so
def bar(t):
    a, X, Y = t.x / K, R.X(t.z), R.Y(t.y); t.cor(PR); t.cor(PRE, t.n[..., 1] < -.5); t.cor(CR, (X < 1030) & risco(a, Y, [(-8, 336, 12), (-34, 318, 11), (-45, 300, 10.4), (-38, 282, 10), (-18, 269, 9.8), (6, 266, 9.8), (25, 274, 9), (30, 286, 7), (20, 296, 4), (4, 299, .5)])); return t.img
sem_espelho(m, 'corpo', 'cabeca', [(0, y_(Y), z_(X), w * K, d * K) for Y, X, w, d in ((226, 1034, 0, 0), (229, 1034, 25, 20), (235, 1032, 42, 32), (244, 1028, 56, 46), (257, 1027, 65, 55), (275, 1028, 66.5, 57), (293, 1028, 63, 55), (309, 1027, 53, 47), (321, 1026, 38, 35), (329, 1025, 22, 21), (333, 1025, 0, 0))], bar, 2.2, n=22)
def rab(t): g = ang(t); t.cor(PR); t.cor(PRE, (g < -20) & (g > -160)); q = (g > 8) & (g < 172); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.55)); return t.img
cobra(P, ('corpo', 'cauda1', 'cauda2'), [(-4, 1022, 318, 24), (14, 1036, 334, 16), (36, 1056, 346, 13.4), (46, 1066, 358, 12.6), (32, 1052, 369, 12), (6, 1028, 376, 11.6), (-20, 1002, 385, 11), (-30, 992, 397, 10), (-14, 1008, 408, 9), (10, 1032, 416, 8.2), (18, 1040, 426, 7), (6, 1028, 434, 5), (-16, 1008, 437, .2)], (.24, .56), rab, 12, .8, olha=(.35, 0, 1))
# ---- cabeca, riso de duas presas e espirais
C = Riso(P, [((0, 187, 1022), (50, 42, 47, 46, 46), 2.4), ((0, 198, 986), (13, 9, 26, 21, 28), 2.2)], 1018., 930., ([965, 1010], [199, 188]), (204, 25, 14)); C.alto = 7.; BO = []
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1020; t.cor(PR); t.cor(PRE, t.n[..., 1] < -.7); w = np.stack([abs(t.x), t.y, t.z], -1); d, e = (a - 41, Y - 203) if not BO else ((w - BO[0]) @ BO[2] / K, -(w - BO[0]) @ BO[3] / K); q = np.hypot(d, e); g = np.degrees(np.arctan2(e, d)) / 360; t.cor(VM, f & (q < 12)); t.cor(PR, f & (q < 9.4) & (q > 1.6) & (((q / 6. - g) % 1) < .30)); C.boca(t, X, Y, a, 1000, TINTA, GOELA, LING); return t.img
C.pele((C.costas(), 1064, 1058, 1048, 1036, 1024, 1012, 1002, 994, 987, 981, 977, 973, 969, C.ponta()), cara, 4.2); C.tampa(lambda t: t.cor(PR).img)
y0 = float(C.bt(16)) - 1.2; m.tubo('cabeca', [(*C.sup(16, y0, .5), 3.2 * K, 2.8 * K), (*C.sup(15.6, y0 + 4, 1.8), 2.4 * K, 2 * K), (*C.sup(15, y0 + 9, 2.2), 0, 0)], dupla('fff6e6', 'e0cdb4'), 7, par=True, tampa=False)
tuf = lambda t: (t.cor(PR), t.cor(PRE, t.n[..., 1] < -.5), t.img)[-1]
for q in ([(34, 1040, 164, 15), (60, 1060, 169, 13), (79, 1076, 160, 8), (87, 1085, 139, 0)], [(38, 1042, 185, 13), (64, 1062, 191, 10), (87, 1086, 181, 0)], [(40, 1038, 203, 11), (58, 1052, 211, 8), (71, 1070, 208, 0)], [(26, 1052, 200, 14), (32, 1072, 210, 10), (36, 1088, 206, 0)], [(22, 1054, 172, 14), (28, 1074, 172, 10), (30, 1092, 160, 0)]): mc('cabeca', q, tuf, .6)
# ---- gorro-pipa: quatro cantos (testa, lado de baixo, nuca, lado de cima) que fecham na ponta
Q0, RR, BB, LL, TT = (np.array(q, float) for q in ((0, 975, 166), (60, 1064, 143), (14, 1070, 118), (-52, 985, 96), (131, 1165, 32)))
def lado_(a, b, n, e): return [a * (1 - f) + b * f + np.array(e) * np.sin(np.pi * f) for f in np.linspace(0, 1, n + 1)[:-1]]
AN = np.array(lado_(BB, LL, 4, (-6, 8, -10)) + lado_(LL, Q0, 5, (-4, -14, 4)) + lado_(Q0, RR, 5, (12, -14, -3)) + lado_(RR, BB, 4, (6, 6, 0)) + [BB]); uQ = 9 / 18
def sec(s, k=1.): c = AN.mean(0); b = c + (AN - c) * k; return [p(*q) for q in b * (1 - s) + TT * s + np.array((-24, -32, -15)) * np.sin(np.pi * s)]
def gor(t):
    u = t.u; t.cor(VM); t.cor(VME, (u > .70) | (u < .16) | (t.v < 0)); t.cor(VME, (u > .56) & (u <= .70) & (t.v < .10)); t.cor(CR, abs(u - U0) < .040 + .012 * t.v); return t.img
L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(AN, axis=0), axis=1))]; U0 = L_[9] / L_[-1]
def solta(o, L, f, dens): G = np.array(L); W = np.zeros((*G.shape[:2], 2)); W[..., 0] = 1; couro(m, [o, 'cabeca'], G, W, f, dens, tuple(G.mean((0, 1)))); m.pecas[-1].update(par=False, livre=True)
solta('gorro', [sec(s) for s in (0, .1, .22, .35, .5, .65, .8, .92, 1)], gor, 2.2); solta('gorro', [sec(.32, .05), sec(.24, .72), sec(0, .95), sec(0)], lambda t: t.cor(FOR).img, 1.2)
elip(m, 'gorro', p(2, 974, 163), (8 * K, 7 * K, 6 * K), verm, False, 9)
# ---- asas de morcego
A_ = SV([(48, 1046, 238), (72, 1066, 220), (96, 1086, 213), (128, 1112, 224), (158, 1134, 247), (184, 1152, 281)], 1); B_ = SV([(60, 1060, 276), (84, 1080, 277), (105, 1100, 294), (126, 1114, 273), (154, 1134, 268), (183, 1152, 282)], 1)
A_ = np.array([(48, 1046, 238), (60, 1056, 228), (72, 1066, 220), (96, 1086, 213), (112, 1099, 217), (128, 1112, 224), (144, 1123, 234), (158, 1134, 247), (172, 1144, 263), (184, 1152, 281)], float); B_ = np.array([(58, 1060, 277), (72, 1070, 274), (88, 1083, 279), (105, 1100, 294), (112, 1104, 281), (124, 1112, 273), (139, 1122, 269), (155, 1134, 269), (170, 1144, 274), (184, 1152, 282)], float)
def mem(t): t.cor(VM); t.cor(VME, (t.r < .27) | (t.c > .70) & (t.r < .60)); t.cor(CR, abs(t.r - 1 / 3) < .022 * (1.15 - t.c)); t.cor(CR, (t.r > .35) & (abs(t.c - .30) < .085 * (1.1 - t.r))); return t.img
vela(P, 'asa', A_, B_, mem, 2.6, (0, -.1, 1), True, (0, .25, .5, .75, 1), 3., 2.4)
u = np.linspace(0, 1, len(SV(A_, 2))); M.fio('asa', [tuple(q) for q in SV(A_, 2)], I(u, [0, .15, .33, .6, 1], [12, 8.6, 6, 4, .8]), preto, True, 8)
# ---- movimento: voa batendo as asas e gira no ar
anima_voa(m, .14, bate=24., ritmo=3, golpe='giro', queda='costas', mexe={'gorro': (3, 0, 3), 'cauda1': (4, 0, 6), 'cauda2': (6, 0, 9)}, tempos=dict(espera=2.2, ataque=1.2))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); BO[:] = rv.pousa(m, cara, 40 * K, y_(203), 5 * K); BO[1] = uni(BO[1]); BO[2:] = eixos(BO[1], 0); OC, NO = rv.pousa(m, cara, 25 * K, y_(184), 5 * K); print('olho', OC, NO); NO = uni(NO * V(.8, .4, 1.1)); OC = OC + NO * 1. * K; A, B, GIRO = 14 * K, 13.4 * K, 24
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '9cec9c', _PR[0], '1a0e0e', (-.018, .0012, .0024, .0034, .0040), oval=True)
MED = rv.medidas('ventapulo', OC, NO, KO, dict(y=round(y_(204), 4), z=round(z_(968), 4), l=round(24 * K, 4), fim=round(z_(952), 4), k=.08, teto=round(y_(200), 4), pintada=0), iris=[[204, 250, 196], [156, 236, 156], [92, 180, 98]], longe=5.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14, .0036, oval=True)
CARAS = rv.caras(dict(abre=1.8, bravo=1.3, pupila=.5, boca=1., sorriso=0), feliz=dict(boca=1., arco=.9, bravo=0, sorriso=0), animado=dict(boca=1., bravo=.6, sorriso=0), bravo=dict(bravo=1.7, boca=.7, sorriso=0), assustado=dict(abre=1.9, bravo=0, pupila=.3, boca=.9), piscadinha=dict(boca=1., sorriso=0), triste=dict(boca=0, bravo=0), dormindo=dict(boca=0, arco=.4), desconfiado=dict(boca=0, abre=.7), ferido=dict(boca=.6))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
