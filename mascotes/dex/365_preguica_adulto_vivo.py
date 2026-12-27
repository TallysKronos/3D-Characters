"""365 Preguica do cacau, adulto: preguica enorme de bracos compridos, pelo vinho e juba creme em camadas, chifres de folha, manto de folhas verdes e marrons preso por varetas douradas com botoes nos ombros, garras creme e rabiola de duas folhas. As folhas do manto levantam no ataque e na vitoria (vela de abrigo). A arte mostra a boca aberta: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=773)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from vivo import *
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from voo import poli, molde
from preguica import Peles, Casca, Rosto, cor_folha, SV
import rosto_vivo as rv
_VI, _CR, _VE, _MR, _OU, _NO = ('7c3040', '521c2a'), ('fce4bc', 'd8b084'), ('9ca828', '6e7a1c'), ('b45c28', '7e3c1c'), ('ecc424', 'a88616'), ('9a4c34', '682c22')
vinho, creme, ouro, corda = (dupla(*c) for c in (_VI, _CR, _OU, _NO)); VI, VIE, CR, CRE, TINTA, BOCA, GOELA, LING = map(c1, (*_VI, *_CR, '1c0c0e', '8a2c34', '3a0c14', 'ee8c8c'))
R = Regua(0.0064, 1060, 456); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Preguica do cacau', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
quadrupede(m, p(0, 1130, 330), p(0, 1060, 300), p(0, 985, 236), p(80, 1028, 262), p(104, 1012, 336), p(113, 986, 414), p(37, 1120, 345), p(41, 1106, 396), p(41, 1114, 430)); m.osso('orelha', 'cabeca', p(26, 962, 200), True); m.osso('asa', 'tronco', p(8, 1050, 186), True); m.osso('cauda1', 'quadril', p(0, 1180, 266))
# ---- corpo
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VI); t.cor(VIE, t.n[..., 1] < -.5); q = (Y > 330 - .3 * (1100 - X)) & (a < 44) & (X < 1100); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.55)); return t.img
corpo(m, R, [(1190, 322, 1190, 322, 0), (1172, 262, 1170, 374, 46 * K), (1130, 210, 1126, 384, 62 * K), (1080, 192, 1074, 382, 66 * K), (1036, 190, 1030, 372, 64 * K), (1002, 204, 996, 346, 52 * K), (980, 228, 978, 308, 34 * K), (970, 268, 970, 268, 0)], (2.4, 3.6), (90, 91), pele, 1.4)
def perna_(t): t.cor(VI); t.cor(VIE, t.n[..., 0] * np.sign(t.x) < -.5); return t.img
membro = lambda os_, L, J: perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, perna_, 1.5, 12)
def patao(osso, a, X0, X1, topo, w, base, cor, n=3):
    H = (0, 1, 0); L = X0 - X1; h = base - topo; q = lambda a, f, y: p(a, X0 - L * f, base - y); m.tubo(osso, [(*q(a, 0, h * .46), w * .68 * K, h * .44 * K), (*q(a, .26, h * .53), w * .95 * K, h * .53 * K), (*q(a, .54, h * .50), w * K, h * .50 * K), (*q(a, .76, h * .40), w * .9 * K, h * .38 * K)], cor, 14, H, True)
membro(('braco', 'antebraco', 'mao'), [(66, 1032, 226, 24, 34), (84, 1030, 258, 32, 40), (98, 1022, 300, 34, 41), (108, 1008, 345, 37, 45), (113, 994, 388, 38, 46), (113, 986, 418, 35, 41), (113, 984, 440, 28, 33)], (336, 412))
membro(('coxa', 'canela', 'pe'), [(30, 1124, 322, 26, 38), (38, 1114, 354, 30, 45), (41, 1106, 386, 28, 40), (41, 1111, 412, 22, 27), (41, 1116, 438, 22, 24)], (396, 430))
elip(m, 'mao', p(113, 978, 432), (35 * K, 19 * K, 32 * K), vinho, True, 11); P.garras('mao', (87, 104, 121, 138), 962, 416, 456, 10.4, creme, 15)
patao('pe', 41, 1138, 1080, 428, 24, 456, vinho); P.garras('pe', (26, 41, 56), 1088, 430, 456, 8.4, creme, 14)
# ---- pelo: juba creme em tres camadas e mechas vinho nos bracos
def peito(t): a, Y = abs(t.x) / K, R.Y(t.y); t.cor(CR); t.cor(CRE, abs((Y + .75 * a - 292) % 36) < 3.2); return t.img
m.tubo('tronco', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((982, 254, 40, 24), (974, 278, 45, 24), (975, 306, 42, 22), (984, 336, 32, 18), (994, 362, 16, 12), (1000, 384, 0, 0))], peito, 16, livre=True, dens=1.8)
for q in ([(34, 972, 262, 14), (44, 962, 284, 10), (40, 966, 306, 0)], [(44, 984, 290, 16), (54, 976, 316, 11), (48, 982, 344, 0)], [(24, 968, 300, 14), (30, 962, 324, 10), (24, 972, 350, 0)], [(36, 990, 326, 14), (40, 988, 348, 9), (32, 996, 372, 0)], [(10, 964, 286, 13), (10, 958, 306, 9), (6, 964, 326, 0)]): P.mc('tronco', q, creme)
for o, q in (('braco', [(116, 1012, 300, 17), (136, 1010, 326, 12), (148, 1014, 354, 0)]), ('braco', [(98, 1056, 300, 17), (106, 1074, 328, 12), (104, 1076, 362, 0)]), ('antebraco', [(132, 996, 344, 18), (154, 992, 372, 13), (164, 996, 404, 0)]), ('antebraco', [(114, 1042, 348, 18), (120, 1060, 380, 13), (118, 1060, 416, 0)]), ('antebraco', [(136, 1008, 384, 16), (154, 1012, 410, 11), (158, 1016, 438, 0)]), ('antebraco', [(82, 1008, 352, 15), (70, 1008, 378, 11), (68, 1012, 408, 0)]), ('coxa', [(60, 1128, 350, 14), (66, 1138, 374, 10), (60, 1140, 398, 0)])): P.mc(o, q, vinho)
# ---- manto: folhas marrons por baixo, verdes por cima, em duas metades que levantam
CA = Casca(P, [(1004, 178), (1040, 166), (1080, 168), (1120, 186), (1156, 222), (1184, 268), (1198, 322)], [(74, 1000, 262), (96, 1040, 312), (100, 1080, 338), (96, 1116, 352), (82, 1152, 384), (54, 1180, 394), (6, 1202, 392)]); fv, fm = cor_folha(*_VE, '848f20', 'b8c238'), cor_folha(*_MR, '964a22')
for A_, B_, w, f in (((.30, 56), (.46, 104), 20, 3), ((.48, 50), (.64, 103), 20, 3.6), ((.66, 46), (.80, 102), 21, 3), ((.80, 24), (.97, 84), 21, 3.6), ((.66, 12), (.98, 40), 17, 4.4)): CA.folha('asa', A_, B_, w, f, fm)
for A_, B_, w, f in (((.40, 26), (.84, 62), 21, 8), ((.22, 40), (.62, 86), 22, 9), ((.10, 30), (.50, 60), 20, 12), ((.02, 12), (.36, 34), 17, 14)): CA.folha('asa', A_, B_, w, f, fv)
CA.folha('tronco', (.10, 0), (.86, 0), 26, 12, fv, par=False, olha=(0, 1, -.4))
# folhas do ombro, no braco
for L, c in (([(112, 1034, 262, 8), (134, 1036, 286, 18), (148, 1034, 310, 13), (154, 1028, 336, 0)], fm), ([(110, 1008, 262, 8), (128, 996, 284, 17), (140, 990, 304, 12), (146, 988, 324, 0)], fm), ([(92, 1020, 232, 9), (118, 1016, 246, 25), (142, 1012, 268, 19), (162, 1006, 292, 0)], fv)): P.folha('braco', L, (.80, .55, .25), c, 3.2, 5, True)
# ---- varetas douradas, botoes e a do meio
NB = (92, 1012, 240); P.fio('tronco', [NB, (90, 1036, 210), (76, 1072, 194), (56, 1112, 196)], 5, ouro); P.fio('tronco', [(56, 1112, 196), (44, 1146, 218), (24, 1172, 246), (3, 1184, 262)], 4.6, ouro); P.fio('tronco', [NB, (89, 992, 258), (76, 980, 284), (64, 984, 310), (52, 1006, 326), (36, 1030, 330)], 4.6, ouro)
P.fio('tronco', [CA.ficha(u, 0, 19) for u in (.17, .28, .40, .54, .68, .80)], 4.4, ouro, False)
P.bola('tronco', (56, 1112, 196), 9, ouro); P.bola('tronco', NB, 16, ouro, True, 11); P.bola('tronco', (102, 1003, 238), 8, dupla('fbe06a', 'b8901a'), True, 9)
P.rabiola('cauda1', 1186, 260, ((1234, 186), (1256, 224)), 17, corda, _CR, 12, (7, -4))
# ---- cabeca
LB = y_(239); Kr = rv.Cranio([rv.massa((0, y_(222), z_(960)), (47 * K, 37 * K, 40 * K, 33 * K, 36 * K)), rv.massa((0, y_(233), z_(936)), (20 * K, 13 * K, 20 * K, 24 * K, 28 * K), 2.3)], y_(233), LB, z_(930), ceu=4 * K, solda=6); OV, KO = [], 84 * K
MZ = [(-1, 226), (5, 225), (12, 208), (24, 200), (38, 202), (47, 212), (50, 230), (50, 280), (-1, 280)]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 962; t.cor(VI); t.cor(VIE, X > 980); q = f & poli(a, Y, MZ); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.55)); t.cor(TINTA, (X < 950) & risco(a, Y, [(8, 216, .7), (20, 206, 2.1), (34, 203, .5)])); olho_solto(t, OV, KO, '6a3420', '1c0c0e'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 925)); return t.img
from maka import risco
Kr.molda(m, molde, cara, [z_(X) for X in (994, 989, 979, 968, 957, 946, 938, 931, 925, 920, 916, 913.5)], 3.4); m.pecas[-1]['P'][0] = p(0, 996, 224); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 950, 238))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 9 * K) & (R.X(t.z) < 930)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (934, 929, 924, 919, 915)], 2.3, fundo=5 * K)
elip(m, 'cabeca', p(0, 912.5, 227), (6.4 * K, 4.4 * K, 4 * K), lambda t: t.cor(TINTA).img, False, 11); dente = lambda t: (t.cor(c1('fff4dc')), t.cor(CRE, t.n[..., 0] * np.sign(t.x) < -.5), t.img)[-1]
m.tubo('cabeca', [(*p(14, 922, 236), 3.6 * K, 3.4 * K), (*p(14.6, 917.6, 241), 3.6 * K, 3.2 * K), (*p(14.4, 917.4, 253), 0, 0)], dente, 8, par=True, tampa=False); m.tubo('queixo', [(*p(6, 918, 240), 1.8 * K, 1.8 * K), (*p(6, 917.4, 234.6), 0, 0)], dente, 6, par=True, tampa=False)
for q, f in (([(36, 950, 214, 13), (50, 954, 214, 9), (64, 962, 206, 0)], creme), ([(36, 948, 230, 14), (52, 953, 232, 10), (67, 962, 230, 0)], creme), ([(32, 946, 244, 14), (47, 952, 250, 10), (60, 960, 254, 0)], creme), ([(36, 952, 202, 12), (49, 952, 197, 8), (60, 954, 188, 0)], vinho), ([(40, 966, 242, 17), (56, 972, 254, 12), (68, 980, 268, 0)], vinho)): P.tufo('cabeca', q, f)
for q in ([(24, 942, 254, 13), (28, 940, 268, 9), (26, 944, 284, 0)], [(8, 936, 256, 13), (8, 932, 272, 9), (6, 936, 290, 0)]): P.mc('cabeca', q, creme)
for q in ([(0, 952, 200, 11), (0, 944, 184, 8), (0, 948, 166, 0)], [(9, 954, 200, 10), (12, 948, 184, 7), (14, 956, 168, 0)], [(0, 954, 190, 14), (0, 972, 176, 11), (0, 1000, 168, 0)], [(20, 960, 198, 10), (28, 960, 184, 7), (34, 968, 176, 0)], [(0, 972, 206, 18), (0, 992, 200, 14), (0, 1016, 206, 0)]): P.mc('cabeca', q, vinho)
P.orelha('orelha', [(18, 956, 194), (30, 966, 178), (46, 986, 162), (62, 1006, 150), (76, 1024, 138)], [(46, 978, 212), (62, 990, 206), (76, 1004, 190), (83, 1016, 166), (77, 1025, 139)], *_VE, '5c661a', 12, miolo=(.34, .80))
P.folha('orelha', [(12, 950, 196, 5), (18, 954, 180, 11), (22, 960, 164, 9), (20, 968, 146, 0)], (.35, .1, 1), cor_folha(*_VE, '848f20'), 3., 4, True)
# ---- movimento: levanta a vela de folhas e rasga com as garras
ab = lambda k: par('asa', -3 * k, -8 * k, 20 * k)
def sobe(f): return ab(float(np.interp(f, [0, .22, .40, .56, .75, 1], [0, .5, 1.5, .5, .2, 0])))
anima_quadrupede(m, 16, nuca=.4, bote='garra', queda='barriga', marcha='passo', deitado={'quadril': (5, 0, 0), **par('braco', -56, 0, 14), **par('antebraco', -6), **par('mao', -12), **par('coxa', 74, 0, 20), **par('canela', 4), **par('pe', -60), 'cabeca': (2, 8, 4)}, mexe={'orelha': (1.5, 0, 2), 'cauda1': (4, 6, 0), 'asa': (0, 0, 1.2)}, extra=dict(ataque=sobe, vitoria=lambda f: ab(1.1 + .4 * S(f, 2))), tempos=dict(espera=3., andar=1.3, ataque=1.3))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 24 * K, y_(219), 6 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .4, 1))
MED = rv.medidas('preguicaAdulto', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(15 * K, 4), fim=round(z_(930), 4), k=.09, teto=round(LB + 4 * K, 4), pintada=0), iris=[[150, 84, 52], [98, 50, 32], [52, 24, 18]], longe=5.4); MED['olho'] = plano(OV, 16)
CARAS = rv.caras(dict(abre=1.35, bravo=.95, pupila=.9, boca=0, sorriso=0), feliz=dict(boca=.4, sorriso=0), animado=dict(boca=.9, sorriso=0, bravo=.3), bravo=dict(boca=.9, sorriso=0, bravo=1.5), assustado=dict(abre=1.7, boca=.5), triste=dict(boca=0), dormindo=dict(boca=0, arco=.4), desconfiado=dict(boca=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
