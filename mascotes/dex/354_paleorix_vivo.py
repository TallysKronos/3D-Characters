"""354 Paleorix, especial Natureza: guerreiro esguio de placas de osso creme sobre corpo indigo, mascara de bico com dois chifres e losango lilas, capa em duas petalas (verde de um lado, laranja do outro), peitoral com janela em catavento, braco direito que termina numa queixada fossil, braco esquerdo de vertebras com escudo hexagonal de pipa, rabo de vertebras em tranca laranja com folhas penduradas.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=744.5). Sem boca na arte: o bico fica fechado."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import tronco_, cranio
from dragao_pipa import rente_
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
from voo import molde, poli
from lobo_vivo import volta
import rosto_vivo as rv
from potro import mecha as pmecha, perna
from corpos import dois
SV = lambda L, n=2: suave(np.array(L, float), n)
_CR, _IN, _LI, _VD, _LR = ('fdeed8', 'd9b98c'), ('342c62', '221c42'), ('c6abd9', '9478b0'), ('89d9b1', '5aa884'), ('f39427', 'c26c14')
creme, indigo, lilas, verde, laran = (dupla(*c) for c in (_CR, _IN, _LI, _VD, _LR)); CR, CRE, IN, INE, LI, LIE, VD, VDE, LR, LRE, TINTA = map(c1, (*_CR, *_IN, *_LI, *_VD, *_LR, '17122c'))
R = Regua(.00435, 1018, 514); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Paleorix', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
bipede(m, p(0, 1010, 228), p(0, 1012, 198), p(0, 1026, 88), p(42, 1030, 124), p(63, 1036, 194), p(82, 1036, 282), p(26, 1010, 244), p(34, 1010, 336), p(52, 1026, 458))
m.osso('capa', 'tronco', p(20, 1044, 96), True); m.osso('garra', 'antebraco_D', p(-66, 1034, 250)); m.osso('cauda1', 'quadril', p(0, 1026, 240)); m.osso('cauda2', 'cauda1', p(14, 1046, 312)); m.osso('cauda3', 'cauda2', p(46, 1092, 354)); m.osso('folha1', 'cauda3', p(74, 1130, 356)); m.osso('folha2', 'cauda3', p(94, 1158, 382))
def mj(o, L, pinta, ach=.8, par=True, n=7, dens=1.2, v=2): pmecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in L], pinta, ach, par, n, dens, v)
def cano_(o, L, cor, n=9, par=True, dens=1., f=(0, 0, 1), tampa=True):
    P = np.array([p(*q[:3]) for q in L]); T = uni(np.gradient(P, axis=0)); m.tubo(o, [(*q, w[3] * K, w[4] * K) for q, w in zip(P, L)], cor, n, f, par, dens, livre=not par, tang=[tuple(t) for t in T], corte=[uni(np.cross(t, V(*f) - t * (V(*f) @ t))) for t in T], tampa=tampa)
def rosca(o, c, e, R_, r, cor, par=True, n=16, k=7, ach=1.):
    """Argola de osso: e = eixo no mundo."""
    c, w = V(*p(*c)), uni(V(*e)); u = uni(np.cross(V(0, 0, 1) if abs(w[2]) < .8 else V(0, 1, 0), w)); v = np.cross(w, u); P = np.array([c + (u * np.sin(q) + v * ach * np.cos(q)) * R_ * K for q in np.linspace(0, 2 * np.pi, n + 1)]); T = np.gradient(P, axis=0); T[0] = T[-1] = P[1] - P[-2]; T = uni(T); m.tubo(o, [(*q, r * K, r * K) for q in P], cor, k, tuple(w), par, .9, livre=not par, tang=T, corte=[uni(np.cross(t, w)) for t in T], tampa=False)
# ---- corpo indigo, com cadarco laranja nos flancos
TR = [(262, 1012, 1000, 0), (254, 1020, 994, 9), (240, 1030, 987, 20), (222, 1033, 985, 24), (206, 1030, 988, 20), (190, 1028, 990, 17.5), (174, 1032, 990, 21), (156, 1040, 990, 29), (138, 1045, 991, 33), (122, 1044, 997, 32), (110, 1041, 1004, 23), (100, 1037, 1010, 13), (92, 1034, 1014, 10)]; fr, tr = rente_(TR, -1), rente_([(q[0], q[2], q[1], q[3]) for q in TR], 1); sk, st = (lambda a, Y, h=2.: p(a, fr(a, Y, h), Y)), (lambda a, Y, h=2.: p(a, tr(a, Y, h), Y))
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1014; t.cor(IN); t.cor(INE, t.n[..., 1] < -.4); q = f & (Y > 230 - 2.5 * a) & (Y > 196); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.45)); b = ~f & (Y > 214 - .5 * a); t.cor(CR, b); t.cor(CRE, b & (t.n[..., 1] < -.4))
    v = ((Y + 1.35 * a) % 15); q = ~f & (Y < 206) & (Y > 108) & (a < 24 - .10 * abs(Y - 140)); t.cor(CR, q & (v < 10.6)); t.cor(LR, f & (abs(Y - 228 + 2.6 * a) < 2.2) & (Y > 182)); return t.img
tronco_(m, R, [TR[i] for i in (0, 1, 3, 5, 6, 8, 9, 10, 12)], (232, 200), corpo_, 1.8)
for L in ([(30, 1008, 140), (31, 1024, 158), (25, 1020, 176)], [(32, 1026, 140), (31, 1010, 158), (24, 1026, 176)], [(29, 1008, 152), (28, 1022, 168), (20, 1012, 186)], [(29, 1026, 154), (26, 1008, 170), (20, 1022, 188)]): M.fio('tronco', SV([(1.02 * I(Y, [q[0] for q in TR[::-1]], [q[3] for q in TR[::-1]]) * np.sqrt(max(.05, 1 - ((X - I(Y, [q[0] for q in TR[::-1]], [(q[1] + q[2]) / 2 for q in TR[::-1]])) / 24.) ** 2)) + .6, X, Y) for _, X, Y in L], 2), 1.5, laran, True, 5)
# ---- peitoral: duas placas em petala com janela de catavento, bico em V e argola do umbigo
JAN = (138, 17)
def peit(t):
    Y, a = R.Y(t.y), abs(t.x) / K; x = t.x / K; t.cor(CR); t.cor(CRE, (t.beira < .8 * K) & (Y > 150)); d = a + abs(Y - JAN[0]); t.cor(CRE, (a < .8) & (d > JAN[1])); t.cor(IN, d < JAN[1]); g = np.degrees(np.arctan2(Y - JAN[0], x)) % 360; q = d < JAN[1] - 1.8; c = ((g // 45).astype(int) % 2 == 0) ^ (x < 0); t.cor(VD, q); t.cor(LR, q & c); t.cor(CR, q & (np.minimum(g % 45, 45 - g % 45) * np.pi / 180 * np.hypot(x, Y - JAN[0]) < .75)); t.cor(CR, np.hypot(x, Y - JAN[0]) < 3); return t.img
CC = (-1, -.75, -.5, -.25, 0, .25, .5, .75, 1); lin = lambda Y0, w, k, h: [sk(w * c, Y0 + k * abs(c), h * (1 - .4 * abs(c))) for c in CC]
chapa(m, 'tronco', [lin(107, 14, 2, 4), lin(117, 26, 3, 6), lin(129, 32, 3, 7.4), lin(141, 32.6, 2, 7.6), lin(153, 28, -1, 7), lin(165, 18, -3, 5.6), lin(173, 5, -1, 4)], 3 * K, peit, (0, 0, 1), False, 3.2)
def bico_(t): t.cor(CR); t.cor(CRE, t.beira < .8 * K); return t.img
chapa(m, 'tronco', [lin(158 + d, w, -14 * (w / 24), h) for d, w, h in ((8, 25, 3.4), (16, 21, 3.6), (25, 13.5, 3.4), (34, 5, 3), (40, .6, 2.4))], 2.4 * K, bico_, (0, 0, 1), False, 1.8)
rosca('tronco', (0, fr(0, 165, 7), 165), (0, .15, 1), 7, 2.6, creme, False, 14, 7, .62); elip(m, 'tronco', p(0, fr(0, 165, 4), 165), (6 * K, 3.6 * K, 2 * K), indigo, False, 9)
chapa(m, 'quadril', [lin(Y, w, k, h) for Y, w, k, h in ((236, 13, -26, 4), (244, 13, -20, 4.6), (252, 9, -10, 4.4), (262, 1, 0, 2.6))], 2.4 * K, bico_, (0, 0, 1), False, 1.6)
# ---- pescoco e argolas
cano_('cabeca', SV([(0, 1026, 100, 11, 11), (0, 1026, 88, 9.4, 9.8), (0, 1027, 74, 9, 9.6), (0, 1028, 62, 9, 9)], 1), indigo, 11, False, 1.4); rosca('tronco', (0, 1028, 92), (0, 1, .26), 16, 4.6, creme, False, 16, 6, 1.); rosca('tronco', (0, 1026, 103), (0, 1, .30), 18, 3.6, creme, False, 16, 6, .9)
# ---- ombreiras lilas de barra creme
def omb(t): t.cor(LI); t.cor(LIE, t.r > .70); t.cor(CR, (t.r > .86) | (t.beira < 1.8 * K)); return t.img
G = placa3(m, p, K, 'braco', [(20, 1014, 113), (23, 1022, 107), (24, 1032, 104), (22, 1042, 107), (18, 1048, 114)], [(36, 1009, 121), (46, 1019, 112), (50, 1031, 109), (46, 1043, 113), (37, 1052, 123)], [(37, 1009, 136), (50, 1018, 136), (65, 1031, 148), (52, 1045, 138), (38, 1053, 138)], 2.8, omb, (.7, .7, 0), 7, (0, .25, .55, .85, 1), 2.)
forro(m, 'braco', G, (.7, .7, 0), 3.4 * K, indigo)
# ---- capa em duas petalas: por cima verde ou laranja, por baixo o forro indigo
TP = SV([(9, 1038, 86), (30, 1050, 97), (62, 1072, 109), (96, 1100, 122), (120, 1119, 137), (131, 1127, 151)], 2); BX = SV([(24, 1046, 122), (44, 1052, 137), (70, 1070, 147), (98, 1096, 143), (120, 1117, 144), (131, 1127, 151.6)], 2)
for s, o, c, e in ((-1, 'capa_D', VD, VDE), (1, 'capa_E', LR, LRE)):
    def cap(t, c=c, e=e): t.cor(c); t.cor(e, abs(t.r - .30 - .1 * t.c) < .012); q = .80 - .14 * np.sin(np.pi * t.c); t.cor(CR, t.r > q - .07); t.cor(IN, t.r > q); t.cor(CR, (t.r < .035) | (t.c > .985)); return t.img
    G = [[p(s * a, X, Y) for a, X, Y in (np.array(q) * (1 - r) + np.array(b) * r + np.array((0, 7, -5)) * np.sin(np.pi * r) * min(1, np.linalg.norm(np.array(q) - b) / 30) for q, b in zip(TP, BX))] for r in (0, .2, .4, .6, .8, 1)]; chapa(m, o, G, 2.4 * K, cap, (0, .5, 1), False, 1.7)
M.fio('capa', TP, np.linspace(2.6, 1., len(TP)), creme, True, 6)
# ---- bracos
def bra(t): q = volta(t, 60) > -.15; t.cor(IN); t.cor(INE, volta(t, 215) > .55); t.cor(CR, q & (R.Y(t.y) > 126)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((37, 1030, 114, 11, 12), (45, 1031, 134, 11, 12.5), (57, 1034, 174, 8.8, 10), (64, 1036, 196, 8.6, 9.4), (70, 1036, 214, 7, 7))], (194, 280), bra, 1.6, 10)
e_ = lambda a, b: np.array(p(*b)) - np.array(p(*a))
# esquerdo: vertebras de osso com pelo lilas e garra
def seg(t): t.cor(LI); t.cor(LIE, t.n[..., 1] < -.35); q = (t.v < .34 + .08 * np.sin(t.u * 8 * np.pi)) | (t.v > .72 + .07 * np.sin(t.u * 8 * np.pi)); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.35)); return t.img
for Y, a, r, h in ((190, 62, 13.6, 8), (203, 66, 14.6, 9)): cano_('antebraco_E', [(a - h * .2, 1036, Y - h, r * .72, r * .72), (a - h * .1, 1036, Y - h * .5, r, r), (a + h * .1, 1036, Y + h * .5, r, r), (a + h * .2, 1036, Y + h, r * .72, r * .72)], creme, 12, False, 1.1)
for (a0, Y0), (a1, Y1), r in (((68, 210), (75, 236), 12.4), ((74, 236), (80, 262), 11.6), ((80, 262), (84, 284), 11)): cano_('antebraco_E', [(a0 + (a1 - a0) * f, 1036, Y0 + (Y1 - Y0) * f, r * w, r * w) for f, w in ((0, .8), (.12, 1.04), (.35, .80), (.65, .76), (.88, 1.04), (1, .8))], seg, 11, False, 1.6)
cano_('mao_E', SV([(83, 1036, 282, 8, 8), (84, 1036, 290, 11, 11), (85, 1036, 301, 11.6, 12), (86, 1036, 310, 9, 10)], 2), creme, 11, False, 1.2)
for L in ([(77, 1030, 294, 4.6), (71, 1026, 306, 4.8), (69, 1026, 321, 0)], [(80, 1029, 306, 5), (79, 1026, 319, 4.8), (76, 1029, 334, 0)], [(87, 1033, 309, 5.2), (88, 1031, 322, 4.8), (83, 1033, 337, 0)], [(92, 1041, 306, 4.8), (94, 1042, 318, 4.4), (90, 1041, 331, 0)]): elip(m, 'mao_E', p(*L[0][:3]), (5 * K,) * 3, indigo, False, 7); mj('mao_E', L, creme, 1., False, 8)
# escudo: hexagono comprido em diagonal, vareta creme e pano verde
xe = lambda a: 1040 + (a - 84) * .42; LH = SV([(94, 163), (84, 200), (91, 234), (99, 268), (122, 309)], 1); RH = SV([(95, 163), (117, 204), (124, 234), (131, 265), (123, 309)], 1); ROW = [0, .14, .28, .5, .72, .86, 1]; lr = lambda A, r: (I(r, [0, .28, .5, .72, 1], [q[0] for q in A]), I(r, [0, .28, .5, .72, 1], [q[1] for q in A])); LL, RR = ([(94, 163), (84, 200), (91, 234), (99, 268), (122, 309)], [(95, 163), (117, 204), (124, 234), (131, 265), (123, 309)]); nE = uni(V(.39, 0, .92))
def esc(t): t.cor(VD); t.cor(VDE, (t.c - .5) * (t.r - .5) > 0); return t.img
GE = []
for r in ROW: (a0, Y0), (a1, Y1) = lr(LL, r), lr(RR, r); GE.append([V(*p(a0 + (a1 - a0) * c, xe(a0 + (a1 - a0) * c), Y0 + (Y1 - Y0) * c)) + nE * 5 * K for c in (0, .25, .5, .75, 1)])
chapa(m, 'antebraco_E', GE, 2.6 * K, esc, tuple(nE), False, 2.)
def vareta(o, L, r, cor, nor, fecha_=False):
    P = np.array(L, float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); m.tubo(o, [(*q, r * K, r * K) for q in P], cor, 6, tuple(nor), False, .9, livre=True, tang=T, corte=[uni(np.cross(t, nor)) for t in T], tampa=not fecha_)
g_ = lambda i, j: np.array(GE[i][j]); CT = g_(3, 2) + nE * .6 * K; VX = [g_(0, 2), g_(2, 4), g_(4, 4), g_(6, 2), g_(4, 0), g_(2, 0)]
for a, b in zip(VX, VX[1:] + VX[:1]): d = uni(b - a); vareta('antebraco_E', [a - d * 1.6 * K, (a + b) / 2, b + d * 1.6 * K], 2.9, creme, nE)
for v in VX: vareta('antebraco_E', [v, (v + CT) / 2, CT], 1.7, creme, nE)
no_bola(m, 'antebraco_E', CT + nE * 1.5 * K, 5.6 * K, *_LR, tuple(nE), False)
for i, Y, a in ((2, 200, 68), (4, 268, 82)): v = g_(i, 0); q = np.array(p(a + 6, 1036, Y)); vareta('antebraco_E', [q, (q + v) / 2, v + (v - q) * .25], 5.4, laran, V(0, 1, 0))
# direito: argolas de osso, corda e a queixada fossil
rosca('antebraco_D', (-64, 1036, 193), (-.35, -1, 0), 10, 6.6, creme, False, 14, 7); rosca('antebraco_D', (-70, 1036, 206), (-.45, -1, 0), 13, 7.6, creme, False, 14, 7)
for a, Y in ((-74, 216), (-76, 220)): rosca('antebraco_D', (a, 1036, Y), (-.6, -1, 0), 15, 1.8, laran, False, 16, 5)
def fos(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.45); a, Y = -t.x / K, R.Y(t.y); t.cor(TINTA, risco(a, Y, [(82, 236, .3), (88, 230, 2.2), (96, 227, .4)]) & (abs(t.n[..., 2]) > .3)); return t.img
QS = SV([(-72, 1036, 218, 13, 14), (-81, 1035, 230, 18, 18), (-95, 1033, 243, 18, 17), (-110, 1032, 258, 15.5, 15), (-122, 1031, 273, 12.5, 13), (-130, 1031, 287, 9, 10), (-133, 1031, 297, 4, 5), (-133, 1031, 301, 0, 0)], 2); cano_('antebraco_D', QS, fos, 12, False, 1.8)
QI = SV([(-66, 1034, 252, 5, 9), (-69, 1034, 268, 8, 12), (-74, 1034, 285, 10, 14), (-84, 1033, 303, 11, 14), (-97, 1032, 315, 10, 13), (-109, 1031, 319, 8, 10), (-118, 1031, 316, 5, 7), (-122, 1031, 312, 0, 0)], 2); cano_('garra', QI, fos, 13, False, 1.6)
cano_('mao_D', SV([(-72, 1035, 234, 9, 11), (-76, 1035, 252, 10, 11), (-84, 1034, 270, 10, 10), (-95, 1033, 286, 7, 8), (-101, 1032, 294, 0, 0)], 2), indigo, 10, False, 1.2)
def fila(o, Q, L, lado_, prof):
    """Dentes na beira de dentro da queixada; L = [(indice 0..1, comprimento, raio)]."""
    P = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); s = np.linspace(0, 1, len(Q))
    for f, h, r in L:
        c = np.array([I(f, s, P[:, k]) for k in range(3)]); t = uni(np.array([I(f, s, T[:, k]) for k in range(3)])); w = I(f, s, np.array(Q)[:, 3]); d = I(f, s, np.array(Q)[:, 4]); n = uni(np.cross(t, V(0, 0, 1))) * lado_
        for z in (-1, 1): b = c + n * w * .66 * K + V(0, 0, z * d * prof * K); e = uni(n + t * .15); m.tubo(o, [(*b, r * K, r * K), (*(b + e * h * .5 * K), r * .82 * K, r * .82 * K), (*(b + e * h * K + t * 1.4 * K), 0, 0)], creme, 6, livre=True, tampa=False)
fila('antebraco_D', QS, [(.30, 13, 3.6), (.45, 14, 3.9), (.59, 13, 3.6), (.72, 13, 3.4), (.85, 13, 3.2)], -1, .5); fila('garra', QI, [(.24, 11, 3.2), (.40, 13, 3.6), (.56, 13, 3.6), (.71, 12, 3.4), (.85, 11, 3)], 1, .5)
# ---- placas do quadril
def pl1(t): t.cor(LI); t.cor(LIE, t.r > .75); t.cor(CR, t.beira < 2.2 * K); return t.img
def pl2(t): t.cor(CR); t.cor(CRE, (t.r > .90) | (t.beira < .7 * K)); return t.img
placa3(m, p, K, 'quadril', [(12, 985, 226), (28, 992, 214), (36, 1010, 210), (30, 1028, 214), (16, 1036, 224)], [(17, 981, 238), (37, 990, 230), (46, 1011, 228), (38, 1033, 232), (20, 1042, 240)], [(20, 982, 250), (41, 990, 252), (50, 1014, 270), (42, 1036, 256), (22, 1044, 252)], 2.6, pl1, (1, 0, 0), 9, (.4, .7, 1), 1.7)
placa3(m, p, K, 'quadril', [(8, 984, 214), (21, 990, 203), (27, 1010, 198), (22, 1028, 203), (10, 1036, 212)], [(13, 978, 224), (31, 987, 215), (39, 1010, 210), (32, 1033, 216), (15, 1042, 224)], [(15, 977, 236), (36, 985, 227), (45, 1011, 230), (38, 1036, 229), (18, 1045, 236)], 2.8, pl2, (1, .2, 0), 9, (0, .33, .67, 1), 1.5)
# ---- pernas compridas
def per(t):
    X, Y = R.X(t.z), R.Y(t.y); a = abs(t.x) / K; f = t.n[..., 2] > 0; t.cor(CR); t.cor(CRE, volta(t, 200) > .72); t.cor(IN, f & (((a - 22) / 9) ** 2 + ((Y - 262) / 32) ** 2 < 1)); t.cor(LI, f & poli(a, Y, [(30, 326), (33, 292), (37, 262), (42, 296), (44, 326)])); t.cor(IN, f & poli(a, Y, [(24, 346), (45, 346), (35, 372)]))
    t.cor(LI, (t.n[..., 2] > -.35) & poli(a, Y, [(29, 362), (23, 376), (27, 400), (41, 440), (43, 448), (42, 425), (36, 392), (34, 372)])); t.cor(IN, (Y > 446)); t.cor(LI, (t.n[..., 2] < -.3) & poli(a, Y, [(28, 362), (48, 362), (46, 392), (43, 420), (38, 392)])); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((22, 1010, 232, 12, 18), (26, 1008, 260, 16, 19.4), (31, 1009, 304, 12.6, 12.4), (34.4, 1013, 336, 11, 11.4), (36, 1024, 368, 15.4, 16.4), (42, 1025, 408, 10.4, 10), (48.6, 1025, 442, 8.2, 7.4), (53, 1024, 484, 10, 12))], (338, 456), per, 1.7, 12)
def joe(t): t.cor(CR); t.cor(CRE, t.r > .56); return t.img
lamina(m, 'canela', [(*p(34, 1003, 317), .5 * K), (*p(34, 998, 327), 8.6 * K), (*p(34.4, 996, 337), 14.4 * K), (*p(34.8, 999, 346), 8 * K), (*p(35, 1005, 356), .5 * K)], 5 * K, joe, (0, 0, 1), 5 * K, True, 2.)
for s in (1, -1): chapa(m, 'canela', [[p(34.4 + s * w, X, Y) for w, X in ((9, 1001), (13, 1008), (13.4, 1018), (9, 1026))] for Y in (328, 337, 346)], 3 * K, pl2, (s, 0, 0), True, 1.2)
rosca('pe', (52, 1026, 467), (0, 1, .36), 12.4, 6.4, creme, True, 14, 7); cano_('pe', SV([(53, 1024, 474, 10, 11), (55, 1020, 490, 14, 15), (57, 1016, 502, 18, 18), (57, 1016, 510, 18.6, 19), (57, 1016, 513.4, 15, 16)], 2), creme, 11, True, 1.3)
for a, b, X0 in ((46, 45, 1001), (61, 66, 1000), (75, 90, 1007)):
    c = np.array((a, X0, 502.)); t_ = np.array((b, X0 - 42, 513.4)); v = t_ - c; elip(m, 'pe', p(*(c + v * .02)), (9.6 * K, 9.6 * K, 9 * K), indigo, True, 7); mj('pe', [(*(c - v * .12 + (0, 0, -1)), 9.4), (*(c + v * .10 + (0, 0, -1)), 10.4), (*(c + v * .30 + (0, 0, -2)), 9.6)] + [(*(c + v * .62 + (0, 0, -1)), 6), (*t_, 0)], creme, 1., True, 7, 1.2, 1)
# ---- rabo de vertebras, tranca laranja e folhas
RB = SV([(0, 1024, 236), (3, 1034, 266), (10, 1044, 300), (22, 1058, 330), (38, 1080, 350), (56, 1104, 356), (74, 1130, 354)], 3); RB = suave(RB, 1); n_ = len(RB); TG = np.gradient(RB, axis=0)
for i, f in enumerate(np.linspace(.02, .97, 14)):
    j = int(round(f * (n_ - 1))); c, d = RB[j], TG[j] / np.linalg.norm(TG[j]); r = I(f, [0, .4, 1], [9.4, 9, 5]); h = 8.6 - 2.4 * f; cano_('cauda1' if i < 5 else 'cauda2' if i < 10 else 'cauda3', [(*(c + d * h * q), r * w, r * w) for q, w in ((-1, .6), (-.5, .98), (.15, 1), (.8, .6))], (creme, lilas, indigo, creme, lilas)[i % 5] if i % 5 else creme, 7, False, 1., (1, 0, 0))
BR = SV([(72, 1127, 354), (80, 1138, 354), (88, 1148, 360), (93, 1156, 371), (94, 1158, 383)], 3); M.tranca('cauda3', BR, 6, (laran, dupla('d8761a', 'a85408')), 6)
def fol(c):
    def f(t): t.cor(CR); t.cor(c, t.c < .5); return t.img
    return f
for o, (a, X, Y), c in (('folha1', (76, 1132, 356), VD), ('folha2', (94, 1158, 383), LR)):
    Yn = 384 if o == 'folha1' else 390; M.fio(o, [(a, X, Y), (a, X, (Y + Yn) / 2), (a, X, Yn + 10)], 2.2, laran, False, 6); M.no(o, (a, X, Yn), (0, 1, 0), 4.2, laran, False, 2)
    for s in (-1, 1): lamina(m, o, [(*p(a + s * d * .7, X + s * d * .7, Yn + h), max(w, .4) * K) for h, d, w in ((3, 1, 1), (14, 6, 5.4), (24, 9.4, 7.4), (34, 10.6, 5), (45, 11, .4))], 2.2 * K, fol(c), (.7, 0, -.7), 1 * K, False, 1.6)
# ---- cabeca: mascara de bico, chifres, orelhas e losango
OV = []
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); f = X < 1024; t.cor(CRE, (t.n[..., 1] < -.5) | f & risco(a, Y, [(24, 54, .3), (15, 72, 1.0), (4, 88, .2)]) & (Y > 60)); t.cor(CRE, (abs(a) < .6) & f & (Y > 70)); t.cor(LI, f & (a / 5.6 + abs(Y - 44) / 9 < 1)); t.cor(LIE, f & (a / 5.6 + abs(Y - 44) / 9 < 1) & (Y > 44)); t.cor(CRE, risco(X, Y, [(1010, 34, .3), (1026, 28, 1.), (1042, 27, .3)]) & (a > 6))
    if OV: d = np.stack([abs(t.x), t.y, t.z], -1) - OV[0]; u, v = d @ OV[2] / OV[4], d @ OV[3] / OV[5]; t.cor(IN, (abs(d @ OV[1]) < .06) & poli(u, v, [(-1.75, -1.0), (-1.3, .25), (-.5, .85), (.5, 1.2), (1.7, 1.55), (1.8, .6), (1.35, -.7), (.5, -1.35), (-.6, -1.5)]))
    return t.img
cranio(m, R, [(91, 1003, 998, 0), (82, 1016, 993, 6.4), (72, 1028, 988.6, 12.6), (64, 1036, 987.4, 17.6), (56, 1041, 990, 22), (48, 1043, 995, 24.4), (40, 1044, 1002, 23), (29, 1042, 1015, 15.8), (22, 1034, 1028, 0)], cara, 4.4)
def bra_(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.3); return t.img
G = placa3(m, p, K, 'cabeca', [(1, 991, 58), (8, 995, 53), (17, 1002, 49), (24, 1014, 47)], [(1, 985.6, 63), (8, 990, 57), (17, 998, 52.4), (27, 1013, 49.4)], [(1, 986, 71), (8, 990, 62.4), (17, 997, 56), (28, 1014, 51.4)], 2.4, bra_, (.2, .5, 1), 7, (0, .3, .6, 1), 2.4)
def chi(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.35); return t.img
mj('cabeca', [(14, 1022, 38, 9), (24, 1034, 31, 8.6), (34, 1047, 29, 7), (42, 1059, 32, 4.4), (48, 1068, 41, 0)], chi, .8, True, 8, 1.8); mj('cabeca', [(0, 1016, 31, 7), (0, 1032, 24.5, 8), (0, 1047, 24, 5), (0, 1059, 27, 0)], chi, .8, False, 9, 1.6)
def ore(t): t.cor(CR); t.cor(LI, (t.beira > 1.2 * K)); return t.img
lamina(m, 'cabeca', [(*p(a, X, Y), w * K) for a, X, Y, w in ((21, 1028, 62, 5), (25, 1036, 60, 7.4), (30, 1046, 56, 5.4), (35, 1060, 50, .4))], 3 * K, ore, (1, .1, .8), 1.4 * K, True, 2.4)
# ---- movimento: recolhe o braco da queixada, abre a bocarra e crava girando o tronco
fg = lambda x: {'garra': (0, 0, x)}
def bocarra(f): return fg(float(I(f, [0, .22, .38, .46, .52, .62, .85, 1], [0, 26, 34, 30, -24, -24, 0, 0])))
def brinca(f): return fg(14 * max(0, S(f, 2, .1)))
def fecha_capa(f): k = float(np.clip((f - .2) / .3, 0, 1)); return {**par('capa', 0, 0, -18 * k), 'cauda1': (22 * k, 0, 0), 'cauda2': (18 * k, 0, 0)}
anima_bipede(m, repouso(m), 'garra', 'joelho', passo=22, troca=dict(ataque=bocarra, vitoria=brinca, queda=fecha_capa), extra=dict(ataque=lambda f: par('capa', 0, 14 * np.sin(np.pi * f), 10 * np.sin(np.pi * f))), mexe={'capa': (2, 2, 3), 'cauda1': (2, 4, 0), 'cauda2': (2, 5, 0), 'cauda3': (3, 5, 0), 'folha1': (5, 0, 5), 'folha2': (5, 0, 5)}, tempos=dict(espera=2.8, ataque=1.25))
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 24, 7.4 * K, 4.2 * K; OC, NO = rv.pousa(m, cara, 13.6 * K, y_(61), 2.4 * K); print('olho', OC, NO); NO = uni(NO * V(.8, .2, 1.05)); OV[:] = [OC, NO, *eixos(NO, GIRO), A, B]
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '2cc0b4', _IN[0], '120e26', (-.018, .0012, .0024, .0034, .0040))
MED = rv.medidas('paleorix', OC, NO, KO, iris=[[132, 246, 226], [40, 196, 184], [14, 104, 112]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14, .004)
CARAS = rv.caras(dict(abre=1.55, bravo=.9, pupila=.5, boca=0, sorriso=0), feliz=dict(arco=.8), animado=dict(bravo=.3), bravo=dict(bravo=1.4), assustado=dict(bravo=0, pupila=.35), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for q in CARAS.values(): q['boca'] = 0; q['sorriso'] = 0
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
