"""055 Bradamara, refeita do zero pela ficha: guardia larga de martelo, cabeca pequena de caveira de dragao, casaca roxa de faixa de ouro em Z, ombreiras de dragao dourado, manoplas listradas enormes, saia em asa de varetas e cauda trancada com leque; boca so em traco, sem cavidade.
Medidas lidas na ficha com regua. Do 055 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from general_vivo import *
_RX, _CR, _OU, _LI, _VD = ('55266a', '331442'), ('fbdcb2', 'd2a880'), ('f5b83c', 'c07c20'), ('c088dc', '9460b4'), ('a4d29e', '74a474'); roxo, creme, ouro, lilas, verde = (dupla(*c) for c in (_RX, _CR, _OU, _LI, _VD)); RX, RXE, CR, CRE, OU, OUE, LI, LIE, VD, VDE, TINTA = map(c1, (*_RX, *_CR, *_OU, *_LI, *_VD, '160a1c'))
R = ReguaD(.00182, 690, 588); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Bradamara', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 690, 335), p(0, 690, 265), p(0, 716, 98), p(92, 690, 138), p(126, 690, 212), p(180, 697, 322), p(50, 690, 345), p(88, 690, 418), p(102, 684, 522))
m.osso('saia', 'quadril', p(42, 690, 265), True); m.osso('pano', 'quadril', p(0, 742, 266)); m.osso('martelo', 'mao_D', p(-182, 700, 346))
# ---- corpo e casaca de faixa em Z
def corpo_(t): Y = R.Y(t.y); t.cor(RX); t.cor(RXE, t.n[..., 1] < -.25); q = Y < 138; t.cor(CR, q); t.cor(CRE, q & (t.n[..., 2] < -.2)); t.cor(RXE, Y < 100); return t.img
tronco_(m, R, [(410, 690, 690, 0), (392, 660, 720, 34), (355, 645, 738, 62), (305, 640, 745, 66), (262, 650, 735, 52), (228, 655, 740, 41), (195, 648, 764, 60), (160, 642, 780, 76), (130, 645, 766, 68), (108, 665, 750, 42), (90, 690, 745, 27), (70, 698, 740, 21)], (320, 262), corpo_, 1.4)
def cas(t):
    a, Y = t.x / K, R.Y(t.y); t.cor(RX); t.cor(RXE, (t.r > .68) | (abs(a) > 62)); c = np.interp(Y, [112, 152, 214, 244], [-16, 24, -30, -34]); t.cor(OU, abs(a - c) < 7); t.cor(OUE, (abs(a - c) < 7) & (t.r > .68)); t.cor(OU, t.r < .07); t.cor(RXE, t.c > .995); return t.img
B_ = [[(0, 766, 124), (34, 758, 116), (66, 722, 122)], [(0, 792, 156), (40, 788, 150), (80, 722, 152)], [(0, 786, 182), (40, 784, 182), (76, 722, 184)], [(0, 762, 208), (30, 756, 208), (58, 716, 206)], [(0, 750, 244), (26, 744, 242), (46, 712, 240)]]; chapa(m, 'tronco', [[p(*q) for q in inteiro] for inteiro in ([(-a, X, Y) for a, X, Y in l[:0:-1]] + l for l in B_)], 7 * K, cas, (0, 0, 1), False, 2.)
grade(m, p, K, 'tronco', ([(0, 646, 118), (44, 648, 120), (76, 676, 132)], [(0, 632, 165), (48, 636, 165), (84, 676, 165)], [(0, 648, 246), (28, 650, 240), (46, 672, 232)]), lambda t: (t.cor(RX), t.cor(RXE, t.c > .6), t.cor(CR, (t.r < .12) | (abs(t.c - .30 + .16 * t.r) < .05)), t.cor(RXE, t.c > .995), t.img)[-1], (0, 0, -1), dens=1.3)
gola(m, p, K, 718, 1, ((74, 33, 33, 8), (94, 41, 40, 18), (118, 62, 54, 22)), borda(*_RX, *_OU, .12, 0, .14))
friso(m, 'quadril', [p(0, 748, 250), p(34, 744, 246), p(58, 716, 252), p(56, 670, 254), p(28, 646, 254), p(0, 642, 254)], 9 * K, creme, True, 7); friso(m, 'quadril', [p(0, 752, 262), p(36, 748, 260), p(62, 716, 268), p(60, 670, 270), p(28, 640, 268), p(0, 636, 268)], 7 * K, ouro, True, 6); no_laco(m, 'quadril', p(0, 758, 256), 24 * K, 7 * K, ouro, (0, 0, 1), 4); no_laco(m, 'quadril', p(0, 634, 256), 24 * K, 7 * K, ouro, (0, 0, -1), 4)
# ---- ombreiras: dragao dourado sobre aba creme
chapa(m, 'braco', cupula(p(112, 690, 150), (66 * K, 58 * K, 66 * K), (-30, 98), (-84, 84), 6, 9, .18, .020), 7 * K, borda(*_CR, *_CR, .10, som=.66, eixo='r'), (.6, 1, 0), True, 1.2); fera(m, 'braco', p(118, 692, 114), (-.62, -.28, .72), 1.16 * K, *_OU, '160a1c', 'fff2c4')
for L in ([(118, 676, 84, 13), (140, 650, 62, 14), (166, 620, 52, 0)], [(140, 682, 98, 14), (170, 660, 84, 14), (196, 632, 84, 0)], [(152, 688, 122, 14), (184, 668, 114, 13), (208, 644, 122, 0)], [(152, 690, 146, 12), (182, 676, 146, 12), (206, 656, 164, 0)]): petala(m, p, K, 'braco', L, folha_(*_OU), (.2, .6, .9), True, 6, 9)
# ---- bracos e manoplas listradas
def pele(t): s = volta(t, 235) > .4; t.cor(VD); t.cor(VDE, s | (abs(((R.Y(t.y) - 150) / 13) % 1 - .5) < .05)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((80, 690, 134, 38, 42), (104, 690, 162, 44, 48), (120, 690, 194, 38, 42), (126, 690, 212, 33, 37), (140, 691, 240, 42, 44), (160, 694, 284, 34, 36), (178, 697, 320, 25, 28), (181, 698, 334, 25, 28))], (212, 322), pele, 1.4, 12)
def man(t): e = t.c > .60; v = t.r; q = (v < .16) | ((v > .42) & (v < .58)) | (v > .84); t.cor(RX); t.cor(RXE, e); t.cor(CR, q); t.cor(CRE, q & e); t.cor(RXE, t.c > .995); return t.img
cano(m, p, K, 'antebraco', (126, 690, 212), (180, 697, 322), ((-.06, 45, 6), (.10, 55, 4), (.34, 59, 2), (.60, 52, 0), (.84, 40, 0), (1.0, 38, 0)), (-174, 174), 7, man, 15, 1.4); [fecha(m, p(s * 182, 700, 346), K, 1.55, s, creme, creme) for s in (1, -1)]
# ---- saia em asa: pano de ponta, abas e as duas asas de vareta
vo = folha_(*_RX, *_OU, .17)
petala(m, p, K, 'pano', [(0, 750, 264, 27), (0, 768, 340, 40), (0, 772, 420, 33), (0, 758, 505, 0)], vo, (0, 0, 1), False, 6, 10, 1.6)
for L, o in (([(36, 740, 266, 18), (58, 758, 340, 30), (70, 758, 408, 22), (76, 750, 456, 0)], (.4, 0, 1)), ([(34, 646, 268, 30), (62, 626, 340, 46), (86, 608, 400, 32), (96, 600, 450, 0)], (.4, 0, -1)), ([(60, 690, 266, 34), (92, 690, 330, 42), (106, 690, 396, 0)], (1, 0, 0))): petala(m, p, K, 'saia', L, vo, o, True, 6, 9, 1.4)
E1 = [(38, 716, 250), (96, 712, 290), (148, 700, 356), (180, 684, 436), (196, 668, 514)]; E0 = [(32, 726, 272), (68, 742, 334), (108, 738, 402), (152, 712, 462), (193, 670, 511)]; E1, E0 = np.array(suave(np.array(E1, float), 2)), np.array(suave(np.array(E0, float), 2))
def aw(t): t.cor(RX); t.cor(RXE, t.c < .5); t.cor(RXE, t.c > .995); return t.img
chapa(m, 'saia', [[p(*(b * (1 - k) + a * k + np.array((6, 4, 0)) * np.sin(np.pi * k))) for k in (0, .5, 1)] for a, b in zip(E1, E0)], 5 * K, aw, (.5, .2, 1), True, 1.3); friso(m, 'saia', [p(*q) for q in E1], 6.5 * K, ouro, True, 6); friso(m, 'saia', [p(*q) for q in E0], 4.5 * K, ouro, True, 5); [no(m, 'saia', p(*E1[i]), 10 * K, ouro, (.5, -.7, 0), True, 8) for i in (3, 7)]; m.tubo('saia', [(*p(*E1[-1]), 7 * K, 7 * K), (*p(200, 660, 542), 0, 0)], ouro, 6, (0, 0, 1), True, tampa=False)
# ---- pernas
def coxa(t):
    Y = R.Y(t.y); s = volta(t, 240) > .45; t.cor(VD); t.cor(VDE, s); q = (Y > 352) & (volta(t, 40) > .30); t.cor(CR, q); t.cor(CRE, q & (volta(t, 110) > .8)); q = Y > 408; t.cor(RX, q); t.cor(RXE, q & s); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((50, 690, 335, 50, 54), (66, 690, 368, 51, 55), (80, 690, 402, 41, 46), (88, 690, 420, 36, 41), (93, 688, 455, 39, 44), (99, 685, 495, 31, 35), (102, 684, 522, 28, 32), (104, 684, 538, 30, 34))], (418, 522), coxa, 1.5, 13)
pc = lambda t: (t.cor(CR), t.cor(CRE, (t.c > .60) | (t.r > .88)), t.img)[-1]; meia(m, p, K, 'canela', [(85, 694, 392, 41, -16), (88, 698, 418, 46, 2), (92, 694, 438, 38, 30)], (-96, 104), 7, pc, 13); chifre(m, R, K, [(126, 688, 404, 10), (140, 680, 386, 9), (144, 668, 360, 0)], creme, 'canela', 5)
meia(m, p, K, 'canela', [(101, 687, 512, 38, -26), (112, 688, 546, 55, -8)], (-172, 172), 7, pc, 15); chifre(m, R, K, [(132, 684, 520, 10), (146, 676, 502, 9), (150, 664, 480, 0)], creme, 'canela', 5); pe_armado(m, p, K, 122, 612, 782, 524, 588, 62, roxo, roxo)
for d in (-1, 0, 1): m.tubo('pe', [(*p(122 + d * 38, 726 - 8 * abs(d), 556), 15 * K, 13 * K), (*p(122 + d * 40, 748 - 10 * abs(d), 563), 21 * K, 19 * K), (*p(122 + d * 42, 776 - 12 * abs(d), 573), 14 * K, 12 * K), (*p(122 + d * 44, 804 - 14 * abs(d), 585), 0, 0)], creme, 6, (0, 1, 0), True, tampa=False)
# ---- cauda: grossa, depois tranca, no e leque de pipa
def cau(t): q = (t.v * 3) % 1 < .42; t.cor(VD); t.cor(VDE, t.n[..., 1] < -.2); t.cor(CR, q); t.cor(RX, q & (t.n[..., 1] > .1)); return t.img
Q = [(*p(0, 650, 312), 27 * K), (*p(0, 612, 362), 27 * K), (*p(-12, 582, 402), 23 * K), (*p(-28, 556, 436), 17 * K)]; cauda(m, Q, cau, (0, 2), 9); m.osso('cauda3', 'cauda2', Q[3][:3]); c4 = V(*p(-42, 532, 474)); m.osso('cauda4', 'cauda3', tuple(c4)); tranca(m, 'cauda3', [V(*Q[3][:3]), c4], 17 * K, verde, 24 * K); X_ = V(*p(-48, 522, 500)); tranca(m, 'cauda4', [c4, X_], 15 * K, verde, 22 * K); no_laco(m, 'cauda4', X_, 19 * K, 6 * K, ouro, (0, .1, -1), 4)
F = [tuple(X_ + V(np.sin(np.radians(g)) * r, -np.cos(np.radians(g)) * r, -4) * K) for g, r in ((-66, 72), (-48, 58), (-32, 76), (-16, 62), (0, 82), (16, 62), (32, 76), (48, 58), (66, 72))]
for s in (1, -1): [m.placa('cauda4', [tuple(X_ + V(0, 0, s * .002)), tuple(V(*a) + V(0, 0, s * .002)), tuple(V(*b) + V(0, 0, s * .002))], [lilas, lambda t: t.cor(LIE).img][i % 2], None, (0, 0, s), livre=True) for i, (a, b) in enumerate(zip(F, F[1:]))]
[friso(m, 'cauda4', [tuple(X_), F[i]], 3 * K, ouro, False, 5) for i in (0, 2, 4, 6, 8)]; friso(m, 'cauda4', F, 3 * K, ouro, False, 5)
# ---- martelo: cabo de bambu, bloco de duas faces com cabeca de dragao em cima e embaixo
Hm = V(*p(-182, 700, 346)); e_ = 1.18; H = lambda x, y, z: tuple(Hm + V(x, y, z) * e_); m.tubo('martelo', [(*H(0, 0, z), .0145, .0145) for z in (-.200, .400)], ouro, 8, (0, 1, 0), livre=True); [m.tubo('martelo', [(*H(0, 0, z + d), r, r) for d, r in ((-.010, .0145), (-.004, .020), (.004, .020), (.010, .0145))], ouro, 8, (0, 1, 0), livre=True, tampa=False) for z in (-.15, .115, .235)]; bola(m, 'martelo', H(0, 0, -.205), .024, ouro, n=8); no_laco(m, 'martelo', H(0, 0, .320), .034, .0110, ouro, (0, 0, -1), 4)
def cab(t):
    d = (t.p - Hm) / e_; y, z, g = d[..., 1], d[..., 2], abs(d[..., 1]); f = abs(t.n[..., 0]) > .5; t.cor(CR); t.cor(CRE, ~f); k = .052 + .013 * np.sin((z - .36) * 34); t.cor(OU, f & (g > k) & (g < .128)); t.cor(LI, f & (g < k)); t.cor(LIE, f & (g < k) & (z > .475)); t.cor(TINTA, f & (abs(g - k) < .0035)); t.cor(TINTA, f & (abs(g - .128) < .003))
    t.cor(TINTA, f & poli(z, g, [(.425, .084), (.455, .116), (.520, .108), (.500, .088)])); t.cor(CR, f & poli(z, g, [(.440, .091), (.460, .108), (.505, .102), (.492, .092)])); t.cor(TINTA, f & (np.hypot(z - .375, g - .092) < .007)); t.cor(OUE, f & (abs(g - .075 - .10 * (z - .36)) < .0025) & (z < .54)); return t.img
def bloco(ys, cor):
    P = [[H(0, y, a), H(w, y, a), H(w, y, b), H(0, y, b), H(-w, y, b), H(-w, y, a), H(0, y, a)] for y, a, b, w in ys]; c = V(*H(0, 0, (ys[0][1] + ys[0][2]) / 2)); tp = lambda l: [tuple(V(c[0], q[1], c[2]) + (V(*q) - c) * V(.02, 0, .02)) for q in l]; m.pecas.append(dict(osso='martelo', P=np.array([tp(P[0])] + P + [tp(P[-1])], float), n=6, pinta=cor, par=False, dens=1.6, tampa=False, livre=True, solido=True))
bloco([(-.150, .335, .575, .058), (-.110, .325, .590, .080), (-.040, .352, .560, .070), (.040, .352, .560, .070), (.110, .325, .590, .080), (.150, .335, .575, .058)], cab)
for s in (1, -1): bloco([(.146 * s, .325, .600, .088), (.200 * s, .340, .585, .082)], lambda t: (t.cor(OU), t.cor(OUE, abs(t.n[..., 1]) < .5), t.img)[-1]); [m.tubo('martelo', [(*H(x, .165 * s, .350), .024, .024), (*H(x * 1.1, .186 * s, .310), .020, .020), (*H(x * 1.1, .205 * s, .255), 0, 0)], creme, 6, (0, 1, 0), livre=True, tampa=False) for x in (.045, -.045)]
# ---- caveira de dragao
def cara(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, t.n[..., 1] < -.3); t.cor(RXE, (Y > 68) & (Y < 86) & (X > 706) | (X <= 706)); return t.img
cabeca(m, R, [(X0, Y0, X1, Y1, w * K) for X0, Y0, X1, Y1, w in ((696, 72, 696, 72, 0), (702, 52, 704, 92, 18), (717, 41, 719, 101, 25), (735, 43, 737, 107, 25), (751, 53, 751, 107, 19), (763, 66, 761, 104, 12), (771, 80, 767, 92, 0))], cara, 3.8)
def tes(t): t.cor(CR); t.cor(CRE, (t.r > .74) | (t.c > .80)); t.cor(RX, (abs(t.c - .30) < .09) & (t.r < .5)); t.cor(TINTA, (abs(t.c - .13) < .03) & (abs(t.r - .86) < .06)); t.cor(CRE, t.c > .995); return t.img
def que(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.r > .74) | (t.c > .80)); t.cor(TINTA, (abs(Y - 92 - 3.2 * abs(((a / 7) % 1) * 2 - 1) + .10 * a) < 1.2)); t.cor(CRE, t.c > .995); return t.img
elmo(m, p, K, ([(0, 736, 34), (10, 735, 36), (22, 726, 42), (29, 706, 54)], [(0, 764, 53), (8, 759, 53), (24, 740, 57), (32, 708, 64)], [(0, 781, 81), (7, 772, 78), (24, 744, 70), (34, 708, 71)]), ([(0, 772, 85), (14, 766, 84), (31, 738, 79), (36, 706, 76)], [(0, 770, 97), (13, 764, 97), (28, 738, 96), (34, 708, 91)], [(0, 762, 115), (6, 758, 114), (16, 742, 111), (26, 712, 103)]), tes, que, 4)
ch = lambda t: (t.cor(RX), t.cor(CR, t.v < .30), t.img)[-1]; chifre(m, R, K, [(26, 714, 58, 11), (38, 692, 50, 11), (46, 664, 40, 7), (50, 640, 24, 0)], ch); chifre(m, R, K, [(13, 736, 42, 8), (21, 714, 32, 8), (30, 682, 16, 0)], ch, n=6); m.tubo('cabeca', [(*p(0, 752, 44), 5 * K, 7 * K), (*p(0, 732, 28), 7 * K, 9 * K), (*p(0, 700, 8), 0, 0)], ch, 5, (0, 0, 1), tampa=False); chifre(m, R, K, [(32, 716, 88, 8), (44, 700, 92, 7), (52, 682, 90, 0)], creme, n=5)
src = open(AQUI + '/055_bradamara.py', encoding='utf8').read(); exec(compile(src[src.index('CABO = (0, 0, 1)'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B_ = 20, .0165, .0062; OC, NO = rv.pousa(m, cara, 17 * K, R.p(0, 0, 77)[1], .009); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B_, GIRO, 'ec3cd4', '331442', '160a1c', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('bradamara', OC, NO, KO, iris=[[255, 184, 246], [236, 60, 212], [132, 16, 116]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B_, GIRO, KO, 8, sobe=.0045)
CARAS = rv.caras(dict(abre=1.45, bravo=.5, pupila=.3, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(abre=1.6), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
