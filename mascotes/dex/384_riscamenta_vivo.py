"""384 Riscamenta, jovem (linha Mentarranco): bisao de menta em corrida, corpo roxo de riscos creme e verdes, cabeca baixa com faixa em V na testa, chifres creme de anel roxo, juba em labareda, barba, pipa listrada presa no dorso por contas e rabo que vira fita de duas pontas. A arte mostra a boca aberta no rugido: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=735)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from potro import casco
from voo import poli, molde
from preguica import Peles, Rosto, SV
import rosto_vivo as rv
_RX, _CR, _VE = ('68275c', '421638'), ('fef2d6', 'd9c39c'), ('1fa468', '12734a')
roxo, creme, verde = (dupla(*c) for c in (_RX, _CR, _VE)); RX, RXE, CR, CRE, VE, VEE, TINTA, BOCA, GOELA, LING = map(c1, (*_RX, *_CR, *_VE, '1a0a18', '6a1c34', '34101c', 'e88a90'))
R = Regua(.0046, 1050, 483); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Riscamenta', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
quadrupede(m, p(0, 1125, 290), p(0, 1030, 295), p(0, 950, 280), p(38, 980, 322), p(44, 952, 392), p(56, 902, 456), p(30, 1130, 312), p(42, 1190, 380), p(46, 1212, 456))
m.osso('queixo', 'cabeca', p(0, 916, 312)); m.osso('vela', 'tronco', p(0, 1050, 246)); m.osso('conta', 'tronco', p(34, 1060, 252), True); m.osso('cauda1', 'quadril', p(0, 1086, 254)); m.osso('cauda2', 'cauda1', p(0, 1164, 280))
mc = lambda o, L, cor, h=.6, par=True, n=7, v=2: P.mc(o, L, cor, h, n, par, v)
# ---- corpo: roxo, risco creme no ombro que desce para a perna
OM = [(1008, 250), (1024, 272), (1030, 300), (1018, 324), (1000, 352), (944, 372), (944, 340), (960, 312), (982, 292), (1002, 272)]
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.5)); t.cor(CR, poli(X, Y, OM) & (a > 24)); t.cor(CR, poli(X, Y, [(1118, 262), (1132, 262), (1150, 300), (1152, 340), (1128, 330), (1120, 300)]) & (a > 18)); return t.img
corpo(m, R, [(1168, 292, 1168, 292, 0), (1158, 262, 1164, 330, 32), (1134, 248, 1146, 350, 47), (1098, 245, 1098, 342, 50), (1058, 244, 1056, 350, 54), (1012, 234, 1014, 364, 62), (972, 228, 970, 376, 62), (938, 240, 938, 370, 50), (916, 272, 920, 336, 26), (910, 300, 910, 300, 0)], (2.2, 4.), (30, 31), pele, 1.7) if False else corpo(m, R, [(a, b, c, d, w * K) for a, b, c, d, w in [(1168, 292, 1168, 292, 0), (1158, 262, 1164, 330, 32), (1134, 248, 1146, 350, 47), (1098, 245, 1098, 342, 50), (1058, 244, 1056, 350, 54), (1012, 234, 1014, 364, 62), (972, 228, 970, 376, 62), (938, 240, 938, 370, 50), (916, 272, 920, 336, 26), (910, 300, 910, 300, 0)]], (2.2, 4.), (30, 31), pele, 1.7)
# ---- pernas de casco fendido
def perf(t): X, Y = R.X(t.z), R.Y(t.y); s = Y + .55 * (X - 960); t.cor(CR); t.cor(CRE, (t.n[..., 0] * np.sign(t.x) < -.6)); t.cor(VE, (s > 338) & (s < 358)); t.cor(VE, (abs(s - 388) < 9) & (t.n[..., 0] * np.sign(t.x) > -.2)); t.cor(RX, (Y > 398) & (Y < 424) & (t.n[..., 2] < -.35)); t.cor(RX, (Y < 330) & (t.n[..., 0] * np.sign(t.x) < -.2)); return t.img
def pert(t): X, Y = R.X(t.z), R.Y(t.y); b = X - I(Y, [262, 300, 340, 372, 392], [1124, 1134, 1142, 1162, 1184]); w = I(Y, [262, 290, 330, 372, 392], [6, 15, 17, 9, 0]); t.cor(RX); t.cor(RXE, t.n[..., 0] * np.sign(t.x) < -.6); t.cor(CR, (abs(b) < w) & (t.n[..., 0] * np.sign(t.x) > 0)); c = Y - 396 - 26 * (t.n[..., 2] > .2) + 14 * t.n[..., 2]; t.cor(CR, c > 0); t.cor(CRE, (c > 0) & (t.n[..., 0] * np.sign(t.x) < -.6)); return t.img
def membro(o, L, J, f): perna(m, R, o, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, f, 1.8, 12)
membro(('braco', 'antebraco', 'mao'), [(40, 984, 300, 20, 34), (45, 980, 330, 19, 31), (45, 968, 362, 16, 23), (44, 953, 390, 14, 17), (46, 936, 414, 10.4, 11.6), (51, 918, 436, 9.6, 10.6), (55, 905, 452, 12.4, 13), (57, 897, 463, 12, 12.6)], (390, 454), perf)
membro(('coxa', 'canela', 'pe'), [(30, 1130, 292, 24, 34), (36, 1136, 322, 25, 36), (40, 1152, 350, 20, 27), (42, 1176, 370, 15, 17), (43, 1192, 386, 11.6, 13), (44, 1201, 412, 9.6, 10.6), (45, 1209, 438, 9.8, 11), (46, 1212, 454, 12.4, 13), (46, 1211, 465, 12, 13)], (376, 454), pert)
def cas(t): t.cor(RX); t.cor(RXE, t.n[..., 1] < -.3); t.cor(TINTA, (abs(t.x - (t.x > 0) * CXC[0] + (t.x < 0) * CXC[0]) < .9 * K) & (t.n[..., 2] > .3)); return t.img
for o, a, X in (('mao', 59, 889), ('pe', 46, 1210)):
    CXC = [a * K]; casco(m, R, o, a * K, X, 459, 483, (20 * K, 21 * K), (lambda t, c=a * K: (t.cor(RX), t.cor(TINTA, (abs(abs(t.x) - c) < 1.1 * K) & (t.n[..., 2] > .3)), t.img)[-1]), 8 * K)
# ---- juba do peito e dos lados
for q in ([(0, 930, 330, 20), (0, 926, 352, 15), (0, 936, 384, 0)], [(20, 936, 330, 17), (24, 934, 350, 12), (22, 946, 374, 0)], [(44, 950, 316, 17), (52, 950, 338, 12), (50, 962, 364, 0)]): mc('tronco', q, roxo, .7, q[0][0] > 0)
for q in ([(50, 972, 262, 20), (68, 974, 288, 15), (74, 984, 322, 0)], [(48, 948, 272, 18), (64, 948, 300, 14), (68, 958, 336, 0)]): mc('tronco', q, roxo, .55)
for q in ([(54, 1002, 288, 16), (66, 1006, 312, 11), (66, 1020, 336, 0)],): mc('tronco', q, creme, .5)
# ---- cabeca: cranio e focinho, V verde na testa
LB = y_(318); EX = y_(303); Kr = rv.Cranio([rv.massa((0, y_(268), z_(922)), (39 * K, 45 * K, 48 * K, 42 * K, 44 * K), 2.1), rv.massa((0, EX, z_(894)), (21.5 * K, 16 * K, 26 * K, 30 * K, 46 * K), 2.4)], EX, LB, z_(918), ceu=4 * K, solda=7); OV, KO = [], 88 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 936; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.6)); s = 290 - Y; tes = f & (a < s * 1.12 + 1) | (~f) & (Y < 262); t.cor(CR, tes); t.cor(VE, f & (a > .30 * s + 1.2 * (s > 34)) & (a < .66 * s - .1) & (Y < 288)); t.cor(TINTA, f & risco(a, Y, [(7, 285, .8), (20, 274, 2.0), (36, 262, .6)])); t.cor(CR, (X > 906) & (Y > I(X, [906, 924, 950], [312, 296, 286])) & (a > 14))
    t.cor(TINTA, (X < 876) & (np.hypot((a - 9.5 + .35 * (Y - 304)) / 3.4, (Y - 304) / 2.6) < 1)); olho_solto(t, OV, KO, '2ca6c8', '160a16'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 898)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (964, 958, 948, 938, 928, 918, 910, 902, 894, 886, 879, 872, 867)], 3.4); m.pecas[-1]['P'][0] = p(0, 966, 268); m.pecas[-1]['espelho'] = True
def queixo(t): t.cor(RX); t.cor(RXE, t.n[..., 1] < -.6); t.cor(CR, R.Y(t.y) > 324); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 10 * K) & (R.X(t.z) < 902)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (920, 914, 906, 897, 888, 880, 873, 868)], 2.2, fundo=4 * K)
# barba, bochecha, orelha, chifre
for q in ([(0, 884, 325, 13), (0, 887, 338, 11), (0, 893, 358, 0)], [(9, 890, 324, 12), (12, 898, 334, 10), (12, 910, 352, 0)]): mc('queixo', q, creme, .7, q[0][0] > 0)
for q in ([(27, 912, 288, 16), (34, 918, 310, 17), (36, 930, 342, 0)], [(20, 906, 308, 14), (24, 912, 326, 14), (20, 922, 356, 0)], [(33, 928, 284, 16), (44, 938, 302, 13), (50, 954, 326, 0)]): mc('cabeca', q, creme, .55)
mc('cabeca', [(35, 932, 270, 9), (54, 938, 277, 11), (74, 948, 292, 0)], roxo, .5)
P.fio('cabeca', [(30, 926, 252), (39, 927, 253), (45, 928, 253)], 17, roxo, True, 10, False)
mc('cabeca', [(40, 927, 253, 14.6), (56, 930, 256, 15), (71, 938, 250, 14), (80, 943, 233, 11), (78, 940, 215, 6.4), (69, 932, 198, 0)], lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 1] < -.45), t.img)[-1], .92, True, 9)
# juba em labareda: risco creme na frente, roxo atras
for q in ([(0, 900, 240, 22), (0, 916, 212, 21), (0, 942, 182, 17), (0, 972, 158, 10), (0, 1008, 146, 0)],): mc('cabeca', q, creme, .72, False, 8, 3)
for q in ([(0, 922, 240, 32), (0, 946, 212, 32), (0, 972, 186, 22), (0, 994, 170, 0)], [(0, 944, 236, 32), (0, 976, 212, 28), (0, 1002, 188, 18), (0, 1026, 170, 0)], [(0, 960, 244, 26), (0, 996, 226, 19), (0, 1024, 196, 0)]): mc('cabeca', q, roxo, .8, False, 8)
for q in ([(18, 908, 236, 16), (25, 930, 212, 15), (28, 958, 184, 0)], [(22, 926, 236, 19), (33, 954, 212, 14), (36, 984, 182, 0)], [(24, 946, 246, 20), (34, 974, 230, 14), (38, 1004, 208, 0)]): mc('cabeca', q, roxo, .6)
mc('cabeca', [(12, 894, 246, 13), (17, 906, 224, 11), (16, 926, 200, 0)], creme, .6)
# ---- pipa: espinha no meio, uma vela por lado, abas no flanco, contas e pendente
TP = np.linspace(0, 1, 13); ES = SV([(0, 1020, 176), (0, 1048, 143), (0, 1120, 101), (0, 1184, 82), (0, 1240, 78)], 3); BE = np.vstack([SV([(26, 1060, 250), (32, 1080, 204), (58, 1108, 152), (108, 1150, 134)], 4), SV([(108, 1150, 134), (60, 1196, 98), (0, 1240, 78)], 4)[1:]])
def linha(Q, t): i = np.linspace(0, 1, len(Q)); return np.array([I(t, i, Q[:, k]) for k in range(3)])
def ped(t):
    s = t.r + .10 * np.sin(np.pi * t.c); t.cor(CR); t.cor(VE, (s > .16) & (s < .40)); t.cor(VE, (s > .60) & (s < .84)); d = (t.c < .025) | (t.c > .985); t.cor(CRE, d & (t.r < .97)); return t.img
def vela_(lado, olha):
    G = chapa(m, 'vela', [[p(*(linha(ES, t) * (1 - r) + linha(BE, t) * r + np.array((0, 0, -9)) * np.sin(np.pi * r) * np.sin(np.pi * min(1, t * 1.1)))) for r in (0, .2, .4, .6, .8, 1)] for t in TP], 2.4 * K, ped, olha, True, 2.2); return G
G = vela_(1, (.4, 1, .1)); forro(m, 'vela', G, (.4, 1, .1), 3.6 * K, ped)
P.fio('vela', [tuple(q) for q in ES[::2]], 2.2, roxo, False, 6, False)
AB = [(28, 984, 238), (36, 1010, 226), (30, 1060, 250)]; AI = [(30, 984, 241), (60, 1018, 270), (60, 1050, 298)]
def aba(t): t.cor(CR); t.cor(VE, (t.c + .25 * t.r > .52) & (t.c + .1 * t.r < .86)); return t.img
G = [[p(*(np.array(a) * (1 - r) + np.array(b) * r + np.array((7 * np.sin(np.pi * r), 0, 0)))) for a, b in zip(SV(AB, 4), SV(AI, 4))] for r in (0, .25, .5, .75, 1)]; chapa(m, 'tronco', G, 2.6 * K, aba, (1, .5, 0), True, 2.)
G = [[p(*(np.array(a) * (1 - r) + np.array(b) * r)) for a, b in zip(SV([(0, 1018, 178), (0, 1022, 172), (0, 1030, 160)], 4), SV(AB, 4))] for r in (0, .33, .67, 1)]; chapa(m, 'vela', G, 2.6 * K, lambda t: (t.cor(CR), t.cor(VE, t.r < .42), t.img)[-1], (1, .3, 0), True, 2.)
P.bola('tronco', (32, 982, 239), 11, creme, True, 10); P.fio('tronco', [(28, 966, 240), (30, 973, 239)], 9, roxo, True, 9, False); P.bola('vela', (0, 1024, 170), 7, roxo, False, 9)
P.bola('conta', (36, 1060, 251), 12, lambda t: (t.cor(CR), t.cor(RX, (t.n[..., 0] * np.sign(t.x) < .55)), t.img)[-1], True, 12); P.fio('conta', [(42, 1060, 254), (56, 1054, 270), (62, 1051, 284)], 2.6, creme, True, 6, False); P.bola('conta', (62, 1050, 290), 6.6, creme, True, 8); mc('conta', [(62, 1050, 293, 5), (62, 1051, 299, 4), (62, 1052, 306, 0)], creme, .9)
# ---- rabo: pelo roxo e creme que nasce na conta e vira fita de duas pontas
P.fio('quadril', [(0, 1062, 250), (0, 1078, 253), (0, 1092, 254)], 8, roxo, False, 8, False)
for q, c in (([(0, 1080, 252, 9), (0, 1112, 242, 11), (0, 1140, 240, 8), (0, 1166, 246, 0)], roxo), ([(7, 1080, 254, 8), (11, 1116, 252, 11), (11, 1148, 264, 8), (6, 1176, 290, 0)], creme), ([(0, 1084, 256, 9), (0, 1120, 264, 12), (0, 1150, 276, 9), (0, 1180, 298, 0)], roxo)): mc('cauda1', q, c, .7, c is creme)
def tira(L, f, s=0): P.folha('cauda2', [(a + s, X, Y, w) for a, X, Y, w in L], (.86, .5, 0), f, 3., 2, False, 2.2, 3)
def fa(t): t.cor(CR); t.cor(VE, (t.r + .12 * t.c > .02) & (t.r + .12 * t.c < .20)); t.cor(VE, (t.r + .25 * t.c > .46) & (t.r + .25 * t.c < .68)); return t.img
tira([(0, 1146, 270, 5), (0, 1168, 288, 9), (2, 1194, 298, 11), (3, 1220, 286, 12), (1, 1240, 256, 13), (-3, 1258, 232, 9), (-6, 1282, 226, .3)], fa); tira([(-3, 1160, 286, 6), (-4, 1190, 306, 8), (-4, 1220, 297, 9), (-4, 1242, 270, 11), (-3, 1262, 262, 7), (0, 1279, 276, .3)], lambda t: (t.cor(VE), t.cor(VEE, t.c > .7), t.img)[-1])
# ---- movimento: investida de chifres, corrida em trote
anima_quadrupede(m, 24, nuca=.4, bote='mordida', queda='barriga', marcha='trote', deitado={'quadril': (4, 0, 0), **par('braco', -40, 0, 16), **par('antebraco', -14), **par('mao', -10), **par('coxa', 62, 0, 20), **par('canela', 10), **par('pe', -40), 'cabeca': (6, 8, 4)}, mexe={'vela': (1.6, 0, 1.2), 'conta': (3, 0, 0), 'cauda1': (3, 4, 0), 'cauda2': (4, 8, 0)}, extra=dict(vitoria=lambda f: {'vela': (-6 * abs(S(f)), 0, 0)}, dano=lambda f: {'cabeca': (8 * np.sin(np.pi * min(1, f / .4)), 0, 0)}), tempos=dict(espera=2.4, andar=.8, ataque=1.2))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 23 * K, y_(283), 5 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .4, 1))
MED = rv.medidas('riscamenta', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(15 * K, 4), fim=round(z_(906), 4), k=.10, teto=round(LB + 4 * K, 4), pintada=0), iris=[[130, 226, 236], [44, 166, 200], [16, 92, 124]], longe=5.2); MED['olho'] = plano(OV, 16)
CARAS = rv.caras(dict(abre=1.4, bravo=1., pupila=.8, boca=0, sorriso=0), feliz=dict(boca=.35, sorriso=0), animado=dict(boca=.8, sorriso=0, bravo=.3), bravo=dict(boca=1., sorriso=0, bravo=1.5), assustado=dict(abre=1.8, boca=.5, bravo=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.4), desconfiado=dict(boca=0), ferido=dict(boca=.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
