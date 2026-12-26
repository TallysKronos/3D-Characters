"""220 Vespergume, adulto Sombra: homem-morcego magro de pelo roxo em tufos, mascara de osso com lamina no focinho, orelhas de vela de lobulo vermelho, asa unica de osso, pano e cordao vermelho presa ao braco esquerdo por uma argola de bronze, duas fitas vermelhas na ponta, saiote rasgado, garras compridas e cauda com leque. A ficha mostra o rosnado, por isso tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=281; as alturas sao as da frente)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import tronco_
from corpos import *
from lynx import saia_segue
from cerbero import pata3
from guerreiro_vivo import dedos
from vivo import elip, suave
from voo import molde, poli
_RX, _VM, _CR, _OS, _BZ, _PN = ('5e2a46', '3e1a2c'), ('ba1c3e', '86142c'), ('fce4d2', 'd9b5a2'), ('fdf3ea', 'd4baa8'), ('c08c4a', '855a2a'), ('fde6d4', 'a98a82')
roxo, verm, creme, osso, bronze = (dupla(*c) for c in (_RX, _VM, _CR, _OS, _BZ)); RX, RXE, VM, VME, CR, CRE, OS, OSE, PN, PNE, TINTA, BOCA, GOELA = map(c1, (*_RX, *_VM, *_CR, *_OS, *_PN, '1c0a14', '9c1c34', '4c0c1c'))
R = Regua(.0041, 726, 554); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Vespergume', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
bipede(m, p(0, 722, 322), p(0, 716, 284), p(0, 722, 180), p(34, 722, 214), p(72, 728, 290), p(111, 717, 338), p(22, 720, 338), p(40, 742, 440), p(50, 738, 520))
m.osso('queixo', 'cabeca', p(0, 700, 164)); m.osso('orelha', 'cabeca', p(12, 712, 142), True); m.osso('vela', 'braco_E', p(36, 730, 212)); m.osso('fita1', 'vela', p(152, 829, 101)); m.osso('fita2', 'vela', p(152, 831, 104))
m.osso('saia', 'quadril', p(24, 706, 312), True); m.osso('pano', 'quadril', p(0, 700, 318)); m.osso('capa', 'quadril', p(12, 742, 300), True); m.osso('cauda1', 'quadril', p(0, 744, 335)); m.osso('cauda2', 'cauda1', p(20, 781, 420)); m.osso('fita3', 'cauda2', p(66, 814, 460))
fr_, fv, fc, fo = folha_(*_RX), folha_(*_VM), folha_(*_CR), folha_(*_OS)
def tufo(o, L, c, g, par=True, esp=4, dobra=6, dens=1.1): petala(m, p, K, o, L, c, g, par, esp, dobra, dens)
# ---- corpo magro
TR = [(352, 726, 726, 0), (342, 742, 706, 22), (322, 744, 698, 28), (300, 736, 692, 25), (282, 730, 694, 21), (262, 730, 696, 23), (238, 740, 690, 33), (216, 746, 692, 36), (200, 742, 698, 27), (188, 736, 702, 16), (174, 733, 703, 13), (158, 728, 704, 12)]
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.3) | (volta(t, 180) > .75)); f = X < 716; q = f & (Y > 222) & (Y < 308) & (a < np.interp(Y, [222, 240, 262, 282, 308], [7, 14, 10, 12, 0])) | f & (Y < 200) & (Y > 166) & (a < np.interp(Y, [166, 176, 200], [0, 7, 14])); t.cor(CR, q); t.cor(CRE, q & (Y > 290) | q & (Y < 176)); return t.img
tronco_(m, R, TR, (318, 278), corpo_, 1.5)
xf = lambda Y, a: np.interp(Y, [q[0] for q in TR[::-1]], [q[2] for q in TR[::-1]]) * (w := np.sqrt(max(0, 1 - (a / np.interp(Y, [q[0] for q in TR[::-1]], [q[3] for q in TR[::-1]])) ** 2))) + (1 - w) * np.interp(Y, [q[0] for q in TR[::-1]], [(q[1] + q[2]) / 2 for q in TR[::-1]]) - 1.5
friso(m, 'tronco', [p(a, xf(Y, a), Y) for a, Y in ((0, 227), (10, 236), (19, 245), (10, 254), (0, 263), (10, 273), (19, 282))], 1.9 * K, verm, True, 5)
# ---- peitilho de pelo creme e ombros roxos em tufos
for L in ([(8, 702, 186, 8), (24, 692, 200, 10), (50, 694, 197, 0)], [(6, 700, 194, 9), (22, 686, 212, 11), (40, 688, 222, 0)], [(8, 696, 204, 8), (13, 682, 226, 9), (20, 684, 246, 0)]): tufo('tronco', L, fc, (.35, .2, 1))
tufo('tronco', [(0, 702, 186, 9), (0, 684, 212, 13), (0, 681, 240, 0)], fc, (0, .1, 1), False)
for L in ([(22, 718, 194, 12), (50, 716, 200, 13), (78, 718, 220, 0)], [(28, 708, 206, 13), (52, 704, 222, 13), (70, 708, 246, 0)], [(26, 702, 220, 12), (38, 696, 240, 11), (47, 700, 266, 0)], [(24, 704, 246, 9), (30, 702, 262, 8), (36, 706, 282, 0)]): tufo('tronco', L, fr_, (.6, .3, .8))
for L, c in (([(20, 742, 202, 13), (42, 754, 214, 14), (64, 764, 238, 0)], fr_), ([(24, 744, 222, 13), (34, 756, 246, 13), (40, 758, 276, 0)], fr_), ([(8, 740, 190, 9), (28, 750, 193, 10), (54, 754, 198, 0)], fc), ([(9, 745, 202, 10), (15, 757, 224, 13), (18, 760, 258, 0)], fr_)): tufo('tronco', L, c, (.4, .4, -1))
tufo('tronco', [(0, 740, 192, 10), (0, 755, 218, 11), (0, 748, 262, 0)], fc, (0, .2, -1), False)
for L in ([(19, 716, 264, 9), (30, 718, 278, 9), (42, 722, 298, 0)], [(22, 724, 284, 10), (36, 730, 300, 10), (48, 738, 322, 0)]): tufo('quadril', L, fr_, (1, .3, 0))
# ---- saiote rasgado vermelho e roxo
def vc(t): e = t.c > .5; t.cor(VM); t.cor(VME, e); t.cor(CR, (t.r < .52) & (t.c < .46 - .6 * t.r + .12)); return t.img
def vc2(t): e = t.c > .5; t.cor(VM); t.cor(VME, ~e); t.cor(CR, (t.r < .52) & (t.c > .42 + .6 * t.r)); return t.img
tufo('saia', [(15, 692, 288, 9), (36, 682, 334, 16), (62, 672, 386, 0)], vc, (.5, .1, 1)); tufo('saia', [(24, 706, 300, 14), (47, 698, 366, 18), (57, 692, 424, 0)], fr_, (.8, .1, .7)); tufo('saia', [(28, 720, 298, 14), (48, 724, 350, 17), (58, 730, 404, 0)], fr_, (1, .1, -.1))
tufo('saia', [(20, 698, 318, 9), (30, 690, 370, 13), (34, 688, 412, 0)], fv, (.3, 0, 1)); tufo('saia_D', [(-34, 706, 340, 11), (-52, 704, 420, 15), (-60, 702, 494, 0)], fv, (-.8, 0, .7), False); tufo('saia_E', [(36, 712, 340, 11), (58, 710, 392, 14), (64, 712, 446, 0)], fv, (.9, 0, .5), False)
tufo('pano', [(0, 694, 306, 14), (0, 682, 350, 17), (0, 680, 396, 0)], fr_, (0, 0, 1), False)
for L in ([(12, 738, 286, 13), (22, 754, 322, 15), (26, 776, 352, 0)], [(14, 742, 312, 13), (26, 758, 358, 15), (30, 780, 398, 0)], [(26, 734, 304, 13), (42, 744, 352, 14), (48, 756, 400, 0)]): tufo('capa', L, fr_, (.5, .1, -1))
# ---- bracos: antebraco direito de osso, esquerdo com argola
def bra(t):
    Y = R.Y(t.y); g = volta(t, 60); t.cor(RX); t.cor(RXE, volta(t, 215) > .4); q = np.where(t.x < 0, (Y > 276 + 5 * np.cos(t.u * 25)) & (Y < 334) & (g > -.35), (Y > 312) & (g > .55)); t.cor(CR, q); t.cor(CRE, q & (volta(t, 120) > .75)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((32, 722, 206, 11, 13), (46, 725, 238, 11, 12), (60, 727, 266, 9.4, 10), (73, 728, 290, 9.6, 10), (93, 723, 316, 8, 8.4), (111, 717, 338, 6, 6.6), (115, 716, 344, 6.4, 7))], (289, 337), bra, 1.5, 11)
for L in ([(-70, 734, 288, 6), (-80, 744, 276, 6), (-82, 750, 254, 0)], [(-76, 734, 296, 6), (-90, 742, 286, 6), (-98, 748, 268, 0)]): tufo('antebraco_D', L, fr_, (-.6, .4, -.7), False, 3, 4)
def garra(o, L, L2, r, par=True):      # dedo e garra comprida
    A, B_ = SV(L), SV(L2); m.tubo(o, [(*p(*q), a * K, a * K) for q, a in zip(A, np.linspace(r, r * .84, len(A)))], roxo if o == 'mao' else creme, 7, (0, 0, 1) if o == 'mao' else (0, 1, 0), par, tampa=False); w = np.linspace(1, 0, len(B_)) ** .7; m.tubo(o, [(*p(*q), a * r * .92 * K, a * r * .92 * K) for q, a in zip(B_, w)], osso, 7, (0, 0, 1) if o == 'mao' else (0, 1, 0), par, tampa=False)
elip(m, 'mao', p(117, 714, 351), (9 * K, 13 * K, 12 * K), roxo, True, 9)
for da, dx in ((1, -13), (11, -7), (18, 3), (15, 14)): f = lambda k, j, Y: (117 + da * k, 712 + dx * j, Y); garra('mao', [f(.5, .5, 354), f(1, .95, 368), f(1.1, 1.1, 381)], [f(1.1, 1.1, 379), f(1, 1.2, 394), f(.5, 1.25, 408), f(-.3, 1.2, 420)], 4.6)
garra('mao', [(110, 706, 350), (101, 701, 358), (97, 698, 368)], [(97, 698, 366), (96, 696, 378), (101, 694, 389), (109, 692, 396)], 4.4)
ab_ = V(*p(-72, 728, 290)), V(*p(-111, 717, 338)); m.tubo('antebraco_D', [(*(ab_[0] * (1 - f) + ab_[1] * f), r * K, r * 1.04 * K) for f, r in ((.02, 9.4), (.2, 10.2), (.5, 9.2), (.8, 7.8), (.98, 7.2))], lambda t: (t.cor(CR), t.cor(CRE, np.cos(t.u * 2 * np.pi) < .1), t.cor(RX, np.cos(t.u * 2 * np.pi) < -.45 - .3 * np.sin(t.v * 20)), t.img)[-1], 10, (-.5, .2, 1), livre=True, tampa=False)
# ---- pernas de pelo e canela de osso
def per(t):
    Y, g = R.Y(t.y), volta(t, 25); t.cor(RX); t.cor(RXE, volta(t, 200) > .35); q = (Y > 446 + 9 * abs(((t.u * 7) % 1) - .5)) & (g > .05 - .4 * np.clip((Y - 495) / 25, 0, 1)); t.cor(CR, q); t.cor(CRE, q & (volta(t, 100) > .8)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((16, 720, 326, 15, 21), (25, 718, 362, 21, 27), (33, 724, 398, 21, 27), (38, 736, 428, 16, 20), (41, 745, 454, 9.6, 12), (45, 746, 480, 8, 10), (49, 741, 506, 8.4, 10.5), (52, 737, 526, 11, 13))], (438, 518), per, 1.5, 12)
for o, L, g in (('coxa', [(46, 722, 404, 12), (54, 722, 430, 11), (56, 726, 456, 0)], (1, 0, .2)), ('coxa', [(36, 706, 408, 12), (42, 704, 432, 11), (44, 712, 456, 0)], (.3, 0, 1)), ('coxa', [(26, 712, 406, 11), (24, 710, 430, 10), (22, 716, 454, 0)], (-.6, 0, .8)), ('coxa', [(38, 748, 404, 13), (42, 762, 426, 11), (46, 776, 446, 0)], (.4, .1, -1)), ('canela', [(47, 752, 490, 7), (52, 762, 500, 7), (58, 776, 514, 0)], (.5, .5, -.6)), ('canela', [(47, 752, 476, 6), (49, 762, 484, 6), (52, 776, 492, 0)], (.4, .6, -.6))): tufo(o, L, fr_, g, True, 4, 5)
elip(m, 'pe', p(54, 732, 535), (13 * K, 12 * K, 17 * K), creme, True, 10)
for a, X in ((29, 684), (52, 662), (80, 659), (105, 680)): g = lambda f, Y: (54 + (a - 54) * f, 728 + (X - 728) * f, Y); garra('pe', [g(.05, 535), g(.35, 536), g(.62, 545)], [g(.58, 543), g(.76, 545), g(1, 554)], 7.6)
garra('pe', [(54, 736, 538), (56, 744, 541), (57, 750, 544)], [(57, 749, 543), (58, 760, 546), (59, 773, 554)], 7)
# ---- asa unica: escapula de osso, pano e cordao vermelho
def tb(o, L, r, c, n=7, dens=1.): L = [V(*p(*q)) for q in L]; r = np.linspace(*r, len(L)) if np.ndim(r) else [r] * len(L); m.tubo(o, [(*q, a * K, a * K) for q, a in zip(L, r)], c, n, (.13, .31, .94), livre=True, tang=list(uni(np.gradient(np.array(L), axis=0))), dens=dens)
def lig(o, c, r): elip(m, o, p(*c), (r * K, r * .9 * K, r * K), verm, False, 7)
elip(m, 'tronco', p(10, 676, 221), (9 * K, 9.5 * K, 8 * K), osso, False, 10)
tb('vela', SV([(13, 676, 218), (34, 690, 203), (54, 716, 197), (62, 748, 209)]), (4.6, 5.6), osso); tb('vela', SV([(28, 684, 207), (40, 708, 190), (45, 740, 185)]), (4, 4.6), osso); tb('vela', SV([(45, 742, 189), (54, 748, 198), (62, 751, 208)]), 4, osso)
elip(m, 'vela', p(63, 751, 213), (9 * K, 11 * K, 7 * K), osso, False, 9); elip(m, 'vela', p(45, 742, 187), (6 * K,) * 3, osso, False, 8)
J = (62, 751, 211); T1, T2, T3, T4 = (92, 777, 129), (151, 827, 98), (149, 819, 182), (90, 764, 282)
tb('vela', [J, (72, 760, 180), T1], (5.4, 3.6), osso); tb('vela', [J, (100, 780, 196), T3], (5.4, 3.8), osso); tb('vela', [J, (72, 756, 244), T4], (5.4, 3.6), osso)
for q, r in ((T1, 6), (T2, 7), (T3, 7)): elip(m, 'vela', p(*q), (r * K,) * 3, osso, False, 9)
FO = [T1, (120, 802, 116), T2, (142, 818, 122), (139, 815, 152), (147, 818, 180), (129, 802, 214), (109, 783, 246), (91, 765, 278)]
def pan(t): x = t.c * 8; t.cor(PN); t.cor(PNE, (x > 1.75 - .5 * (1 - t.r)) & (x < 2.7) & (t.r > .1) | (x > 5.05) & (x < 5.75) & (t.r < .72) | (x > 7.45) & (t.r < .95)); return t.img
chapa(m, 'vela', [[p(*(np.array(J, float) * (1 - f) + np.array(q, float) * f + np.array([0, 5, 0]) * np.sin(np.pi * f) * np.sin(np.pi * i / 8))) for i, q in enumerate(FO)] for f in (.06, .3, .55, .78, 1)], 1.6 * K, pan, (0, 0, 1), False, 1.8)
for L in ([(16, 674, 212), (45, 734, 180), (92, 776, 124), (151, 826, 95)], [(149, 817, 187), (101, 776, 292)]): tb('vela', L, 2.2, verm, 6)
for c, r in (((45, 740, 184), 7), ((92, 776, 125), 7.4), ((100, 783, 121), 5), ((151, 826, 100), 8), ((145, 820, 101), 6), ((147, 817, 188), 6.6), ((67, 753, 233), 7), ((74, 762, 206), 5.4), ((90, 763, 278), 4.6), ((100, 775, 291), 4.6)): lig('vela', c, r)
B0, B1 = V(*p(74, 728, 291)), V(*p(80, 726, 299)); bx = uni(B1 - B0); m.tubo('antebraco_E', [(*(B0 + bx * h * K), r * K, r * 1.05 * K) for h, r in ((-6, 12), (-5, 15), (5, 15), (6, 12))], bronze, 12, (0, 0, 1), livre=True)
def fx(t): t.cor(VM); t.cor(VME, (t.c > .5) ^ (np.sin(t.r * 8) > .2)); return t.img
for o, L in (('fita1', [(154, 829, 101, 3), (180, 851, 116, 6), (200, 868, 142, 7.5), (195, 862, 178, 6), (178, 846, 216, 8.5), (160, 828, 252, 9), (170, 838, 272, 6), (182, 850, 290, 0)]), ('fita2', [(153, 831, 105, 3), (170, 843, 134, 5), (186, 854, 166, 7), (186, 853, 206, 6), (182, 850, 252, 6.5), (187, 858, 298, 9), (198, 868, 332, 9), (195, 865, 358, 6), (187, 858, 376, 0)])): lamina(m, o, [(*p(*q[:3]), max(q[3], 0) * K) for q in SV(L)], 2 * K, fx, (.5, .1, 1), 2 * K, False, 1.1)
# ---- cauda com leque de tres pontas
Q = SV([(0, 738, 334, 14), (3, 756, 372, 12), (12, 773, 406, 10), (32, 792, 436, 8.5), (58, 809, 455, 7), (74, 822, 463, 5.5)])
for o, a, b in (('cauda1', 0, 5), ('cauda2', 5, 10)): m.tubo(o, [(*p(*q[:3]), q[3] * K, q[3] * K) for q in Q[a:b + 1]], roxo, 9, (0, 1, .3), livre=True, tampa=False)
tufo('cauda1', [(12, 776, 398, 7), (15, 786, 424, 8), (16, 796, 452, 0)], fr_, (.3, -.2, -1), False, 3, 4)
B = (64, 814, 458); FL = [(112, 864, 460), (152, 904, 472), (142, 892, 484), (168, 916, 520), (130, 878, 508), (151, 886, 556), (120, 862, 524), (88, 830, 506), (82, 825, 482)]
def leq(t): x = t.c * 8; s = abs((x / 2 + .5) % 1 - .5) * 2; t.cor(CR); t.cor(CRE, (x > 4) & (t.r < .6)); q = (t.r > .70 + .10 * s) | (t.c < .05) | (t.c > .95); t.cor(VM, q); t.cor(VME, q & (x > 5)); t.cor(RX, (abs(x - 3.6 + .6 * t.r) < .34 / np.maximum(t.r + .25, .3) * (1 - t.r)) & (t.r < .82)); return t.img
chapa(m, 'fita3', [[p(*(np.array(B, float) * (1 - f) + np.array(q, float) * f)) for q in FL] for f in (.05, .3, .55, .78, 1)], 2 * K, leq, (-.6, .2, 1), False, 1.8)
# ---- cabeca com mandibula
LB = y_(163.5); Kr = rv.Cranio([rv.massa((0, y_(149), z_(708)), (19 * K, 18 * K, 17 * K, 24 * K, 25 * K)), rv.massa((0, y_(159), z_(692)), (13 * K, 9 * K, 11 * K, 23 * K, 26 * K), 2.2)], y_(159), LB, z_(690), ceu=3 * K, solda=8)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.4) | (X > 722)); q = (Y > np.interp(X, [668, 680, 692, 704, 718], [150, 153, 156.5, 156, 164])) & (X < 716) & (Y < 172); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.55))
    t.cor(CR, (X < 700) & poli(a, Y, [(5, 141), (9, 137), (15, 135), (11, 139), (7, 143)])); t.cor(TINTA, (X < 706) & poli(a, Y, [(2.5, 155), (6, 151.5), (15, 145), (17, 148), (12, 154), (7, 156.5)])); t.cor(TINTA, (X > 687) & (X < 699) & (abs(Y - 163.5 + .25 * (X - 690)) < .8)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 684)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (732, 729, 724, 717, 709, 701, 695, 690, 686, 681, 677)], 4.2); m.pecas[-1]['P'][0] = p(0, 733, 152); m.pecas[-1]['espelho'] = True
def qx(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); d = (t.u < .297) & (t.z < Kr.zl - 1.5 * K); t.cor(BOCA, d); return t.img
Kr.mandibula(m, molde, qx, [z_(X) for X in (694, 690, 686, 682, 678)], 2.4, fundo=4 * K)
for o, a, X, Y0, Y1, r in (('cabeca', 6.6, 674, 161, 178, 2.6), ('cabeca', 9.6, 682, 161, 170, 2.), ('cabeca', 2.4, 670, 161.5, 167, 1.8), ('queixo', 4.4, 673, 166, 159, 1.6)): m.tubo(o, [(*p(a, X, Y0), r * K, r * K), (*p(a + .3, X - .6, (Y0 + Y1) / 2), r * .8 * K, r * .8 * K), (*p(a - .3, X + .6, Y1), 0, 0)], osso, 6, (0, 0, 1), True, 1.4, tampa=False)
def lam(t): t.cor(OS); t.cor(OSE, t.c > .5); t.cor(OSE, abs(t.r - .5 - .5 * abs(t.c - .5)) < .025); return t.img
lamina(m, 'cabeca', [(*p(0, X, Y), w * K) for X, Y, w in ((668, 162, 3), (667, 153, 7), (671, 140, 10), (680, 128, 6), (688, 117, .4))], 3 * K, lam, (0, .2, 1), 4 * K, False, 2.4)
for L, c, g in (([(13, 706, 150, 6), (24, 716, 151, 7), (37, 734, 150, 0)], fr_, (.6, .3, .8)), ([(12, 704, 157, 6), (22, 712, 161, 7), (33, 726, 168, 0)], fr_, (.6, .1, .8)), ([(10, 706, 164, 6), (16, 712, 172, 6.5), (23, 722, 184, 0)], fr_, (.6, 0, .8)), ([(11, 696, 159, 4), (17, 702, 163, 4.4), (24, 712, 165, 0)], fc, (.6, .1, .8)), ([(8, 726, 146, 8), (12, 740, 152, 8), (15, 756, 160, 0)], fr_, (.5, .6, -.5)), ([(7, 728, 160, 8), (10, 742, 170, 8), (12, 758, 182, 0)], fr_, (.5, .5, -.6))): tufo('cabeca', L, c, g, True, 3, 4, 1.4)
# orelhas de vela
def ore_f(t): a, Y = abs(t.x) / K, R.Y(t.y); t.cor(RX); u = t.c; b = .66 + .10 * np.cos(t.r * np.pi * 3.2); t.cor(CR, (u > .40 - .10 * t.r) & (t.r < .80)); t.cor(CRE, (u > .40 - .10 * t.r) & (u < .46 - .10 * t.r) & (t.r < .80)); t.cor(VM, u > np.where(t.r < .80, b, .40)); t.cor(VME, (u > .93)); t.cor(RXE, t.c > .995); return t.img
EO = [(148, 8, 26, 710), (140, 9, 38, 711), (128, 11, 46, 716), (112, 17, 47.5, 728), (96, 25, 48, 741), (80, 35, 48.5, 755), (66, 48, 49.5, 768)]
GO = chapa(m, 'orelha', [[p(a0 + (a1 - a0) * s, X + 5 * np.sin(np.pi * s) - 6 * s, Y) for s in (0, .25, .5, .75, 1)] for Y, a0, a1, X in EO], 2.6 * K, ore_f, (.2, 0, 1), True, 2.2); forro(m, 'orelha', GO, (.2, 0, 1), 3.6 * K, roxo)
# ---- movimento: abre a vela com o braco e rasga com as garras
cs, fs = repouso(m); FE = lambda b=0.: aponta(m, 'E', (.50, -.86, .06 + .02 * b), (.42, -.88, .24 + .04 * b)); FD = lambda b=0.: aponta(m, 'D', (.52, -.84, .06), (.46, -.82, .30 + .04 * b)); firme = lambda b=0.: {**FE(b), **FD(b)}
EV = lambda c, f: aponta(m, 'E', c, f)      # a vela mora no braco esquerdo: o ombro quase nao sai do repouso
def rasga(Z, pn):
    Z = {**Z, **firme()}
    abre = {**mira(m, {**pes((.10, 0, .14, 0), (.10, 0, -.30, 8)), 'baixa': .24, 'leva': -.06, 'quadril': (0, -14, 0), 'tronco': (-6, -20, 0), 'cabeca': (6, 32, 0)}, 'D', (.70, .20, -.60), (.40, .85, -.20)), **EV((.68, -.72, .10), (.85, .20, .45)), 'cauda1': (-12, 0, 0)}
    bate = {**mira(m, {**pes((.10, 0, .60, 0), (.10, 0, -.50, 28)), 'baixa': .36, 'leva': .15, 'quadril': (6, 18, 0), 'tronco': (20, 26, 0), 'cabeca': (-22, -42, 0)}, 'D', (.05, -.10, 1.), (-.45, -.35, .85)), **EV((.62, -.76, -.16), (.88, -.20, -.40)), 'cauda1': (14, 0, 0)}
    return cena((0, Z), (.26, abre), (.38, {**abre, 'baixa': .30, 'tronco': (-9, -25, 0)}), (.47, bate, 'bate'), (.64, {**bate, 'leva': .17, 'tronco': (24, 32, 0)}), (.86, {**Z, 'baixa': .14}), (1, Z))
cai_ = lambda f: min(1, max(0, (f - .12) / .22))
anima_bipede(m, (cs, fs), 'garra', 'joelho', passo=24, cenas=dict(ataque=rasga), troca=dict(espera=lambda f: firme(S(f)), andar=lambda f: FE(S(f, 2)), dano=lambda f: EV((.56, -.82, .06), (.70, -.20, .60)), queda=lambda f: {**EV((.54, -.80, .24), (.40, -.66, .60)), 'cauda1': (34 * cai_(f), 0, 0), 'fita3': (26 * cai_(f), 0, 0)}, vitoria=lambda f: {**EV((.62, -.78, .10), (.62, .70, .35)), **aponta(m, 'D', (.55, -.50, .55), (.05, .95, .30))}), tempos=dict(ataque=1.35), mexe={'orelha': (3, 0, 3), 'saia': (2, 0, 2), 'pano': (3, 0, 0), 'capa': (3, 0, 2), 'cauda1': (2, 5, 0), 'cauda2': (3, 7, 0), 'fita1': (4, 0, 6), 'fita2': (4, 0, 7), 'fita3': (3, 6, 0)})
saia_segue(m, ['pano'], ['saia'], teto=45)
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 24, 6.6 * K, 3.3 * K; OC, NO = rv.pousa(m, cara, 9.4 * K, y_(151.5), .010); print('olho', OC, NO); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'ff3c50', '3e1a2c', '1c0a14', (-.018, .0012, .0022, .0032, .0038))
MED = rv.medidas('vespergume', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(11 * K, 4), fim=round(z_(690), 4), k=.10, teto=round(LB + 5 * K, 4), pintada=0), iris=[[255, 150, 150], [240, 48, 70], [150, 14, 34]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 12, .0045)
S0 = dict(sorriso=0); CARAS = rv.caras(dict(abre=1.5, bravo=.6, pupila=.3, sorriso=0, boca=0), assustado=S0, feliz=S0, animado=S0, bravo=dict(sorriso=0, bravo=1.3, boca=.8), triste=S0, desconfiado=S0, piscadinha=S0, dormindo=dict(sorriso=0, arco=.2), ferido=S0)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
