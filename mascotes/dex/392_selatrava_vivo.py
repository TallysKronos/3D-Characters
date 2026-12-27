"""392 Selatrava, jovem Agua (linha Selacrabio): fera de seis membros enfaixada, casco turquesa com tiras cruzadas, elmo em losango de lamina dourada, mascara creme de olho rosa, dois bracos-canhao lacrados na frente, quatro pernas de no turquesa e pe em cupula, duas velas de vareta curva e corda trancada com medalha. Mascara sem boca.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=787)."""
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
from tiras import *
from chas_vivo import cranio
from dragao_pipa import rente_
from selacra import *
from lobo_vivo import folha_, petala, meia
from canino_vivo import corpo, perna
R = Regua(.0070, 1050, 446); K = R.k; I = np.interp; m = Mascote('Selatrava', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
quadrupede(m, p(0, 1112, 320), p(0, 1030, 320), p(0, 988, 304), p(60, 1050, 334), p(92, 1046, 372), p(100, 1042, 412), p(56, 1118, 340), p(80, 1140, 376), p(90, 1158, 408))
m.osso('asa', 'tronco', p(43, 1010, 280), True); m.osso('canh1', 'tronco', p(52, 1008, 296), True); m.osso('canh2', 'canh1', p(82, 1012, 338), True); m.osso('canh3', 'canh2', p(49, 958, 389), True)
m.osso('cauda1', 'quadril', p(58, 1080, 340)); m.osso('cauda2', 'cauda1', p(48, 1150, 345)); m.osso('cauda3', 'cauda2', p(4, 1206, 312))
# ---- casco em barril e tiras cruzadas
BX, BT, BB, BW = [962, 978, 992, 1020, 1055, 1090, 1122, 1142, 1150], [292, 270, 246, 220, 208, 214, 234, 266, 304], [318, 340, 354, 368, 378, 378, 368, 346, 306], [10, 28, 42, 54, 61, 60, 51, 34, 0]
SL = SV(list(zip(BX, BT, BB, BW)), 3); ql = lambda X, k: I(X, SL[:, 0], SL[:, k])
def pele(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(TU); t.cor(TUE, (t.n[..., 1] < -.35)); f = X < 994; t.cor(RX, f); t.cor(RXE, f & (t.n[..., 1] < -.3)); a = abs(t.x) / K; q = (X > 1118) & ((abs(Y - 292 - .62 * a) < 6.5) | (abs(Y - 334 + .45 * a) < 6.5)); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.35)); return t.img
corpo(m, R, [(x, a, x, b, w * K) for x, a, b, w in zip(BX[::-1], BT[::-1], BB[::-1], BW[::-1])], (2.2, 3.8), (30, 31), pele, 1.4)
def bar(X, g, h=0.): g = np.radians(g); a, b, w = (ql(X, k) for k in (1, 2, 3)); return p((w + h) * np.sin(g) ** .95 if 0 < g < 3.14 else 0, X, (a + b) / 2 - ((b - a) / 2 + h) * np.cos(g))
def tira(o, f0, w, h=2.6, g0=0, g1=180, n=11): G = [[bar(f0(g) + w * k, g, h if abs(k) < 1 else h - 3) for k in (-1, -.94, .94, 1)] for g in np.linspace(g0, g1, n)]; chapa(m, o, G, 2 * K, creme, (1, .4, 0), True, 1.5)
tira('tronco', lambda g: 1004 + .44 * g - .0011 * g * g, 7, 3); tira('tronco', lambda g: 1062 - .52 * min(g, 100), 7.6, 4.6, 0, 120, 9); tira('tronco', lambda g: 1040 + .46 * min(g, 110), 7.6, 3, 0, 180); tira('quadril', lambda g: 1120 - .42 * g + .0016 * g * g, 7, 5); tira('quadril', lambda g: 1094 + .30 * min(g, 130), 7, 3, 0, 180); tira('quadril', lambda g: 1134 - .10 * g, 5, 4.4)
for c, d, r, rz, w, h in (((0, 982, 304), (0, .35, 1), 34, 38, 11, 3), ((0, 974, 308), (.1, .2, 1), 27, 30, 10, 3)): banda(P, 'tronco', c, d, r, w, creme, False, rz, h, 13, (0, 1, 0))
def coxas(t): t.cor(RX); t.cor(RXE, t.n[..., 0] * np.sign(t.x) < -.5); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((52, 1052, 318, 18, 26), (66, 1050, 336, 23, 26), (82, 1048, 356, 22, 24), (92, 1046, 374, 19, 21), (98, 1044, 394, 16.4, 18), (101, 1042, 412, 15.4, 17), (101, 1041, 424, 18, 20))], (372, 410), coxas, 1.4, 10)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((44, 1114, 322, 18, 28), (58, 1122, 342, 23, 29), (71, 1132, 360, 23, 27), (80, 1140, 378, 20, 23), (86, 1150, 396, 17, 19), (89, 1157, 412, 16, 18), (90, 1160, 424, 18, 20))], (376, 408), coxas, 1.4, 10)
for o, c, d, r, w, h in (('braco', (72, 1049, 342), (.5, -1, 0), 24, 12, 3), ('braco', (86, 1047, 362), (.45, -1, .15), 22, 12, 3.4), ('antebraco', (94, 1045, 381), (.10, -1, -.12), 18.6, 11, 3), ('antebraco', (99, 1043, 396), (.12, -1, .14), 16.6, 9, 2.4), ('coxa', (62, 1125, 347), (.5, -1, -.4), 25, 12, 3), ('coxa', (74, 1135, 366), (.45, -1, -.35), 24, 12, 3.4), ('canela', (82, 1143, 384), (.2, -1, -.35), 20, 11, 3), ('canela', (87, 1152, 398), (.25, -1, -.4), 17.4, 9, 2.4)): banda(P, o, c, d, r, w, creme, True, r * 1.12, h, 10)
for o, c, d, r, a, X, rx in (('mao', (101, 1042, 411), (.05, 1, 0), 16.4, 101, 1040, 34), ('pe', (89.5, 1157, 409), (-.1, 1, .25), 17.4, 90, 1163, 33)):
    anel(P, o, c, d, [(q * r * .42, r * w) for q, w in ((-.80, .6), (-.62, 1.06), (-.16, 1.06), (0, .9), (.16, 1.06), (.62, 1.06), (.80, .6))], nozes, True, 10); flor(P, o, (c[0], c[1] - r - 2, c[2]), 4.6); pe_(P, o, a, X, 417, 446, rx, rx)
    m.tubo(o, [(*p(a, X, Y), u * K, v * K) for Y, u, v in ((411, 15, 16), (420, 20, 21), (428, 24, 25))], creme, 12, (0, 0, 1), True, tampa=False)
# ---- bracos-canhao
def cas(t): t.cor(RX); t.cor(RXE, t.n[..., 1] < -.3); return t.img
elip(m, 'canh1', p(56, 1006, 298), (24 * K, 23 * K, 23 * K), roxo, True, 8); BR = np.array([(56, 1006, 298), (74, 1006, 314), (83, 1012, 338)], float)
m.tubo('canh1', [(*p(*q), r * K, r * K) for q, r in zip(BR, (20, 20, 18))], roxo, 11, (0, 0, 1), True, 1.2); elip(m, 'canh2', p(83, 1012, 338), (19 * K, 19 * K, 20 * K), roxo, True, 9)
for c, d, r, w, h in (((56, 1007, 294), (.8, .5, .2), 22, 11, 3), ((66, 1006, 304), (.8, -.6, .15), 22, 12, 4), ((75, 1006, 317), (.55, -.9, -.1), 21.6, 12, 3), ((81, 1010, 331), (.2, -1, -.3), 20, 11, 3.4)): banda(P, 'canh1', c, d, r, w, creme, True, r, h, 10)
LC = [(84, 1016, 340, 17), (78, 1008, 356, 21), (66, 990, 372, 25), (55, 970, 384, 29), (49, 955, 389, 32)]; C_, W_ = canhao(P, 'canh2', LC, 38.5, cas, ('barra', 'barra'), (0, 60, 120, 180, 240, 300), 'canh3')
for c, d, r, w, h in (((82, 1013, 347), (-.3, -.9, .5), 20, 11, 3), ((73, 1001, 362), (-.6, -.6, .9), 23.4, 12, 3.4), ((62, 986, 375), (-.6, -.3, .9), 27, 11, 3)): banda(P, 'canh2', c, d, r, w, creme, True, r, h, 10, (.3, 1, 0))
# ---- varetas e velas
def lig(o): elip(m, o, p(43, 1010, 280), (15 * K, 15 * K, 15 * K), ouro, True, 11)
lig('tronco'); anel(P, 'tronco', (50, 1008, 280), (1, 0, 0), [(5, 11), (10, 10), (10.5, 7), (10.5, 0)], ouro, True, 11, (0, 1, 0)); P.fio('tronco', [(40, 1006, 284), (34, 990, 288), (30, 976, 294)], 6, ouro, True, 7, False)
VR = SV([(43, 1010, 278), (43, 1018, 246), (42.6, 1040, 212), (42, 1072, 182), (42, 1106, 164), (42, 1134, 157)], 2); P.fio('asa', [tuple(q) for q in VR], 8, ouro, True, 8, False); anel(P, 'asa', (42, 1134, 157), (0, .22, -1), [(-8, 8), (-7, 9.6), (4, 9.6), (8, 6), (9, 0)], ouro)
duas_voltas(P, 'asa', (43, 1013, 256), (0, 1, -.28), 13); duas_voltas(P, 'asa', (42, 1104, 165), (0, .5, -1), 12.4, frente=(0, 1, 0))
n = 13; u = np.linspace(0, 1, n); em = lambda Q, x: np.array([I(x, np.linspace(0, 1, len(Q)), np.array(Q, float)[:, k]) for k in range(3)]).T; rr = np.array((0, .12, .28, .44, .60, .74, .88, 1.))
PO = em(SV([(43, 1122, 160), (43, 1100, 168), (43, 1074, 184), (44, 1046, 210), (46, 1026, 242), (52, 1018, 284)], 2), rr); OU_ = em(SV([(46, 1138, 158), (80, 1168, 163), (113, 1194, 186), (130, 1212, 222), (135, 1216, 262)], 3), rr / .88); OU_[-1] = (129, 1178, 306)
def vel(t):
    a, Y = abs(t.x) / K, R.Y(t.y); t.cor(RX); up, lo = I(a, [36, 70, 99, 120, 132], [205, 216, 230, 252, 270]), I(a, [36, 70, 100, 126], [231, 246, 272, 306]); t.cor(RXE, Y > lo); t.cor(TU, poli(a, Y, [(72, 182), (108, 200), (126, 248), (113, 238), (97, 229)])); q = (Y > up) & (Y < lo); t.cor(CR, q); t.cor(CRE, q & (a > 118)); g = (t.c > .93) & (t.r < .90) | (t.r < .06); t.cor(OU, g); t.cor(OUE, g & (Y > 225)); return t.img
G = []
for k, (a, b) in enumerate(zip(PO, OU_)):
    l = np.linspace(0, 1, 8); r = rr[k]; G.append([p(*(a * (1 - c) + b * c + np.array((10, 14, -9 * (1 - r) ** .5 * min(1, 4 * r) * (1 - .6 * r) - 8 * r ** 3)) * np.sin(np.pi * c))) for c in l])
chapa(m, 'asa', G, 3 * K, vel, (.8, .4, .5), True, 2.1); P.fio('asa', [tuple(q) for q in OU_[:-1]], 4, ouro, True, 5, False)
# ---- corda no flanco e medalha
anel(P, 'quadril', (58, 1078, 341), (1, 0, 0), [(-2, 10), (0, 15), (5, 15), (6, 10), (3, 8.4)], ouro, False, 13, (0, 1, 0))
Q = SV([(60, 1080, 341), (66, 1104, 346), (62, 1130, 349), (48, 1156, 346), (26, 1182, 332), (4, 1206, 312)], 2); q_ = [p(*q) for q in Q]; i_ = len(q_) // 2; corda2(P, (('cauda1', q_[:i_ + 1]), ('cauda2', q_[i_:])), 8.4); flor(P, 'cauda3', (3, 1208, 311), 5.4, (.7, 0, -.7), (0, 1, 0), False); medalha(P, 'cauda3', (0, 1222, 292), (.72, 0, -.7), 19, [(-8, 1206, 372), (10, 1238, 366)], 8)
# ---- cabeca: mascara creme sob o elmo em losango
CB = [(262, 972, 972, 0), (266, 986, 960, 12), (276, 994, 950, 22), (289, 996, 945, 27), (302, 993, 942, 28.6), (314, 986, 940, 26), (325, 976, 941, 18), (333, 964, 945, 9), (338, 953, 950, 0)]; fc = rente_(CB, -1); hf = lambda a, Y, h: p(a, fc(a, Y, h), Y)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.6); t.cor(RX, X > 976); t.cor(RXE, (X > 976) & (Y > 314)); v = 320 - .62 * a; t.cor(BREU, (Y < v + 4) & (X < 976)); t.cor(TU, (Y < 296) & (X < 990)); return t.img
cranio(m, R, CB, cara, 3.4)
def lam(t): t.cor(OU); t.cor(OUE, (t.c > .5) & (t.r < .5) | (t.r > .88)); g = (t.r > .54) & (t.c > .24); t.cor(TU, g); t.cor(TUE, g & (t.r > .84)); return t.img
FO, DE = SV([(0, 939, 322), (12, 940, 311), (25, 945, 298), (36, 954, 281), (30, 962, 268), (18, 970, 257), (5, 978, 246)], 2), SV([(0, 940, 309), (6, 942, 303), (13, 947, 293), (18, 955, 281), (16, 962, 271), (11, 969, 261), (5, 978, 247)], 2)
chapa(m, 'cabeca', [[p(*(a * (1 - r) + b * r - np.array((0, 5 * np.sin(np.pi * r) + 2, 0)))) for a, b in zip(FO, DE)] for r in (0, .3, .55, .8, 1)], 5 * K, lam, (.3, .3, 1), True, 2.)
P.mc('cabeca', [(0, 938, 312, 4), (0, 938, 298, 5), (0, 944, 280, 4.6), (0, 954, 266, 0)], ouro, .8, 6, False)
anel(P, 'cabeca', (28, 976, 304), (1, 0, 0), [(-3, 9), (4, 9), (5, 7.6), (5, 5), (3.6, 4.6), (3.6, 0)], ouro, True, 12, (0, 1, 0))
# ---- movimento: quatro pernas andam; os canhoes ficam em guarda e batem juntos no ataque
c1_ = lambda a, b=(0, 0, 0): {**par('canh1', *a), **par('canh2', *b)}
def marreta(Z, pn, P_):
    arma = {**P_((.06, 0, .06, 0), None, (.06, 0, .06, 0)), 'pos': (0, 0, -.12 * pn.L), 'baixa': .14, 'leva': -.05, 'quadril': (-6, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (2, 0, 0), **c1_((-46, 0, 14), (-26, 0, 0)), **par('asa', -6, 0, 10)}; fundo = {**arma, 'pos': (0, 0, -.16 * pn.L), 'baixa': .20, 'quadril': (-8, 0, 0), **c1_((-60, 0, 18), (-30, 0, 0))}
    bate = {**P_((.08, 0, .30, 0), None, (.05, 0, -.12, 0)), 'pos': (0, 0, .16 * pn.L), 'baixa': .26, 'leva': .10, 'quadril': (4, 0, 0), 'tronco': (5, 0, 0), 'cabeca': (-6, 0, 0), **c1_((-8, 0, 0), (-10, 0, 0)), **par('asa', 8, 0, -8)}; quica = {**bate, **c1_((-20, 0, 4), (-14, 0, 0)), 'baixa': .22}
    return cena((0, Z), (.24, arma), (.36, fundo), (.45, bate, 'bate'), (.53, quica), (.60, bate, 'bate'), (.80, {**P_((0, .08, .10, 4), (0, 0, 0, 0), (0, 0, 0, 0)), 'baixa': .08}), (1, Z))
anima_quadrupede(m, 15, nuca=.35, queda='barriga', marcha='passo', deitado={'quadril': (2, 0, 0), **par('braco', 0, 0, 58), **par('antebraco', 0, 0, 8), **par('mao', 0, 0, -34), **par('coxa', 0, 0, 58), **par('canela', 0, 0, 8), **par('pe', 0, 0, -34), 'cabeca': (10, 6, 5), **c1_((-44, 0, 10), (4, 0, 0))}, cenas=dict(ataque=marreta), tempos=dict(ataque=1.4, andar=1.15, espera=2.8), mexe={'asa': (1, 0, 2.4), 'canh1': (2.4, 0, 1), 'canh2': (2, 0, 0), 'cauda1': (0, 3, 2), 'cauda2': (3, 5, 0), 'cauda3': (4, 6, 0)}, extra=dict(vitoria=lambda f: {**c1_((-30 * abs(S(f)), 0, 10 * abs(S(f))), (-12 * abs(S(f)), 0, 0)), **par('asa', 0, 0, 10 * abs(S(f)))}))
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 24, 8.4 * K, 4.8 * K; OC, NO = V(*hf(15.5, 313.5, .8)), uni(V(.50, .02, 1)); print('olho', OC, NO)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'f684d0', '94407a', '1a0a18', (-.022, .0015, .0026, .0038, .0046))
MED = rv.medidas('selatrava', OC, NO, KO, iris=[[255, 190, 236], [246, 128, 206], [190, 60, 150]], longe=5.); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 14, .0045)
CARAS = rv.caras(dict(abre=1.5, bravo=.9, pupila=.35, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(bravo=0), triste=dict(bravo=.1), animado=dict(bravo=.4), dormindo=dict(arco=.2))
for c_ in CARAS.values(): c_['boca'] = 0      # mascara: sem boca
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
