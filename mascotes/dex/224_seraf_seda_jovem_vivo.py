"""224 Viuva-negra / Seraf Seda, jovem Sombra: aranha esguia de quatro patas em lamina, quatro bracos-asa de pipa de membrana creme e barra vermelha ligados por um fio, elmo escuro com faixa em V, dois olhos grandes e oito pequenos vermelhos, presas, gola creme em V, peito em escudo, bojo com varetas de bambu e ampulheta de lado, rabiola de tranca com dois losangos. Sem boca na arte.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=801)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import cranio, tronco_
from corpos import *
from cenas import marcha4
from vivo import elip, suave
from voo import anima_voa, molde, poli
from alado_vivo import leque_
from general_vivo import grade
_NG, _CR, _VM, _OU = ('3a2835', '251a22'), ('faf0e1', 'd6c4b2'), ('d82648', '96182f'), ('f0b255', 'b87f3c')
negro, creme, verm, ouro = (dupla(*c) for c in (_NG, _CR, _VM, _OU)); NG, NGE, CR, CRE, VM, VME, OU, OUE, TINTA = map(c1, (*_NG, *_CR, *_VM, *_OU, '120a10'))
R = Regua(.0041, 1036, 466); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Seraf Seda jovem', (1024, 1024), 15000, min_tri=300)
PF = [(12, 1016, 303), (21, 1008, 322), (26, 994, 361), (31, 984, 385), (34, 968, 438), (35, 960, 466)]; PA = [(17, 1038, 302), (38, 1056, 310), (60, 1090, 357), (70, 1106, 382), (84, 1126, 438), (90, 1133, 466)]
quadrupede(m, p(0, 1036, 296), p(0, 1022, 288), p(0, 1014, 243), *[p(*L[i]) for L in (PF, PA) for i in (0, 2, 4)])
m.osso('bojo', 'quadril', p(0, 1050, 288)); m.osso('arco', 'tronco', p(0, 1022, 250)); m.osso('asa', 'tronco', p(26, 1033, 230), True); m.osso('cauda1', 'bojo', p(0, 1156, 318)); m.osso('cauda2', 'cauda1', p(0, 1185, 398))
def fila(m, o, c, eixo, r, n=3, passo=.8, par=True, cor=None):      # no de corda: gomos lado a lado no eixo da vareta
    c, e = V(*c), uni(V(*eixo)); f = V(0, 0, 1) if abs(e[2]) < .8 else V(0, 1, 0)
    for i in range(n): b = c + e * r * passo * (i - (n - 1) / 2); m.tubo(o, [(*(b + e * r * s), r * w, r * w) for s, w in ((-.46, .66), (-.2, 1), (.2, 1), (.46, .66))], cor or verm, 9, tuple(f), par, livre=not par, tang=[tuple(e)] * 4, dens=.8)
def trancinha(m, o, P, r, n):      # corda trancada: gomos alternados
    P = np.array([V(*q) for q in P]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; at = lambda s: V(*[np.interp(s, L, P[:, i]) for i in range(3)])
    for i in range(n):
        a, b = at(L[-1] * max(0, i - .2) / n), at(L[-1] * (i + 1.1) / n); d = uni(b - a); l = uni(np.cross(d, V(0, .2, 1))) * r * .34 * (1 if i % 2 else -1); m.tubo(o, [(*(a - l), r * .5, r * .5), (*((a + b) / 2 + l), r, r), (*(b - l), r * .5, r * .5)], verm, 7, (0, .1, 1), tampa=False, livre=True)
# ---- bojo deitado: gomos creme de lado, varetas em aro
BJ = suave(np.array([(1046, 284, 284.5, 0), (1052, 276, 299, 11), (1064, 267, 313, 29), (1080, 261, 322, 44), (1100, 257, 328, 54), (1118, 258, 330, 56), (1135, 265, 329, 50), (1148, 279, 326, 34), (1156, 298, 322, 16), (1160, 312, 312.5, 0)], float), 2)
def sup(X, g, s=1.5): t0, b0, w = (np.interp(X, BJ[:, 0], BJ[:, i]) for i in (1, 2, 3)); g = np.radians(g); return p((max(w, 0) + s) * np.sin(g), X, (t0 + b0) / 2 - ((b0 - t0) / 2 + s) * np.cos(g))
GT = lambda X: np.interp(X, [1048, 1075, 1105, 1135, 1156], [40, 30, 27, 34, 60]); GB = lambda X: np.interp(X, [1048, 1075, 1105, 1135, 1156], [82, 97, 104, 108, 110])
def bojo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t0, b0, w = (np.interp(X, BJ[:, 0], BJ[:, i]) for i in (1, 2, 3)); g = np.degrees(np.arctan2(a / np.maximum(w, .5), ((t0 + b0) / 2 - Y) / np.maximum((b0 - t0) / 2, .5))); t.cor(NG); t.cor(NGE, t.n[..., 1] < -.4)
    q = (g > GT(X)) & (g < GB(X)); t.cor(CR, q); t.cor(CRE, q & (g > GB(X) - 9)); h = abs(Y - 285); t.cor(VM, q & (h < 11.5) & (abs(X - 1104 - .1 * (Y - 285)) < 2.4 + .58 * h)); return t.img
molde(m, 'bojo', [[p(max(w, 0) * np.sin(g) if 0 < g < 3.14 else 0, X, (a + b) / 2 - (b - a) / 2 * np.cos(g)) for g in np.linspace(0, np.pi, 17)] for X, a, b, w in BJ], bojo_, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
vr = lambda L, r=2.2, c=ouro: friso(m, 'bojo', [sup(*q) for q in L], r * K, c, True, 6)
vr([(X, GT(X)) for X in (1050, 1062, 1078, 1096, 1114, 1132, 1146, 1155)], 1.9, creme)
for X in (1080, 1118, 1141): vr([(X, g) for g in np.linspace(GT(X), 128, 7)]); fila(m, 'bojo', sup(X, GT(X), 2), (0, 0, 1), 4.4 * K, 2, .8); fila(m, 'bojo', sup(X, 128, 2), (0, 0, 1), 4.2 * K, 2, .8); fila(m, 'bojo', sup(X, 78, 2), (0, 1, 0), 3.3 * K, 1, cor=ouro)
fila(m, 'bojo', p(0, 1157, 317), (0, -.5, -1), 7.5 * K, 3, .66, False)
trancinha(m, 'cauda1', [p(0, 1160, 320), p(0, 1174, 336), p(0, 1183, 360), p(0, 1185, 398)], 5.6 * K, 10); fila(m, 'cauda2', p(0, 1185, 399), (0, 1, 0), 6.4 * K, 3, .66, False)
for s, c_ in ((-1, negro), (1, creme)): m.tubo('cauda2', [(*p(3 * s, 1185, 402), 2 * K, 2 * K), (*p(9 * s, 1184, 426), 8 * K, 4 * K), (*p(6 * s, 1185, 460), 0, 0)], c_, 4, (0, 0, 1), livre=True, tampa=False)
# ---- peito em escudo, gola creme em V e abas
def peito(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(NG); t.cor(NGE, (t.n[..., 1] < -.35) | (X > 1026)); d = np.where(Y < 277, 12 + .5 * (Y - 262), 19.5 * (311 - Y) / 34); t.cor(CR, (X < 1019) & (Y > 262) & (a < d) & (a > d - 4.2)); return t.img
tronco_(m, R, [(314, 1013, 1013, 0), (307, 1030, 1007, 9), (298, 1042, 1002, 15.5), (286, 1043, 997, 18.5), (274, 1037, 994, 21), (264, 1031, 995, 19), (254, 1027, 1000, 12.5), (246, 1024, 1003, 8.5), (234, 1024, 1003, 8.5)], (300, 286), peito, 2.)
m.tubo('quadril', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1034, 294, 12, 12), (1046, 289, 9, 9), (1056, 287, 11, 11))], negro, 10, (0, 1, 0), livre=True)
elip(m, 'quadril', p(9, 1030, 301), (10 * K, 13 * K, 14 * K), negro, True, 10)
def gol(t): t.cor(CR); t.cor(CRE, (t.r > .62) & (t.r < .70) | (t.c > .86)); t.cor(NG, t.c > .995); return t.img
grade(m, p, K, 'tronco', ([(0, 1001, 263), (8, 1001, 254), (14, 1006, 247), (18, 1017, 243), (17, 1030, 243), (11, 1036, 245)], [(0, 995, 270), (11, 997, 261), (20, 1003, 254), (26, 1017, 250), (24, 1034, 249), (13, 1041, 250)], [(0, 990, 279), (14, 994, 268), (26, 1001, 261), (34, 1016, 257), (30, 1040, 257), (14, 1046, 256)]), gol, esp=2.4, dens=2.4)
petala(m, p, K, 'tronco', [(18, 1012, 257, 9), (27, 1011, 270, 10), (28, 1012, 285, 0)], folha_(*_NG, *_CR, .22), (.8, .1, .6), True, 3, 3, 2.4)
# ---- quatro patas em lamina
def lam_(t): n = volta(t, 28); t.cor(NG); t.cor(NGE, n < -.5); t.cor(CR, n > .945); return t.img
dif = lambda a, b: np.array(p(*b)) - np.array(p(*a)); mei = lambda a, b, f: tuple(np.array(a, float) * (1 - f) + np.array(b, float) * f)
def trecho(o, L, r, f=None, par=True): m.tubo(o, [(*p(*q), k * K, k * K * .86) for q, k in zip(L, r)], f or lam_, 8, (0, 0, 1), par, 1.8, tampa=False)
for os_, q in ((('braco', 'antebraco', 'mao'), PF), (('coxa', 'canela', 'pe'), PA)):
    trecho(os_[0], [q[0], q[1], q[2]], (7, 6.8, 5)); trecho(os_[1], [q[2], q[3], q[4]], (4.4, 7.6, 3.6)); trecho(os_[2], [mei(q[3], q[4], .96), mei(q[4], q[5], .2), q[5]], (3.6, 4, 0)); fila(m, os_[1], p(*q[2]), dif(q[1], q[3]), 7 * K, 3, .62)
# ---- quatro bracos-asa de pipa e o fio
KN, W1 = (26, 1033, 230), [(66, 1078, 147), (88, 1105, 94), (123, 1145, 126), (150, 1177, 212)]; W2 = [(58, 1068, 216), (108, 1122, 188), (131, 1163, 279)]
def memb(t):
    x = t.c * 6; t.cor(CR); t.cor(CRE, (x < 2) & (t.r > .4) & (x > 1.2)); cr = x >= CI
    for k in RB: t.cor(VM, abs(x - k) < .055 / np.maximum(t.r, .2))
    b = cr & (t.r > .90 - .05 * (x - CI) / (6 - CI)); t.cor(VM, b); t.cor(VME, b & (t.r > .965)); t.cor(VM, x > 5.86); return t.img
bast = lambda t: (t.cor(NG), t.cor(NGE, volta(t, 200) > .3), t.img)[-1]
for o, J, fo, CI, RB, sb in (('arco', W1[0], [W1[1], mei(W1[1], W1[2], .5), W1[2], (134.5, 1156, 142), (143, 1166, 162), (148.5, 1173, 187), W1[3]], 2, (2, 3.4, 4.7), (0, 0, -38)), ('asa', W2[0], [W2[1], (116, 1132, 197), (122, 1141, 209), (128, 1149, 224), (131.5, 1156, 240), (132.5, 1161, 258), W2[2]], 0, (1.5, 3., 4.5), (4, 0, -34))): leque_(m, p, K, o, J, fo, sb, memb, (0, 0, 1), 1.5, 6, 1.5)
vh = lambda o, L, r: friso(m, o, [p(*q) for q in L], r * K, bast, True, 7)
vh('arco', [(12, 1020, 254), (18, 1026, 244), KN, mei(KN, W1[0], .5), W1[0], W1[1]], 4.); vh('arco', [W1[1], mei(W1[1], W1[2], .5), W1[2]], 3.2); vh('asa', [(20, 1028, 238), mei(KN, W2[0], .3), W2[0], W2[1]], 3.4)
for o, q, a, b, r in (('arco', KN, KN, W1[0], 7.4), ('arco', W1[0], KN, W1[1], 6.4), ('arco', W1[1], (77, 1090, 120), W1[2], 6.4), ('arco', W1[2], W1[1], W1[3], 5.6), ('asa', W2[0], KN, W2[1], 5.8), ('asa', W2[1], W2[0], W2[1], 5.6)): fila(m, o, p(*q), dif(a, b), r * K, 3, .62)
friso(m, 'arco', [p(a, 1078, 148 + 2 * (1 - (a / 66) ** 2)) for a in (-66, -33, 0, 33, 66)], 1. * K, verm, False, 5)
# ---- cabeca: elmo com pontas, faixa em V e presas
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(NG); t.cor(NGE, t.n[..., 1] < -.62); lo = np.interp(a, [0, 5, 9, 16, 30], [225, 217, 213.5, 207.5, 205]); hi = np.interp(a, [0, 5, 9, 15, 30], [219.5, 212.5, 209.5, 204, 201.5]); t.cor(CR, (X < 1021) & (Y < lo) & (Y > hi)); return t.img
CB = [(201.5, 1014, 1011, 0), (204.5, 1025, 1003, 10), (211, 1029, 994, 17), (219, 1028, 988, 20.5), (227, 1026, 985, 21.5), (235, 1022, 985, 18.5), (241, 1014, 988, 12), (245, 1003, 993, 5), (246.5, 998, 997, 0)]
cranio(m, R, CB, cara, 5.)
petala(m, p, K, 'cabeca', [(11, 1014, 204, 7), (18, 1027, 208, 5), (22, 1040, 212, 0)], negro, (.5, 1, 0), True, 3, 2, 2.)
CS = suave(np.array(CB, float), 3)
for a, Y, r, gi in ((8.6, 218.6, 2.3, .5), (14.2, 215.8, 2.7, .35), (18.2, 221.8, 2.5, .5), (17.6, 231, 2.6, .4)):
    b_, f_, w_ = (np.interp(Y, CS[:, 0], CS[:, i]) for i in (1, 2, 3)); X = (b_ + f_) / 2 - (b_ - f_) / 2 * np.sqrt(max(0, 1 - (a / w_) ** 2)); m.tubo('cabeca', [(*p(a + r * 1.5 * s, X + (.9 * r * s if a > 12 else 0), Y - gi * r * s * 1.6), k * r * .8 * K, k * r * .8 * K) for s, k in ((-1, 0), (-.5, .8), (0, 1), (.5, .8), (1, 0))], lambda t: (t.cor(VM), t.cor(VME, t.n[..., 1] < -.4), t.img)[-1], 7, (0, 0, 1), True, 2., tampa=False)
fa_ = lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 0] < -.3), t.img)[-1]
m.tubo('cabeca', [(*p(8, 989, 235), 2 * K, 2 * K), (*p(8.6, 983.5, 239), 4 * K, 3 * K), (*p(8, 981.5, 245), 3.2 * K, 2.6 * K), (*p(5, 983, 254), 0, 0)], fa_, 8, (0, 0, 1), True, 2., tampa=False); m.tubo('cabeca', [(*p(12.6, 990, 235), 1.7 * K, 1.7 * K), (*p(12.6, 987.5, 239), 1.6 * K, 1.6 * K), (*p(11.4, 988, 244), 0, 0)], fa_, 6, (0, 0, 1), True, 2., tampa=False)
# ---- movimento: empina, abre as asas e crava as duas patas da frente
ab = lambda x, z=0: {'arco': (x, 0, 0), **par('asa', x * .6, 0, z)}
def crava(Z, pn, P):
    arma = {**P((.04, .50, .20, 0), (.04, .42, .10, 0), (.05, 0, .04, 0)), 'pos': (0, 0, -.06), 'baixa': .14, 'quadril': (-14, 0, 0), 'tronco': (-8, 0, 0), 'cabeca': (10, 0, 0), 'cauda1': (14, 0, 0), **ab(-14, 14)}; alto = {**arma, 'quadril': (-19, 0, 0), 'baixa': .08, **ab(-22, 22)}
    bate = {**P((.06, 0, .46, 0), (.06, 0, .40, 0), (0, 0, -.22, 6)), 'pos': (0, 0, .16), 'baixa': .26, 'quadril': (12, 0, 0), 'tronco': (12, 0, 0), 'cabeca': (6, 0, 0), 'cauda1': (-16, 0, 0), **ab(26, -14)}
    return cena((0, Z), (.24, arma), (.37, alto), (.47, bate, 'bate'), (.58, {**bate, 'baixa': .22}), (.68, bate), (.86, {**Z, 'baixa': .1}), (1, Z))
anima_quadrupede(m, 15, nuca=.5, rabo=6, queda='barriga', deitado={**par('braco', -30, 0, 106), **par('antebraco', 10, 0, -84), **par('mao', 0, 0, -10), **par('coxa', 24, 0, 74), **par('canela', -10, 0, -78), **par('pe', 0, 0, -10)}, marcha='passo', cenas=dict(ataque=crava), tempos=dict(ataque=1.35, andar=1.0), mexe={'bojo': (1.5, 0, 1), 'arco': (2.5, 0, 0), 'asa': (3, 3, 4)}, extra=dict(vitoria=lambda f: ab(-10 * abs(S(f)), 16 * abs(S(f))), queda=lambda f: ab(-46 * min(1, f / .55), 14 * min(1, f / .55))))
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 26, 6.8 * K, 3. * K; OC, NO = rv.pousa(m, cara, 9.6 * K, R.p(0, 0, 226.6)[1], .008); NO = uni(NO * V(1, .5, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'f01c34', '3a2835', '120a10', (-.022, .0012, .0022, .0032, .0040))
MED = rv.medidas('seraf_seda_jovem', OC, NO, KO, iris=[[255, 84, 92], [240, 28, 52], [176, 14, 40]], longe=6.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 18, .0050)
CARAS = rv.caras(dict(abre=1.5, bravo=.3, pupila=.10, boca=0, sorriso=0), bravo=dict(bravo=1.3), assustado=dict(abre=1.7, bravo=0), dormindo=dict(arco=.2))
for c_ in CARAS.values(): c_.update(boca=0, pupila=.10)      # sem boca na arte; olho todo vermelho
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
