"""230 Algodauro, crianca Natureza: bezerro roxo de juba e topete de algodao-doce rosa em gomos, juba que termina em ponta no peito, focinho creme, chifres curtos de anel rosa, asas de pipa em vareta creme com pano lilas, rosa e azul, cascos fendidos e cauda de fita que serpenteia. A ficha mostra a risada de boca aberta, por isso tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=778)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from feras import *
from corpos import *
from cenas import *
from vivo import *
from canino_vivo import corpo, perna, olho_solto, plano
from cavaleiro_vivo import dupla, Regua
from chas_vivo import grava
from voo import molde, poli
import rosto_vivo as rv
_RX, _RS, _LI, _AZ, _CR = ('6e3468', '45223c'), ('fc8ab6', 'd2608e'), ('cb9ce2', '9a6cb8'), ('b4dcfa', '86b0dc'), ('fbf0dc', 'dcc0a4')
roxo, rosa, lil, azul, creme = (dupla(*c) for c in (_RX, _RS, _LI, _AZ, _CR)); RX, RXE, RS, RSE, LI, LIE, AZ, AZE, CR, CRE, TINTA, BOCA, GOELA, LING = map(c1, (*_RX, *_RS, *_LI, *_AZ, *_CR, '1e0c1c', '8c2444', '4c1026', 'f07c94'))
R = Regua(.0038, 1055, 418); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Algodauro', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1100, 300), p(0, 1040, 300), p(0, 1010, 255), p(30, 1012, 325), p(33, 1010, 358), p(32, 1006, 392), p(44, 1112, 325), p(48, 1114, 362), p(47, 1110, 393))
m.osso('asa', 'cabeca', p(58, 1032, 222), True); m.osso('juba', 'tronco', p(0, 990, 290)); m.osso('cauda1', 'quadril', p(0, 1142, 298)); m.osso('cauda2', 'cauda1', p(0, 1214, 325)); m.osso('cauda3', 'cauda2', p(0, 1164, 370))
# ---- corpo e pernas
corpo(m, R, [(1143, 305, 1143, 305, 0), (1139, 272, 1139, 342, 42 * K), (1124, 257, 1127, 364, 62 * K), (1098, 250, 1098, 373, 71 * K), (1062, 250, 1062, 374, 72 * K), (1028, 252, 1028, 368, 66 * K), (1002, 258, 1002, 354, 54 * K), (986, 272, 986, 334, 38 * K), (977, 300, 977, 300, 0)], (3, 4.6), (7.2, 8.4), lambda t: (t.cor(RX), t.cor(RXE, t.n[..., 1] < -.55), t.img)[-1])
pp = lambda t: (t.cor(RX), t.cor(RXE, (t.n[..., 2] < -.45) | (R.Y(t.y) < 352)), t.img)[-1]
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((26, 1014, 312, 18, 26), (32, 1012, 336, 23, 26), (33, 1010, 358, 20, 22), (33, 1007, 378, 17, 18), (32, 1004, 392, 18, 18), (32, 1003, 400, 17, 17))], (357, 391), pp, 1.6, 11)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((36, 1108, 296, 24, 34), (46, 1112, 324, 29, 32), (49, 1114, 350, 25, 26), (48, 1112, 374, 19, 20), (47, 1109, 392, 18, 18.5), (47, 1108, 400, 17, 17.5))], (362, 392), pp, 1.6, 11)
for o, a, X in (('mao', 32, 998), ('pe', 47, 1103)):      # casco fendido
    for d in (-1, 1): m.tubo(o, [(*p(a + d * 8.5, X + 3, 388 + 0 * d), 5 * K, 7 * K), (*p(a + d * 9, X, 396), 9.6 * K, 15.5 * K), (*p(a + d * 9.4, X - 1, 409), 11 * K, 18 * K), (*p(a + d * 9.4, X - 1, 418), 9.4 * K, 16 * K)], lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 1] < -.2), t.img)[-1], 9, (0, 0, 1), True, 1.4)
# ---- algodao-doce: gomos lisos, sombra em meia-lua
def la(t): t.cor(RS); t.cor(RSE, .86 * t.n[..., 1] - .34 * t.n[..., 2] < -.62); return t.img
def nuvem(o, L, n=16):      # bola lisa de nove aneis: elip tem poucos e parece pedra
    for a, X, Y, rx, ry, rz in L: c = V(*p(a, X, Y)); m.tubo(o, [(*(c + V(0, ry * K * np.sin(g), 0)), rx * K * max(0, np.cos(g)), rz * K * max(0, np.cos(g))) for g in np.radians([-90, -72, -50, -26, 0, 26, 50, 72, 90])], la, n, (0, 0, 1), a > 0, .9, livre=a == 0, tampa=False)
nuvem('tronco', [(42, 1078, 272, 42, 31, 40), (66, 1050, 300, 30, 38, 36), (0, 1058, 262, 46, 32, 50), (38, 1024, 264, 44, 34, 40)])
nuvem('juba', [(80, 994, 278, 27, 35, 33), (54, 970, 306, 35, 41, 34)]); m.tubo('juba', [(*p(0, 962 + 4 * (Y > 360), Y), rx * K, .88 * rx * K) for Y, rx in ((287, 0), (290, 13), (298, 26), (311, 35), (327, 38), (342, 35), (356, 26), (368, 13), (380, 0))], la, 16, (0, 0, 1), livre=True, tampa=False)
nuvem('cabeca', [(0, 1012, 178, 38, 36, 38), (0, 1050, 186, 36, 33, 32), (34, 1036, 184, 26, 30, 32), (38, 998, 190, 22, 28, 28), (24, 972, 204, 24, 23, 23), (0, 962, 214, 25, 23, 21)])
# ---- cabeca com mandibula
LB = y_(273.5); Kr = rv.Cranio([rv.massa((0, y_(236), z_(990)), (40 * K, 34 * K, 30 * K, 42 * K, 36 * K)), rv.massa((0, y_(261), z_(960)), (30 * K, 17 * K, 23 * K, 32 * K, 34 * K), 2.3)], y_(261), LB, z_(964), ceu=4 * K, solda=8); OV, KO = [], .335
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.5) | (X > 1000)); q = (Y > 248 + .012 * a * a + .55 * np.maximum(0, X - 948)) & (X < 975); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.6)); t.cor(TINTA, ((a - 12) / 4) ** 2 + ((Y - 258 - .3 * (a - 12)) / 2.2) ** 2 < 1)
    olho_solto(t, OV, KO, 'a468c0', '1e0c1c', 'fffaf4'); t.cor(TINTA, (X < 962) & (abs(Y - 273.5) < .9)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 958)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1026, 1021, 1012, 1001, 990, 980, 971, 963, 956, 949, 941, 934)], 4.); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 972, 272))
def qx(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.55); d = (t.u < .297) & (t.z < Kr.zl - 1.5 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 13 * K) & (R.X(t.z) < 960)); return t.img
Kr.mandibula(m, molde, qx, [z_(X) for X in (963, 956, 949, 942, 936)], 2.4, fundo=5 * K)
# ---- chifres de anel rosa
def chi(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.45); t.cor(RS, abs(t.v - .42) < .075); return t.img
HQ = suave(np.array([(*p(a, X, Y), r * K) for a, X, Y, r in ((34, 996, 214, 11), (48, 1003, 224, 12), (62, 1014, 226, 12.5), (73, 1024, 216, 11), (74, 1026, 203, 7), (67, 1021, 192, 0))]), 2); m.tubo('cabeca', [(*q[:3], max(0, q[3]), max(0, q[3])) for q in HQ], chi, 10, (0, 0, 1), True, 1.8, tampa=False)
# ---- asas de pipa: tres panos e varetas creme em Y
RA, HU = np.array((56, 1034, 224.)), np.array((80, 1104, 211.)); ED = suave(np.array([(107, 1162, 142), (128, 1184, 172), (146, 1197, 206), (143, 1180, 242), (131, 1152, 282)], float), 2)
def fpt(c, r):
    e = np.array([np.interp(c, np.linspace(0, 1, len(ED)), ED[:, i]) for i in range(3)]); k = 1 - abs(2 * c - 1); q = RA * (1 - r) + e * r; h = RA * (1 - r / .5) + HU * (r / .5) if r <= .5 else HU * (2 - 2 * r) + e * (2 * r - 1); return q * (1 - k ** 1.5) + h * k ** 1.5
def asa(t):
    s = abs(2 * t.c - 1); fora = t.r > .5 + .5 * s; t.cor(LI); t.cor(LIE, ~fora & (t.c > .5) & (t.r < .5)); t.cor(RS, fora & (t.c > .36)); t.cor(AZ, fora & (t.c > .64)); t.cor(CR, (t.r > .965) | (t.c < .02)); t.cor(LIE, fora & (abs(t.c - .36) < .008)); t.cor(LIE, t.c > .995); return t.img
chapa(m, 'asa', [[p(*fpt(c, r)) for c in np.linspace(0, 1, 9)] for r in (.05, .28, .5, .75, 1)], 2.6 * K, asa, (.6, 0, 1), True, 2.)
for L, r in (([RA - (8, 10, -1), *(fpt(.5, f) for f in (.15, .3, .5))], 5), ([fpt(.5 - .5 * s, .5 + .5 * s) for s in (0, .25, .5, .75, 1)], 4.4), ([fpt(.5 + .5 * s, .5 + .5 * s) for s in (0, .25, .5, .75, 1)], 4.4)): friso(m, 'asa', [p(*q) for q in L], r * K, creme, True, 7)
friso(m, 'asa', [p(*q) for q in ED], 2. * K, creme, True, 6); friso(m, 'asa', [p(*RA), p(*((RA + ED[0]) / 2)), p(*ED[0])], 2. * K, creme, True, 6); friso(m, 'asa', [p(*RA), p(*((RA + ED[-1]) / 2)), p(*ED[-1])], 2. * K, creme, True, 6)
elip(m, 'asa', p(*HU), (6 * K, 6 * K, 6 * K), creme, True, 9); m.tubo('asa', [(*p(60 + 3 * i, 1040 + 8 * i, 222 - i), 7 * K, 7 * K) for i in range(2)], rosa, 9, (0, 1, 0), True)
# ---- cauda de fita
elip(m, 'quadril', p(0, 1141, 298), (15 * K, 16 * K, 13 * K), la, False, 11)
FT = suave(np.array([(0, 1146, 300, 9), (-6, 1172, 299, 13), (-12, 1202, 304, 14), (-6, 1222, 322, 13), (8, 1204, 343, 12), (16, 1176, 354, 12), (12, 1160, 370, 12), (0, 1176, 383, 12.5), (-12, 1206, 386, 13), (-10, 1226, 400, 11.5), (4, 1214, 418, 10), (8, 1200, 432, 7), (4, 1206, 446, 0)], float), 3); NF = len(FT) - 1
FP = np.array([p(*q[:3]) for q in FT]); FD = uni(np.gradient(FP, axis=0)); FL = uni(np.cross(FD, V(1, .1, 0)))
def fita(o, i, j):
    def f(t): v = (i + t.r * (j - i)) / NF; t.cor(RS); q = (v * 3.2 + .1) % 1 > .5; t.cor(LI, q); t.cor(RSE, ~q & (t.c > .5)); t.cor(LIE, q & (t.c > .5)); return t.img
    chapa(m, o, [[FP[k] + FL[k] * FT[k, 3] * K * s for s in (-1, 0, 1)] for k in range(i, j + 1)], 3 * K, f, (1, .1, 0), False, 1.6)
J1, J2 = 9, 18; fita('cauda1', 0, J1); fita('cauda2', J1, J2); fita('cauda3', J2, NF)
# ---- movimento: recua, bate as asas e da a marrada
bat = lambda z, y=0: par('asa', 0, y, z)
anima_quadrupede(m, 20, bote='mordida', nuca=.7, rabo=7, queda='barriga', deitado={**par('braco', -84, 0, 12), **par('antebraco', 4), **par('mao', 10), **par('coxa', -74, 0, 26), **par('canela', 6), **par('pe', 10), 'cabeca': (16, 0, 8)}, mexe={'asa': (0, 4, 7), 'juba': (1.5, 0, 1), 'cauda2': (0, 6, 0), 'cauda3': (0, 8, 0)}, extra=dict(vitoria=lambda f: bat(-26 * abs(S(f * 2))), ataque=lambda f: bat(24 * np.sin(np.pi * np.clip(f / .42, 0, 1)) - 26 * np.sin(np.pi * np.clip((f - .40) / .3, 0, 1)), 14 * np.sin(np.pi * np.clip((f - .40) / .3, 0, 1))), queda=lambda f: bat(-34 * min(1, f / .55))))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 25 * K, y_(243), .014); print('olho', OV); OV[1] = uni(OV[1] * V(1, .4, 1))
MED = rv.medidas('algodauro', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(22 * K, 4), fim=round(z_(964), 4), k=.10, teto=round(LB + 6 * K, 4), pintada=0), iris=[[222, 176, 240], [164, 104, 192], [92, 44, 120]], longe=4.4); MED['olho'] = plano(OV, 8)
CARAS = rv.caras(dict(abre=1.6, bravo=.2, pupila=.95, sorriso=.3, boca=0), feliz=dict(boca=.9), animado=dict(boca=1), bravo=dict(boca=.35))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
