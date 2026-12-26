"""092 Etrupim, refeito do zero pela ficha: lobinho verde e creme de juba em pontas, mantilha roxa com debrum, vela nas costas e cauda trancada em duas folhas; boca so em traco.
Medidas lidas na ficha com regua (potro.py e canino_vivo.py). Do 092 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from etrusco import *
from feras import *
from cenas import *
from vivo import *
from canino_vivo import *
VD, VDE, CR, CRE, RX, RXE, PS, PSE, TINTA = map(c1, ('2f8a62', '1f6348', 'fbead2', 'dcc3a4', '6c2c56', '4a1c3c', 'f0a06c', 'c87444', '140a12')); verde, creme, roxo, pess = duas(VD, VDE), duas(CR, CRE), duas(RX, RXE), duas(PS, PSE)
class Cabeca(Regua):
    """Regua da cabeca: a do corpo, ampliada F vezes em volta da nuca e abaixada, para a proporcao de filhote."""
    F = 1.14
    def p(s, x, X, Y): return Regua.p(s, x * s.F, X, Y)
R = Regua(.00143, 835, 808); RC = Cabeca(R.k * Cabeca.F, 680 + 143 / Cabeca.F, 350 + 412 / Cabeca.F); p = lambda x, X, Y: tuple(R.p(x, X, Y)); m = Mascote('Etrupim', (1024, 1024), 15000, min_tri=300)
quadrupede(m, (0, .430, -.150), (0, .440, .060), tuple(RC.p(0, 690, 365)), p(.076, 705, 530), p(.084, 712, 635), p(.085, 683, 748), p(.084, 955, 540), p(.112, 985, 640), p(.120, 996, 742)); m.osso('orelha', 'cabeca', tuple(RC.p(.082, 715, 215)), True); m.osso('vela1', 'tronco', p(.030, 812, 398))
BAR = [[595, 640, 700, 780, 860, 930, 985, 1020], [590, 612, 610, 590, 590, 610, 610, 570]]
def couro_(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(VD); t.cor(VDE, (X > 640) & (Y > 480) & (Y < np.interp(X, *BAR) - 40)); t.cor(CR, (Y > np.interp(X, *BAR) - 40) & (X < 930)); t.cor(CR, (X < np.interp(Y, [340, 420, 500, 620], [668, 668, 660, 680]))); return t.img
corpo(m, R, [(1030, 520, 1030, 520, 0), (1018, 480, 1018, 575, .055), (985, 455, 985, 610, .085), (930, 445, 930, 610, .095), (860, 445, 860, 590, .088), (780, 440, 780, 590, .090), (715, 435, 705, 610, .098), (680, 420, 640, 610, .095), (678, 395, 604, 540, .080), (692, 378, 616, 495, .076), (704, 355, 622, 455, .080), (710, 330, 622, 425, .082), (702, 305, 628, 400, .074)], (3, 5.2), (9.5, 11.5), couro_)
# ---- cabeca
def cara(t):
    X, Y, a = RC.X(t.z), RC.Y(t.y), abs(t.x) / RC.k; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.45) & (Y > 330)); k = Y < np.where(X < 640, np.interp(a, [0, 9, 24, 44, 66, 92], [206, 226, 268, 246, 250, 262]), np.interp(X, [640, 680, 800], [256, 268, 290])); t.cor(VD, k)
    t.cor(TINTA, (abs(Y - np.interp(X, [529, 553, 602], [331, 332, 314])) < 1.6) & (X < 602)); return t.img
curto = lambda X: X if X > 600 else 600 - (600 - X) * .86      # focinho de filhote
cabeca(m, RC, [(curto(X), a, curto(Z), b, w * RC.F) for X, a, Z, b, w in [(800, 270, 800, 270, 0), (775, 225, 770, 330, .085), (730, 195, 720, 358, .115), (680, 188, 675, 362, .128), (640, 195, 640, 358, .125), (610, 212, 612, 353, .108), (588, 235, 590, 350, .080), (570, 260, 572, 348, .054), (548, 278, 555, 346, .039), (528, 284, 535, 339, .027), (516, 290, 520, 324, .015), (512, 304, 512, 304, 0)]], cara)
nariz(m, RC, 531, 299, (.025, .019, .019), RX, RXE)
orelha(m, RC, (.082, 715, 222), (.092, 712, 108), .066, VD, VDE, CR)
for c, q, f in ((verde, [(.070, 700, 225, 20), (.120, 735, 215, 30), (.165, 765, 205, 18), (.196, 792, 200, 0)], .45), (creme, [(.080, 720, 262, 26), (.140, 760, 262, 34), (.200, 800, 262, 20), (.236, 840, 260, 0)], .45), (creme, [(.080, 725, 305, 26), (.135, 765, 312, 34), (.190, 805, 322, 20), (.222, 842, 330, 0)], .45), (creme, [(.060, 705, 345, 24), (.100, 730, 370, 30), (.140, 755, 400, 18), (.165, 765, 432, 0)], .5),
    (creme, [(.050, 655, 345, 24), (.080, 672, 380, 28), (.096, 694, 410, 16), (.104, 712, 436, 0)], .6), (creme, [(.100, 650, 295, 14), (.140, 690, 292, 20), (.170, 730, 296, 12), (.185, 766, 302, 0)], .45), (creme, [(.085, 640, 330, 12), (.112, 665, 335, 16), (.130, 690, 342, 9), (.140, 712, 346, 0)], .5),
    (verde, [(0, 690, 205, 40), (0, 745, 215, 50), (0, 795, 250, 40), (0, 825, 300, 24), (0, 835, 360, 0)], .95), (verde, [(.045, 720, 230, 36), (.070, 775, 262, 40), (.075, 815, 302, 24), (.070, 838, 350, 0)], .7), (creme, [(.030, 720, 300, 34), (.050, 770, 330, 36), (.050, 800, 365, 22), (.035, 812, 385, 0)], .8),
    (verde, [(0, 592, 236, 9), (0, 602, 208, 15), (0, 613, 186, 10), (0, 620, 168, 0)], .8), (verde, [(.030, 600, 230, 10), (.045, 625, 207, 16), (.056, 660, 196, 12), (.064, 705, 192, 0)], .7)): mecha(m, 'cabeca', RC, q, c, f, q[-1][0] > 0)
for q in ([(0, 612, 500, 26), (0, 596, 545, 32), (0, 612, 595, 18), (0, 640, 634, 0)], [(.040, 622, 520, 22), (.056, 612, 555, 26), (.060, 625, 585, 14), (.064, 640, 605, 0)]): mecha(m, 'tronco', R, q, creme, .8, q[-1][0] > 0)
# ---- pernas
def braco_(t): X, Y = R.X(t.z), R.Y(t.y); f = t.n[..., 2]; t.cor(VD); t.cor(VDE, f < -.62); t.cor(CR, Y > 716 - 60 * np.clip(f, 0, 1)); return t.img
def coxa_(t): X, Y = R.X(t.z), R.Y(t.y); f = t.n[..., 2]; t.cor(VD); t.cor(VDE, f > .72); t.cor(CR, Y > 716 - 60 * np.clip(-f, 0, 1)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(.050, 705, 500, .020, .030), (.076, 705, 535, .050, .066), (.084, 712, 580, .050, .060), (.084, 716, 625, .042, .048), (.083, 702, 670, .037, .040), (.083, 692, 710, .034, .036), (.084, 684, 745, .036, .038), (.086, 672, 778, .040, .044)], (635, 745), braco_)
perna(m, R, ('coxa', 'canela', 'pe'), [(.050, 960, 510, .020, .045), (.084, 955, 540, .052, .075), (.098, 952, 580, .054, .076), (.106, 962, 620, .044, .056), (.112, 985, 655, .036, .038), (.116, 995, 695, .033, .034), (.120, 996, 740, .036, .037), (.122, 985, 778, .040, .044)], (640, 742), coxa_)
pata(m, R, 'mao', .087, 706, 602, 756, .062, creme, roxo); pata(m, R, 'pe', .123, 1026, 936, 758, .060, creme, roxo); anel(m, 'mao', p(.084, 684, 738), .047, .017, pess); anel(m, 'pe', p(.120, 996, 738), .047, .017, pess)
# ---- mantilha: gola na frente, manto atras, saia verde embaixo
def pano(c, s):
    def f(t): t.cor(c); t.cor(s, t.n[..., 1] < .10); t.cor(PS, t.beira < .013); return t.img
    return f
def saia(t): t.cor(VD); t.cor(CR, abs(t.c - .5) < .16 * t.r); t.cor(PS, (t.r > .88) | (t.c > .94)); return t.img
chapa(m, 'tronco', pontos(R, [[(.006, 596, 488), (.062, 612, 450), (.094, 664, 420), (.086, 728, 398), (.010, 778, 396)], [(.020, 588, 500), (.098, 602, 474), (.136, 662, 452), (.132, 725, 452), (.064, 785, 408)], [(.030, 588, 512), (.122, 598, 496), (.160, 660, 500), (.176, 738, 548), (.100, 792, 442)]]), .012, pano(RX, RXE), (.5, 1, .3), True, 1.8)
chapa(m, 'quadril', pontos(R, [[(.108, 830, 478), (.114, 880, 485), (.112, 940, 475), (.088, 1005, 500)], [(.142, 845, 530), (.152, 895, 560), (.148, 950, 560), (.112, 1005, 530)], [(.150, 860, 550), (.168, 905, 592), (.168, 946, 634), (.142, 968, 575)]]), .010, saia, (1, .3, 0), True, 1.8)
chapa(m, 'quadril', [inteira(R, l) for l in ([(0, 788, 408), (.060, 794, 425), (.112, 815, 462)], [(0, 850, 430), (.095, 850, 448), (.150, 855, 512)], [(0, 890, 434), (.100, 890, 452), (.160, 884, 545)], [(0, 945, 430), (.102, 945, 448), (.146, 942, 494)], [(0, 1000, 444), (.092, 998, 462), (.122, 990, 500)], [(0, 1034, 490), (.066, 1030, 506), (.096, 1016, 528)])], .012, pano(RX, RXE), (0, 1, 0), False, 1.8)
bola(m, 'tronco', p(0, 590, 498), .024, pess, n=8); no = V(*p(0, 780, 398)); [laco(m, 'tronco', no + V(.040 * s, .010, 0), .028, .0095, pess, (1, 0, .3 * s), .85, 7) for s in (1, -1)]; bola(m, 'tronco', no, .023, pess, n=8); friso(m, 'tronco', [no, no + V(.050, -.040, -.030), no + V(.085, -.110, -.040)], .0085, pess, True, 5)
# ---- vela
A_, B_, C_, D_ = (R.p(*q) for q in ((.030, 812, 398), (.050, 877, 322), (.085, 1058, 272), (.075, 968, 418)))
def ve(t): t.cor(VD); t.cor(CR, abs(t.c - .45 + .25 * t.r) < .11); return t.img
chapa(m, 'vela1', [[A_, A_ + (D_ - A_) * .5 + V(0, .018, 0), D_], [B_, (B_ + D_) / 2 + V(.01, .02, .02), D_ + (C_ - D_) * .35 + V(0, 0, .035)], [B_ + (C_ - B_) * .55, (B_ + C_ + D_) / 3 + V(0, .035, -.02), D_ + (C_ - D_) * .7 + V(0, 0, .030)], [C_ - V(0, .006, -.02), C_ - V(0, .010, -.014), C_ - V(0, .02, -.010)]], .010, ve, (1, 0, 0), False, 1.6)
for q in ([A_, B_, C_ + V(0, 0, -.018)], [D_, D_ + (C_ - D_) * .5 + V(0, 0, .040), C_]): friso(m, 'vela1', q, .0120 if q[0] is A_ else .0075, pess, False, 7)
for q, r in ((B_, .020), (C_, .021), (D_, .014)): bola(m, 'vela1', q, r, pess, n=8)
# ---- cauda trancada e folhas
Q = [p(0, X, Y) for X, Y in ((1018, 540), (1050, 580), (1095, 606), (1135, 592), (1160, 562))]; m.osso('cauda1', 'quadril', Q[0]); m.osso('cauda2', 'cauda1', Q[2]); m.osso('fita1', 'cauda2', Q[4])
tranca(m, 'cauda1', Q[:3], .030, roxo, .034); tranca(m, 'cauda2', Q[2:], .028, roxo, .034); bola(m, 'cauda1', p(0, 1030, 554), .034, pess, n=9); bola(m, 'fita1', p(0, 1155, 566), .030, pess, n=9)
def fo(t): t.cor(VD); t.cor(VDE, t.n[..., 1] < 0); return t.img
for s, L in ((1, [(.006, 1160, 560, 9), (.030, 1195, 488, 24), (.045, 1248, 464, 20), (.055, 1303, 448, 2)]), (-1, [(.006, 1165, 566, 9), (.030, 1225, 545, 22), (.045, 1285, 545, 20), (.055, 1340, 520, 2)])): lamina(m, 'fita1', [(*R.p(x * s, X, Y), r * R.k) for x, X, Y, r in L], .010, fo, (1, .4 * s, 0), .010, False, 1.6); friso(m, 'fita1', suave([R.p(x * s, X, Y - r * .92) for x, X, Y, r in L], 2), .0050, pess, False, 6)
src = open(AQUI + '/092_etrupim.py', encoding='utf8').read(); exec(compile(src[src.index('def salto('):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 24, .048, .038; OC, NO = rv.pousa(m, cara, .062 * RC.F, RC.p(0, 0, 281)[1], .018)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'd8283c', 'fbead2', '140a12', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('etrupim', OC, NO, KO, iris=[[244, 96, 100], [214, 44, 62], [132, 16, 40]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8, sobe=.013)
CARAS = rv.caras(dict(abre=1.8, bravo=.35, pupila=.75, boca=0, sorriso=0), bravo=dict(bravo=1.), assustado=dict(pupila=.5), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
