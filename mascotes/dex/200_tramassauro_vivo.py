"""200 Tramassauro, jovem: dragao esguio e atletico de elmo creme e roxo, asas curtas de morcego, faixa creme cruzada no peito, risca de ouro no antebraco, nos de ouro, garras creme e cauda longa com fitas; boca so em traco, sem cavidade.
Medidas lidas na ficha com regua (perfil para a esquerda, frente com centro em X=370)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from general_vivo import *
from dragao_pipa import *
from corpos import *
from voo import *
from canino_vivo import *
from feras import no
from guerreiro_vivo import dedos
R = Regua(.0021, 850, 770); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Tramassauro', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 838, 440), p(0, 838, 372), p(0, 858, 206), p(92, 880, 272), p(142, 882, 365), p(186, 836, 492), p(76, 830, 452), p(109, 850, 606), p(127, 858, 712))
m.osso('capa', 'tronco', p(28, 902, 250), True); m.osso('cauda1', 'quadril', p(0, 895, 500)); m.osso('cauda2', 'cauda1', p(0, 1035, 528)); m.osso('fita1', 'cauda2', p(6, 1150, 600)); m.osso('fita2', 'cauda2', p(-6, 1150, 600))
# ---- corpo atletico: ombro largo, cintura fina
TR = [(557, 840, 840, 0), (546, 868, 802, 19), (512, 892, 778, 38), (465, 902, 764, 55), (420, 905, 764, 57), (382, 906, 770, 53), (345, 914, 758, 68), (305, 916, 760, 80), (272, 910, 782, 74), (250, 900, 812, 52), (232, 895, 828, 35), (205, 889, 829, 32), (182, 886, 832, 28)]; fr = rente_(TR, -1)
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 842; t.cor(RX); t.cor(RXE, (Y < 224) & (Y > 202) | (X > 890) & (Y > 330)); t.cor(CO, (X < 880) & (Y > 240) & (Y < 440) & (a > np.interp(Y, [240, 262, 300, 330], [36, 48, 66, 52]))); t.cor(COE, (X < 880) & (Y > 338) & (Y < 440) & (X > 846))
    c = f & (a < np.interp(Y, [326, 352, 372, 420, 480, 556], [78, 66, 46, 34, 27, 17])) & (Y > 326); t.cor(CR, c); t.cor(CRE, c & (Y > 352) & (Y < 376) & (Y > 376 - .5 * a)); t.cor(CRE, c & (Y > 520)); t.cor(TINTA, f & (Y > 246) & (Y < 262) & (abs(Y - 258 + .22 * a) < 1.1) & (a > 5) & (a < 40)); return t.img
tronco_(m, R, TR, (420, 372), corpo_, 1.8)
fa = [[(-72, 250), (-44, 262), (-8, 284), (36, 302), (74, 300)], [(-82, 270), (-46, 286), (-8, 308), (36, 322), (78, 314)], [(-84, 292), (-46, 312), (-8, 332), (36, 340), (78, 330)]]
fa = np.array(fa, float); fa = np.stack([np.interp(np.linspace(0, 1, 17), np.linspace(0, 1, 5), l[:, k]) for l in fa for k in (0, 1)]).reshape(3, 2, 17).transpose(0, 2, 1); fa = np.array([fa[0], fa[:2].mean(0), fa[1], fa[1:].mean(0), fa[2]])
chapa(m, 'tronco', [[p(a * 1.04, fr(a, Y, 5), Y) for a, Y in l] for l in fa], 3 * K, lambda t: (t.cor(CR), t.cor(CRE, t.r > .72), t.img)[-1], (0, 0, 1), False, 2.)
# ---- cabeca de elmo e orelhas em lamina
def mapa(t, orelha=False):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (Y > 176) & (X > 880) | (t.n[..., 1] < -.75)); c = (Y > np.interp(X, [760, 800, 850, 905], [170, 172, 174, 170])) & (X < 900 - .9 * (Y - 170)); t.cor(CO, c); t.cor(COE, c & (X > 878 - .9 * (Y - 170)))
    w = [(990, 50), (956, 70), (938, 104), (904, 136), (858, 160), (796, 172), (860, 178), (912, 180), (990, 170)]; t.cor(CR, poli(X, Y, w)); t.cor(CRE, poli(X, Y, [(796, 172), (870, 164), (930, 146), (990, 130), (990, 170), (912, 180), (860, 178)]))
    if not orelha:
        t.cor(CR, (a < np.interp(Y, [98, 112, 136, 152, 172], [28, 28, 25, 17, 0])) & (Y < 172) & (X < 925)); t.cor(TINTA, (a < .9) & (X < 850) & (Y < 172) & (Y > 112))
        s = np.interp(a, [0, 8, 18, 24], [190, 190, 188.5, 186]); q = (X < 812) & (a < 24); t.cor(CR, q & (Y > s)); t.cor(CRE, q & (Y > 203)); t.cor(TINTA, q & (abs(Y - s) < 1.2)); t.cor(TINTA, (X < 790) & (((a - 6) / 2.6) ** 2 + ((Y - 178) / 1.6) ** 2 < 1))
    return t.img
cara = lambda t: mapa(t)
cranio(m, R, [(93, 885, 872, 0), (98, 900, 848, 18), (110, 910, 824, 33), (126, 914, 805, 43), (144, 912, 790, 48), (162, 906, 776, 47), (177, 898, 766, 41), (190, 886, 767, 33), (201, 868, 776, 22), (208, 846, 790, 10), (210, 822, 822, 0)], cara, 3.6)
m.tubo('cabeca', [(*p(a, X, Y), u * K, v * K) for a, X, Y, u, v in suave(np.array([(34, 888, 190, 9, 16), (42, 896, 172, 21, 32), (47, 904, 148, 27, 42), (51, 914, 122, 26, 35), (56, 932, 98, 15, 19), (60, 948, 78, 6, 7), (62, 955, 66, 0, 0)], float), 2).clip(0)], lambda t: mapa(t, True), 12, (0, 0, 1), True, 2.8, tampa=False)
crista_(m, p, K, [(806, 132, 13, 6), (832, 112, 21, 9), (860, 100, 20, 8), (882, 93, 11, 6), (902, 80, 0, 0)])
no(m, 'cabeca', p(66, 884, 146), 8.5 * K, ouro, (.6, .3, .7), True, 9); friso(m, 'cabeca', [p(68, 890, 141), p(75, 906, 130), p(75, 920, 116), p(68, 934, 100)], 2.4 * K, ouro, True, 6, ponta=True); friso(m, 'cabeca', [p(66, 886, 150), p(71, 896, 160), p(68, 906, 168)], 2.4 * K, ouro, True, 6, ponta=True)
# ---- bracos, risca de ouro e garras
def bra(t): Y = R.Y(t.y); t.cor(CO); t.cor(COE, volta(t, 235) > .5); e = Y > 372 - 26 * volta(t, 120); t.cor(RX, e); t.cor(RXE, e & (volta(t, 250) > .4)); return t.img
BR = [(70, 882, 258, 24, 28), (98, 880, 278, 38, 42), (118, 882, 312, 35, 39), (136, 884, 345, 27, 31), (146, 882, 372, 26, 29), (160, 872, 408, 30, 33), (173, 856, 446, 26, 29), (183, 840, 480, 18, 20), (187, 834, 498, 16, 18)]
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in BR], (366, 490), bra, 1.6, 12)
friso(m, 'antebraco', [p(a + u * .72, X + v * .72, Y) for a, X, Y, u, v in ((144, 883, 356, 28, 31), (148, 880, 378, 27, 30), (160, 872, 408, 31, 34), (173, 856, 446, 27, 30), (184, 840, 482, 19, 21))], 5.5 * K, ouro, True, 6, ponta=True)
dedos(m, p(189, 830, 500), K, 1.25, 1, creme, creme, creme, True, 3)
# ---- asas curtas de morcego
T_ = [(26, 896, 238), (62, 936, 212), (104, 984, 194), (146, 1034, 188), (180, 1078, 201)]; B_ = [(12, 912, 384), (44, 936, 344), (92, 972, 312), (128, 1000, 304), (154, 1014, 304)]; M_ = [(17, 904, 310), (56, 934, 276), (100, 975, 252), (134, 1008, 246), (142, 1016, 250)]
Q2 = lambda a, b, c, r: np.array(a) * (1 - r) * (1 - 2 * r) + np.array(b) * 4 * r * (1 - r) + np.array(c) * r * (2 * r - 1)
chapa(m, 'capa', [[p(*(Q2(a, b, c, r) + np.array((0, 10 * (i % 2) * r, 0)))) for i, (a, b, c) in enumerate(zip(T_, M_, B_))] for r in (0, .2, .45, .72, 1)], 6 * K, lambda t: (t.cor(RX), t.cor(RXE, ((t.c * 4 + .1) % 2 > 1) & (t.r > .2)), t.cor(CR, (t.r < .12 + .10 * t.c) | (t.c > .86) & (t.r < .80)), t.img)[-1], (.5, 0, -1), True, 1.4)
# ---- pernas e pes
def per(t):
    Y = R.Y(t.y); w = volta(t, 58); t.cor(RX); t.cor(RXE, volta(t, 235) > .55); c = (Y < 510 + 126 * np.clip(w, 0, 1)) & (w > .02); t.cor(CO, c); t.cor(COE, c & (Y > 482 + 126 * np.clip(w, 0, 1))); t.cor(COE, (Y > 604) & (Y < 690) & (volta(t, 165) > .55 + .45 * abs(Y - 640) / 46)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((36, 838, 398, 10, 34), (58, 832, 424, 34, 58), (77, 824, 462, 50, 74), (90, 819, 515, 53, 81), (99, 824, 562, 42, 62), (110, 850, 610, 29, 45), (117, 872, 642, 24, 32), (123, 864, 680, 21, 26), (128, 858, 712, 25, 29), (130, 854, 730, 28, 32))], (604, 706), per, 1.6, 14)
pe_armado(m, p, K, 146, 884, 704, 712, 770, 62, roxo, creme)
# ---- cinto de cordao e nos
no(m, 'tronco', p(57, 818, 378), 10 * K, ouro, (.5, .3, .7), True, 9); friso(m, 'quadril', [p(a, fr(a, Y, 5), Y) for a, Y in ((53, 386), (49, 410), (43, 440), (36, 468))], 3.2 * K, ouro, True, 6, ponta=True); friso(m, 'quadril', [p(58, 826, 380), p(60, 850, 388), p(48, 890, 396), p(24, 910, 401), p(0, 914, 402)], 3.6 * K, ouro, True, 6); no(m, 'quadril', p(0, 914, 402), 13 * K, ouro, (1, 0, 0), False, 10)
# ---- cauda longa e fitas
Pc = suave(np.array([(*p(0, X, Y), u * K, v * K) for X, Y, u, v in ((868, 496, 44, 50), (912, 508, 42, 46), (970, 526, 36, 42), (1035, 528, 30, 36), (1090, 538, 22, 27), (1128, 562, 14, 17), (1149, 592, 10, 11))]), 2); Tc = uni(np.gradient(Pc[:, :3], axis=0)); cau = cauda_cor(R, Pc, .0)
for i, (a, b) in enumerate(((0, 6), (6, 12))): m.tubo(f'cauda{i + 1}', [tuple(q) for q in Pc[a:b + 1]], cau, 12, (0, 1, 0), livre=True, tampa=False, tang=list(Tc[a:b + 1]), dens=1.4)
up = [Pc[i, :3] + uni(np.cross(Tc[i], V(1, 0, 0))) * (1 if np.cross(Tc[i], V(1, 0, 0))[1] > 0 else -1) * Pc[i, 4] * .96 for i in range(13)]; friso(m, 'cauda1', up[2:7], 4 * K, ouro, False, 6); friso(m, 'cauda2', up[6:13], 4 * K, ouro, False, 6)
no(m, 'cauda2', p(0, 1150, 598), 15 * K, ouro, (.1, .9, -.4), False, 10)
for i, s in ((1, 1), (2, -1)): fita_(m, f'fita{i}', [p(5 * s, 1150, 606), p(12 * s, 1140 + 8 * i, 626), p(18 * s, 1130 + 14 * i, 650)], 4 * K, 20 * K, 76 * K, 4 * K, (.45 * s, 0, -1), (.14 * s, -1, -.02))
anima_bipede(m, ((.42, -.90, .06), (.26, -.86, .44)), 'garra', 'frente', mexe={'capa': (3, 5, 3), 'fita1': (6, 0, 4), 'fita2': (6, 0, -4)}, extra=dict(queda=lambda f: {'fita1': (-60 * min(1, f / .5), 0, 0), 'fita2': (-60 * min(1, f / .5), 0, 0)}))
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 20, 14.5 * K, 5.6 * K; OC, NO = rv.pousa(m, cara, 26 * K, R.p(0, 0, 157)[1], .014); NO = uni(NO * V(1, .5, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'f8b020', '403070', '140e1e', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('tramassauro', OC, NO, KO, iris=[[255, 214, 84], [246, 172, 30], [204, 118, 14]], longe=4.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 10, .0045)
CARAS = rv.caras(dict(abre=1.45, bravo=.55, pupila=.4, boca=0, sorriso=0), bravo=dict(bravo=1.4), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
