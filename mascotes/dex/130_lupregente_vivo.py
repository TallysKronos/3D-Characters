"""130 Lupregente, refeito do zero pela ficha: lobo-rei adulto de aureola de bambu, manto azul em tres camadas de pontas, couraca de barra creme, casaca comprida de forro verde, grevas de corda, duas foices de argola e trancado de tres flamulas; boca so em traco, sem cavidade.
Medidas lidas na ficha com regua. Do 130 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from lobo_vivo import *
from feras import pata_marca
_GR, _PR, _CR, _AZ, _TE, _VD, _BB = ('524e60', '383444'), ('ccccd8', 'a0a0b2'), ('fbdcb4', 'dcb488'), ('2546cc', '162c92'), ('2b8a72', '195c4c'), ('96e8a0', '58b070'), ('f6cc8c', 'cc9650'); cinza, prata, creme, azul, teal, verde, bamb = (dupla(*c) for c in (_GR, _PR, _CR, _AZ, _TE, _VD, _BB)); GR, GRE, CR, CRE, AZ, AZE, TE, TEE, TINTA = map(c1, (*_GR, *_CR, *_AZ, *_TE, '120e16'))
R = Regua(.0014, 750, 778); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Lupregente', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 748, 420), p(0, 748, 355), p(0, 752, 185), p(102, 765, 240), p(154, 772, 328), p(186, 760, 408), p(58, 745, 435), p(92, 744, 562), p(116, 757, 698))
m.osso('orelha', 'cabeca', p(30, 742, 110), True); m.osso('manto', 'tronco', p(66, 772, 200), True); m.osso('saia', 'quadril', p(56, 768, 368), True); m.osso('pano', 'quadril', p(0, 672, 372)); m.osso('foice', 'mao', p(194, 755, 446), True)
# ---- corpo
def corpo_(t): Y = R.Y(t.y); t.cor(GR); t.cor(GRE, (t.n[..., 1] < -.25) | (Y < 206)); return t.img
tronco_(m, R, [(505, 750, 750, 0), (485, 798, 706, 40), (445, 814, 688, 64), (400, 812, 682, 64), (360, 806, 682, 58), (325, 808, 680, 58), (290, 818, 666, 76), (252, 822, 656, 94), (222, 814, 674, 82), (200, 802, 698, 50), (178, 796, 706, 36), (150, 794, 712, 32)], (405, 345), corpo_, 1.6)
def pt(ab=.80): return lambda t: (t.cor(AZ), t.cor(AZE, t.c > .5), t.cor(CR, (t.r < .15) | (t.r > ab) | (t.c > .90)), t.cor(CRE, ((t.r < .15) | (t.r > ab) | (t.c > .90)) & (t.c > .5)), t.cor(AZE, t.c > .995), t.img)[-1]
chapa(m, 'tronco', [[p(*q) for q in l] for l in ([(0, 670, 300), (34, 678, 284), (66, 712, 282)], [(0, 670, 326), (34, 680, 320), (62, 716, 320)], [(0, 672, 356), (30, 680, 352), (58, 718, 350)])], 7 * K, pt(.88), (0, 0, 1), True, 1.4)
chapa(m, 'tronco', [[p(*q) for q in l] for l in ([(0, 656, 238), (22, 656, 216), (52, 670, 208), (84, 704, 204)], [(0, 640, 266), (28, 644, 256), (66, 662, 248), (102, 706, 240)], [(0, 646, 308), (26, 654, 288), (58, 672, 280), (90, 712, 268)])], 8 * K, pt(.76), (0, 0, 1), True, 1.7)
chapa(m, 'tronco', [[p(*q) for q in l] for l in ([(0, 820, 230), (50, 818, 230), (98, 786, 236)], [(0, 834, 282), (48, 830, 272), (96, 792, 270)], [(0, 818, 338), (40, 818, 312), (82, 790, 296)])], 8 * K, pt(.80), (0, 0, -1), True, 1.3)
chapa(m, 'tronco', [[p((38 + e) * np.sin(g), 750 - (50 + e) * np.cos(g), Y + e * .5 * max(0, np.cos(g)) ** 3) for g in np.radians(np.linspace(0, 180, 9))] for Y, e in ((192, 0), (206, 10), (222, 24))], 6 * K, lambda t: (t.cor(TE), t.cor(TEE, ((t.c * 4) % 1 > .5) | (t.c > .995)), t.img)[-1], (1, 0, .2), True, 1.3)
B = suave(np.array([p(*q) for q in ((82, 716, 196), (84, 684, 224), (78, 668, 262), (68, 678, 304))]), 2); friso(m, 'tronco', B, 7.5 * K, bamb, True, 6); [aneis(m, 'tronco', B, i, 12 * K, c) for i, c in ((1, teal), (3, bamb), (5, teal))]
# ---- manto em tres camadas
def pega(t, cor): t.cor(cor, pata_marca((t.c - .345) / .050, (.60 - t.r) / .125))
manto(m, p, K, 'manto', [[(50, 736, 214), (96, 710, 262), (116, 712, 330)], [(58, 748, 206), (150, 722, 260), (206, 722, 372)], [(60, 760, 202), (150, 750, 240), (186, 748, 312)], [(62, 770, 200), (168, 772, 240), (258, 780, 372)], [(60, 780, 200), (146, 804, 240), (192, 830, 322)], [(54, 790, 200), (126, 842, 244), (212, 906, 374)], [(40, 798, 202), (86, 856, 250), (116, 880, 330)], [(22, 804, 204), (50, 866, 262), (76, 930, 384)], [(0, 806, 206), (0, 862, 256), (0, 882, 330)]], 5, *_TE, *_CR, _TE[1], .10, 1.3, None, 0)
manto(m, p, K, 'manto', [[(48, 738, 206), (96, 706, 238), (124, 706, 292)], [(58, 748, 196), (154, 716, 226), (222, 714, 304)], [(60, 760, 192), (156, 748, 208), (200, 745, 258)], [(62, 770, 190), (176, 772, 204), (284, 778, 296)], [(60, 780, 190), (152, 806, 206), (210, 834, 262)], [(54, 790, 190), (132, 848, 212), (232, 930, 306)], [(40, 798, 192), (90, 864, 222), (128, 896, 276)], [(22, 804, 194), (52, 880, 232), (86, 964, 330)], [(0, 806, 196), (0, 874, 234), (0, 898, 292)]], 8, *_AZ, *_CR, _TE[1], .17, 1.7, pega)
manto(m, p, K, 'manto', [[(48, 736, 198), (88, 712, 208), (112, 706, 238)], [(56, 752, 184), (134, 742, 172), (208, 752, 128)], [(58, 772, 180), (126, 786, 186), (164, 798, 214)], [(50, 786, 178), (122, 834, 176), (204, 912, 162)], [(34, 796, 180), (70, 856, 196), (98, 890, 226)], [(18, 802, 182), (40, 868, 200), (60, 938, 222)], [(0, 804, 184), (0, 860, 204), (0, 884, 240)]], 8, *_AZ, *_CR, _TE[1], .20, 1.5)
P = [p(*q) for q in ((232, 768, 196), (194, 734, 214), (156, 712, 240))]; friso(m, 'manto', P, 6.5 * K, bamb, True, 7); [bola(m, 'manto', q, 12 * K, c, True, 8) for q, c in zip(P, (teal, bamb, teal))]
mecha(m, 'tronco', R, [(0, 716, 172, 22), (0, 692, 190, 24), (0, 668, 204, 17), (0, 652, 222, 0)], cinza, .9, False)
# ---- aureola de bambu
ar = lambda g, r=120: V(*p(r * np.sin(np.radians(g)), 862 + 26 * (1 - np.cos(np.radians(g))), 152 - r * np.cos(np.radians(g)))); A = [ar(g) for g in np.arange(0, 141, 14)]; friso(m, 'tronco', [*A[::-1], *[q * V(-1, 1, 1) for q in A[1:]]], 7 * K, bamb, False, 6)
[aneis(m, 'tronco', A, i, 12 * K, c) for i, c in ((2, teal), (5, bamb), (7, teal), (9, bamb))]
for g, r in ((28, 5), (70, 5)): a = ar(g, 26) + V(0, 0, .05); friso(m, 'tronco', [a, ar(g)], r * K, bamb, True, 6); aneis(m, 'tronco', [a, a * .35 + ar(g) * .65, ar(g)], 1, 8.5 * K, teal)
az_ = folha_(*_AZ, *_CR, .19); petala(m, p, K, 'tronco', [(94, 882, 112, 24), (128, 888, 92, 20), (160, 894, 64, 0)], az_, (0, 0, 1), True, 6, 6); petala(m, p, K, 'tronco', [(108, 890, 152, 26), (146, 896, 138, 20), (180, 900, 116, 0)], az_, (0, 0, 1), True, 6, 6)
# ---- cinto de cordas, no, fitas e casaca
aro(m, 'quadril', p(0, 746, 350), 66 * K, 72 * K, 8 * K, bamb, 14, (0, 1, 0)); aro(m, 'quadril', p(0, 746, 366), 69 * K, 75 * K, 8 * K, teal, 14, (0, 1, 0)); no_laco(m, 'quadril', p(0, 664, 360), 21 * K, 7 * K, verde, (0, 0, 1), 4); aneis(m, 'quadril', [p(30, 672, 352), p(42, 682, 352), p(52, 694, 352)], 1, 14 * K, bamb)
petala(m, p, K, 'pano', [(3, 664, 372, 8), (12, 652, 440, 12), (22, 644, 508, 10), (24, 640, 524, 0)], folha_(*_VD), (0, 0, 1), True, 4, 3); petala(m, p, K, 'pano', [(0, 668, 372, 10), (0, 660, 430, 14), (0, 654, 476, 0)], folha_(*_VD), (0, 0, 1), False, 4, 3)
manto(m, p, K, 'saia', [[(58, 712, 374), (130, 712, 500), (172, 722, 604)], [(66, 730, 370), (168, 738, 510), (252, 750, 692)], [(68, 750, 368), (162, 780, 510), (212, 806, 634)], [(64, 772, 368), (140, 828, 510), (202, 906, 714)], [(48, 792, 368), (88, 850, 510), (110, 884, 630)], [(28, 804, 368), (54, 858, 510), (66, 912, 716)], [(5, 808, 370), (8, 850, 505), (12, 872, 610)]], 8, *_AZ, *_CR, _TE[0], .13, 1.6)
manto(m, p, K, 'saia', [[(52, 718, 374), (112, 722, 480), (142, 732, 575)], [(58, 736, 370), (138, 750, 490), (196, 762, 650)], [(60, 756, 370), (128, 790, 490), (150, 806, 590)], [(54, 776, 370), (100, 822, 490), (126, 866, 656)], [(40, 790, 370), (70, 834, 490), (82, 854, 590)], [(22, 800, 370), (40, 840, 490), (44, 872, 660)], [(3, 802, 372), (4, 834, 485), (4, 850, 580)]], 5, *_TE, *_TE, _TE[1], .001, 1., None, 0)
for L, o in (([(40, 676, 362, 20), (74, 662, 398, 30), (92, 660, 446, 0)], (.6, 0, 1)), ([(62, 722, 360, 22), (112, 716, 398, 32), (138, 714, 450, 0)], (1, .2, .3)), ([(58, 780, 360, 22), (102, 808, 400, 32), (124, 826, 452, 0)], (.8, .2, -.7)), ([(20, 806, 360, 22), (38, 842, 410, 30), (44, 856, 466, 0)], (.3, .1, -1))): petala(m, p, K, 'saia', L, az_, o, True, 6, 10)
# ---- bracos, manoplas
def pelo(t): s = np.where(t.x < 0, -1, 1); t.cor(GR); t.cor(GRE, (t.n[..., 0] * s < -.35) | (t.n[..., 1] < -.5)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((84, 765, 236, 32, 36), (110, 766, 258, 38, 42), (134, 770, 292, 33, 37), (152, 772, 322, 26, 30), (163, 771, 346, 31, 33), (177, 765, 382, 23, 25), (187, 760, 410, 19, 21), (192, 757, 430, 20, 22))], (328, 406), pelo, 1.4, 12)
def aba(o, A, B, L, ang, esp, pinta, n=11):
    """Placa em volta de um osso inclinado: L = [(posicao 0..1, raio, bico para cima)]; 0 grau = frente."""
    A, B = V(*p(*A)), V(*p(*B)); w = uni(B - A); u = uni(V(0, 0, 1) - w * w[2]); v = np.cross(w, u); v = v if v[0] > 0 else -v; chapa(m, o, [[A + (B - A) * k + (v * np.sin(g) + u * np.cos(g)) * r * K - w * b * K * max(0, np.cos(g - np.radians(sum(ang) / 2))) ** 2 for g in np.radians(np.linspace(*ang, n))] for k, r, b in L], esp * K, pinta, (1, 0, .3), True, 1.5)
def ferro(t): e = t.c > .5; t.cor(AZ); t.cor(AZE, e); b = (t.r < .30 - .16 * abs(t.c - .5)) | (t.r > .76) | (t.c < .10) | (t.c > .90); t.cor(CR, b); t.cor(CRE, b & e); t.cor(TEE, t.c > .995); return t.img
aba('braco', (102, 765, 240), (154, 772, 328), ((.52, 45, 0), (.78, 42, 0), (.98, 36, 18)), (-80, 230), 7, ferro); aba('antebraco', (154, 772, 328), (186, 760, 408), ((-.06, 42, 40), (.22, 42, 10), (.62, 31, 0), (.84, 31, 0)), (-100, 240), 7, ferro); aneis(m, 'antebraco', [p(177, 765, 384), p(184, 761, 402), p(189, 758, 414)], 1, 27 * K, verde); punho(m, 'mao', p(194, 755, 446), K, 1.45, cinza, cinza)
# ---- pernas
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((54, 748, 420, 42, 56), (72, 736, 465, 50, 58), (84, 735, 515, 46, 53), (92, 742, 560, 36, 42), (98, 750, 606, 40, 45), (108, 755, 655, 30, 34), (116, 757, 698, 30, 34), (119, 756, 714, 34, 38))], (562, 696), pelo, 1.4, 14)
petala(m, p, K, 'coxa', [(82, 690, 462, 1), (88, 678, 506, 32), (90, 680, 540, 26), (92, 692, 582, 1)], az_, (.25, 0, 1), True, 7, 12); petala(m, p, K, 'coxa', [(126, 740, 452, 1), (138, 736, 500, 30), (130, 744, 556, 1)], az_, (1, 0, .1), True, 6, 9)
gr = placa_(*_AZ, *_CR, .17, .12); meia(m, p, K, 'canela', [(94, 744, 580, 46, -34), (97, 748, 606, 53, -8), (104, 752, 648, 43, 0), (111, 756, 682, 37, 6)], (-95, 115), 7, gr, 11, 1.5)
for s in (1, -1): friso(m, 'canela', [p(98 + 60 * np.sin(g), 748 - 64 * np.cos(g), 607 + s * 24 * g) for g in (-1.25, -.62, 0, .62, 1.25)], 5.5 * K, verde, True, 5)
bola(m, 'canela', p(98, 681, 607), 10 * K, verde, True, 7); meia(m, p, K, 'canela', [(112, 757, 682, 46, -20), (117, 758, 712, 60, -6)], (-165, 165), 7, lambda t: (t.cor(CR), t.cor(CRE, (t.c > .62)), t.cor(AZ, (abs(t.c - .5) < .11) & (abs(t.r - .5) < .26)), t.cor(CRE, t.c > .995), t.img)[-1], 13); aneis(m, 'canela', [p(109, 756, 672), p(112, 757, 684), p(115, 757, 696)], 1, 42 * K, teal)
patas(m, p, K, 139, 802, 626, 706, 778, 66, cinza, creme)
# ---- cabeca
OV, KO = [], .092
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(GR); t.cor(GRE, (t.n[..., 1] < -.45)); mz = Y > np.interp(X, [655, 670, 688, 708, 730, 760], [150, 150, 149, 149, 155, 168]); t.cor(CR, mz); t.cor(CRE, mz & (t.n[..., 1] < -.45))
    t.cor(CR, (X < 740) & poli(a, Y, [(2, 140), (8, 132), (20, 125), (34, 115), (46, 113), (34, 106), (20, 111), (9, 118), (3, 107), (1.2, 114)])); t.cor(TINTA, (X < 726) & poli(a, Y, [(9, 135), (20, 128), (34, 119), (32, 125), (21, 132), (11, 139)])); olho_solto(t, OV, KO, '46c47a', '120e16'); t.cor(TINTA, (X < 692) & (abs(Y - np.interp(X, [661, 670, 692], [154, 158, 156])) < 1.1)); return t.img
cabeca(m, R, [(X0, Y0, X1, Y1, w * K) for X0, Y0, X1, Y1, w in ((800, 142, 800, 142, 0), (790, 113, 792, 174, 32), (768, 103, 770, 184, 45), (742, 102, 744, 184, 47), (721, 109, 724, 178, 42), (704, 120, 708, 172, 33), (691, 129, 695, 170, 23), (679, 136, 682, 168, 17), (667, 140, 669, 165, 12.5), (658, 145, 660, 157, 8), (654, 151, 654, 151, 0))], cara, 3.6)
elip(m, 'cabeca', p(0, 660, 146), (7.5 * K, 6 * K, 6.5 * K), lambda t: t.cor(TINTA).img, False, 9)
orelha(m, R, (30 * K, 744, 114), (35 * K, 740, 50), 21 * K, GR, GRE, CR, (.35, 0, 1))
for c, q in ((prata, [(38, 730, 124, 9), (58, 752, 116, 13), (80, 790, 106, 0)]), (prata, [(40, 724, 138, 10), (70, 748, 136, 15), (98, 792, 132, 0)]), (prata, [(38, 720, 150, 10), (70, 742, 156, 16), (98, 780, 164, 0)]), (prata, [(34, 720, 160, 10), (60, 736, 174, 15), (80, 768, 194, 0)]), (prata, [(24, 720, 168, 9), (40, 726, 186, 13), (46, 744, 214, 0)]), (cinza, [(34, 768, 120, 17), (54, 806, 112, 17), (64, 856, 92, 0)]), (cinza, [(34, 772, 146, 19), (58, 812, 146, 19), (74, 868, 142, 0)]), (cinza, [(12, 744, 108, 9), (14, 740, 92, 8), (12, 742, 70, 0)])): mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], c, .42 if c is prata else .55, True)
for q in ([(0, 728, 108, 9), (0, 726, 94, 8), (0, 732, 74, 0)], [(0, 780, 122, 20), (0, 820, 116, 18), (0, 866, 108, 0)], [(0, 784, 160, 22), (0, 820, 176, 18), (0, 850, 214, 0)]): mecha(m, 'cabeca', R, q, cinza, .7, False)
# ---- foices de argola
Hh = V(*p(194, 755, 446)); U, W, N_ = V(.55, 0, .835), V(0, 1, 0), V(.835, 0, -.55); q = lambda a, b, d=0.: tuple(Hh + U * a + W * b + N_ * d); C_ = [q(.074 * np.cos(g), .074 * np.sin(g)) for g in np.radians(np.arange(0, 360, 30))]; friso(m, 'foice', C_, .0115, bamb, True, 6, True); [aneis(m, 'foice', C_, i, .019, c) for i, c in ((3, teal), (8, teal), (11, verde))]; friso(m, 'foice', [q(-.070, 0), q(.070, 0)], .0115, teal, True, 7)
fo = [(.010, .150, .020, .158), (.070, .125, .105, .160), (.112, .060, .170, .080), (.120, -.030, .190, -.045), (.094, -.125, .152, -.165), (.034, -.215, .066, -.262), (-.062, -.300, -.058, -.306)]
def fl(t): t.cor(CR); t.cor(CRE, t.c < .12); f = (t.c > .10) & (t.c < .80) & (t.r > .08) & (t.r < .86); t.cor(AZ, f); t.cor(AZE, f & (t.c < .42)); return t.img
chapa(m, 'foice', [[q(a, b), q((a + c) / 2, (b + d) / 2, .010), q(c, d)] for a, b, c, d in fo], .012, fl, tuple(N_), True, 1.6); friso(m, 'foice', [q(a, b) for a, b, _, _ in fo[:-1]], .0085, bamb, True, 6)
# ---- trancado e flamulas
T = [p(*q) for q in ((50, 806, 374), (112, 850, 424), (170, 888, 456), (226, 906, 458))]; rabo_(m, T, 14 * K, teal); bola(m, 'cauda2', T[-1], 15 * K, bamb, n=9)
for q, L, g, d in (((250, 914, 462), 118, 92, 52), ((244, 910, 500), 118, 88, 32), ((226, 904, 536), 118, 84, 12)): q = p(*q); friso(m, 'cauda2', [T[-1], q], 4.5 * K, teal, False, 6); bola(m, 'cauda2', q, 10 * K, bamb, n=8); flama(m, 'cauda2', V(*q) - V(0, 6 * K, 0), L * K, 33 * K, g, _GR[1], _CR[0], '120e16', d)
src = open(AQUI + '/130_lupregente.py', encoding='utf8').read(); exec(compile(src[src.index('def duas(corpo_, D, E'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 24 * K, R.p(0, 0, 137)[1], .009); OV[1] = uni(OV[1] * V(1, .4, 1))
MED = rv.medidas('lupregente', OV[0], OV[1], KO, iris=[[160, 250, 190], [70, 196, 122], [16, 92, 62]], longe=4.4); MED['olho'] = plano(OV, 24)
CARAS = rv.caras(dict(abre=.85, bravo=.95, pupila=.5, boca=0, sorriso=0), animado=dict(abre=1.2, bravo=.5, pupila=.6), bravo=dict(bravo=1.3), assustado=dict(abre=1.35, pupila=.4), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
