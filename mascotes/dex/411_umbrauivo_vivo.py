"""411 Umbrauivo, jovem (linha Lobumbrario, entre o Lunarrufo e o adulto): lobo esguio de pernas longas, marrom com marinho nas patas, na juba em pontas e na mascara dos olhos, orelhas altas (a esquerda dele dobrada), luas no ombro e na coxa, duas velas brancas em meia-lua presas nos ombros por vareta creme de encaixe redondo e rabo de fita marinho. A arte mostra a boca aberta: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=780; a cabeca segue as alturas do perfil)."""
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
_RX, _MR, _CR, _VL, _CZ = ('333456', '201f36'), ('97726d', '6f5450'), ('fadfcc', 'd0ae9c'), ('efe5ed', 'cbbfca'), ('b19ea7', '8d7c88')
roxo, marr, creme = (dupla(*c) for c in (_RX, _MR, _CR)); RX, RXE, MR, MRE, CR, CRE, VL, VLE, CZ, CZE, TINTA, BOCA, GOELA, LING = map(c1, (*_RX, *_MR, *_CR, *_VL, *_CZ, '14121c', '8c2c3c', '3c1020', 'ee6e6a'))
R = Regua(.0041, 1060, 452); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Umbrauivo', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1126, 280), p(0, 1050, 276), p(0, 988, 246), p(26, 1012, 288), p(29, 1007, 348), p(33, 994, 418), p(30, 1126, 288), p(38, 1152, 348), p(36, 1178, 418))
m.osso('asa', 'tronco', p(34, 1013, 262), True); m.osso('cauda1', 'quadril', p(0, 1138, 276)); m.osso('cauda2', 'cauda1', p(8, 1232, 290))
lua_ = lambda X, Y, c, r, s=1: (np.hypot(X - c[0], Y - c[1]) < r) & (np.hypot(X - c[0] - r * .42 * s, Y - c[1] + r * .06) > r * .66)
zig = lambda v, h: h * abs((v % 1) * 2 - 1)
# ---- corpo esguio, dorso e ventre marinho
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MR); t.cor(MRE, t.n[..., 1] < -.45); t.cor(RX, (Y < np.interp(X, (980, 1050, 1100, 1140), (268, 266, 260, 262)) + zig(X / 20, 11)) & (X < 1128)); q = (Y > np.interp(X, (980, 1030, 1070, 1110), (300, 306, 293, 306)) + zig(X / 18, 9)) & (X < 1100); t.cor(RX, q); t.cor(RXE, q & (t.n[..., 1] < -.6)); t.cor(RX, lua_(X, Y, (1114, 290), 17) & (a > 20)); return t.img
corpo(m, R, [(1154, 290, 1154, 290, 0), (1147, 268, 1147, 312, 22 * K), (1128, 256, 1128, 320, 33 * K), (1100, 252, 1098, 308, 33 * K), (1070, 253, 1068, 306, 32 * K), (1040, 253, 1036, 322, 35 * K), (1012, 250, 1008, 334, 37 * K), (988, 252, 984, 330, 33 * K), (968, 262, 966, 312, 23 * K), (955, 285, 955, 285, 0)], (2., 3.6), (90, 91), pele, 1.8)
# ---- pernas longas e patas de tres dedos
def braco(t): X, Y = R.X(t.z), R.Y(t.y); f = t.n[..., 0] * np.sign(t.x); t.cor(MR); t.cor(MRE, f < -.5); q = Y > 362 - zig(t.u * 4, 24); t.cor(RX, q); t.cor(RXE, q & (f < -.5)); t.cor(RX, (f > .1) & lua_(X, Y, (1010, 296), 12, .9)); return t.img
def coxa(t): X, Y = R.X(t.z), R.Y(t.y); f = t.n[..., 0] * np.sign(t.x); t.cor(MR); t.cor(MRE, f < -.5); q = Y > 366 - zig(t.u * 4, 22); t.cor(RX, q); t.cor(RXE, q & (f < -.5)); t.cor(RX, lua_(X, Y, (1114, 290), 17) & (f > -.1)); return t.img
def membro(os_, L, J, f): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, f, 1.7, 12)
membro(('braco', 'antebraco', 'mao'), [(20, 1014, 272, 15, 30), (26, 1013, 298, 19, 30), (28, 1011, 324, 16, 24), (29, 1007, 348, 12.4, 17), (30, 1003, 372, 11, 14), (32, 999, 396, 10.6, 13), (34, 995, 418, 12, 13), (35, 991, 436, 15, 15)], (344, 414), braco)
membro(('coxa', 'canela', 'pe'), [(20, 1120, 268, 16, 32), (32, 1123, 294, 22, 38), (38, 1131, 320, 20, 32), (38, 1147, 344, 15, 21), (37, 1161, 366, 11, 13.6), (36, 1171, 392, 10, 11.6), (36, 1179, 416, 11, 12), (36, 1184, 436, 14, 15)], (342, 414), coxa)
def pata3(o, a, X0, X1, w, h, k):
    c = (X0 + X1) / 2; m.tubo(o, [(*p(a, c, Y), w * q * K, (X0 - X1) / 2 * q * K) for Y, q in ((452 - h * 1.02, .62), (452 - h * .86, .84), (452 - h * .5, 1), (452 - h * .14, .98), (452, .86))], roxo, 14, (0, 0, 1), True, 1.4)
    for d, s, f in ((-.64, .86, 6), (0, 1, 0), (.64, .86, 6)): elip(m, o, p(a + d * w, X1 + (9 + f) * k, 452 - h * .40 * s - .6), (w * .37 * K, h * .42 * s * K, 14 * k * K), creme, True, 10)
pata3('mao', 36, 1010, 962, 22, 28, .9); pata3('pe', 36, 1206, 1162, 21, 27, .85)
mc = lambda o, q, f=roxo, h=.5, v=1, par=None: mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, par, 6, voltas=v)
for q in ([(0, 1022, 256, 15), (0, 1060, 244, 12), (0, 1098, 238, 0)], [(0, 1050, 258, 13), (0, 1086, 252, 9), (0, 1122, 254, 0)]): mc('tronco', q, roxo, .8, 2, False)
for q in ([(24, 1020, 262, 13), (32, 1052, 256, 10), (34, 1078, 246, 0)], [(32, 1024, 272, 12), (41, 1046, 274, 9), (42, 1064, 268, 0)], [(30, 1040, 280, 10), (38, 1060, 284, 7), (38, 1078, 282, 0)]): mc('tronco', q, roxo, .5, 2)
# ---- velas em meia-lua, vareta creme e encaixe redondo
O_ = SV([(22, 1015, 121), (48, 1042, 106), (72, 1074, 100), (92, 1112, 109), (105, 1148, 133), (108, 1170, 160), (100, 1181, 187)], 2); I_ = SV([(22, 1015, 121), (50, 1050, 119), (66, 1077, 135), (70, 1086, 160), (60, 1072, 200), (46, 1042, 234), (36, 1018, 256)], 2); VT = SV([(100, 1181, 187), (90, 1152, 174), (76, 1112, 187), (56, 1060, 224), (36, 1018, 256)], 2); NC, NR = len(O_), len(VT); cu = np.linspace(0, 1, NC); OL = (.88, .1, .45)
def ve(i, j): c, r = cu[j], i / (NR - 1); q = O_[j] * (1 - r) + I_[j] * r; return q + (VT[i] - (O_[-1] * (1 - r) + I_[-1] * r)) * c ** 2.4 + np.array((9, 0, -5)) * np.sin(np.pi * r) * np.sin(np.pi * c)
def vel(t): t.cor(VL); t.cor(CZ, t.r > 1 - .36 * np.sin(np.pi * np.clip(t.c, 0, 1)) ** .8); return t.img
chapa(m, 'asa', [[p(*ve(i, j)) for j in range(NC)] for i in range(NR)], 2.8 * K, vel, OL, True, 1.6)
VR = SV([(35, 1015, 260), (50, 1040, 239), (70, 1084, 205), (86, 1124, 182), (96, 1156, 175), (102, 1184, 190)], 3); fio(m, 'asa', [p(*q) for q in VR], [r * K for r in np.interp(np.linspace(0, 1, len(VR)), [0, .5, 1], [8, 6.4, 1.4])], creme, True, 9)
elip(m, 'asa', p(35, 1013, 262), (13 * K, 13 * K, 14 * K), creme, True, 14)
# ---- rabo de fita que ondula, com ponta em bandeirola
def fit(t): t.cor(RX); t.cor(RXE, t.c > .74); return t.img
def fita_(o, Q, n, corte=0.):
    E = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(E, axis=0)); n = uni(V(*n)); G = []
    for i, (e, t_, w) in enumerate(zip(E, T, Q[:, 3])): l = uni(np.cross(t_, n)); G.append([tuple(e + l * w * K * c + t_ * (corte * K * abs(c) if i == len(E) - 1 else 0)) for c in (-1, -.5, 0, .5, 1)])
    chapa(m, o, G, 2.8 * K, fit, tuple(n), False, 1.5)
N1, N2 = (.75, .45, .3), (.85, .1, .5); fita_('cauda1', SV([(0, 1130, 284, 6), (3, 1166, 299, 7), (6, 1200, 299, 7.4), (8, 1232, 289, 9)], 2), N1); fita_('cauda2', SV([(8, 1232, 289, 9), (12, 1264, 284, 11), (17, 1290, 300, 14), (20, 1298, 330, 17), (18, 1288, 362, 19), (12, 1270, 388, 20)], 2), N2, 26)
fita_('cauda1', SV([(0, 1112, 262, 10), (-4, 1152, 278, 10), (-7, 1196, 306, 8), (-5, 1238, 326, 6), (0, 1272, 332, 1)], 2), (.75, .55, -.2))
for q in ([(0, 1124, 262, 13), (0, 1152, 274, 10), (0, 1180, 296, 0)], ): mc('cauda1', q, roxo, .7, 2, False)
# ---- juba em pontas do pescoco e peito claro
def juba(t): t.cor(RX); t.cor(RXE, t.n[..., 1] < -.5); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((196, 992, 0, 0), (200, 992, 20, 18), (222, 996, 34, 28), (248, 992, 37, 32), (274, 982, 33, 28), (298, 974, 22, 18), (318, 970, 0, 0))], juba, 14, livre=True, dens=1.2, tampa=False)
mj = lambda q, f=roxo, par=None: mc('cabeca', q, f, .5, 2, par)
for q in ([(0, 966, 286, 15), (0, 960, 306, 12), (0, 968, 334, 0)], ): mj(q, roxo, False)
for q in ([(20, 966, 270, 14), (27, 956, 288, 11), (30, 958, 312, 0)], [(26, 978, 284, 14), (32, 974, 304, 11), (30, 982, 330, 0)], [(26, 972, 254, 13), (42, 966, 266, 10), (54, 966, 284, 0)], [(20, 1000, 208, 13), (30, 1018, 198, 10), (36, 1036, 188, 0)], [(26, 1002, 226, 14), (38, 1024, 220, 10), (44, 1044, 212, 0)], [(28, 1000, 246, 14), (40, 1020, 246, 10), (46, 1040, 250, 0)]): mj(q)
branco = dupla(*_VL)
for q in ([(0, 951, 256, 17), (0, 941, 275, 15), (0, 946, 306, 0)], ): mj(q, branco, False)
for q in ([(11, 953, 256, 14), (17, 946, 271, 11), (19, 948, 291, 0)], ): mj(q, branco)
# ---- cabeca com mandibula: focinho fino
LB = y_(238.5); Kr = rv.Cranio([rv.massa((0, y_(214), z_(958)), (36 * K, 28 * K, 28 * K, 30 * K, 36 * K)), rv.massa((0, y_(231), z_(927)), (14.5 * K, 9.6 * K, 14 * K, 20 * K, 30 * K), 2.3)], y_(231), LB, z_(940), ceu=2.6 * K, solda=7); OV, KO = [], 74 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MR); t.cor(MRE, t.n[..., 1] < -.6); f = X < 966; e = (a - 21) * np.cos(.2) - (Y - 213) * np.sin(.2), (a - 21) * np.sin(.2) + (Y - 213) * np.cos(.2)
    q = (X < 945) & (Y > np.interp(a, [0, 7, 14, 24], [230, 231, 232, 236])); t.cor(CR, q); t.cor(RX, f & ((e[0] / 15.5) ** 2 + (e[1] / 11.5) ** 2 < 1)); t.cor(RX, f & risco(a, Y, [(30, 214, 5), (40, 208, .4)])); t.cor(RX, f & (Y < 212) & poli(a, Y, [(-1, 186), (4, 190), (9, 192), (7, 199), (0, 211), (-1, 211)])); t.cor(CR, f & (np.hypot((a - 13) / 4.4, (Y - 199) / 3.) < 1)); t.cor(RX, X > 972 + zig(Y / 14, 8)); t.cor(RX, (X < 914) & (Y < 229) & (a < 6))
    olho_solto(t, OV, KO, '3cbcd0', '14121c'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 926)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (992, 987, 977, 967, 957, 948, 940, 934, 928, 922, 916, 912, 909)], 3.6); m.pecas[-1]['P'][0] = p(0, 993, 214); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 943, 239))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.35); d = (t.u < .297) & (t.z < Kr.zl - 1.2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 7 * K) & (R.X(t.z) < 934)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (942, 936, 929, 922, 916, 911.6)], 2.2, fundo=3 * K); br = dupla('fffaf2', 'd8c8c0')
for o, a, X, Y0, Y1, r in (('cabeca', 6.4, 914, 237, 245, 2.), ('cabeca', 9, 922, 237, 243, 1.7), ('queixo', 7, 917, 241, 234, 1.8)): m.tubo(o, [(*p(a, X, Y0), r * K, r * K), (*p(a, X - .4, Y1), 0, 0)], br, 7, par=True, tampa=False)
elip(m, 'cabeca', p(0, 908, 225), (7 * K, 4.8 * K, 5 * K), lambda t: t.cor(RXE).img, False, 11)
# ---- bochechas, topete e orelhas
for q, f in (([(30, 962, 208, 12), (52, 984, 200, 10), (72, 1010, 196, 0)], roxo), ([(30, 962, 222, 13), (52, 984, 220, 10), (72, 1014, 224, 0)], roxo), ([(26, 958, 234, 12), (43, 972, 240, 9), (58, 990, 246, 0)], roxo), ([(31, 950, 218, 9), (42, 958, 218, 7), (52, 970, 214, 0)], marr), ([(27, 948, 229, 9), (37, 954, 232, 7), (46, 966, 234, 0)], marr)): mj(q, f)
for q in ([(0, 938, 194, 7), (0, 940, 181, 6), (0, 950, 166, 0)], [(6, 940, 194, 6), (8, 944, 184, 4.6), (10, 952, 175, 0)], [(-6, 940, 194, 6), (-8, 944, 184, 4.6), (-10, 952, 175, 0)]): mj(q, roxo, False)
def ore(topo):
    def f(t): t.cor(MR); t.cor(RX, t.r > topo - .10 * abs(t.c - .5)); q = (abs(t.c - .5) < .30 * np.clip((1.0 - t.r) * 1.7, 0, 1)) & (t.r > .06); t.cor(CR, q); t.cor(CRE, q & (t.c < .5 - .16 * (1 - t.r))); return t.img
    return f
def orelha(s, L, f, d=2.2): G = lamina(m, 'cabeca', [(*p(s * q[0], q[1], q[2]), q[3] * 1.1 * K) for q in SV(L, 3)], 3.4 * K, f, (s * .6, 0, .8), -d * K, False, 2.); forro(m, 'cabeca', np.array(G), (s * .6, 0, .8), 5 * K, lambda t: (t.cor(MR), t.cor(RX, t.r > .52), t.img)[-1], False)
orelha(-1, [(21, 954, 197, 11), (27, 960, 180, 15.4), (32, 968, 160, 14.6), (36, 979, 139, 9), (39, 991, 119, .4)], ore(.62)); orelha(1, [(21, 954, 197, 11), (27, 961, 181, 15.4), (33, 971, 164, 14), (38, 981, 150, 11.6), (41, 987, 142, 10)], ore(.80))
def aba(t): t.cor(RX); t.cor(RXE, t.c > .7); return t.img
lamina(m, 'cabeca', [(*p(*q[:3]), q[3] * K) for q in SV([(38, 988, 145, 9.6), (48, 988, 141, 10.4), (58, 984, 148, 9), (65, 981, 160, 5.4), (69, 980, 172, .4)], 3)], 3.8 * K, aba, (.3, .55, .8), 2 * K, False, 1.6)
# ---- movimento
jan = lambda f, a, b: np.sin(np.pi * np.clip((f - a) / (b - a), 0, 1)); bat = lambda z, y=0: par('asa', 0, y, z)
anima_quadrupede(m, 26, bote='mordida', nuca=.7, queda='lado', rabo=6, mexe={'asa': (0, 1.6, 2.4), 'cauda1': (2, 5, 0), 'cauda2': (4, 8, 4)}, extra=dict(ataque=lambda f: bat(10 * jan(f, 0, .42) - 16 * jan(f, .4, .8)), vitoria=lambda f: bat(-10 * abs(np.sin(2 * np.pi * f)))), tempos=dict(espera=2.4, andar=.85))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 19 * K, y_(213), 5 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.75, .3, 1))
MED = rv.medidas('umbrauivo', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(10 * K, 4), fim=round(z_(934), 4), k=.10, teto=round(LB + 2.6 * K, 4), pintada=0), iris=[[164, 240, 248], [60, 188, 208], [22, 100, 126]], longe=5.4); MED['olho'] = plano(OV, 12)
CARAS = rv.caras(dict(abre=1.5, bravo=.6, pupila=.6, boca=0, sorriso=0), feliz=dict(boca=.6, bravo=0, arco=.9), animado=dict(abre=1.6, boca=1., bravo=0), bravo=dict(abre=1.35, boca=1., bravo=1.4), assustado=dict(abre=1.8, boca=.5, bravo=0), piscadinha=dict(boca=.4), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
