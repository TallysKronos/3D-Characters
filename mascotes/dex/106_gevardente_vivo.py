"""106 Gevardente, refeita do zero pela ficha: hiena vermelha de crina em laminas de grafite, mascara creme comprida, arreio de bambu com panos em ponta, caneleiras, garras escuras e cauda de corda com lamina; boca so em traco.
Medidas lidas na ficha com regua (potro.py e canino_vivo.py). Do 106 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *
from vivo import *
from canino_vivo import *
from voo import poli
VM, VME, GF, GFE, CR, CRE, CZ, CZE, TINTA = map(c1, ('c02c34', '821a24', '4c4552', '2f2936', 'ffeeda', 'e2b98c', '94909c', '676370', '120c10')); verm, graf, creme, cinza = duas(VM, VME), duas(GF, GFE), duas(CR, CRE), duas(CZ, CZE)
R = Regua(.00175, 880, 868); K_ = R.k; p = lambda x, X, Y: tuple(R.p(x, X, Y)); m = Mascote('Gevardente', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1020, 575), p(0, 870, 570), p(0, 610, 550), p(.105, 768, 575), p(.146, 750, 698), p(.186, 694, 818), p(.105, 1055, 590), p(.155, 1125, 705), p(.177, 1148, 820)); m.osso('orelha', 'cabeca', p(.068, 572, 555), True); m.osso('crina1', 'tronco', p(0, 680, 500)); m.osso('crina2', 'tronco', p(0, 800, 515)); m.osso('crina3', 'quadril', p(0, 930, 545))
def pele(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(VM); t.cor(VME, (t.n[..., 1] < -.45) | poli(X, Y, [(790, 560), (840, 600), (850, 660), (800, 660), (812, 615)])); t.cor(GF, (Y < np.interp(X, [560, 640, 730, 860, 950, 1090], [540, 530, 520, 555, 556, 562])) & (X > 575)); return t.img
corpo(m, R, [(1113, 590, 1113, 590, 0), (1102, 560, 1106, 625, .070), (1062, 550, 1062, 642, .102), (1000, 547, 1000, 624, .098), (930, 543, 925, 612, .092), (860, 530, 855, 632, .106), (790, 505, 790, 655, .128), (720, 488, 725, 652, .128), (660, 488, 680, 628, .108), (610, 502, 630, 608, .088), (578, 520, 592, 602, .070)], (3, 5), (7.8, 9.6), pele)
# ---- cabeca: mascara comprida
OV, KO = [], .235
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K_; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.62) & (X > 462)); t.cor(VM, X > 604); t.cor(VM, (a > 22) & poli(X, Y, [(520, 604), (548, 588), (600, 572), (600, 596), (556, 606), (532, 616), (516, 616)])); t.cor(GF, (a < np.interp(X, [528, 560, 600], [0, 11, 20])) & (Y < 580) & (X > 528)); olho_solto(t, OV, KO, 'd05a72', '120c10')
    t.cor(TINTA, (X > 455) & (X < 552) & (abs(Y - np.interp(X, [452, 500, 552], [675, 663, 640])) < 1.1) & (a > 6)); return t.img
cabeca(m, R, [(626, 560, 626, 560, 0), (608, 530, 615, 612, .076), (580, 525, 590, 630, .098), (550, 543, 565, 645, .096), (523, 565, 541, 655, .076), (500, 590, 519, 663, .054), (480, 616, 496, 671, .039), (462, 638, 475, 678, .029), (449, 656, 456, 681, .020), (445, 668, 445, 668, 0)], cara, 3.8)
def orelha_():
    """Orelha de uma peca so, com todos os aneis no mesmo eixo: a raiz nao dobra sobre a cabeca."""
    a, b = R.p(.070, 566, 572), R.p(.186, 596, 474); ax = uni(b - a); f = V(.35, .1, 1); f = uni(f - ax * (f @ ax)); l = uni(np.cross(ax, f)); C = np.linalg.norm(b - a); S_ = (0, .15, .3, .45, .6, .75, .88, 1); W = lambda s: .054 * np.interp(s, [0, .3, .6, .85, 1], [.80, 1, .72, .32, 0])
    def pinta(t): d = np.stack([abs(t.x), t.y, t.z], -1) - a; s = d @ ax / C; n = np.stack([t.n[..., 0] * np.sign(t.x), t.n[..., 1], t.n[..., 2]], -1) @ f; t.cor(CR); t.cor(CRE, n < -.1); t.cor(VM, (n > .1) & (s < .86) & (abs(d @ l) < W(s) * .60)); return t.img
    m.tubo('orelha', [(*(a + (b - a) * s), W(s), W(s) * .40) for s in S_], pinta, 10, tuple(f), True, 3.2, tang=[ax] * 8, corte=[l] * 8)
nariz(m, R, 440, 665, (.020, .015, .016), TINTA, TINTA); orelha_()
for q in ([(.076, 548, 604, 12), (.112, 572, 592, 10), (.134, 604, 574, 0)], [(.070, 548, 628, 14), (.106, 574, 626, 11), (.126, 606, 614, 0)]): mecha(m, 'cabeca', R, q, creme, .5)
# ---- crina em laminas grandes que se cobrem
def lam(t): t.cor(GF); t.cor(GFE, (t.n[..., 1] < .10) | (t.v < .22)); return t.img
for o, q in (('cabeca', [(0, 572, 545, 8), (0, 582, 490, 13), (0, 602, 440, 9), (0, 632, 392, 0)]), ('cabeca', [(.026, 592, 535, 9), (.046, 606, 480, 14), (.058, 628, 430, 9), (.064, 656, 392, 0)]),
    ('crina1', [(0, 645, 510, 32), (0, 668, 405, 46), (0, 732, 322, 26), (0, 830, 262, 0)]), ('crina1', [(.044, 690, 505, 30), (.098, 738, 405, 42), (.134, 822, 330, 25), (.150, 932, 288, 0)]), ('crina1', [(0, 745, 500, 32), (0, 808, 400, 40), (0, 898, 338, 21), (0, 985, 306, 0)]),
    ('crina2', [(.066, 750, 515, 30), (.150, 806, 430, 40), (.212, 896, 368, 26), (.246, 1000, 338, 0)]), ('crina2', [(0, 835, 525, 30), (0, 900, 438, 36), (0, 978, 396, 22), (0, 1050, 380, 0)]), ('crina2', [(.076, 810, 528, 28), (.186, 862, 468, 36), (.262, 942, 422, 23), (.306, 1026, 400, 0)]),
    ('crina3', [(.074, 868, 535, 25), (.186, 918, 502, 30), (.258, 978, 472, 19), (.300, 1044, 460, 0)]), ('crina3', [(0, 920, 545, 26), (0, 974, 492, 26), (0, 1016, 476, 15), (0, 1064, 470, 0)]), ('crina3', [(.055, 925, 545, 20), (.110, 975, 522, 20), (.136, 1040, 508, 0)])): mecha(m, o, R, q, lam, .40 if q[-1][0] else .74, q[-1][0] > 0, 8, 1.2, 2)
# ---- pernas, caneleiras e patas
def canela_(y0, y1):
    def f(t): Y = R.Y(t.y); t.cor(VM); t.cor(VME, t.n[..., 1] < -.5); t.cor(CZ, (Y > y0) & (Y < y1)); t.cor(CZE, (Y > y0) & (Y < y1) & (t.n[..., 0] * np.sign(t.x) < -.2)); return t.img
    return f
perna(m, R, ('braco', 'antebraco', 'mao'), [(.055, 772, 515, .035, .080), (.100, 768, 575, .064, .092), (.126, 762, 638, .058, .068), (.145, 750, 692, .044, .050), (.160, 734, 735, .040, .042), (.176, 712, 785, .034, .036), (.188, 692, 822, .036, .038), (.193, 682, 850, .038, .038)], (698, 818), canela_(700, 800))
perna(m, R, ('coxa', 'canela', 'pe'), [(.055, 1060, 528, .035, .090), (.104, 1055, 588, .068, .108), (.130, 1068, 640, .058, .078), (.146, 1100, 682, .042, .050), (.158, 1127, 712, .037, .042), (.168, 1143, 765, .031, .033), (.177, 1150, 818, .033, .034), (.180, 1140, 850, .036, .038)], (704, 820), canela_(712, 802))
garra = lambda t: t.cor(GF).img
def patao(o, x, X0, X1, topo, w):
    pata(m, R, o, x, X0, X1, topo, w, verm); z0 = R.p(0, X0, 0)[2]; L = abs(X1 - X0) * K_; h_ = (868 - topo) * K_
    for d in (-1, 0, 1): c = V(x + d * w * .62, h_ * .42, z0 + L * (.78 - .05 * abs(d))); elip(m, o, tuple(c), (w * .40, h_ * .46, L * .27), creme, True, 8); m.tubo(o, [(*(c + V(0, h_ * .10, L * .10)), w * .20, h_ * .22), (*(c + V(d * .004, h_ * .02, L * .24)), w * .18, h_ * .20), (c[0] + d * .008, h_ * .04, c[2] + L * .42, 0, 0)], garra, 7, (0, 1, 0), True, tampa=False)
patao('mao', .194, 722, 612, 822, .080); patao('pe', .182, 1178, 1078, 824, .074)
def bico_(o, L0, r, sobe):
    """Gola em V na canela: anel creme que sobe na frente."""
    a, b = V(*p(*L0[0])), V(*p(*L0[1])); g = np.linspace(-np.pi, np.pi, 11); chapa(m, o, [[a + V(np.sin(x) * r[0], sobe * np.cos(x), np.cos(x) * r[0] * 1.08) for x in g], [b + V(np.sin(x) * r[1], sobe * np.cos(x) * .8, np.cos(x) * r[1] * 1.08) for x in g]], .010, creme, (0, 0, 1), True, 1.2)
bico_('antebraco', ((.149, 747, 700), (.153, 742, 716)), (.055, .050), .022); bico_('antebraco', ((.183, 702, 800), (.187, 696, 814)), (.045, .047), .016); bico_('canela', ((.157, 1124, 706), (.160, 1130, 722)), (.052, .047), .022); bico_('canela', ((.174, 1148, 798), (.177, 1149, 812)), (.042, .044), .015)
for o, a, b, r in (('antebraco', (.170, 718, 770), (.174, 712, 782), .044), ('canela', (.169, 1144, 768), (.172, 1146, 780), .040)): [aro(m, o, p(*q), r, r * 1.05, .0105, verm, 12, (0, 1, 0), True) for q in (a, b)]; bola(m, o, tuple(V(*p(*a)) + V(.010, -.008, r * 1.08)), .019, verm, True, 8)
# ---- arreio de bambu e panos em ponta
L_ = [V(*p(*q)) for q in ((.050, 572, 528), (.074, 610, 502), (.098, 665, 484), (.118, 735, 486), (.132, 800, 514), (.126, 865, 546), (.110, 935, 540), (.086, 1010, 549), (.020, 1086, 557))]; P_ = lambda l: [[V(*p(*q)) for q in r] for r in l]
def pano_(t): t.cor(GF); t.cor(GFE, (t.c > .40) & (t.c < .62)); return t.img
A1 = P_([[(.074, 610, 502), (.098, 665, 484), (.118, 735, 486)], [(.110, 600, 552), (.138, 668, 520), (.154, 735, 514)], [(.108, 590, 592), (.150, 668, 552), (.172, 735, 538)]]); A2 = P_([[(.118, 735, 486), (.132, 800, 514), (.126, 865, 546)], [(.172, 735, 538), (.178, 795, 565), (.150, 858, 572)], [(.226, 766, 648), (.206, 800, 622), (.170, 838, 605)]]); A3 = P_([[(.110, 935, 540), (.086, 1010, 549), (.050, 1070, 556)], [(.150, 944, 576), (.158, 1002, 584), (.126, 1062, 570)], [(.190, 994, 638), (.172, 1024, 612), (.146, 1066, 584)]])
for o, G in (('tronco', A1), ('tronco', A2), ('quadril', A3)): chapa(m, o, G, .010, pano_, (1, .3, 0), True, 1.3)
n_ = V(.006, .003, 0); bambu = lambda t: (t.cor(CR), t.cor(CRE, (t.n[..., 1] < -.35) | (abs((t.v * 4) % 1 - .5) < .05)), t.img)[-1]
for o, q in (('tronco', [A1[2][0], A1[2][1], A1[2][2]]), ('tronco', [L_[3], A2[1][0], A2[2][0]]), ('tronco', [A2[2][0], A2[2][1], A2[2][2], A2[1][2], L_[5]]), ('quadril', [L_[6], A3[1][0], A3[2][0]]), ('quadril', [A3[2][0], A3[2][1], A3[2][2], L_[8]])): friso(m, o, [x + n_ for x in q], .0095, creme, True, 6)
friso(m, 'tronco', L_[1:6], .0150, bambu, True, 8); friso(m, 'cabeca', L_[:2], .0145, bambu, True, 8); friso(m, 'tronco', L_[5:7], .0145, bambu, True, 8); friso(m, 'quadril', L_[6:], .0140, bambu, True, 8)
def corda(o, q, r, nn, par=True): q = V(*q); bola(m, o, tuple(q), r, verm, par, 9); no_flor(m, o, q + uni(V(*nn)) * r * .55, r * .56, r * .46, verm, nn, par, 5)
corda('tronco', L_[3], .029, (.8, .6, 0)); corda('tronco', L_[6], .026, (.8, .6, 0)); corda('quadril', p(0, 1092, 557), .036, (0, .5, -1), False)
# ---- cauda de corda torcida e lamina
Q = [V(*p(*q)) for q in ((0, 1090, 556), (.010, 1130, 556), (.040, 1185, 535), (.095, 1232, 492), (.140, 1256, 440), (.150, 1240, 385), (.125, 1195, 352), (.090, 1130, 340), (.055, 1070, 326), (.040, 1032, 300))]
for i, (a, b_) in enumerate(((0, 3), (3, 6), (6, 9))):
    m.osso(f'cauda{i + 1}', 'quadril' if i == 0 else f'cauda{i}', Q[a]); P = Q[a:b_ + 1]; D = np.r_[0, np.cumsum([np.linalg.norm(q - w) for w, q in zip(P, P[1:])])]; at = lambda s: V(*[np.interp(s, D, [w[k] for w in P]) for k in range(3)]); n = max(4, round(D[-1] / .036))
    for k in range(n): w, q = at(D[-1] * max(0, k - .25) / n), at(D[-1] * (k + 1.15) / n); d = uni(q - w); l = uni(np.cross(d, V(.3, 1, .2))) * .009 * (1 if k % 2 else -1); m.tubo(f'cauda{i + 1}', [(*(w - l), .017, .017), (*((w + q) / 2 + l), .029, .029), (*(q - l), .017, .017)], [verm, graf][k % 2], 8, (1, .1, 0), tampa=False, livre=True)
m.osso('fita1', 'cauda3', Q[-1]); [aro(m, 'fita1', tuple(Q[-1] + V(0, .012 * i, 0)), .026, .026, .013, verm, 10) for i in (-1, 1)]
def lm(X, Y, dz=0): d = (X - 1032) * K_; return V(Q[-1][0] + d * .72 + dz, (868 - Y) * K_, Q[-1][2] - d * .69 + dz)
chapa(m, 'fita1', [[lm(1018, 296), lm(1036, 300)], [lm(1024, 245), lm(1048, 250)], [lm(1052, 203), lm(1078, 214)], [lm(1112, 168), lm(1116, 174)]], .012, creme, (.7, 0, .7), False, 1.4); chapa(m, 'fita1', [[lm(1036, 300), lm(1046, 300)], [lm(1048, 250), lm(1078, 246)], [lm(1078, 214), lm(1138, 238)], [lm(1116, 172), lm(1170, 196)], [lm(1222, 160), lm(1228, 164)]], .010, duas(VM, VME, -.6), (.7, 0, .7), False, 1.4)
src = open(AQUI + '/106_gevardente.py', encoding='utf8').read(); exec(compile(src[src.index('cri = lambda a'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, .056, R.p(0, 0, 606)[1], .012); OV[1] = uni(OV[1] * V(.85, .4, 1))
MED = rv.medidas('gevardente', OV[0], OV[1], KO, iris=[[240, 150, 164], [206, 74, 96], [120, 30, 48]], longe=4.4); MED['olho'] = plano(OV, 26)
CARAS = rv.caras(dict(abre=.85, bravo=.75, pupila=.55, boca=0, sorriso=0), animado=dict(abre=1.05, bravo=.3), bravo=dict(abre=.8, bravo=1.2, pupila=.45), assustado=dict(abre=1.15, pupila=.4), triste=dict(abre=.85, bravo=-.4), piscadinha=dict(abre=.9, bravo=.4), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
