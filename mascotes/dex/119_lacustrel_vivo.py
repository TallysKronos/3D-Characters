"""119 Lacustrel, refeito do zero pela ficha: cavaleiro dragao prata, azul e teal, elmo de barbatanas, ombreiras de cabeca de dragao viradas para a frente, capa em asa de bambu articulada, saiote comprido, espada larga de cordas e tranca com fitas; sem cavidade de boca.
Medidas lidas na ficha com regua. Do 119 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from general_vivo import *
_PR, _AZ, _TE, _LI, _OU = ('d8d6e2', 'a09eb6'), ('2440a8', '142670'), ('189c8e', '0c6660'), ('bc9ce6', '8a6cc0'), ('f4c874', 'c08c3c'); prata, azul, teal, lilas, ouro = (dupla(*c) for c in (_PR, _AZ, _TE, _LI, _OU)); PR, PRE, AZ, AZE, TE, TEE, LI, OU, OUE, TINTA, LUZ = map(c1, (*_PR, *_AZ, *_TE, _LI[0], *_OU, '0e1020', '34e4dc'))
R = ReguaD(.00178, 845, 612); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Lacustrel', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 845, 335), p(0, 845, 270), p(0, 850, 104), p(86, 842, 162), p(132, 844, 236), p(163, 860, 312), p(42, 842, 345), p(76, 843, 438), p(95, 838, 546))
m.osso('capa', 'tronco', p(34, 780, 125), True); m.osso('capa_b', 'capa', p(150, 705, 260), True); m.osso('saia', 'quadril', p(45, 845, 268), True); m.osso('pano', 'quadril', p(0, 892, 272)); m.osso('espada', 'mao_D', p(-166, 864, 346))
# ---- corpo, peitoral de quilha e costas em V
def corpo_(t): Y = R.Y(t.y); t.cor(TE); t.cor(TEE, (t.n[..., 1] < -.25) | (Y < 120)); return t.img
tronco_(m, R, [(372, 845, 845, 0), (355, 815, 874, 32), (325, 805, 884, 52), (290, 808, 886, 50), (255, 815, 884, 42), (225, 808, 890, 46), (185, 800, 896, 62), (150, 802, 892, 64), (128, 815, 880, 44), (112, 826, 872, 27), (92, 832, 868, 21)], (310, 260), corpo_, 1.3)
def pei(t): t.cor(PR); t.cor(PRE, t.c > .62); k = t.r - .20 * (1 - t.c); b = (k > .16) & (k < .30); t.cor(AZ, b); t.cor(AZE, b & (t.c > .62)); t.cor(PRE, (abs(k - .52) < .012) | (t.c < .03) & (k > .3)); t.cor(AZE, t.c > .995); return t.img
grade(m, p, K, 'tronco', ([(0, 894, 124), (30, 888, 119), (58, 864, 124)], [(0, 910, 160), (34, 902, 148), (70, 862, 150)], [(0, 910, 205), (34, 900, 190), (66, 862, 187)], [(0, 900, 250), (20, 894, 232), (48, 868, 222)], [(0, 896, 296), (9, 894, 272), (20, 888, 254)]), pei, dens=1.7)
grade(m, p, K, 'tronco', ([(0, 806, 122), (32, 806, 122), (60, 822, 128)], [(0, 792, 165), (36, 794, 160), (70, 822, 160)], [(0, 798, 220), (30, 802, 210), (52, 824, 205)], [(0, 806, 288), (14, 808, 266), (26, 812, 256)]), pei, (0, 0, -1), dens=1.4)
gola(m, p, K, 850, 1, ((98, 30, 29, 6), (114, 38, 36, 12), (130, 52, 42, 10)), borda(*_TE, *_OU, .14, 0, .2)); friso(m, 'quadril', [p(0, 896, 262), p(30, 892, 256), p(54, 862, 262), p(52, 828, 264), p(26, 806, 266), p(0, 802, 268)], 6 * K, ouro, True, 6); no(m, 'quadril', p(34, 894, 258), 10 * K, ouro, (0, 0, 1), True, 8)
# ---- ombreiras: cabeca de dragao olhando para a frente e para dentro
chapa(m, 'braco', cupula(p(100, 842, 176), (56 * K, 52 * K, 58 * K), (-20, 98), (-84, 84), 5, 9, .14, .014), 6 * K, borda(*_PR, *_AZ, .16, som=.62, eixo='r'), (.6, 1, 0), True, 1.2)
fera(m, 'braco', p(116, 842, 142), (-.66, -.26, .70), 1.06 * K, *_PR, '0e1020', '34e4dc')
for L in ([(130, 836, 124, 13), (158, 812, 104, 14), (190, 790, 98, 0)], [(144, 838, 146, 13), (174, 818, 136, 13), (206, 798, 138, 0)], [(144, 838, 168, 11), (170, 822, 170, 11), (196, 806, 184, 0)]): petala(m, p, K, 'braco', L, folha_(*_PR), (.2, .5, 1), True, 6, 9)
# ---- bracos
def pele(t): Y = R.Y(t.y); s = volta(t, 235) > .4; t.cor(TE); t.cor(TEE, s); q = Y > 244; t.cor(AZ, q); t.cor(AZE, q & s); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((74, 842, 160, 25, 29), (96, 842, 182, 29, 32), (118, 843, 212, 25, 28), (132, 844, 236, 22, 25), (144, 850, 262, 27, 29), (156, 857, 292, 21, 23), (163, 860, 314, 16, 18), (165, 861, 328, 16, 19))], (236, 312), pele, 1.4, 12)
aneis(m, 'braco', [p(112, 843, 202), p(123, 844, 221), p(134, 845, 238)], 1, 34 * K, ouro); A_, B_ = (132, 844, 236), (163, 860, 312); pc = lambda t: (t.cor(PR), t.cor(PRE, (t.c > .62) | (t.r > .86)), t.img)[-1]
cano(m, p, K, 'antebraco', A_, B_, ((-.06, 30, 16), (.24, 34, -8)), (-168, 172), 6, pc, 13, 1.); cano(m, p, K, 'antebraco', A_, B_, ((.58, 26, 18), (.92, 26, 0)), (-172, 172), 6, pc, 13, 1.); aneis(m, 'antebraco', [p(157, 857, 298), p(162, 860, 310), p(166, 862, 322)], 1, 25 * K, ouro)
fecha(m, p(-166, 864, 346), K, 1.14, -1, prata, prata); dedos(m, p(165, 862, 324), K, 1.24, 1, prata, prata)
# ---- saiote comprido de barra prata e ouro, forro lilas
vo = folha_(*_AZ, *_PR, .15)
for L, o in (([(34, 888, 264, 18), (64, 902, 330, 32), (98, 900, 400, 30), (122, 886, 452, 0)], (.35, 0, 1)), ([(56, 846, 264, 30), (92, 850, 340, 44), (126, 846, 425, 40), (150, 838, 498, 0)], (1, 0, .1)), ([(36, 806, 266, 28), (66, 788, 350, 44), (92, 770, 430, 38), (106, 760, 482, 0)], (.4, 0, -1))):
    petala(m, p, K, 'saia', L, vo, o, True, 6, 10, 1.4); n_ = uni(V(*o)) * 9; petala(m, p, K, 'saia', [(a - n_[0], X - n_[2], Y, w * .95) for a, X, Y, w in L], folha_(*_LI), tuple(-V(*o)), True, 3, 6, .8)
petala(m, p, K, 'saia', [(50, 878, 256, 20), (88, 876, 288, 26), (112, 870, 338, 0)], folha_(*_PR), (.8, .2, .7), True, 6, 8); petala(m, p, K, 'pano', [(0, 898, 276, 20), (0, 910, 350, 32), (0, 908, 400, 26), (0, 898, 446, 0)], folha_(*_TE, *_OU, .10), (0, 0, 1), False, 6, 9, 1.4)
petala(m, p, K, 'quadril', [(0, 802, 268, 30), (0, 784, 350, 42), (0, 776, 430, 34), (0, 772, 512, 0)], folha_(*_AZ, *_OU, .12), (0, 0, -1), False, 6, 9, 1.3)
# ---- pernas
def coxa(t): Y = R.Y(t.y); s = volta(t, 240) > .45; t.cor(TE); t.cor(TEE, s); q = Y > 446; t.cor(AZ, q); t.cor(AZE, q & s); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((42, 842, 345, 37, 43), (54, 842, 385, 39, 45), (68, 842, 420, 32, 37), (76, 843, 440, 29, 34), (82, 838, 480, 35, 40), (90, 838, 522, 26, 30), (95, 838, 546, 23, 27), (97, 838, 562, 25, 29))], (438, 546), coxa, 1.4, 13)
aneis(m, 'canela', [p(74, 843, 434), p(77, 842, 446), p(80, 841, 458)], 1, 36 * K, ouro); petala(m, p, K, 'canela', [(70, 876, 396, 8), (73, 890, 424, 28), (77, 884, 456, 25), (84, 870, 506, 0)], folha_(*_PR), (.1, .1, 1), True, 8, 14, 1.5)
gr = lambda t: (t.cor(AZ), t.cor(AZE, t.c > .62), t.cor(PR, t.r > .84), t.cor(AZE, t.c > .995), t.img)[-1]; meia(m, p, K, 'canela', [(80, 839, 462, 37, 0), (84, 837, 490, 40, 0), (92, 838, 530, 31, 0)], (-170, 172), 5, gr, 13, 1.)
meia(m, p, K, 'canela', [(92, 838, 518, 33, -18), (98, 840, 562, 44, -6)], (-172, 172), 7, pc, 15); 
def bota(t): X, a = R.X(t.z), abs(t.x) / K - 106; t.cor(PR); t.cor(PRE, t.n[..., 1] < .12); t.cor(AZ, X < 806); t.cor(AZE, (X < 806) & (t.n[..., 1] < .12)); [t.cor(TINTA, abs(X - x0 + .011 * a * a) < 1.3) for x0 in (856, 890)]; return t.img
m.tubo('pe', [(*p(a, X, Y), w * K, h * K) for a, X, Y, w, h in ((102, 778, 588, 28, 23), (103, 800, 582, 40, 29), (106, 838, 578, 50, 33), (109, 872, 584, 54, 27), (111, 902, 594, 45, 17), (112, 920, 602, 28, 9), (112, 928, 608, 8, 3))], bota, 12, (0, 1, 0), True, 1.6); [lamina(m, 'pe', [(*p(105 + 2 * i, 822 + 34 * i, 556 + 13 * i), 30 * K), (*p(107 + 2 * i, 854 + 32 * i, 554 + 15 * i), (47 - 5 * i) * K), (*p(109 + 2 * i, 894 + 34 * i, 574 + 18 * i), 3 * K)], 8 * K, folha_(*_PR), (0, 1, .25), 9 * K, True, 1.2) for i in (0, 1)]; meia(m, p, K, 'pe', [(100, 838, 552, 38, -10), (106, 846, 580, 52, 0)], (-120, 125), 5, pc, 11)
# ---- capa em asa: varetas de bambu, no no alto e na ponta
G = asa(m, p, K, [(3, 776, 126), (36, 772, 116), (72, 752, 90), (106, 736, 66), (150, 714, 72), (192, 692, 88), (225, 678, 108)], [(16, 744, 456), (74, 720, 404), (132, 702, 462), (176, 688, 366), (230, 666, 470), (264, 654, 356), (292, 642, 420)], _AZ, _LI, (-10, 0), 9, fios=ouro, r=5.2, garras=(6,))
A = suave(np.array([p(*q) for q in ((52, 806, 128), (62, 782, 108), (82, 756, 82), (106, 736, 65), (150, 714, 70), (192, 692, 87), (227, 677, 107))]), 2); friso(m, 'capa', A, 6.6 * K, ouro, True, 6); [no(m, 'capa', tuple(A[i]), 11 * K, ouro, (1, 0, 0), True, 8) for i in (0, 6, 12)]
def forro(t): t.cor(LI); t.cor(c1(_LI[1]), ((t.c * 3 + .25) % 1) < .34); return t.img
for o, g in (('capa', G[0]), ('capa_b', G[1])): chapa(m, o, [[q + V(0, .008 * (o == 'capa_b' and j == 3), .019) for q in l] for j, l in enumerate(g)], 2 * K, forro, (0, 0, 1), True, .8)      # forro lilas
# ---- tranca azul e branca com no e fitas lilases
f = rabicho(m, p, K, [(-46, 800, 282), (-100, 782, 346), (-140, 756, 410), (-166, 726, 462)], 14, lambda t: (t.cor(AZ), t.cor(PR, t.u < .5), t.img)[-1], None); no_laco(m, 'fita2', f, 20 * K, 6 * K, ouro, (-.7, 0, .7), 4)
for d in (-24, 20): q = f - V(0, 12, 0) * K; lamina(m, 'fita2', [(*q, 5 * K), (*(q + V(d, -48, 0) * K), 14 * K), (*(q + V(d * 1.6, -98, 0) * K), 17 * K)], 4 * K, folha_(*_LI), (-.7, 0, .7), 4 * K, False)
# ---- espada larga: lamina clara entre varetas, cordas em linha
Hh = V(*p(-166, 864, 346)); P = lambda z, y=0., x=0.: tuple(Hh + V(x, y, z) * 1.04); m.tubo('espada', [(*P(-.130), .0145, .0155), (*P(.070), .0155, .0165)], lambda t: (t.cor(AZ), t.cor(AZE, ((t.v * 7) % 1) < .4), t.img)[-1], 8, (0, 1, 0), livre=True); bola(m, 'espada', P(-.142), .025, ouro, n=8); no_laco(m, 'espada', P(.094), .056, .0135, ouro, (1, 0, 0), 4); friso(m, 'espada', [P(.090, -.080), P(.105, 0), P(.090, .080)], .0125, ouro, False, 6)
GU, GUE = c1('fbfae0'), c1('d4e2d0')
def gum(t): t.cor(GU); t.cor(GUE, t.c < .5); q = (abs(t.c - .5) < .20) & (t.r < .86); t.cor(c1('5ae8e4'), q); t.cor(GU, q & (abs(t.c - .5) < .07)); return t.img
for s in (1, -1): chapa(m, 'espada', [[P(z, -w), P(z, 0, .011 * s * (w > .004)), P(z, w)] for z, w in ((.110, .054), (.300, .050), (.540, .043), (.690, .034), (.800, .003))], .007, gum, (s, 0, 0), False, 1.5); friso(m, 'espada', [P(.110, .056 * s), P(.300, .052 * s), P(.540, .045 * s), P(.690, .036 * s), P(.806, 0)], .0085, ouro, False, 5); [bola(m, 'espada', P(z, w * s), .0140, ouro, n=6) for z, w in ((.300, .052), (.540, .045))]
# ---- elmo de duas placas, barbatanas e crista
def cara(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(PR); t.cor(PRE, t.n[..., 1] < -.3); t.cor(TINTA, (Y > 72) & (Y < 93) & (X > 848)); t.cor(AZE, X <= 848); return t.img
cabeca(m, R, [(X0, Y0, X1, Y1, w * K) for X0, Y0, X1, Y1, w in ((832, 80, 832, 80, 0), (837, 60, 839, 98, 16), (849, 50, 850, 105, 23), (865, 50, 866, 110, 23), (878, 59, 878, 111, 18), (887, 71, 885, 108, 11), (894, 85, 891, 96, 0))], cara, 3.8)
def tes(t): t.cor(PR); t.cor(PRE, (t.r > .74) | (t.c > .74)); t.cor(AZ, (t.c < .16) & (t.r < .62)); t.cor(AZE, t.c > .995); return t.img
def que(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(PR); t.cor(PRE, (t.r > .74) | (t.c > .78)); l = 97 + .34 * a; t.cor(TINTA, (abs(Y - l) < 1.7) & (a < 19)); t.cor(AZE, t.c > .995); return t.img
elmo(m, p, K, ([(0, 866, 44), (9, 865, 46), (20, 856, 52), (26, 840, 61)], [(0, 890, 62), (8, 885, 62), (22, 868, 66), (30, 842, 72)], [(0, 902, 85), (7, 895, 82), (22, 872, 77), (32, 842, 77)]), ([(0, 895, 91), (12, 888, 91), (29, 866, 88), (34, 840, 84)], [(0, 892, 103), (11, 886, 103), (27, 864, 103), (32, 840, 97)], [(0, 884, 120), (6, 880, 118), (15, 866, 114), (24, 844, 107)]), tes, que, 4)
ra, po = [(24, 848, 58), (26, 843, 65), (28, 840, 72), (28, 842, 79), (27, 847, 86)], [(54, 758, 16), (46, 790, 50), (48, 780, 64), (42, 806, 72), (40, 798, 94)]
def bar(t): t.cor(TE); t.cor(TEE, (t.c * 2) % 1 > .5); t.cor(AZ, t.c < .13); t.cor(OU, np.minimum.reduce([abs(t.c - .16), abs(t.c - .5), abs(t.c - .965)]) < .035); t.cor(TEE, t.c > .995); return t.img
chapa(m, 'cabeca', [[p(*(np.array(a) * (1 - k) + np.array(b) * k + np.array((4 * np.sin(np.pi * k), 0, -5 * np.sin(np.pi * k) * (i < 1))))) for i, (a, b) in enumerate(zip(ra, po))] for k in (0, .4, .75, 1)], 4 * K, bar, (1, .2, .3), True, 2.6); no(m, 'cabeca', p(30, 846, 75), 7 * K, ouro, (1, 0, 0), True, 8)
m.tubo('cabeca', [(*p(0, 874, 48), 5 * K, 7 * K), (*p(0, 852, 34), 7 * K, 10 * K), (*p(0, 802, 24), 0, 0)], azul, 5, (0, 0, 1), tampa=False); chifre(m, R, K, [(12, 868, 50, 5), (16, 852, 38, 6), (18, 822, 32, 0)], prata, n=5)
from couraca import par
from corpos import S
src = open(AQUI + '/119_lacustrel.py', encoding='utf8').read(); exec(compile(src[src.index('FIO = (0, 0, 1)'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B_ = 20, .0160, .0060; OC, NO = rv.pousa(m, cara, 15 * K, R.p(0, 0, 83)[1], .009); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B_, GIRO, '34e4dc', '142670', '0e1020', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('lacustrel', OC, NO, KO, iris=[[190, 255, 250], [52, 228, 220], [12, 130, 136]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B_, GIRO, KO, 8, sobe=.0045)
CARAS = rv.caras(dict(abre=1.45, bravo=.5, pupila=.3, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(abre=1.6), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # elmo sem boca que abre
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
