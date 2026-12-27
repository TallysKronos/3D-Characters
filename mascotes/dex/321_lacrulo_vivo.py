"""321 Lacrulo, crianca: besouro de casco redondo cor de vinho, elmo verde-petroleo de visor dourado em V, dois pinos dourados no lugar das antenas, casco amarrado por varetas de bambu, faixas creme em X e nos turquesa, quatro patas enfaixadas de casco bicolor, duas pincas de punho dourado que seguram uma tira enrolada e cauda de corda com argola e duas fitas. Sem boca na ficha.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=774)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from vivo import *
from canino_vivo import corpo, perna
from voo import poli, molde
from lobo_vivo import volta
import rosto_vivo as rv
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
def anel_(o, a, b, r, cor, n=10, w=2.2, par=True): a, b = V(*a), V(*b); e = uni(b - a); m.tubo(o, [(*(a + e * h * K), q * K, q * K) for h, q in ((-w, r - 1.4), (-w * .5, r), (w * .5, r), (w, r - 1.4))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
SV = lambda L, n=2: suave(np.array(L, float), n)
_VI, _VD, _TQ, _CR, _OU = ('8b215e', '501339'), ('119897', '095f61'), ('1ec8c4', '0f8a8c'), ('fcecd1', 'dab59a'), ('f8c54f', 'c28832')
vin, verd, turq, creme, ouro = (dupla(*c) for c in (_VI, _VD, _TQ, _CR, _OU)); VI, VIE, VD, VDE, TQ, TQE, CR, CRE, OU, OUE, TINTA = map(c1, (*_VI, *_VD, *_TQ, *_CR, *_OU, '1c0c18'))
R = Regua(.0040, 1065, 426); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Lacrulo', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1115, 330), p(0, 1070, 330), p(0, 1012, 312), p(68, 1006, 348), p(74, 1002, 376), p(78, 996, 402), p(88, 1122, 346), p(98, 1130, 374), p(104, 1138, 402))
m.osso('arco', 'tronco', p(0, 985, 345)); m.osso('laco', 'arco', p(0, 954, 360)); m.osso('cauda1', 'quadril', p(0, 1140, 326)); m.osso('cauda2', 'cauda1', p(0, 1205, 334))
# ---- barriga
def bar(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); q = ((X * .8 + Y * 1.2 + a * .25) / 34) % 1; t.cor(VDE, q < .20); t.cor(CRE, (q > .82) | (t.n[..., 1] < -.75) & (q > .2)); return t.img
corpo(m, R, [(1164, 300, 1164, 300, 0), (1158, 284, 1158, 326, 34 * K), (1138, 274, 1136, 350, 66 * K), (1100, 270, 1100, 364, 84 * K), (1056, 270, 1052, 367, 88 * K), (1018, 276, 1014, 360, 78 * K), (992, 290, 990, 346, 54 * K), (978, 315, 978, 315, 0)], (2.2, 3.6), (90, 91), bar, 1.4)
# ---- casco: fatias do perfil, abobada em cima e quase plano embaixo
CS = SV([(984, 246, 296, 50), (999, 215, 308, 82), (1020, 186, 313, 102), (1045, 160, 314, 114), (1072, 144, 312, 121), (1100, 139, 310, 122), (1130, 148, 306, 117), (1155, 172, 302, 101), (1174, 202, 294, 76), (1185, 238, 282, 42), (1188, 262, 262, .5)], 2)
def casca(X, h, folga=0.):      # h em graus: 0 = crista, 90 = beira
    q = [np.interp(X, CS[:, 0], CS[:, i]) for i in (1, 2, 3)]; g = np.radians(h); yb = q[1] - 24 * min(1, q[2] / 60); s, c = np.sin(g), np.cos(g); w = q[2] + folga; e = .90
    return p(w * abs(s) ** e * np.sign(s), X, yb - (yb - q[0] + folga) * abs(c) ** e) if c >= 0 else p(w * abs(s) ** .5 * np.sign(s), X, yb + (q[1] - yb) * min(1, abs(c) * 1.35))
def nrm(X, h): n = np.cross(V(*casca(X + 4, h)) - V(*casca(X - 4, h)), V(*casca(X, h + 3)) - V(*casca(X, h - 3))); return uni(n if n @ (V(*casca(X, h)) - V(*p(0, 1090, 270))) > 0 else -n)
def casco__(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VI); t.cor(VIE, (Y > 262 + .10 * (1100 - X)) | (t.n[..., 1] < -.2)); s = a > 40
    t.cor(TQ, s & poli(X, Y, [(1072, 190), (1096, 204), (1120, 232), (1138, 272), (1112, 250), (1085, 244), (1083, 216)])); t.cor(TQE, s & poli(X, Y, [(1085, 244), (1112, 250), (1138, 272), (1106, 262)])); t.cor(TQ, s & poli(X, Y, [(1046, 262), (1064, 288), (1074, 306), (1056, 296)])); return t.img
molde(m, 'tronco', [[casca(q[0], h) for h in (0, 12, 24, 36, 48, 60, 70, 80, 90, 104, 122, 145, 180)] for q in CS], casco__, 1.7); m.pecas[-1]['solido'] = True
# ---- varetas do casco: espinha, aro da beira, arco de lado a lado
VR = 5.4; fio(m, 'tronco', [casca(X, 0, 2.5) for X in np.linspace(988, 1187, 20)], 6.6 * K, ouro, False, 8)
bei = SV([(988, 96), (1008, 92), (1040, 90), (1080, 90), (1120, 90), (1152, 90)]); fio(m, 'tronco', [casca(X, h, 2) for X, h in bei], VR * K, ouro, True, 7); fio(m, 'tronco', [casca(X, 90, 2) for X in (1152, 1166, 1178, 1186)], VR * K, ouro, True, 7)
ARC = lambda h: 1148 - 26 * np.cos(np.radians(h)); fio(m, 'tronco', [casca(ARC(h), h, 2.5) for h in range(8, 95, 8)], VR * K, ouro, True, 7)
elip(m, 'tronco', casca(1149, 90, 5), (11 * K, 10 * K, 11 * K), ouro, True, 6)
def noz(o, c, eixo, r, n=2, cor=turq, par=True, passo=.8):
    c, e = V(*c), uni(V(*eixo)); f = V(0, 0, 1) if abs(e[2]) < .8 else V(0, 1, 0)
    for i in range(n): b = c + e * r * passo * (i - (n - 1) / 2); m.tubo(o, [(*(b + e * r * s), r * w, r * w) for s, w in ((-.46, .66), (-.2, 1), (.2, 1), (.46, .66))], cor, 9, tuple(f), par, livre=not par, tang=[tuple(e)] * 4, dens=.8)
noz('tronco', casca(ARC(62), 62, 3), V(*casca(ARC(70), 70)) - V(*casca(ARC(54), 54)), 10.5 * K)
# ---- faixas creme em X, da frente e de tras
def tira(L, w, folga, n=3):
    Q = SV(L, n); P = np.array([casca(X, h) for X, h in Q]); N = np.array([nrm(X, max(h, 1)) for X, h in Q]); T = uni(np.gradient(P, axis=0)); E = uni(np.cross(T, N)); ws = np.interp(np.linspace(0, 1, len(Q)), [0, .15, .5, 1], [.45, .85, 1, 1]); G = []
    for i in range(len(Q)):      # cada beira volta a pele do casco
        l = []
        for s in (-1, -.5, 0, .5, 1):
            c = P[i] + E[i] * s * w * ws[i] * K; o_ = V(*p(0, 1090, 262)); d = uni(c - o_); j = np.argmax(DIR @ d); r = max(np.linalg.norm(PTS[j] - o_), np.linalg.norm(c - o_) * .97); l.append(o_ + d * r + N[i] * folga * K)
        G.append(l)
    def f(t): t.cor(CR); t.cor(CRE, (t.c > .80) | (abs(t.c - .38 - .1 * np.sin(t.r * 7)) < .02) | (t.r > .93)); return t.img
    chapa(m, 'tronco', G, 3.4 * K, f, (1, 1, 0), True, 1.5)
PTS = np.array([casca(X, h) for X in np.linspace(990, 1187, 60) for h in np.linspace(0, 95, 50)]); DIR = uni(PTS - V(*p(0, 1090, 262)))
tira([(1018, 2), (1034, 22), (1058, 34), (1090, 42), (1122, 40), (1150, 30), (1172, 12)], 14, 5.5)
tira([(1010, 3), (1013, 30), (1022, 52), (1036, 68), (1052, 81), (1066, 97)], 15, 4)
tira([(1179, 4), (1172, 28), (1160, 50), (1146, 68), (1128, 84), (1120, 97)], 13, 4)
# nos de corda na frente e atras
def laco_(c, w, k, o='tronco'):
    c, w = V(*c), uni(V(*w)); u = V(1, 0, 0); v = uni(np.cross(w, u)); u = uni(np.cross(v, w)); elip(m, o, tuple(c), (11 * k * K,) * 3, dupla('0f8a8c', '0a6468'), False, 9)
    for e, g1 in ((-1, .5), (1, -.5)): fio(m, o, [c + (u * (e * 9 + 11 * np.cos(g) * np.cos(g1) - 8 * np.sin(g) * np.sin(g1)) + v * (11 * np.cos(g) * np.sin(g1) + 8 * np.sin(g) * np.cos(g1)) + w * (7 + 2.4 * np.sin(2 * g + e))) * k * K for g in np.linspace(0, 2 * np.pi, 13)], 4.6 * k * K, turq, False, 6, True)
laco_(casca(1014, 0, 5), nrm(1014, 1) * V(0, 1, 1), 1.05); laco_(casca(1180, 0, 4), nrm(1178, 1) * V(0, 1, 1), .85)
# ---- cabeca: elmo com visor em V
def fatias(L, n=17, e=.9): return [[p(q[4] * np.sin(g) ** e if 0 < g < 3.14 else 0, (q[0] + q[2]) / 2 + (q[0] - q[2]) / 2 * np.cos(g), (q[1] + q[3]) / 2 + (q[1] - q[3]) / 2 * np.cos(g)) for g in np.linspace(0, np.pi, n)] for q in SV(L).clip(0)]
V1 = lambda a: np.interp(a, [0, 20, 48, 58, 80], [344, 327, 306, 324, 330])      # beira de baixo do visor
V2 = lambda a: np.interp(a, [0, 19, 22, 36, 48, 62, 80], [326, 306, 299, 300, 287, 308, 312])
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (Y > 351 - .10 * a) | (t.n[..., 1] < -.6)); q = Y < V1(a); t.cor(OU, q); t.cor(OUE, q & (Y > V1(a) - 2.2)); q = Y < V2(a); t.cor(VD, q); t.cor(VDE, q & ((abs(a) < .9) | (abs(Y - 270) < 1.0) | (a > 50) & (Y > 292))); b = X > 1010; t.cor(OU, b & (Y < 325)); t.cor(CR, b & (Y >= 325)); return t.img
molde(m, 'cabeca', fatias([(1026, 270, 1024, 318, 44), (1019, 250, 1018, 336, 73), (1006, 243, 1006, 344, 78), (988, 242, 990, 351, 77), (971, 250, 973, 356, 69), (955, 266, 958, 357, 55), (943, 286, 947, 352, 37), (936, 308, 939, 343, 18), (933, 326, 933, 328, 0)]), cara, 4.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
fio(m, 'cabeca', [p(80.5 * np.sin(g), 1012, 296 - 56 * np.cos(g)) for g in np.radians(np.linspace(-112, 112, 25))], 4.6 * K, ouro, False, 7)
def pino(t): t.cor(OU); t.cor(OUE, (t.v > .56) & (t.v < .66) | (t.n[..., 0] * np.sign(t.x) > .75)); return t.img
A0, A1 = V(*p(26, 962, 280)), V(*p(39, 943, 242)); ex = uni(A1 - A0); LG = np.linalg.norm(A1 - A0); m.tubo('cabeca', [(*(A0 + ex * LG * f), r * K, r * K) for f, r in ((0, 7), (.35, 8), (.66, 9.4), (.68, 12), (1, 13), (1.05, 11.6))], pino, 11, (0, 0, 1), True, 1.4, tang=[tuple(ex)] * 6)
noz('cabeca', A0 + ex * 2 * K, ex, 12 * K, 2, passo=.55)
# ---- pincas: braco enfaixado, punho dourado e a tira enrolada
def enf(t, n=3.2, f0=.0): q = (t.v * n + f0) % 1; t.cor(CR); t.cor(CRE, (q > .5) & (q < .62)); t.cor(VD, q > .62); t.cor(VDE, (q > .62) & (t.n[..., 1] < -.3)); return t.img
Q = SV([(56, 1002, 344), (62, 984, 352), (56, 964, 360), (40, 951, 366), (25, 945, 369)], 2); m.tubo('arco', [(*p(*q), r * K, r * K) for q, r in zip(Q, np.interp(np.linspace(0, 1, len(Q)), [0, .4, 1], [14, 14, 10.5]))], enf, 11, (0, 1, 0), True, 1.6)
a, b = p(30, 947, 368), p(16, 942, 370); anel_('arco', a, b, 14.5, ouro, 12, 7); anel_('arco', p(17, 943, 370), b, 11, dupla('c28832', '8a5a1c'), 10, 3)
UL = SV([(0, 356), (0, 366), (5, 380), (7, 396), (0, 410), (-14, 418), (-29, 415), (-37, 403), (-33, 391), (-21, 388), (-13, 396), (-16, 405), (-23, 404)], 2); dp = V(.72, 0, -.69); la = V(.69, 0, .72); G = []
for i, (u, Y) in enumerate(UL): c = V(*p(0, 943, Y)) + dp * u * K; w = np.interp(i / (len(UL) - 1), [0, .25, .7, 1], [15, 12.5, 11, 9.5]); G.append([tuple(c + la * w * s * K) for s in (-1, -.33, .33, 1)])
def rol(t): t.cor(CR); t.cor(CRE, (t.r > .62) | (t.c > .995)); return t.img
chapa(m, 'laco', G, 3.4 * K, rol, tuple(dp), False, 1.8); elip(m, 'laco', p(0, 943, 361), (17 * K, 11 * K, 12 * K), creme, False, 10)
# ---- patas enfaixadas e cascos bicolores
def pat(t): return enf(t, 3.4, .05)
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((58, 1012, 332, 17, 18), (66, 1007, 346, 21, 21), (72, 1003, 362, 20, 20), (75, 1001, 378, 18.5, 18.5), (77, 998, 394, 19, 19), (78, 996, 405, 18, 18))], (366, 397), pat, 1.6, 12)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((74, 1112, 328, 17, 18), (86, 1118, 344, 20, 21), (95, 1126, 362, 19, 19), (100, 1132, 378, 17.5, 17.5), (103, 1136, 394, 18, 18), (104, 1138, 405, 17, 17))], (366, 397), pat, 1.6, 12)
def cas(t):
    X, Y, x = R.X(t.z), R.Y(t.y), abs(t.x); t.cor(VD); t.cor(VDE, (t.n[..., 2] < -.4) | (Y > 424.5)); xm = (x.min() + x.max()) / 2; q = (x > xm + .001) & (t.n[..., 2] > -.55); t.cor(OU, q); t.cor(OUE, q & (t.n[..., 0] * np.sign(t.x) > .82)); return t.img
for o, a_, X in (('mao', 79, 993), ('pe', 106, 1141)):
    m.tubo(o, [(*p(a_, X + 3, Y), r * K, z * K) for Y, r, z in ((394, 15, 15), (398, 19, 19), (408, 24, 24), (420, 27.5, 28), (426, 28, 28.5))], cas, 14, (0, 0, 1), True, 1.8)
    c = V(*p(a_ - 2, X - 16, 393)); noz(o, tuple(c), (1, 0, 0), 8 * K, 3, passo=.95)
# ---- cauda de corda, argola e fitas
def tranca(o, Q, r, cores, n):
    P = np.array([p(*q) for q in Q]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Tg = uni(np.gradient(P, axis=0)); h_ = s[-1] / n / K * .95; fio(m, o, [tuple(q) for q in P[::2]], r * .7 * K, cores[0], False, 6)
    for i in range(n):
        f = s[-1] * (i + .5) / n; c = np.array([np.interp(f, s, P[:, k]) for k in range(3)]); tg = uni(np.array([np.interp(f, s, Tg[:, k]) for k in range(3)])); e = 1 if i % 2 else -1; up = uni(np.cross(tg, V(1, 0, 0))); d = uni(tg + V(e * .55, 0, 0) + up * .25 * e); m.tubo(o, [(*(c + V(e * r * .33 * K, 0, 0) + d * h * h_ * K), q * r * K, q * r * K) for h, q in ((-1, 0), (-.55, .78), (0, 1), (.55, .78), (1, 0))], cores[i % 2], 7, (0, 1, 0), livre=True, tampa=False, tang=[tuple(d)] * 5)
fio(m, 'quadril', [p(0, 1126, 306), p(0, 1132, 318), p(0, 1139, 330)], 9 * K, creme, False, 9); noz('quadril', p(0, 1140, 332), (0, -.7, -.7), 11.5 * K, 2, par=False)
tranca('cauda1', SV([(0, 1144, 338), (0, 1156, 352), (0, 1174, 358), (0, 1191, 349), (0, 1206, 334)], 4), 8.6, (vin, turq), 7); noz('cauda2', p(0, 1207, 332), (0, .75, -.6), 9.5 * K, 1, par=False)
DN = uni(V(.72, 0, -.69)); DT = V(DN[2], 0, -DN[0]); DC = V(*p(0, 1222, 304)); pt = lambda g, r, h=0: DC + (DT * np.cos(g) + V(0, 1, 0) * np.sin(g)) * r * K + DN * h * K
def dis(t): d = np.stack([t.x, t.y, t.z], -1) - DC; u, v = d @ DT / K, d[..., 1] / K; r = np.hypot(u, v); t.cor(VI); t.cor(OU, (abs(u) > 3) & (r < 13)); t.cor(OUE, (abs(u) > 3) & (r < 13) & (u > 8)); return t.img
VG = np.linspace(0, 2 * np.pi, 25); chapa(m, 'cauda2', [[pt(g, r, 3) for g in VG] for r in (1, 9, 18)], 6 * K, dis, tuple(DN), False, 2.5); fio(m, 'cauda2', [pt(g, 20.5) for g in VG], 5.6 * K, ouro, False, 8, True)
def fit(t): t.cor(CR); t.cor(CRE, (t.c > .55) | (t.c > .995)); return t.img
for s, dx in ((-1, -11), (1, 13)): P = [(V(*p(0, 1222, Y)) + DT * u * K * 1.0, w) for Y, u, w in ((324, 2 * s, 3), (346, dx * .55, 9), (368, dx, 12), (388, dx * 1.25, .5))]; chapa(m, 'cauda2', [[tuple(c + DT * w * k * K + DN * (1.5 * s) * K) for k in (-1, 0, 1)] for c, w in P], 2.4 * K, fit, tuple(DN), False, 2.)
# ---- movimento: recolhe e da uma cabecada com os pinos
anima_quadrupede(m, 17, bote='mordida', nuca=.55, queda='lado', rabo=8, mexe={'arco': (1.5, 0, 0), 'laco': (4, 0, 4), 'cauda1': (3, 5, 0), 'cauda2': (4, 8, 0)}, tempos=dict(espera=2.6))
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 24, 16 * K, 9.4 * K; OC, NO = rv.pousa(m, cara, 32 * K, R.p(0, 0, 330)[1], .016); print('olho', OC, NO); NO = uni(NO * V(.75, .3, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'f088c4', 'e2c4a4', '1c0c18', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('lacrulo', OC, NO, KO, iris=[[255, 176, 222], [240, 120, 188], [176, 48, 124]], longe=5.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14, .006)
CARAS = rv.caras(dict(abre=1.8, bravo=.45, pupila=.7, boca=0, sorriso=0), bravo=dict(bravo=1.2), dormindo=dict(arco=.3))
for c_ in CARAS.values(): c_['boca'] = 0      # sem boca
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
