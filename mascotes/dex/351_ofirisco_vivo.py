"""351 Ofirisco, crianca (linha Ofirante): cobrinha rubi e creme enrolada numa roda, peito creme largo, vareta de bambu na beira, gola de duas pontas presa por no verde, cabecona de elmo com crista e abas, olho verde de fenda, boca aberta sorrindo e rabo torcido com bandeirola.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=744)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from vivo import *
from voo import anima_rasteja, cena, par, molde, poli, onda
from maka import Molde, risco
import rosto_vivo as rv, serpente as sp
from potro import mecha as pmecha
SV = lambda L, n=2: suave(np.array(L, float), n)
_RB, _CR, _BB, _VD = ('a91141', '6e0a2c'), ('fef0de', 'dcb498'), ('f9cf7e', 'c4843e'), ('8fe26c', '4c9a3a')
rubi, creme, bambu, verde = (dupla(*c) for c in (_RB, _CR, _BB, _VD)); RB, RBE, CR, CRE, BB, BBE, TINTA, BOCA, GOELA, LING = map(c1, (*_RB, *_CR, *_BB, '24060e', '7a1426', '4a0a18', 'e8686c'))
R = Regua(.0029, 1050, 543); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); I = np.interp; m = Mascote('Ofirisco', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
for o, pai, q, d in (('tronco', None, (4, 1059, 500), 0), ('pescoco1', 'tronco', (0, 962, 452), 0), ('pescoco2', 'pescoco1', (0, 976, 388), 0), ('cabeca', 'pescoco2', (0, 1002, 336), 0), ('queixo', 'cabeca', (0, 975, 306), 0), ('asa', 'pescoco2', (28, 992, 352), 1), ('cauda1', 'tronco', (8, 1150, 440), 0), ('cauda2', 'cauda1', (4, 1118, 235), 0)): m.osso(o, pai, p(*q), bool(d))
# ---- roda no chao e peito que sobe ate a gola
def anel_(g, Y, r): g = np.radians(g); return (6 + 88 * np.sin(g), 1059 - 104 * np.cos(g), Y, r)
P = [anel_(*q) for q in ((-352, 504, 30), (-330, 502, 38), (-300, 501, 42), (-268, 500, 43), (-236, 497, 44), (-204, 492, 46), (-180, 490, 47), (-150, 492, 46), (-118, 497, 45), (-88, 499, 44), (-58, 499, 44), (-34, 497, 46))] + [(-22, 962, 489, 50), (-6, 955, 468, 49), (0, 953, 444, 44), (0, 960, 416, 35), (0, 971, 390, 26), (0, 983, 366, 20), (0, 994, 344, 20), (0, 1002, 322, 22)]
fora_ = lambda q: uni(V(q[0] - 6, 0, 1059 - q[1])) * .55 + V(0, -.85, 0)
bar = [fora_(q) for q in P[:11]] + [(-.35, -.7, .75), (-.15, -.45, 1), (0, -.15, 1), (0, .15, 1), (0, .3, 1), (0, .3, 1), (0, .2, 1), (0, .2, 1), (0, .2, 1)]
rx = lambda i, r: r * (1.28 if i in (12, 13) else 1.22 if i in (14, 15) else 1.08 if i in (11, 16) else 1)
c = sp.Corpo(m, ['tronco', 'pescoco1', 'pescoco2', 'cabeca'], [p(-4, 954, 456), p(0, 971, 390), p(0, 997, 336)], [(*p(*q[:3]), rx(i, q[3]) * K, q[3] * K) for i, q in enumerate(P)], bar, .05); s = lambda *q: c.perto(p(*q)); S0, SG = s(-22, 962, 489), s(0, 971, 390)
def pele(t):
    z = 26 * (2 * abs((t.s * 4.4 + .1) % 1 - .5) - .5); g = np.interp(t.s, [S0 - .12, S0 + .02, SG - .03, SG + .06], [70, 62, 62, 74]); f = np.interp(t.s, [S0 - .16, S0 - .02], [1, 0]); t.cor(RB); t.cor(RBE, (t.n[..., 1] < -.1) & (f > .5)); t.cor(CR, t.ang < g + z * f); t.cor(CR, (f > .5) & (abs(t.ang - 158 + z * .8) < 13)); t.cor(CRE, (t.ang < g + z * f) & (t.n[..., 1] < -.62))
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; q = (f < .5) & (t.ang < g) & (X < 1010); t.cor(CRE, q & (abs(a - I(Y, [380, 430, 520], [9, 21, 36])) < 1.1) & (Y > 392)); t.cor(CRE, q & (Y < 392)); return t.img
c.pele(pele, 16, 1.5)
g = np.radians(np.linspace(-128, 128, 27)); BR = np.stack([6 + 129 * np.sin(g), 1059 - 146 * np.cos(g), 517 - 5 * (1 - np.cos(g))], 1); M.fio('tronco', BR, 6.4, bambu, False, 8)
for i in (1, 5, 9, 12, 14, 17, 21, 25): M.no('tronco', BR[i], np.array(p(*BR[min(i + 1, 26)])) - np.array(p(*BR[i - 1])), 8.4, bambu, False, 1)
# ---- rabo torcido e bandeirola
TB = [(6, 1118, 492, 40), (9, 1138, 446, 35), (12, 1156, 402, 27), (12, 1167, 356, 18.5), (11, 1168, 312, 15), (9, 1153, 270, 13.5), (5, 1122, 236, 11.5), (-2, 1101, 208, 9.5), (-4, 1103, 184, 8)]
cx = np.array([p(*q[:3]) for q in TB]); d = sp.Corpo(m, ['tronco', 'cauda1', 'cauda2'], [p(9, 1138, 446), p(6, 1124, 238)], [(*q, r[3] * K, r[3] * K) for q, r in zip(cx, TB)], np.tile(V(.2, 0, 1), (len(TB), 1)), .05); L_ = d.s[-1]
def rabo(t): v = t.s / L_; h = (t.u * 1. + t.s * 5.2) % 1; t.cor(RB); t.cor(CR, h < I(v, [0, .18, .32, 1], [.12, .20, .42, .46])); t.cor(RBE, (h > .90)); t.cor(CRE, (h < .46) & (h > .39) & (v > .3)); return t.img
d.pele(rabo, 12, 1.5); M.no('cauda2', (3, 1112, 172), (.62, .70, -.62), 9.6, verde, False, 3, .66)
FL = [((8, 1113, 163), (13, 1122, 170)), ((31, 1121, 134), (26, 1149, 167)), ((58, 1136, 117), (43, 1177, 165)), ((90, 1168, 111), (65, 1201, 170))]; PT = [(122, 1207, 119), (99, 1196, 129), (79, 1191, 141), (86, 1206, 160), (91, 1221, 182)]
def pano(t): z = .30 + .16 * abs(t.c * 2 - 1); t.cor(RB); t.cor(CR, (t.r > z) & (t.r < z + .34 + .10 * np.sin(t.c * 9)) & (t.c > .13) & (t.c < .87)); t.cor(RBE, t.c > .998); return t.img
chapa(m, 'cauda2', [[p(*(np.array(a) * (1 - u) + np.array(b) * u)) for u in (0, .25, .5, .75, 1)] for a, b in FL] + [[p(*q) for q in PT]], 3.6 * K, pano, (-.7, 0, 1), False, 2.)
# ---- gola de duas pontas e no
GB = SV([(17, 972, 352), (30, 986, 356), (32, 1002, 363), (18, 1016, 370), (0, 1020, 372)], 3); GT = SV([(20, 974, 344), (46, 996, 310), (118, 1100, 335), (58, 1062, 329), (0, 1050, 338)], 3)
GT = np.stack([I(np.linspace(0, 1, 13), [0, .12, .27, .42, .56, .70, .85, 1], [q[i] for q in ((19, 974, 345), (38, 988, 319), (72, 1024, 301), (118, 1104, 335), (84, 1084, 334), (56, 1066, 328), (26, 1056, 333), (0, 1052, 339))]) for i in range(3)], 1); GT[5] = (118, 1104, 335)
def gola(t): z = .62 + .16 * abs(((t.c * 4.2 + .4) % 1) * 2 - 1); t.cor(RB); t.cor(CR, (t.r > z) & (t.c > .14) & (t.c < .80)); t.cor(BB, (t.r > .93) & (t.c > .36) & (t.c < .62)); t.cor(RBE, t.r < .10); return t.img
chapa(m, 'asa', [[p(*(np.array(a) * (1 - r) + np.array(b) * r + np.array((3, 0, 5)) * np.sin(np.pi * r))) for a, b in zip(GB, GT)] for r in (0, .25, .5, .75, 1)], 2.6 * K, gola, (.4, -.6, .5), True, 1.9)
for e, r in ((0, 26.5), (1, 28)): sp.argola(m, 'pescoco2', p(0, 989 - 4 * e, 360 + 11 * e), uni(V(0, 1, .38)), (r * K, 25 * K), 6.2 * K, verde, 16, 6, (0, 0, 1))
sp.no_corda(m, 'pescoco2', p(0, 962, 358), 24 * K, (0, .30, 1), verde, 6)
# ---- cabeca com mandibula
z_ = lambda X: float(R.p(0, X, 0)[2]); y_ = lambda Y: float(R.p(0, 0, Y)[1]); LB = y_(306.5); Kr = rv.Cranio([rv.massa((0, y_(268), z_(992)), (59 * K, 60 * K, 52 * K, 55 * K, 64 * K)), rv.massa((0, y_(296), z_(966)), (36 * K, 18 * K, 38 * K, 41 * K, 44 * K), 2.1)], y_(296), LB, z_(963), ceu=8 * K, solda=6); OV = []
sobr = lambda a: I(a, [0, 9, 20, 40, 56, 62], [291, 287, 279, 262, 268, 285])
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 985; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.55)); t.cor(RB, f & (Y < sobr(a))); t.cor(RB, ~f & (Y < I(X, [985, 1000, 1030, 1056], [250, 247, 250, 258]))); t.cor(RB, ~f & (Y > I(X, [985, 1010, 1056], [292, 274, 263])) & (Y < I(X, [985, 1010, 1056], [294, 300, 306]))); t.cor(RBE, (X > 1012) & (Y > 300))
    b1, b2 = I(a, [0, 14, 28, 40, 44], [285, 268, 247, 224, 214]), I(a, [0, 14, 28, 40, 44], [263, 250, 236, 223, 215]); t.cor(CR, (Y < b1) & (Y > b2) & (X < 1000)); t.cor(TINTA, f & (np.hypot((a - 10 + .5 * (Y - 300)) / 1.5, (Y - 299) / 3) < 1))
    d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 958)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1055, 1051, 1044, 1033, 1020, 1007, 995, 984, 974, 964, 954, 945)], 3.); m.pecas[-1]['P'][0] = p(0, 1056, 272); m.pecas[-1]['espelho'] = True
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); d = (t.u < .297) & (t.z < Kr.zl - 2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 17 * K) & (R.X(t.z) < 962)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (965, 959, 952, 946, 940)], 2.2, fundo=6 * K)
def mj(o, L, pinta, ach=.8, par=True, n=8, dens=1.5, v=2): pmecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in L], pinta, ach, par, n, dens, v)
def cri(t): t.cor(RB); t.cor(RBE, t.n[..., 1] < -.4); return t.img
mj('cabeca', [(0, 944, 247, 3), (0, 954, 232, 9), (0, 972, 219, 13), (0, 998, 211, 14), (0, 1028, 210, 10), (0, 1062, 208.5, 0)], cri, .8, False, 10, 1.6)
def aba(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(RB); t.cor(CR, (Y > I(X, [980, 1010, 1050, 1110], [247, 246, 254, 280])) & (Y < I(X, [980, 1010, 1050, 1110], [264, 262, 264, 281]))); t.cor(RBE, (t.n[..., 1] < -.35) & (Y > 268)); return t.img
mj('cabeca', [(32, 986, 258, 20), (47, 1014, 251, 25), (62, 1046, 256, 20), (75, 1078, 268, 11), (87, 1110, 283, 0)], aba, .55, True, 10, 2.); mj('cabeca', [(40, 1000, 292, 12), (47, 1022, 290, 11), (50, 1056, 298, 0)], creme, .5)
# ---- movimento: aperta a roda, estica o pescoco e volta
Pz = lambda a, b, c_, z=0, y=0, **k: {'pescoco1': a, 'pescoco2': b, 'cabeca': c_, **par('asa', 0, y, z), **k}; rab = lambda a, z=0: {'cauda1': (a, 0, z), 'cauda2': (a * 1.2, 0, z)}
def estica(Z):
    arma = Pz((-10, 0, 0), (-16, 0, 0), (22, 0, 0), -10, 12, tronco=(0, -10, 0), pos=(0, 0, -.05), **rab(8)); fundo = Pz((-14, 0, 0), (-22, 0, 0), (32, 0, 0), -14, 16, tronco=(0, -16, 0), pos=(0, 0, -.09), **rab(14)); vai = Pz((26, 0, 0), (24, 0, 0), (-40, 0, 0), 14, -8, tronco=(0, 8, 0), pos=(0, 0, .22), **rab(-26))
    return cena((0, Z), (.20, arma), (.32, fundo), (.44, vai, 'bate'), (.56, {**vai, 'cabeca': (-30, 0, 0), **rab(-16)}), (.80, Pz((-5, 0, 3), (-6, 0, 0), (8, 0, 0), 4, 0, **rab(6))), (1, Z))
def tomba(Z):
    leva = Pz((-12, 6, 6), (-14, 6, 6), (-8, -10, 8), 14, -10, pos=(0, 0, -.05), **rab(-12)); tonta = Pz((6, 0, -8), (8, 0, -10), (12, 0, -8), -8, 6, **rab(8, 8)); fim = {**Pz((38, 8, 12), (42, 8, 12), (-58, 10, 16), 4, 6), 'cauda1': (-20, 0, -66), 'cauda2': (0, 0, 6)}
    return cena((0, Z), (.09, leva, 'bate'), (.27, tonta), (.42, {**tonta, 'pescoco2': (10, 0, 10), **rab(4, -8)}), (.58, fim, 'cai'), (.65, {**fim, 'pescoco1': (24, 8, 12)}, 'bate'), (.74, fim, 'cai'), (1, fim))
anima_rasteja(m, mexe={'cauda1': (2, 0, 4), 'cauda2': (3, 0, 5), 'asa': (0, 2, 3)}, cenas=dict(ataque=estica, queda=tomba), tempos=dict(ataque=1.3, andar=1.))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OC, NO = rv.pousa(m, cara, 35 * K, y_(274), 5 * K); print('olho', OC, NO); NO = uni(NO * V(.85, .6, 1.1)); OV[:] = [OC, NO, *eixos(NO, 14), 15.5 * K, 18.5 * K]
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, 15.5 * K, 18.5 * K, 14, '86d864', _RB[0], '24060e', (-.022, .0015, .0028, .0042, .0050), oval=True)
MED = rv.medidas('ofirisco', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(28 * K, 4), fim=round(z_(955), 4), k=.09, teto=round(LB + 8 * K, 4), pintada=0), iris=[[190, 246, 140], [128, 214, 92], [58, 138, 48]], longe=4.6); MED['olho'] = rente(m, OC, NO, 15.5 * K, 18.5 * K, 14, KO, 8, oval=True)
def palpebra(t, f=pinta):
    """Fechada, a palpebra continua o desenho da testa: rubi em cima, creme embaixo."""
    f(t); rv.LIMPA and t.cor(CR, R.Y(t.y) >= sobr(abs(t.x) / K)); return t.img
for q in m.pecas:
    if q['pinta'] is pinta: q['pinta'] = palpebra
pinta = palpebra
CARAS = rv.caras(dict(abre=1.7, bravo=.25, pupila=.55, boca=.6, sorriso=0), feliz=dict(boca=.8, arco=.9), animado=dict(boca=1., bravo=0, pupila=.8), bravo=dict(bravo=1.1, boca=.7), assustado=dict(boca=.45, bravo=0, pupila=.4), dormindo=dict(arco=.4, boca=0), ferido=dict(boca=.4), triste=dict(boca=.1), desconfiado=dict(olharX=0, boca=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
