"""151 Noctiluna, refeita do zero pela ficha: guardia adulta de elmo de gata, gola de lua, armadura roxa de fio de prata, lua no peito com varetas de ouro, saiote de pontas, membranas magenta do cotovelo ao quadril, grevas, cauda que termina em lua e cajado; boca so em traco, sem cavidade.
Medidas lidas na ficha com regua. Do 151 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from general_vivo import *
from chas_vivo import tronco_, cranio
from etrusco import tranca
from noctiluna import crescente
_NG, _RX, _PR, _CR, _MG, _OU, _PE = ('332839', '1e1724'), ('5a4467', '3c2d47'), ('ebe4ee', 'b6acbe'), ('fcf1de', 'd8c4ac'), ('a52c62', '701a42'), ('f2ba38', 'b87c1c'), ('dd9060', 'a85c38'); negro, roxo, prata, creme, magenta, ouro = (dupla(*c) for c in (_NG, _RX, _PR, _CR, _MG, _OU)); NG, NGE, RX, RXE, PR, PRE, CR, CRE, MG, MGE, OU, OUE, PE, PEE, TINTA = map(c1, (*_NG, *_RX, *_PR, *_CR, *_MG, *_OU, *_PE, '120c16'))
R = Regua(.00113, 765, 950); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Noctiluna', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 768, 405), p(0, 765, 352), p(0, 770, 172), p(64, 790, 238), p(122, 785, 345), p(187, 768, 440), p(38, 766, 432), p(46, 770, 648), p(48, 785, 878))
Hc = V(*p(-193, 764, 474)); m.osso('capa', 'tronco', p(80, 805, 372), True); m.osso('saia', 'quadril', p(42, 768, 395), True); m.osso('crista1', 'cabeca', p(0, 806, 88)); m.osso('cajado', 'mao_D', tuple(Hc)); m.osso('orelha', 'cabeca', p(38, 782, 98), True)
# ---- corpo e peitoral
def corpo_(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(NG); t.cor(NGE, (t.n[..., 1] < -.3) | (a > 30) & (Y > 318)); f = Y < 200 - 1.5 * a; t.cor(PE, f & (R.X(t.z) < 772)); t.cor(PEE, (Y < 184) & (R.X(t.z) < 772)); return t.img
tronco_(m, R, [(482, 768, 768, 0), (464, 800, 742, 26), (432, 808, 733, 49), (402, 806, 728, 52), (374, 800, 725, 44), (346, 796, 722, 38), (318, 798, 717, 43), (290, 803, 711, 52), (262, 808, 714, 57), (240, 810, 728, 58), (222, 803, 742, 45), (208, 793, 750, 25), (192, 787, 753, 14.5), (164, 785, 753, 13)], (405, 352), corpo_, 1.8)
def pei(t):
    Y, a = R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (t.c > .66) | (t.r > .82)); q = poli(a, Y, [(-1, 238), (18, 242), (33, 262), (30, 290), (-1, 326)]); t.cor(CR, q); t.cor(CRE, q & (Y > 296)); t.cor(PR, (t.r > .93) | (t.c > .93)); t.cor(NGE, t.c > .995); return t.img
grade(m, p, K, 'tronco', ([(0, 734, 230), (30, 736, 228), (54, 762, 232)], [(0, 709, 256), (36, 713, 256), (62, 756, 262)], [(0, 705, 288), (34, 711, 288), (58, 758, 290)], [(0, 712, 330), (24, 717, 318), (48, 762, 310)]), pei, esp=4, dens=2.4)
grade(m, p, K, 'tronco', ([(0, 812, 226), (34, 812, 224), (58, 800, 232)], [(0, 814, 268), (32, 812, 268), (60, 800, 270)], [(0, 806, 322), (22, 804, 306), (50, 794, 298)]), borda(*_RX, *_PR, .10), (0, 0, -1), 4, 1.2)
crescente(m, 'tronco', p(0, 700, 252), 34 * K, 12 * K, creme, (1, 0, 0), (0, -1, .12), 214, n=13, achata=.55)
hs = lambda P, r, c, o='tronco', par=True: friso(m, o, [V(*q) for q in P], r * K, c, par, 6)
hs([p(0, 728, 226), p(0, 700, 256), p(0, 698, 292), p(0, 706, 334), p(0, 714, 362), p(0, 718, 384)], 2.4, ouro, par=False); hs([p(2, 728, 228), p(26, 710, 250), p(50, 728, 268), p(62, 752, 282)], 2.4, ouro); hs([p(4, 706, 330), p(28, 706, 306), p(56, 744, 292)], 2.4, ouro); [elip(m, 'tronco', p(a, X, Y), (4.5 * K,) * 3, ouro, True, 8) for a, X, Y in ((50, 727, 268), (54, 742, 293))]; no(m, 'tronco', p(0, 700, 334), 6 * K, magenta, (0, 0, 1), False, 8)
# ---- gola de lua
v_ = uni(V(0, -.46, .89)); crescente(m, 'tronco', tuple(V(*p(0, 728, 220)) - v_ * 118 * K), 118 * K, 15 * K, dupla(*_PR), (1, 0, 0), tuple(v_), 156, n=17, achata=.42); no_laco(m, 'tronco', p(0, 718, 222), 12 * K, 4.4 * K, magenta, (0, .2, 1), 4); elip(m, 'tronco', p(0, 722, 222), (9 * K, 9 * K, 6 * K), magenta, False, 9)
# ---- ombreira, bracos, manopla, maos
def omb(t): t.cor(RX); t.cor(RXE, t.c > .62); t.cor(PR, (t.r > .86) | (t.beira < 2.4 * K)); t.cor(CR, abs(t.c - .30) / .13 + abs(t.r - .66) / .24 < 1); t.cor(NGE, t.c > .995); return t.img
chapa(m, 'braco', [[p(*q) for q in l] for l in ([(46, 758, 226), (50, 774, 215), (52, 792, 212), (50, 808, 217), (46, 822, 230)], [(84, 750, 238), (92, 770, 227), (96, 792, 223), (92, 814, 228), (84, 830, 242)], [(108, 752, 268), (117, 770, 261), (122, 792, 258), (117, 814, 262), (108, 830, 270)])], 5 * K, omb, (.7, 1, .2), True, 2.)
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((48, 790, 236, 15, 19), (68, 790, 250, 17, 19), (92, 789, 290, 14, 16), (110, 787, 324, 12, 14), (122, 785, 346, 12, 13.5), (140, 781, 374, 13, 14.5), (165, 774, 410, 10, 11), (187, 768, 441, 8, 9), (191, 767, 450, 7.5, 8.5))], (346, 440), negro, 1.8, 12)
def man(t): t.cor(RX); t.cor(RXE, t.c > .62); t.cor(PR, (t.r < .10) | (t.r > .92) | (abs(t.c - .5) < .035)); t.cor(NGE, t.c > .995); return t.img
cano(m, p, K, 'antebraco', (122, 785, 346), (187, 768, 441), ((-.12, 19, 12), (.25, 18, 2), (.88, 12.5, 0)), (-172, 172), 4, man, 13, 1.8); aneis(m, 'braco', [p(107, 787, 319), p(112, 787, 329), p(117, 786, 338)], 1, 17 * K, magenta); aneis(m, 'antebraco', [p(182, 769, 434), p(186, 768, 440), p(190, 767, 446)], 1, 12.5 * K, ouro)
dedos(m, p(191, 767, 450), K, .92, 1, negro, negro); fecha(m, p(-193, 764, 474), K, .86, -1, negro, negro)
# ---- saiote de pontas, cinto trancado
def aba(t): t.cor(RX); t.cor(RXE, t.c > .5); t.cor(PR, (abs(t.c - .5) > .40) | (t.r > .90)); return t.img
petala(m, p, K, 'quadril', [(0, 806, 384, 20), (0, 822, 450, 30), (0, 832, 556, 0)], aba, (0, 0, -1), False, 4, 7, 2.)
for L, o in (([(40, 744, 382, 22), (72, 738, 436, 33), (106, 740, 506, 0)], (.6, .1, 1)), ([(50, 772, 382, 22), (84, 776, 440, 32), (108, 780, 496, 0)], (1, .1, 0)), ([(38, 802, 382, 24), (72, 822, 440, 32), (100, 834, 516, 0)], (.6, .1, -1))): petala(m, p, K, 'saia', L, aba, o, True, 4, 7, 2.)
petala(m, p, K, 'quadril', [(0, 724, 384, 14), (0, 706, 440, 34), (0, 698, 506, 0)], aba, (0, .1, 1), False, 5, 8, 2.4); m.tubo('quadril', [(*p(0, 698, 428), 0, 0), (*p(0, 695, 446), 8 * K, 4 * K), (*p(0, 694, 464), 0, 0)], creme, 4, (0, 0, 1), livre=True, tampa=False)
for d, r in ((0, 5), (12, 5)): hs([p(0, 718, 380 + d), p(28, 724, 374 + d), p(50, 748, 366 + d), p(57, 772, 364 + d), p(46, 800, 366 + d), p(22, 812, 368 + d), p(0, 814, 368 + d)], r, magenta, 'quadril')
no_laco(m, 'quadril', p(0, 712, 386), 14 * K, 4 * K, ouro, (0, 0, 1), 4); no_laco(m, 'quadril', p(0, 820, 372), 13 * K, 4 * K, magenta, (0, 0, -1), 4)
# ---- membranas magenta em vareta de ouro
A, B, C, D = (112, 806, 344), (172, 836, 545), (132, 830, 650), (80, 806, 408); mx_ = lambda a, b, f: tuple(np.array(a, float) * (1 - f) + np.array(b, float) * f)
def memb(t): t.cor(MG); t.cor(MGE, t.c < .16); t.cor(CR, poli(t.r, t.c, [(.30, .98), (.62, .66), (.86, .34), (.92, .60), (.86, .98)])); return t.img
for s, d in ((1, 0), (-1, 3)): chapa(m, 'capa', [[p(*(np.array(mx_(mx_(A, B, r), mx_(D, C, r), c)) + np.array((0, d + 10 * np.sin(np.pi * r) * np.sin(np.pi * c), 0)))) for c in (0, .33, .67, 1)] for r in (0, .25, .5, .75, 1)], 2 * K, memb, (0, 0, s), True, 1.6)
hs([p(*A), p(*mx_(A, B, .5)), p(*B)], 3.4, ouro, 'capa'); hs([p(*B), p(*C)], 3.4, ouro, 'capa'); hs([p(*D), p(*mx_(D, C, .5)), p(*C)], 2.6, ouro, 'capa'); hs([p(*A), p(90, 806, 384), p(*D), p(52, 796, 386)], 3, ouro, 'capa'); [elip(m, 'capa', p(*q), (r * K,) * 3, c, True, 9) for q, r, c in ((A, 9, magenta), (D, 8, ouro), (B, 7, ouro), (C, 7, ouro), (mx_(A, B, .5), 5, ouro))]
# ---- pernas, joelheira, greva e sapato de salto
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((33, 768, 424, 29, 35), (39, 766, 470, 31, 37), (43, 767, 530, 27, 32), (45, 769, 590, 22, 26), (46, 770, 645, 19, 22), (45, 777, 698, 23, 27), (46, 777, 760, 19, 22), (47, 780, 820, 14, 16), (48, 785, 872, 13, 16), (48, 786, 892, 13, 16))], (648, 878), lambda t: (t.cor(NG), t.cor(NGE, volta(t, 235) > .45), t.img)[-1], 1.6, 13)
def grv(t): a = abs(t.c - .5); t.cor(RX); t.cor(RXE, t.c > .66); t.cor(PR, (t.r < .035) | (t.r > .955) | (abs(a - .02 - .36 * np.clip(.42 - t.r, 0, 1)) < .020) | (abs(a - .02 - .55 * np.clip(t.r - .10, 0, .2)) < .016) & (t.r < .30)); t.cor(CR, a / .040 + abs(t.r - .235) / .075 < 1); t.cor(NGE, t.c > .995); return t.img
meia(m, p, K, 'canela', [(46, 769, 648, 25, 26), (45, 776, 696, 29, 0), (46, 776, 740, 26, 0), (46, 778, 790, 20, 0), (47, 781, 836, 17, 0), (48, 785, 874, 19, -10)], (-172, 172), 4, grv, 15, 2.); petala(m, p, K, 'canela', [(46, 748, 592, 2), (46, 741, 622, 15), (46, 745, 664, 0)], folha_(*_RX, *_PR, .14), (0, .1, 1), True, 5, 9, 2.)
def sap(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(RX); t.cor(RXE, t.n[..., 1] < .05); t.cor(PR, (abs(X - 742 + .25 * (Y - 920)) < 4) | (Y > 943)); return t.img
m.tubo('pe', [(*p(48, X, Y), w * K, h * K) for X, Y, w, h in ((818, 896, 6, 8), (808, 894, 13, 16), (790, 898, 17, 23), (768, 912, 18, 24), (742, 927, 21, 19), (716, 938, 21, 12), (700, 944, 13, 6), (692, 947, 4, 3))], sap, 12, (0, 1, 0), True, 2.); m.tubo('pe', [(*p(48, 806, 902), 12 * K, 13 * K), (*p(48, 804, 950), 9 * K, 10 * K)], negro, 8, (0, 0, 1), True)
# ---- cabeca: rosto humano embaixo, elmo de gata em cima
def pele_(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(PE); t.cor(PEE, (Y < 152) | (t.n[..., 1] < -.55)); t.cor(NG, X > 772); t.cor(TINTA, (abs(Y - 165 + .10 * a) < .55) & (a < 6.5) & (X < 750)); t.cor(PEE, (abs(Y - 168.5) < .5) & (a < 3) & (X < 750)); return t.img
cranio(m, R, [(120, 770, 770, 0), (122, 800, 740, 30), (140, 804, 731, 36), (152, 800, 729, 33), (161, 794, 732, 27), (169, 784, 735, 18.5), (175, 768, 738, 9), (178, 748, 747, 0)], pele_); m.tubo('cabeca', [(*p(0, 729, 146), 2.2 * K, 2 * K), (*p(0, 725, 155), 3.4 * K, 3 * K), (*p(0, 730, 159), 0, 0)], lambda t: (t.cor(PE), t.cor(PEE, t.n[..., 1] < -.2), t.img)[-1], 6, (0, 0, 1), livre=True)
def masc(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (Y > 131) | (X > 772) | (Y < 96)); b = 120 - .44 * (a - 8); t.cor(TINTA, (Y > b) & (Y < b + 20 - .16 * a) & (a > 9) & (a < 50)); t.cor(PR, (abs(Y - b) < .8 + .075 * a * (a < 44)) & (a > 7) & (a < 53)); t.cor(PR, Y > 145.5); t.cor(CR, a / 6 + abs(Y - 104) / 13 < 1); return t.img
cranio(m, R, [(74, 775, 775, 0), (78, 800, 750, 26), (90, 813, 735, 44), (106, 818, 724, 53), (122, 816, 719, 56), (137, 808, 716, 53), (148, 800, 717, 47), (150, 788, 732, 36), (149, 768, 756, 0)], masc)
lamina(m, 'cabeca', [(*p(46, 752, 143), 6 * K), (*p(60, 772, 147), 5 * K), (*p(80, 798, 160), .001)], 3 * K, folha_(*_PR), (.8, .1, .6), 2 * K, True, 1.6); orelha(m, R, (36 * K, 784, 104), (55 * K, 768, 26), 25 * K, PR, NGE, RX, (.55, 0, .85), .004, .70)
def cab(t): t.cor(NG); t.cor(NGE, t.n[..., 1] < .10); return t.img
for o, q, f in (('crista1', [(0, 800, 78, 16), (0, 846, 130, 30), (0, 876, 210, 28), (0, 868, 304, 0)], .5), ('crista1', [(28, 796, 84, 18), (64, 826, 134, 26), (100, 846, 184, 22), (138, 848, 236, 0)], .5), ('crista1', [(18, 806, 84, 18), (40, 862, 146, 27), (60, 902, 226, 21), (66, 912, 320, 0)], .5), ('crista1', [(38, 800, 106, 17), (66, 832, 176, 25), (84, 860, 256, 19), (82, 868, 344, 0)], .5), ('cabeca', [(42, 780, 138, 8), (41, 772, 166, 10), (34, 764, 202, 0)], .6)): mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], cab, f, q[1][0] > 0, 8)
# ---- cauda que termina em lua, tranca e duas pipas
Q = suave(np.array([(*p(a, X, Y), r * K) for a, X, Y, r in ((6, 800, 456, 11), (34, 842, 540, 11), (58, 880, 636, 11), (104, 924, 712, 11), (160, 958, 750, 12.5), (208, 984, 754, 14), (246, 1000, 724, 13), (254, 1004, 686, 10), (232, 996, 656, 6), (186, 976, 646, .5))]), 2); T_ = uni(np.gradient(Q[:, :3], axis=0))
for i, (a, b) in enumerate(((0, 6), (6, 18))): m.osso(f'cauda{i + 1}', 'quadril' if i == 0 else 'cauda1', tuple(Q[a][:3])); m.tubo(f'cauda{i + 1}', [(*q[:3], q[3], q[3]) for q in Q[a:b + 1]], negro, 9, (.2, .3, .93), livre=True, tampa=i == 0, tang=list(T_[a:b + 1]))
elip(m, 'cauda2', p(186, 972, 752), (12 * K, 18 * K, 18 * K), magenta, False, 10); tranca(m, 'cauda2', [p(186, 972, 764), p(186, 972, 800)], 9 * K, magenta, 13 * K); m.osso('fita1', 'cauda2', p(186, 972, 802)); elip(m, 'fita1', p(186, 972, 803), (10 * K,) * 3, magenta, False, 9)
for d, c in ((-1, creme), (1, negro)): m.tubo('fita1', [(*p(186 + 3 * d, 972, 806), 0, 0), (*p(186 + 19 * d, 972, 844), 17 * K, 6 * K), (*p(186 + 18 * d, 972, 916), 0, 0)], c, 4, (0, 0, 1), livre=True, tampa=False)
# ---- cajado de lua (repouso para +z)
P = lambda z, x=0, y=0: tuple(Hc + V(x, y, z)); m.tubo('cajado', [(*P(-.40), .0095, .0095), (*P(.330), .0095, .0095)], lambda t: (t.cor(RX), t.cor(PR, abs(t.u - .5) < .07), t.cor(NGE, t.n[..., 1] < -.3), t.img)[-1], 8, (0, 1, 0), livre=True)
for z in (-.30, -.02 - .10, .13, .235): m.tubo('cajado', [(*P(z + d), r, r) for d, r in ((0, .010), (.003, .0140), (.015, .0140), (.018, .010))], ouro, 8, (0, 1, 0), livre=True, tampa=False)
m.tubo('cajado', [(*P(-.235), 0, 0), (*P(-.215), .016, .016), (*P(-.195), 0, 0)], ouro, 4, (0, 1, 0), livre=True); m.tubo('cajado', [(*P(-.385), .009, .009), (*P(-.420), .019, .019), (*P(-.480), 0, 0)], ouro, 4, (0, 1, 0), livre=True, tampa=False)
crescente(m, 'cajado', P(.462), .100, .0260, prata, (1, 0, 0), (0, 0, -1), 300, n=19, achata=.5); no_laco(m, 'cajado', P(.358, 0, .012), .024, .0070, magenta, (0, 1, 0), 4); elip(m, 'cajado', P(.358), (.016,) * 3, magenta, False, 9)
for s in (1, -1):
    G = [[P(.500 + z0 * h * f, x, s * (.004 + .008 * (1 - abs(x) / .09))) for f in (1, .5, 0, -.5, -1)] for x, h in ((-.092, .002), (-.046, .026), (0, .044), (.046, .026), (.092, .002)) for z0 in (1,)]
    chapa(m, 'cajado', G, .003, lambda t: (t.cor(MG), t.cor(MGE, t.c > .5), t.img)[-1], (0, s, 0), False, 1.8); no_laco(m, 'cajado', P(.500, 0, s * .016), .017, .005, magenta, (0, s, 0), 4)
    friso(m, 'cajado', [P(.366, .010 * s), P(.432, .056 * s), P(.500, .092 * s)], .0048, ouro, False, 6); bola(m, 'cajado', P(.500, .094 * s), .0105, ouro, n=8); friso(m, 'cajado', [P(.262, .008 * s), P(.300, .030 * s), P(.340, .048 * s)], .0062, ouro, False, 6); bola(m, 'cajado', P(.344, .050 * s), .0100, ouro, n=8)
m.tubo('cajado', [(*P(.266), .009, .009), (*P(.306), .021, .018), (*P(.350), .006, .006)], creme, 4, (0, 1, 0), livre=True)
from couraca import par
from cenas import *
src = open(AQUI + '/151_noctiluna.py', encoding='utf8').read(); exec(compile(src[src.index('FIO = (0, 0, 1)'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B_ = 26, .0185, .0070; OC, NO = rv.pousa(m, masc, 27 * K, R.p(0, 0, 124)[1], .008); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B_, GIRO, '3cd884', '5a4467', '120c16', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('noctiluna', OC, NO, KO, iris=[[120, 240, 170], [60, 216, 132], [16, 120, 76]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B_, GIRO, KO, 8, sobe=.0045)
CARAS = rv.caras(dict(abre=1.45, bravo=.45, pupila=.3, boca=0, sorriso=0), bravo=dict(bravo=1.3), assustado=dict(abre=1.6), dormindo=dict(arco=.2))
for c in CARAS.values(): c.update(boca=0, pupila=min(.4, c.get('pupila', .3)))      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
