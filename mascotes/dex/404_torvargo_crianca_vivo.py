"""404 Torvargo crianca, Sombra: leitao-javali atarracado de papel dobrado, manto coral de quinas que nasce em bico na testa, sobe em barbatana e termina em duas pontas atras, sobrancelhas e bochechas lilas em pontas, presinhas creme, barriga creme e rabo trancado de bandeirola. A arte so mostra a boca fechada: nao tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=742)."""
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
_RX, _LI, _VM, _CR = ('5e4d5f', '3d323f'), ('8d7488', '695768'), ('fc7672', 'b84c4e'), ('fbe7cf', 'cdb19b')
roxo, lilas, verm, creme = (dupla(*c) for c in (_RX, _LI, _VM, _CR)); RX, RXE, LI, LIE, VM, VME, CR, CRE, TINTA = map(c1, (*_RX, *_LI, *_VM, *_CR, '1a141c'))
R = Regua(.0042, 1050, 497); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Torvargo crianca', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
quadrupede(m, p(0, 1140, 375), p(0, 1040, 370), p(0, 985, 368), p(62, 1020, 385), p(74, 998, 428), p(72, 980, 462), p(58, 1142, 385), p(70, 1156, 428), p(70, 1166, 462))
m.osso('orelha', 'cabeca', p(66, 988, 332), True); m.osso('cauda1', 'quadril', p(0, 1176, 322)); m.osso('cauda2', 'cauda1', p(0, 1204, 236))
mc = lambda o, L, cor, h=.6, par=True, n=7, v=2: P.mc(o, L, cor, h, n, par, v)
# ---- corpo roxo de barriga creme
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, t.n[..., 1] < -.35); q = Y > I(X, [950, 990, 1045, 1108, 1122, 1126], [404, 414, 426, 394, 436, 470]); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.6)); return t.img
corpo(m, R, [(a, b, c, d, w * K) for a, b, c, d, w in [(1196, 385, 1190, 405, 0), (1190, 350, 1180, 436, 46), (1165, 322, 1150, 446, 68), (1120, 296, 1105, 448, 77), (1070, 284, 1062, 456, 79), (1020, 292, 1015, 456, 77), (985, 314, 985, 446, 64), (960, 340, 962, 430, 42), (948, 370, 950, 400, 0)]], (2., 4.2), (5.2, 6.8), pele, 1.7)
# ---- pernas curtas
def pf(t): t.cor(RX); t.cor(RXE, t.n[..., 0] * np.sign(t.x) < -.5); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((60, 1020, 376, 28, 38), (70, 1010, 408, 28, 34), (74, 995, 434, 24, 27), (73, 982, 456, 23, 26), (72, 974, 476, 28, 30), (72, 970, 490, 31, 34), (72, 970, 497, 29, 32))], (426, 460), pf, 1.5, 12)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((54, 1142, 372, 32, 44), (64, 1148, 405, 32, 41), (69, 1156, 432, 26, 29), (70, 1166, 456, 22, 24), (70, 1168, 476, 26, 28), (70, 1168, 490, 28, 31), (70, 1168, 497, 26, 29))], (426, 460), pf, 1.5, 12)
def ded(o, a, X, w): m.tubo(o, [(*p(a, X + dx, Y), w * u * K, w * v * K) for dx, Y, u, v in ((8, 470, .4, .3), (4, 476, .8, .9), (0, 485, 1, 1.2), (-2, 493, 1.04, 1.32), (-2, 497, .98, 1.26))], creme, 9, par=True, dens=1.4)
for a, X in ((50, 952), (72, 946), (94, 952)): ded('mao', a, X, 11)
for a in (56, 84): ded('pe', a, 1150, 13.6)
# ---- manto coral: uma pele so, da testa ate as duas pontas de tras (crista, quina, quina, beira)
MT = [((899, 391),) * 1 + ((2, 899, 390), (4, 900, 389), (6, 902, 388)), ((896, 360), (9, 898, 361), (17, 907, 363), (23, 919, 361)), ((902, 326), (17, 909, 329), (31, 924, 336), (42, 940, 338)), ((925, 288), (24, 932, 293), (48, 948, 305), (60, 966, 318)), ((972, 252), (28, 976, 259), (64, 988, 282), (80, 1004, 326)), ((1030, 231), (30, 1034, 239), (72, 1042, 262), (90, 1042, 328)), ((1092, 220), (14, 1080, 236), (73, 1082, 262), (92, 1080, 318)), ((1076, 251), (30, 1092, 256), (71, 1104, 273), (92, 1112, 328)), ((1123, 270), (26, 1126, 276), (66, 1132, 296), (94, 1148, 346)), ((1158, 311), (24, 1160, 316), (64, 1170, 334), (98, 1184, 359)), ((1180, 334), (24, 1184, 338), (64, 1198, 354), (100, 1218, 378))]
G = []
for c, q1, q2, e in MT:
    L = [np.array(x, float) for x in ((0, *c), q1, q2, e)]; o = [L[0], (L[0] + L[1]) / 2, L[1], (L[1] + L[2]) / 2, L[2], (L[2] + L[3]) / 2, L[3]]; o += [L[3] * (.94, 1, 1) + (0, -1, 1.5), L[2] * (.8, 1, 1) + (0, 0, 12), L[0] + (0, 4, 14)]; G.append([p(*x) for x in o])
G = np.array(G); G = np.stack([G[i // 2] if i % 2 == 0 else (G[i // 2] + G[i // 2 + 1]) / 2 for i in range(2 * len(G) - 1)]); u = np.arange(len(G)) / 2; c_ = 1 - np.clip((u - 3) / 1.6, 0, 1); q_ = np.clip((u - 7) / 2.5, 0, 1) * .8
W = np.stack([q_, 1 - c_ - q_, c_], -1)
def man(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VM); t.cor(VME, t.n[..., 1] < -.3); t.cor(VME, (Y > I(X, [896, 942, 1004, 1042, 1080, 1112, 1148, 1184, 1218], [380, 326, 312, 314, 304, 314, 333, 347, 368])) & (X > 930)); return t.img
couro(m, ['quadril', 'tronco', 'cabeca'], G, np.repeat(W[:, None], G.shape[1], 1), man, 2., tuple(p(0, 1050, 330)))
# ---- cabeca: testa larga, focinho de disco
C = Riso(P, [((0, 376, 955), (54, 44, 48, 50, 48), 2.3), ((0, 402, 913), (32, 20, 21, 23, 40), 2.7)], 960., 850., ([892, 950], [402, 380]), (424, 20, 8)); OV, KO = [], 92 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 950; t.cor(RX); t.cor(RXE, t.n[..., 1] < -.6); q = f & (Y > 420 - .10 * a) & (X > 899); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.75)); t.cor(TINTA, f & (a < 27) & (abs(Y - 420 + .10 * a) < 1.1)); d = X < 897; t.cor(LIE, d & (abs(np.hypot(a / 27, (Y - 402) / 16) - .97) < .04)); t.cor(TINTA, d & (np.hypot((a - 14 - .3 * (Y - 405)) / 3.2, (Y - 405) / 5.6) < 1)); t.cor(LI, f & (Y < 377 - .42 * a) & (a > 4)); olho_solto(t, OV, KO, '4cc89a', '1a141c', 'eaf6ec'); return t.img
C.pele((C.costas(), 1000, 994, 984, 972, 960, 948, 936, 926, 916, 907, 900, 895, 892, C.ponta()), cara, 3.4)
mc('cabeca', [(17, 903, 377, 6), (36, 914, 361, 9), (62, 945, 346, 12), (86, 990, 337, 10), (104, 1036, 345, 0)], lilas, .6)      # sobrancelha comprida
for q in ([(48, 950, 372, 17), (82, 980, 366, 15), (118, 1042, 380, 0)], [(48, 948, 392, 15), (74, 972, 400, 12), (102, 1008, 417, 0)], [(46, 960, 352, 14), (76, 1000, 352, 12), (98, 1034, 362, 0)]): mc('cabeca', q, lilas, .55)
mc('orelha', [(60, 978, 338, 20), (82, 1000, 316, 21), (100, 1024, 296, 10), (109, 1038, 281, 0)], roxo, .42); mc('orelha', [(68, 978, 330, 9), (87, 997, 314, 12), (101, 1018, 297, 6), (107, 1032, 286, 0)], lambda t: t.cor(RXE).img, .4)
mc('cabeca', [(27, 906, 411, 7), (38, 910, 412, 9), (47, 917, 404, 7.4), (50, 924, 387, 0)], creme, .95, True, 9, 3)
# ---- rabo trancado com bandeirola dobrada
BR = SV([(0, 1168, 326), (0, 1188, 318), (0, 1199, 298), (0, 1192, 268), (0, 1194, 250), (0, 1204, 236)], 3); M.tranca('cauda1', BR, 10.5, (roxo, lilas), 8); M.no('cauda2', (0, 1210, 232), uni(V(0, .6, -.6)), 12, roxo, False, 3)
def ban(t): t.cor(VM); t.cor(VME, t.c > .74); return t.img
ch = lambda A, B, d=0: [tuple(np.array(A) * (1 - c) + np.array(B) * c + np.array((0, -d, 0)) * (1 - abs(2 * c - 1))) for c in (0, .25, .5, .75, 1)]
chapa(m, 'cauda2', [[p(*q) for q in l] for l in (ch((-4, 1213, 222), (5, 1220, 236)), ch((-10, 1236, 194), (10, 1250, 234)), ch((-16, 1268, 184), (18, 1276, 236), 1), ch((-24, 1306, 180), (26, 1306, 239), 28))], 4 * K, ban, (.7, .4, .4), False, 2.4)
# ---- movimento: trote e cabecada que empurra
anima_quadrupede(m, 24, nuca=.3, bote='mordida', queda='barriga', marcha='trote', deitado={**par('braco', -46, 0, 16), **par('antebraco', -4), **par('mao', 48), **par('coxa', 48, 0, 18), **par('canela', -36), **par('pe', -8), 'cabeca': (4, 8, 4)}, mexe={'orelha': (4, 0, 5), 'cauda1': (2, 7, 0), 'cauda2': (4, 9, 0)}, tempos=dict(espera=2.4, andar=.8, ataque=1.15))
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 37 * K, y_(376), 5 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .3, 1))
MED = rv.medidas('torvargocrianca', OV[0], OV[1], KO, iris=[[160, 244, 206], [76, 208, 160], [30, 124, 94]], longe=5.4); MED['olho'] = plano(OV, 14)
CARAS = rv.caras(dict(abre=1.5, bravo=1.1, pupila=.75, boca=0, sorriso=0), bravo=dict(bravo=1.6), assustado=dict(abre=1.9, bravo=0), animado=dict(bravo=.2), triste=dict(bravo=0), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so de traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
