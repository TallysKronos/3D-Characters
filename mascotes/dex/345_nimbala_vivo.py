"""345 Nimbala, crianca (linha Nimbalio): bola voadora de bico em V no peito, gola creme, mascara de capacete com crista e duas pontas para tras, listras azuis, olho ciano, boquinha aberta com lingua, duas velas em meia-lua com vareta de bambu presas por nos verdes e cordao com lamina de pipa saindo da nuca.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=826)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from vivo import *
from voo import anima_voa, molde, poli
from maka import Molde, risco
import rosto_vivo as rv
from potro import mecha as pmecha
SV = lambda L, n=2: suave(np.array(L, float), n)
_CR, _VM, _AZ, _VI, _BB, _VD = ('fce5c7', 'd4ac88'), ('d6242f', '931728'), ('24346a', '17234a'), ('7d172d', '50101f'), ('f3bf80', 'b07a48'), ('7ce7bf', '3f9676')
creme, verm, azul, vinho, bambu, verde = (dupla(*c) for c in (_CR, _VM, _AZ, _VI, _BB, _VD)); CR, CRE, VM, VME, AZ, AZE, VI, VIE, BB, BBE, VD, VDE, TINTA, GOELA, LING = map(c1, (*_CR, *_VM, *_AZ, *_VI, *_BB, *_VD, '14142c', '7c1c2c', 'f0706c'))
R = Regua(.0050, 1078, 432); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Nimbala', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
m.osso('corpo', None, p(0, 1082, 366)); m.osso('cabeca', 'corpo', p(0, 1078, 318)); m.osso('queixo', 'cabeca', p(0, 1050, 292)); m.osso('asa', 'corpo', p(50, 1082, 319), True); m.osso('cauda1', 'cabeca', p(0, 1096, 246)); m.osso('cauda2', 'cauda1', p(12, 1131, 168))
# ---- corpo em bola com bicos em V
XC, YC = 1082, 368
def bolao(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VI); t.cor(VIE, abs((a + .5 * (Y - 368)) % 26 - 13) < 5); t.cor(CR, Y < 413 - .95 * a + .0045 * a * a); t.cor(AZ, Y < 388 - 1.0 * a + .004 * a * a); t.cor(CR, Y < 344 - .60 * a); t.cor(VI, Y < 327 - .5 * a); return t.img
G = [[p(58 * np.sin(l) * np.sin(v) if 0 < v < 3.14 and 0 < l < 3.14 else 0, XC - 57 * np.sin(l) * np.cos(v), YC - 59 * np.cos(l)) for v in np.linspace(0, np.pi, 13)] for l in np.linspace(0, np.pi, 16)]; couro(m, ('corpo',), G, np.ones((16, 13, 1)), bolao, 1.9, p(0, XC, YC))
GO = [(38 * np.sin(g), XC - 36 * np.cos(g), 329 + 7 * np.cos(g) - 0) for g in np.linspace(0, 2 * np.pi, 21)[:-1]]; M.fio('corpo', GO, 7.6, creme, False, 7, True)
# ---- cabeca: capacete que afina no queixo em V
PF = np.array([(232, .5, 1046, 1062), (238, 22, 1033, 1080), (247, 36, 1024, 1092), (258, 44, 1019, 1099), (270, 47, 1017, 1102), (280, 44, 1018, 1101), (289, 37, 1017, 1096), (297, 28, 1015, 1089), (305, 19, 1019, 1082), (312, 10, 1026, 1076), (319, 1, 1036, 1070)], float); YS = [232, 234, 238, 243, 250, 258, 267, 276, 284, 291, 297, 303, 309, 315, 319]
def forma(Y): return [float(np.interp(Y, PF[:, 0], PF[:, i])) for i in (1, 2, 3)]
def frente(a, Y, f=0.): w, fr, bk = forma(Y); q = fr + .55 * (bk - fr); return p(a, q - (q - fr) * max(0, 1 - (abs(a) / w) ** 2) ** .5 - f, Y)
def meio(Y): w, fr, bk = forma(Y); q = fr + .55 * (bk - fr); return [p(w * np.sin(g) if 0 < g < 3.14 else 0, q - ((q - fr) if np.cos(g) > 0 else (bk - q)) * np.cos(g), Y) for g in np.linspace(0, np.pi, 17)]
def curva(L): Q = SV(L, 3); return lambda u, v: risco(u, v, Q)
F1 = curva([(6, 236, 5), (10, 252, 4.6), (7, 268, 3.2), (3, 284, .6)]); F2 = curva([(5, 283, .6), (15, 268, 3), (30, 258, 4.4), (46, 258, 5)]); F3 = curva([(24, 304, .6), (33, 295, 3), (43, 287, 3.6)])
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1064; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.6) & (Y > 296)); t.cor(AZ, f & (F1(a, Y) | F2(a, Y) | F3(a, Y))); t.cor(AZ, ~f & (abs(Y - 263) < 6))
    u = f & (Y > 301.5) & (Y < 313) & (a < 9 * np.sqrt(np.clip(1 - ((Y - 301.5) / 11.2) ** 2, 0, 1))); t.cor(GOELA, u); t.cor(LING, u & (np.hypot(a / 6.6, (Y - 312.4) / 5.6) < 1)); t.cor(TINTA, f & (Y < 302) & risco(a, Y, [(0, 300, .4), (4, 301, .7), (10.6, 299, .4)])); return t.img
couro(m, ('cabeca',), [meio(Y) for Y in YS], np.ones((len(YS), 17, 1)), pele, 2.6, p(0, 1056, 272))
chapa(m, 'queixo', [[frente(s * 10.6 * np.sqrt(1 - (r * .96) ** 2.4), 300.6 + 14.4 * r, -1.6 if abs(s) == 1 or r in (0, 1) else .7) for s in (-1, -.8, -.5, -.25, 0, .25, .5, .8, 1)] for r in (0, .09, .25, .45, .65, .82, .92, 1)], 1. * K, lambda t: t.cor(CR).img, (0, 0, 1), False, 1.6)
def mj(o, L, pinta, ach=.8, par=True, n=8, dens=1.5, v=2): pmecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in L], pinta, ach, par, n, dens, v)
def crista(t): a = abs(t.x) / K; t.cor(CR); t.cor(AZ, a > 5.4); return t.img
def aba(t): Y, X = R.Y(t.y), R.X(t.z); t.cor(CR); t.cor(AZ, (X > 1046) & (Y > np.interp(X, [1040, 1062, 1088, 1119], [252, 252.5, 255, 263]) + .6) & (Y < np.interp(X, [1040, 1088, 1119], [262, 262, 264]))); return t.img
mj('cabeca', [(0, 1027, 252, 11), (0, 1033, 240, 12), (0, 1046, 230, 13), (0, 1061, 224, 10), (0, 1078, 220, 0)], crista, .8, False, 10, 2.)
mj('cabeca', [(18, 1040, 252, 12), (34, 1062, 251, 14), (49, 1088, 254, 10), (64, 1119, 263, 0)], aba, .8, True, 9, 2.); mj('cabeca', [(20, 1052, 248, 9), (24, 1064, 243, 7), (28, 1080, 235, 0)], creme, .8)
mj('cabeca', [(34, 1056, 282, 10), (42, 1076, 279, 8), (52, 1103, 276, 0)], creme, .6); mj('cabeca', [(24, 1056, 297, 8), (31, 1070, 296, 6), (38, 1088, 294, 0)], creme, .6)
# ---- cordao da nuca e lamina de pipa
CD = SV([(0, 1092, 250), (0, 1106, 234), (2, 1116, 214), (5, 1122, 196), (9, 1127, 180), (12, 1131, 168)], 3); M.tranca('cauda1', CD, 5.6, (azul, creme), 9); M.no('cauda2', (12.6, 1131, 164), (.12, 1, -.12), 7.4, verde, False, 3)
def lam_(t): Y = R.Y(t.y); s = Y + .95 * (t.x / K - 28); t.cor(CR); t.cor(VM, (s > 96) & (s < 112) | (s > 126) & (s < 142)); t.cor(CR, t.beira < 1.6 * K); t.cor(CRE, t.c > .995); return t.img
chapa(m, 'cauda2', [[p(a0 * (1 - c) + a1 * c, 1131 + .28 * (a0 * (1 - c) + a1 * c - 12) + (160 - Y) * .30 - 3 * np.sin(np.pi * c), Y) for c in (0, .25, .5, .75, 1)] for Y, a0, a1 in ((160, 9, 18), (147, 4, 33), (129, 6.5, 50), (115, 17.5, 49.5), (98, 32, 49), (80, 47, 48.6))], 3.4 * K, lam_, (.2, 0, 1), False, 2.4)
# ---- velas em meia-lua
DE = [(73, 1095, 428), (79, 1100, 405), (70, 1092, 372), (57, 1084, 338), (60, 1088, 320), (82, 1101, 316), (107, 1124, 305), (125, 1144, 288), (133, 1153, 264), (127, 1152, 240), (108, 1145, 222)]; FO = [(73, 1095, 429), (98, 1118, 421), (124, 1142, 403), (146, 1163, 378), (161, 1178, 348), (167, 1186, 315), (163, 1183, 290), (154, 1174, 268), (142, 1165, 250), (126, 1155, 234), (108, 1145, 221)]
DE, FO = SV(DE, 2), SV(FO, 2)
def vela(t):
    c, r = t.c, t.r; t.cor(VM); t.cor(VME, (r < .62) & (abs(c - .30 - .10 * r) < .035) | (r < .62) & (abs(c - .16) < .02 + .03 * r)); t.cor(VI, (c < .34) & (r < .40 - .5 * abs(c - .20))); b = .60 + .10 * np.sin(c * 9); t.cor(CR, r > b); t.cor(AZ, (r > b + .17) & (c < .74) & (c > .05)); t.cor(CR, r > .955); t.cor(CR, c > .80 + .10 * (1 - r)); t.cor(CRE, (c > .84) & (r < .30)); t.cor(CRE, t.c > .998); return t.img
chapa(m, 'asa', [[p(*(np.array(a) * (1 - r) + np.array(b) * r + np.array((0, 7, 0)) * np.sin(np.pi * r))) for a, b in zip(DE, FO)] for r in (0, .2, .4, .6, .8, 1)], 2.8 * K, vela, (-.3, .1, 1), True, 2.4)
VR = SV([(52, 1083, 319), (64, 1090, 318), (82, 1101, 316), (107, 1124, 305), (125, 1144, 288), (133, 1153, 264), (128, 1152, 243)], 2) + (0, -1.6, 0); M.fio('asa', VR, np.linspace(5.6, 2.6, len(VR)), bambu, True, 8)
for i in (4, 6, 8): M.no('asa', VR[i], np.array(p(*VR[i + 1])) - np.array(p(*VR[i - 1])), 7 - .3 * i / 2, bambu, True, 1)
M.no('asa', (51, 1080, 319), (.8, .4, .4), 10.6, verde, True, 3, .66); M.no('asa', (51, 1079, 319), (-.5, .8, .3), 9.8, verde, True, 2, .8)
# ---- movimento: paira, abre uma vela antes da outra e gira no ataque
anima_voa(m, .12, bate=20., ritmo=2, golpe='giro', queda='costas', mexe={'cauda1': (4, 0, 5), 'cauda2': (5, 0, 6)})
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); EA, EY = 21, 281; f = frente; NO = uni(np.cross(V(*f(EA + 6, EY)) - V(*f(EA - 6, EY)), V(*f(EA, EY - 6)) - V(*f(EA, EY + 6)))); NO = uni(NO * V(.85, .5, 1.1)); OC = V(*f(EA, EY)) + NO * 1.6 * K; print('olho', OC, NO)
def olho_claro(m, osso, OC, NO, A, B, giro, reto, pele_, iris, nome, longe):
    """Olho com branco nos cantos: folha da cor da pele, maior que o olho, e a abertura inteira do desenho (2A por 2B) dentro dela."""
    from vivo import eixos
    LA, AL = eixos(NO, giro); k = B / .084; s = .092 * k / A; f = lambda v: [round(float(x), 5) for x in v]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / A, d @ AL / B; l = np.sqrt(np.clip(1 - u * u, 0, 1)); t.cor(c1(pele_))
        if not rv.LIMPA: w = (abs(v) < .84 * l) & (abs(u) < .94); t.cor(TINTA, abs(v) < l); t.cor(c1('fffaf2'), w); r = np.hypot((u + .1) / .62, v); t.cor(c1('%02x%02x%02x' % tuple(iris[1])), w & (r < 1)); t.cor(TINTA, w & (r < .5))
        return t.img
    amendoa(m, osso, OC + NO * .001, NO, A * 1.32, B * 1.34, giro, pele_, pele_, '14142c', (-.022, .0015, .0028, .0042, .0050), oval=True); m.pecas[-1]['pinta'] = pinta; rente(m, OC, NO, A * 1.32, B * 1.34, giro, k, reto, .0040, oval=True); LA, AL = eixos(NO, reto)
    MED = rv.medidas(nome, OC, NO, k, iris=iris, longe=longe); MED['olho'] = [f(OC - LA * .005 * k / s + AL * .006 * k), f(NO), f(LA * s), f(AL)]; return pinta, MED
pinta, MED = olho_claro(m, 'cabeca', OC, NO, 13 * K, 9.6 * K, 22, 14, _CR[0], [[96, 236, 240], [24, 186, 204], [10, 92, 124]], 'nimbala', 4.8)
yb = float(R.p(0, 0, 301.5)[1]); MED['boca'] = dict(y=round(yb, 4), z=round(float(frente(0, 301.5)[2]), 4), l=round(9 * K, 4), fim=round(float(frente(0, 301.5, -9)[2]), 4), k=.05, teto=round(yb, 4), pintada=0)
CARAS = rv.caras(dict(abre=1.15, bravo=.25, pupila=1., boca=.8, sorriso=0), feliz=dict(boca=.95, arco=.9, bravo=0, sorriso=0), animado=dict(abre=1.3, boca=1., sorriso=0), bravo=dict(abre=1.05, bravo=1., boca=.6, sorriso=0), assustado=dict(abre=1.35, bravo=0, pupila=.6, boca=.6), piscadinha=dict(abre=1.15, boca=.8, sorriso=0), triste=dict(abre=1., boca=0), dormindo=dict(boca=0, arco=.6, bravo=-.3), desconfiado=dict(abre=.6, boca=0), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
