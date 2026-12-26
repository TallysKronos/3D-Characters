"""093 Etrusvara, refeito do zero pela ficha: lanceiro lobo jovem e esguio, verde e creme, juba em pontas, peitoral e ombreiras roxas de debrum, asas de vara nos ombros, lanca com estandarte e cauda trancada de duas folhas; boca so em traco, sem cavidade.
Medidas lidas na ficha com regua. Do 093 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from lobo_vivo import *
_VD, _CR, _RX, _PS, _MD = ('2a9a54', '1c6a3e'), ('fdeccf', 'e3c69e'), ('7e3a60', '542642'), ('f6a66c', 'c87440'), ('f3cd8c', 'cc9a56'); verde, creme, roxo, pess, mad = (dupla(*c) for c in (_VD, _CR, _RX, _PS, _MD)); VD, VDE, CR, CRE, RX, RXE, PS, PSE, TINTA = map(c1, (*_VD, *_CR, *_RX, *_PS, '1c0c16'))
R = ReguaD(.00132, 860, 808); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Etrusvara', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 860, 465), p(0, 862, 405), p(0, 862, 245), p(74, 862, 285), p(116, 854, 385), p(120, 862, 470), p(42, 860, 490), p(70, 862, 600), p(101, 834, 735))
m.osso('orelha', 'cabeca', p(42, 838, 118), True); m.osso('vela', 'tronco', p(66, 815, 285), True); m.osso('lanca', 'mao_D', p(-120, 862, 488))
# ---- corpo
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; fr = X > 862; t.cor(VD); b = fr & (a < np.interp(Y, [205, 250, 330, 372, 425, 470, 508], [20, 26, 28, 34, 34, 24, 0])); t.cor(CR, b); t.cor(CRE, b & (Y < 222)); return t.img
tronco_(m, R, [(514, 866, 866, 0), (495, 822, 904, 30), (468, 808, 908, 50), (440, 812, 906, 47), (405, 826, 904, 36), (375, 824, 914, 42), (340, 816, 924, 54), (300, 812, 924, 60), (272, 822, 908, 52), (252, 834, 894, 34), (225, 836, 890, 30), (190, 834, 890, 28)], (440, 395), corpo_)
def pl(t): t.cor(RX); t.cor(RXE, (t.c > .5)); b = (t.r < .13) | (t.r > .80); t.cor(PS, b); t.cor(PSE, b & (t.c > .5)); t.cor(RXE, t.c > .995); return t.img
chapa(m, 'tronco', [[p(*q) for q in l] for l in ([(0, 926, 306), (18, 918, 280), (40, 902, 258), (60, 866, 252)], [(0, 940, 326), (26, 934, 318), (54, 912, 312), (68, 866, 312)], [(0, 934, 346), (26, 929, 354), (50, 908, 366), (62, 866, 364)])], 6 * K, pl, (0, 0, 1), True, 1.7)
chapa(m, 'tronco', [[p(*q) for q in l] for l in ([(0, 814, 250), (34, 818, 250), (60, 856, 252)], [(0, 802, 306), (38, 808, 308), (68, 858, 312)], [(0, 808, 344), (34, 816, 354), (62, 858, 364)])], 6 * K, pl, (0, 0, -1), True, 1.4)
OM = [[(38, 908, 280), (44, 898, 254), (46, 862, 244), (44, 828, 254), (38, 818, 280)], [(76, 917, 284), (82, 902, 254), (86, 862, 243), (82, 824, 254), (76, 810, 284)], [(106, 912, 298), (116, 898, 274), (122, 862, 264), (116, 828, 274), (106, 814, 298)], [(118, 906, 316), (127, 892, 303), (133, 862, 299), (127, 834, 303), (118, 820, 316)]]
chapa(m, 'braco', [[p(*q) for q in l] for l in OM], 6 * K, lambda t: (t.cor(RX), t.cor(RXE, (t.r > .52) | (t.c > .78)), t.cor(PS, (t.r > .80) | (t.c < .10) | (t.c > .90)), t.cor(RXE, t.c > .995), t.img)[-1], (.6, 1, 0), True, 1.6); friso(m, 'braco', [p(*q) for q in OM[-1]], 4.5 * K, pess, True, 6); bola(m, 'braco', p(54, 918, 290), 8.5 * K, pess, True, 8)
# ---- bracos, punhos
def braco_(t): Y = R.Y(t.y); t.cor(VD); t.cor(VDE, volta(t, 250) > .55); t.cor(CR, volta(t, 52) > 1 - .34 * np.clip(1 - abs(Y - 340) / 42, 0, 1)); t.cor(CR, volta(t, 115) > 1 - .30 * np.clip(1 - abs(Y - 408) / 26, 0, 1)); t.cor(CR, Y > 448 + 8 * volta(t, 90)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((62, 862, 276, 20, 24), (82, 861, 312, 21, 25), (102, 856, 352, 17, 20), (116, 853, 385, 15, 17), (121, 855, 412, 18, 21), (121, 859, 444, 13, 15), (120, 862, 470, 11.5, 13))], (385, 466), braco_, 2., 12)
mecha(m, 'antebraco', R, [(122 * K, 846, 404, 15), (130 * K, 834, 384, 10), (134 * K, 824, 356, 0)], verde, .55); mecha(m, 'antebraco', R, [(128 * K, 858, 424, 12), (138 * K, 852, 408, 8), (143 * K, 846, 384, 0)], verde, .55); mecha(m, 'antebraco', R, [(124 * K, 850, 452, 9), (134 * K, 844, 444, 7), (141 * K, 838, 428, 0)], creme, .55)
punho(m, 'mao', p(120, 862, 488), K, 1.05, creme, creme)
# ---- pernas
def perna_(t):
    Y = R.Y(t.y); t.cor(VD); t.cor(VDE, volta(t, 235) > .45); f = lambda g, y0, y1, w: t.cor(CR, volta(t, g + (Y - y0) * .10) > 1 - w * np.clip(np.minimum((Y - y0) / (y1 - y0) * 1.6, (y1 - Y) / (y1 - y0) * 2.6), 0, 1)); f(24, 470, 600, .115); f(80, 455, 560, .075); t.cor(CR, Y > 742); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((36, 858, 464, 30, 46), (46, 860, 502, 38, 54), (57, 863, 552, 34, 48), (69, 864, 600, 25, 34), (82, 842, 640, 29, 32), (92, 834, 680, 24, 26), (101, 834, 725, 18, 21), (103, 838, 748, 20, 25))], (600, 735), perna_, 2., 14)
braceleta(m, 'canela', p(92, 834, 684), p(101, 834, 740), 27 * K, 24 * K, 5 * K, roxo, True, 12, 1.08); braceleta(m, 'canela', p(90, 834, 668), p(94, 834, 692), 35 * K, 32 * K, 7 * K, pess, True, 12, 1.06); braceleta(m, 'canela', p(100, 834, 730), p(103, 835, 748), 27 * K, 30 * K, 6 * K, pess, True, 12, 1.08)
patas(m, p, K, 122, 808, 950, 746, 808, 46, creme, roxo)
# ---- asas de vara
A, B, C, D, E_ = (V(*p(*q)) for q in ((66, 816, 282), (182, 732, 243), (257, 650, 412), (56, 814, 334), (160, 742, 346)))
def vela(t): t.cor(VD); t.cor(VDE, t.c < .34); t.cor(CR, abs(t.c - .30 - .42 * t.r) < .10 * np.sin(np.pi * np.clip(t.r * .9 + .08, 0, 1))); return t.img
chapa(m, 'vela', [[A, (A + B) / 2, B], [(A + D) / 2, (A + B + D + C) / 4 + V(0, .012, -.012), (B + C) / 2], [D, E_, C]], 5 * K, vela, (0, 0, 1), True, 1.5); friso(m, 'vela', [A, B], 8 * K, mad, True, 7); friso(m, 'vela', [B, C], 7 * K, mad, True, 7); friso(m, 'vela', suave(np.array([D, E_, C]), 2), 5.5 * K, pess, True, 6); [bola(m, 'vela', tuple(q), 14 * K, mad, True, 9) for q in (B, C)]; aneis(m, 'vela', [A, A + (B - A) * .82, B], 1, 11 * K, mad)
# ---- cabeca
OV, KO = [], .130
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; so = t.n[..., 1] < -.45; t.cor(CR); t.cor(CRE, so); g = Y < np.interp(X, [800, 850, 885, 908, 924, 936], [150, 134, 130, 137, 150, 160]); g &= ~((X > 880) & poli(a, Y, [(-1, 104), (7, 118), (9, 130), (5, 142), (-1, 150)])); g |= poli(X, Y, [(941, 158), (925, 173), (900, 174), (880, 184), (842, 196), (856, 180), (830, 166), (866, 156), (884, 158), (900, 150), (924, 150)]) & (a > 9)
    t.cor(VD, g); t.cor(VDE, g & (X < 846)); olho_solto(t, OV, KO, 'b81e40', '1c0c16'); t.cor(TINTA, (X > 928) & (abs(Y - np.interp(X, [928, 940, 962, 970], [187, 191, 190, 184])) < 1.2)); return t.img
cabeca(m, R, [(X0, Y0, X1, Y1, w * K) for X0, Y0, X1, Y1, w in ((800, 165, 800, 165, 0), (806, 124, 810, 206, 30), (828, 106, 834, 213, 45), (860, 102, 862, 214, 51), (890, 110, 888, 212, 48), (911, 124, 908, 211, 39), (927, 141, 922, 210, 28), (943, 154, 938, 209, 20), (960, 161, 954, 207, 14), (971, 167, 965, 199, 9), (977, 178, 977, 178, 0))], cara, 3.6)
elip(m, 'cabeca', p(0, 970, 171), (7.4 * K, 6.4 * K, 7 * K), roxo, False, 9)
orelha(m, R, (40 * K, 838, 122), (42 * K, 842, 28), 31 * K, VD, VDE, CR, (.35, 0, 1))
for c, q in ((creme, [(42, 842, 140, 16), (66, 800, 136, 19), (82, 735, 128, 0)]), (creme, [(44, 850, 168, 17), (78, 806, 174, 21), (106, 736, 178, 0)]), (creme, [(30, 872, 188, 12), (62, 826, 202, 19), (86, 758, 216, 0)]), (verde, [(30, 850, 206, 14), (46, 828, 222, 13), (50, 796, 240, 0)]), (verde, [(34, 836, 122, 15), (54, 806, 114, 14), (64, 774, 104, 0)]), (verde, [(24, 822, 156, 24), (40, 780, 152, 22), (46, 722, 154, 0)]), (verde, [(24, 826, 190, 22), (36, 794, 200, 20), (40, 742, 204, 0)]), (verde, [(18, 880, 112, 9), (24, 866, 98, 7), (28, 848, 86, 0)])): mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], c, .5, True)
mecha(m, 'cabeca', R, [(0, 826, 110, 16), (0, 796, 104, 14), (0, 762, 112, 0)], verde, .7, False); mecha(m, 'cabeca', R, [(0, 812, 170, 26), (0, 780, 192, 22), (0, 752, 240, 0)], creme, .7, False)
# ---- cauda trancada de duas folhas
Q = [p(*q) for q in ((14, 806, 458), (54, 760, 505), (94, 732, 565), (130, 746, 606), (160, 786, 606))]; m.osso('cauda1', 'quadril', Q[0]); m.osso('cauda2', 'cauda1', Q[2]); m.osso('fita1', 'cauda2', Q[4]); tranca(m, 'cauda1', Q[:3], 15 * K, roxo, 26 * K); tranca(m, 'cauda2', Q[2:], 15 * K, roxo, 26 * K); bola(m, 'fita1', Q[4], 16 * K, pess, n=9)
for L in ([(164, 790, 604, 6), (218, 800, 584, 24), (268, 812, 612, 22), (316, 826, 664, 0)], [(164, 790, 612, 6), (202, 800, 650, 24), (236, 812, 698, 22), (262, 822, 752, 0)]): petala(m, p, K, 'fita1', L, folha_(*_VD, *_CR, .10), (-.15, .3, 1), False, 5, 7)
# ---- lanca de estandarte
H = V(*p(-120, 862, 488)); P = lambda z, y=0., x=0.: tuple(H + V(x, y, z)); m.tubo('lanca', [(*P(z), .0105, .0105) for z in (-.26, .56)], mad, 8, (0, 1, 0), livre=True)
for z, r, c in ((-.262, .023, pess), (-.222, .0165, pess), (.120, .0150, mad), (.245, .0150, mad), (.380, .0175, mad), (.548, .0230, mad), (.505, .0165, mad)): m.tubo('lanca', [(*P(z + d * .013), r * k, r * k) for d, k in ((-1, .8), (-.6, 1), (.6, 1), (1, .8))], c, 9, (0, 1, 0), livre=True)
def lam(t): y, x = t.y - H[1], t.x - H[0]; t.cor(CR); t.cor(CRE, y * np.where(x < 0, -1, 1) < 0); return t.img
sem_espelho(m, 'lanca', 'mao_D', [(*P(z), u, v) for z, u, v in ((.560, .008, .012), (.625, .016, .050), (.670, .015, .046), (.815, 0, 0))], lam, 1.6, (1, 0, 0), (0, 1, 0), 4)
a, b, c = V(*P(.535)), V(*P(.392)), V(*P(.450, -.115)); chapa(m, 'lanca', [[a, (a + b) / 2, b], [(a + c) / 2, (a + b + c * 2) / 4, (b + c) / 2], [c + V(0, .006, .004), c + V(0, .006, 0), c + V(0, .006, -.004)]], .007, lambda t: (t.cor(VD), t.cor(VDE, t.c > .5), t.img)[-1], (1, 0, 0), False, 1.4); friso(m, 'lanca', [a, c, b], .0075, mad, False, 6); bola(m, 'lanca', tuple(c), .0145, mad, n=8)
src = open(AQUI + '/093_etrusvara.py', encoding='utf8').read(); exec(compile(src[src.index('FIO = (0, 0, 1)'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 29 * K, R.p(0, 0, 161)[1], .010); OV[1] = uni(OV[1] * V(1, .4, 1))
MED = rv.medidas('etrusvara', OV[0], OV[1], KO, iris=[[240, 96, 120], [184, 30, 64], [96, 10, 34]], longe=4.4); MED['olho'] = plano(OV, 26)
CARAS = rv.caras(dict(abre=1.05, bravo=.75, pupila=.7, boca=0, sorriso=0), animado=dict(abre=1.3, bravo=.3, pupila=.8), bravo=dict(bravo=1.2), assustado=dict(abre=1.45, pupila=.45), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
