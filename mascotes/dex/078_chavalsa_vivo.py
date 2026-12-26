"""078 Chavalsa, refeita do zero pela ficha: bailarina-pipa sorridente de dois caracois gigantes, cartola-xicara de alca de ouro, tabardo rosa cruzado, asas armadas em vara de ouro (uma verde de raios, outra rosa de caracol) e batuta; sorriso pintado, sem cavidade.
Medidas lidas na ficha com regua. Do 078 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *
from chas_vivo import *
from potro import perna, mecha
from voo import poli
R = Regua(.0013, 790, 798); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Chavalsa', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 785, 440), p(0, 785, 380), p(0, 790, 256), p(46, 795, 300), p(106, 802, 364), p(162, 814, 424), p(30, 785, 462), p(64, 796, 594), p(96, 806, 706))
m.osso('capa', 'tronco', p(42, 828, 302), True); m.osso('saia', 'quadril', p(32, 785, 432), True); m.osso('pano', 'quadril', p(0, 742, 392)); m.osso('batuta', 'mao_D', p(-180, 818, 446)); m.osso('cacho', 'cabeca', p(50, 820, 150), True)
# ---- corpo
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(PE); t.cor(PEE, t.n[..., 1] < -.45); t.cor(RO, Y < 352); t.cor(ROE, (Y < 352) & (t.n[..., 1] < -.2)); t.cor(AM, (a > 12) & (abs((Y - 392) / 30) + abs(a - 26) / 15 < 1)); t.cor(AM, (X > 792) & (abs(Y - 345) / 34 + a / 22 < 1)); t.cor(PE, Y < 284); return t.img
tronco_(m, R, [(486, 780, 780, 0), (464, 814, 748, 34), (432, 818, 744, 37), (402, 810, 750, 28), (376, 806, 756, 20.5), (350, 812, 748, 28), (324, 820, 742, 39), (303, 820, 754, 42), (288, 812, 768, 25), (272, 803, 776, 13), (240, 802, 776, 12)], (415, 372), corpo_)
for s in (-1, 1): chapa(m, 'tronco', [[(q[0] * s, q[1], q[2]) for q in l] for l in [[p(r * np.sin(g), 789 - r * np.cos(g) * .95, Y - e * np.cos(g)) for g in np.radians(np.linspace(20, 180, 7))] for Y, r, e in ((286, 21, -4), (270, 16, 0), (250, 21, -8))]], 5 * K, lambda t: (t.cor(AM), t.cor(AME, t.c > .6), t.cor(OU, (t.r > .82) | (t.c < .10)), t.img)[-1], (s, 0, 0), False, 1.3)
def tab(t):
    Y, a = R.Y(t.y), abs(t.x) / K; t.cor(RO); t.cor(ROE, t.x > 0); t.cor(PE, a < np.interp(Y, [296, 330, 374], [15, 11, 0])); t.cor(PEE, (a < np.interp(Y, [296, 330, 374], [15, 11, 0])) & (t.x > 0)); d = a / 16 + abs(Y - 436) / 50 < 1; t.cor(PE, d); t.cor(PEE, d & (t.x > 0)); t.cor(ROE, t.c > .995); return t.img
tb = lambda L: [[p(c * w, X + abs(c) ** 1.6 * w * .42, Y - abs(c) * sb) for c in (-1, -.5, 0, .5, 1)] for Y, w, X, sb in L]
chapa(m, 'tronco', tb([(302, 36, 750, 6), (324, 35, 736, 4), (350, 25, 740, 0), (382, 15, 748, 0)]), 6 * K, tab, (0, 0, 1), False, 1.6); chapa(m, 'pano', tb([(380, 15, 747, 0), (412, 27, 738, 0), (446, 35, 730, 0), (496, 24, 718, 0), (574, .5, 704, 0)]), 6 * K, tab, (0, 0, 1), False, 1.6)
for s, A_, B_ in ((-1, PE, VD), (1, RO, ROE)):                                # ombreira de concha de um lado, pontas rosa do outro
    G = [[p(s * a, X, Y) for a, X, Y in l] for l in ([(38, 758, 294), (38, 776, 272), (38, 800, 266), (38, 822, 284)], [(62, 758, 286), (66, 776, 262), (66, 800, 258), (62, 824, 276)], [(98, 764, 300), (104, 780, 266), (104, 800, 260), (98, 822, 290)])]
    chapa(m, 'braco_' + 'DE'[s > 0], G, 6 * K, lambda t, A_=A_, B_=B_: (t.cor(A_), t.cor(B_, abs(t.c - .5) < .10 + .34 * t.r), t.cor(OU, (t.beira < 4.5 * K) | (t.r > .90)), t.cor(OUE, t.c > .995), t.img)[-1], (s * .3, 1, .3), False, 1.6); bola(m, 'tronco', p(s * 41, 756, 294), 11 * K, ouro, n=9)
# ---- bracos, maos
def braco_(t): Y = R.Y(t.y); arlequim(t, R, 296, 46); b = (Y > 372) & (Y < 416); t.cor(VD, b); t.cor(VDE, b & (t.n[..., 1] < -.2)); t.cor(PE, Y > 424); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((30, 794, 290, 9, 12), (46, 795, 300, 14, 16), (74, 798, 330, 12.5, 14), (104, 802, 362, 9.5, 11), (126, 806, 385, 12, 14), (150, 811, 411, 8.5, 9.5), (166, 815, 429, 7, 8))], (364, 424), braco_, 2., 12)
E_, W_ = V(*p(106, 802, 364)), V(*p(162, 814, 424)); eb = uni(W_ - E_); braceleta(m, 'antebraco', tuple(E_ - eb * 4 * K), tuple(E_ + eb * 9 * K), 16 * K, 13 * K, 5 * K, ouro, True, 10); braceleta(m, 'antebraco', tuple(W_ - eb * 10 * K), tuple(W_ + eb * 2 * K), 11 * K, 14 * K, 5 * K, ouro, True, 10)
mao(m, 'mao_E', p(166, 815, 429), (.72, -.68, .10), K, 1, True); punho(m, 'mao_D', p(-180, 818, 446), K, -1)
# ---- pernas e sapato
def perna_(t): Y = R.Y(t.y); arlequim(t, R, 455, 130, .36); t.cor(PE, Y > 690); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((26, 784, 444, 15, 20), (34, 784, 476, 21, 25), (48, 788, 536, 18, 21), (62, 795, 590, 13, 15), (72, 802, 630, 15, 17), (86, 805, 676, 9.5, 11), (96, 806, 708, 8.5, 10), (99, 804, 730, 11, 15))], (594, 706), perna_, 2., 12)
braceleta(m, 'canela', p(93, 806, 700), p(97, 806, 716), 12 * K, 17 * K, 5 * K, ouro, True, 10); lamina(m, 'canela', [(*p(98, 790, 708), 10 * K), (*p(99, 783, 722), 6 * K), (*p(100, 778, 737), .001)], 5 * K, ouro, (0, .3, 1), .004)
bota(m, p, K, 100, [(826, 750, 10, 14), (812, 744, 15, 25), (788, 758, 18, 23), (762, 774, 21, 16), (742, 784, 18, 10), (728, 789, 7, 6)], (820, 756, 798, 11), 3.)
# ---- saiote de petalas
def pt(A_, B_): return lambda t: (t.cor(A_), t.cor(B_, (t.c > .52) | (t.c > .995)), t.img)[-1]
for s, C in ((-1, (verde, verde, verde)), (1, (rosa, verde, rosa))):
    for (L, olha), (A_, B_) in zip((([(24, 752, 424, 14), (58, 748, 466, 22), (84, 742, 516, 0)], (.6, 0, 1)), ([(36, 784, 422, 16), (76, 786, 456, 26), (104, 786, 518, 0)], (1, 0, .1)), ([(26, 812, 422, 16), (60, 824, 456, 25), (84, 834, 514, 0)], (.6, 0, -1))), ((VD, VDE) if s < 0 else (RO, ROE), (VD, VDE), (VD, VDE) if s < 0 else (RO, ROE))):
        lamina(m, 'saia_' + 'DE'[s > 0], [(*p(s * a, X, Y), max(w, .5) * K) for a, X, Y, w in L], 5 * K, pt(A_, B_), (olha[0] * s, 0, olha[2]), 7 * K, False, 1.2)
bola(m, 'quadril', p(40, 768, 428), 10 * K, ouro, True, 8); lamina(m, 'quadril', [(*p(0, 826, 408), 1.5 * K), (*p(0, 832, 440), 28 * K), (*p(0, 828, 474), 1.5 * K)], 7 * K, lambda t: (t.cor(PE), t.cor(OU, (abs(t.c - .5) * 2 * 28 > 17) | (t.c > .995)), t.img)[-1], (0, 0, -1), .006, False, 1.6)
# ---- asas armadas em vara de ouro
for s, o in ((-1, 'capa_D'), (1, 'capa_E')):
    A_, B_ = (VD, VDE) if s < 0 else (RO, ROE); G = lambda L: [[p(s * a, X, Y) for a, X, Y in l] for l in L]
    def pano_(t, s=s, A_=A_, B_=B_):
        a, Y = abs(t.x) / K, R.Y(t.y); t.cor(A_); t.cor(B_, (a < 96 + (Y - 300) * .18) | (abs(a - 176 - (Y - 280) * .06) < 9))
        if s < 0: t.cor(PE, poli(a, Y, [(196, 270), (150, 330), (112, 470), (150, 505), (166, 400), (186, 330)])); t.cor(PE, poli(a, Y, [(206, 330), (188, 420), (180, 490), (222, 580), (206, 450)]))
        else: x, y = a - 146, Y - 402; d = np.max([x * np.cos(q) + y * np.sin(q) for q in np.arange(6) * np.pi / 3], 0) / 42; g = np.arctan2(y, x) / (2 * np.pi); t.cor(AM, (d < 1) & ((d / .56 - g) % 1 < .42))
        return t.img
    chapa(m, o, G([[(38, 826, 300), (90, 846, 318), (145, 872, 292), (198, 904, 266)], [(54, 836, 362), (108, 866, 372), (158, 890, 360), (207, 916, 338)], [(74, 844, 418), (128, 876, 424), (178, 902, 426), (222, 930, 424)], [(110, 856, 462), (152, 888, 476), (190, 918, 494), (224, 944, 512)], [(230, 984, 600), (231, 984, 601), (232, 985, 602), (233, 985, 604)]]), 6 * K, pano_, (s * .3, 0, 1), False, 1.5)
    lamina(m, o, [(*p(s * 199, 906, 266), 5 * K), (*p(s * 220, 930, 316), 15 * K), (*p(s * 249, 974, 378), .001)], 5 * K, pt(A_, B_), (s * .5, 0, 1), 5 * K, False)
    friso(m, o, [p(s * a, X, Y) for a, X, Y in ((40, 822, 298), (90, 850, 316))], 5 * K, ouro, False, 8); friso(m, o, [p(s * a, X, Y) for a, X, Y in ((90, 850, 316), (145, 876, 288), (200, 910, 261))], 5.5 * K, ouro, False, 8); friso(m, o, [p(s * a, X, Y) for a, X, Y in ((200, 910, 261), (226, 942, 320), (250, 978, 378))], 4 * K, ouro, False, 7)
    [bola(m, o, p(s * a, X, Y), r * K, ouro, n=9) for a, X, Y, r in ((90, 850, 317, 10), (145, 876, 288, 8.5), (201, 910, 260, 14), (251, 979, 380, 7))]
# ---- cabeca
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RO); t.cor(ROE, t.n[..., 1] < -.35); f = (X < 800) & poli(a, Y, [(-1, 172), (0, 172), (22, 140), (48, 150), (52, 186), (43, 210), (25, 230), (-1, 245)]); t.cor(PE, f); t.cor(PEE, f & (t.n[..., 1] < -.6)); olho_solto(t, OV, KO, '1b9a98', '2a0f16')
    t.cor(AM, f & (abs(Y - 153 - .0 + .55 * (a - 24)) < 1.6) & (a > 14) & (a < 38)); b = (X < 775) & poli(a, Y, [(-1, 208), (6, 207.5), (13, 203), (11, 213), (5, 221), (-1, 222)]); t.cor(BO, b); t.cor(LG, b & (Y > 215)); return t.img
OV, KO = [], .150
cranio(m, R, [(120, 795, 795, 0), (126, 835, 768, 34), (142, 850, 748, 48), (162, 852, 738, 53), (182, 846, 735, 51), (199, 832, 735, 43), (213, 812, 738, 32), (225, 790, 744, 18), (234, 772, 752, 7), (237, 762, 762, 0)], cara)
elip(m, 'cabeca', p(0, 736, 194), (2.6 * K, 4 * K, 3.4 * K), creme, False, 7)
for q in ([(44 * K, 772, 142, 13), (58 * K, 766, 176, 14), (52 * K, 758, 214, 0)], [(46 * K, 800, 150, 16), (64 * K, 798, 190, 15), (52 * K, 806, 226, 0)], [(24 * K, 750, 134, 11), (44 * K, 744, 150, 10), (56 * K, 744, 172, 0)]): mecha(m, 'cabeca', R, q, rosa, .55)
caracol(m, 'cacho_D', p(-106, 850, 152), 60 * K, (-.55, .05, .84), 30 * K, -1, .2); caracol(m, 'cacho_E', p(97, 850, 154), 50 * K, (.55, .05, .84), 26 * K, 1, .2)
for s, o in ((-1, 'cacho_D'), (1, 'cacho_E')): m.tubo(o, [(*p(s * a, X, Y), r * K, r * K * .9) for a, X, Y, r in ((36, 826, 136, 26), (62, 836, 142, 26), (86, 846, 150, 20))], rosa, 8, (0, 1, 0), livre=True); mecha(m, o, R, [(s * 66 * K, 836, 186, 13), (s * 72 * K, 834, 208, 11), (s * 60 * K, 830, 226, 0)], rosa, .7, False)
cartola(m, p, K, (0, 800, 134), (-.02, 1, -.05), [(0, 34), (24, 36), (52, 44), (68, 50)], (74, 64, 34, 10), (62, 836, 56, 27), ((-62, 32, 26),), False)
# ---- rabiola e batuta
guizo_(m, p, K, [(0, 822, 446, 8), (24, 838, 500, 8), (64, 862, 552, 7.5), (120, 886, 576, 7), (184, 912, 580, 7), (240, 936, 592, 6.5), (286, 956, 640, 6.5)], [(184, 912, 588, PE, PEE, None), (240, 936, 600, RO, ROE, None)], 31)
H = V(*p(-180, 818, 446)); q_ = lambda z, y=0.: tuple(H + V(0, y, z) * K); m.tubo('batuta', [(*q_(z), r * K, r * K) for z, r in ((-36, 6), (30, 6.5), (100, 5.5), (222, 5))], ouro, 8, (0, 1, 0), livre=True); disco(m, 'batuta', q_(52), 28 * K, 6 * K); [bola(m, 'batuta', q_(z), r * K, ouro, n=9) for z, r in ((-40, 11), (140, 8.5), (228, 14))]
src = open(AQUI + '/078_chavalsa.py', encoding='utf8').read(); exec(compile(src[src.index('FIO = (0, 0, 1)'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 25 * K, R.p(0, 0, 181)[1], .012); OV[1] = uni(OV[1] * V(.85, .3, 1))
MED = rv.medidas('chavalsa', OV[0], OV[1], KO, iris=[[120, 226, 214], [27, 154, 152], [10, 84, 96]], longe=4.4); MED['olho'] = plano(OV, 14)
CARAS = rv.caras(dict(abre=1.15, bravo=.25, pupila=.8, boca=0, sorriso=0), animado=dict(abre=1.3, pupila=.9), bravo=dict(bravo=1.1), assustado=dict(abre=1.45, pupila=.5), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # sorriso pintado, sem mandibula
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
