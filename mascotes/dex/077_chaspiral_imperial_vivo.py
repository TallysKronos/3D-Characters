"""077 Chaspiral Imperial, refeita do zero pela ficha: espadachim adulta de cartola-coroa e mascara, caracol gigante de um lado, casaca rosa em petalas, corpete verde, asas de pipa de vara de ouro (uma verde, outra rosa) e florete-cetro; boca so em traco, sem cavidade.
Medidas lidas na ficha com regua. Do 077 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *
from chas_vivo import *
from potro import perna
from voo import poli
R = ReguaD(.00132, 900, 786); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Chaspiral Imperial', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 903, 400), p(0, 903, 345), p(0, 905, 195), p(62, 900, 226), p(108, 895, 326), p(142, 893, 406), p(36, 903, 425), p(58, 903, 562), p(72, 893, 700))
m.osso('capa', 'tronco', p(48, 872, 225), True); m.osso('saia', 'quadril', p(36, 900, 350), True); m.osso('cetro', 'mao_D', p(-150, 896, 432)); m.osso('cacho', 'cabeca', p(45, 890, 125), True)
# ---- corpo
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; fr = X > 905; t.cor(RO); t.cor(ROE, (t.n[..., 1] < -.35) & (Y < 285)); t.cor(PE, fr & (a < np.interp(Y, [205, 218, 244], [12, 11, 0])) & (Y < 244)); t.cor(VD, Y > 285 - .25 * a); t.cor(VDE, (Y > 285 - .25 * a) & ((a > 24) | (Y > 334))); t.cor(PE, fr & (Y > 292) & (a < np.interp(Y, [292, 318, 345], [3, 9, 4]))); t.cor(AM, Y > 350); return t.img
tronco_(m, R, [(446, 905, 905, 0), (425, 870, 940, 44), (385, 866, 946, 47), (350, 878, 938, 36), (320, 886, 932, 27), (295, 880, 942, 35), (266, 870, 954, 51), (238, 868, 950, 57), (214, 874, 934, 50), (203, 888, 922, 24), (190, 893, 918, 13), (176, 895, 917, 12)], (372, 332), corpo_)
chapa(m, 'tronco', [[p(*q) for q in l] for l in ([(16, 940, 208), (34, 928, 206), (56, 906, 214)], [(22, 960, 238), (42, 954, 236), (62, 926, 240)], [(3, 966, 280), (22, 962, 270), (44, 946, 262)])], 6 * K, lambda t: (t.cor(RO), t.cor(ROE, (t.c > .62) | (t.c > .995)), t.img)[-1], (.3, 0, 1), True, 1.3)
for s in (-1, 1): chapa(m, 'tronco', [[(q[0] * s, q[1], q[2]) for q in l] for l in [[p(r * np.sin(g), 904 + r * np.cos(g) * .95, Y - e * np.cos(g)) for g in np.radians(np.linspace(20, 180, 7))] for Y, r, e in ((208, 21, 0), (196, 17, 0), (176, 24, -10))]], 5 * K, lambda t: (t.cor(AM), t.cor(AME, t.c > .6), t.cor(OU, (t.r > .80) | (t.c < .10)), t.img)[-1], (s, 0, 0), False, 1.3)
for s in (-1, 1): friso(m, 'tronco', [p(s * a, X, Y) for a, X, Y in ((5, 968, 290), (16, 966, 279), (29, 958, 290), (16, 966, 301))], 4 * K, ouro, False, 7, True)
bola(m, 'tronco', p(0, 970, 290), 8 * K, ouro, n=9)
# ---- casaca em petalas, forro verde, varas de ouro no quadril
def pt(A_, B_): return lambda t: (t.cor(A_), t.cor(B_, (t.c > .52) | (t.c > .995)), t.img)[-1]
def petala(o, L, c, olha, par=True): lamina(m, o, [(*p(a, X, Y), max(w, .5) * K) for a, X, Y, w in L], 5 * K, c, olha, 9 * K, par, 1.2)
petala('saia', [(60, 888, 366, 20), (112, 876, 460, 30), (104, 866, 572, 0)], pt(VD, VDE), (.8, 0, .4)); petala('saia', [(16, 866, 352, 18), (44, 826, 460, 36), (62, 760, 592, 0)], pt(RO, ROE), (.3, 0, -1))
petala('saia', [(38, 880, 346, 20), (92, 858, 450, 36), (138, 812, 588, 0)], pt(RO, ROE), (.8, 0, -.5)); petala('saia', [(42, 908, 342, 20), (108, 914, 448, 38), (180, 906, 590, 0)], pt(RO, ROE), (.8, 0, .6)); petala('saia', [(28, 936, 344, 18), (76, 950, 440, 32), (98, 952, 556, 0)], pt(RO, ROE), (.4, 0, 1)); petala('saia', [(12, 946, 344, 12), (26, 966, 402, 18), (40, 984, 478, 0)], pt(AM, AME), (.2, 0, 1))
petala('quadril', [(0, 948, 336, 10), (0, 964, 386, 20), (0, 970, 474, 0)], lambda t: (t.cor(RO), t.cor(PE, (abs(t.c - .5) < .24) & (t.r > .12) & (t.r < .80)), t.cor(PEE, (abs(t.c - .5) < .24) & (t.r > .12) & (t.r < .80) & (t.c > .5)), t.img)[-1], (0, 0, 1), False)
friso(m, 'quadril', [p(*q) for q in ((13, 962, 352), (30, 958, 330), (54, 934, 322), (64, 902, 326), (46, 868, 334), (0, 860, 340))], 6 * K, ouro, True, 8); bola(m, 'quadril', p(13, 963, 354), 10 * K, ouro, True, 8)
friso(m, 'saia', [p(58, 948, 392), p(80, 956, 450), p(92, 956, 508)], 4.4 * K, ouro, True, 7); [bola(m, 'saia', p(*q), 8.5 * K, ouro, True, 8) for q in ((58, 948, 392), (92, 956, 510))]
# ---- bracos: losangos, manopla verde de boca em bico e punho de ouro
def braco_(t): X, Y = R.X(t.z), R.Y(t.y); arlequim(t, R, 236, 52); b = Y > 330; t.cor(VD, b); t.cor(VDE, b & (t.n[..., 0] < -.25)); t.cor(PE, b & (t.n[..., 0] > .35) & (abs(Y - 368) < 26 * (1.35 - abs(t.n[..., 2])))); t.cor(PE, Y > 408); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(40 * K, 900, 212, 12, 14), (62 * K, 900, 226, 18, 20), (84 * K, 898, 268, 15.5, 17), (108 * K, 895, 324, 11.5, 13), (122 * K, 894, 356, 14, 16), (136 * K, 893, 392, 10, 11), (143 * K, 893, 412, 8, 9)] if False else [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((40, 900, 212, 12, 14), (62, 900, 226, 18, 20), (84, 898, 268, 15.5, 17), (108, 895, 324, 11.5, 13), (122, 894, 356, 14, 16), (136, 893, 392, 10, 11), (144, 893, 414, 8, 9))], (326, 406), braco_, 2., 12)
eb = uni(V(*p(142, 893, 406)) - V(*p(108, 895, 326))); E_, W_ = V(*p(108, 895, 326)), V(*p(142, 893, 406))
braceleta(m, 'antebraco', tuple(E_ - eb * 12 * K), tuple(E_ + eb * 4 * K), 19 * K, 15 * K, 5 * K, ouro, True, 10); braceleta(m, 'antebraco', tuple(W_ - eb * 8 * K), tuple(W_ + eb * 5 * K), 13 * K, 16 * K, 5 * K, ouro, True, 10)
lamina(m, 'antebraco', [(*p(118, 893, 318), 11 * K), (*p(124, 892, 304), 7 * K), (*p(128, 890, 288), .001)], 5 * K, ouro, (1, .3, 0), .004)
mao(m, 'mao_E', p(143, 893, 410), (.22, -1, .10), K, 1, True); punho(m, 'mao_D', p(-150, 896, 432), K, -1)
# ---- pernas: meia de losangos, joelheira creme de fio de ouro, bota verde e salto
def perna_(t): X, Y = R.X(t.z), R.Y(t.y); arlequim(t, R, 418, 96, .44); b = Y > 582 + 14 * t.n[..., 2]; t.cor(VD, b); t.cor(VDE, b & (t.n[..., 0] < -.3)); t.cor(PE, b & (t.n[..., 2] > .35) & (abs(t.n[..., 0]) < .42) & (Y > 604)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((34, 903, 398, 22, 26), (42, 904, 436, 29, 34), (50, 905, 496, 24, 28), (57, 904, 552, 17, 20), (60, 902, 584, 19, 21), (66, 893, 628, 22, 25), (70, 890, 672, 14, 16), (72, 892, 706, 12, 14), (72, 893, 728, 14, 18))], (562, 700), perna_, 2., 12)
lamina(m, 'canela', [(*p(58, 924, 520), .001), (*p(59, 930, 546), 17 * K), (*p(60, 929, 572), 18 * K), (*p(62, 922, 604), .001)], 6 * K, lambda t: (t.cor(PE), t.cor(PEE, t.c > .5), t.cor(OU, (t.beira < 5 * K) | (t.c > .995)), t.img)[-1], (.1, 0, 1), 8 * K, True, 1.5)
braceleta(m, 'canela', p(71, 891, 684), p(72, 892, 704), 15 * K, 21 * K, 5 * K, ouro, True, 10); lamina(m, 'canela', [(*p(72, 912, 696), 12 * K), (*p(73, 920, 712), 7 * K), (*p(74, 926, 728), .001)], 5 * K, ouro, (0, .3, 1), .004)
bota(m, p, K, 73, [(872, 738, 11, 16), (888, 730, 16, 26), (914, 744, 19, 24), (944, 760, 21, 18), (972, 770, 17, 12), (990, 776, 6, 6)], (884, 746, 786, 13), 1.2)
# ---- asas de pipa: manto sobre o ombro, lamina comprida e varas de ouro
for s, o in ((-1, 'capa_D'), (1, 'capa_E')):
    A_, B_ = (VD, VDE) if s < 0 else (RO, ROE); G = lambda L: [[p(s * a, X, Y) for a, X, Y in l] for l in L]; ct = V(*p(178, 0, 372))[:2]
    def lam(t, s=s, A_=A_, B_=B_):
        a, Y = abs(t.x) / K, R.Y(t.y); t.cor(A_); t.cor(B_, a < 60 + (Y - 235) * .62)
        if s < 0: t.cor(PE, poli(a, Y, [(70, 262), (132, 288), (176, 346), (150, 350), (206, 432), (182, 420), (100, 300)])); t.cor(PE, poli(a, Y, [(180, 408), (226, 430), (262, 500), (232, 484), (214, 470)]))
        else: x, y = a - 172, Y - 366; d = np.max([x * np.cos(q) + y * np.sin(q) for q in np.arange(6) * np.pi / 3], 0) / 46; g = np.arctan2(y, x) / (2 * np.pi); t.cor(AM, (d < 1) & ((d / .56 - g) % 1 < .42)); t.cor(AM, (Y > 470) & (a < 226 + (Y - 470) * .60))
        return t.img
    chapa(m, o, G([[(48, 872, 236), (72, 868, 250), (106, 860, 268), (142, 846, 287)], [(74, 860, 306), (122, 842, 318), (176, 815, 338), (212, 786, 356)], [(108, 844, 370), (152, 822, 382), (202, 786, 400), (245, 748, 416)], [(150, 822, 430), (186, 794, 444), (232, 752, 470), (274, 716, 494)], [(304, 684, 578), (305, 683, 580), (306, 682, 582), (307, 682, 584)]]), 6 * K, lam, (s * .3, 0, 1), False, 1.5)
    def man(t, s=s, A_=A_, B_=B_): a, Y = abs(t.x) / K, R.Y(t.y); t.cor(A_); t.cor(B_, (t.r > .72) | (t.c > .995)); t.cor(PE if s < 0 else AM, abs(Y - 268 + .52 * (a - 84)) < np.interp(a, [70, 120, 195], [2, 11, 0])); return t.img
    chapa(m, o, G([[(44, 892, 212), (84, 888, 201), (140, 872, 196), (186, 858, 197), (218, 846, 205)], [(56, 912, 230), (92, 904, 232), (134, 888, 238), (172, 870, 232), (204, 856, 222)], [(62, 918, 254), (100, 904, 272), (142, 878, 287), (168, 868, 262), (194, 858, 236)]]), 6 * K, man, (0, .5, 1), False, 1.4)
    lamina(m, o, [(*p(s * 214, 846, 204), 8 * K), (*p(s * 226, 838, 240), 15 * K), (*p(s * 236, 832, 292), .001)], 5 * K, pt(A_, B_), (s * .4, 0, 1), 5 * K, False)
    friso(m, o, [p(s * a, X, Y) for a, X, Y in ((60, 920, 256), (100, 906, 275), (142, 880, 290))], 6 * K, ouro, False, 8); friso(m, o, [p(s * a, X, Y) for a, X, Y in ((142, 880, 290), (182, 862, 247), (220, 846, 203))], 6 * K, ouro, False, 8); friso(m, o, [p(s * a, X, Y) for a, X, Y in ((142, 876, 290), (184, 820, 332), (230, 774, 376))], 4 * K, ouro, False, 7)
    [bola(m, o, p(s * a, X, Y), r * K, ouro, n=9) for a, X, Y, r in ((60, 921, 256, 11), (142, 881, 290, 12), (221, 846, 203, 12), (231, 772, 377, 10))]
petala('braco_E', [(54, 906, 208, 22), (92, 898, 202, 20), (132, 884, 182, 0)], pt(RO, ROE), (0, 1, .3), False); petala('braco_E', [(60, 912, 222, 20), (94, 912, 232, 17), (124, 908, 252, 0)], pt(RO, ROE), (.3, .6, 1), False)
# ---- cabeca
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RO); t.cor(ROE, (t.n[..., 1] < -.35)); f = (X > 902) & poli(a, Y, [(-1, 90), (27, 90), (31, 140), (29, 156), (17, 172), (-1, 190)]); t.cor(PE, f); t.cor(PEE, f & (t.n[..., 1] < -.55)); t.cor(AM, (X > 898) & (Y > 100) & (Y < np.interp(a, [0, 8, 20, 34], [137, 142, 145, 138]))); t.cor(BO, (X > 930) & (a < 8.5) & (abs(Y - 164 + .05 * a) < 1.3)); return t.img
cranio(m, R, [(92, 900, 900, 0), (97, 872, 926, 24), (110, 864, 938, 33), (128, 864, 943, 34), (143, 870, 945, 32), (155, 880, 946, 26.5), (166, 895, 944, 19), (176, 912, 939, 10), (181, 928, 928, 0)], cara)
elip(m, 'cabeca', p(0, 946, 150), (3.4 * K, 6 * K, 4.4 * K), creme, False, 7)
caracol(m, 'cacho_D', p(-102, 862, 130), 52 * K, (-.55, .05, .84), 25 * K, -1, .2); caracol(m, 'cacho_E', p(90, 868, 138), 40 * K, (.55, .05, .84), 20 * K, 1, .2)
for s, o in ((-1, 'cacho_D'), (1, 'cacho_E')): caracol(m, o, p(s * 57, 908, 164), 15 * K, (s * .45, 0, .9), 8 * K, s); caracol(m, o, p(s * 40, 922, 158), 10 * K, (s * .45, 0, .9), 7 * K, -s); m.tubo(o, [(*p(s * a, X, Y), r * K, r * K * .9) for a, X, Y, r in ((24, 886, 108, 20), (46, 878, 116, 21), (70, 868, 124, 16))], rosa, 8, (0, 1, 0), livre=True)
cartola(m, p, K, (0, 900, 112), (0, 1, -.10), [(0, 37), (22, 38), (44, 46), (58, 56)], (80, 78, 20, 15), (74, 884, 72, 23), ((0, 40, 30), (-72, 32, 28), (72, 24, 28), (144, 20, 26), (-144, 20, 26)), True)
# ---- rabiola e florete-cetro
guizo_(m, p, K, [(0, 860, 420, 8), (34, 846, 500, 8), (84, 830, 572, 7.5), (132, 816, 606, 7), (174, 808, 618, 7), (214, 800, 640, 6.5)], [(130, 816, 612, PE, PEE, OU), (170, 808, 622, AG, VD, OU)], 25)
H = V(*p(-150, 896, 432)); q_ = lambda z, y=0.: tuple(H + V(0, y, z) * K)
m.tubo('cetro', [(*q_(z), r * K, r * K) for z, r in ((-34, 5.5), (-30, 7), (34, 7), (36, 5))], verde, 8, (0, 1, 0), livre=True); m.tubo('cetro', [(*q_(z), r * K, r * K) for z, r in ((92, 9), (150, 8), (250, 5.5), (372, 0))], creme, 8, (0, 1, 0), livre=True, tampa=False)
disco(m, 'cetro', q_(66), 31 * K, 6 * K); friso(m, 'cetro', [q_(z, y) for z, y in ((62, 56), (84, 47), (98, 26), (102, 0), (98, -26), (84, -47), (62, -56))], 7.5 * K, ouro, False, 8, ponta=True); [bola(m, 'cetro', q_(z), r * K, ouro, n=8) for z, r in ((-36, 10), (112, 11), (168, 9.5), (232, 8), (290, 6.5))]
src = open(AQUI + '/077_chaspiral_imperial.py', encoding='utf8').read(); exec(compile(src[src.index('FIO = (0, 0, 1)'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 12, .0135, .0052; OC, NO = rv.pousa(m, cara, 15.5 * K, R.p(0, 0, 133)[1], .007); NO = uni(NO * V(.9, .3, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '3fe0dc', '5a2a42', '2a0f16', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('chaspiral_imperial', OC, NO, KO, iris=[[190, 255, 248], [63, 224, 220], [24, 150, 156]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8, sobe=.005)
CARAS = rv.caras(dict(abre=1.3, bravo=.6, pupila=.35, boca=0, sorriso=0), animado=dict(abre=1.8, pupila=.45), bravo=dict(bravo=1.2), assustado=dict(abre=2.1, pupila=.3), dormindo=dict(arco=.2), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # boca em traco, sem mandibula
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
