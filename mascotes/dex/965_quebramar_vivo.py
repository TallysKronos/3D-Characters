"""965 Quebramar, adulto Agua: tubarao-martelo colosso, com dois sinos de templo no lugar das maos, gola de espuma nos ombros, peitoral turquesa em V, corda de no enorme na cintura com borlas e guizo, abas no quadril, caneleiras e patas de tres garras.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=797.5)."""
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
from dragao_pipa import rente_
from sino import *
R = Regua(.0096, 1066, 395); K = R.k; m = Mascote('Quebramar', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; I = np.interp
bipede(m, p(0, 1066, 276), p(0, 1066, 252), p(0, 1074, 168), p(66, 1080, 196), p(94, 1084, 222), p(106, 1084, 246), p(42, 1062, 288), p(72, 1060, 338), p(86, 1066, 376))
m.osso('queixo', 'cabeca', p(0, 1046, 163)); m.osso('laco', 'quadril', p(0, 1008, 268)); m.osso('fita1', 'laco', p(12, 1006, 280), True); m.osso('guizo', 'laco', p(0, 1006, 284)); m.osso('fita2', 'quadril', p(8, 1124, 262), True); m.osso('manga', 'antebraco', p(126, 1080, 226), True)
ESP, ESPE = c1('fafdff'), c1('9cd6f2')
# ---- tronco de colosso
TR = [(300, 1090, 1040, 0), (293, 1110, 1026, 38), (278, 1117, 1021, 56), (246, 1114, 1018, 48), (230, 1124, 1014, 55), (214, 1134, 1011, 67), (199, 1136, 1012, 74), (187, 1130, 1018, 67), (177, 1117, 1028, 44), (167, 1108, 1036, 28), (155, 1102, 1042, 23)]; fr_ = rente_(TR, -1); tr_ = rente_([(q[0], q[2], q[1], q[3]) for q in TR], 1); na = lambda a, Y, h=2.: p(a, fr_(a, Y, h), Y)
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1066; t.cor(AN); t.cor(ANE, t.n[..., 1] < -.45); t.cor(CR, f & (a < I(Y, [150, 172, 184, 192], [22, 20, 14, 0]))); t.cor(CR, (X < 1088) & risco(a, Y, [(52, 210, .4), (47, 220, 4), (46, 230, 7), (52, 238, 5), (50, 250, 3), (43, 262, .5)])); t.cor(ANE, f & (a < .8) & (Y > 228) & (Y < 250)); return t.img
tronco_(m, R, TR, (276, 250), pele, 1.5)
def peito(t): t.cor(TQ); t.cor(TQL, t.r < .22); t.cor(TQE, t.r > .80); return t.img
for i, yb in enumerate((199, 209.5, 220)): chapa(m, 'tronco', [[na(a, yb - 15 * (1 - r) - .52 * abs(a), 7.4 - 1.9 * i + 1.4 * r) for a in np.linspace(-34 + 2 * i, 34 - 2 * i, 7)] for r in (0, .5, 1)], 2 * K, peito, (0, .2, 1), False, 1.8)
m.tubo('tronco', [(*na(a, Y, 2.4), 2.7 * K * w, 2.7 * K * w) for a, Y, w in SV([(-29, 236, .5), (-30, 229, 1), (-24, 223, 1), (-12, 223, 1), (0, 227.5, 1.1), (12, 223, 1), (24, 223, 1), (30, 229, 1), (29, 236, .5)], 2)], ouro, 7, livre=True)
def losango(t): t.cor(TQ); t.cor(TQE, t.c > .5); t.cor(TQL, abs(t.c - .5) < .05); return t.img
chapa(m, 'tronco', [[p(q * w, tr_(q * w, Y, 2.4) + (1.6 if q == 0 else 0), Y) for q in (-1, -.5, 0, .5, 1)] for Y, w in ((188, 25), (200, 21), (214, 12), (226, 5), (236, .4))], 2 * K, losango, (0, 0, -1), False, 1.6)
# ---- gola de espuma
def esp(t): t.cor(ESP); t.cor(ESPE, t.n[..., 1] < -.42); return t.img
tubo_(P, ['tronco'], [(32, 1016, 198, 6, 5), (52, 1018, 186, 12, 9), (80, 1036, 182, 14, 11), (90, 1070, 182, 14, 12), (82, 1110, 182, 14, 12), (50, 1132, 183, 14, 11), (-3, 1140, 184, 13, 10)], esp, 6, (.1, 1, 0), par=True, dens=1.2, ini=True)
def bolha(a, X, Y, r, vira=1):
    """Bolha de espuma com caracol de onda no lado de fora."""
    c = V(*p(a, X, Y)); e = uni(V(a, 14, .9 * (1072 - X))); h = uni(np.cross(e, (0, 1, 0))) * vira; b = uni(np.cross(h, e)); b = b if b[1] > 0 else -b
    def f(t):
        d = (np.stack([abs(t.x), t.y, t.z], -1) - c) / (r * K); x, y = d @ h, d @ b; t.cor(ESP); t.cor(ESPE, (d[..., 1] < -.62)); t.cor(ESPE, (d @ e > .1) & risco(x, y, [(-.80, -.20, .02), (-.35, -.55, .12), (.25, -.50, .17), (.52, -.05, .15), (.28, .32, .11), (-.10, .26, .08), (-.16, -.02, .05), (.04, -.10, .02)])); return t.img
    esfera(P, 'tronco', (a, X, Y), r, f, True, 8, 6)
for q in ((42, 1012, 200, 9), (60, 1012, 188, 14, -1), (86, 1030, 194, 13), (98, 1060, 184, 16), (100, 1096, 194, 13), (84, 1124, 184, 17), (56, 1144, 194, 13), (32, 1146, 182, 16, -1), (13, 1150, 196, 11), (72, 1040, 168, 11), (58, 1118, 166, 12)): bolha(*q)
for L in ([(58, 1014, 190, 7, 6), (48, 1008, 200, 7.4, 6), (38, 1008, 210, 6, 5), (32, 1009, 204, 4, 3.4), (37, 1008, 199, 1.4, 1.4)], [(92, 1048, 196, 8, 7), (90, 1036, 208, 8, 7), (80, 1030, 217, 6.4, 5), (72, 1031, 210, 4, 3.4), (78, 1030, 204, 1.4, 1.4)]): tubo_(P, ['tronco'], L, esp, 8, (0, 0, 1), par=True, dens=1.6)
# ---- pernas, caneleira em V e patas
def per(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; ex = t.n[..., 0] * np.sign(t.x); t.cor(AN); t.cor(ANE, (ex < -.6) & (Y > 300)); y0 = 356 - .52 * abs(a - 58) - .16 * abs(X - 1022); q = (Y > y0 - 12) & (Y < y0 + 2) & (ex > -.75); t.cor(TQ, q); t.cor(TQL, q & (Y < y0 - 9.6)); t.cor(TQE, q & (ex > .8))
    t.cor(CR, (ex > -.5) & risco(a, Y, [(82, 306, .5), (72, 304, 5), (60, 308, 8), (52, 318, 8), (56, 328, 6), (65, 326, 4), (64, 319, 2.4), (60, 319, .6)])); return t.img
tubo_(P, ['coxa', 'canela'], [(42, 1062, 284, 27, 38), (54, 1060, 302, 34, 44), (64, 1058, 322, 35, 44), (73, 1059, 341, 30, 37), (79, 1063, 356, 25, 31), (83, 1066, 370, 26, 31), (86, 1067, 382, 30, 33), (87, 1067, 392, 31, 33)], per, 13, cortes=(.48,), par=True, dens=1.6)
def pe_(t): t.cor(AN); g = abs(np.sin(np.radians(t.w - 90) * 1.5)); q = (t.s > .58 + .24 * g) & (t.n[..., 1] > -.6); t.cor(CR, q); t.cor(TINTA, (t.s > .55) & (abs(abs(t.w - 90) - 40) < 3) & (t.n[..., 1] > -.6)); return t.img
tubo_(P, ['pe'], [(82, 1096, 382, 24, 11), (86, 1078, 376, 32, 17), (92, 1048, 380, 36, 14), (98, 1022, 387, 33, 6.8), (101, 1007, 391.4, 22, 2.6)], pe_, 13, (0, 1, 0), par=True, ini=True, dens=1.8)
def aba(t): t.cor(TQ); g = t.r > .84; t.cor(TQL, g); t.cor(TQE, (t.c > .7) & ~g); return t.img
chapa(m, 'quadril', [[p(*q) for q in L] for L in ([(28, 1016, 274), (47, 1017, 274), (64, 1034, 274), (68, 1064, 274), (61, 1094, 274)], [(33, 1008, 285), (58, 1006, 286), (87, 1026, 288), (94, 1062, 287), (84, 1100, 285)], [(40, 1005, 298), (70, 1002, 304), (102, 1026, 308), (107, 1062, 304), (95, 1106, 299)])], 2.4 * K, aba, (.7, .2, .5), True, 1.6)
# ---- bracos e sinos
def br(t):
    X, Y = R.X(t.z), R.Y(t.y); fo = t.n[..., 0] * np.sign(t.x) > .15; t.cor(AN); t.cor(ANE, t.n[..., 1] < -.5); t.cor(CR, fo & risco(X, Y, [(1056, 226, .5), (1064, 217, 5), (1080, 210, 7), (1096, 211, 5), (1108, 220, .5)])); t.cor(TQ, fo & risco(X, Y, [(1062, 225, .5), (1074, 219, 3.4), (1086, 218, 3.4), (1100, 220, .5)])); return t.img
tubo_(P, ['braco', 'antebraco'], [(62, 1080, 192, 22, 26), (78, 1080, 200, 26, 31), (92, 1082, 215, 25, 30), (101, 1084, 230, 19, 23), (105, 1084, 242, 13, 16)], br, 11, (0, 0, 1), (.66,), True, dens=1.6)
S_ = Sino(P, 'mao', (107, 1084, 247), (.09, -1, .05), 52, 80, True, ck=.36, badalo=(1.02, 9.4), n=20, dens=2.)
aro(P, 'antebraco', elipse_((103, 1084, 233), (21, 0, -7), (0, 24, 2), 8), 5.6, True, 11, 6, 2)
P.fio('manga', [(118, 1072, 236), (126, 1070, 225), (140, 1070, 224), (149, 1070, 233), (150, 1070, 244)], 5, trama(4), True, 7); bolota(P, 'manga', (150, 1070, 246), 7, None, True, 8, 5); borla(P, ['manga'], [(150, 1070, 250, 4, 4), (153, 1070, 262, 8, 6), (156, 1070, 282, 11, 8)], True, n=9)
# ---- corda da cintura, no, borlas e guizo
for Y, d in ((255, -2), (268, 2)): aro(P, 'quadril', elipse_((0, 1067, Y), (59, 0, 0), (0, 53, d), 12), 8.4, False, 17, 7, 2)
for s in (-1, 1): aro(P, 'laco', elipse_((s * 24, 1005, 261), (20, -4 * s, 3 * s), (0, 0, 13), 6), 7.2, False, 8, 7)
no_redondo(P, 'laco', (0, 1000, 266), 14, 9, trama(1.4)); bolota(P, 'laco', (13, 1000, 279), 9, None, True, 9, 6)
borla(P, ['fita1'], [(14, 1000, 283, 7, 7), (22, 999, 300, 12, 9), (28, 1000, 328, 16, 12), (31, 1002, 360, 20, 14)], True, n=10); P.fio('guizo', [(0, 1001, 278), (0, 1001, 290)], 3, verm, False, 6); Sino(P, 'guizo', (0, 1001, 294), (0, -1, .1), 14, 20, False, ck=.4, badalo=(1.05, 5.6), n=10, dens=2.4)
bolota(P, 'quadril', (0, 1126, 260), 15); borla(P, ['fita2'], [(8, 1127, 266, 7, 6), (15, 1134, 284, 12, 8), (22, 1141, 308, 16, 10), (26, 1145, 336, 20, 12)], True, (0, .2, -1), n=9)
# ---- cabeca
C = Riso(P, [((0, 148, 1074), (28, 20, 28, 34, 36), 2.1), ((0, 160, 1046), (25, 12, 19, 25, 36), 2.2)], 1080., 1000., ([1030, 1080], [160, 150]), (164, 19, 11)); C.alto = 6.
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AN); t.cor(ANE, (t.n[..., 1] < -.5) & (X > 1072)); b = I(Y, [140, 154, 162, 168, 173, 180, 190], [1056, 1062, 1070, 1060, 1072, 1060, 1064]); q = (X < b) & (Y > 146); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.8)); f = X < 1058
    t.cor(TINTA, f & poli(a, Y, [(6, 160), (22, 148), (22.6, 157), (13, 161)])); t.cor(c1('fcaa1e'), f & poli(a, Y, [(8.4, 159), (21, 149.8), (21.2, 156), (13.4, 159.8)])); C.boca(t, X, Y, a, 1052, TINTA, BOCA, LING); dentada(C, t, X, Y, a, 1052, [(3.2, 2.4, 3), (8, 2.6, 4.4), (13, 2.2, 3.6)], [(6, 2.2, 3), (11, 2, 2.8)]); return t.img
C.pele((C.costas(), 1100, 1086, 1072, 1060, 1049, 1039, 1032, 1027, 1024, C.ponta()), cara, 2.4); C.tampa(lambda t: t.cor(CR).img)
MA = [(0, 1064, 143, 11, 46, 14), (9, 1065, 139, 12.6, 40, 8), (18, 1068, 137, 13, 35, 6), (36, 1078, 137, 10, 28, 4), (62, 1092, 136, 9, 22, 1), (84, 1104, 135, 11, 20, 0), (98, 1111, 132, 13, 19, 0), (106, 1114, 124, 12, 18, 0), (105, 1112, 116, 8.4, 14, 0), (97, 1106, 111.6, 5, 9, 0), (82, 1096, 109.6, 0, 0, 0)]
BO = []; GM = martelo(P, MA, [(0, 166), (6, 159), (16, 149), (32, 142), (60, 141), (82, 140), (94, 129), (120, 125)], 11, BO, fio=1.2, v_=(17, 21), dens=2.4)
pinta, KO, OC, NO, OL = olhao(P, GM, (94, 1112, 134), (.62, -.02, .78), 10.6, 10.6, 0, '272a72'); BO.append(OC)
# ---- movimento: guarda larga; arma o sino la atras e golpeia com a boca dele para a frente
cs, fs = repouso(m)
def sinada(Z, pn):
    arma = {**mira(m, mira(m, {**pes((.10, 0, .14, 0), (.14, 0, -.24, 6)), 'baixa': .20, 'leva': -.05, 'quadril': (0, 16, 0), 'tronco': (-6, 20, 0), 'cabeca': (4, -32, 0)}, 'E', (.80, -.30, -.55), (.35, -.45, .82)), 'D', (.62, -.60, .50), (.25, -.90, .35)), 'fita1': (6, 0, 0)}
    bate = {**mira(m, mira(m, {**pes((.10, 0, .42, 0), (.14, 0, -.44, 22)), 'baixa': .30, 'leva': .12, 'quadril': (3, -14, 0), 'tronco': (10, -20, 0), 'cabeca': (-10, 32, 0)}, 'E', (.34, -.10, .94), (.05, .06, 1.)), 'D', (.80, -.50, -.35), (.60, -.78, .10)), 'fita1': (-16, 0, 0), 'fita2': (18, 0, 0)}
    treme = {**mira(m, bate, 'E', (.40, -.08, .90), (.12, .16, .98)), 'leva': .08, 'tronco': (5, -16, 0)}
    return cena((0, Z), (.24, arma), (.37, {**arma, 'baixa': .28, 'tronco': (-9, 26, 0)}), (.45, bate, 'bate'), (.52, treme, 'bate'), (.58, bate, 'bate'), (.65, {**treme, 'leva': .10}), (.86, {**Z, 'baixa': .12}), (1, Z))
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=15, pesado=.8, cenas=dict(ataque=sinada), troca=dict(vitoria=lambda f: {**dois(m, (.92, -.15, .20), (.80, .10, .55))}, queda=cede(m, cs, fs, (.88, -.42, .10), (.72, -.62, .30), -16)), tempos=dict(ataque=1.5, espera=2.9), mexe={'laco': (1, 0, 0), 'fita1': (3, 0, 2), 'fita2': (3, 0, 2), 'guizo': (6, 0, 7), 'manga': (4, 0, 5)})
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m)
MED = rv.medidas('quebramar', OC, NO, KO, boca_(P, C, 4), iris=IRIS, longe=6.); MED['olho'] = OL
CARAS = rv.caras(dict(abre=2., bravo=.8, pupila=.55, boca=1., sorriso=.4), feliz=dict(boca=1.), animado=dict(boca=1., bravo=.4), bravo=dict(bravo=1.5, boca=1.), assustado=dict(boca=.6, bravo=.1, pupila=.4), triste=dict(bravo=.1), ferido=dict(boca=.6))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
