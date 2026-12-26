"""056 Brancofaro jovem, refeito do zero pela ficha: urso polar enorme de corcova alta e cabeca baixa, juba que termina em ponta, malhas azul-acinzentadas, membrana azul de borda marinho entre os bracos e garras marinho; boca so em traco.
Medidas lidas na ficha com regua (potro.py e canino_vivo.py). Do 056 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *
from vivo import *
from canino_vivo import *
from voo import poli
CR, CRE, GE, GEE, CEU, CEUE, NO_, NOE, PS, TINTA = map(c1, ('fdeadf', 'd9c8c2', '7488ae', '566890', 'd3ddf2', '8ea1c8', '24346a', '162248', 'f0a284', '0e1428')); creme, gelo, noite = duas(CR, CRE), duas(GE, GEE), duas(NO_, NOE)
R = Regua(.00226, 900, 500); K_ = R.k; p = lambda x, X, Y: tuple(R.p(x, X, Y)); m = Mascote('Brancofaro jovem', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1060, 250), p(0, 910, 240), p(0, 745, 225), p(.330, 858, 220), p(.425, 862, 330), p(.440, 868, 455), p(.250, 1115, 270), p(.322, 1132, 385), p(.318, 1132, 462)); m.osso('manto', 'tronco', p(0, 760, 290))
MA = ([(872, 78), (925, 36), (990, 66), (1012, 130), (1080, 165), (1092, 215), (1045, 200), (1062, 245), (1005, 285), (962, 262), (975, 212), (925, 160), (866, 182), (898, 138), (902, 104)], [(772, 104), (815, 60), (852, 72), (838, 104), (852, 124), (800, 150), (766, 150), (788, 128)], [(1150, 185), (1190, 235), (1200, 320), (1142, 352), (1118, 305), (1142, 262)], [(1040, 232), (1075, 262), (1088, 300), (1050, 275), (1040, 300), (1022, 268)])
def malha(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5)
    for q in MA: t.cor(GE, poli(X, Y, q))
    for q in ([(838, 206), (880, 186), (925, 206), (936, 246), (912, 222), (880, 204)], [(985, 330), (1012, 292), (1040, 262), (1030, 296), (1006, 336)], [(700, 214), (738, 176), (772, 160), (748, 188), (722, 226)]): t.cor(CRE, poli(X, Y, q))      # sombra das dobras do pelo
    return t.img
corpo(m, R, [(1207, 275, 1207, 275, 0), (1187, 200, 1192, 350, .20), (1142, 142, 1148, 388, .335), (1088, 113, 1092, 390, .385), (1032, 104, 1032, 388, .385), (980, 80, 984, 385, .39), (930, 50, 935, 378, .41), (885, 42, 885, 368, .42), (835, 58, 830, 360, .41), (785, 98, 775, 352, .37), (745, 130, 722, 340, .30), (715, 152, 690, 325, .235)], (3, 4.5), (9, 10.6), malha, 2.4)
# ---- cabeca de urso
CH = [(704, 180), (676, 198), (660, 226), (655, 258), (664, 286), (680, 312), (684, 268), (700, 236), (728, 222), (758, 232), (736, 206)]
OV, KO = [], .33
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K_; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.6); t.cor(GE, (a < np.interp(X, [648, 664, 700, 720], [0, 9, 15, 12])) & (Y < 200) & (X > 648)); t.cor(GE, (a > 30) & poli(X, Y, CH))
    olho_solto(t, OV, KO, '6aaee4', '0e1428'); k = np.clip(a / 40, 0, 1); t.cor(TINTA, (X < 660) & (a < 40) & (abs(Y - (261 + 11 * k ** 1.4)) < 1.25)); t.cor(TINTA, (X < 612) & (a < .8) & (Y > 246) & (Y < 262)); return t.img
cabeca(m, R, [(768, 230, 768, 230, 0), (748, 162, 748, 318, .18), (715, 152, 715, 316, .205), (690, 156, 692, 300, .188), (668, 170, 672, 288, .158), (650, 187, 655, 282, .124), (634, 202, 641, 280, .094), (618, 215, 627, 277, .073), (604, 226, 613, 272, .055), (595, 236, 603, 265, .032), (592, 249, 592, 249, 0)], cara, 4.)
m.tubo('cabeca', [(*p(0, 616, 222), .038, .010), (*p(0, 602, 224), .050, .020), (*p(0, 592, 233), .046, .024), (*p(0, 590, 243), .026, .016), (*p(0, 597, 252), 0, 0)], lambda t: (t.cor(NO_), t.cor(NOE, t.n[..., 1] < 0), t.img)[-1], 12, (0, 1, 0), livre=True, dens=2.)
def ouvido(t): d = np.hypot(abs(t.x) - .142, t.y - R.p(0, 0, 166)[1]); t.cor(CR); t.cor(CRE, t.n[..., 2] < -.3); t.cor(PS, (t.n[..., 2] > .2) & (d < .028)); return t.img
m.tubo('cabeca', [(*p(x, X, Y), a, b) for x, X, Y, a, b in ((.128, 690, 184, .034, .024), (.138, 688, 173, .046, .026), (.144, 687, 162, .045, .022), (.149, 687, 152, .032, .016), (.151, 688, 146, 0, 0))], ouvido, 12, (.3, 0, 1), True, 2.4)
# ---- juba em ponta
def juba(t): t.cor(CR); t.cor(GE, (abs(t.x) > .10) & (R.Y(t.y) < 262) & poli(R.X(t.z), R.Y(t.y), CH)); t.cor(CRE, (t.n[..., 2] > .2) & poli(t.x / K_, R.Y(t.y), [(-34, 282), (30, 270), (26, 310), (2, 362), (-8, 340), (-22, 315)])); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a, b) for X, Y, a, b in ((730, 170, .17, .10), (722, 205, .225, .150), (712, 245, .232, .165), (700, 280, .195, .150), (688, 312, .125, .105), (676, 340, .055, .050), (668, 362, 0, 0))], juba, 16, livre=True, dens=1.8)
for q in ([(.185, 714, 238, 32), (.200, 706, 280, 27), (.206, 698, 320, 0)], [(.125, 702, 262, 30), (.142, 692, 304, 23), (.146, 682, 342, 0)], [(.055, 692, 292, 26), (.074, 680, 328, 18), (.074, 670, 356, 0)], [(.195, 744, 210, 36), (.236, 746, 262, 28), (.248, 746, 308, 0)], [(.180, 765, 235, 34), (.245, 785, 285, 24), (.250, 795, 322, 0)]): mecha(m, 'cabeca', R, q, creme, .7)
# ---- bracos e pernas
def braco(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, t.n[..., 1] < -.6); s = t.n[..., 0] * np.sign(t.x); t.cor(GE, (s < -.25) & (Y > 235) & (t.n[..., 2] > -.6)); t.cor(NO_, (s < -.62) & (Y > 245) & (Y < 420) & (t.n[..., 2] > -.4)); z = 404 + 13 * abs(((np.arctan2(t.n[..., 2], s) / np.pi * 3.5) % 1) * 2 - 1); t.cor(GE, (Y > z) & (Y < 452)); return t.img
def coxa(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, t.n[..., 1] < -.6)
    for q in MA[2:]: t.cor(GE, poli(X, Y, q))
    z = 372 + 14 * abs(((np.arctan2(t.n[..., 2], t.n[..., 0]) / np.pi * 3) % 1) * 2 - 1); t.cor(GE, Y > z); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(.200, 850, 110, .080, .150), (.310, 850, 165, .150, .195), (.385, 852, 230, .150, .200), (.425, 858, 300, .122, .165), (.442, 866, 360, .104, .132), (.447, 872, 410, .106, .122), (.443, 872, 448, .122, .124), (.438, 868, 478, .125, .115)], (325, 446), braco)
perna(m, R, ('coxa', 'canela', 'pe'), [(.180, 1118, 150, .080, .170), (.275, 1118, 215, .175, .205), (.318, 1115, 285, .170, .200), (.328, 1125, 345, .142, .155), (.327, 1138, 395, .120, .124), (.322, 1140, 440, .114, .112), (.318, 1132, 478, .116, .112)], (378, 455), coxa)
def patao(osso, x, X0, X1, topo, w, cor):
    H = (0, 1, 0); z0 = R.p(0, X0, 0)[2]; L = abs(X1 - X0) * K_; h = (500 - topo) * K_; m.tubo(osso, [(x, h * .48, z0, w * .66, h * .44), (x, h * .54, z0 + L * .28, w * .94, h * .54), (x, h * .50, z0 + L * .56, w, h * .50), (x, h * .40, z0 + L * .76, w * .86, h * .36)], cor, 14, H, True)
    for d in (-1.5, -.5, .5, 1.5): c = V(x + d * w * .50, h * .40, z0 + L * (.78 - .035 * abs(d))); elip(m, osso, tuple(c), (w * .29, h * .42, L * .20), cor, True, 8); m.tubo(osso, [(*(c + V(0, h * .22, L * .08)), w * .15, h * .16), (*(c + V(0, h * .12, L * .19)), w * .20, h * .24), (*(c + V(0, -h * .14, L * .27)), w * .15, h * .16), (c[0], h * .03, c[2] + L * .30, 0, 0)], noite, 8, H, True, tampa=False)
patao('mao', .440, 936, 790, 436, .158, creme); patao('pe', .320, 1194, 1064, 444, .138, gelo)
# ---- tufos da silhueta
for o, q, c in (('braco', [(.450, 838, 215, 36), (.525, 832, 270, 26), (.545, 830, 322, 0)], creme), ('braco', [(.450, 890, 215, 40), (.500, 922, 270, 28), (.505, 942, 326, 0)], creme), ('braco', [(.400, 860, 160, 40), (.480, 872, 205, 28), (.515, 882, 252, 0)], creme), ('antebraco', [(.480, 905, 340, 28), (.500, 928, 372, 18), (.500, 940, 404, 0)], creme),
    ('quadril', [(.260, 1135, 160, 36), (.310, 1172, 188, 22), (.315, 1194, 218, 0)], creme), ('quadril', [(.330, 1160, 230, 42), (.375, 1186, 292, 26), (.365, 1196, 350, 0)], creme), ('coxa', [(.420, 1110, 250, 36), (.480, 1118, 305, 24), (.485, 1124, 352, 0)], creme)): mecha(m, o, R, q, c, .6)
# ---- membrana do peito
def manto(t): t.cor(CEU); s = abs(t.c); Y = R.Y(t.y); t.cor(CEUE, Y < 338 + 26 * np.clip(1 - 1.9 * s, 0, 1) - 20 * s); t.cor(NO_, s > .90 - .02 * t.r); return t.img
chapa(m, 'manto', [[R.p(*q) for q in l] for l in ([(0, 668, 268), (.05, 672, 268), (.11, 690, 266), (.17, 715, 262), (.23, 750, 256), (.28, 790, 250), (.31, 820, 246)], [(0, 664, 330), (.06, 668, 328), (.12, 686, 325), (.19, 715, 320), (.26, 755, 316), (.32, 800, 318), (.355, 832, 322)], [(0, 676, 395), (.06, 682, 380), (.12, 700, 372), (.19, 728, 366), (.27, 768, 364), (.34, 812, 376), (.375, 845, 392)], [(0, 700, 450), (.040, 702, 418), (.075, 710, 426), (.14, 734, 400), (.24, 778, 394), (.335, 820, 412), (.385, 852, 442)])], .012, manto, (0, 0, 1), True, 1.6)
src = open(AQUI + '/056_brancofaro_jovem.py', encoding='utf8').read(); exec(compile(src[src.index('def desaba('):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, .078, R.p(0, 0, 206)[1], .016); OV[1] = uni(OV[1] * V(.7, .3, 1))
MED = rv.medidas('brancofaroJovem', OV[0], OV[1], KO, iris=[[156, 208, 244], [92, 160, 224], [44, 92, 164]], longe=4.4); MED['olho'] = plano(OV, 10)
CARAS = rv.caras(dict(abre=.68, bravo=.95, pupila=.6, boca=0, sorriso=0), animado=dict(abre=.9, bravo=.3, pupila=.7), bravo=dict(abre=.62, bravo=1.2, pupila=.45), assustado=dict(abre=1.05, bravo=-.2, pupila=.4), triste=dict(abre=.7, bravo=-.5), piscadinha=dict(abre=.8, bravo=.4), desconfiado=dict(abre=.45), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
