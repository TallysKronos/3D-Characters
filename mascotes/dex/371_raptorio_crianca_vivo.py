"""371 Raptorio, crianca: filhote de ave de rapina de pe, penas creme em camadas de ponta, asas de folha de carvalho com vareta creme presas aos bracos, garra preta em gancho, laco de quatro folhas claras no pescoco, topete em petalas com a bola de visco e o cabo verde que cai em tranca marrom e folha. Uma asa fica erguida e a outra baixa, como na ficha. O bico so segura o fio: fica fechado.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=812)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from vivo import *
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from voo import poli, molde, anima_voa
from preguica import Peles, Rosto, SV
from maka import risco
import rosto_vivo as rv
def carvalho(c, e, n=None):
    """Folha de carvalho: metade clara, metade escura e nervura."""
    c, e = c1(c), c1(e); n = c1(n) if n else None
    def f(t): t.cor(c); t.cor(e, t.c > .52); [t.cor(n, (abs(t.c - .5) < .022) & (t.r < .9)) for _ in (1,) if n is not None]; return t.img
    return f
_CR, _VE, _VL, _CB, _MR, _PT = ('fbe8cc', 'cfae8c'), ('5e8a34', '3f6224'), ('b4cc58', '82993a'), ('8ab83c', '5c8026'), ('7c4a2c', '50301c'), ('4a464a', '28252a')
creme, cabo, marrom, preto, clara = (dupla(*c) for c in (_CR, _CB, _MR, _PT, _VL)); CR, CRE, PT, PTE, TINTA = map(c1, (*_CR, *_PT, '181214'))
R = Regua(0.0037, 1042, 440); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Raptorio crianca', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
bipede(m, p(0, 1042, 338), p(0, 1040, 312), p(0, 1034, 246), p(30, 1034, 284), p(56, 1030, 302), p(80, 1014, 296), p(26, 1046, 350), p(35, 1052, 386), p(36, 1060, 420))
m.osso('asa', 'braco', p(36, 1046, 290), True); m.osso('topete', 'cabeca', p(0, 1023, 146)); m.osso('fita1', 'topete', p(90, 1132, 188))
# ---- corpo e duas camadas de penas em ponta
def pena(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.35); return t.img
m.tubo('tronco', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1034, 236, 17, 16), (1032, 254, 18, 18), (1032, 272, 27, 23), (1032, 292, 35, 29), (1036, 316, 39, 33), (1040, 336, 38, 33))], pena, 14, livre=True, dens=1.6); m.tubo('quadril', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1040, 326, 38, 33), (1042, 346, 41, 33), (1044, 364, 34, 27), (1045, 378, 18, 14), (1045, 384, 0, 0))], pena, 14, livre=True, dens=1.6)
GA = np.linspace(-180, 180, 49)
def camada(o, L, E, som):
    """Saia de penas: L = [(Y, X do meio, lado, frente)]; E = altura da beira por angulo, da frente (0) para as costas (180)."""
    y1 = np.interp(abs(GA), *zip(*E)); G = [[p(w * np.sin(np.radians(g)), X - d * np.cos(np.radians(g)), Y) for g in GA] for Y, X, w, d in L[:-1]]; Y0, X, w, d = L[-1]; Yb = L[-2][0]
    for r in (.5, 1): G.append([p((w * r + L[-2][2] * (1 - r)) * np.sin(np.radians(g)), (X * r + L[-2][1] * (1 - r)) - (d * r + L[-2][3] * (1 - r)) * np.cos(np.radians(g)), Yb + (y - Yb) * r) for g, y in zip(GA, y1)])
    def f(t, som=som): t.cor(CR); t.cor(CRE, (t.r > .93)); return t.img
    chapa(m, o, G, 3.4 * K, f, (0, .2, 1), False, 1.5)
camada('quadril', [(318, 1038, 40, 35), (332, 1040, 46, 37), (344, 1042, 52, 38), (0, 1044, 57, 38)], [(0, 389), (34, 357), (80, 371), (108, 354), (142, 380), (162, 358), (180, 386)], .5)
camada('tronco', [(262, 1032, 24, 22), (280, 1032, 35, 30), (300, 1034, 43, 35), (0, 1036, 49, 38)], [(0, 346), (34, 313), (78, 325), (104, 310), (140, 334), (160, 314), (180, 342)], .5)
# ---- pernas de ave
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((24, 1046, 344, 18, 22), (31, 1047, 364, 19, 21), (35, 1050, 382, 15, 16), (36, 1054, 394, 9, 9.6), (36, 1059, 408, 7, 7.6), (36, 1060, 424, 8, 9))], (385, 418), pena, 1.4, 10)
for q in ([(44, 1046, 378, 9), (46, 1044, 390, 6), (45, 1046, 402, 0)], [(28, 1044, 380, 9), (27, 1042, 391, 6), (28, 1044, 402, 0)], [(36, 1060, 382, 9), (36, 1066, 393, 6), (36, 1068, 404, 0)]): P.mc('coxa', q, creme)
for da, X in ((-17, 1012), (0, 1004), (17, 1012), (4, 1082)):
    s = 1 if X < 1050 else -1; P.mc('pe', [(36 + da * .1, 1060 - 2 * s, 427, 8), (36 + da * .55, (1060 + X) / 2, 429, 7.6), (36 + da, X + 2 * s, 433, 7)], creme, .85, 8); P.mc('pe', [(36 + da * .95, X + 4 * s, 431, 5.6), (36 + da * 1.12, X - 5 * s, 431, 5), (36 + da * 1.2, X - 11 * s, 440, 0)], preto, .9, 7)
# ---- bracos, garra preta e asa de folha com vareta
P.mc('braco', [(24, 1034, 280, 13), (40, 1033, 292, 11.5), (58, 1029, 302, 9.4), (60, 1028, 303, 6)], creme, .95, 9, True); P.mc('antebraco', [(52, 1031, 300, 8), (58, 1029, 302, 9.4), (70, 1021, 300, 7.6), (82, 1012, 296, 8)], creme, .95, 9, True)
P.bola('mao', (83, 1011, 295), 9, creme); P.mc('mao', [(82, 1010, 291, 8), (92, 1003, 285, 9.4), (102, 999, 290, 8), (105, 999, 302, 4.6), (100, 1001, 311, 0)], preto, .8, 8, True); P.mc('mao', [(80, 1006, 298, 5), (84, 999, 304, 5), (82, 997, 313, 0)], preto, .8, 7, True)
LB_ = lambda w: [(t, max(2.6 * (t < .5), w * np.sin(np.pi * t ** .88) ** .55 * (.60 + .40 * abs(np.sin(4.5 * np.pi * t)) ** .8))) for t in np.linspace(0, 1, 34)]      # contorno de folha de carvalho
D = lambda a, b, W: [(*(np.array(a, float) + (np.array(b, float) - np.array(a, float)) * t), w) for t, w in W]
P.folha('asa', D((30, 1050, 286), (136, 1108, 392), LB_(54)), (.48, .05, .86), carvalho(*_VE), 3.4, 4, True, n=1)
VR = D((52, 1052, 309), (118, 1088, 377), ((0, 4.), (.45, 3.4), (.8, 2.2), (1, .6))); m.tubo('asa', [(*p(a, X, Y), w * K, w * K) for a, X, Y, w in VR], creme, 7, (0, 0, 1), True, 1.2); P.bola('asa', (81, 1067, 339), 5.6, creme, True, 7)
# ---- laco de folhas claras
for L in ([(4, 1006, 266, 4), (24, 1010, 258, 9.4), (42, 1034, 252, 9), (58, 1070, 248, 0)], [(4, 1006, 270, 4), (26, 1008, 276, 9.6), (46, 1032, 281, 9.4), (62, 1068, 284, 0)]): P.folha('tronco', L, (.55, .25, .75), carvalho(*_VL), 3.4, 4, True)
P.bola('tronco', (0, 1004, 268), 10, creme, False, 11); P.folha('tronco', [(3, 1008, 272, 4), (9, 1000, 284, 8), (13, 998, 300, 0)], (.2, 0, 1), creme, 3, 2, True)
# ---- cabeca, bico e penas da cabeca
C = Rosto(P, [((0, 206, 1032), (35, 27, 31, 28, 32), 2.2), ((0, 214, 1014), (20, 15, 18, 18, 24), 2.1)], 1030., 975., ([995, 1064], [211, 207]), (300, 5, 5)); OV, KO = [], 94 * K
def cara(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.6)); t.cor(TINTA, (X < 1030) & risco(a, Y, [(8, 205, 1.), (14, 201.5, 2.), (30, 195, .6)])); olho_solto(t, OV, KO, '3c9a54', '181214'); return t.img
C.pele((1066, 1062, 1054, 1044, 1034, 1025, 1017, 1010, 1004, 999, 995.4), cara, 3.2)
def bic(t): t.cor(PT); t.cor(PTE, (t.n[..., 1] < -.25)); return t.img
P.mc('cabeca', [(0, 1014, 206, 12.4), (0, 1001, 205, 12.4), (0, 991, 210, 9.6), (0, 985.5, 220, 5.6), (0, 987, 234, 0)], bic, .94, 10); P.mc('cabeca', [(0, 1012, 220, 9), (0, 999, 222.5, 6.6), (0, 991, 227, 0)], bic, .55, 8)
for q in ([(14, 1022, 192, 13), (22, 1048, 186, 16), (38, 1082, 177, 12), (55, 1116, 169, 0)], [(26, 1026, 205, 13), (36, 1050, 206, 14), (46, 1078, 208, 10), (56, 1104, 212, 0)], [(24, 1026, 222, 12), (32, 1048, 227, 9), (38, 1076, 240, 0)], [(12, 1040, 224, 12), (16, 1056, 234, 9), (18, 1068, 248, 0)]): P.mc('cabeca', q, creme, .62, 7)
for q in ([(0, 1040, 192, 15), (0, 1062, 186, 14), (0, 1096, 182, 0)], [(0, 1046, 212, 18), (0, 1068, 214, 14), (0, 1096, 222, 0)]): P.mc('cabeca', q, creme, .8, 8)
# topete em petalas, bola, cabo verde, tranca e folha
for L, l, pr in (([(2, 1021, 152, 5), (7, 1010, 168, 10), (12, 1003, 192, 0)], (.3, .2, 1), True), ([(3, 1024, 152, 5), (15, 1022, 164, 10), (31, 1024, 177, 0)], (.8, .5, .2), True), ([(0, 1026, 152, 6), (0, 1046, 163, 11), (0, 1078, 172, 0)], (0, 1, -.4), False)): P.folha('cabeca', L, l, creme, 3.4, 5, pr)
m.tubo('cabeca', [(*p(0, 1023, 146), 6 * K, 6 * K), (*p(0, 1024, 162), 13 * K, 12 * K), (*p(0, 1026, 186), 22 * K, 20 * K)], creme, 9, livre=True, tampa=False)
P.bola('topete', (0, 1023, 140), 11, creme, False, 12); CAB = SV([(0, 1024, 132), (9, 1038, 119), (26, 1060, 112), (48, 1086, 116), (70, 1110, 138), (84, 1126, 166), (91, 1134, 192)], 2); P.fio('topete', CAB, 4.2, cabo, False, 7, False)
for i in range(5): t = i / 4; elip(m, 'fita1', p(91 + 9 * t + (3 if i % 2 else -3), 1134 + 9 * t + (3 if i % 2 else -3), 194 + 38 * t), (8.4 * K, 7.4 * K, 8.4 * K), marrom, False, 8)
P.bola('fita1', (101, 1144, 240), 9.4, marrom, False, 9); P.folha('fita1', D((101, 1144, 240), (122, 1166, 312), LB_(33)), (.7, 0, .7), carvalho(*_VE, '86a84a'), 3.4, 3, n=1)
# ---- movimento: uma asa erguida, a outra baixa; rasga com a garra
ergue = lambda k: {'braco_D': (0, 0, -66 * k), 'antebraco_D': (0, 0, -24 * k), 'braco_E': (0, 0, 6 * k)}
anima_bipede(m, repouso(m), 'garra', 'costas', passo=24, extra=dict(espera=lambda f: ergue(1 + .05 * S(f)), queda=lambda f: (lambda k: {'topete': (42 * k, 0, 0), 'fita1': (24 * k, 0, 0), **par('asa', 0, 45 * k, 0)})(float(np.clip((f - .3) / .25, 0, 1))), vitoria=lambda f: {'braco_D': (0, 0, -50 - 10 * S(f, 2)), 'braco_E': (0, 0, 50 + 10 * S(f, 2))}), mexe={'asa': (0, 2, 3), 'topete': (2, 0, 3), 'fita1': (5, 0, 6)}, tempos=dict(espera=2.5, andar=.8, ataque=1.15))
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 19.5 * K, y_(209), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.75, .4, 1))
MED = rv.medidas('raptorioCrianca', OV[0], OV[1], KO, iris=[[124, 206, 130], [58, 154, 84], [22, 84, 44]], longe=4.4); MED['olho'] = plano(OV, 16)
CARAS = rv.caras(dict(abre=1.4, bravo=1., pupila=.7, boca=0, sorriso=0), bravo=dict(bravo=1.5), assustado=dict(abre=1.8, bravo=.2, pupila=.4), animado=dict(abre=1.7, bravo=.4), triste=dict(bravo=.1), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # bico sempre fechado
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
