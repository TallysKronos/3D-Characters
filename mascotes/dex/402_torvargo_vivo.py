"""402 Torvargo, adulto Sombra: javali-golem roxo-escuro de corcunda alta, bracos enormes com braceletes vermelhos e pernas curtas, juba lilas em pontas, presas creme em gancho, peito creme em duas camadas de bico, meia concha vermelha com vareta creme e dois nos cobrindo o ombro direito, fitas vinho no lado esquerdo e rabo trancado de bandeirola. A arte so mostra a boca fechada: nao tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=792; focinho em 788)."""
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
_RX, _LI, _VM, _CR, _VN = ('4d4755', '2d2833'), ('7a6c88', '554a62'), ('ec5b57', 'a7353a'), ('f8e4ce', 'c5b09e'), ('b3203c', '7a1428')
roxo, lilas, verm, creme, vinho = (dupla(*c) for c in (_RX, _LI, _VM, _CR, _VN)); RX, RXE, LI, LIE, VM, VME, CR, CRE, VN, VNE, TINTA = map(c1, (*_RX, *_LI, *_VM, *_CR, *_VN, '17131c'))
R = Regua(.0070, 1070, 468); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Torvargo', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
quadrupede(m, p(0, 1128, 330), p(0, 1062, 310), p(0, 1008, 304), p(74, 1066, 290), p(98, 1078, 346), p(107, 1046, 424), p(42, 1128, 348), p(46, 1140, 408), p(48, 1142, 440))
m.osso('concha', 'tronco', p(-60, 1050, 262)); m.osso('fita1', 'quadril', p(62, 1106, 304)); m.osso('cauda1', 'quadril', p(6, 1150, 318)); m.osso('cauda2', 'cauda1', p(8, 1206, 268))
mc = lambda o, L, cor, h=.6, par=True, n=7, v=2: P.mc(o, L, cor, h, n, par, v)
# ---- corpo de corcunda
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, t.n[..., 1] < -.35); t.cor(RXE, (X > 1050) & (abs(Y - 286 - .18 * a) < 1.3)); q = (X < 1046) & poli(a, Y, [(-1, 316), (62, 330), (64, 352), (30, 392), (-1, 415)]); t.cor(CR, q); t.cor(CRE, q & (Y > 384 - .5 * a)); return t.img
corpo(m, R, [(a, b, c, d, w * K) for a, b, c, d, w in [(1166, 330, 1162, 344, 0), (1160, 300, 1150, 376, 44), (1142, 260, 1130, 396, 66), (1112, 234, 1092, 398, 80), (1076, 228, 1052, 394, 84), (1040, 238, 1018, 378, 78), (1012, 260, 994, 352, 58), (994, 284, 982, 332, 32), (984, 300, 980, 316, 0)]], (2., 4.2), (30, 31), pele, 1.7)
# ---- peito creme em duas camadas de bico
def pei(t): t.cor(CR); t.cor(CRE, (t.r > .62 + .3 * abs(t.c - .5)) | (abs(t.c - .5) > .42)); return t.img
CA = np.linspace(-1, 1, 9)
for L, e in ((((340, 988, 58, 0, 1016), (364, 998, 62, -10, 1026), (388, 1020, 42, -14, 1040), (412, 1042, 5, -4, 1046)), 4), (((326, 966, 36, 0, 990), (340, 970, 58, -4, 1004), (356, 978, 50, -14, 1004), (374, 992, 5, -2, 996)), 4)):
    chapa(m, 'tronco', [[p(c * w, X + (Xl - X) * abs(c) ** 2., Y + dy * abs(c)) for c in CA] for Y, X, w, dy, Xl in L], e * K, pei, (0, -.2, 1), False, 2.)
# ---- bracos enormes
def br(t): t.cor(RX); t.cor(RXE, t.n[..., 0] * np.sign(t.x) < -.5); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((66, 1066, 262, 26, 36), (80, 1068, 288, 29, 37), (91, 1073, 318, 25, 31), (98, 1077, 344, 23, 26), (102, 1069, 372, 22, 25), (105, 1056, 402, 22, 24), (107, 1044, 426, 25, 27), (108, 1034, 444, 29, 33), (108, 1030, 460, 28, 34), (108, 1032, 468, 23, 28))], (342, 420), br, 1.6, 12)
def cano_(o, L, cor, n=9, par=True, dens=1., f=(1, 0, 0), tampa=True):
    PT = np.array([p(*q[:3]) for q in L]); T = uni(np.gradient(PT, axis=0)); m.tubo(o, [(*q, w[3] * K, w[4] * K) for q, w in zip(PT, L)], cor, n, f, par, dens, livre=not par, tang=[tuple(t) for t in T], corte=[uni(np.cross(t, V(*f) - t * (V(*f) @ t))) for t in T], tampa=tampa)
def bra(t): t.cor(VM); t.cor(VME, t.n[..., 0] * np.sign(t.x) < -.35); return t.img
E0, E1 = np.array((97.5, 1078, 344.)), np.array((106, 1050, 414.)); e_ = lambda f: tuple(E0 + (E1 - E0) * f)
for L in (((0, 26), (.02, 31), (.22, 32), (.24, 27)), ((.18, 28), (.80, 28.4)), ((.76, 28), (.78, 32.4), (.98, 32), (1., 26))): cano_('antebraco', [(*e_(f), r, r * 1.06) for f, r in L], bra, 12, True, 1.4)
for d, X, h in ((-27, 1016, -2), (-10, 1000, 0), (10, 998, 0), (27, 1008, 0)):
    a = 108 + d; elip(m, 'mao', p(a, X + 8, 448), (9.6 * K, 11 * K, 14 * K), roxo, True, 7); mc('mao', [(a, X + 4, 444, 9), (a + d * .06, X - 7, 449, 8.4), (a + d * .10, X - 13, 459, 5), (a + d * .10, X - 12, 468, 0)], creme, .9, True, 7)
# ---- pernas curtas de dois dedos
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((36, 1122, 332, 32, 38), (43, 1122, 362, 33, 38), (47, 1128, 390, 29, 31), (46, 1138, 410, 20, 22), (46, 1142, 428, 18.4, 19), (47, 1138, 446, 22, 25), (47, 1135, 460, 25, 29), (47, 1135, 468, 24, 28))], (404, 438), br, 1.5, 11)
for d in (-12.4, 12.4): m.tubo('pe', [(*p(47 + d * f, X, Y), u * K, v * K) for f, X, Y, u, v in ((.8, 1120, 440, 5, 4), (.9, 1116, 447, 10, 11), (1, 1113, 456, 12.4, 15), (1.05, 1111, 464, 13, 17), (1.05, 1111, 468, 12.4, 16.4))], creme, 9, par=True, dens=1.4)
# ---- manto escuro: abas em ponta nos ombros e saia de pontas atras
def aba(t): t.cor(RX); t.cor(RXE, (t.beira < 1.5 * K) & (t.r > .5) | (t.r > .80)); return t.img
placa3(m, p, K, 'tronco', [(40, 1030, 236), (52, 1056, 226), (56, 1086, 226), (48, 1118, 236)], [(74, 1022, 262), (94, 1048, 250), (98, 1084, 250), (82, 1122, 262)], [(80, 1022, 300), (106, 1050, 292), (102, 1078, 316), (88, 1124, 298)], 4, aba, (.8, .5, 0), 10, (0, .3, .62, .85, 1), 1.6)
for q in ([(12, 1150, 292, 26), (18, 1168, 330, 21), (26, 1172, 374, 0)], [(46, 1136, 288, 26), (56, 1150, 322, 18), (62, 1150, 356, 0)]): mc('quadril', q, roxo, .5)
mc('quadril', [(0, 1154, 288, 22), (0, 1170, 312, 14), (0, 1174, 334, 0)], roxo, .5, False)
# ---- cabeca: testa baixa, focinho de disco, queixo creme
C = Riso(P, [((0, 299, 992), (36, 25, 34, 40, 34), 2.3), ((0, 317, 964), (17, 11, 17, 29, 42), 2.6)], 1000., 905., ([936, 985], [318, 303]), (334, 14, 8)); OV, KO = [], 58 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 985; t.cor(RX); t.cor(RXE, t.n[..., 1] < -.55); q = f & (Y > 328.5 + .05 * a); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.62)); t.cor(TINTA, f & (a < 20) & (abs(Y - 328.5) < .9)); d = X < 939.5; t.cor(LI, d & (abs(np.hypot(a / 15, (Y - 318) / 10) - .96) < .05)); t.cor(TINTA, d & (np.hypot((a - 6 - .25 * (Y - 317)) / 2.1, (Y - 317) / 4.2) < 1)); olho_solto(t, OV, KO, '4cc89a', '17131c', 'dff2e4'); return t.img
C.pele((C.costas(), 1024, 1018, 1008, 996, 984, 974, 965, 958, 951, 945, 940.4, 937.2, 935.8, C.ponta()), cara, 3.4)
mc('cabeca', [(6, 950, 297, 5.4), (17, 957, 290, 7), (31, 970, 284, 7), (50, 990, 274, 0)], lilas, .7)      # sobrancelha
for q in ([(20, 984, 284, 13), (28, 987, 270, 10.4), (33, 990, 251, 0)],): mc('cabeca', q, roxo, .55)
for q in ([(28, 980, 290, 13), (46, 986, 289, 11), (68, 998, 290, 0)], [(30, 978, 306, 14), (50, 984, 311, 12), (70, 996, 318, 0)], [(30, 976, 320, 13), (46, 980, 330, 10), (57, 988, 345, 0)], [(22, 970, 328, 11), (32, 971, 341, 8.4), (36, 974, 358, 0)]): mc('cabeca', q, lilas, .55)
mc('cabeca', [(13, 952, 320, 6.6), (22, 953, 324, 8.4), (33, 959, 323, 9), (41, 966, 315, 7.4), (44, 969, 298, 0)], creme, .95, True, 9, 3); mc('cabeca', [(20, 953, 322, 7), (24, 954, 314, 5), (26, 955, 307, 0)], creme, .95, True, 7, 1)
# ---- meia concha no ombro direito: arco de fora, beira da frente e beira de tras
AR = SV([(38, 1102, 214), (8, 1080, 203), (-24, 1058, 202), (-60, 1034, 218), (-92, 1012, 250), (-112, 1000, 288), (-123, 996, 324), (-126, 1000, 350)], 2)
FR = SV([(38, 1102, 214), (12, 1062, 236), (-6, 1026, 262), (-34, 992, 272), (-66, 974, 286), (-94, 972, 306), (-114, 982, 330), (-126, 1000, 350)], 2)
TR = SV([(40, 1102, 212), (12, 1118, 218), (-22, 1128, 232), (-66, 1122, 246), (-104, 1112, 268), (-122, 1082, 300), (-127, 1042, 330), (-126, 1000, 350)], 2)
def con(t): t.cor(VM); t.cor(VME, (t.r > .82) | (t.r > .70) & (t.c > .5)); return t.img
CR_ = (0, .25, .5, .75, 1); av = lambda t: t.cor(c1('4b1113')).img; NF = (-.5, .4, .75); vela(P, 'concha', AR, FR, con, 4.4, NF, False, CR_, 7, 1.9, 1, av); vela(P, 'concha', AR, TR, con, 4.4, (-.75, .6, -.25), False, CR_, 20, 1.7, 1, av)
VR = []
for i in range(3, 12): w = np.sin(np.pi * i / (len(AR) - 1)); q = np.array(p(*(AR[i] * .70 + FR[i] * .30))) + V(*NF) * (7 * .81 * w + 5) * K; VR.append(q)
VR = np.array(VR); P.fio('concha', VR, 4.8, lambda t: t.cor(CR).img, False, 7, None)
def no_(i, r):
    d = uni(VR[min(i + 1, len(VR) - 1)] - VR[i - 1]); f = V(0, 1, 0)
    for s in (-.55, .55): m.tubo('concha', [(*(VR[i] + d * (s + h) * r * K), r * w * K, r * w * K) for h, w in ((-.5, .72), (-.25, 1), (.25, 1), (.5, .72))], verm, 10, tuple(f), livre=True, tang=[tuple(d)] * 4)
no_(1, 10); no_(6, 10)
# ---- fitas vinho do lado esquerdo
for L, n in (([(66, 1104, 300), (80, 1150, 336), (92, 1196, 368), (100, 1232, 398)], (17, 20)), ([(60, 1108, 308), (68, 1142, 356), (76, 1172, 396), (80, 1194, 430)], (15, 18))):
    Q = SV(L, 2); vela(P, 'fita1', [(a, X, Y - n[0] * w * .5) for (a, X, Y), w in zip(Q, np.linspace(.5, 1.3, len(Q)))], [(a - 4, X - n[1] * w * .5, Y + n[1] * w * .4) for (a, X, Y), w in zip(Q, np.linspace(.5, 1.3, len(Q)))], vinho, 3, (.8, .2, .3), False, (0, .5, 1))
# ---- rabo trancado com bandeirola
BR = SV([(4, 1146, 316), (6, 1166, 325), (8, 1186, 320), (9, 1198, 302), (9, 1202, 284), (9, 1208, 268)], 3); M.tranca('cauda1', BR, 7.4, (roxo, dupla('3c3644', '241f2a')), 9); M.no('cauda2', (9, 1210, 265), uni(V(0, .6, -.5)), 9.6, roxo, False, 2)
def ban(t): t.cor(VM); t.cor(VME, t.r > .74); return t.img
vela(P, 'cauda2', [(3, 1210, 254), (-6, 1236, 244), (-14, 1258, 246), (-20, 1282, 256)], [(14, 1218, 270), (22, 1238, 276), (30, 1256, 284), (38, 1276, 298)], ban, 3.4, (.5, .75, .2), False, (0, .33, .67, 1)); m.pecas[-1]
# ---- movimento: passo de gorila e patada que abre passagem
anima_quadrupede(m, 22, nuca=.2, bote='garra', queda='barriga', marcha='passo', deitado={**par('braco', -44, 0, 12), **par('antebraco', -4), **par('mao', 46), **par('coxa', 52, 0, 18), **par('canela', -36), **par('pe', -8), 'cabeca': (4, 8, 4)}, mexe={'concha': (.8, .6, .8), 'fita1': (4, 5, 0), 'cauda1': (2, 6, 0), 'cauda2': (4, 8, 0)}, tempos=dict(espera=2.9, andar=1.25, ataque=1.35))
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 18 * K, y_(302), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.75, .3, 1))
MED = rv.medidas('torvargo', OV[0], OV[1], KO, iris=[[150, 240, 200], [70, 206, 156], [28, 120, 90]], longe=6.); MED['olho'] = plano(OV, 18)
CARAS = rv.caras(dict(abre=1.3, bravo=1.3, pupila=.7, boca=0, sorriso=0), bravo=dict(bravo=1.6), assustado=dict(abre=1.8, bravo=0), animado=dict(bravo=.4), triste=dict(bravo=0), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so de traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
