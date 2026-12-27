"""314 Ibisco, crianca (linha Ibiscrito): ibis enfaixado em tiras creme e vermelhas cruzadas no peito, bico longo e curvo, topete em labareda, asas de vareta dourada com pano escrito e nos em flor, saia de penas em ponta, tornozeleiras douradas e corda torcida com um envelope na ponta. O bico fica fechado em toda a ficha: nao abre.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=814)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from corpos import dois
from canino_vivo import perna, olho_solto, plano, mecha, sem_espelho
from voo import poli, molde
import rosto_vivo as rv
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
def anel_(o, a, b, r, cor, n=10, w=2.2, par=True): a, b = V(*p(*a)), V(*p(*b)); e = uni(b - a); m.tubo(o, [(*(a + e * h * K), q * K, q * K) for h, q in ((-w, r - 1.4), (-w * .5, r), (w * .5, r), (w, r - 1.4))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
def risco(u, v, L):
    """Traco de largura variavel: L = (u, v, meia largura)."""
    q = np.zeros(u.shape, bool)
    for (a, b, w), (c, d, z) in zip(L, L[1:]): s = np.clip(((u - a) * (c - a) + (v - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2 + 1e-9), 0, 1); q |= np.hypot(u - a - s * (c - a), v - b - s * (d - b)) < w + s * (z - w)
    return q
SV = lambda L, n=2: suave(np.array(L, float), n)
_VM, _CR, _AZ, _OU = ('d41c3e', '8e1030'), ('fdecca', 'd9b286'), ('2e3068', '1a1a40'), ('f4b43c', 'b87420')
verm, creme, azul, ouro = (dupla(*c) for c in (_VM, _CR, _AZ, _OU)); VM, VME, CR, CRE, AZ, AZE, OU, OUE, TINTA = map(c1, (*_VM, *_CR, *_AZ, *_OU, '12122a'))
R = Regua(.0030, 1050, 485); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Ibisco', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1046, 336), p(0, 1044, 300), p(0, 1052, 196), p(32, 1056, 214), p(82, 1096, 202), p(130, 1146, 236), p(26, 1052, 346), p(34, 1058, 392), p(43, 1060, 446)); m.osso('cauda1', 'quadril', p(42, 1046, 342)); m.osso('cauda2', 'cauda1', p(68, 1124, 426))
def pena(o, L, lado, cor, esp=2.2, arco=2.5, par=False, dens=2.):
    Q = SV(L); P = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); E = uni(np.cross(T, V(*lado))); N = np.cross(E, T); return chapa(m, o, [[P[k] + E[k] * max(Q[k, 3], .4) * K * h - N[k] * (1 - h * h) * arco * K for h in (-1, 0, 1)] for k in range(len(Q))], esp * K, cor, lado, par, dens)
def duas_(c, s): return lambda t: (t.cor(c), t.cor(s, (t.c > .55) & (t.r > .1)), t.img)[-1]
def flor(o, c, n, r, cor, par=False):
    c, n = V(*c), uni(V(*n)); u = uni(np.cross(V(0, 1, 0), n)); v = np.cross(n, u)
    for g in (45, 135, 225, 315): d = u * np.cos(np.radians(g)) + v * np.sin(np.radians(g)); aro(m, o, c + d * r * .55, r * .42, r * .42, r * .17, cor, 8, tuple(n), par, tuple(d))
PV, PC, PA = duas_(VM, VME), duas_(CR, CRE), duas_(AZ, AZE)
# ---- tronco enfaixado, sem espelho
def faixas(t):
    x, Y, X = t.x / K, R.Y(t.y), R.X(t.z); s = np.clip((1042 - X) / 10, -1, 1); u = x * s; t.cor(AZ); q = Y < 270 + .3 * u; t.cor(VM, q); t.cor(VME, q & (abs(Y - 246 - .9 * u) < 1.1)); t.cor(CR, Y < 228 - 1.05 * abs(x)); t.cor(CRE, abs(Y - 226 + 1.05 * abs(x)) < 1.4)
    for c, k, w in ((303, .58, 11.5), (270, -1.12, 19)): d = Y - c - k * u; t.cor(CR, abs(d) < w); t.cor(CRE, (d > w * .40) & (d < w)); t.cor(TINTA, abs(abs(d) - w) < .8)
    return t.img
sem_espelho(m, 'tronco', 'quadril', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((196, 1050, 17, 17), (206, 1048, 26, 22), (220, 1043, 36, 31), (240, 1041, 40, 36), (264, 1041, 41, 37.5), (290, 1043, 42, 37), (312, 1045, 42, 35), (330, 1046, 36, 30), (346, 1047, 22, 20), (352, 1047, 0, 0))], faixas, 2.2, n=18)
# ---- saia de penas
for g, yt, w, cor, d in ((0, 398, 19, PA, -1), (30, 386, 21, PV, 3), (62, 394, 19, PA, 0), (92, 366, 21, PV, 3), (122, 390, 19, PA, 0), (150, 368, 21, PV, 3), (180, 394, 19, PA, 0)):
    s, c = np.sin(np.radians(g)), np.cos(np.radians(g)); q = lambda r, Y, w: (r * s, 1045 - r * .86 * c, Y, w); pena('quadril', [q(33 + d, 312, 9), q(42 + d, 334, w), q(45 + d, (334 + yt) / 2, w * .86), q(44 + d, yt, .5)], (s, .2, c), cor, 2., 3., 0 < g < 180)
# ---- corda torcida, no e envelope
flor('quadril', p(40, 1034, 338), (.6, 0, .8), 17 * K, creme); CO = SV([(40, 1040, 344), (46, 1066, 358), (52, 1088, 388), (60, 1106, 416), (72, 1134, 430), (86, 1160, 412), (98, 1184, 393), (106, 1204, 386)], 3); CP = np.array([p(*q) for q in CO]); CT = uni(np.gradient(CP, axis=0))
def torcida(o, i, j, v0):
    def f(t): q = (t.u + t.v * v0) % 1; t.cor(VM); t.cor(AZ, q > .5); t.cor(TINTA, q % .5 < .07); return t.img
    m.tubo(o, [(*c, r * K, r * K) for c, r in zip(CP[i:j + 1], [7 + .8 * (k % 2) for k in range(j - i + 1)])], f, 9, (1, 0, 0), tampa=False, livre=True, dens=1.8, tang=list(CT[i:j + 1]))
torcida('cauda1', 0, 10, 3); torcida('cauda2', 9, len(CO) - 1, 3)
for i in (7, 12, 18): m.tubo('cauda1' if i < 9 else 'cauda2', [(*(CP[i] + CT[i] * h * K), r * K, r * K) for h, r in ((-6, 8), (-3, 10), (3, 10), (6, 8))], creme, 10, (0, 1, 0), livre=True, tang=[tuple(CT[i])] * 4)
E0, E1 = V(*p(108, 1206, 386)), V(*p(130, 1262, 340)); ex = uni(E1 - E0); LE = np.linalg.norm(E1 - E0); nr = uni(np.cross(ex, V(0, 1, 0))); up = np.cross(nr, ex); up = up if up[1] > 0 else -up
def env(t): t.cor(CR); t.cor(CRE, t.c > .5); t.cor(OU, t.r < .42); t.cor(OUE, (t.r < .42) & (t.c > .5)); t.cor(TINTA, abs(t.r - .42) < .014); t.cor(CR, (abs(t.c - .5) < .12) & (abs(t.r - .24) < .05)); return t.img
chapa(m, 'cauda2', [[E0 + ex * LE * f + up * w * s * K for s in (-1, -.5, 0, .5, 1)] for f, w in ((-.02, 9), (.30, 23), (.62, 17), (1, .5))], 9 * K, env, tuple(nr), False, 2.)
for s, cor in ((-1, PV), (1, PA)): A_ = E0 - ex * 2 * K; chapa(m, 'cauda2', [[A_ + (ex * (.65 * f) + up * -.5 * f) * 40 * K + up * h * (2 + 9 * f) * K * (f < 1) + nr * s * 3 * K for h in (-1, 0, 1)] for f in (0, .35, .7, 1)], 2 * K, cor, tuple(nr), False, 1.6)
# ---- pernas, tornozeleiras e pes de garra
def per(t): t.cor(AZ); t.cor(AZE, t.n[..., 0] * np.sign(t.x) < -.3); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((22, 1050, 336, 15, 19), (27, 1052, 354, 16, 18), (31, 1055, 372, 12.5, 14), (34, 1059, 390, 9.4, 10), (37, 1061, 408, 8.8, 9.4), (41, 1061, 430, 9, 9.6), (43, 1060, 450, 10, 11), (44, 1058, 462, 13, 14))], (392, 446), per, 1.8, 10)
m.tubo('canela', [(*p(a, X, Y), r * K, r * K) for a, X, Y, r in ((39, 1061, 418, 13), (39, 1061, 417, 19), (41, 1061, 432, 15), (41, 1061, 434, 12))], ouro, 12, par=True, dens=1.4)
for g in (-90, -30, 30, 90, 150, 210): elip(m, 'canela', p(42 + 9 * np.sin(np.radians(g)), 1060 - 9 * np.cos(np.radians(g)), 441), (8 * K, 7 * K, 8 * K), ouro, True, 7)
for g, L in ((-46, .94), (-8, 1.1), (40, 1.), (176, .72)):
    s, c = np.sin(np.radians(g)), np.cos(np.radians(g)); q = lambda d, Y: p(44 + s * d * L, 1058 - c * d * L, Y); w = (0, 1, 0)
    m.tubo('pe', [(*q(d, Y), r * K, r * .9 * K) for d, Y, r in ((0, 462, 11), (14, 463, 10.6), (26, 468, 9.6), (36, 474, 9), (41, 476, 6))], azul, 9, w, True)
    m.tubo('pe', [(*q(d, Y), r * K, r * K) for d, Y, r in ((36, 472.5, 8.4), (45, 473, 7.4), (54, 477, 4.8), (62, 484.5, 0))], ouro, 8, w, True, tampa=False)
# ---- pescoco e cabeca
def gola_(t): X, Y, x = R.X(t.z), R.Y(t.y), t.x / K; t.cor(CR); t.cor(CRE, (X > 1066) | (abs(Y - 184 - .12 * x) < 1.2) | (abs(Y - 170 + .15 * x) < 1.1)); return t.img
sem_espelho(m, 'cabeca', 'tronco', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1050, 208, 21, 19), (1049, 200, 22.5, 20), (1050, 188, 21.5, 20), (1052, 177, 18, 18), (1058, 170, 16, 15), (1062, 158, 15, 14), (1062, 140, 17, 16))], gola_, 2.2, n=14)
OV, KO = [], 100 * K; HX, HY, HR = 1057, 126, (35, 28, 33)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.5)); t.cor(AZ, (X > 1074) & (Y > 112)); t.cor(VM, (X > 1056) & (Y < 108 + .14 * (X - 1056))); t.cor(VM, poli(X, Y, [(1044, 140), (1060, 134), (1080, 122), (1090, 140), (1070, 150)]) & (X > 1040)); t.cor(AZ, (X < 1034) & (a < 11 - .5 * abs(Y - 130) + 3)); olho_solto(t, OV, KO, '4cd490', '12122a', 'f6fff4'); t.cor(TINTA, (X < 1062) & risco(a, Y, [(12, 119, .5), (20, 111, 2.2), (33, 106, .5)])); return t.img
molde(m, 'cabeca', [[p(HR[0] * np.sin(l) * np.sin(v), HX - HR[2] * np.cos(l), HY - HR[1] * np.sin(l) * np.cos(v)) for v in np.radians(np.linspace(0, 180, 17))] for l in np.radians([179.9, 160, 140, 120, 102, 86, 72, 58, 44, 32, 20, 9, .1])], cara, 4.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
Q = SV([(1040, 127, 13, 12.4), (1026, 127, 12.4, 11.6), (1010, 129, 11, 10), (996, 137, 8.6, 7.8), (984, 149, 6, 5.4), (976, 160, 3.4, 3), (972, 169, 0, 0)]); P = np.array([p(0, X, Y) for X, Y, _, _ in Q]); T = uni(np.gradient(P, axis=0))
def bic(t): t.cor(AZ); t.cor(AZE, t.n[..., 1] < -.35); t.cor(TINTA, (abs(t.n[..., 1] + .35) < .07) & (R.X(t.z) > 984)); t.cor(TINTA, (abs(abs(t.x) / K - 6) < 1.4) & (abs(R.X(t.z) - 1012) < 4) & (t.n[..., 1] > .3)); return t.img
m.tubo('cabeca', [(*c, max(a, 0) * K, max(b, 0) * K) for c, (_, _, a, b) in zip(P, Q)], bic, 12, (0, 1, 0), livre=True, tampa=False, tang=list(T), corte=[uni(np.cross(V(1, 0, 0), t)) * (1 if np.cross(V(1, 0, 0), t)[1] > 0 else -1) for t in T], dens=2.2)
mc = lambda q, f, h=.7: mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, n=8, voltas=2)
for q, f in (([(0, 1050, 108, 10), (0, 1062, 84, 18), (0, 1084, 60, 17), (0, 1128, 34, 0)], verm), ([(0, 1062, 104, 14), (0, 1096, 88, 17), (0, 1136, 80, 14), (0, 1185, 80, 0)], verm), ([(16, 1052, 104, 11), (28, 1070, 90, 14), (46, 1106, 72, 0)], verm), ([(22, 1052, 112, 12), (42, 1072, 100, 14), (74, 1106, 110, 0)], verm),
    ([(0, 1072, 118, 18), (0, 1110, 114, 19), (0, 1146, 126, 14), (0, 1182, 150, 0)], azul), ([(24, 1058, 124, 13), (44, 1080, 122, 14), (68, 1116, 146, 0)], azul), ([(26, 1052, 136, 12), (34, 1070, 146, 12), (42, 1096, 168, 0)], verm), ([(8, 1076, 130, 14), (14, 1096, 142, 13), (18, 1120, 162, 0)], azul)): mc(q, f)
# ---- asas: vareta dourada, aneis, pano com escrita, no em flor e tiras
VR = SV([(30, 1052, 216), (54, 1074, 204), (82, 1096, 201), (106, 1122, 210), (130, 1146, 235), (146, 1163, 266), (158, 1178, 298)]); VP = [p(*q) for q in VR]; rr = np.interp(np.arange(len(VR)), (0, 9, len(VR) - 1), (6, 6, .4)) * K
fio(m, 'braco', VP[:5], rr[:5], ouro, True, 9); fio(m, 'antebraco', VP[4:9], rr[4:9], ouro, True, 9); fio(m, 'mao', VP[8:], rr[8:], ouro, True, 9)
for i, o in ((3, 'braco'), (5, 'antebraco'), (8, 'antebraco')): anel_(o, tuple(VR[i]), tuple(VR[i] + (VR[i + 1] - VR[i]) * .3), 9, creme, 10, 6)
BX = [(40, 1056, 262), (50, 1062, 318), (62, 1078, 308), (82, 1094, 349), (97, 1112, 306), (110, 1132, 328), (126, 1150, 287), (142, 1165, 290), (158, 1178, 298)]; n = 17; tt = np.linspace(0, 1, n); I = lambda Q: np.stack([np.interp(tt, np.linspace(0, 1, len(Q)), np.array(Q, float)[:, i]) for i in range(3)], -1); TT, BB = I(VR), I(BX)
def pan(t):
    a, Y = abs(t.x) / K, R.Y(t.y); t.cor(VM); t.cor(VME, (t.c * 8 % 2 < .8) & (Y > 290)); yb = np.interp(a, (40, 60, 85, 110, 135, 158), (296, 300, 290, 282, 284, 296)); yc = np.interp(a, (40, 70, 95, 120, 140, 158), (212, 222, 236, 240, 262, 296)); q = (Y < yb) & (Y > yc); t.cor(CR, q); t.cor(CRE, q & (Y > yb - 5)); t.cor(TINTA, abs(Y - yb) < .8)
    t.cor(AZ, q & risco(a, Y, [(136, 256, .6), (122, 249, 3.2), (106, 252, 3.6), (103, 260, 4), (116, 266, 4.2), (120, 273, 3.6), (108, 279, 2.6), (90, 279, .5)])); return t.img
chapa(m, 'antebraco', [[p(*(TT[i] * (1 - r) + BB[i] * r + np.array([3, -7, 0]) * np.sin(np.pi * r))) for i in range(n)] for r in (0, .25, .5, .75, 1)], 2.4 * K, pan, (.3, 0, 1), True, 2.2)
flor('braco', p(56, 1040, 251), (.35, 0, 1), 19 * K, creme, True); elip(m, 'braco', p(56, 1044, 251), (10 * K, 10 * K, 5 * K), creme, True, 9)
def tir(t): t.cor(CR); t.cor(CRE, t.c > .62); return t.img
for L in ([(66, 1072, 206, 6), (60, 1052, 236, 7)], [(54, 1044, 262, 8), (58, 1042, 290, 11), (62, 1046, 318, 13)], [(50, 1046, 262, 6), (46, 1044, 284, 8), (42, 1046, 304, 9)]): lamina(m, 'braco', [(*p(*x[:3]), x[3] * K) for x in L], 3 * K, tir, (.35, 0, 1), 2 * K, True, 1.6)
# ---- movimento: abre as asas, ouve o vento e da a bicada
cs, fs = repouso(m); cai_ = lambda f: float(np.clip((f - .2) / .35, 0, 1)); mix = lambda a, b, w: tuple(uni(V(*a) * (1 - w) + V(*b) * w)); AL, FL = (.74, .62, -.20), (.80, .20, -.40); asas = lambda w: dois(m, mix(cs, AL, w), mix(fs, FL, w)); baixo_ = lambda w: dois(m, mix(cs, (.80, -.50, -.20), w), mix(fs, (.66, -.70, -.20), w))
def bicada(Z, pn):
    arma = {**pes((.1, 0, .10, 0), (.1, 0, -.30, 8)), **asas(.85), 'baixa': .18, 'leva': -.05, 'tronco': (-16, 0, 0), 'cabeca': (-18, 0, 0)}; bate = {**pes((.1, 0, .45, 0), (.1, 0, -.45, 26)), **baixo_(.6), 'baixa': .26, 'leva': .14, 'tronco': (34, 0, 0), 'cabeca': (14, 0, 0)}
    return cena((0, Z), (.24, arma), (.36, {**arma, 'tronco': (-20, 0, 0), **asas(1)}), (.45, bate, 'bate'), (.53, {**bate, 'cabeca': (-4, 0, 0), 'tronco': (26, 0, 0)}), (.60, bate, 'bate'), (.72, bate), (1, Z))
anima_bipede(m, (cs, fs), 'garra', 'joelho', passo=22, cenas=dict(ataque=bicada), troca=dict(espera=lambda f: {**asas(.07 + .07 * S(f)), 'cabeca': (-3, 0, 7 * S(f))}, andar=lambda f: asas(.10 + .10 * S(f, 2)), dano=lambda f: asas(.55 * np.sin(np.pi * min(1, max(0, f)))), vitoria=lambda f: asas(.55 + .40 * S(f, 2)), queda=lambda f: {**baixo_(cai_(f)), 'cauda1': (24 * cai_(f), 0, 0)}), tempos=dict(ataque=1.2, espera=2.8), mexe={'cauda1': (3, 5, 3), 'cauda2': (4, 6, 4)})
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 21 * K, y_(125), 5 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.85, .4, 1))
MED = rv.medidas('ibisco', OV[0], OV[1], KO, iris=[[176, 250, 210], [72, 212, 148], [22, 126, 92]], longe=4.8); MED['olho'] = plano(OV, 18)
CARAS = rv.caras(dict(abre=1.45, bravo=.7, pupila=.6, boca=0, sorriso=0), feliz=dict(bravo=0), animado=dict(abre=1.6, bravo=.2), bravo=dict(bravo=1.4), assustado=dict(abre=1.8, bravo=0, pupila=.4), triste=dict(bravo=0), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # bico fechado
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
