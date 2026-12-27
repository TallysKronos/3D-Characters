"""964 Batisca, jovem Agua: tubarao-martelo dancarina, magra e inclinada para a frente, com um sino pendurado em cada pulso, cachecol vermelho de pontas compridas e a cauda em S que sobe por tras da cabeca, amarrada por um laco, com as duas laminas da barbatana abertas no alto.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=786)."""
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
from polvo import no_redondo
from chas_vivo import tronco_
from sino import *
R = Regua(.0042, 1062, 475); K = R.k; m = Mascote('Batisca', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; I = np.interp
bipede(m, p(0, 1088, 350), p(0, 1078, 328), p(0, 1034, 268), p(28, 1040, 291), p(43, 1048, 308), p(57, 1032, 324), p(22, 1090, 354), p(32, 1066, 406), p(46, 1096, 450))
m.osso('queixo', 'cabeca', p(0, 986, 259)); m.osso('sino', 'mao', p(70, 1010, 338), True); m.osso('laco', 'tronco', p(0, 1004, 288)); m.osso('fita1', 'tronco', p(12, 1064, 278), True); m.osso('fita2', 'fita1', p(40, 1130, 318), True); m.osso('manga', 'antebraco', p(66, 1040, 318), True)
m.osso('cauda1', 'quadril', p(0, 1108, 350)); m.osso('cauda2', 'cauda1', p(0, 1158, 300)); m.osso('cauda3', 'cauda2', p(-24, 1136, 212)); m.osso('lamina1', 'cauda3', p(-72, 1050, 146)); m.osso('lamina2', 'cauda3', p(-66, 1062, 146))
# ---- corpo magro, barriga creme e marcas de onda no quadril
TR = [(368, 1104, 1086, 0), (362, 1114, 1070, 22), (348, 1116, 1060, 37), (332, 1104, 1051, 31), (316, 1088, 1036, 22), (302, 1076, 1020, 24), (290, 1068, 1010, 28), (280, 1056, 1006, 23), (270, 1044, 1006, 15), (256, 1038, 1010, 14)]
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < I(Y, [256, 290, 316, 348], [1024, 1038, 1060, 1086]); t.cor(AN); t.cor(ANE, t.n[..., 1] < -.5); t.cor(CR, f & (a < I(Y, [256, 276, 292, 312, 330, 350], [14, 12, 15, 12, 14, 0]))); t.cor(CR, f & risco(a, Y, [(16, 340, .4), (25, 342, 3), (32, 350, 4.6), (34, 362, .4)])); t.cor(CR, ~f & risco(a, Y, [(6, 336, .4), (12, 341, 4), (22, 342, 5), (28, 350, 4), (22, 357, 3.4), (16, 352, .6)])); return t.img
tronco_(m, R, TR, (344, 320), pele, 2.)
def per(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(AN); t.cor(ANE, (t.n[..., 0] * np.sign(t.x) < -.6)); fo = t.n[..., 0] * np.sign(t.x) > .2; t.cor(CR, fo & risco(X, Y, [(1078, 366, .5), (1084, 374, 4), (1096, 376, 6), (1104, 367, 5), (1099, 358, 3.4), (1092, 362, .6)])); return t.img
tubo_(P, ['coxa', 'canela'], [(22, 1096, 350, 18, 26), (27, 1090, 366, 20, 27), (31, 1078, 386, 17, 22), (34, 1070, 402, 12, 16), (38, 1078, 415, 9, 11.4), (42, 1090, 427, 8, 9.4), (46, 1093, 440, 9, 10), (48, 1090, 452, 12, 13)], per, 13, cortes=(.52,), par=True)
def pe_(t): t.cor(AN); g = abs(np.sin(np.radians(t.w - 90) * 1.5)); q = (t.s > .62 + .20 * g) & (t.n[..., 1] > -.6); t.cor(CR, q); t.cor(TINTA, (t.s > .5) & (abs(abs(t.w - 90) - 40) < 4) & (t.n[..., 1] > -.6)); return t.img
tubo_(P, ['pe'], [(42, 1108, 463, 11, 8), (47, 1094, 456, 16, 15), (56, 1066, 463, 21, 10), (68, 1032, 468.5, 22, 5.6), (75, 1008, 472.6, 14, 2.2)], pe_, 14, (0, 1, 0), par=True, ini=True, dens=2.2)
# ---- bracos, pulseira menta e corda no pulso
tubo_(P, ['braco', 'antebraco'], [(20, 1040, 287, 10, 12), (31, 1043, 293, 11, 12), (42, 1048, 307, 8.4, 9), (50, 1041, 317, 8, 8), (58, 1031, 326, 8, 8)], lambda t: (t.cor(AN), t.cor(ANE, t.n[..., 1] < -.55), t.img)[-1], 11, cortes=(.48,), par=True)
d_ = uni(V(*p(58, 1031, 326)) - V(*p(43, 1047, 309))); c_ = V(*p(49, 1041, 315)); m.tubo('antebraco', [(*(c_ + d_ * h * K), r * K, r * K) for h, r in ((-5, 8.6), (-4, 12), (0, 13.4), (4, 12), (5, 8.6))], menta, 13, par=True, tang=[tuple(d_)] * 5)
elip(m, 'mao', p(63, 1026, 332), (11.6 * K, 11 * K, 12 * K), anil, True, 11)
for i in range(4): elip(m, 'mao', p(58 + 3.6 * i, 1016 + abs(i - 1.5) * .7, 334), (3 * K, 6 * K, 4.6 * K), anil, True, 7)
bolota(P, 'antebraco', (58, 1034, 322), 7, None, True, 8, 5); borla(P, ['manga'], [(63, 1040, 318, 4, 3), (76, 1048, 312, 7, 3.4), (92, 1056, 320, 9, 4), (104, 1062, 340, 10, 4), (112, 1064, 362, 13, 4)], True, (.5, .3, .7), n=8)
aro(P, 'sino', elipse_((67, 1018, 342), (9, 0, 0), (0, 0, 12), 7), 3.6, True, 6, 6); Sino(P, 'sino', (72, 1012, 354), (.05, -1, .16), 43, 60, True, ck=.36, badalo=(1.04, 10), n=16)
# ---- cachecol
aro(P, 'tronco', elipse_((0, 1032, 274), (25, 0, 0), (0, 29, -9), 10), 8, False, 11, 8); no_redondo(P, 'laco', (0, 1000, 286), 9, 6, trama(1.4))
borla(P, ['laco'], [(3, 999, 291, 4, 3), (7, 997, 304, 7, 4), (11, 998, 320, 9, 4.6), (13, 1000, 338, 11, 5)], True, n=11); bolota(P, 'tronco', (0, 1062, 270), 8)
borla(P, ['fita1', 'fita2'], [(6, 1062, 274, 4, 3), (18, 1086, 288, 7, 3.4), (30, 1112, 306, 9, 3.8), (42, 1140, 322, 10, 4), (54, 1168, 330, 11, 4), (66, 1194, 346, 14, 4)], True, (.55, .6, -.3), (.55,), 8); borla(P, ['fita1', 'fita2'], [(3, 1062, 276, 4, 3), (9, 1080, 298, 7, 3.4), (16, 1102, 326, 9, 3.8), (24, 1126, 352, 10, 4), (32, 1150, 374, 11, 4), (38, 1162, 402, 14, 4)], True, (.8, .3, -.3), (.55,), 8)
# ---- cauda em S com ondas, laco e duas laminas
def cau(t):
    s, w = t.s, t.w; t.cor(AN); t.cor(ANE, (w > 240) & (w < 300)); l = np.minimum(abs(w - 90), abs(w - 270)); d = np.where(w > 180, 360 - w, w); t.cor(TQ, (d < 40 * np.clip((s - .12) * 5, 0, 1)) & (s < .86)); x = l * .55
    for c, e in ((.30, 1), (.52, 1), (.72, .8)): t.cor(CR, risco((s - c) * 260, x - 6, [(-34 * e, 14, .5), (-20 * e, 6, 7 * e), (0, 0, 10 * e), (14 * e, 6, 8 * e), (12 * e, 16, 5 * e), (2, 15, .6)]))
    return t.img
tubo_(P, ['cauda1', 'cauda2', 'cauda3'], [(0, 1094, 352, 25, 21), (0, 1122, 350, 24, 19), (0, 1146, 334, 23, 18), (-1, 1160, 304, 23, 18), (-5, 1160, 270, 21, 17), (-16, 1146, 232, 18, 15), (-34, 1118, 200, 14, 12), (-52, 1088, 176, 11, 10), (-68, 1056, 152, 10, 9), (-74, 1048, 142, 10, 8)], cau, 14, (1, 0, .3), (.30, .62), v=2, dens=2.)
D_ = (.72, 0, .70)
def lam(t):
    s, w = t.s, t.w; q = np.cos(np.radians(w)); t.cor(AN); t.cor(TQ, (s > .60 + .16 * q) | (q > .52) & (s > .10)); t.cor(TQL, (q > .86) & (s > .16)); x, y = (s - .40) * 150, -q * 22; t.cor(CR, risco(x, y, [(-46, 4, .5), (-30, -1, 4), (-14, -4, 6), (4, -5, 7), (18, 1, 6), (15, 10, 5), (5, 9, 3.4), (3, 3, .6)])); t.cor(CR, risco(x, y, [(-44, 12, .5), (-24, 10, 3.4), (-8, 12, 3), (2, 16, .4)])); return t.img
tubo_(P, ['lamina1'], [(-74, 1044, 150, 7, 7), (-86, 1030, 128, 14, 6), (-92, 1022, 100, 20, 5), (-86, 1026, 72, 24, 4.4), (-64, 1046, 48, 21, 4), (-30, 1078, 30, 12, 3), (18, 1124, 20, 0, 0)], lam, 14, D_, fim=False, v=2, dens=2.2); tubo_(P, ['lamina2'], [(-72, 1056, 148, 7, 7), (-60, 1072, 122, 13, 6), (-38, 1096, 98, 19, 5), (-8, 1124, 82, 23, 4.4), (32, 1160, 80, 21, 4), (68, 1190, 98, 12, 3), (96, 1210, 130, 0, 0)], lam, 14, D_, fim=False, v=2, dens=2.2)
no_redondo(P, 'cauda3', (-70, 1053, 151), 12, 8.4, trama(1.4)); aro(P, 'cauda3', elipse_((-72, 1051, 148), (13, 0, 5), (0, 13, 4), 7), 5.4, False, 8, 7)
for L in ([(-78, 1048, 153, 4, 4), (-92, 1044, 160, 8, 5), (-106, 1040, 174, 12, 6), (-114, 1038, 194, 15, 7)], [(-60, 1060, 154, 4, 4), (-44, 1074, 160, 8, 5), (-28, 1090, 172, 12, 6), (-18, 1102, 190, 15, 7)]): borla(P, ['cauda3'], L, False, D_, n=11)
# ---- cabeca
C = Riso(P, [((0, 243, 1018), (26, 20, 21, 32, 28), 2.1), ((0, 254, 988), (20, 9, 14, 25, 34), 2.2)], 1022., 940., ([975, 1025], [255, 246]), (257, 16, 9)); C.alto = 5.
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AN); t.cor(ANE, (t.n[..., 1] < -.5) & (X > 1012)); b = I(Y, [236, 246, 252, 256, 260, 266, 280], [1002, 1008, 1014, 1006, 1016, 1008, 1010]); q = (X < b) & (Y > 240); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.8)); f = X < 1000
    t.cor(TINTA, f & poli(a, Y, [(5, 253), (19, 243), (19.4, 251), (11, 254.6)])); t.cor(c1('fcaa1e'), f & poli(a, Y, [(7, 252.4), (18, 244.8), (18.2, 250.4), (11.4, 253.4)])); C.boca(t, X, Y, a, 996, TINTA, BOCA, LING); dentada(C, t, X, Y, a, 996, [(4, 2, 2.6), (8, 2, 3.4), (12, 1.8, 3)], [(6, 1.8, 2.6), (10, 1.6, 2.4)]); return t.img
C.pele((C.costas(), 1040, 1032, 1022, 1012, 1003, 994, 986, 979, 973, 969, 966, C.ponta()), cara, 3.8); C.tampa(lambda t: t.cor(CR).img)
MA = [(0, 1008, 239, 10, 49, 12), (11, 1009, 236, 10, 41, 7), (27, 1014, 233, 9, 33, 6), (44, 1020, 232, 9.6, 25, 5), (59, 1025, 230, 13, 22, 1), (71, 1029, 226, 16, 23, 0), (78, 1031, 217, 14.6, 22, 0), (77, 1031, 207, 11, 18, 0), (70, 1028, 200, 7.4, 13, 0), (61, 1022, 196, 4, 8, 0), (47, 1014, 193, 0, 0, 0)]
BO = []; GM = martelo(P, MA, [(0, 260), (6, 252), (14, 244), (26, 238), (42, 235), (58, 235), (68, 223), (92, 218)], 13, BO, fio=1.2, v_=(8, 15), dens=3.4)
pinta, KO, OC, NO, OL = olhao(P, GM, (70, 1031, 229), (.60, -.02, .80), 12.4, 12.4, 0, '272a72'); BO.append(OC)
# ---- movimento: danca de sinos; pirueta com a cauda chicoteando por cima
nivela(m, 'sino_E'); nivela(m, 'sino_D'); cs, fs = repouso(m); sn = lambda z, x=0: {'sino_E': (x, 0, z), 'sino_D': (x, 0, -z)}
def danca(Z, pn):
    arma = {**dois(m, (.95, .15, -.20), (.90, .30, -.10)), **pes((.06, 0, .10, 0), (.10, 0, -.22, 10)), 'baixa': .24, 'leva': -.04, 'tronco': (-12, -24, 0), 'cabeca': (8, 26, 0), 'cauda1': (12, 0, 0), 'cauda2': (10, 0, 0), 'cauda3': (12, 0, 0), **sn(34, 12)}
    bate = {**aponta(m, 'D', (.40, -.05, .92), (-.30, .05, .95)), **aponta(m, 'E', (.95, .20, -.30), (.90, .30, -.20)), **pes((.06, 0, .30, 0), (.10, 0, -.40, 24)), 'baixa': .26, 'leva': .09, 'tronco': (14, 26, 0), 'cabeca': (-10, -26, 0), 'cauda1': (-14, 0, 0), 'cauda2': (-16, 0, 0), 'cauda3': (-20, 0, 0), 'sino_D': (-62, 0, 0), 'sino_E': (0, 0, 40)}
    dois_ = {**bate, **aponta(m, 'E', (.40, -.05, .92), (-.30, .05, .95)), **aponta(m, 'D', (.95, .20, -.30), (.90, .30, -.20)), 'tronco': (14, -26, 0), 'cabeca': (-10, 26, 0), 'sino_E': (-62, 0, 0), 'sino_D': (0, 0, -40)}
    return cena((0, Z), (.20, arma), (.32, {**arma, 'baixa': .29}), (.42, bate, 'bate'), (.50, {**bate, 'leva': .10}), (.60, dois_, 'bate'), (.70, {**dois_, 'baixa': .29}), (.88, {**Z, 'baixa': .12}), (1, Z))
anima_bipede(m, (cs, fs), 'garra', 'joelho', passo=27, cenas=dict(ataque=danca), troca=dict(queda=cede(m, cs, fs, (.92, .22, .30), (.90, .10, .42), -18)), mexe={'sino': (6, 0, 6), 'laco': (3, 0, 2), 'fita1': (4, 4, 3), 'fita2': (6, 5, 5), 'manga': (5, 0, 5), 'cauda1': (2, 0, 3), 'cauda2': (3, 0, 4), 'cauda3': (4, 3, 4), 'lamina1': (3, 0, 4), 'lamina2': (-3, 0, -4)}, tempos=dict(espera=2.6, andar=.85, ataque=1.35))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m)
MED = rv.medidas('batisca', OC, NO, KO, boca_(P, C, 4), iris=IRIS, longe=5.4); MED['olho'] = OL
CARAS = rv.caras(dict(abre=2.1, bravo=.6, pupila=.6, boca=.9, sorriso=.4), feliz=dict(boca=1.), animado=dict(boca=1., bravo=.2), bravo=dict(bravo=1.4, boca=.8), assustado=dict(boca=.6, bravo=0, pupila=.4), triste=dict(bravo=0), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
