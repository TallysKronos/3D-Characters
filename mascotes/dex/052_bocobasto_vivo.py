"""052 Bocobasto, refeito do zero pela ficha: bruto baixo de dorso em cupula, cabeca de capacete com bocarra pintada, faces creme em bicos, antebracos em lamina com divisas e pavilhao de membrana preso por duas hastes; sem mandibula.
Medidas lidas na ficha com regua (potro.py). Do 052 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *
from vivo import *
from canino_vivo import *
from potro import perna
from voo import poli
UV, UVE, NG, NGE, CR, CRE, RB, RBE, BO, TINTA = map(c1, ('642f52', '451c39', '3a1c30', '26101f', 'fdeacf', 'dfbb95', 'cf2a40', '8c1a2c', '8a1c2c', '12060c')); uva, negro, creme, rubro = duas(UV, UVE), duas(NG, NGE), duas(CR, CRE), duas(RB, RBE)
R = Regua(.0017, 975, 612); K_ = R.k; p = lambda a, X, Y: tuple(R.p(a * K_, X, Y)); m = Mascote('Bocobasto', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1030, 415), p(0, 1010, 380), p(0, 880, 300), p(165, 945, 285), p(200, 925, 362), p(228, 880, 480), p(92, 1010, 415), p(102, 1002, 510), p(110, 998, 582)); m.osso('vela', 'tronco', p(0, 900, 270))
def meia(q, n=17, e=.9): Y, b, f, w = q; c, d = (b + f) / 2, (f - b) / 2; return [R.p(max(0., w) * np.sin(g) ** e if 0 < g < 3.14 else 0, c + d * np.cos(g), Y) for g in np.linspace(0, np.pi, n)]
macio = lambda L: [(q[0], q[1], q[2], max(0, q[3])) for q in suave(np.array(L, float), 2)]
# ---- dorso em cupula, com divisas creme em V na frente e nas costas
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K_; v = Y + .85 * a; fr = X < 975; t.cor(NG); t.cor(NGE, t.n[..., 1] < -.5); t.cor(UV, ~fr & (v < 372)); t.cor(CR, ~fr & (v > 372) & (v < 432)); t.cor(UV, ~fr & (v > 432)); t.cor(CR, fr & (v > 388) & (v < 452)); t.cor(CRE, (v > 420) & (v < np.where(fr, 452, 432)) & (t.n[..., 1] < -.2)); t.cor(NG, abs(v - np.where(fr, 418, 402)) < 1.6); t.cor(UV, fr & (v > 452)); return t.img
Q = macio([(485, 1030, 1030, 0), (470, 1095, 960, .050), (435, 1122, 922, .098), (390, 1110, 880, .150), (340, 1085, 850, .190), (290, 1066, 846, .196), (245, 1052, 856, .172), (214, 1028, 890, .108), (204, 965, 965, 0)]); h = np.array([q[0] for q in Q]); w = degrau(-h, -425., -375.); couro(m, ['quadril', 'tronco'], np.array([meia(q) for q in Q]), np.repeat(np.stack([1 - w, w], -1)[:, None], 17, 1), pele, 2., p(0, 975, 350))
lamina(m, 'quadril', [(*p(0, 1062, 300), .120), (*p(0, 1116, 330), .170), (*p(0, 1148, 378), .160), (*p(0, 1164, 425), .095), (*p(0, 1176, 474), .002)], .018, lambda t: (t.cor(UV), t.cor(CR, (abs(t.r + .9 * abs(t.c - .5) - .74) < .13)), t.cor(NG, t.r + .9 * abs(t.c - .5) < .36), t.img)[-1], (0, .5, -1), .03, False, 1.4)
# ---- cabeca: capacete com bico, mascara escura, faces creme e bocarra
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K_; f = X < 835; t.cor(UV); t.cor(UVE, t.n[..., 1] < -.5); [t.cor(NGE, (abs(a - k * np.clip((Y - 170) / 60, .3, 1.3)) < 1.5) & (Y < 262) & (X > 735)) for k in (0., 48.)]
    t.cor(NG, f & (Y > 322 - 1.05 * a) & (a < 92)); t.cor(CR, (X < 878 + 10 * np.sin(Y / 9)) & poli(a, Y, [(-1, 312), (22, 314), (52, 314), (78, 306), (90, 262), (104, 228), (150, 222), (150, 336), (104, 346), (70, 380), (-1, 400)])); t.cor(CRE, (X < 900) & (Y > 372) & (a < 110)); t.cor(UV, f & poli(a, Y, [(-1, 200), (30, 290), (10, 309), (0, 318), (-1, 318)]))
    e = lambda x, y: (X < 790) & ((a / x) ** 2 + ((Y - 345) / y) ** 2 < 1); t.cor(TINTA, e(51, 29)); M = e(47.5, 25.5); t.cor(BO, M); t.cor(RB, M & (((a) / 34) ** 2 + ((Y - 358) / 11) ** 2 < 1)); s = abs((a / 13.5 % 1) - .5) * 2; hh = np.sqrt(np.clip(1 - (a / 47.5) ** 2, 0, 1)) * 25.5; t.cor(CR, M & ((Y < 345 - hh + 15 * s) | (Y > 345 + hh - 13 * (1 - s)))); return t.img
cabeca(m, R, [(1010, 235, 1010, 235, 0), (990, 202, 965, 320, .150), (930, 188, 920, 338, .190), (870, 190, 878, 356, .200), (820, 206, 832, 374, .186), (780, 228, 788, 382, .160), (748, 254, 756, 384, .136), (724, 282, 734, 381, .116), (709, 304, 719, 375, .092), (702, 320, 710, 364, .060), (702, 343, 702, 343, 0)], cara, 4.)
g_ = np.arange(16) * np.pi / 8; labio = []
for g in g_: x, Y = 51 * np.sin(g), 345 - 29 * np.cos(g); q, n_ = rv.pousa(m, cara, abs(x) * K_, R.p(0, 0, Y)[1], .002); labio.append((x * K_, q[1], q[2]))
friso(m, 'cabeca', labio, .0105, creme, False, 7, True)
for q in ([(.150, 842, 262, 24), (.205, 862, 240, 18), (.252, 884, 214, 0)], [(.165, 838, 290, 24), (.215, 852, 282, 17), (.262, 872, 268, 0)], [(.150, 828, 326, 22), (.196, 838, 326, 15), (.236, 852, 322, 0)]): mecha(m, 'cabeca', R, q, creme, .5)
# ---- bracos: ombro creme, cotovelo escuro e lamina com divisa
def braco_(t):
    a, X, Y = abs(t.x) / K_, R.X(t.z), R.Y(t.y); g = np.degrees(np.arctan2(X - np.interp(Y, [330, 380, 430, 480, 530, 608], [936, 903, 895, 881, 865, 844]), a - 227)); v = Y - 66 * abs(((g / 90 + .5) % 1) - .5) * 2; t.cor(UV); t.cor(UVE, (t.n[..., 1] < -.45)); t.cor(CR, (Y > 282) & (Y < 322)); t.cor(CRE, (Y > 310) & (Y < 322)); t.cor(NG, (Y >= 322) & (Y < 350)); t.cor(CR, (v > 372) & (v < 428)); t.cor(CRE, (v > 414) & (v < 428)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(.225, 948, 232, .030, .040), (.275, 948, 248, .090, .105), (.312, 945, 288, .108, .122), (.335, 938, 328, .092, .106), (.352, 924, 352, .080, .092), (.372, 908, 386, .108, .118), (.386, 895, 430, .126, .136), (.390, 881, 476, .120, .130), (.392, 866, 524, .090, .100), (.392, 853, 568, .048, .056), (.390, 844, 608, .002, .002)], (352, 470), braco_, 2.2, 14)
for q in ([(.250, 900, 252, 26), (.340, 896, 256, 24), (.420, 900, 284, 0)], [(.245, 948, 238, 32), (.350, 948, 236, 30), (.452, 952, 264, 0)], [(.240, 1000, 248, 28), (.330, 1008, 252, 25), (.405, 1018, 280, 0)]): mecha(m, 'braco', R, q, uva, .8, n=8)
# ---- pernas curtas e dedos creme
def coxa_(t): Y = R.Y(t.y); t.cor(UV); t.cor(UVE, t.n[..., 1] < -.35); t.cor(NG, Y > 506 + 5 * np.sin(np.arctan2(t.n[..., 2], t.n[..., 0]) * 3)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(.120, 1018, 372, .040, .060), (.156, 1012, 402, .088, .108), (.162, 1006, 448, .098, .118), (.168, 1002, 490, .078, .092), (.176, 1000, 520, .066, .076), (.184, 998, 556, .076, .088), (.190, 990, 590, .096, .116), (.190, 990, 611, .092, .112)], (500, 580), coxa_, 2., 14)
for d in (-1, 0, 1): c = p(112 + d * 50, 918 + abs(d) * 14, 585); m.tubo('pe', [(c[0], c[1] * f, c[2] + z, .043 * r, .043 * r) for f, z, r in ((1.0, -.09, .75), (1.0, -.03, 1.08), (.92, .022, 1.), (.72, .058, .66), (.52, .074, .10))], creme, 9, (0, 1, 0), True, tampa=False)
# ---- pavilhao: hastes, barra em arco e membrana em dois arcos vermelhos
A, T = V(*p(124, 812, 334)), V(*p(232, 1037, 48)); dv = uni(T - A)
friso(m, 'vela', [A, (A + T) / 2, T], .0190, creme, True, 9); friso(m, 'vela', [p(a, 1038 + .0001 * (232 ** 2 - a * a), 27 + 21 * (a / 232) ** 2) for a in (-232, -174, -116, -58, 0, 58, 116, 174, 232)], .0185, creme, False, 9)
for c, s in ((A, 1), (T, -1)): elip(m, 'vela', tuple(c), (.044, .040, .044), rubro, True, 11); [aro(m, 'vela', tuple(c + dv * s * k), .034, .034, .0095, rubro, 11, tuple(dv), True) for k in (.030, .046)]
def vel(t):
    a, Y = abs(t.x) / K_, R.Y(t.y); e = lambda c, b, x, y: ((a - c) / x) ** 2 + ((Y - b) / y) ** 2 < 1; t.cor(NG); t.cor(UVE, Y < 62 + 40 * abs(a / 100 - 1)); t.cor(RB, e(100, 142, 100, 78) & (Y < 176)); t.cor(NG, e(104, 178, 88, 62)); t.cor(RB, (a > 188) & (abs(Y - 160 + .7 * (a - 188)) < 16)); t.cor(TINTA, a < 1.3); return t.img
chapa(m, 'vela', [[p(*q) for q in l] for l in ([(0, 1042, 30), (76, 1042, 33), (152, 1040, 40), (224, 1036, 52)], [(0, 1078, 78), (74, 1076, 80), (148, 1070, 84), (212, 1056, 96)], [(0, 1112, 125), (74, 1110, 126), (150, 1102, 130), (208, 1088, 146)], [(0, 1150, 178), (76, 1148, 178), (152, 1142, 180), (232, 1128, 198)], [(0, 1180, 232), (62, 1178, 222), (122, 1174, 206), (172, 1165, 220)], [(0, 1200, 266), (50, 1198, 252), (104, 1194, 240), (146, 1188, 252)])], .011, vel, (0, .3, 1), True, 1.6)
src = open(AQUI + '/052_bocobasto.py', encoding='utf8').read(); exec(compile(src[src.index('def pancada'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 30, .047, .030; OC, NO = rv.pousa(m, cara, 48 * K_, R.p(0, 0, 290)[1], .014); NO = uni(NO * V(.8, .5, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '22b89a', '3a1c30', '12060c', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('bocobasto', OC, NO, KO, iris=[[96, 236, 200], [34, 184, 154], [12, 104, 92]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 24, sobe=.010)
CARAS = rv.caras(dict(abre=1.4, bravo=1., pupila=.5, boca=0, sorriso=0), animado=dict(abre=1.8, bravo=.5, pupila=.6), bravo=dict(abre=1.2, bravo=1.4), assustado=dict(abre=2.1, pupila=.35), triste=dict(pupila=.6), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # bocarra pintada, sem mandibula
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
