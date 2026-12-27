"""271 Cervoraculo, bebe: rosto de cervo dobrado em papel como uma pipa, simbolo de olho fechado na testa, olhos roxos, orelhas verdes de dobradura que batem como asas, no e cordao verdes com folha de duas pontas. A boca e so um traco: nao abre.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=796). O cordao vai na diagonal: a ficha o mostra de lado na frente e no perfil."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from canino_vivo import corpo, perna
from voo import poli, molde, anima_voa
import rosto_vivo as rv
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
_CR, _VD = ('fdeedd', 'cbb3a2'), ('3f7a48', '27502f')
creme, verde = (dupla(*c) for c in (_CR, _VD)); CR, CRE, VD, VDE, TINTA, LIN = map(c1, (*_CR, *_VD, '26282c', '7c685e'))
R = Regua(.0027, 1049, 442); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Cervoraculo bebe', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
m.osso('cabeca', None, p(0, 1052, 270)); m.osso('asa', 'cabeca', p(50, 1066, 230), True); m.osso('cauda1', 'cabeca', p(0, 1049, 373)); m.osso('cauda2', 'cauda1', p(66, 1122, 377))
def bola(o, c, r, cor, par=False, n=12):
    """Bolinha com mais aneis que elip, para o no nao ficar quadrado."""
    q = np.radians([-90, -65, -40, -14, 14, 40, 65, 90]); m.tubo(o, [(c[0], c[1] + r * np.sin(g), c[2], r * np.cos(g) * (abs(g) < 1.5), r * np.cos(g) * (abs(g) < 1.5)) for g in q], cor, n, (0, 0, 1), par, livre=not par, tampa=False, tang=[(0, 1, 0)] * 8)
# ---- rosto de dobradura: vertices da ficha, da frente para tras, nivel por nivel
NV = [(186, [(0, 1048), (0, 1049), (0, 1050), (0, 1051), (0, 1052)]), (220, [(0, 1025), (22, 1036), (47, 1060), (30, 1076), (0, 1086)]), (245, [(0, 1007), (20, 1015), (66, 1082), (40, 1096), (0, 1108)]), (261, [(0, 996), (13, 1001), (85, 1093), (46, 1108), (0, 1121)]), (267, [(0, 991), (11, 996), (87, 1095), (46, 1109), (0, 1122)]), (280, [(0, 985.5), (8.5, 990), (76, 1091), (42, 1105), (0, 1116)]), (290, [(0, 988), (9.5, 994), (69, 1087), (38, 1100), (0, 1110)]), (298, [(0, 999), (11, 1005), (63, 1083), (35, 1095), (0, 1105)]), (303, [(0, 1011), (11, 1016), (59, 1080), (33, 1091), (0, 1101)]), (335, [(0, 1031), (8, 1034), (33, 1064), (18, 1071), (0, 1078)]), (369, [(0, 1046), (1.5, 1047), (3, 1049), (1.5, 1051), (0, 1052)])]
linha = lambda a, Y, a0, Y0, a1, Y1: abs((a - a0) * (Y1 - Y0) - (Y - Y0) * (a1 - a0)) / np.hypot(a1 - a0, Y1 - Y0)
def rosto(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < np.interp(a, (0, 87), (1050, 1094)); t.cor(CR); b = f & (Y > np.interp(a, (0, 12, 34, 87), (300, 299, 296, 267))); t.cor(CRE, b & ~poli(a, Y, [(9, 306), (40, 300), (6, 362)])); t.cor(CRE, ~f & (Y > 262)); t.cor(LIN, ~f & (a < .8) | ~f & (abs(Y - 247 - a * .22) < .8))
    t.cor(LIN, f & (linha(a, Y, 47, 220, 0, 276) < .75) & (Y > 220) & (Y < 273)); t.cor(LIN, f & (linha(a, Y, 87, 266, 45, 259) < .75) & (a > 46)); t.cor(LIN, f & (linha(a, Y, 87, 267, 36, 283) < .7) & (a > 38)); t.cor(LIN, f & (a < .7) & ((Y < 206) & (Y > 188) | (Y > 303)))
    h = np.sqrt(np.clip(1 - (a / 28) ** 2, 0, 1)) ** 1.5; h2 = np.sqrt(np.clip(1 - (a / 21) ** 2, 0, 1)) ** 1.5; t.cor(TINTA, f & (abs(Y - 221) < 11.5 * h) & ~(abs(Y - 221) < 7.6 * h2))
    t.cor(TINTA, f & (Y > 277.5) & (a < 5.6 - .95 * (Y - 277.5)) & (Y < 284)); t.cor(TINTA, f & (a < .7) & (Y > 282) & (Y < 288)); t.cor(TINTA, f & (abs(Y - 289.6 + .075 * (a - 5.5) ** 2 - 1) < .9) & (a < 11.5)); return t.img
def meio_(L):      # dois pontos a mais por lado, para o olho assentar
    q = [np.array(x, float) for x in L]; return [q[0], q[1], q[1] * .68 + q[2] * .32, q[1] * .34 + q[2] * .66, q[2], q[3], q[4]]
GR = [[(a, X, Y) for a, X in meio_(L)] for Y, L in NV]; GR = [r for A_, B_ in zip(GR, GR[1:]) for r in (A_, [tuple((np.array(u) + v) / 2) for u, v in zip(A_, B_)])] + [GR[-1]]
molde(m, 'cabeca', [[p(*q) for q in L] for L in GR], rosto, 2.8); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- orelhas de folha dobrada
def ore(t): t.cor(VD); t.cor(VDE, t.r > .5); return t.img
UP, RG, LO = [(36, 1070, 226), (60, 1076, 206), (80, 1088, 190), (120, 1116, 181), (163, 1144, 175)], [(38, 1068, 233), (70, 1066, 219), (96, 1080, 205), (128, 1110, 191), (163.4, 1144, 175.6)], [(40, 1074, 242), (74, 1086, 248), (106, 1102, 245), (133, 1122, 218), (163.8, 1144, 176.2)]
G = chapa(m, 'asa', [[p(*q) for q in L] for L in (UP, [tuple((np.array(a) + b) / 2) for a, b in zip(UP, RG)], RG, [tuple((np.array(a) + b) / 2) for a, b in zip(RG, LO)], LO)], 3 * K, ore, (.4, 0, 1), True, 1.8); forro(m, 'asa', G, (.4, 0, 1), 4.5 * K, lambda t: (t.cor(VD), t.cor(VDE, t.r > .72), t.img)[-1])
# ---- no, cordao e folha de duas pontas
dg = lambda h, Y, d=0.: p(h * .86 + d, 1049 + h * .94 - d, Y)
bola('cabeca', p(0, 1049, 374), 8.4 * K, verde); fio(m, 'cauda1', [dg(*q) for q in SV([(0, 378), (-4, 396), (2, 416), (16, 430), (34, 432), (54, 420), (68, 400), (76, 380)])], 2.7 * K, verde, False, 8); bola('cauda2', dg(77, 376), 6.4 * K, verde)
def fol(t): t.cor(CR); t.cor(CRE, (abs(t.c - .5) < .16) & (t.r < .72) | (t.r > .8) & (t.c < .16)); return t.img
FO = [[(77, 374)] * 5, [(82, 356), (86, 359), (90, 361), (94, 364), (98, 368)], [(96, 338), (101, 344), (106, 350), (110, 358), (113, 367)], [(114, 330), (115, 338), (117, 346), (124, 357), (130, 363)], [(137, 327), (126, 338), (118, 347), (132, 355), (146, 361)]]; NF = (.74, .1, .68)
FO[0] = [(77, 371), (78, 372), (79, 373), (80, 374), (81, 375)]; G = chapa(m, 'cauda2', [[V(*dg(*q)) + V(*NF) * 5 * K * (1 - abs(2 * j / 4 - 1)) * (i in (1, 2)) for j, q in enumerate(L)] for i, L in enumerate(FO)], 2.6 * K, fol, NF, False, 2.); forro(m, 'cauda2', G, NF, 4 * K, fol, False)
def olho_claro(m, osso, OC, NO, A, B, giro, reto, pele_, iris, nome, longe):
    """Olho com branco nos cantos: folha da cor da pele, maior que o olho, e a abertura inteira do desenho (2A por 2B) dentro dela."""
    from vivo import eixos
    LA, AL = eixos(NO, giro); k = B / .084; s = .135 * k / A; f = lambda v: [round(float(x), 5) for x in v]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / A, d @ AL / B; l = np.clip(1 - abs(u) ** 1.75, 0, 1); t.cor(c1(pele_))
        if not rv.LIMPA: w = (abs(v) < .84 * l) & (abs(u) < .92); t.cor(TINTA, abs(v) < l); t.cor(c1('fffaf2'), w); r = np.hypot((u + .15) / .5, v); t.cor(c1('%02x%02x%02x' % tuple(iris[1])), w & (r < 1)); t.cor(TINTA, w & (r < .5))
        return t.img
    amendoa(m, osso, OC + NO * .001, NO, A * 1.32, B * 1.34, giro, pele_, pele_, '1a1420', (-.022, .0015, .0028, .0042, .0050), oval=True); m.pecas[-1]['pinta'] = pinta; rente(m, OC, NO, A * 1.32, B * 1.34, giro, k, reto, .0030, oval=True); LA, AL = eixos(NO, reto)
    MED = rv.medidas(nome, OC, NO, k, iris=iris, longe=longe); MED['olho'] = [f(OC - LA * .005 * k / s + AL * .006 * k), f(NO), f(LA * s), f(AL)]; return pinta, MED
# ---- movimento: paira de orelhas batendo; o reflexo da ficha (embica de repente) e o golpe
anima_voa(m, .06, 14, 2, queda='costas', deita={'cabeca': (-74, 14, 8), 'cauda1': (10, 0, 0)}, mexe={'cauda1': (4, 0, 6), 'cauda2': (4, 6, 6)}, tempos=dict(espera=2.6, ataque=1.2))
rv.separa_forro(m); rv.margem(m)
def no_rosto(a, Y):
    i = [q[0] for q in NV]; f = lambda a_, Y_: np.interp(Y_, i, [np.interp(a_, [q[0] for q in L[:3]], [q[1] for q in L[:3]]) for _, L in NV]); P = lambda a_, Y_: V(*p(a_, float(f(a_, Y_)), Y_)); return P(a, Y), uni(np.cross(P(a + 8, Y) - P(a - 8, Y), P(a, Y - 6) - P(a, Y + 6)))
OC, NO = no_rosto(31, 265); NO = uni(NO * V(.92, .5, 1))
pinta, MED = olho_claro(m, 'cabeca', OC, NO, 16.5 * K, 9.6 * K, 4, 2, _CR[0], [[150, 96, 176], [106, 54, 136], [66, 28, 92]], 'cervoraculoBebe', 4.6)
CARAS = rv.caras(dict(abre=1., bravo=0, pupila=.8, boca=0, sorriso=0), animado=dict(abre=1.25, pupila=.95), bravo=dict(abre=.95, bravo=.8), assustado=dict(abre=1.5, pupila=.5), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
