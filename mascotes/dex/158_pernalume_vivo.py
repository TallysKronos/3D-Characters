"""158 Pernalume, refeito do zero pela ficha: besouro de pernas compridas, elmo roxo de aba com chifre creme curvo, carapaca alta com ondas malva e fita rosa no vao, garras dobradas na frente e lanterna em losango pendurada; boca pintada, sem cavidade.
Medidas lidas na ficha com regua (potro.py). Do 158 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from feras import *
from cenas import *
from vivo import *
from canino_vivo import *
from voo import poli
RX, RXE, MA, MAE, ES, ESE, RS, LI, LIE, CR, CRE, VM, VME, BO, LG, TINTA = map(c1, ('6a3f6e', '4a2a50', 'b98a9c', '93687c', '44303f', '2c1d29', 'e67cc4', 'c58ce0', 'a56cc6', 'fdeadc', 'dfbfb0', 'e04a5e', 'a82c42', '8c2a42', 'f07c98', '140a12')); roxo, malva, esc, creme, verm = duas(RX, RXE), duas(MA, MAE), duas(ES, ESE), duas(CR, CRE), duas(VM, VME)
R = Regua(.00141, 1010, 900); K_ = R.k; p = lambda x, X, Y: tuple(R.p(x, X, Y)); m = Mascote('Pernalume', (1024, 1024), 15000, min_tri=300)
FR, ME, TR = [(.085, 985, 478), (.165, 948, 615), (.252, 832, 785), (.282, 785, 900)], [(.100, 1085, 505), (.205, 1147, 655), (.292, 1178, 785), (.338, 1200, 900)], [(.120, 1130, 485), (.240, 1236, 618), (.366, 1318, 782), (.402, 1357, 900)]; GR = [(.062, 950, 478), (.128, 880, 590), (.168, 790, 520), (.190, 725, 650)]
quadrupede(m, p(0, 1085, 455), p(0, 1010, 450), p(0, 945, 425), *[p(*q) for q in FR[:3]], *[p(*q) for q in TR[:3]])
for o, pai, q in (('meia', 'quadril', ME[0]), ('meia2', 'meia', ME[1]), ('meia3', 'meia2', ME[2]), ('garra1', 'tronco', GR[0]), ('garra2', 'garra1', GR[1]), ('garra3', 'garra2', GR[2])): m.osso(o, pai, p(*q), True)
m.osso('pipa', 'quadril', p(0, 1062, 505)); m.osso('fita1', 'pipa', p(0, 1056, 752))
# ---- pernas em gomos: joelho malva de tampa vermelha
def gomo(o, a, b, L, pinta, frente=(0, 0, 1)): a, b = V(*a), V(*b); m.tubo(o, [(*(a + (b - a) * s), r * K_, r * K_) for s, r in L], pinta, 10, frente, True, 2.4)
def joelho(cap, mal):
    def f(t): s = t.v + .10 * np.sin(np.arctan2(t.n[..., 2], t.n[..., 0] * np.sign(t.x)) * 2); fr = t.n[..., 0] * np.sign(t.x) + t.n[..., 1] > -.1; t.cor(ES); t.cor(ESE, t.n[..., 1] < -.5); t.cor(MA, s < mal); t.cor(MAE, (s < mal) & (t.n[..., 1] < -.35)); t.cor(VM, (s < cap) & fr); return t.img
    return f
for (o1, o2, o3), P in ((('braco', 'antebraco', 'mao'), FR), (('meia', 'meia2', 'meia3'), ME), (('coxa', 'canela', 'pe'), TR), (('garra1', 'garra2', 'garra3'), GR)):
    a, b, c, d = (V(*p(*q)) for q in P); g = o1 == 'garra1'; gomo(o1, a, b, ((-.05, 17), (.1, 21), (.6, 18), (.94, 20), (1.04, 13)), esc)
    if g: gomo(o2, b, c, ((-.10, 15), (0, 21), (.4, 19), (.85, 24), (1.0, 22)), esc); gomo(o3, c + V(0, .020, .006), d, ((-.10, 14), (.0, 32), (.16, 38), (.36, 31), (.62, 18), (.86, 13), (.94, 16), (1.0, 15)), joelho(.20, .52))
    else: gomo(o2, b, c, ((-.06, 14), (.02, 30), (.14, 40), (.34, 35), (.62, 24), (.90, 18), (1.02, 15)), joelho(.17, .46)); gomo(o3, c, d, ((-.06, 13), (.04, 25), (.22, 29), (.46, 20), (.78, 15), (.88, 20), (1.0, 23)), joelho(.12, .42))
# ---- torax escuro, com placas malva junto do pescoco
def pele(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(ES); t.cor(ESE, t.n[..., 1] < -.45); t.cor(MA, (X < 1082 - .25 * (Y - 440)) & (Y > 412) & (abs(X - 1022 - .2 * (Y - 440)) > 7)); return t.img
corpo(m, R, [(1212, 462, 1212, 462, 0), (1190, 430, 1192, 492, .100), (1130, 405, 1130, 512, .140), (1070, 392, 1070, 516, .140), (1020, 382, 1020, 508, .130), (980, 376, 980, 496, .118), (945, 376, 948, 482, .100)], (1.5, 3), (4.4, 5.4), pele)
# ---- cabeca
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K_; t.cor(ES); t.cor(ESE, t.n[..., 1] < -.5); t.cor(VM, (a > 58) & poli(X, Y, [(868, 366), (936, 364), (910, 388), (932, 396), (884, 420), (862, 412)])); f = X < 862
    B = f & poli(a, Y, [(-1, 410), (9, 405), (20, 412), (26, 430), (40, 440), (36, 455), (18, 464), (-1, 467)]); t.cor(BO, B); t.cor(LG, B & ((a / 26) ** 2 + ((Y - 466) / 22) ** 2 < 1)); t.cor(CR, f & (poli(a, Y, [(22, 428), (33, 434), (27, 448)]) | poli(a, Y, [(12, 465), (22, 462), (16, 450)]))); t.cor(TINTA, f & (np.hypot(a - 8, Y - 396) < 2.6)); return t.img
cabeca(m, R, [(978, 415, 978, 415, 0), (956, 352, 956, 462, .102), (916, 336, 916, 471, .142), (876, 336, 876, 470, .150), (842, 346, 845, 466, .134), (820, 362, 827, 464, .106), (807, 384, 816, 460, .074), (799, 405, 809, 450, .042), (796, 424, 796, 424, 0)], cara, 3.6)
mecha(m, 'cabeca', R, [(.100, 862, 434, 14), (.110, 846, 456, 20), (.096, 820, 470, 17), (.068, 796, 460, 11), (.050, 786, 436, 0)], creme, 1.)
# ---- elmo de aba e chifre
def elmo(t): t.cor(RX); t.cor(RXE, (t.r > .86) | (t.n[..., 2] < -.45)); return t.img
E = [(806, 372, 812, 392, .030), (836, 338, 840, 378, .096), (880, 314, 892, 364, .148), (930, 304, 945, 364, .180), (975, 312, 992, 380, .188), (1000, 332, 1020, 402, .172)]
chapa(m, 'cabeca', [[R.p(w * np.sin(g) ** .9, X0 + (X1 - X0) * np.sin(g), Y1 + (Y0 - Y1) * np.cos(g) - 3) for X0, Y0, X1, Y1, w in E] for g in np.radians([0, 20, 40, 60, 78, 90])], .013, elmo, (.4, 1, .2), True, 1.6)
m.tubo('cabeca', [(*p(0, X, Y), max(a, 0) * K_, max(b, 0) * K_) for X, Y, a, b in suave(np.array([(836, 356, 30, 32), (818, 334, 38, 38), (800, 304, 40, 37), (794, 268, 34, 33), (806, 233, 25, 25), (834, 202, 14, 15), (880, 177, 0, 0)], float), 2)], lambda t: (t.cor(CR), t.cor(CRE, (R.X(t.z) < 776 + .35 * abs(R.Y(t.y) - 250)) & (R.Y(t.y) > 262) | (t.n[..., 1] < -.55)), t.img)[-1], 12, (1, 0, 0), livre=True, tampa=False, dens=1.6)
# ---- carapaca com ondas malva e fita rosa
O1, O2 = [(1016, 290), (1060, 270), (1120, 280), (1168, 298), (1200, 288), (1206, 262), (1186, 232), (1244, 275), (1276, 340), (1264, 372), (1215, 384), (1160, 366), (1110, 322), (1070, 294)], [(1132, 424), (1180, 410), (1240, 424), (1296, 392), (1296, 470), (1255, 505), (1190, 468)]
def casco_(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.2) | (t.r > .965)); t.cor(MA, (t.u < .6) & (poli(X, Y, O1) | poli(X, Y, O2))); return t.img
E = [(918, 312, 392, .085), (965, 268, 396, .150), (1030, 235, 400, .205), (1105, 220, 416, .240), (1175, 233, 442, .252), (1232, 276, 474, .238), (1272, 340, 494, .190), (1290, 410, 490, .100), (1290, 452, 470, .020)]
chapa(m, 'tronco', [[R.p(w * np.sin(g) ** .85 if g else 0, X, Yb + (Yt - Yb) * np.cos(g) ** .95 if g < 1.57 else Yb) for X, Yt, Yb, w in E] for g in np.radians([0, 12, 28, 45, 62, 77, 90])], .016, casco_, (.4, 1, -.2), True, 1.7)
chapa(m, 'tronco', [[R.p(s * .032, X, Yt - 5 + 3 * abs(s)) + (V(0, 0, -.006) if X > 1230 else 0) for X, Yt, Yb, w in E[:-1]] for s in (-1, 0, 1)], .012, lambda t: t.cor(RS).img, (0, 1, 0), False, 1.2)
# ---- lanterna
def lan(t):
    a, Y = abs(t.x) / K_, R.Y(t.y); f = t.n[..., 2] > .02; d = (a / 62) ** 1.35 + (abs(Y - 648) / 74) ** 1.35; t.cor(RX); t.cor(RXE, t.n[..., 1] < -.35); t.cor(MA, f & (a < 4.5)); t.cor(MA, f & (d < 1)); j = f & (d < .74) & (a > 4) & (abs(Y - 648) > 4); t.cor(LI, j); t.cor(LIE, j & (Y > 648) & (d > .42)); return t.img
m.tubo('pipa', [(*p(0, X, Y), a, b) for X, Y, a, b in ((1066, 500, .030, .030), (1066, 540, .030, .030), (1064, 580, .062, .058), (1060, 618, .098, .090), (1058, 652, .110, .099), (1057, 690, .092, .084), (1056, 722, .054, .050), (1056, 745, .016, .016))], lan, 18, livre=True, tampa=False, dens=2.2)
for y, r in ((750, .022), (762, .019)): m.tubo('pipa', [(*(R.p(0, 1056, y) + V(0, h, 0)), r * k, r * k) for h, k in ((-.011, .3), (-.007, .9), (0, 1), (.007, .9), (.011, .3))], verm, 10, livre=True)
for x, c in ((-1, creme), (1, verm)): m.tubo('fita1', [(*p(.006 * x, 1056, 768), .007, .007), (*p(.014 * x, 1056, 785), .015, .013), (*p(.034 * x, 1056, 848), .026, .021), (*p(.035 * x, 1056, 851), .020, .016)], c, 7, livre=True)
src = open(AQUI + '/158_pernalume.py', encoding='utf8').read(); exec(compile(src[src.index('ga = lambda a, b, c, z=0'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 20, .046, .034; OC, NO = rv.pousa(m, cara, .086, R.p(0, 0, 390)[1], .016); NO = uni(NO * V(1.25, .3, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '3cd0a0', '44303f', '140a12', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('pernalume', OC, NO, KO, iris=[[122, 240, 196], [60, 208, 160], [24, 130, 104]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 12, sobe=.010)
CARAS = rv.caras(dict(abre=1.5, bravo=.9, pupila=.45, boca=0, sorriso=0), animado=dict(abre=1.9, bravo=.4, pupila=.6), bravo=dict(abre=1.3, bravo=1.3), assustado=dict(abre=2.2, pupila=.3), triste=dict(pupila=.6), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # boca pintada, sem mandibula
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
