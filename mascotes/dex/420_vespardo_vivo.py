"""420 Vespardo, crianca Sombra (linha Vesperalito): filhote atarracado debaixo de uma carapaca-tenda creme de barra coral, armada em bambu com nos verdes e zigue-zague verde-escuro nas costas; rosto creme de pontas, barriga lilas, mangas creme em pernas vinho e rabo trancado de ponta em losango. A arte mostra a boca aberta: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=786)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni, vira
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
from canino_vivo import corpo, perna, olho_solto, plano, mecha, sem_espelho
from potro import casco
from voo import poli, molde, anima_voa
from preguica import Peles, SV
import rosto_vivo as rv
from tiras import *
_CR, _VI, _RO, _VE, _NO, _BA, _CO = ('fdecd9', 'c8aa98'), ('6a2848', '3c1426'), ('db87dc', '9c559a'), ('234840', '162e2a'), ('84e08c', '48a05c'), ('f0b85c', 'b07a3a'), ('f59c81', 'c06e5a')
creme, vinho, lilas, verde, nov, bambu, coral = (dupla(*c) for c in (_CR, _VI, _RO, _VE, _NO, _BA, _CO)); CR, CRE, VI, VIE, RO, ROE, VE, VEE, CO, COE, TINTA, BOCA, GOELA, LING = map(c1, (*_CR, *_VI, *_RO, *_VE, *_CO, '1a1018', '8c2c3a', '3c0e1a', 'f08878'))
R = Regua(.0042, 1085, 442); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Vespardo', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
quadrupede(m, p(0, 1160, 335), p(0, 1070, 330), p(0, 1016, 326), p(62, 1038, 345), p(80, 1022, 388), p(82, 1012, 418), p(64, 1166, 345), p(82, 1178, 388), p(83, 1180, 418))
m.osso('queixo', 'cabeca', p(0, 968, 336)); m.osso('cauda1', 'quadril', p(0, 1208, 332)); m.osso('cauda2', 'cauda1', p(0, 1235, 266))
mc = lambda o, L, cor, h=.6, par=True, n=7, v=2: P.mc(o, L, cor, h, n, par, v)
# ---- barriga lilas de gomos
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; e = t.n[..., 1] < -.5; t.cor(RO); t.cor(ROE, e); q = Y < 318; t.cor(VI, q); g = [abs(X - c - k * (Y - 320) - s * ((Y - 320) / 80) ** 2) < 1.1 for c, k, s in ((1106, -.02, -14), (1150, -.1, -26), (1050, 0, 8))]; t.cor(ROE, (g[0] | g[1] | g[2]) & ~q); t.cor(ROE, (X < 1030) & (a < 1.) & ~q); return t.img
corpo(m, R, [(a, b, c, d, w * K) for a, b, c, d, w in [(1200, 332, 1200, 340, 0), (1192, 302, 1190, 370, 50), (1162, 272, 1158, 396, 76), (1120, 256, 1115, 407, 86), (1080, 254, 1080, 408, 88), (1045, 264, 1045, 402, 82), (1015, 286, 1013, 386, 64), (996, 310, 996, 364, 42), (986, 336, 986, 340, 0)]], (2., 3.6), (90, 91), pele, 1.8)
# ---- pernas: manga creme de barra coral, canela vinho, tornozeleira de no verde
def per(X0):
    def f(t):
        X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; n = t.n[..., 0] * np.sign(t.x); h = 379 - .16 * (a - 78); t.cor(VI); t.cor(VIE, n < -.45); q = Y < h; t.cor(CR, q); t.cor(CRE, q & (n < -.45)); t.cor(CO, q & (Y > h - 6)); s = (X - X0) / 22; z = 352 + 7 * abs((s % 1) * 2 - 1); t.cor(VE, (n > -.2) & (abs(Y - z) < 5.4)); return t.img
    return f
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((50, 1046, 322, 22, 32), (62, 1040, 342, 31, 38), (72, 1033, 360, 34, 38), (77, 1028, 377, 34, 37), (79, 1025, 382, 24, 27), (81, 1019, 398, 22, 25), (82, 1014, 416, 23, 26), (82, 1010, 432, 29, 31), (82, 1010, 442, 29, 31))], (384, 412), per(1030), 2., 13)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((52, 1162, 322, 24, 36), (64, 1166, 342, 32, 42), (74, 1171, 360, 34, 41), (79, 1176, 377, 34, 39), (80, 1178, 382, 24, 28), (82, 1181, 398, 22, 25), (83, 1181, 416, 23, 26), (83, 1180, 432, 28, 31), (83, 1180, 442, 28, 31))], (384, 412), per(1172), 2., 13)
for o, a, X, w, D in (('mao', 82, 984, 12, (-22, 0, 22)), ('pe', 83, 1155, 12, (-21, 0, 21))):
    for d in D: x = X + 4 * abs(d) / 22; m.tubo(o, [(*p(a + d, x + dx, Y), w * u * K, w * v * K) for dx, Y, u, v in ((10, 412, .4, .3), (5, 417, .82, .95), (0, 426, 1.02, 1.3), (-2, 436, 1.06, 1.45), (-2, 442, 1., 1.4))], creme, 10, par=True, dens=1.4)
for o, a, X in (('mao', 82, 1017), ('pe', 83, 1181)): M.fio(o, [(a + 26 * np.sin(g), X - 29 * np.cos(g), 406 + 3 * np.cos(g)) for g in np.linspace(0, 2 * np.pi, 13)], 5., creme, True, 6, True); M.no(o, (a + 16, X - 25, 408), (1, 0, .5), 7, nov, True, 3, .7)
# ---- carapaca-tenda: arcos do espinhaco ate a beira
TP = np.array([(955, 238), (990, 218), (1028, 200), (1062, 188), (1092, 183), (1130, 190), (1165, 214), (1189, 250), (1202, 294), (1207, 330)], float); BP = np.array([(121, 1060, 320), (123, 1063, 320), (125, 1067, 320), (126, 1086, 316), (123, 1106, 314), (113, 1133, 314), (93, 1160, 318), (66, 1183, 324), (34, 1200, 329), (.6, 1207, 331)], float); s_ = np.linspace(0, 1, 10)
def ten(s, f, h=0.):
    sg, f = (-1 if f < 0 else 1), abs(f); x, y = (I(s, s_, TP[:, k]) for k in (0, 1)); a, X, Y = (I(s, s_, BP[:, k]) for k in (0, 1, 2)); q = 1 - np.cos(f); c = np.array((0, 1090, 330.)); r = np.array((a * np.sin(f) ** .95 if f > 0 else 0, x + (X - x) * q - 20 * np.sin(2 * f) * max(0, 1 - s * 3.2) ** 1.5, y + (Y - y) * q)); d = r - c; r = r + d / np.linalg.norm(d) * h; r[0] = sg * max(r[0], 0) if f > 0 else 0; return p(*r)
ZZ = [(1066, 180), (1094, 180), (1112, 215), (1143, 212), (1164, 240), (1184, 243), (1212, 292), (1200, 306), (1176, 260), (1152, 258), (1132, 232), (1101, 235), (1074, 202)]
def tend(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, (Y > 303 - .10 * abs(X - 1130)) & (t.r > .3)); t.cor(VE, poli(X, Y, ZZ)); t.cor(CO, t.r < .052); return t.img
FS = np.linspace(0, np.pi / 2, 11); RS = sorted(set(list(s_) + [.05, .17, .28])); GT = chapa(m, 'tronco', [[ten(s, f) for f in np.r_[-FS[:0:-1], FS]] for s in RS], 5 * K, tend, (0, 1, 0), False, 2.4); forro(m, 'tronco', np.array(GT), (0, 1, 0), 6.4 * K, vinho, False, 1.)
ln = lambda pts, r=5.2, par=True: M.fio('tronco', [((q[0]) / K, R.X(q[2]), R.Y(q[1])) for q in pts], r, bambu, par, 7)
ln([ten(2 / 9, f, 4) for f in FS]); ln([ten(s, np.pi / 2, 3) for s in np.linspace(2 / 9, 1, 12)]); ln([ten(s, 0, 4) for s in np.linspace(2 / 9, 1, 16)], par=False); ln([ten(s, 0, 4) for s in np.linspace(.012, 2 / 9, 5)], 6., False); M.fio('tronco', [(127, 1066, 321), (112, 1056, 329), (96, 1046, 337), (80, 1038, 344)], 5.2, bambu, True, 7)
M.no('tronco', (0, 1028, 195), (1, 0, 0), 12, nov, False, 3, .8); M.no('tronco', (128, 1067, 320), (0, 1, .2), 11, nov, True, 3, .75); M.no('quadril', (0, 1210, 332), (0, .3, -1), 11, nov, False, 3, .7)
# ---- cabeca de pontas com mandibula
LB = y_(337); EX = y_(328); Kr = rv.Cranio([rv.massa((0, y_(308), z_(988)), (53 * K, 44 * K, 42 * K, 40 * K, 38 * K), 2.2), rv.massa((0, EX, z_(960)), (25 * K, 15 * K, 32 * K, 24 * K, 34 * K), 2.4)], EX, LB, z_(962), ceu=5 * K, solda=8); OV, KO = [], 104 * K
def bo_(X, Y): return poli(X, Y, [(966, 344), (979, 339), (985, 329), (1002, 325), (1030, 334), (1006, 336), (992, 340), (987, 350)])
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.6); f = X < 985; t.cor(VE, bo_(X, Y)); t.cor(VE, f & poli(a, Y, [(-1, 262), (9, 268), (20, 276), (13, 288), (-1, 311)])); t.cor(TINTA, (X < 945) & risco(a, Y, [(5, 325, 1.3), (8, 323.4, .6)])); olho_solto(t, OV, KO, '9a58d4', '1a1018'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 952)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1025, 1020, 1010, 999, 988, 977, 968, 960, 954, 949, 945, 941, 938)], 3.6); m.pecas[-1]['P'][0] = p(0, 1026, 308); m.pecas[-1]['espelho'] = True
def queixo(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, t.n[..., 1] < -.4); t.cor(VE, bo_(X, Y)); d = (t.u < .297) & (t.z < Kr.zl - 1.6 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 11 * K) & (X < 954)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (964, 958, 952, 946, 941)], 2.4, fundo=6 * K)
for a, X, r in ((13, 946, 2.2),): m.tubo('cabeca', [(*p(a, X, 335.6), r * K, r * K), (*p(a, X - .4, 343), 0, 0)], creme, 6, par=True, tampa=False)
def pv(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, t.n[..., 1] < -.4); t.cor(VE, (X > 1000) & (X < 1009) & (Y > 310)); return t.img
for q in ([(42, 984, 318, 16), (57, 1000, 322, 12), (75, 1026, 330, 0)], [(40, 986, 298, 16), (55, 1002, 293, 12), (71, 1026, 289, 0)], [(24, 974, 282, 14), (43, 988, 269, 12), (64, 1008, 256, 0)], [(26, 986, 336, 17), (42, 1000, 343, 12), (56, 1014, 354, 0)], [(12, 984, 272, 10), (20, 996, 262, 7), (28, 1010, 256, 0)]): mc('cabeca', q, pv, .55)
mc('cabeca', [(0, 954, 300, 5), (0, 958, 280, 11), (0, 976, 262, 11), (0, 1000, 246, 0)], lambda t: (t.cor(VE), t.cor(CR, R.Y(t.y) < 266), t.img)[-1], .7, False, 8)
mc('cabeca', [(0, 1000, 330, 30), (0, 1020, 336, 32), (0, 1044, 340, 26), (0, 1060, 342, 0)], vinho, 1., False, 12, 2)
# ---- rabo trancado de ponta em losango
M.tranca('cauda1', SV([(0, 1212, 333), (0, 1230, 331), (0, 1240, 314), (0, 1240, 292), (0, 1235, 272)], 3), 8, (nov, vinho), 9); M.no('cauda2', (0, 1235, 262), (0, 1, 0), 9.4, nov, False, 3, .66)
D = lambda X, Y: ((X - 1238) * .75, X, Y); mix = lambda a, b, f: tuple(np.array(a) * (1 - f) + np.array(b) * f)
def los(t): t.cor(RO); t.cor(ROE, t.c > .92); q = t.beira > 6.4 * K; t.cor(CR, q); t.cor(VE, q & (t.r > .28 + .16 * abs(((t.c * 1.5) % 1) * 2 - 1)) & (t.r < .60 + .16 * abs(((t.c * 1.5) % 1) * 2 - 1))); return t.img
chapa(m, 'cauda2', [[p(*mix(a, b, c)) for c in (0, .25, .5, .75, 1)] for a, b in ((D(1230, 256), D(1241, 257)), (D(1222, 236), D(1254, 238)), (D(1221, 220), D(1266, 226)), (D(1226, 205), D(1267, 206)), (D(1246, 192), D(1267, 190)), (D(1266, 176), D(1268, 177)))], 4 * K, los, (.7, 0, .7), False, 2.6)
# ---- movimento
anima_quadrupede(m, 20, bote='garra', nuca=.3, queda='barriga', marcha='trote', deitado={**par('braco', -46, 0, 14), **par('antebraco', -4), **par('mao', 50), **par('coxa', 46, 0, 16), **par('canela', -36), **par('pe', -10), 'cabeca': (4, 8, 4)}, mexe={'cauda1': (2, 7, 0), 'cauda2': (5, 9, 0)}, tempos=dict(espera=2.4, andar=.85, ataque=1.15))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 26 * K, y_(312), 5 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .35, 1))
MED = rv.medidas('vespardo', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(15 * K, 4), fim=round(z_(952), 4), k=.14, teto=round(LB + 5 * K, 4), pintada=0), iris=[[206, 160, 250], [154, 88, 212], [92, 44, 150]], longe=5.); MED['olho'] = plano(OV, 16)
CARAS = rv.caras(dict(abre=1.8, bravo=.8, pupila=.65, boca=.6, sorriso=0), feliz=dict(boca=1., bravo=0), animado=dict(boca=1., bravo=.2), bravo=dict(boca=.8, bravo=1.5), assustado=dict(abre=2., boca=.5, bravo=0), piscadinha=dict(boca=.7), triste=dict(boca=0, bravo=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=4))
