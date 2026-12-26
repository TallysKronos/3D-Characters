"""223 Viuva-negra / Seraf Seda, crianca Sombra: aranha de oito patas com bojo de pipa em varetas de bambu (gomos creme e negro, ampulheta vermelha), cabeca redonda com faixa creme em V, presas de marfim, nos de corda nas juntas, par da frente erguido segurando um fio vermelho e rabiola de tranca com dois losangos. Boca so em traco, sem cavidade.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=800); o par erguido vem da arte colorida."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import cranio
from corpos import *
from cenas import marcha4
from vivo import elip, suave
from voo import anima_voa, molde, poli
_NG, _CR, _VM, _OU = ('3a2835', '251a22'), ('faf0e1', 'd6c4b2'), ('d82648', '96182f'), ('f0b255', 'b87f3c')
negro, creme, verm, ouro = (dupla(*c) for c in (_NG, _CR, _VM, _OU)); NG, NGE, CR, CRE, VM, VME, OU, OUE, TINTA = map(c1, (*_NG, *_CR, *_VM, *_OU, '120a10'))
R = Regua(.0032, 1060, 420); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Seraf Seda crianca', (1024, 1024), 15000, min_tri=300)
PF = [(20, 1040, 311), (44, 1010, 303), (61, 985, 350), (70, 966, 420)]; PM = [(24, 1062, 311), (66, 1066, 297), (94, 1076, 346), (111, 1084, 420)]; PA = [(20, 1086, 309), (66, 1116, 291), (106, 1148, 338), (124, 1165, 420)]
quadrupede(m, p(0, 1085, 300), p(0, 1058, 298), p(0, 1030, 290), *[p(*L[i]) for L in (PF, PA) for i in (0, 1, 2)])
for o, pai, i in (('meia', 'quadril', 0), ('meia2', 'meia', 1), ('meia3', 'meia2', 2)): m.osso(o, pai, p(*PM[i]), True)
m.osso('bojo', 'quadril', p(0, 1082, 298)); m.osso('arco', 'tronco', p(0, 1022, 306)); m.osso('cauda1', 'bojo', p(0, 1186, 280)); m.osso('cauda2', 'cauda1', p(0, 1208, 352))
def fila(m, o, c, eixo, r, n=3, passo=.8, par=True, cor=None):      # no de corda: gomos lado a lado no eixo da vareta
    c, e = V(*c), uni(V(*eixo)); f = V(0, 0, 1) if abs(e[2]) < .8 else V(0, 1, 0)
    for i in range(n): b = c + e * r * passo * (i - (n - 1) / 2); m.tubo(o, [(*(b + e * r * s), r * w, r * w) for s, w in ((-.46, .66), (-.2, 1), (.2, 1), (.46, .66))], cor or verm, 9, tuple(f), par, livre=not par, tang=[tuple(e)] * 4, dens=.8)
def trancinha(m, o, P, r, n):      # corda trancada: gomos alternados
    P = np.array([V(*q) for q in P]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; at = lambda s: V(*[np.interp(s, L, P[:, i]) for i in range(3)])
    for i in range(n):
        a, b = at(L[-1] * max(0, i - .2) / n), at(L[-1] * (i + 1.1) / n); d = uni(b - a); l = uni(np.cross(d, V(0, .2, 1))) * r * .34 * (1 if i % 2 else -1); m.tubo(o, [(*(a - l), r * .5, r * .5), (*((a + b) / 2 + l), r, r), (*(b - l), r * .5, r * .5)], verm, 7, (0, .1, 1), tampa=False, livre=True)
def rosto(t, a, Y, F):      # faixa em V, tracinho da boca; a e Y na regua do bebe
    t.cor(NG); t.cor(NGE, (t.n[..., 1] < -.66)); lo, hi = np.interp(a, [0, 15, 30, 47, 70], [163, 141.5, 127, 117, 113]), np.interp(a, [0, 15, 30, 38.5, 38.6, 70], [139.5, 123.5, 114.5, 111.5, 101, 101]); t.cor(CR, (Y < lo) & (Y > hi)); t.cor(CRE, (Y < lo) & (Y > hi) & ~F & (t.n[..., 2] < -.3))
    t.cor(TINTA, F & (a < 8.4) & (abs(Y - (183 + 3 * np.sin(np.pi * np.clip(a / 8.4, 0, 1)))) < 1.1))
# ---- bojo: gomos de pipa entre varetas de bambu
BC, BX, BY, BW = 1120, 84, 88.5, 87; BYC = 223.5
FA = lambda Y: np.interp(Y, [140, 160, 185, 208, 235, 262], [58, 53, 49, 47, 41, 30]); FB = lambda Y: np.interp(Y, [140, 175, 210, 250, 280], [150, 148, 150, 162, 176]); ARC = lambda g: np.interp(g, [28, 50, 72, 93, 120, 150, 180], [263, 254, 240, 222, 246, 266, 280])
def sup(g, Y, s=1.5): g = np.radians(g); k = np.sqrt(max(0, 1 - ((Y - BYC) / BY) ** 2)); return p((BW * k + s) * np.sin(g), BC - (BX * k + s) * np.cos(g), Y)
def bojo_(t):
    a, X, Y = abs(t.x) / K, R.X(t.z), R.Y(t.y); g = np.degrees(np.arctan2(a / BW, (BC - X) / BX)); t.cor(NG); t.cor(NGE, (t.n[..., 1] < -.45)); q = (g > FA(Y)) & (g < FB(Y)) & (Y < ARC(g) + 11); t.cor(CR, q); t.cor(CRE, q & ((Y > ARC(g)) | (g > 122))); h = abs(Y - 210); t.cor(VM, (X < BC) & (h < 30) & (a < 6.5 + .66 * h)); return t.img
molde(m, 'bojo', [[R.p(BW * K * np.sin(u) * np.sin(g) if 0 < g < 3.14 else 0, BC - BX * np.sin(u) * np.cos(g), BYC - BY * np.cos(u)) for g in np.linspace(0, np.pi, 19)] for u in np.linspace(0, np.pi, 17)], bojo_, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
S_ = [(93, Y) for Y in (140, 158, 180, 202, 222)]; vr = lambda L, r=3.2: friso(m, 'bojo', [sup(*q) for q in L], r * K, ouro, True, 7)
vr([(FA(Y), Y) for Y in (140, 155, 172, 190, 208, 226, 244, 262)]); vr(S_); vr([(g, ARC(g)) for g in (30, 45, 60, 76, 93)]); vr([(FB(Y), Y) for Y in (140, 160, 185, 210, 235, 258, 277)]); vr([(g, ARC(g)) for g in (93, 112, 134, 156, 176)])
for g, Y in ((FA(208), 208), (93, 165), (62, 247), (FB(208), 208)): fila(m, 'bojo', sup(g, Y), (0, 1, 0) if g != 62 else np.array(sup(70, ARC(70))) - np.array(sup(54, ARC(54))), 4.8 * K, 1, cor=ouro)
fila(m, 'bojo', sup(93, 222, 2), (0, 1, 0), 9 * K, 3, .66); fila(m, 'bojo', sup(29, 263, 2), (-.3, 1, .2), 8 * K, 3, .66); fila(m, 'bojo', p(7, 1118, 136), (1, 0, 0), 10 * K, 3, .72); fila(m, 'bojo', p(0, 1121, 131), (0, 0, 1), 8 * K, 3, .8, False); fila(m, 'bojo', p(4, 1185, 280), (1, .5, 0), 9 * K, 2, .8)
trancinha(m, 'cauda1', [p(0, 1188, 284), p(0, 1198, 312), p(0, 1206, 334), p(0, 1208, 352)], 6 * K, 7); fila(m, 'cauda2', p(0, 1208, 353), (0, 1, 0), 8 * K, 3, .66, False)
for s, c in ((-1, negro), (1, creme)): m.tubo('cauda2', [(*p(3 * s, 1208, 356), 2 * K, 2 * K), (*p(11 * s, 1206, 381), 9.5 * K, 5 * K), (*p(8 * s, 1206, 410), 0, 0)], c, 4, (0, 0, 1), livre=True, tampa=False)
# ---- torax
def tor(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(NG); t.cor(NGE, t.n[..., 1] < -.3); t.cor(CR, abs(X - 1046 - .3 * (Y - 300)) < 3.6); return t.img
elip(m, 'tronco', p(0, 1060, 299), (25 * K, 20 * K, 42 * K), tor, False, 16, dens=2.)
# ---- patas de vareta com nos de corda
def vareta(t): n = t.n[..., 0] * .72 + t.n[..., 1] * .62; t.cor(NG); t.cor(NGE, n < -.5); t.cor(CR, n > .62); return t.img
def trecho(o, L, r): m.tubo(o, [(*p(*q), k * K, k * K) for q, k in zip(L, r)], vareta, 8, (0, 0, 1), True, 1.6, tampa=False)
dif = lambda a, b: np.array(p(*b)) - np.array(p(*a)); mei = lambda a, b, f, s=0: tuple(np.array(a, float) * (1 - f) + np.array(b, float) * f + np.array([s, 0, 0]))
for os_, (q0, q1, q2, q3) in ((('braco', 'antebraco', 'mao'), PF), (('meia', 'meia2', 'meia3'), PM), (('coxa', 'canela', 'pe'), PA)):
    trecho(os_[0], [q0, q1], (5, 5)); trecho(os_[1], [q1, q2], (5.4, 5)); trecho(os_[2], [q2, mei(q2, q3, .5, 3), q3], (5, 3.8, 0)); fila(m, os_[0], p(*mei(q0, q1, .22)), dif(q0, q1), 7 * K, 2, .8); fila(m, os_[1], p(*q1), dif(q0, q2), 8.4 * K, 3, .62); fila(m, os_[2], p(*q2), dif(q1, q3), 7.6 * K, 3, .66)
BR = [(18, 1024, 312), (42, 996, 311), (82, 972, 266), (118, 952, 284), (113, 944, 308), (109, 940, 323)]
trecho('arco', BR[:3], (5, 5, 5)); trecho('arco', BR[2:5], (5.2, 4.6, 4)); trecho('arco', BR[4:], (4, 0)); fila(m, 'arco', p(*BR[1]), dif(BR[0], BR[2]), 8 * K, 3, .66); fila(m, 'arco', p(*BR[2]), dif(BR[1], BR[3]), 8.6 * K, 3, .62); fila(m, 'arco', p(*BR[4]), dif(BR[3], BR[5]), 6.6 * K, 3, .62); fila(m, 'arco', p(*mei(BR[0], BR[1], .3)), dif(BR[0], BR[1]), 7 * K, 2, .8)
friso(m, 'arco', [p(a, 944 + 4 * (1 - a / 113), 308 + 9 * (1 - (a / 113) ** 2)) for a in (-113, -75, -38, 0, 38, 75, 113)], 1.3 * K, verm, False, 5)
# ---- cabeca com presas
HC, HY, HX, HH, HW = 1007, 281.5, 34, 29, 36
def cara(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; rosto(t, a * 66 / HW, 149.5 + (Y - HY) * 57.5 / HH, X < HC); return t.img
cranio(m, R, [(HY - HH * np.cos(g), HC + HX * np.sin(g), HC - HX * np.sin(g), HW * np.sin(g)) for g in np.linspace(0, np.pi, 11)], cara, 5.)
for a, Y in ((28, 276.5), (29.4, 283.5), (27.5, 290.5)): z = HX * np.sqrt(1 - (a / HW) ** 2 - ((Y - HY) / HH) ** 2); elip(m, 'cabeca', p(a, HC - z, Y), (3 * K, 3 * K, 2.3 * K), lambda t: (t.cor(VM), t.cor(VME, t.n[..., 1] < -.4), t.img)[-1], True, 11)
m.tubo('cabeca', [(*p(14, 987, 298), 3 * K, 3 * K), (*p(14, 981, 304), 7.4 * K, 5.4 * K), (*p(12, 979, 313), 6 * K, 4.6 * K), (*p(8.5, 981, 328), 0, 0)], lambda t: (t.cor(CR), t.cor(CRE, t.x < 11.6 * K), t.img)[-1], 8, (0, 0, 1), True, 2., tampa=False)
# ---- movimento: empina com o fio erguido e crava as presas
def bote(Z, pn, P):
    arma = {**P((0, 0, .05, 0), None, (.05, 0, .10, 0)), 'pos': (0, 0, -.04), 'baixa': .15, 'quadril': (-12, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (4, 0, 0), 'arco': (-34, 0, 0), 'cauda1': (12, 0, 0)}; alto = {**arma, 'pos': (0, 0, -.07), 'quadril': (-17, 0, 0), 'arco': (-46, 0, 0), 'baixa': .05}
    bate = {**P((.10, 0, .90, 0), (.10, 0, .90, 0), (0, 0, -.40, 6)), 'pos': (0, 0, .16), 'baixa': .55, 'quadril': (10, 0, 0), 'tronco': (5, 0, 0), 'cabeca': (12, 0, 0), 'arco': (19, 0, 0), 'cauda1': (-16, 0, 0)}
    return cena((0, Z), (.22, arma), (.36, alto), (.46, bate, 'bate'), (.56, {**bate, 'cabeca': (4, 0, 8)}), (.66, {**bate, 'cabeca': (12, 0, -6)}), (.84, {**Z, 'baixa': .1, 'arco': (-8, 0, 0)}), (1, Z))
tripe = marcha4(.50, (.40, .40), .56, 0, 0, 6, .0, (.0, .5, .0, .5), (.08, .03), (0, 0), (3, 2), (2, 2), (0, 4))
anima_quadrupede(m, 14, nuca=.5, queda='barriga', deitado={**par('meia', 0, 0, 26), **par('braco', -4, 0, 26), **par('coxa', 4, 0, 26)}, cenas=dict(ataque=bote, andar=tripe), tempos=dict(ataque=1.3, andar=.7), mexe={'bojo': (1.5, 0, 1), 'arco': (4, 0, 0)}, extra=dict(vitoria=lambda f: {'arco': (-22 * abs(S(f)), 0, 0)}, queda=lambda f: {'arco': (24 * min(1, f / .55), 0, 0)}))
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 34, 9.6 * K, 4.5 * K; OC, NO = rv.pousa(m, cara, 14.2 * K, R.p(0, 0, 288.5)[1], .02); NO = uni(NO * V(1, .5, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'e02a4c', '3a2835', '120a10', (-.022, .0012, .0022, .0032, .0040))
MED = rv.medidas('seraf_seda_crianca', OC, NO, KO, iris=[[250, 84, 100], [224, 42, 76], [168, 22, 52]], longe=6.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 22, .0045)
CARAS = rv.caras(dict(abre=1.5, bravo=.25, pupila=.10, boca=0, sorriso=0), bravo=dict(bravo=1.3), assustado=dict(abre=1.7, bravo=0), dormindo=dict(arco=.2))
for c in CARAS.values(): c.update(boca=0, pupila=.10)      # boca so em traco; olho todo vermelho
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
