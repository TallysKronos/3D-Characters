"""963 Sondim, crianca Agua: tubarao-martelo de pe, anil e creme, com o martelo turquesa que sobe em dois chifres e os olhos amarelos nas pontas, sorriso de presas, lenco de corda vermelha com laco e duas pontas atras, pulseiras menta e um sino dourado pendurado em cada mao.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=833)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni, vira
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from potro import casco
from voo import poli, molde, anima_voa
from preguica import Peles, SV
import rosto_vivo as rv
from tiras import *
from polvo import no_redondo, anzol
from chas_vivo import tronco_
from sino import *
R = Regua(.0031, 1092, 437); K = R.k; m = Mascote('Sondim', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; I = np.interp
bipede(m, p(0, 1088, 330), p(0, 1092, 296), p(0, 1098, 200), p(38, 1106, 234), p(62, 1108, 262), p(82, 1108, 284), p(28, 1090, 340), p(36, 1086, 382), p(40, 1092, 420))
m.osso('queixo', 'cabeca', p(0, 1064, 164)); m.osso('sino', 'mao', p(90, 1108, 300), True); m.osso('laco', 'tronco', p(0, 1056, 234)); m.osso('fita1', 'tronco', p(-14, 1126, 220)); m.osso('fita2', 'tronco', p(4, 1128, 222))
# ---- corpo em pera, barriga creme em bico
TR = [(364, 1096, 1078, 0), (358, 1112, 1058, 22), (346, 1120, 1052, 47), (326, 1124, 1048, 53), (304, 1124, 1047, 47), (280, 1121, 1051, 39), (258, 1117, 1058, 34), (238, 1116, 1066, 36), (224, 1116, 1072, 32), (208, 1114, 1078, 22), (190, 1116, 1078, 20)]
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1088; t.cor(AN); t.cor(ANE, t.n[..., 1] < -.5); q = f & (a < I(Y, [190, 226, 250, 278, 298, 318, 352], [30, 26, 27, 22, 26, 22, 0])); t.cor(CR, q); t.cor(CRE, q & (abs(Y - 303) < 1.2) & (a < 20)); t.cor(CR, f & risco(a, Y, [(22, 316, .5), (33, 319, 4), (43, 329, 6.5), (48, 344, 4), (49, 358, .4)]))
    t.cor(CR, ~f & poli(a, Y, [(0, 262), (14, 246), (22, 262), (20, 282), (32, 296), (30, 318), (20, 334), (20, 316), (10, 306), (-1, 306)])); return t.img
tronco_(m, R, TR, (330, 300), pele, 2.)
def per(t): Y = R.Y(t.y); t.cor(AN); t.cor(ANE, t.n[..., 0] * np.sign(t.x) < -.6); return t.img
tubo_(P, ['coxa', 'canela'], [(26, 1090, 334, 25, 30), (31, 1088, 352, 24, 29), (36, 1086, 370, 17, 22), (39, 1087, 388, 13, 17), (40, 1091, 404, 13, 16), (41, 1094, 420, 16, 18), (42, 1094, 430, 17, 18)], per, 13, cortes=(.50,), par=True)
def pe_(t): t.cor(AN); g = abs(np.sin(np.radians(t.w - 90) * 1.5)); q = (t.s > .44 + .24 * g) & (t.n[..., 1] > -.6); t.cor(CR, q); t.cor(TINTA, q & (abs(t.w - 90) < 5)); return t.img
tubo_(P, ['pe'], [(38, 1110, 424, 15, 12), (44, 1092, 422, 21, 15), (56, 1062, 427, 26, 10), (66, 1036, 431, 25, 6), (72, 1018, 434.5, 15, 2.5)], pe_, 14, (0, 1, 0), par=True, ini=True, dens=2.2)
# ---- bracos finos, pulseira e mao fechada
tubo_(P, ['braco', 'antebraco'], [(26, 1104, 226, 12, 14), (40, 1106, 236, 13, 14), (54, 1108, 252, 11.6, 12), (66, 1108, 268, 11, 11), (80, 1108, 284, 11, 11)], lambda t: (t.cor(AN), t.cor(ANE, t.n[..., 1] < -.55), t.img)[-1], 11, cortes=(.52,), par=True)
d_ = uni(V(.62, -.72, 0)); c_ = V(*p(72, 1108, 274)); m.tubo('antebraco', [(*(c_ + d_ * h * K), r * K, r * K) for h, r in ((-8, 13), (-6, 18), (0, 20), (6, 18), (8, 13))], menta, 14, par=True, tang=[tuple(d_)] * 5)
elip(m, 'mao', p(89, 1107, 293), (17 * K, 16 * K, 17 * K), anil, True, 12)
for i in range(4): elip(m, 'mao', p(82 + 5.4 * i, 1093 + abs(i - 1.5), 296), (4.4 * K, 9 * K, 6.4 * K), anil, True, 8)
# ---- sinos pendurados
aro(P, 'sino', elipse_((91, 1108, 312), (15, 0, 0), (0, 0, 21), 10), 5.6, True, 7, 8); Sino(P, 'sino', (93, 1109, 335), (.03, -1, .16), 47, 62, True, ck=.36, badalo=(1.03, 12), n=20)
# ---- lenco de corda
aro(P, 'tronco', elipse_((0, 1096, 212), (40, 0, 0), (0, 36, -10), 14), 12, False, 13, 10); no_redondo(P, 'laco', (0, 1052, 230), 14, 8.6, trama(1.4))
borla(P, ['laco'], [(5, 1050, 238, 6, 5), (12, 1046, 256, 11, 6), (18, 1042, 276, 15, 7), (21, 1042, 294, 16, 7)], True, n=12)
borla(P, ['fita1'], [(-12, 1130, 222, 7, 4), (-40, 1144, 224, 9, 4), (-72, 1160, 226, 12, 5), (-104, 1176, 240, 16, 5), (-128, 1186, 268, 18, 5)], olha=(.3, .5, -1), n=10); borla(P, ['fita2'], [(2, 1132, 224, 7, 4), (4, 1146, 244, 11, 5), (0, 1160, 268, 15, 6), (-6, 1176, 292, 18, 6)], olha=(.2, .4, -1), n=10); bolota(P, 'tronco', (0, 1134, 212), 13)
# ---- cabeca: rosto creme embaixo e martelo em cima
C = Riso(P, [((0, 150, 1096), (45, 32, 42, 48, 48), 2.1), ((0, 164, 1060), (38, 17, 30, 33, 40), 2.3)], 1100., 1000., ([1030, 1100], [164, 152]), (174, 30, 17)); C.alto = 9.
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AN); t.cor(ANE, (t.n[..., 1] < -.5) & (X > 1086)); b = I(Y, [140, 160, 172, 180, 184, 190, 200], [1078, 1082, 1084, 1080, 1090, 1082, 1086]); q = (X < b) & (Y > 146); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.75)); f = X < 1070
    t.cor(TINTA, f & poli(a, Y, [(9, 163.5), (33, 146), (33, 161), (20, 165.5)])); t.cor(c1('fcaa1e'), f & poli(a, Y, [(13, 162.4), (31, 149.6), (31, 159.4), (20, 163.4)])); C.boca(t, X, Y, a, 1062, TINTA, BOCA, LING); dentada(C, t, X, Y, a, 1062, [(13, 3.4, 7), (21, 2.8, 5.5)], [(16, 2.8, 5)]); return t.img
C.pele((C.costas(), 1138, 1130, 1118, 1104, 1090, 1078, 1066, 1055, 1046, 1039, 1035, 1031, 1029, C.ponta()), cara, 3.4); C.tampa(lambda t: t.cor(CR).img)
MA = [(0, 1078, 134, 16, 62, 19), (15, 1080, 130, 16, 52, 11), (38, 1088, 130, 16, 45, 7), (62, 1104, 134, 17, 40, 9), (88, 1126, 132, 22, 37, 2), (109, 1144, 128, 26, 38, 0), (122, 1154, 113, 24, 38, 0), (123, 1158, 95, 19, 34, 0), (113, 1152, 80, 14, 26, 0), (96, 1140, 70, 9, 16, 0), (68, 1124, 64, 0, 0, 0)]
BO = []; GM = martelo(P, MA, [(0, 168), (8, 158), (18, 148), (40, 142), (62, 138), (90, 137), (106, 122), (150, 116)], 20, BO)
pinta, KO, OC, NO, OL = olhao(P, GM, (99, 1150, 130), (.56, -.02, .83), 19.5, 19.5, 0, '272a72'); BO.append(OC)
# ---- movimento: passo saltitante de sino; roda e bate os dois
nivela(m, 'sino_E'); nivela(m, 'sino_D'); cs, fs = repouso(m); sn = lambda z, x=0: {'sino_E': (x, 0, z), 'sino_D': (x, 0, -z)}
def toca(Z, pn):
    arma = {**dois(m, (.92, .10, -.30), (.85, .10, -.25)), **pes((.08, 0, .10, 0), (.12, 0, -.20, 8)), 'baixa': .22, 'tronco': (-10, 0, 0), 'cabeca': (6, 0, 0), **sn(30, 10)}
    bate = {**dois(m, (.45, -.20, .85), (-.35, -.05, .95)), **pes((.08, 0, .34, 0), (.12, 0, -.34, 22)), 'baixa': .24, 'leva': .07, 'tronco': (12, 0, 0), 'cabeca': (-12, 0, 0), **sn(-34, -16)}; volta = {**bate, **dois(m, (.62, -.15, .75), (.05, 0, .95)), 'tronco': (6, 0, 0), **sn(16, -8)}
    return cena((0, Z), (.22, arma), (.34, {**arma, 'baixa': .27, 'tronco': (-13, 0, 0)}), (.43, bate, 'bate'), (.52, volta), (.60, bate, 'bate'), (.84, {**Z, 'baixa': .12}), (1, Z))
anima_bipede(m, (cs, fs), 'soco', 'costas', passo=24, cenas=dict(ataque=toca), mexe={'sino': (6, 0, 7), 'laco': (3, 0, 2), 'fita1': (4, 5, 4), 'fita2': (5, 3, 4)}, extra=dict(queda=lambda f: sn(0, -70 * min(1, max(0, (f - .30) / .22)))), tempos=dict(espera=2.4, andar=.85, ataque=1.25))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m)
MED = rv.medidas('sondim', OC, NO, KO, boca_(P, C), iris=IRIS, longe=5.); MED['olho'] = OL
CARAS = rv.caras(dict(abre=2.1, bravo=.5, pupila=.6, boca=1., sorriso=.4), feliz=dict(boca=1.), animado=dict(boca=1., bravo=.2), bravo=dict(bravo=1.3, boca=.8), assustado=dict(boca=.6, bravo=0, pupila=.4), triste=dict(bravo=0), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
