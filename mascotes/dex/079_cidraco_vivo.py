"""079 Cidraco, refeito do zero pela ficha: general largo de cabeca pequena, elmo de caveira de dragao, peitoral de ouro, ombreiras com cabeca de dragao, capa em asa de ossos dourados, sabre, brasao em pipa e tranca de ouro; boca so em traco, sem cavidade.
Medidas lidas na ficha com regua. Do 079 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from general_vivo import *
_CR, _VI, _OU, _NG, _AC = ('eadfd4', 'bfafa4'), ('9a2238', '661426'), ('fbac24', 'cc7c14'), ('443a48', '2a232e'), ('f4f4f8', 'b8b8c4'); creme, vinho, ouro, negro, aco = (dupla(*c) for c in (_CR, _VI, _OU, _NG, _AC)); CR, CRE, VI, VIE, OU, OUE, NG, NGE, TINTA = map(c1, (*_CR, *_VI, *_OU, *_NG, '140c12'))
R = ReguaD(.0016, 835, 708); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Cidraco', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 835, 400), p(0, 835, 330), p(0, 850, 140), p(116, 832, 200), p(163, 828, 285), p(194, 832, 372), p(54, 835, 412), p(88, 832, 515), p(101, 830, 652))
m.osso('capa', 'tronco', p(40, 765, 215), True); m.osso('capa_b', 'capa', p(140, 735, 360), True); m.osso('saia', 'quadril', p(50, 840, 345), True); m.osso('pano', 'quadril', p(0, 902, 345)); m.osso('sabre', 'mao_D', p(-203, 836, 405)); m.osso('escudo', 'antebraco_E', p(205, 850, 350))
# ---- corpo e placas do tronco
def corpo_(t): Y = R.Y(t.y); t.cor(NG); t.cor(NGE, (t.n[..., 1] < -.25) | (Y < 165)); return t.img
tronco_(m, R, [(450, 835, 835, 0), (430, 795, 880, 34), (395, 785, 890, 66), (350, 785, 888, 70), (310, 790, 890, 66), (270, 780, 900, 72), (225, 768, 906, 88), (190, 770, 898, 86), (165, 790, 886, 56), (140, 815, 880, 34), (112, 832, 880, 27)], (385, 330), corpo_, 1.3)
gola(m, p, K, 848, 1, ((118, 42, 40, 14), (136, 52, 48, 18), (150, 68, 53, 12)), borda(*_CR, *_CR, .1, som=.5))
grade(m, p, K, 'tronco', ([(0, 890, 166), (44, 882, 154), (78, 850, 156)], [(0, 906, 190), (44, 900, 178), (86, 850, 180)]), borda(*_VI, *_VI))
grade(m, p, K, 'tronco', ([(0, 902, 188), (42, 898, 176), (74, 874, 176), (88, 840, 184)], [(0, 926, 208), (43, 918, 204), (82, 884, 206), (93, 840, 210)], [(0, 920, 238), (35, 912, 228), (68, 886, 224), (86, 842, 224)], [(0, 906, 262), (22, 902, 248), (48, 890, 238), (72, 846, 236)]), lambda t: (t.cor(OU), t.cor(OUE, (t.r > .58) | (t.c > .80)), t.cor(OUE, t.c < .03), t.img)[-1], dens=1.6)
grade(m, p, K, 'tronco', ([(0, 910, 260), (22, 906, 246), (50, 894, 234), (80, 850, 222)], [(0, 910, 290), (24, 904, 272), (48, 890, 256), (76, 848, 244)]), borda(*_CR, *_CR, som=.6))
grade(m, p, K, 'tronco', ([(0, 902, 284), (30, 896, 266), (58, 872, 256)], [(0, 902, 326), (34, 896, 308), (64, 868, 300)]), borda(*_VI, *_VI))
for d in (0, 20): grade(m, p, K, 'quadril' if d else 'tronco', ([(0, 906 + d * .1, 322 + d), (34, 900 + d * .1, 304 + d), (68, 870, 300 + d), (80, 835, 306 + d)], [(0, 908 + d * .1, 341 + d), (36, 902 + d * .1, 323 + d), (74, 870, 318 + d), (84, 835, 323 + d)]), borda(*_CR, *_CR, som=.6))
grade(m, p, K, 'tronco', ([(0, 774, 146), (50, 772, 148), (90, 800, 172)], [(0, 756, 210), (55, 760, 208), (96, 800, 212)], [(0, 774, 310), (42, 778, 298), (74, 805, 290)]), borda(*_VI, *_OU, .10), (0, 0, -1), dens=1.2)
no_laco(m, 'tronco', p(80, 906, 186), 21 * K, 5.5 * K, ouro, (0, 0, 1), 4, True); [friso(m, 'tronco', [p(82, 904, 196), p(90 + d, 896, 232), p(84 + d, 880, 268), p(70 + d * .5, 850, 284)], 5.5 * K, ouro, True, 6) for d in (0, 15)]; no_laco(m, 'tronco', p(0, 744, 198), 34 * K, 8 * K, ouro, (0, 0, -1), 4)
# ---- ombreiras de cabeca de dragao
chapa(m, 'braco', cupula(p(122, 830, 196), (90 * K, 100 * K, 80 * K), (-34, 94), (-84, 84), 6, 9, .16, .030), 7 * K, borda(*_VI, *_OU, .15, .055, som=.62, eixo='r'), (.6, 1, 0), True, 1.3)
fera(m, 'braco', p(154, 862, 132), (.62, -.55, .56), 1.0 * K, *_CR, '140c12', 'fff8ee'); petala(m, p, K, 'tronco', [(66, 852, 186, 22), (80, 846, 130, 22), (94, 838, 68, 0)], folha_(*_VI, *_OU, .20), (.3, 0, 1), True, 6, 8, 1.4)
# ---- bracos
def pele(t): Y = R.Y(t.y); f = volta(t, 40); t.cor(NG); t.cor(NGE, volta(t, 235) > .4); t.cor(OU, (Y > 232 + 14 * f) & (Y < 262 + 14 * f)); t.cor(VI, Y > 292); t.cor(VIE, (Y > 292) & (volta(t, 235) > .4)); t.cor(OU, (Y > 292) & (volta(t, 58) > .72)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((95, 835, 190, 34, 38), (122, 833, 215, 39, 43), (146, 830, 250, 35, 39), (163, 828, 285, 30, 34), (176, 828, 315, 35, 38), (188, 830, 350, 26, 28), (194, 832, 374, 21, 23), (197, 833, 390, 21, 24))], (285, 372), pele, 1.4, 12)
A_, B_ = (163, 828, 285), (194, 832, 372); cano(m, p, K, 'antebraco', A_, B_, ((-.06, 42, 12), (.22, 44, -4)), (-172, 172), 7, creme, 13, 1.); cano(m, p, K, 'antebraco', A_, B_, ((.68, 32, 16), (1.0, 38, 0)), (-172, 172), 7, creme, 13, 1.); [fecha(m, p(s * 203, 836, 405), K, 1.42, s, creme, creme) for s in (1, -1)]
# ---- saiote
vo = folha_(*_VI, *_OU, .17)
for L, o in (([(52, 896, 336, 28), (84, 902, 396, 38), (122, 892, 470, 0)], (.5, 0, 1)), ([(80, 835, 328, 36), (112, 838, 390, 46), (138, 842, 455, 0)], (1, 0, 0)), ([(46, 780, 330, 32), (70, 762, 395, 40), (88, 755, 460, 0)], (.4, 0, -1))): petala(m, p, K, 'saia', L, vo, o, True, 6, 9, 1.4)
petala(m, p, K, 'pano', [(40, 902, 346, 13), (50, 912, 402, 15), (56, 910, 444, 0)], folha_(*_OU), (0, 0, 1), True, 5, 5); petala(m, p, K, 'pano', [(0, 908, 352, 24), (0, 920, 432, 31), (0, 918, 456, 27), (0, 912, 506, 0)], folha_(*_VI, *_OU, .16), (0, 0, 1), False, 6, 9, 1.5); friso(m, 'quadril', [p(66, 878, 322), p(84, 850, 322), p(84, 810, 324), p(60, 786, 326), p(0, 778, 328)], 7 * K, ouro, True, 6)
# ---- pernas
def coxa(t): Y = R.Y(t.y); t.cor(NG); t.cor(NGE, volta(t, 240) > .45); t.cor(OU, (Y < 505) & (volta(t, 46) > .80 - .22 * np.sin((Y - 420) / 32))); t.cor(OU, (Y > 540) & (volta(t, 4) > .90)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((50, 835, 412, 48, 54), (66, 832, 440, 50, 57), (76, 832, 480, 44, 50), (88, 832, 515, 37, 43), (92, 828, 560, 42, 47), (97, 828, 612, 34, 39), (101, 830, 648, 31, 35), (102, 831, 668, 33, 37))], (515, 650), coxa, 1.4, 13)
meia(m, p, K, 'canela', [(86, 838, 464, 45, -10), (90, 842, 502, 52, 0), (92, 838, 548, 44, 14)], (-105, 110), 6, borda(*_VI, *_CR, .14, .07, .14, som=.6)); mascara(m, 'canela', p(90, 898, 506), (.05, .10, 1), .47, *_CR, '140c12', 'fff8ee', 'dragao', True, 3.)
def gre(t): f = abs(t.c - .5); t.cor(CR); t.cor(CRE, t.c > .62); t.cor(NG, f < .20 - .10 * t.r); t.cor(OU, f < .13 - .06 * t.r); t.cor(CRE, t.c > .995); return t.img
meia(m, p, K, 'canela', [(93, 830, 552, 51, 34), (97, 829, 600, 48, 14), (101, 830, 640, 41, 0)], (-150, 158), 7, gre, 15); meia(m, p, K, 'canela', [(101, 831, 618, 43, -18), (104, 833, 668, 56, -8)], (-172, 172), 7, lambda t: (t.cor(CR), t.cor(CRE, (t.c > .62) | (t.r < .12)), t.img)[-1], 15); pe_armado(m, p, K, 108, 778, 946, 654, 708, 60, vinho, creme)
# ---- capa em asa
asa(m, p, K, [(3, 762, 205), (40, 758, 200), (78, 758, 200), (112, 764, 206), (144, 772, 214), (172, 782, 224), (198, 792, 238)], [(36, 742, 532), (72, 722, 470), (120, 702, 446), (166, 692, 462), (226, 690, 548), (246, 684, 452), (284, 676, 432)], _VI, ('74162a', '4c0e1c'), (26, 16), 8, fios=ouro, r=6.5, garras=(4, 6))
# ---- tranca de ouro
no_laco(m, 'quadril', p(-98, 900, 344), 27 * K, 7 * K, ouro, (-.3, 0, 1), 4); f = rabicho(m, p, K, [(-108, 896, 360), (-136, 890, 420), (-158, 850, 478), (-164, 806, 530)], 17, ouro, ouro)
for d in (-20, 0, 20): q = f - V(0, 14, 0) * K; lamina(m, 'fita2', [(*q, 6 * K), (*(q + V(d * .7, -48, 0) * K), 17 * K), (*(q + V(d * 1.3, -92, 0) * K), 19 * K), (*(q + V(d * 1.6, -122 + abs(d) * .4, 0) * K), .001)], 5 * K, folha_(*_VI, *_OU, .15), (-.3, 0, 1), 5 * K, False)
# ---- brasao em pipa e sabre
E = V(*p(194, 832, 372)) + V(.085, .018, .080); n = uni(V(.92, 0, .39)); u = uni(np.cross(V(0, 1, 0), n)); HX = [E + (u * a + V(0, b, 0)) * 1.02 for a, b in ((0, .176), (.122, .088), (.122, -.088), (0, -.176), (-.122, -.088), (-.122, .088))]; Kz = E + n * .040
for i in range(6): c = (HX[i] + HX[(i + 1) % 6]) / 2; [m.placa('escudo', [Kz, a, c] if j == 0 else [Kz, c, a], [ouro, vinho][(i + j) % 2] if 0 else liso_, None, tuple(n), livre=True) for j, (a, liso_) in enumerate(((HX[i], lambda t, i=i: t.cor([OU, VI][i % 2]).img), (HX[(i + 1) % 6], lambda t, i=i: t.cor([OUE, VIE][i % 2]).img)))]
m.placa('escudo', [E + (q - E) * .92 - n * .012 for q in HX], vinho, None, tuple(-n), livre=True); friso(m, 'escudo', HX, .0125, ouro, False, 6, True); [bola(m, 'escudo', q, .0215, ouro, n=8) for q in HX]
Hs = V(*p(-203, 836, 405)); P = lambda z, y=0.: tuple(Hs + V(0, y, z) * 1.05); m.tubo('sabre', [(*P(-.100), .013, .014), (*P(.060), .014, .015)], lambda t: t.cor([VI, VIE][0]).img if 0 else (t.cor(VI), t.cor(VIE, ((t.v * 6) % 1) < .4), t.img)[-1], 8, (0, 1, 0), livre=True); bola(m, 'sabre', P(-.110), .025, ouro, n=8)
friso(m, 'sabre', [P(.060, .048), P(.086, .040), P(.078, 0), P(.090, -.044), P(.050, -.066), P(.010, -.058)], .0105, ouro, False, 6); bola(m, 'sabre', P(.076), .021, ouro, n=8)
chapa(m, 'sabre', [[P(z, a), P(z, (a + b) / 2), P(z, b)] for z, a, b in ((.080, .022, -.020), (.180, .008, -.050), (.300, .006, -.060), (.420, .026, -.038), (.520, .066, .020), (.610, .122, .114))], .013, lambda t: (t.cor(c1(_AC[0])), t.cor(c1(_AC[1]), t.c < .42), t.img)[-1], (-1, 0, 0), False)
# ---- elmo de caveira
def cara(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, t.n[..., 1] < -.3); t.cor(NG, (Y > 94) & (Y < 111) | (X < 862) & (Y > 90)); t.cor(NGE, (X < 862) & (Y > 112)); return t.img
cabeca(m, R, [(X0, Y0, X1, Y1, w * K) for X0, Y0, X1, Y1, w in ((836, 108, 836, 108, 0), (842, 80, 842, 132, 23), (858, 64, 858, 140, 32), (878, 62, 878, 146, 33), (895, 72, 895, 148, 27), (906, 86, 904, 144, 19), (912, 98, 908, 134, 11), (914, 112, 914, 112, 0))], cara, 3.6)
def tes(t): t.cor(CR); t.cor(CRE, (t.r > .74) | (t.c > .84)); t.cor(VI, (abs(t.c - .30) < .10) & (t.r < .5)); t.cor(TINTA, (abs(t.c - .14) < .03) & (abs(t.r - .86) < .07)); t.cor(CRE, t.c > .995); return t.img
def que(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.r > .72) | (t.c > .78)); t.cor(TINTA, abs(Y - 126 - 2.6 * abs(((a / 7) % 1) * 2 - 1) - .10 * a) < 1.1); t.cor(CRE, t.c > .995); return t.img
elmo(m, p, K, ([(0, 886, 57), (11, 885, 59), (24, 877, 64), (33, 862, 74)], [(0, 914, 76), (10, 909, 77), (27, 890, 79), (38, 866, 85)], [(0, 930, 104), (8, 922, 103), (26, 895, 97), (42, 864, 95)]), ([(0, 921, 111), (15, 915, 112), (34, 888, 109), (41, 860, 102)], [(0, 918, 134), (15, 913, 133), (31, 888, 131), (38, 862, 120)], [(0, 906, 160), (8, 903, 158), (16, 887, 151), (28, 864, 136)]), tes, que)
chi = lambda t: (t.cor(VI), t.cor(OU, (t.v > .62) | (t.u > .6)), t.img)[-1]; chifre(m, R, K, [(28, 858, 78, 12), (47, 834, 72, 13), (56, 806, 66, 11), (54, 774, 52, 7), (44, 734, 38, 0)], chi); chifre(m, R, K, [(14, 872, 66, 8), (18, 858, 50, 7), (18, 838, 32, 0)], chi, n=5); chifre(m, R, K, [(33, 868, 118, 7), (42, 846, 126, 7), (48, 826, 140, 0)], creme, n=5)
src = open(AQUI + '/079_cidraco.py', encoding='utf8').read(); exec(compile(src[src.index('FIO = (0, 0, 1)'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B_ = 20, .0165, .0066; OC, NO = rv.pousa(m, cara, 21 * K, R.p(0, 0, 105)[1], .010); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B_, GIRO, '34e47c', '443a48', '140c12', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('cidraco', OC, NO, KO, iris=[[170, 255, 196], [52, 228, 124], [16, 130, 66]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B_, GIRO, KO, 8, sobe=.0045)
CARAS = rv.caras(dict(abre=1.45, bravo=.5, pupila=.3, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(abre=1.6), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
