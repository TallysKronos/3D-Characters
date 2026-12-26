"""184 Riscarion, refeito do zero pela ficha: cavaleiro roedor adulto de elmo de viseira, orelhas de papel dobrado, gola alta, peitoral em V, ombreira de um lado e meia capa em asa do outro, saiote de folhas, balista e duas rabiolas; boca so em traco, sem cavidade.
Medidas lidas na ficha com regua. Do 184 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from medidas import *
from guerreiro_vivo import *
_NG, _CR, _OU, _VD, _LI, _UV = ('4a4550', '302c36'), ('fde2c2', 'd8b48e'), ('f0a83c', 'b87420'), ('3c8452', '265c3a'), ('a4e41c', '6cac10'), ('58387c', '3a2458'); negro, creme, ouro, verde, lima, uva = (dupla(*c) for c in (_NG, _CR, _OU, _VD, _LI, _UV)); NG, NGE, CR, CRE, OU, OUE, VD, VDE, LI, LIE, UV, UVE, TINTA = map(c1, (*_NG, *_CR, *_OU, *_VD, *_LI, *_UV, '100c14'))
R = Regua(.0015, 790, 714); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Riscarion', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 786, 400), p(0, 785, 348), p(0, 788, 210), p(66, 796, 284), p(112, 806, 356), p(136, 806, 428), p(40, 784, 412), p(74, 790, 536), p(101, 804, 628))
m.osso('capa', 'tronco', p(66, 800, 272)); m.osso('balista', 'mao_D', p(-142, 796, 470))
# ---- corpo
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(NG); t.cor(NGE, (t.n[..., 1] < -.25)); f = X < 786; t.cor(CR, f & poli(a, Y, [(-1, 318), (14, 318), (9, 340), (-1, 352)])); t.cor(LI, f & poli(a, Y, [(18, 316), (25, 316), (31, 340), (26, 344)])); t.cor(CR, f & poli(a, Y, [(25, 312), (31, 312), (37, 338), (32, 341)])); return t.img
tronco_(m, R, [(470, 784, 784, 0), (452, 812, 760, 24), (425, 826, 744, 44), (392, 826, 742, 48), (362, 820, 748, 43), (335, 822, 748, 40), (305, 832, 738, 52), (275, 834, 738, 60), (252, 828, 752, 46), (232, 820, 762, 30), (195, 816, 764, 27)], (385, 342), corpo_, 1.7)
# ---- gola alta em dois aneis
def gola(t): t.cor(NG); t.cor(NGE, t.c > .5); b = (t.r < .13) | (abs(t.r - .52) < .055) | (t.r > .93); t.cor(OU, b); t.cor(OUE, b & (t.c > .5)); t.cor(NGE, t.c > .995); return t.img
chapa(m, 'tronco', [[V(*p(r * np.sin(g), 790 - r * 1.02 * np.cos(g) - 3 * np.cos(g), Y + b * max(0, np.cos(g)) ** 2 - 12 * max(0, -np.cos(g)))) for g in np.radians(np.linspace(0, 180, 11))] for Y, r, b in ((204, 44, 16), (222, 43, 22), (240, 47, 28), (262, 56, 18))], 6 * K, gola, (1, .1, .2), True, 1.6)
# ---- peitoral em V
def pei(t): a = abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.r > .56) | (t.c > .72)); t.cor(NG, abs(t.r - .56) < .022); t.cor(LI, (abs(t.c - .66) < .06) & (t.r < .42)); t.cor(CRE, t.c > .995); return t.img
for s, X in ((1, lambda x: x), (-1, lambda x: 1572 - x)): chapa(m, 'tronco', [[p(a, X(x), y) for a, x, y in l] for l in ([(0, 738, 270), (32, 742, 258), (62, 770, 254)], [(0, 718, 292), (36, 726, 282), (70, 768, 276)], [(0, 726, 316), (32, 732, 304), (62, 768, 294)], [(0, 738, 334), (20, 742, 320), (44, 766, 306)])], 7 * K, pei, (0, 0, s), True, 1.7)
# ---- cinto e saiote de folhas
for y in (354, 374): aro(m, 'quadril', p(0, 785, y), 48 * K, 45 * K, 4.4 * K, ouro, 14, (0, 1, 0))
aro(m, 'quadril', p(0, 785, 364), 45 * K, 42 * K, 9 * K, uva, 14, (0, 1, 0)); m.tubo('quadril', [(*p(0, 744, 364), 19 * K, 17 * K), (*p(0, 733, 364), 19 * K, 17 * K), (*p(0, 730, 364), 12 * K, 10 * K)], ouro, 6, (1, 0, 0)); m.tubo('quadril', [(*p(0, 732, 364), 11 * K, 9 * K), (*p(0, 727, 364), 8 * K, 6 * K)], negro, 6, (1, 0, 0))
fo = folha_(*_VD, *_CR, .17); uv = folha_(*_UV)
for L, o in (([(8, 742, 380, 12), (22, 724, 430, 20), (26, 716, 482, 0)], (.1, 0, 1)), ([(50, 790, 380, 16), (82, 790, 420, 24), (94, 792, 462, 0)], (1, 0, 0)), ([(12, 828, 380, 14), (28, 850, 430, 22), (32, 862, 484, 0)], (.1, 0, -1))): petala(m, p, K, 'quadril', L, uv, o, True, 4, 4)
for L, o in (([(26, 740, 372, 16), (54, 716, 414, 27), (66, 706, 474, 0)], (.35, 0, 1)), ([(40, 756, 370, 18), (82, 742, 404, 28), (106, 734, 452, 0)], (.7, 0, .7)), ([(46, 800, 370, 18), (88, 812, 406, 30), (112, 822, 462, 0)], (.9, 0, -.4)), ([(28, 824, 370, 18), (58, 846, 414, 30), (76, 866, 482, 0)], (.4, 0, -1))): petala(m, p, K, 'quadril', L, fo, o, True, 5, 9, 1.4)
petala(m, p, K, 'quadril', [(0, 832, 376, 16), (0, 852, 440, 24), (0, 862, 514, 0)], fo, (0, 0, -1), False, 5, 9, 1.4)
no(m, 'quadril', p(0, 726, 398), 11 * K, ouro, (0, 0, 1), False, 8); [friso(m, 'quadril', [p(4 * s, 726, 404), p(8 * s, 716, 440), p(9 * s, 712, 476)], 4.4 * K, ouro, False, 5) for s in (1, -1)]
# ---- bracos
def pele(t): Y = R.Y(t.y); t.cor(NG); t.cor(NGE, volta(t, 240) > .4); q = (Y > 368) & (Y < 414) & (volta(t, 55) > .93); t.cor(LI, q); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((54, 796, 272, 22, 26), (72, 797, 290, 25, 28), (94, 802, 322, 20, 23), (110, 806, 352, 17, 20), (120, 807, 378, 21, 23), (130, 806, 408, 17, 18), (137, 805, 430, 13, 14), (139, 804, 444, 13, 15))], (356, 428), pele, 1.5, 11)
def cot(t): t.cor(CR); t.cor(CRE, t.c > .55); t.cor(NGE, t.c > .995); return t.img
cano(m, p, K, 'antebraco', (108, 805, 340), (124, 807, 390), ((.0, 23, 12), (.25, 25, 0), (.50, 23, -16)), (-80, 210), 6, cot); aneis(m, 'antebraco', [p(131, 806, 410), p(136, 805, 424), p(140, 804, 438)], 1, 20 * K, creme); dedos(m, p(141, 803, 446), K, 1.02, 1, negro, negro, creme, True)
# ---- pernas
def per(t): Y = R.Y(t.y); t.cor(NG); t.cor(NGE, volta(t, 240) > .4); q = (Y > 552) & (Y < 612); t.cor(OU, q & (volta(t, 20) > .975)); t.cor(LI, q & (volta(t, 48) > .955)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((36, 784, 412, 32, 42), (50, 776, 446, 37, 44), (58, 774, 486, 31, 37), (70, 786, 528, 24, 28), (80, 794, 560, 26, 29), (92, 802, 600, 18, 20), (100, 805, 630, 18, 20), (106, 802, 652, 24, 26))], (536, 628), per, 1.6, 12)
jo = lambda t: (t.cor(CR), t.cor(CRE, t.c > .55), t.cor(NGE, t.c > .995), t.img)[-1]
meia(m, p, K, 'canela', [(70, 787, 516, 28, -16), (75, 789, 538, 31, 8), (82, 795, 556, 27, 26)], (-92, 98), 6, jo); aneis(m, 'canela', [p(98, 804, 608), p(101, 805, 622), p(104, 804, 636)], 1, 27 * K, ouro); meia(m, p, K, 'pe', [(106, 802, 640, 29, -4), (112, 798, 666, 40, 12)], (-115, 120), 6, jo)
patas(m, p, K, 128, 832, 694, 648, 714, 48, negro, creme)
# ---- ombreira (lado -X) e meia capa em asa (lado +X)
def omb(t): t.cor(VD); t.cor(VDE, t.c > .5); t.cor(OU, (t.r > .55) & (t.r < .66)); t.cor(CR, t.r >= .66); t.cor(CRE, (t.r >= .66) & (t.c > .5)); t.cor(NGE, t.c > .995); return t.img
chapa(m, 'braco_D', [[p(-a, X, Y) for a, X, Y in l] for l in ([(38, 756, 262), (46, 768, 238), (52, 800, 228), (46, 832, 238), (38, 842, 262)], [(72, 752, 262), (82, 766, 230), (88, 800, 214), (82, 836, 230), (72, 848, 262)], [(98, 752, 278), (110, 766, 250), (120, 800, 238), (110, 836, 250), (98, 848, 278)], [(106, 756, 302), (122, 770, 278), (138, 800, 262), (122, 830, 278), (106, 844, 302)])], 6 * K, omb, (-.6, 1, 0), False, 1.7)
chapa(m, 'braco_E', [[p(*q) for q in l] for l in ([(42, 764, 262), (50, 780, 248), (52, 806, 246)], [(74, 758, 276), (86, 778, 256), (88, 810, 256)], [(88, 764, 306), (102, 782, 290), (106, 812, 288)])], 6 * K, lambda t: (t.cor(VD), t.cor(VDE, t.c > .5), t.cor(CR, t.r > .80), t.img)[-1], (.6, 1, .3), False, 1.4)
def cap(t): t.cor(VD); t.cor(VDE, (t.c * 2) % 1 > .5); t.cor(VDE, t.c > .995); return t.img
Z0 = (62, 790, 266); chapa(m, 'capa', [[p(*(np.array(Z0) * (1 - k) + np.array(q) * k + np.array((0, 0, -10 * np.sin(np.pi * k) * f)))) for q, f in (((198, 978, 212), 1.6), ((146, 912, 262), 1), ((160, 930, 308), .8), ((112, 872, 296), .4), ((128, 890, 356), 0))] for k in (0, .3, .62, .85, 1)], 5 * K, cap, (.7, 0, .5), False, 1.6)
friso(m, 'capa', [p(*(np.array(Z0) * (1 - k) + np.array((198, 978, 212)) * k + np.array((0, 0, -16 * np.sin(np.pi * k))))) for k in (0, .3, .62, .85, 1)], 4 * K, negro, False, 5, ponta=True)
for s, a in ((1, 62), (-1, 62)): no(m, 'tronco', p(s * a, 748, 274), 13 * K, ouro, (0, 0, 1), False, 8); [friso(m, 'tronco', [p(s * (a + d), 744, 282), p(s * (a + d * 1.6 + 2), 736, 304), p(s * (a + d * 2 + 4), 734, 330)], 4 * K, ouro, False, 5) for d in (-4, 5)]
aro(m, 'tronco', p(0, 852, 268), 11 * K, 11 * K, 4 * K, ouro, 10, (0, 0, 1))
# ---- elmo de roedor
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(NG); t.cor(NGE, (t.n[..., 1] < -.3) | ((X > 806) & (Y > 150))); t.cor(LI, (abs(X - 800 - .35 * (Y - 150)) < 4) & (Y > 126) & (Y < 192)); t.cor(LI, (abs(Y - 172 - .16 * (X - 780)) < 3) & (X > 772) & (X < 806)); return t.img
cabeca(m, R, [(X0, Y0, X1, Y1, w * K) for X0, Y0, X1, Y1, w in ((840, 160, 840, 160, 0), (832, 128, 832, 204, 30), (814, 112, 814, 210, 40), (790, 112, 790, 208, 42), (766, 122, 768, 206, 38), (746, 137, 748, 204, 31), (730, 154, 732, 202, 23), (719, 170, 721, 198, 14), (714, 182, 714, 182, 0))], cara, 3.4)
def tes(t): t.cor(CR); t.cor(CRE, t.r > .72); t.cor(NG, (t.r < .34 - .10 * t.c) | (t.c > .90)); t.cor(NGE, t.c > .995); return t.img
chapa(m, 'cabeca', [[p(*q) for q in l] for l in ([(0, 738, 136), (15, 748, 130), (31, 772, 118), (43, 806, 112)], [(0, 720, 156), (17, 731, 148), (36, 760, 136), (47, 804, 126)], [(0, 706, 178), (17, 720, 168), (38, 752, 156), (48, 800, 140)])], 5 * K, tes, (.3, .3, 1), True, 2.)
def man(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.r > .78) | (t.c > .80)); t.cor(TINTA, (X < 748) & (Y > 190) & (Y < 204) & ((abs(a - 5) < 1.1) | (abs(a - 12) < 1.1) | (abs(a - 19) < 1.1))); t.cor(NGE, poli(X, Y, [(760, 194), (778, 186), (774, 198)])); t.cor(NGE, t.c > .995); return t.img
chapa(m, 'cabeca', [[p(*q) for q in l] for l in ([(0, 707, 182), (16, 714, 181), (34, 744, 178), (44, 786, 172)], [(0, 706, 194), (17, 713, 194), (33, 744, 194), (43, 784, 192)], [(0, 714, 210), (14, 720, 211), (26, 746, 212), (33, 774, 206)])], 5 * K, man, (.3, -.1, 1), True, 2.4)
def ore(t): t.cor(CR); t.cor(CRE, t.r < .20); t.cor(NG, t.c > .60); t.cor(NGE, t.c > .85); return t.img
lamina(m, 'cabeca', [(*p(30, 806, 142), 15 * K), (*p(46, 838, 130), 24 * K), (*p(60, 868, 116), 20 * K), (*p(84, 916, 78), .001)], 7 * K, ore, (.75, .35, .8), 9 * K, True, 1.8)
def cri(t): t.cor(VD); t.cor(LI, t.n[..., 0] < -.2) if 0 else t.cor(VDE, t.n[..., 0] > .1); t.cor(NG, t.v > .80); return t.img
m.tubo('cabeca', [(*p(0, 782, 124), 9 * K, 13 * K), (*p(0, 792, 92), 15 * K, 25 * K), (*p(0, 820, 36), 0, 0)], cri, 4, (0, 0, 1), tampa=False); [m.tubo('cabeca', [(*p(a, 806, 120), 8 * K, 9 * K), (*p(a * 1.6, 820, 96), 8 * K, 11 * K), (*p(a * 1.9, 842, 62), 0, 0)], negro, 4, (0, 0, 1), tampa=False, livre=True) for a in (9, -9)]
# ---- balista: coronha, trilho, arco creme de gomos enrolados, cordas verdes e virote
O, D = V(*p(-142, 796, 474)), uni(V(-.045, -1, .02)); U = uni(V(1, 0, 0) - D * D[0]); W_ = np.cross(D, U); W_ = W_ if W_[2] > 0 else -W_; Bz = 1.28; B = lambda d, u=0., w=0.: O + (D * d + U * u + W_ * w) * Bz; pc = lambda P, r, c, n=6: friso(m, 'balista', P, r * Bz, c, False, n); tb = lambda L, c, n: m.tubo('balista', [(*B(*q[:3]), q[3] * Bz, q[4] * Bz) for q in L], c, n, tuple(W_), livre=True)
tb([(-.090, 0, 0, .014, .014), (-.082, 0, 0, .021, .021), (-.034, 0, 0, .021, .021), (-.026, 0, 0, .012, .012)], verde, 9); tb([(-.030, 0, 0, .012, .012), (-.020, 0, 0, .017, .017), (.200, 0, 0, .017, .018), (.224, 0, 0, .012, .013)], negro, 6); tb([(-.020, 0, .018, .006, .005), (.0, 0, .022, .010, .007), (.150, 0, .024, .009, .007), (.166, 0, .024, .004, .004)], lima, 5)
[tb([(d - .009, 0, 0, r, r), (d + .009, 0, 0, r, r)], ouro, 9) for d, r in ((-.090, .023), (-.034, .023), (.060, .021), (.190, .022))]
ar = suave(np.array([(.052, .012), (.030, .046), (.046, .084), (.086, .122), (.124, .152), (.120, .178), (.088, .184)]), 2)
for s in (1, -1): pc([B(d, s * u) for d, u in ar], .0125, creme, 7); [no(m, 'balista', tuple(B(.050 + .0125 * k, s * (.088 + .0118 * k))), .0190 * Bz, uva, tuple(uni(D * .6 + U * .75 * s)), False, 8) for k in range(5)]; no(m, 'balista', tuple(B(.090, s * .182)), .018 * Bz, ouro, tuple(D), False, 7); no(m, 'balista', tuple(B(.034, s * .054)), .018 * Bz, ouro, tuple(U), False, 7); pc([B(.090, s * .182, .006), B(-.010, s * .008, .020)], .0036, verde, 5)
tb([(.196, 0, .006, .008, .008), (.250, 0, .006, .008, .008), (.254, 0, .006, .026, .012), (.322, 0, .006, 0, 0)], lima, 4); tb([(.030, 0, .034, .001, .001), (.050, 0, .032, .018, .005), (.082, 0, .030, 0, 0)], lima, 4)
# ---- duas rabiolas listradas com folha facetada
def fai(t): t.cor(NG); t.cor(NGE, t.n[..., 1] < -.3); t.cor(CR, (t.u > .55) & (t.u < .95)); t.cor(CRE, (t.u > .82) & (t.u < .95)); return t.img
def rab_(nome, pai, P, ks, r):
    Q = np.array(suave([(*p(*q), x * K) for q, x in zip(P, r)], 2)); T_ = uni(np.gradient(Q[:, :3], axis=0))
    for i, (a, b) in enumerate(zip(ks, ks[1:])): a, b = 2 * a, 2 * b; m.osso(f'{nome}{i + 1}', pai if i == 0 else f'{nome}{i}', Q[a][:3]); m.tubo(f'{nome}{i + 1}', [(*q[:3], q[3], q[3] * .75) for q in Q[a:b + 1]], fai, 8, (0, 1, 0), tampa=False, livre=True, tang=list(T_[a:b + 1]))
    return Q[-1][:3], T_[-1]
rab_('cauda', 'quadril', [(-20, 822, 392), (-62, 852, 414), (-112, 876, 412), (-142, 888, 388), (-158, 894, 358)], (0, 2, 4), (12, 13, 13, 12, 10)); q0 = p(-158, 894, 358); bola(m, 'cauda2', q0, 13 * K, creme, n=9)
f1 = rab_('fita', 'cauda2', [(-158, 894, 358), (-176, 910, 316), (-226, 936, 300), (-280, 958, 284), (-306, 966, 246), (-286, 960, 216), (-252, 950, 208)], (0, 3, 6), (9, 15, 16, 16, 14, 11, 8)); f2 = rab_('fitab', 'cauda2', [(-158, 894, 358), (-200, 914, 340), (-242, 930, 352), (-262, 936, 398)], (0, 3), (9, 14, 13, 8))
def gema(o, a, d, k, r): a, d = V(*a), uni(V(*d)); bola(m, o, tuple(a), 12 * K, creme, n=9); m.tubo(o, [(*(a + d * .012), .006, .005), (*(a + d * k * .40), r, r * .55), (*(a + d * k), 0, 0)], lambda t: (t.cor(VD), t.cor(VDE, t.n[..., 1] < -.1), t.img)[-1], 4, tuple(uni(np.cross(d, V(.2, .3, 1)))), tampa=False, livre=True)
gema('fita2', f1[0], (.94, .22, .12), .150, .036); gema('fitab1', f2[0], (.10, -1, .05), .135, .032)
src = open(AQUI + '/184_riscarion.py', encoding='utf8').read(); exec(compile(src[src.index('bal = lambda pose'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B_ = 24, .0240, .0095; OC, NO = rv.pousa(m, cara, 25 * K, R.p(0, 0, 171)[1], .010); NO = uni(NO * V(1, .45, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B_, GIRO, 'b4f024', '4a4550', '100c14', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('riscarion', OC, NO, KO, iris=[[226, 255, 120], [172, 236, 36], [92, 150, 16]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B_, GIRO, KO, 8, sobe=.0045)
CARAS = rv.caras(dict(abre=1.45, bravo=.45, pupila=.35, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(abre=1.5), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
