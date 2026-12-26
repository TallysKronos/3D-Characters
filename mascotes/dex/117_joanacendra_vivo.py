"""117 Joanacendra, refeita do zero pela ficha: porta-estandarte de armadura negra e prata com caras de aguia, elmo de grade, penachos magenta, capa em asa rasgada, saiote de petalas, tranca e estandarte-pipa de bambu; sem boca.
Medidas lidas na ficha com regua. Do 117 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from general_vivo import *
_PR, _NG, _MG, _OU, _CR = ('e6dedc', 'b4a8ac'), ('41373f', '2a222a'), ('d01c62', '8e1044'), ('eeb450', 'ba7c26'), ('fdf4e4', 'e0d0b8'); prata, negro, mag, ouro, creme = (dupla(*c) for c in (_PR, _NG, _MG, _OU, _CR)); PR, PRE, NG, NGE, MG, MGE, OU, OUE, CR, TINTA = map(c1, (*_PR, *_NG, *_MG, *_OU, _CR[0], '120c12'))
R = Regua(.0016, 885, 790); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Joanacendra', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 885, 445), p(0, 885, 385), p(0, 872, 228), p(108, 890, 285), p(132, 888, 375), p(150, 880, 452), p(52, 885, 455), p(86, 885, 580), p(101, 890, 715))
m.osso('capa', 'tronco', p(40, 948, 275), True); m.osso('capa_b', 'capa', p(130, 1000, 420), True); m.osso('saia', 'quadril', p(50, 880, 425), True); m.osso('pano', 'quadril', p(0, 830, 425)); m.osso('estandarte', 'mao_D', p(-157, 877, 486))
# ---- corpo e placas do tronco
def corpo_(t): Y = R.Y(t.y); t.cor(NG); t.cor(NGE, t.n[..., 1] < -.25); t.cor(MGE, Y < 246); return t.img
tronco_(m, R, [(502, 885, 885, 0), (484, 925, 848, 34), (445, 938, 838, 66), (405, 935, 838, 67), (370, 932, 838, 63), (330, 942, 826, 74), (290, 948, 820, 86), (262, 942, 830, 78), (246, 920, 838, 50), (232, 908, 846, 32), (205, 900, 848, 26)], (430, 375), corpo_, 1.3)
gola(m, p, K, 876, -1, ((230, 36, 38, 10), (246, 46, 46, 14), (264, 70, 56, 12)), borda(*_NG, *_PR, .10, 0, .22))
def pt(t): t.cor(NG); t.cor(NGE, t.c > .66); b = (t.r > .84) | (abs(t.c - .80) < .06) & (t.r > .4); t.cor(PR, b); t.cor(PRE, b & (t.c > .5)); t.cor(NGE, t.c > .995); return t.img
grade(m, p, K, 'tronco', ([(0, 832, 262), (44, 838, 254), (80, 872, 262)], [(0, 806, 296), (46, 818, 290), (94, 880, 296)], [(0, 812, 344), (40, 822, 334), (82, 880, 332)], [(0, 826, 394), (22, 830, 372), (52, 850, 352), (70, 882, 350)][:2] + [(60, 868, 352)]), pt, dens=1.6); mascara(m, 'tronco', p(0, 802, 300), (0, .06, 1), .84, *_PR, '120c12', 'f8f0ee', 'ave', False, 2.4)
[friso(m, 'tronco', [p(24, 832, 372), p(40, 834, 386), p(46, 838, 402)], 4 * K, ouro, True, 5)]
grade(m, p, K, 'quadril', ([(0, 832, 400), (36, 836, 392), (72, 868, 386), (82, 900, 390)], [(0, 830, 424), (38, 832, 420), (84, 866, 416), (94, 900, 422)]), lambda t: (t.cor(PR), t.cor(PRE, t.c > .66), t.cor(OU, t.c < .36), t.cor(OUE, (t.c < .36) & (t.r > .6)), t.cor(NGE, t.c > .995), t.img)[-1]); friso(m, 'quadril', [p(84, 890, 405), p(70, 930, 405), p(40, 944, 406), p(0, 948, 408)], 9 * K, prata, True, 6)
no_laco(m, 'quadril', p(0, 822, 410), 21 * K, 6 * K, ouro, (0, 0, 1), 4)
grade(m, p, K, 'tronco', ([(0, 946, 244), (46, 944, 246), (86, 918, 264)], [(0, 960, 300), (50, 954, 295), (90, 922, 298)], [(0, 946, 390), (40, 940, 376), (68, 915, 366)]), borda(*_NG, *_PR, .10), (0, 0, -1), dens=1.2)
# ---- ombreiras com cabeca de aguia
chapa(m, 'braco', cupula(p(104, 888, 298), (56 * K, 64 * K, 58 * K), (-36, 94), (-84, 84), 5, 9, .16, .022), 6 * K, borda(*_NG, *_OU, .18, .06, som=.62, eixo='r'), (.6, 1, 0), True, 1.3); fera(m, 'braco', p(116, 868, 260), (.66, -.48, .56), .80 * K, *_PR, '120c12', 'f8f0ee', 'ave'); petala(m, p, K, 'braco', [(70, 884, 300, 22), (74, 882, 258, 24), (84, 878, 220, 0)], folha_(*_NG, *_OU, .24), (.3, 0, 1), True, 6, 6, 1.4)
# ---- bracos
def pele(t): Y = R.Y(t.y); s = volta(t, 235) > .4; t.cor(MG); t.cor(MGE, s); q = (Y > 332) & (Y < 354); t.cor(PR, q); t.cor(PRE, q & s); q = Y >= 354; t.cor(NG, q); t.cor(NGE, q & s); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((88, 890, 285, 26, 30), (106, 890, 310, 31, 35), (122, 889, 345, 27, 31), (132, 888, 375, 24, 27), (141, 885, 405, 29, 32), (148, 881, 435, 21, 23), (151, 880, 455, 18, 20), (152, 879, 470, 18, 21))], (375, 452), pele, 1.4, 12)
A_, B_ = (132, 888, 375), (150, 880, 452); pc = lambda t: (t.cor(PR), t.cor(PRE, (t.c > .62) | (t.r > .86)), t.img)[-1]; cano(m, p, K, 'antebraco', A_, B_, ((-.14, 34, 16), (.20, 37, -6)), (-172, 172), 7, pc, 13, 1.); cano(m, p, K, 'antebraco', A_, B_, ((.66, 27, 12), (1.0, 33, 0)), (-172, 172), 7, pc, 13, 1.); fecha(m, p(-157, 877, 486), K, 1.30, -1, prata, prata); dedos(m, p(153, 879, 464), K, 1.36, 1, prata, prata)
# ---- saiote de petalas
po, pm = folha_(*_NG, *_OU, .15), folha_(*_MG)
for L, o in (([(54, 850, 424, 26), (78, 832, 492, 28), (76, 832, 552, 0)], (.6, 0, 1)), ([(72, 900, 424, 28), (100, 902, 490, 30), (106, 905, 556, 0)], (1, 0, 0)), ([(26, 942, 424, 26), (34, 960, 490, 30), (34, 962, 560, 0)], (.2, 0, -1))): petala(m, p, K, 'saia', L, pm, o)
for L, o in (([(24, 834, 420, 15), (38, 820, 464, 21), (32, 818, 506, 0)], (.1, 0, 1)), ([(54, 844, 418, 20), (86, 822, 466, 26), (106, 818, 508, 0)], (.6, 0, 1)), ([(80, 884, 416, 26), (114, 884, 472, 31), (130, 888, 530, 0)], (1, 0, 0)), ([(56, 932, 418, 26), (76, 948, 476, 30), (86, 955, 536, 0)], (.6, 0, -1))): petala(m, p, K, 'saia', L, po, o, True, 5, 7, 1.4)
petala(m, p, K, 'pano', [(0, 834, 420, 20), (0, 818, 488, 26), (0, 818, 512, 20), (0, 822, 556, 0)], pm, (0, 0, 1), False, 5, 8, 1.4)
# ---- pernas
def coxa(t): Y = R.Y(t.y); s = volta(t, 240) > .45; t.cor(NG); t.cor(NGE, s); q = (Y > 655) & (abs(volta(t, 90)) > .55); t.cor(MG, q); t.cor(MGE, q & s); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((52, 888, 455, 44, 50), (66, 886, 490, 46, 52), (76, 882, 535, 40, 46), (86, 882, 580, 35, 41), (89, 890, 620, 43, 49), (95, 892, 670, 35, 39), (100, 890, 708, 30, 34), (102, 890, 728, 32, 36))], (580, 712), coxa, 1.4, 13)
meia(m, p, K, 'canela', [(84, 874, 532, 42, -14), (86, 868, 562, 46, 0), (89, 872, 606, 38, 34)], (-92, 98), 6, borda(*_OU, *_OU, som=.55), 13); mascara(m, 'canela', p(86, 810, 554), (.05, .10, 1), .62, *_PR, '120c12', 'f8f0ee', 'ave', True, 3.); friso(m, 'canela', [p(86 + 46 * np.sin(g), 878 - 46 * np.cos(g), 562) for g in np.radians(np.linspace(80, 280, 9))], 6 * K, ouro, True, 5)
def gre(t): f = abs(t.c - .5); w = .20 - .13 * np.sin(np.pi * t.r); t.cor(PR); t.cor(PRE, t.c > .62); t.cor(NG, f > w + .13); t.cor(NGE, (f > w + .13) & (t.c > .62)); t.cor(NG, f < w * .55); t.cor(NGE, t.c > .995); return t.img
meia(m, p, K, 'canela', [(89, 888, 600, 51, 26), (94, 891, 655, 46, 14), (100, 890, 706, 40, 0)], (-160, 166), 6, gre, 15); meia(m, p, K, 'canela', [(100, 890, 688, 43, -18), (106, 888, 744, 58, -8)], (-172, 172), 7, pc, 15); friso(m, 'pe', [p(108 + 48 * np.sin(g), 880 - 54 * np.cos(g), 744 - 10 * max(0, np.cos(g))) for g in np.radians(np.linspace(-100, 100, 9))], 6 * K, ouro, True, 5); pe_armado(m, p, K, 108, 948, 784, 736, 790, 56, negro, prata)
# ---- capa em asa rasgada, forro magenta
asa(m, p, K, [(1, 952, 266), (30, 952, 264), (56, 950, 266), (78, 944, 272), (96, 936, 280), (112, 926, 292), (124, 916, 306)], [(34, 960, 552), (72, 984, 546), (120, 1012, 602), (186, 1046, 690), (172, 1050, 566), (232, 1056, 588), (244, 1030, 506)], _NG, _MG, (18, 16), 9, s=-1); friso(m, 'capa_b', [p(172, 1050, 566), p(232, 1056, 588), p(244, 1030, 506)], 3.4 * K, ouro, True, 5)
# ---- tranca com ponta de pelo
f = rabicho(m, p, K, [(-12, 954, 440), (-56, 1002, 516), (-118, 1024, 586), (-180, 1012, 646)], 15, mag, None); m.tubo('fita2', [(*(f + V(6, 10, 0) * K), 17 * K, 17 * K), (*(f - V(4, 16, 0) * K), 18 * K, 18 * K)], ouro, 9, livre=True)
for dx, dz in ((-22, 0), (0, 14), (22, 0), (-6, -14), (10, -8)): q = f - V(2, 12, 0) * K; m.tubo('fita2', [(*q, 9 * K, 9 * K), (*(q + V(dx * .9, -38, dz * .9) * K), 14 * K, 12 * K), (*(q + V(dx * 1.7, -96 + abs(dx) * .8, dz) * K), 0, 0)], creme, 6, tampa=False, livre=True)
# ---- estandarte (deitado para a frente em repouso; nas poses o giro vale no mundo): w(x, y, z) = lugar em volta da mao com o mastro em pe
Hh = V(*p(-157, 877, 486)); e_ = 1.04; w = lambda x, y, z=0.: Hh + V(x, -z, y) * e_; BX, TP = -.655, .560; m.osso('vela1', 'estandarte', tuple(w(-.010, .560))); m.osso('vela2', 'vela1', tuple(w(-.140, .480)))
Z_ = np.linspace(BX, TP, 8); m.tubo('estandarte', [(*w(0, y), .0135, .0135) for y in (BX, TP)], ouro, 8, (0, 1, 0), livre=True); [m.tubo('estandarte', [(*w(0, y + d), r, r) for d, r in ((-.012, .0135), (-.005, .0195), (.005, .0195), (.012, .0135))], ouro, 8, (0, 1, 0), livre=True, tampa=False) for y in Z_[1:-1]]
no_laco(m, 'estandarte', w(0, TP + .010), .040, .0125, ouro, (0, -1, 0), 4); m.tubo('estandarte', [(*w(0, TP + .040), .012, .012), (*w(.004, TP + .070), .022, .022), (*w(.012, TP + .100), .013, .013), (*w(-.010, TP + .140), 0, 0)], ouro, 7, (0, 1, 0), livre=True, tampa=False)
VG = suave(np.array([(-.004, .555, 0), (-.120, .572, .012), (-.250, .515, .012), (-.350, .395, .008), (-.392, .290, 0)]), 2); friso(m, 'estandarte', [w(*q) for q in VG], .0110, ouro, False, 7); [no(m, 'estandarte', tuple(w(*VG[i])), .020, ouro, (1, 0, .3), False, 8) for i in (1, 4, 7)]
def ba(t):
    q = (t.p - Hh) / e_; x, y = q[..., 0], q[..., 2]; t.cor(MG); t.cor(MGE, x + .30 * y < -.215); b = poli(x, y, [(-.028, .530), (-.120, .552), (-.225, .505), (-.262, .400), (-.285, .250), (-.170, .270), (-.060, .235), (-.036, .380)]); t.cor(CR, b)
    for P in ([(-.150, .285), (-.175, .335), (-.150, .385), (-.130, .425), (-.140, .470), (-.122, .505), (-.112, .455), (-.100, .420), (-.118, .375), (-.146, .335)], [(-.140, .290), (-.215, .335), (-.222, .385), (-.198, .425), (-.198, .390), (-.180, .350), (-.140, .312)], [(-.150, .290), (-.085, .335), (-.075, .390), (-.095, .435), (-.094, .390), (-.108, .350), (-.150, .312)], [(-.170, .270), (-.130, .270), (-.150, .300)]): t.cor(MG, poli(x, y, P))
    return t.img
CL = lambda x, a, b, z: [w(x, a, z * .4), w(x - .006, a + (b - a) * .5, z), w(x - .010, b, z * .3)]; chapa(m, 'vela1', [CL(-.012, .545, .215, 0), CL(-.075, .556, .262, .018), CL(-.142, .552, .235, .0)], .006, ba, (0, -1, 0), False, 2.6); chapa(m, 'vela2', [CL(-.138, .552, .236, .0), CL(-.250, .505, .185, -.020), CL(-.345, .390, .060, -.006), CL(-.380, .300, -.120, .010)], .006, ba, (0, -1, 0), False, 2.6)
# ---- elmo de grade
def cara(t): Y, X = R.Y(t.y), R.X(t.z); t.cor(PR); t.cor(PRE, t.n[..., 1] < -.3); t.cor(NG, (Y > 172) & (Y < 193) & (X < 890)); t.cor(NGE, (X > 896) & (Y > 196)); return t.img
cabeca(m, R, [(X0, Y0, X1, Y1, w_ * K) for X0, Y0, X1, Y1, w_ in ((914, 185, 914, 185, 0), (906, 156, 906, 224, 23), (886, 143, 886, 230, 31), (862, 142, 862, 230, 32), (846, 149, 846, 228, 26), (835, 160, 838, 224, 18), (829, 174, 835, 216, 10), (828, 190, 828, 190, 0))], cara, 3.6)
def tes(t): t.cor(PR); t.cor(PRE, (t.r > .80) | (t.c > .76)); a, Y = abs(t.x) / K, R.Y(t.y); t.cor(TINTA, poli(a, Y, [(8, 166), (20, 158), (22, 162), (12, 170)])); t.cor(PRE, abs(t.c - .30 - .2 * t.r) < .025); t.cor(PRE, t.c > .995); return t.img
def que(t): a, Y = abs(t.x) / K, R.Y(t.y); t.cor(PR); t.cor(PRE, (t.r > .80) | (t.c > .80)); t.cor(TINTA, (Y > 197) & (Y < 221) & (abs((a / 7.2) % 1 - .5) < .24) & (a < 26)); t.cor(OU, (t.c > .90)); t.cor(PRE, t.c > .995); return t.img
elmo(m, p, K, ([(0, 866, 137), (11, 867, 139), (25, 875, 143), (33, 892, 152)], [(0, 832, 150), (10, 837, 152), (27, 858, 157), (37, 888, 165)], [(0, 810, 188), (8, 819, 184), (26, 852, 177), (41, 890, 176)]), ([(0, 824, 195), (18, 828, 194), (38, 859, 190), (41, 894, 187)], [(0, 829, 214), (19, 832, 213), (37, 859, 211), (39, 892, 207)], [(0, 840, 240), (13, 842, 239), (26, 861, 234), (31, 890, 226)]), tes, que)
chifre(m, R, K, [(26, 888, 160, 11), (42, 914, 160, 15), (54, 946, 148, 11), (60, 984, 128, 0)], mag); chifre(m, R, K, [(28, 892, 188, 9), (42, 918, 190, 13), (54, 956, 196, 0)], mag, n=6); chifre(m, R, K, [(12, 858, 144, 7), (15, 870, 130, 7), (15, 890, 116, 0)], ouro, n=6); chifre(m, R, K, [(20, 874, 144, 7), (23, 890, 130, 7), (23, 918, 112, 0)], ouro, n=6)
from couraca import par
from corpos import nivela
from lowpoly import qmul, quat
src = open(AQUI + '/117_joanacendra.py', encoding='utf8').read(); exec(compile(src[src.index('pau = lambda x=0'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B_ = 14, .0170, .0062; OC, NO = rv.pousa(m, cara, 20 * K, R.p(0, 0, 186)[1], .010); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B_, GIRO, '2ce4d0', '41373f', '120c12', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('joanacendra', OC, NO, KO, iris=[[190, 255, 246], [44, 228, 208], [10, 130, 128]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B_, GIRO, KO, 8, sobe=.0045)
CARAS = rv.caras(dict(abre=1.45, bravo=.45, pupila=.3, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(abre=1.6), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # elmo sem boca
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
