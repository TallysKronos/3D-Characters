"""268 Cervarco, adulto: centauro de cervo com couraca creme e cobre, barriga de escamas verdes, galhada com vela rosa, orelhas compridas, saia de folhas carmim, leque na cauda e cordas que vao da galhada as maos, onde segura uma pipa. A boca e so um traco: nao abre.
Medidas lidas na ficha com regua (o perfil olha para a direita: aqui X = 2100 - X da ficha; frente com centro em X=765)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from canino_vivo import corpo, perna
from voo import poli, molde, anima_voa
import rosto_vivo as rv
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
from potro import casco
_MA, _CA, _CR, _CB, _VD, _OU, _RS, _CS = ('8c1f38', '561224'), ('cc3450', '8e1c36'), ('fdebcf', 'd0b094'), ('d2703a', '964820'), ('41602e', '27401e'), ('f8a040', 'c87420'), ('f2547c', 'c03058'), ('66483c', '432c26')
mar, carm, creme, cobre, verde, rosa, casc = (dupla(*c) for c in (_MA, _CA, _CR, _CB, _VD, _RS, _CS)); MA, MAE, CA, CAE, CR, CRE, CB, CBE, VD, VDE, OU, OUE, RS, RSE, TINTA, LIN = map(c1, (*_MA, *_CA, *_CR, *_CB, *_VD, *_OU, *_RS, '1c1014', '8a6a56'))
R = Regua(.0050, 1040, 577); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Cervarco', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
m.osso('quadril', None, p(0, 1100, 368)); m.osso('tronco', 'quadril', p(0, 985, 368)); m.osso('peito', 'tronco', p(0, 958, 350)); m.osso('cabeca', 'peito', p(0, 946, 258))
for o, pai, q in (('braco', 'tronco', (22, 971, 392)), ('antebraco', 'braco', (25, 966, 456)), ('mao', 'antebraco', (25, 968, 540)), ('coxa', 'quadril', (32, 1106, 376)), ('canela', 'coxa', (48.5, 1135, 446)), ('pe', 'canela', (50, 1146, 540)), ('ombro', 'peito', (36, 956, 282)), ('cotovelo', 'ombro', (62, 974, 338)), ('palma', 'cotovelo', (50, 922, 368)), ('orelha', 'cabeca', (18, 936, 204))): m.osso(o, pai, p(*q), True)
m.osso('cauda1', 'quadril', p(0, 1122, 346)); m.osso('fita1', 'quadril', p(6, 1128, 352)); m.osso('fita2', 'quadril', p(-6, 1128, 354))
# ---- corpo de cervo
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MA); t.cor(MAE, t.n[..., 1] < -.2); t.cor(CR, (Y > 388 + .10 * (X - 985)) & (X > 978) & (X < 1078)); t.cor(CRE, (Y > 402 + .06 * (X - 985)) & (X > 978) & (X < 1078)); f = (X < 962); t.cor(VD, f); t.cor(VDE, f & (((Y + .55 * a) % 14) < 3)); return t.img
corpo(m, R, [(1140, 364, 1140, 364, 0), (1132, 348, 1136, 386, 21 * K), (1112, 338, 1114, 403, 33 * K), (1080, 335, 1078, 404, 35 * K), (1045, 334, 1045, 407, 35 * K), (1008, 332, 1005, 418, 36 * K), (978, 332, 972, 422, 34 * K), (952, 336, 947, 421, 28 * K), (933, 348, 935, 408, 17 * K), (927, 376, 927, 376, 0)], (2.6, 5.), (30, 31), pele, 1.4)
# ---- tronco em pe
TO = ((384, 953, 27, 26), (360, 952, 28, 28), (335, 950, 24.5, 27), (314, 947, 26, 26), (292, 945, 31, 26), (274, 947, 30, 21), (263, 950, 19, 15), (258, 950, 12, 11)); TY = [q[0] for q in TO][::-1]; to = lambda i, Y: float(np.interp(Y, TY, [q[i] for q in TO][::-1]))
def torso(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MA); t.cor(MAE, t.n[..., 2] < -.4); f = (t.n[..., 2] > .25) & (Y > 312) & (a < 20); t.cor(VD, f); t.cor(VDE, f & (((Y + .55 * a) % 14) < 3)); return t.img
m.tubo('peito', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in TO], torso, 16, livre=True, dens=1.4)
sup = lambda a, Y, h=0.: p(a, to(1, Y) - to(3, Y) * np.sqrt(max(0, 1 - min(1, abs(a) / to(2, Y)) ** 2)) - h, Y)
def coura(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(LIN, (abs(Y - 279 - .30 * a) < .8) | (abs(Y - 292 - (30 - a) * .75) < .8) & (a < 28)); t.cor(CRE, (Y > 300 + (30 - a) * .75) | (t.beira < .010)); return t.img
YB = lambda s: 330 - 36 * abs(s) ** 1.2; YA = lambda s: 266 + 6 * abs(s); chapa(m, 'peito', [[(lambda Y: sup(s * .97 * to(2, Y), Y, 2.4))(YA(s) + (YB(s) - YA(s)) * r) for s in np.linspace(-1, 1, 13)] for r in (0, .25, .5, .75, 1)], 4 * K, coura, (0, 0, 1), False, 2.)
tras_ = lambda a, Y: p(a, to(1, Y) + to(3, Y) * np.sqrt(max(0, 1 - min(1, abs(a) / to(2, Y)) ** 2)) + 2.6, Y); YT_ = lambda s: 304 - 10 * np.sin(np.pi * abs(s)) ** 1. - 10 * abs(s)
chapa(m, 'peito', [[(lambda Y: tras_(s * .97 * to(2, Y), Y))(264 + 5 * abs(s) + (YT_(s) - 264 - 5 * abs(s)) * r) for s in np.linspace(-1, 1, 13)] for r in (0, .33, .67, 1)], 4 * K, lambda t: (t.cor(CR), t.cor(CRE, t.r > .8), t.img)[-1], (0, 0, -1), False, 1.6)      # couraca das costas, com a barra em bicos
# gola, vareta e nos do peito
def gola_(t): t.cor(CR); t.cor(CB, t.r > .82); return t.img
chapa(m, 'peito', [[p((18 + 13 * r) * np.sin(g), 948 - (16 + 11 * r) * np.cos(g), 255 + 9 * r + (6 + 7 * r) * np.cos(g) * (np.cos(g) > 0)) for g in np.linspace(-np.pi, np.pi, 21)] for r in (0, .5, 1)], 3 * K, gola_, (0, 0, 1), False, 1.6)
fio(m, 'peito', [sup(0, Y, 5) for Y in (276, 292, 310, 328, 348)], 2 * K, cobre, False, 7); no_bola(m, 'peito', sup(0, 277, 6), 7.5 * K, *_CA, (0, 0, 1), False, .8); no_bola(m, 'peito', sup(0, 327, 7), 6.4 * K, *_CA, (0, 0, 1), False, .8)
# ---- ombreiras, bracos e maos
def omb(t): t.cor(CR); t.cor(CB, (t.beira < .017) & (t.r > .1) | (abs(t.r - .42) < .05)); t.cor(CRE, (t.r > .55) & (t.c > .7) & (t.beira > .016)); return t.img
G = chapa(m, 'ombro', [[p(*q) for q in L] for L in ([(24, 942, 272), (25, 951, 270), (25, 960, 270), (24, 970, 272)], [(38, 936, 277), (46, 945, 266), (51, 960, 254), (43, 976, 268)], [(41, 933, 286), (49, 945, 279), (52, 961, 274), (47, 982, 280)], [(45, 932, 294), (55, 948, 294), (59, 966, 296), (53, 988, 294)], [(46, 933, 299), (58, 950, 302), (64, 970, 307), (58, 994, 306)])], 4 * K, omb, (1, .5, 0), True, 1.8)
fio(m, 'ombro', [p(*q) for q in SV([(34, 955, 282), (46, 962, 302), (56, 970, 322), (62, 974, 338)])], np.linspace(11.5, 8.6, 7) * K, mar, True, 10); elip(m, 'ombro', p(35, 955, 281), (12.5 * K, 12.5 * K, 13 * K), mar, True, 10)
fio(m, 'cotovelo', [p(*q) for q in ((63, 975, 336), (61, 960, 347), (56, 942, 358), (50, 922, 368))], np.array([10.8, 10.4, 8.4, 6.2]) * K, lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 1] < -.35), t.img)[-1], True, 9)
def anel_(o, a, b, r, cor, n=10, w=2.2, par=True): a, b = V(*p(*a)), V(*p(*b)); e = uni(b - a); m.tubo(o, [(*(a + e * h * K), q * K, q * K) for h, q in ((-w, r - 1.4), (-w * .5, r), (w * .5, r), (w, r - 1.4))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
anel_('cotovelo', (62.6, 971, 338), (60, 956, 349), 13, cobre, w=3); [anel_('cotovelo', q, (46, 908, 374), 7.8, carm, w=1.7) for q in ((51.6, 927, 366), (50.4, 923, 367.6), (49.2, 919, 369.2))]
elip(m, 'palma', p(44, 905, 370), (7.5 * K, 5.4 * K, 11 * K), creme, True, 9)
for L in ([(42, 897, 367), (34, 889, 365), (27, 887, 367)], [(41, 898, 371), (32, 888, 371), (26, 888, 372)], [(42, 899, 375), (34, 890, 377), (28, 890, 376)], [(40, 906, 366), (32, 900, 362), (27, 894, 363)]): fio(m, 'palma', [p(*q) for q in SV(L)], np.linspace(2.9, 1.3, 5) * K, creme, True, 6)
# ---- pipa entre as maos: metade em cada palma, sem emenda
CP = V(0, 886, 370); pp = lambda a, dY: p(a, 886 - 1.5 * (1 - abs(a) / 30), 370 + dY); chapa(m, 'palma', [[pp(30 * s, (-25 + 50 * r) * (1 - s)) for s in (0, .33, .67, .98)] for r in (0, .25, .5, .75, 1)], 1.6 * K, lambda t: (t.cor(RS), t.cor(RSE, t.r > .5), t.img)[-1], (0, 0, 1), True, 1.8)
for a, b in (((30, 0), (0, -25)), ((30, 0), (0, 25)), ((0, 0), (30, 0)), ((.4, -26), (.4, 26))): m.tubo('palma', [(*(V(*pp(*q)) + V(0, 0, .8 * K)), 1.5 * K, 1.5 * K) for q in (a, b)], cobre, 6, (0, 0, 1), True)
for q in ((30, 0), (0, -26), (0, 26)): elip(m, 'palma', pp(*q), (3 * K,) * 3, cobre, True, 7)
# ---- pescoco e cabeca
def pesc(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; nz = t.n[..., 2]; t.cor(MA); t.cor(OU, nz > -.15); t.cor(CR, nz > .45); t.cor(CRE, (nz > .45) & (Y < 238 - .5 * a)); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((268, 949, 17, 15), (252, 944, 15.5, 14.5), (236, 939, 14, 14), (220, 936, 13.4, 14), (206, 934, 14, 15))], pesc, 14, livre=True, tampa=False, dens=1.4)
HX, HW, HT, HB = (953, 951, 943, 932, 921, 911, 902, 894, 888, 884.5, 883.5), (0, 9, 15.5, 18.6, 18.4, 15.6, 12, 9.6, 7.6, 4.4, 0), (204, 199, 194.5, 192.5, 193.5, 198, 204.5, 209.5, 212.5, 214.5, 217), (218, 223, 227.5, 229.5, 229.5, 228.5, 227.5, 226.5, 225, 221.5, 219)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MA); t.cor(OU, (X < 932) & (X > 899) & (Y > np.interp(X, (899, 908, 924, 932), (209, 205, 202, 209)))); t.cor(CR, Y > np.interp(X, (884, 896, 906, 918, 930, 953), (211, 212, 213, 216.5, 218, 224))); t.cor(CRE, Y > 227 - .06 * (X - 890)); t.cor(CR, (a < 1.7 * np.clip((X - 906) / 8, 0, 1)) & (Y < 203) & (X < 930)); t.cor(TINTA, (X < 891.5) & (Y < 219.3) & (a < 6.4 - .5 * (Y - 211))); t.cor(TINTA, (abs(Y - 222.6 + .035 * (X - 896)) < .75) & (X < 909) & (X > 886)); return t.img
molde(m, 'cabeca', [[p(w * abs(np.sin(q)) ** .9, X, (yt + yb) / 2 - (yb - yt) / 2 * np.cos(q)) for q in np.radians(np.linspace(0, 180, 15))] for X, w, yt, yb in zip(HX, HW, HT, HB)], cara, 3.4); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
for L in ([(9, 948, 206, 5), (13, 956, 214, 4), (14, 962, 226, .1)], [(6, 949, 200, 5), (8, 960, 203, 4), (10, 971, 212, .1)], [(10, 947, 214, 5), (13, 953, 226, 4), (12, 957, 238, .1)]): lamina(m, 'cabeca', [(*p(*q[:3]), q[3] * K) for q in L], 3 * K, mar, (.9, .1, -.3), .006, True)
def ore(t): t.cor(CR); t.cor(MA, (t.c < .16) | (t.r > .96) | (t.c > .95)); t.cor(CRE, (t.r < .30) & (t.c > .2) & (t.c < .9)); return t.img
OA, OB = SV([(16, 935, 201), (29, 948, 196), (45, 966, 195.5), (60, 981, 197.5), (72, 994, 199)], 2), SV([(16, 937, 209), (29, 952, 214), (45, 969, 214.5), (59, 983, 208), (72.2, 994, 199.5)], 2)
G = chapa(m, 'orelha', [[p(*(q + V(0, 6, 0) * (1 - 4 * (r - .5) ** 2) * (1 - i / 8))) for r in (0, .25, .5, .75, 1) for q in [a * (1 - r) + b * r]] for i, (a, b) in enumerate(zip(OA, OB))], 1.6 * K, ore, (.72, 0, .70), True, 2.); forro(m, 'orelha', G, (.72, 0, .70), 1.8 * K, mar)
# ---- galhada com vela rosa
gl = lambda L, r, cor=cobre: fio(m, 'cabeca', [p(*q) for q in L], np.array(r, float) * K, cor, True, 8)
gl([(11, 926, 198), (14, 930, 184), (24, 942, 173), (36, 956, 164), (44, 968, 152), (47, 974, 140), (49, 977, 132)], (5.2, 5, 4.8, 4.6, 4.4, 3.8, 3.4)); [anel_('cabeca', q, (47, 974, 140), 6.2, carm, w=1.8) for q in ((42.6, 966, 154.6), (44.2, 968.6, 151.4), (45.6, 971, 148))]
gl([(49, 977, 133), (66, 992, 123), (92, 1014, 110)], (3.3, 2.9, .2), creme); gl([(46, 971, 146), (68, 990, 143.5)], (3.2, 3)); gl([(66, 988, 144), (92, 1012, 138), (125, 1042, 123)], (3, 2.7, .2), creme); gl([(45, 970, 150), (78, 998, 160), (108, 1022, 162)], (2.2, 2, 2)); gl([(105, 1020, 162), (122, 1036, 159), (142, 1052, 147)], (3, 2.6, .2), creme); gl([(45, 970, 150), (77, 990, 189)], (1.5, 1.4)); gl([(108, 1022, 162), (90, 1006, 174), (77, 990, 189)], (1.8, 1.8, 1.8)); gl([(77, 990, 189), (56, 972, 180), (33, 954, 179), (26, 945, 172)], (1.8, 1.8, 1.8, 2))
VA, VB, VC = [(45, 970, 150), (78, 998, 160), (108, 1022, 162)], [(108, 1022, 162), (90, 1006, 174), (77, 990, 189)], [(77, 990, 189), (56, 972, 180), (30, 950, 176)]
def vela(t): t.cor(RS); t.cor(RSE, t.r > .72); return t.img
SA = SV([VA[2], VA[1], VA[0], (36, 957, 164), (28, 948, 172)], 1); SB = SV([VA[2], VB[1], VB[2], VC[1], (30, 950, 178)], 1)
chapa(m, 'cabeca', [[p(*(np.array(a) * (1 - r) + np.array(b) * r)) for a, b in zip(SA, SB)] for r in (0, .5, 1)], 1.4 * K, vela, (.6, .1, .8), True, 1.6)
# ---- corda da galhada ate a mao: pele presa nos dois ossos
CO = SV([(45, 968, 152), (58, 964, 190), (69, 957, 235), (73, 946, 285), (68, 926, 330), (52, 906, 362)], 2); PC = np.array([p(*q) for q in CO]); TC = uni(np.gradient(PC, axis=0)); fr = uni(np.cross(TC, V(0, 0, 1))); bi = np.cross(TC, fr); th = np.linspace(0, 2 * np.pi, 7); GC = np.array([[c + (u * np.cos(g) + v * np.sin(g)) * 1.7 * K for g in th] for c, u, v in zip(PC, fr, bi)]); sC = np.linspace(0, 1, len(CO)); couro(m, ['cabeca', 'palma_E'], GC, np.repeat(np.stack([1 - sC, sC], -1)[:, None], 7, 1), carm, 1., tuple(PC[len(PC) // 2]))
# ---- pernas: coxa de pelo, joelheira creme, bota verde com cobre e casco fendido
def per(t): X, Y = R.X(t.z), R.Y(t.y); tr = X > 1050; t.cor(MA); t.cor(MAE, t.n[..., 0] * np.sign(t.x) < -.45); g = Y > np.where(tr, 424, 398); t.cor(VD, g); t.cor(VDE, g & (t.n[..., 0] * np.sign(t.x) < -.35)); return t.img
def membro(os_, L, J): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, per, 1.5, 10); return lambda Y: [float(np.interp(Y, [q[2] for q in L], [q[i] for q in L])) for i in (0, 1, 3, 4)]
I1 = membro(('braco', 'antebraco', 'mao'), [(18, 973, 374, 16, 23), (23, 971, 404, 14.5, 18), (25, 969, 432, 10.6, 12.4), (25, 970, 456, 9.6, 10.6), (25, 971, 478, 8.4, 9), (25, 971, 505, 9.4, 10), (25, 970, 530, 10.8, 11.8), (25, 965, 556, 10.6, 12)], (456, 540))
I2 = membro(('coxa', 'canela', 'pe'), [(28, 1102, 362, 18, 30), (37, 1108, 392, 18.5, 28), (44, 1121, 418, 14.5, 20), (48, 1133, 440, 10.6, 13), (49, 1135, 458, 9.6, 10.8), (49.5, 1136, 480, 8.4, 9), (50, 1140, 507, 9.4, 10), (50, 1145, 532, 10.8, 11.8), (50, 1141, 556, 10.6, 12)], (446, 540))
def joe(t): t.cor(CR); t.cor(CRE, abs(t.c - .5) > .30); return t.img
for o, o3, I in (('antebraco', 'mao', I1), ('canela', 'pe', I2)):
    J = []
    for Y, w in ((438, 14), (449, 80), (463, 96), (477, 56), (484, 8)): a, X, rx, rz = I(Y); J.append([p(a + (rx + 2.6) * np.sin(g), X - (rz + 3.) * np.cos(g), Y) for g in np.radians(np.linspace(-w, w, 7))])
    chapa(m, o, J, 2.6 * K, joe, (0, 0, 1), True, 1.8)
    for Y, dY in ((486, 5), (533, -4)): a, X, rx, rz = I(Y); fio(m, o, [p(a + (rx + 1) * np.sin(g), X - (rz + 1) * np.cos(g), Y + dY * np.cos(g)) for g in np.linspace(0, 2 * np.pi, 15)], 2.2 * K, cobre, True, 6, True)
    fio(m, o, [(lambda q: p(q[0], q[1] - q[3] - .6, Y))(I(Y)) for Y in (490, 510, 529)], 1.6 * K, cobre, True, 6)
cas = lambda t: (casc(t), t.cor(TINTA, abs((t.u + .5) % 1 - .5) < .012), t.img)[-1]; casco(m, R, 'mao', 25 * K, 960, 551, 577, (15 * K, 17.5 * K), cas, 4 * K); casco(m, R, 'pe', 50 * K, 1137, 551, 577, (15 * K, 17.5 * K), cas, 4 * K)
# ---- placa do quadril e saia de folhas
def placa_(t): t.cor(MA); t.cor(CR, (t.beira < .045) & (t.r > .12)); return t.img
chapa(m, 'tronco', [[p(*q) for q in L] for L in ([(22, 929, 346), (33, 942, 342), (37, 962, 338), (37, 984, 334), (34, 1004, 332)], [(27, 926, 362), (40, 940, 362), (43, 962, 362), (42, 988, 354), (38, 1012, 346)], [(31, 927, 378), (45, 940, 382), (48, 962, 384), (46, 990, 372), (41, 1016, 360)], [(34, 931, 386), (48, 944, 402), (51, 960, 412), (48, 988, 388), (42, 1019, 368)])], 4 * K, placa_, (1, 0, .3), True, 1.8)
def fsa(t): t.cor(CA); t.cor(CAE, t.c > .84); t.cor(MAE, t.beira < .008); return t.img
def dorso(X, g, h): W = np.interp(X, (985, 1010, 1080, 1112, 1132, 1146), (35, 36, 35, 33, 23, 12)); g = np.radians(g); T = np.interp(X, (985, 1045, 1080, 1112, 1132, 1146), (332, 334, 335, 338, 348, 360)); return p((W + h) * np.sin(g), X, T + 37 - (37 + h) * np.cos(g))
for L, h in (([(1010, 50, 6), (1040, 64, 24), (1075, 75, 28), (1108, 85, 23), (1132, 88, 11), (1152, 91, .4)], (3, 5, 15, 28, 40, 54)), ([(988, 32, 6), (1010, 44, 22), (1040, 56, 28), (1068, 67, 24), (1090, 77, 12), (1110, 84, .4)], (7, 9, 15, 25, 35, 44)), ([(986, 8, 5), (1006, 13, 15), (1032, 18, 22), (1060, 25, 21), (1086, 31, 11), (1106, 35, .5)], (11, 11.5, 13, 15, 19, 23))):      # folhas do lombo, que abracam o corpo e levantam na ponta
    G = chapa(m, 'quadril', [[dorso(X - 4 * abs(s), g + s * w, h[i] - 3 * abs(s) - 6 * (i == 0)) for s in (-1, -.5, 0, .5, 1)] for i, (X, g, w) in enumerate(L)], 3 * K, fsa, (1, .7, 0) if h[0] < 10 else (.4, 1, 0), True, 1.6)
# ---- leque da cauda e folhas penduradas
def leq(t): t.cor(CR); t.cor(CRE, (abs((t.c * 6) % 1 - .5) > .44) | (t.r < .2)); return t.img
def lq(g, r): s, c = np.sin(np.radians(g)), np.cos(np.radians(g)); r = r * (1 - .10 * abs(np.sin(np.radians(g * 6 / 176 * 180 + 0))) * (r > .8)); return p(47 * s * r, 1124 + r * (14 + 42 * (1 - c)), 347 - r * (60 * c - 12 * (1 - c)))      # em concha: o meio sobe e os lados vao para tras, e ele abre inteiro no perfil e nas costas
G = chapa(m, 'cauda1', [[lq(g, r) for g in np.linspace(-88, 88, 13)] for r in (.10, .4, .7, 1)], 2.4 * K, leq, (0, -.25, -1), False, 1.8); forro(m, 'cauda1', G, (0, -.25, -1), 3.4 * K, leq, False)
for h in (0, 4, 8): anel_('cauda1', (0, 1120 + h * .7, 348 - h * .6), (0, 1134, 336), 7.6, carm, par=False, w=2.2)
for o, e, L, F in (('fita1', 1, [(4, 1126, 350), (8, 1150, 354), (10, 1166, 368), (10, 1174, 388)], [(10, 1176, 392, 3), (11, 1186, 402, 8), (12, 1198, 412, 6), (12, 1210, 420, .3)]), ('fita2', -1, [(-4, 1126, 352), (-7, 1146, 362), (-9, 1162, 392), (-9, 1176, 428)], [(-9, 1178, 434, 3), (-10, 1190, 448, 10), (-11, 1202, 464, 8), (-11, 1212, 480, .3)])):
    fio(m, o, [p(*q) for q in SV(L)], 1.9 * K, carm, False, 6); no_bola(m, o, p(*L[-1]), 5.4 * K, *_CA, (1, 0, 0), False, .9); f2 = lambda t: (t.cor(CR), t.cor(CA, t.c > .5), t.img)[-1]; NF = (.8, 0, -.6); G = lamina(m, o, [(*p(*q[:3]), q[3] * K) for q in SV(F, 2)], 2.4 * K, f2, NF, .004, False, 1.8); forro(m, o, G, NF, 4 * K, f2, False)
def olho_claro(m, osso, OC, NO, A, B, giro, reto, pele_, iris, nome, longe):
    """Olho com branco nos cantos: folha da cor da pele, maior que o olho, e a abertura inteira do desenho (2A por 2B) dentro dela."""
    from vivo import eixos
    LA, AL = eixos(NO, giro); k = B / .084; s = .135 * k / A; f = lambda v: [round(float(x), 5) for x in v]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / A, d @ AL / B; l = np.clip(1 - abs(u) ** 1.75, 0, 1); t.cor(c1(pele_))
        if not rv.LIMPA: w = (abs(v) < .84 * l) & (abs(u) < .92); t.cor(TINTA, abs(v) < l); t.cor(c1('fffaf2'), w); r = np.hypot((u + .15) / .5, v); t.cor(c1('%02x%02x%02x' % tuple(iris[1])), w & (r < 1)); t.cor(TINTA, w & (r < .5))
        return t.img
    amendoa(m, osso, OC + NO * .001, NO, A * 1.32, B * 1.34, giro, pele_, pele_, '1a1420', (-.022, .0015, .0028, .0042, .0050), oval=True); m.pecas[-1]['pinta'] = pinta; rente(m, OC, NO, A * 1.32, B * 1.34, giro, k, reto, .0040, oval=True); LA, AL = eixos(NO, reto)
    MED = rv.medidas(nome, OC, NO, k, iris=iris, longe=longe); MED['olho'] = [f(OC - LA * .005 * k / s + AL * .006 * k), f(NO), f(LA * s), f(AL)]; return pinta, MED
# ---- movimento: bracos so giram no eixo x, para a pipa nao abrir no meio
b_ = lambda f, g, h=0.: {**par('ombro', f), **par('cotovelo', g), **par('palma', h)}; sobe = lambda f, a, b: float(np.clip((f - a) / (b - a), 0, 1)); mor = lambda f: sobe(f, .3, .62)
reta = lambda Z, pn, P: lambda f: {**P(), 'pos': (.008 * pn.H * S(f, 1, .1), 0, 0), 'baixa': .008 - .006 * S(f), 'tronco': (1.2 * S(f), 0, 0), 'cabeca': (-2.5 * S(f, 1, -.1), 5 * S(f, 1, .3), 0)}
anima_quadrupede(m, 17, cenas=dict(espera=reta), nuca=.35, queda='barriga', marcha='passo', deitado={**par('braco', -78, 0, 10), **par('antebraco', -6), **par('mao', 10), **par('coxa', 72, 0, 10), **par('canela', 6), **par('pe', 12), 'cabeca': (16, 10, 6)}, mexe={'peito': (1.5, 2, 0), 'ombro': (2, 0, 0), 'orelha': (0, 4, 3), 'cauda1': (4, 6, 0), 'fita1': (4, 6, 0), 'fita2': (4, 7, 0)},
    extra=dict(ataque=lambda f: {'peito': (-14 * np.sin(np.pi * sobe(f, 0, .5)) + 12 * np.sin(np.pi * sobe(f, .42, .9)), 0, 0), **b_(-34 * np.sin(np.pi * sobe(f, .1, .95)), -14 * np.sin(np.pi * sobe(f, .1, .95)))}, vitoria=lambda f: {'peito': (4 + 4 * S(f, 2), 0, 0), **b_(-22 - 8 * S(f, 2), -12)}, queda=lambda f: {'peito': (34 * mor(f), 0, 0), **b_(16 * mor(f), 14 * mor(f))}), tempos=dict(espera=2.8, andar=1.05, ataque=1.4))
rv.separa_forro(m); rv.margem(m)
OC = V(*p(15.4, 911.5, 208.6)); NO = uni(V(.80, .12, .60))
pinta, MED = olho_claro(m, 'cabeca', OC, NO, 8.6 * K, 4.7 * K, 6, 3, _OU[0], [[255, 200, 70], [240, 156, 28], [178, 92, 10]], 'cervarco', 6.)
CARAS = rv.caras(dict(abre=1., bravo=.4, pupila=.8, boca=0, sorriso=0), animado=dict(abre=1.25, pupila=.95), bravo=dict(abre=.95, bravo=.95), assustado=dict(abre=1.5, pupila=.5), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
