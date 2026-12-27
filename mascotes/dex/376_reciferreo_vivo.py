"""376 Reciferreo, adulto: caranguejo-fortaleza de tres cascos empilhados com beira de ouro em degraus, rosto de presas sob a aba, no da sorte, quatro barbatanas de vareta com onda, seis patas de gomo, foice de um lado e escudo em leque do outro, placa atras e cauda trancada com bandeira de raio.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=728)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from vivo import *
from canino_vivo import olho_solto, plano, mecha
from voo import poli, molde
from preguica import Peles
from recifer import *
import rosto_vivo as rv
CL, CLE, FU, FUE, OU, OUE, CR, CRE, CA, CAE = map(c1, (*CLARO, *FUNDO, *OURO, *CREME, *CARV)); BOCA, LING = c1('5a1c28'), c1('f08a8c')
R = Regua(0.0058, 1012, 446); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Reciferreo', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
FR, ME, TR = [(58, 996, 376), (76, 988, 402), (72, 982, 426)], [(74, 1042, 374), (100, 1052, 402), (106, 1062, 426)], [(66, 1092, 372), (102, 1128, 398), (122, 1150, 426)]
quadrupede(m, p(0, 1060, 372), p(0, 1010, 372), p(0, 975, 366), *[p(*q) for q in FR], *[p(*q) for q in TR])
for o, pai, q, l in (('meia', 'quadril', ME[0], True), ('meia2', 'meia', ME[1], True), ('meia3', 'meia2', ME[2], True), ('queixo', 'cabeca', (0, 966, 384), False), ('folha', 'tronco', (30, 990, 288), True), ('folhab', 'tronco', (62, 1046, 318), True), ('foice1', 'tronco', (-58, 968, 372), False), ('foice2', 'foice1', (-86, 940, 370), False), ('escudo1', 'tronco', (58, 968, 372), False), ('escudo2', 'escudo1', (54, 926, 388), False),
    ('placa', 'quadril', (0, 1106, 366), False), ('cauda1', 'quadril', (0, 1104, 354), False), ('cauda2', 'cauda1', (62, 1150, 354), False), ('cauda3', 'cauda2', (122, 1174, 302), False)): m.osso(o, pai, p(*q), l)
# ---- barriga e tres cascos
def bar(t): Y = R.Y(t.y); t.cor(CA); t.cor(CR, Y > 376); t.cor(CRE, (t.n[..., 1] < -.55) | (abs((np.degrees(np.arctan2(t.x, t.z)) / 30) % 1 - .5) < .02) & (Y > 376)); return t.img
m.tubo('tronco', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((338, 1012, 96, 84), (356, 1014, 92, 86), (374, 1016, 80, 80), (392, 1018, 60, 64), (404, 1020, 36, 42), (409, 1020, 0, 0))], bar, 22, (0, 0, 1), livre=True, dens=1.6, tampa=False)
C = Casco(P, 1000, 113, 82, 106, [(281, 0), (283.5, .16), (289, .32), (298, .48), (311, .64), (324, .76), (338, .88), (357, 1.0), (380, 1.08)])
B1 = [(0, 314), (31, 312), (32, 303), (60, 304), (90, 312), (120, 305), (140, 304), (141, 312), (180, 313)]
B2 = [(0, 352), (18, 346), (36, 340), (37, 332), (64, 333), (90, 340), (118, 331), (147, 331), (148, 340), (166, 341), (180, 346)]
B3 = [(0, 346), (22, 346), (23, 372), (29, 376), (46, 372), (60, 361), (90, 362), (120, 369), (150, 363), (160, 372), (180, 366)]
C.aba('tronco', B3, 324, 0, 9, CLARO, B2, 3, passo=13, bico=9); C.aba('tronco', B2, 296, 4, 10, CLARO, B1, 7, passo=13, bico=9); C.aba('tronco', B1, 281.5, 8, 9, CLARO, None, 8, passo=15, bico=8)
# ---- rosto: placa em V com beira de ouro, sobrancelha creme com o olho, focinho e presas
OV, KO = [], .50
VY = lambda a: np.interp(abs(a), (0, 14, 28, 36, 46), (376, 369, 363, 370, 364))
def plac(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(FU); t.cor(CL, a > 34); t.cor(OU, Y > VY(a) - 5.5); return t.img
aa = np.array([-46, -36, -28, -20, -14, -7, 0, 7, 14, 20, 28, 36, 46]); chapa(m, 'cabeca', [[C.frente(a, 344 + (VY(a) - 344) * r, (5 + 3 * r) * (1 - .9 * abs(a / 46) ** 4)) for a in aa] for r in (0, .35, .7, 1)], 4 * K, plac, (0, .3, 1), False, 2.)
def cara(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); olho_solto(t, OV, KO, 'e0489c', '1a1014', 'fff4f0'); return t.img
OP = V(*C.frente(26, 357, 9)); ON = uni(V(.42, .22, 1)); OL = uni(np.cross(V(0, 1, 0), ON)); OA = np.cross(ON, OL)
OS = np.array([(-13, -8), (-11, 0), (-3, 6), (8, 9), (21, 13), (15, 3), (12, -5), (2, -7), (-7, -10)], float); OS = np.r_[SV(np.r_[OS, OS[:1]] * (.86, .80), 1)][:-1]; oc_ = np.array([1., 0]); pg = lambda q, e: OP + (OL * q[0] + OA * q[1]) * K + ON * e * K
m.pecas.append(dict(osso='cabeca', P=np.array([[pg(oc_ + (q - oc_) * r, e) for q in np.r_[OS, OS[:1]]] for r, e in ((1., -7), (1., 0), (.90, 2.4), (.5, 3.4), (0, 3.6))]), n=len(OS), pinta=cara, par=True, dens=4., tampa=False, livre=False, solido=True))
P.fio('cabeca', [(17, 916, 361), (14, 914, 367), (13, 916, 373)], 2.6, creme, True, 8, False); P.bola('cabeca', (13, 916, 375), 4.4, ouro)
def foc(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(CA); t.cor(c1(MARR[0]), (a < 16) & (Y < 380) & (t.n[..., 2] > .2)); t.cor(BOCA, Y > 381); return t.img
elip(m, 'cabeca', p(0, 950, 376), (30 * K, 15 * K, 28 * K), foc, False, 16)
def bochecha(t): t.cor(FU); t.cor(OU, (t.c > .80) | (t.r > .82)); return t.img
chapa(m, 'cabeca', [[p(a, X, Y) for a, X in l] for Y, l in ((364, ((26, 930), (36, 940), (45, 962))), (376, ((26, 928), (36, 938), (43, 960))), (388, ((26, 936), (32, 944), (36, 960))))], 3 * K, bochecha, (.5, 0, 1), True, 1.6)
QA, QC, QB = [0, 4, 8, 12, 16, 19, 22.5, 27, 31], [379, 376.5, 374, 371.5, 369, 367, 365, 362, 361], [385, 389, 397, 386, 392, 384, 389, 377, 367]
L_ = lambda q, s=1: list(np.array(q[:0:-1]) * s) + list(q); qa, qc, qb = L_(QA, -1), L_(QC), L_(QB)
def pres(t): t.cor(CR); t.cor(CRE, (abs(abs(t.x) / K - 15) < .8) & (R.Y(t.y) < 380) | (t.n[..., 2] < -.2)); return t.img
chapa(m, 'cabeca', [[p(a, 917 + .022 * a * a - 4 * np.sin(np.pi * r) + 3 * r, c + (b - c) * r) for a, c, b in zip(qa, qc, qb)] for r in (0, .35, .7, 1)], 4 * K, pres, (0, 0, 1), False, 2.2)
def jaw(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.4); t.cor(BOCA, t.n[..., 1] > .35); t.cor(LING, (t.n[..., 1] > .6) & (abs(t.x) < 10 * K)); return t.img
m.tubo('queixo', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((970, 389, 18, 6), (950, 392, 20, 6.5), (934, 393, 17, 6), (925, 392, 9, 4.5), (921, 391, 0, 0))], jaw, 14, (0, 1, 0), livre=True, tampa=False); P.mc('queixo', [(9, 929, 390, 3.4), (9, 927, 384, 2.6), (9, 926, 378, 0)], creme, .8, 7, True)
# ---- corda por cima do casco, amarras e no
YL = (284, 292, 304, 318, 332, 346, 360); lado = [V(*C.pt(h, Y, e)) for Y, h, e in zip(YL, (90, 90, 90, 74, 72, 68, 64), (14, 14, 13, 6, 6, 7, 8))]; corda(P, 'tronco', [q * V(-1, 1, 1) for q in lado[2::-1]] + [V(*p(0, 996, 270))] + lado[:3], 5, creme); corda(P, 'tronco', [V(*C.pt(h, Y, e)) for Y, h, e in ((328, 72, 2), (344, 69, 7), (360, 64, 8))], 4.6, creme, True)
for i, r in ((1, 7.6), (6, 8.4)): amarra(P, 'tronco', lado[i], lado[min(i + 1, 6)] - lado[i - 1], r, True)
amarra(P, 'tronco', p(0, 996, 270), (1, 0, 0), 9)
tras = [V(*p(0, 996, 270))] + [V(*C.pt(180, Y, 15)) for Y in (286, 300, 316, 332, 346, 356)]; corda(P, 'tronco', tras, 5, creme)
for i in (2, 4): amarra(P, 'tronco', tras[i], tras[i + 1] - tras[i - 1], 7.6)
corda(P, 'tronco', [V(*C.pt(0, Y, 14)) for Y in (312, 300, 288)] + [V(*p(0, 996, 270))], 4.6, creme); amarra(P, 'tronco', C.pt(0, 308, 14), (0, -1, .6), 6.4); no_sorte(P, 'tronco', lambda a, Y, e: C.frente(a, Y, 9 + e), 325, 1.02)
# ---- barbatanas
for o, v, b, ol in (('folha', [(30, 990, 288), (46, 1016, 262), (64, 1052, 242), (93, 1113, 229)], [(40, 1024, 306), (56, 1052, 294), (72, 1082, 271), (93, 1113, 229)], (.8, .3, .4)), ('folhab', [(62, 1046, 318), (82, 1066, 298), (104, 1096, 282), (134, 1145, 271)], [(72, 1080, 334), (92, 1112, 320), (134, 1145, 271)], (.7, .4, .4))):
    H = barbatana(P, o, v, b, 5.2, ol); amarra(P, o, H[0], H[1] - H[0], 7.6, True); i = len(H) // 3 + 1; amarra(P, o, H[i], H[i + 1] - H[i - 1], 7.2, True)
# ---- patas
for os_, J, r in ((('braco', 'antebraco', 'mao'), FR, 10.5), (('meia', 'meia2', 'meia3'), ME, 11), (('coxa', 'canela', 'pe'), TR, 11)): pata(P, os_, J, r, 20, 18, 446)
# ---- foice (direita dela) e escudo em leque (esquerda)
P.fio('foice1', [(-54, 972, 370), (-72, 954, 364), (-88, 938, 370)], 12, carvao, False, 10); amarra(P, 'foice1', p(-68, 958, 365), V(*p(-72, 954, 364)) - V(*p(-54, 972, 370)), 13.4)
garra(P, 'foice2', [(-76, 940, 361, 13), (-90, 930, 368, 20), (-102, 922, 386, 22), (-104, 918, 408, 18), (-94, 914, 430, 9.5), (-76, 910, 445, 0)], -1, .66, .36)
garra(P, 'foice2', [(-78, 926, 388, 11), (-70, 920, 402, 10), (-68, 917, 415, 6.5), (-76, 914, 428, 0)], 1, .7); P.bola('foice2', (-72, 911, 394), 5.4, ouro, False, 10)
P.fio('escudo1', [(54, 972, 370), (70, 952, 362), (72, 934, 376), (60, 926, 388)], 13, carvao, False, 10); amarra(P, 'escudo1', p(70, 952, 363), V(*p(72, 936, 374)) - V(*p(54, 972, 370)), 14.6)
def bra(t): Y, a, X = R.Y(t.y), t.x / K, R.X(t.z); t.cor(CA); t.cor(CAE, t.n[..., 1] < -.4); t.cor(OU, (abs(Y - 374 - 6 * abs((t.u * 6) % 1 - .5)) < 2) | (Y > 387)); return t.img
m.tubo('escudo1', [(*p(a, X, Y), r * K, r * .92 * K) for a, X, Y, r in ((58, 966, 357, 0), (62, 960, 359, 11), (68, 950, 364, 18), (73, 940, 372, 21), (76, 934, 381, 21), (77, 931, 390, 17), (77, 930, 393, 0))], bra, 14, (0, 0, 1), livre=True, dens=2., tampa=False)
PV = np.array((50, 918, 388.)); LO = np.array([(36, 922, 382), (24, 922, 396), (13, 922, 414), (6, 922, 441), (20, 918, 438), (27, 917, 436), (28, 917, 445), (42, 914, 440), (52, 914, 436), (54, 914, 443), (68, 916, 432), (76, 918, 424), (79, 918, 428), (88, 922, 410), (92, 924, 396), (84, 922, 380), (66, 920, 376)], float)
def esc_(t): z = .06 * np.sign(np.sin(t.c * 40)); t.cor(CL); t.cor(CR, (t.r > .58 + z) & (t.c > .12) & (t.c < .9)); t.cor(CLE, (abs((t.c * 6) % 1 - .5) < .035) & (t.r < .84)); t.cor(OU, (t.r > .88) | (t.c < .05) | (t.c > .95)); return t.img
G = [[p(*(PV + (q - PV) * r + np.array((0, -5 * np.sin(np.pi * r), 0)))) for q in LO] for r in (.12, .4, .66, .86, 1)]; chapa(m, 'escudo2', G, 5 * K, esc_, (0, 0, 1), False, 2.); forro(m, 'escudo2', np.array(G), (0, 0, 1), 6.4 * K, dupla(*FUNDO), False)
elip(m, 'escudo2', p(50, 916, 387), (12 * K, 9 * K, 6 * K), ouro, False, 14); elip(m, 'escudo2', p(50, 911, 387), (7.6 * K, 5.4 * K, 4 * K), marrom, False, 12)
# ---- placa de tras
def pla(t): a = abs(t.x) / K; Y = R.Y(t.y); t.cor(CL); t.cor(CLE, (a < .9) | (abs(np.arctan2(a, Y - 350) - .42) < .012)); t.cor(CR, (t.r > .62 + .05 * np.sign(np.sin(a * .22))) & (t.r < .9)); t.cor(OU, (t.r > .88) | (t.c < .06) | (t.c > .94) | (t.r < .06)); return t.img
LP = [(-68, 384), (-66, 398), (-58, 412), (-54, 410), (-46, 424), (-40, 421), (-30, 434), (-24, 431), (0, 444), (24, 431), (30, 434), (40, 421), (46, 424), (54, 410), (58, 412), (66, 398), (68, 384)]; T0 = [(68 * s, 368 + 16 * s * s) for s in np.linspace(-1, 1, len(LP))]
chapa(m, 'placa', [[p(a0 + (a - a0) * r, 1106 + 24 * r - 10 * (abs(a0) / 68) ** 2, y0 + (Y - y0) * r) for (a, Y), (a0, y0) in zip(LP, T0)] for r in (0, .3, .6, .85, 1)], 5 * K, pla, (0, .2, -1), False, 1.8)
corda(P, 'placa', [V(*p(a, 1106 - 10 * (a / 68) ** 2, 366 + 16 * (a / 68) ** 2)) for a in np.linspace(-70, 70, 9)], 4.6, creme); amarra(P, 'placa', p(0, 1108, 364), (0, 1, 0), 8.4)
# ---- cauda trancada e bandeira de raio
Q = SV([(0, 1104, 354), (28, 1128, 360), (62, 1150, 354), (98, 1166, 338), (117, 1174, 318), (122, 1174, 302)], 2); n = len(Q) // 2; q_ = [p(*q) for q in Q]; tranca(P, (('cauda1', q_[:n + 1]), ('cauda2', q_[n:])), 9); amarra(P, 'cauda1', q_[0], V(*q_[2]) - V(*q_[0]), 11.5); amarra(P, 'cauda3', p(122, 1174, 300), (0, 1, 0), 9)
bz = lambda L: [(122 + (X - 1172), X, Y) for X, Y in L]; bandeira(P, 'cauda3', bz([(1168, 298), (1163, 283), (1171, 281), (1169, 270), (1183, 268), (1182, 257), (1213, 255)]), bz([(1181, 299), (1184, 296), (1190, 293), (1197, 291), (1198, 284), (1198, 279), (1206, 277)]))
# ---- movimento: seis patas, foice e escudo; varre com a foice e trava
fo = lambda y, z=0.: {**par('folha', y, 0, z), **par('folhab', y, 0, z)}; fc = lambda a, b=(0, 0, 0): {'foice1': a, 'foice2': b}; es = lambda a, b=(0, 0, 0): {'escudo1': a, 'escudo2': b}
def ceifa(Z, pn, P_):
    arma = {**P_((.05, 0, .06, 0), None, (.05, 0, .06, 0)), 'baixa': .20, 'leva': -.04, 'quadril': (-3, -12, 0), 'tronco': (-3, -10, -4), 'cabeca': (2, 8, 0), **fc((0, -30, -34), (0, -8, -30)), **es((0, 16, 10)), **fo(-8)}; trava = {**arma, 'baixa': .28, 'leva': -.06, **fc((0, -38, -44), (0, -12, -38))}
    varre = {**P_((.06, 0, .24, 0), None, (.05, 0, -.12, 0)), 'baixa': .24, 'leva': .10, 'quadril': (4, 12, 0), 'tronco': (4, 13, 3), 'cabeca': (-2, -8, 0), **fc((0, 46, 6), (0, 26, 14)), **es((0, 20, 16)), **fo(12, 4)}; passa = {**varre, 'baixa': .30, 'quadril': (5, 15, 0), **fc((0, 56, 8), (0, 32, 18))}
    return cena((0, Z), (.18, arma), (.33, trava), (.44, varre, 'cai'), (.51, passa, 'bate'), (.62, passa), (.84, {**P_((.02, .05, .08, 0), None, (0, 0, .04, 0)), 'baixa': .08, 'leva': .03, **fc((0, 10, -6))}), (1, Z))
passo_ = marcha4(.40, (.16, .16), .60, 0, 0, 5, .0, (.0, .5, .0, .5), (.08, .03), (0, 0), (4, 3), (3, 3), (0, 2), lambda u: {**fo(4 * np.cos(2 * u(-.12)), 3 * np.sin(u(-.1))), **fc((0, 5 * np.sin(u(-.1)), -7 + 4 * np.cos(2 * u(-.1)))), **es((0, 5 * np.sin(u(-.1)), 7 - 4 * np.cos(2 * u(-.1)))), 'cauda1': (3 * np.cos(2 * u(-.2)), 6 * np.sin(u(-.15)), 0)})
cai = lambda f: min(1, max(0, (f - .34) / .16))
anima_quadrupede(m, 14, nuca=.3, queda='barriga', deitado=arria(), cenas=dict(ataque=ceifa, andar=passo_), tempos=dict(ataque=1.55, andar=.95, espera=2.6), mexe={'placa': (2, 0, 0), 'folha': (2, 0, 3), 'folhab': (2, 0, 3), 'foice1': (0, 3, 3), 'foice2': (0, 0, 4), 'escudo1': (0, 3, 3), 'escudo2': (0, 0, 3), 'cauda1': (3, 5, 0), 'cauda2': (4, 6, 0), 'cauda3': (4, 6, 0)}, extra=dict(queda=lambda f: {'placa': (64 * cai(f), 0, 0), **fc((-14 * cai(f), 0, -10 * cai(f)), (-52 * cai(f), 0, 0)), **es((-10 * cai(f), 0, 6 * cai(f)), (-62 * cai(f), 0, 0))}))
segura_rosto(m); rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = [OP + ON * 3.5 * K - OL * 1 * K - OA * 1.5 * K, ON]
MED = rv.medidas('reciferreo', OV[0], OV[1], KO, iris=[[250, 150, 206], [224, 72, 156], [140, 34, 92]], longe=5.6); MED['olho'] = plano(OV, 20)
CARAS = rv.caras(dict(abre=1.0, bravo=1., pupila=.6, boca=0, sorriso=0), feliz=dict(boca=.1, inclina=0, tomba=2), animado=dict(abre=1.2, bravo=.4, boca=1, pupila=.7, inclina=-2), bravo=dict(abre=1., bravo=1.5, boca=.9), assustado=dict(abre=1.6, pupila=.4, bravo=0, boca=.7, inclina=-1), triste=dict(boca=0, bravo=0, abre=.8, inclina=5), piscadinha=dict(abre=1.2, boca=.3), dormindo=dict(arco=.3, boca=0, inclina=6), desconfiado=dict(boca=0), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
