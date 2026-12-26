"""131 Lupunhal, refeito do zero pela ficha: lobo jovem e atletico de colar prateado em petalas, arcos de bambu atras da cabeca, manto azul de pontas sobre pano verde, saiote, grevas, dois punhais e trancado de tres flamulas; boca so em traco, sem cavidade.
Medidas lidas na ficha com regua. Do 131 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from lobo_vivo import *
_GR, _PR, _CR, _AZ, _TE, _VD, _BB = ('5c5868', '3f3b4a'), ('d2d2dc', 'a8a8b8'), ('fbdcb4', 'dcb488'), ('2546cc', '162c92'), ('2b9276', '1a6452'), ('96de6c', '5ca63e'), ('f6cc8c', 'cc9650'); cinza, prata, creme, azul, teal, verde, bamb = (dupla(*c) for c in (_GR, _PR, _CR, _AZ, _TE, _VD, _BB)); GR, GRE, CR, CRE, AZ, AZE, TE, TEE, TINTA = map(c1, (*_GR, *_CR, *_AZ, *_TE, '120e16'))
R = Regua(.00144, 770, 730); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Lupunhal', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 765, 420), p(0, 765, 360), p(0, 778, 190), p(92, 778, 240), p(146, 790, 335), p(196, 778, 412), p(50, 762, 440), p(82, 788, 555), p(102, 795, 668))
m.osso('orelha', 'cabeca', p(36, 775, 102), True); m.osso('manto', 'tronco', p(56, 785, 208), True); m.osso('saia', 'quadril', p(44, 768, 372), True); m.osso('pano', 'quadril', p(0, 704, 372)); m.osso('espada', 'mao_D', p(-203, 772, 438)); m.osso('adaga', 'mao_E', p(203, 772, 438))
# ---- corpo
def corpo_(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(GR); t.cor(GRE, (t.n[..., 1] < -.25) | (Y < 214)); f = R.X(t.z) < 760; t.cor(GRE, f & (Y > 296) & (Y < 348) & ((a < 1.6) | ((abs(((Y - 296) / 17) % 1 - .5) < .07) & (a < 26)))); return t.img
tronco_(m, R, [(478, 768, 768, 0), (460, 812, 716, 34), (430, 824, 704, 54), (395, 822, 704, 55), (358, 814, 708, 49), (325, 814, 706, 50), (290, 824, 698, 62), (258, 836, 692, 80), (232, 834, 700, 74), (212, 820, 716, 46), (190, 814, 726, 34), (170, 812, 732, 30)], (400, 350), corpo_)
# ---- gola verde, peitoral azul, colar de bambu
for s, q in ((1, ((206, 0), (220, 9), (238, 20))),): chapa(m, 'tronco', [[V(*p((36 + e) * np.sin(g), 768 - (46 + e) * np.cos(g), Y + e * .6 * max(0, np.cos(g)) ** 3)) for g in np.radians(np.linspace(0, 180, 9))] for Y, e in q], 6 * K, lambda t: (t.cor(TE), t.cor(TEE, ((t.c * 4) % 1 > .5) | (t.c > .995)), t.img)[-1], (1, 0, .2), True, 1.4)
def peito(t): t.cor(AZ); t.cor(AZE, t.c > .48); b = (t.r < .16) | (t.r > .78) | (t.c > .90); t.cor(CR, b); t.cor(CRE, b & (t.c > .48)); t.cor(AZE, t.c > .995); return t.img
chapa(m, 'tronco', [[p(*q) for q in l] for l in ([(0, 692, 246), (30, 697, 226), (60, 726, 212)], [(0, 682, 270), (36, 690, 252), (72, 728, 240)], [(0, 690, 304), (36, 702, 282), (70, 734, 266)])], 7 * K, peito, (0, 0, 1), True, 1.7); chapa(m, 'tronco', [[p(*q) for q in l] for l in ([(0, 834, 230), (40, 832, 230), (76, 800, 236)], [(0, 846, 280), (38, 842, 268), (78, 806, 264)], [(0, 832, 330), (30, 832, 304), (66, 806, 286)])], 7 * K, peito, (0, 0, -1), True, 1.3)
B = suave(np.array([p(*q) for q in ((60, 744, 196), (60, 704, 224), (57, 690, 256), (54, 700, 292), (66, 736, 300))]), 2); friso(m, 'tronco', B, 6.5 * K, bamb, True, 7); [aneis(m, 'tronco', B, i, 10.5 * K, verde) for i in (2, 5)]
# ---- manto de pontas: forro verde, camada azul e gola de cima
manto(m, p, K, 'manto', [[(44, 742, 214), (82, 722, 250), (106, 724, 286)], [(48, 762, 206), (120, 740, 238), (184, 744, 300)], [(50, 780, 202), (118, 780, 222), (160, 785, 268)], [(50, 792, 202), (126, 802, 222), (200, 812, 268)], [(46, 806, 204), (106, 828, 228), (142, 848, 272)], [(38, 816, 206), (86, 850, 236), (128, 884, 300)], [(20, 826, 208), (46, 860, 240), (60, 868, 278)], [(0, 828, 210), (0, 862, 244), (0, 872, 290)]], 5, *_TE, *_TE, _TE[1], .001, 1.2, None, 0)
manto(m, p, K, 'manto', [[(42, 744, 208), (82, 720, 238), (110, 722, 270)], [(48, 762, 198), (122, 736, 222), (196, 742, 274)], [(50, 780, 194), (120, 780, 206), (166, 785, 240)], [(50, 792, 194), (130, 804, 204), (216, 810, 234)], [(46, 806, 196), (108, 830, 212), (150, 852, 246)], [(38, 816, 198), (90, 856, 222), (134, 898, 262)], [(20, 826, 200), (48, 866, 228), (66, 880, 262)], [(4, 830, 202), (6, 872, 238), (8, 886, 322)]], 7, *_AZ, *_CR, _TE[1], .20, 1.6)
manto(m, p, K, 'manto', [[(40, 742, 200), (70, 724, 214), (92, 722, 236)], [(48, 764, 190), (112, 752, 186), (172, 760, 180)], [(50, 784, 186), (102, 796, 192), (128, 806, 208)], [(44, 802, 188), (96, 838, 194), (128, 876, 208)], [(26, 818, 190), (46, 856, 204), (58, 872, 224)], [(3, 826, 192), (4, 862, 212), (4, 880, 256)]], 6, *_AZ, *_CR, _TE[1], .24, 1.5)
# ---- cinto e saiote
aro(m, 'quadril', p(0, 765, 356), 57 * K, 66 * K, 8 * K, verde, 14, (0, 1, 0)); elip(m, 'quadril', p(0, 700, 357), (14 * K, 12 * K, 10 * K), verde, False, 10); aneis(m, 'quadril', [p(34, 704, 355), p(46, 716, 355), p(56, 736, 355)], 1, 13 * K, bamb)
az_ = folha_(*_AZ, *_CR, .19)
petala(m, p, K, 'saia', [(48, 776, 372, 18), (104, 780, 414, 28), (134, 784, 458, 0)], folha_(*_TE), (1, 0, 0)); petala(m, p, K, 'saia', [(28, 716, 372, 16), (56, 712, 420, 24), (62, 712, 470, 0)], folha_(*_TE), (.4, 0, 1))
petala(m, p, K, 'saia', [(34, 706, 364, 18), (66, 698, 404, 30), (76, 700, 448, 0)], az_, (.6, 0, 1)); petala(m, p, K, 'saia', [(50, 744, 362, 20), (100, 742, 388, 30), (138, 744, 414, 0)], az_, (.8, .4, .3)); petala(m, p, K, 'saia', [(46, 800, 362, 20), (92, 826, 394, 30), (122, 844, 432, 0)], az_, (.7, .2, -.7)); petala(m, p, K, 'saia', [(24, 824, 364, 18), (48, 846, 408, 28), (60, 854, 454, 0)], az_, (.4, 0, -1))
petala(m, p, K, 'pano', [(0, 698, 364, 22), (0, 684, 420, 32), (0, 674, 462, 28), (0, 664, 516, 0)], az_, (0, 0, 1), False, 6, 9, 1.4); petala(m, p, K, 'quadril', [(0, 832, 362, 24), (0, 852, 420, 33), (0, 858, 462, 28), (0, 860, 516, 0)], az_, (0, 0, -1), False, 6, 9, 1.4)
# ---- bracos, manoplas e punhais
def pelo(t): s = np.where(t.x < 0, -1, 1); t.cor(GR); t.cor(GRE, (t.n[..., 0] * s < -.35) | (t.n[..., 1] < -.5)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((74, 778, 232, 26, 32), (98, 780, 254, 30, 36), (122, 786, 290, 26, 31), (142, 790, 326, 21, 25), (156, 789, 350, 25, 28), (178, 784, 384, 19, 21), (196, 778, 412, 15, 17), (202, 775, 428, 15, 17))], (335, 410), pelo, 1.6, 12)
def aba(o, A, B, L, ang, esp, pinta, n=11):
    """Placa em volta de um osso inclinado: L = [(posicao 0..1, raio, bico para cima)]; 0 grau = frente."""
    A, B = V(*p(*A)), V(*p(*B)); w = uni(B - A); u = uni(V(0, 0, 1) - w * w[2]); v = np.cross(w, u); v = v if v[0] > 0 else -v; chapa(m, o, [[A + (B - A) * k + (v * np.sin(g) + u * np.cos(g)) * r * K - w * b * K * max(0, np.cos(g - np.radians(sum(ang) / 2))) ** 2 for g in np.radians(np.linspace(*ang, n))] for k, r, b in L], esp * K, pinta, (1, 0, .3), True, 1.5)
def ferro(t): e = t.c > .5; t.cor(AZ); t.cor(AZE, e); b = (t.r < .30 - .16 * abs(t.c - .5)) | (t.r > .74) | (t.c < .10) | (t.c > .90); t.cor(CR, b); t.cor(CRE, b & e); t.cor(TEE, t.c > .995); return t.img
aba('antebraco', (146, 790, 335), (196, 778, 412), ((-.02, 34, 46), (.24, 33, 12), (.62, 25, 0), (.86, 24, 0)), (-95, 235), 6, ferro); aneis(m, 'antebraco', [p(178, 784, 384), p(191, 780, 404), p(200, 776, 418)], 1, 21 * K, verde); punho(m, 'mao', p(203, 772, 438), K, 1.2, cinza, cinza)
for o, s in (('espada', -1), ('adaga', 1)):
    h = V(*p(s * 203, 772, 438)); q = lambda z, y=0., x=0.: tuple(h + V(x, y, z) * 1.1); m.tubo(o, [(*q(z), .0125, .0125) for z in (-.075, .062)], teal, 8, (0, 1, 0), livre=True); aneis(m, o, [q(.05), q(.066), q(.08)], 1, .026, verde, False); m.tubo(o, [(*q(z), r, r) for z, r in ((-.066, .013), (-.080, .017), (-.106, .026), (-.110, .018))], creme, 9, (0, 1, 0), livre=True)
    def lam(t): c = abs(t.c - .5); t.cor(CR); t.cor(CRE, t.c > .5); f = (c > .07) & (c < .30) & (t.r > .10) & (t.r < .80); t.cor(AZ, f); t.cor(AZE, f & (t.c > .5)); return t.img
    for e in (1, -1): chapa(m, o, [[q(z, -w), q(z, 0, .013 * e * (w > .003)), q(z, w)] for z, w in ((.076, .020), (.104, .050), (.130, .049), (.240, .029), (.350, .001))], .005, lam, (e, 0, 0), False, 1.5)
# ---- pernas
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((42, 765, 420, 36, 52), (56, 756, 456, 44, 54), (68, 758, 500, 40, 48), (80, 780, 550, 29, 34), (86, 794, 592, 31, 35), (93, 797, 636, 22, 26), (101, 796, 668, 22, 26), (104, 794, 686, 26, 30))], (555, 666), pelo, 1.5, 14)
petala(m, p, K, 'coxa', [(98, 752, 470, 1), (108, 750, 505, 26), (100, 758, 552, 1)], az_, (1, 0, .4), True, 6, 8); gr = placa_(*_AZ, *_CR, .17, .12)
meia(m, p, K, 'canela', [(80, 780, 540, 38, -30), (83, 786, 562, 43, -6), (89, 794, 606, 37, 0), (95, 797, 642, 30, 6)], (-95, 115), 6, gr, 11, 1.5); meia(m, p, K, 'canela', [(96, 797, 650, 34, -16), (102, 796, 676, 46, -4)], (-165, 165), 6, lambda t: (t.cor(CR), t.cor(CRE, (t.c > .62)), t.cor(AZ, (abs(t.c - .5) < .10) & (abs(t.r - .5) < .26)), t.cor(CRE, t.c > .995), t.img)[-1], 13); aneis(m, 'canela', [p(93, 796, 632), p(96, 797, 648), p(99, 797, 660)], 1, 32 * K, verde)
patas(m, p, K, 122, 832, 668, 672, 730, 52, cinza, creme)
# ---- cabeca
OV, KO = [], .112
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(GR); t.cor(GRE, (t.n[..., 1] < -.45)); mz = (Y > np.interp(X, [678, 694, 712, 734, 760, 790], [154, 154, 152, 152, 160, 176])); t.cor(CR, mz); t.cor(CRE, mz & (t.n[..., 1] < -.45))
    t.cor(CR, (X < 768) & poli(a, Y, [(2, 141), (9, 131), (24, 123), (40, 110), (52, 108), (40, 99), (24, 106), (11, 113), (4, 101), (1.5, 108)])); t.cor(TINTA, (X < 752) & poli(a, Y, [(11, 135), (24, 127), (40, 116), (38, 122), (25, 131), (13, 139)]) & (a > 10)); olho_solto(t, OV, KO, '3fae74', '120e16'); t.cor(TINTA, (X < 716) & (abs(Y - np.interp(X, [684, 694, 716], [160, 164, 161])) < 1.1)); return t.img
cabeca(m, R, [(X0, Y0, X1, Y1, w * K) for X0, Y0, X1, Y1, w in ((838, 138, 838, 138, 0), (828, 106, 830, 182, 34), (802, 92, 806, 194, 48), (772, 91, 776, 196, 52), (748, 101, 752, 191, 48), (730, 114, 735, 183, 38), (715, 128, 719, 178, 26), (702, 136, 705, 175, 18.5), (690, 141, 692, 172, 13.5), (681, 146, 684, 164, 8.5), (677, 154, 677, 154, 0))], cara, 3.6)
elip(m, 'cabeca', p(0, 683, 149), (8.5 * K, 7 * K, 7.5 * K), lambda t: t.cor(TINTA).img, False, 9)
orelha(m, R, (36 * K, 776, 108), (36 * K, 772, 28), 27 * K, GR, GRE, CR, (.35, 0, 1))
for c, q in ((prata, [(42, 752, 122, 10), (62, 776, 112, 15), (80, 808, 102, 0)]), (prata, [(44, 746, 138, 11), (78, 772, 134, 17), (106, 812, 130, 0)]), (prata, [(42, 742, 152, 11), (78, 764, 158, 18), (108, 800, 164, 0)]), (cinza, [(38, 800, 130, 20), (62, 840, 132, 20), (76, 892, 144, 0)]), (cinza, [(34, 804, 160, 22), (54, 846, 172, 22), (62, 912, 194, 0)]), (cinza, [(16, 806, 178, 22), (24, 842, 200, 20), (28, 882, 236, 0)]), (cinza, [(20, 800, 100, 14), (26, 822, 78, 12), (30, 850, 44, 0)])): mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], c, .42 if c is prata else .55, True)
for q in ([(30, 758, 158, 7, 5), (52, 752, 172, 15, 7), (72, 760, 187, 12, 6), (88, 780, 202, 0, 0)], [(26, 756, 166, 7, 5), (40, 748, 184, 14, 7), (47, 752, 202, 10, 5), (50, 764, 222, 0, 0)]): m.tubo('cabeca', [(*p(a, X, Y), r * K, s * K) for a, X, Y, r, s in q], prata, 8, (0, 0, 1), True, 1.2, tampa=False)
for q in ([(0, 772, 96, 9), (0, 790, 80, 9), (0, 816, 66, 0)], [(0, 816, 130, 26), (0, 860, 140, 22), (0, 900, 168, 0)]): mecha(m, 'cabeca', R, q, cinza, .7, False)
# ---- arcos de bambu
A = suave(np.array([p(*q) for q in ((0, 896, 66), (58, 888, 60), (108, 900, 64), (157, 912, 86), (138, 896, 116), (104, 868, 138), (66, 842, 148))]), 2); N = len(A); friso(m, 'cabeca', [*A[::-1], *[q * V(-1, 1, 1) for q in A[1:]]], 5.5 * K, bamb, False, 7)
[aneis(m, 'cabeca', A, i, 11 * K, c) for i, c in ((2, verde), (6, bamb), (10, verde))]; chapa(m, 'cabeca', [[A[4], (A[4] + A[8]) / 2 + V(.012, 0, 0), A[8]], [A[6] - V(.004, 0, 0), A[6] - V(.005, .002, 0), A[6] - V(.004, .004, 0)]], 4 * K, lambda t: (t.cor(CR), t.cor(CRE, t.c > .5), t.img)[-1], (0, 0, 1), True, 1.1)
# ---- trancado e flamulas
T = [p(*q) for q in ((36, 828, 360), (76, 850, 382), (106, 874, 414), (124, 890, 446))]; rabo_(m, T, 12 * K, teal); bola(m, 'cauda2', T[-1], 13 * K, bamb, n=9)
for q, L, g, d in (((142, 900, 462), 104, 86, 34), ((132, 896, 494), 104, 82, 14), ((116, 888, 520), 104, 78, -6)): q = p(*q); friso(m, 'cauda2', [T[-1], q], 4 * K, verde, False, 6); bola(m, 'cauda2', q, 9 * K, verde, n=8); flama(m, 'cauda2', V(*q) - V(0, 6 * K, 0), L * K, 26 * K, g, *(_GR[1], _CR[0]), '120e16', d)
src = open(AQUI + '/131_lupunhal.py', encoding='utf8').read(); exec(compile(src[src.index('FIO = (0, 0, 1)'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 28 * K, R.p(0, 0, 137)[1], .010); OV[1] = uni(OV[1] * V(1, .4, 1))
MED = rv.medidas('lupunhal', OV[0], OV[1], KO, iris=[[150, 240, 180], [63, 174, 116], [16, 84, 58]], longe=4.4); MED['olho'] = plano(OV, 24)
CARAS = rv.caras(dict(abre=.95, bravo=.8, pupila=.6, boca=0, sorriso=0), animado=dict(abre=1.25, bravo=.35, pupila=.75), bravo=dict(bravo=1.25), assustado=dict(abre=1.4, pupila=.4), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
