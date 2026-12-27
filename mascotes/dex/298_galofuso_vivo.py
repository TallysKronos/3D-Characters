"""298 Galofuso, adulto (linha do Esporilho): galo de combate de armadura creme e ouro, crista vermelha em penacho, carreteis nos ombros e um lancador de bambu com lamina em cada braco, cauda de tres membranas de pipa azul-turquesa com rabiola. O golpe estica o braco e crava a lamina.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=856). A arte mostra o grito de bico aberto: tem mandibula."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import tronco_, cranio
from dragao_pipa import rente_
from corpos import *
from anima import cena, S
from vivo import *
from voo import molde, poli
from lynx import saia_segue
from potro import mecha, perna
from general_vivo import borda, gola, grade
from guerreiro_vivo import cano
from lobo_vivo import folha_, petala, volta, meia
from alado_vivo import punho_v
import rosto_vivo as rv
from canino_vivo import olho_solto, plano
from corpos import dois      # o vivo tem outra funcao com este nome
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
_LJ, _VM, _RX, _CR, _OU, _AM, _PT, _TU = ('ea4a1e', 'b02c14'), ('ec2430', 'a81420'), ('6e2450', '481636'), ('fcead0', 'd8b692'), ('f0b238', 'b47a1c'), ('f4ae30', 'c47e18'), ('44444e', '2a2a34'), ('22a8ac', '167a82')
lara, verm, roxo, creme, ouro, amar, preto, turq = (dupla(*c) for c in (_LJ, _VM, _RX, _CR, _OU, _AM, _PT, _TU)); LJ, LJE, VM, VME, RX, RXE, CR, CRE, OU, OUE, AM, AME, PT, PTE, TU, TUE, TINTA, BOCA, GOELA, LING = map(c1, (*_LJ, *_VM, *_RX, *_CR, *_OU, *_AM, *_PT, *_TU, '1c0c16', '8c2430', '3c0e1a', 'e88490'))
R = Regua(.0062, 1093, 398); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Galofuso', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1093, 236), p(0, 1086, 210), p(0, 1100, 104), p(40, 1098, 156), p(61, 1097, 203), p(80, 1091, 260), p(20, 1090, 236), p(28, 1090, 296), p(30, 1096, 376))
m.osso('ombro', 'tronco', p(34, 1100, 150), True); m.osso('saia', 'quadril', p(20, 1084, 216), True); m.osso('cauda1', 'quadril', p(0, 1112, 238)); m.osso('cauda2', 'cauda1', p(0, 1190, 338)); m.osso('lanca', 'antebraco', p(66, 1100, 206), True)
zig = lambda v, h: h * abs((v % 1) * 2 - 1)
# ---- corpo e pescoco
TR = [(268, 1094, 1082, 0), (254, 1106, 1068, 16), (238, 1112, 1062, 25), (222, 1106, 1061, 26), (206, 1099, 1062, 21), (192, 1099, 1060, 22), (176, 1106, 1055, 28), (160, 1113, 1056, 33), (148, 1115, 1064, 29), (136, 1116, 1078, 20), (122, 1116, 1086, 16), (108, 1116, 1090, 14.5), (96, 1114, 1094, 14)]; fr, tr = rente_(TR, -1), rente_([(q[0], q[2], q[1], q[3]) for q in TR], 1)
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.4) | (abs(Y - 214 + .5 * a) < 1.1) & (a < 20) | (abs(Y - 200 - .4 * a) < 1.1) & (a < 20)); q = Y < 134 + zig(t.u * 7, 12); t.cor(LJ, q); t.cor(LJE, q & (X > 1104)); c = (a > 12 + .10 * abs(Y - 208)) & (Y > 186) & (Y < 232) & (X < 1096); t.cor(OU, c & (a < 14.5 + .10 * abs(Y - 208))); t.cor(CR, c & (a >= 14.5 + .10 * abs(Y - 208))); return t.img
tronco_(m, R, TR, (232, 206), corpo_, 1.7)
sk = lambda a, Y, h=2.: p(a, fr(a, Y, h), Y); st = lambda a, Y, h=2.: p(a, tr(a, Y, h), Y); PA = np.linspace(-32, 32, 13)
def placa(t):
    a, r = abs(t.x) / K, t.r; t.cor(CR); t.cor(CRE, (abs(R.Y(t.y) - 158 - .5 * a) < 1.3) & (a < 14) | (abs(a - 20 + .3 * (R.Y(t.y) - 170)) < 1.) & (r > .4)); q = r > .86; t.cor(OU, q); return t.img
for k, z, tp, bs in ((sk, 1, ((0, 14, 24, 32), (152, 141, 143, 150)), ((0, 12, 24, 32), (194, 180, 184, 174))), (st, -1, ((0, 16, 32), (142, 142, 150)), ((0, 16, 32), (198, 186, 176)))): chapa(m, 'tronco', [[k(a, np.interp(abs(a), *tp) * (1 - r) + np.interp(abs(a), *bs) * r, 1.4 + 3.4 * min(1, r * 3) - 1.4 * (r > .9)) for a in PA] for r in (0, .3, .62, .9, 1)], 3 * K, placa, (0, 0, z), False, 1.7)
GG = np.linspace(14, 180, 12)
def gol(t): t.cor(CR); t.cor(CRE, t.c > .72); t.cor(OU, t.r < .24); return t.img
G = [[p((19 + 8 * r) * np.sin(np.radians(g)), 1097 + 2 * r - (19 + 11 * r) * np.cos(np.radians(g)), np.interp(g, (0, 40, 75, 180), (150, 131, 128, 132)) * (1 - r) + np.interp(g, (0, 60, 180), (162, 148, 148)) * r) for g in GG] for r in (0, .5, 1)]; chapa(m, 'tronco', G, 3.4 * K, gol, (.6, .2, .6), True, 1.6); forro(m, 'tronco', np.array(G), (.6, .2, .6), 4 * K, lambda t: t.cor(CRE).img)
no_bola(m, 'tronco', sk(22, 158, 5), 6 * K, *_VM, (.25, 0, 1), True, .7); lamina(m, 'tronco', [(*sk(22, Y, h), w * K) for Y, w, h in ((162, 1.6, 6), (168, 3.6, 7), (178, 3.4, 7), (186, 5, 6.4))], 4 * K, verm, (.2, 0, 1), 2 * K, True, 1.2)
# ---- cinto e placas do quadril
fo = folha_(*_CR, *_OU, .15)
def cin(t): t.cor(OU); t.cor(OUE, t.r > .7); return t.img
CA = np.linspace(-26, 26, 13)
for k, z in ((sk, 1), (st, -1)): chapa(m, 'quadril', [[k(a, 224 - .42 * abs(a) + r * 8, 2 + 1.6 * np.sin(np.pi * r)) for a in CA] for r in (0, .5, 1)], 3 * K, cin, (0, 0, z), False, 1.2)
petala(m, p, K, 'quadril', [(0, 1058, 222, 8), (0, 1056, 240, 9), (0, 1062, 268, 0)], fo, (0, 0, 1), False, 5, 3, 1.4)
for L, o in (([(12, 1062, 212, 9), (27, 1056, 230, 14), (43, 1056, 252, 11), (58, 1062, 280, 0)], (.5, .25, 1)), ([(22, 1082, 208, 13), (40, 1084, 230, 19), (49, 1088, 256, 13), (52, 1094, 292, 0)], (1, .3, .1)), ([(16, 1108, 212, 13), (34, 1116, 234, 18), (42, 1120, 256, 11), (44, 1126, 282, 0)], (.6, .3, -1))): petala(m, p, K, 'saia', L, fo, o, True, 5, 6, 1.6)
elip(m, 'saia', p(22, 1050, 228), (4.4 * K,) * 3, ouro, True, 8)
# ---- pernas, joelheiras, botas e pes de garra
def per(t): Y = R.Y(t.y); t.cor(RX); t.cor(RXE, (volta(t, 225) > .3) | (abs(((t.u * 3 + Y / 40) % 1) - .5) < .05)); q = Y > 340; t.cor(AM, q); t.cor(AME, q & (volta(t, 225) > .3)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((16, 1090, 232, 15, 23), (25, 1088, 252, 20, 26), (28, 1088, 272, 17, 20), (28, 1090, 292, 12.5, 14), (28, 1093, 312, 11, 12), (28, 1096, 334, 9.6, 10.6), (29, 1097, 356, 8.4, 9), (30, 1096, 372, 8.4, 9), (30, 1096, 384, 10, 11))], (296, 372), per, 1.6, 11)
def bot(t): r = t.r; t.cor(CR); t.cor(CRE, t.c > .60); q = (r < .16) | (r > .88) | (abs(t.c - .04) < .04) | (t.c > .96); t.cor(OU, q); t.cor(OUE, q & (t.c > .6)); return t.img
cano(m, p, K, 'canela', (28, 1092, 306), (30, 1096, 372), ((-.02, 15.6, 14), (.16, 15, 9), (.45, 12.4, 2), (.80, 10.6, 0), (.92, 13, 0), (1.02, 15.4, -7)), (-155, 155), 3.4, bot, 15, 1.7)
def joe(t): t.cor(CR); t.cor(CRE, (t.c > .5) ^ (t.r > .5)); t.cor(OU, (t.beira < 1.6 * K)); return t.img
lamina(m, 'canela', [(*p(a, X, Y), w * K) for a, X, Y, w in ((28, 1081, 280, .5), (28, 1073, 292, 9), (28, 1071, 303, 14), (28, 1076, 314, 8), (28, 1082, 328, .5))], 4 * K, joe, (.12, 0, 1), 6 * K, True, 1.8)
for dx, dz, g in ((-.40, .86, .92), (.22, 1., 1.06), (.92, .62, .98), (.10, -1., .62)):
    d = uni(V(dx, 0, dz)); c = V(*p(30, 1094, 387)); q = lambda s, h, r: (*(c + d * s * g * K + V(0, h * K, 0)), r * K, r * K); m.tubo('pe', [q(2, 2, 10), q(15, 3, 9.6), q(26, 1, 8.4), q(36, .4, 9), q(44, -2, 7)], amar, 7, (0, 1, 0), True, 1.2); m.tubo('pe', [q(39, 1, 6.6), q(49, 2.6, 6.4), q(59, 0, 4.6), q(68, -10.6, 0)], preto, 6, (0, 1, 0), True, 1.2, tampa=False)
# ---- bracos, mangas e maos de garra
def bra(t): Y = R.Y(t.y); t.cor(RX); t.cor(RXE, (volta(t, 235) > .35) | (abs(((t.u * 3 - Y / 30) % 1) - .5) < .06)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((36, 1098, 156, 13, 16), (49, 1098, 176, 13.5, 15), (57, 1097, 194, 12, 13), (62, 1097, 206, 13, 14), (69, 1096, 226, 15, 15), (75, 1094, 244, 11, 11.5), (79, 1092, 256, 8.4, 9), (81, 1091, 264, 8.4, 9))], (203, 257), bra, 1.6, 10)
def pun(t): t.cor(RX); t.cor(RXE, t.c > .6); q = (t.r < .16) | (t.r > .84); t.cor(OU, q); return t.img
cano(m, p, K, 'antebraco', (62, 1097, 204), (80, 1092, 258), ((-.04, 17.5, 13), (.20, 17.5, 6), (.55, 15.4, 0), (.92, 13.4, -4)), (-165, 165), 3.4, pun, 13, 1.5); anel_('braco', (51, 1098, 181), (54, 1097, 187), 16, ouro, 11, 2.4)
elip(m, 'mao', p(83, 1090, 268), (8.6 * K, 9.6 * K, 9 * K), creme, True, 9)
for a, X, b, e in ((75, 1088, 72, 6), (82, 1082, 80, 9), (89, 1086, 88, 7)): m.tubo('mao', [(*p(*q[:3]), q[3] * K, q[3] * K) for q in ((a, X, 270, 4.4), (b, X - e * .6, 280, 4.4), (b + 2, X - e * .3, 289, 3.6))], creme, 7, (0, 0, 1), True, 1.); m.tubo('mao', [(*p(*q[:3]), q[3] * K, q[3] * K) for q in ((b + 1, X - e * .4, 286, 3.4), (b + 3, X, 294, 2.6), (b + 6, X + 6, 301, 0))], preto, 6, (0, 0, 1), True, 1., tampa=False)
# ---- ombreiras e carreteis
def omb(t): r = t.r; t.cor(CR); t.cor(CRE, (r > .5) & (t.c > .5)); q = t.beira < 4.4 * K; t.cor(OU, q); t.cor(OUE, q & (r > .92)); return t.img
QO = [[(27, 1072, 146), (29, 1084, 137), (30, 1100, 135), (29, 1116, 138), (27, 1126, 148)], [(46, 1070, 154), (51, 1083, 145), (53, 1100, 143), (51, 1116, 146), (46, 1128, 156)], [(58, 1070, 168), (66, 1083, 160), (69, 1100, 159), (66, 1116, 161), (58, 1128, 170)], [(58, 1072, 180), (68, 1084, 175), (77, 1100, 180), (68, 1116, 176), (58, 1126, 182)]]
G = [[p(*q) for q in L] for L in QO]; chapa(m, 'ombro', G, 4 * K, omb, (.7, .7, .1), True, 2.); forro(m, 'ombro', np.array(G), (.7, .7, .1), 5 * K, lambda t: t.cor(OUE).img)
SC, SE = V(*p(50, 1100, 128)), uni(V(.70, 0, .72)); SU = V(0, 1, 0); SL = np.cross(SU, SE); s_ = lambda h, r: (*(SC + SE * h * K), r * K, r * K)
m.tubo('ombro', [s_(h, r) for h, r in ((-6, 9), (-5.4, 10.6), (5.4, 10.6), (6, 9))], verm, 10, (0, 1, 0), True, tang=[tuple(SE)] * 4)
for h in (-7.4, 7.4): m.tubo('ombro', [s_(h + d, r) for d, r in ((-2, 13), (-1.2, 15.4), (1.2, 15.4), (2, 13))], ouro, 12, (0, 1, 0), True, tang=[tuple(SE)] * 4)
for s in (-1, 1):
    c = SC + SE * s * 9.5 * K; m.tubo('ombro', [(*(c + SE * s * d * K), r * K, r * K) for d, r in ((-.6, 11.4), (.3, 11.4))], preto, 12, (0, 1, 0), True, tang=[tuple(SE)] * 2)
    for g in (0, 60, 120): e = (SU * np.cos(np.radians(g)) + SL * np.sin(np.radians(g))) * 11.6 * K; fio(m, 'ombro', [c + SE * s * .8 * K - e, c + SE * s * 1.2 * K + e * .05, c + SE * s * .8 * K + e], 1.6 * K, ouro, True, 4) if s > 0 or g != 60 else None
    elip(m, 'ombro', c + SE * s * K, (4 * K,) * 3, ouro, True, 8)
# ---- lancador: duas varas, pano e lamina, presos no antebraco
mi = lambda a, b, f=.5: tuple(np.array(a, float) * (1 - f) + np.array(b, float) * f)
def vara(o, a, b, r=3.8, an=(.25, .75), f=ouro):
    m.tubo(o, [(*p(*a), r * K, r * K), (*p(*b), r * K, r * K)], f, 7, (0, .3, 1), True, .9)
    for k in an: anel_(o, mi(a, b, k), mi(a, b, k + .05), r + 1.8, f, 7, 2.4)
def cubo(o, c, r):
    elip(m, o, p(*c), (r * K,) * 3, preto, True, 7)
    for s in (-1, 1): elip(m, o, p(c[0] + s * r * .45, c[1] - s * r * .8, c[2]), (r * .5 * K,) * 3, ouro, True, 5)
J0, J1, A1, B1 = (82, 1111, 158), (88, 1100, 212), (127, 1137, 268), (113, 1118, 266); PT0 = (140, 1144, 304)
vara('lanca', J0, A1, 4.2, (.06, .42, .84)); vara('lanca', J1, B1, 3.6, (.45, .9)); vara('lanca', J0, J1, 3.4, (.5,)); cubo('lanca', J0, 8.4); cubo('lanca', J1, 6.4)
def pano(t): t.cor(RX); t.cor(RXE, (t.r > .74) | (abs((t.c * 3) % 1 - .5) > .46)); return t.img
G = [[p(*mi(mi(J0, A1, c), mi(J1, B1, c), r)) for c in (0, .33, .66, 1)] for r in (0, .35, .7, 1)]; chapa(m, 'lanca', G, 1.8 * K, pano, (.4, 0, 1), True, 1.5); forro(m, 'lanca', np.array(G), (.4, 0, 1), 2.8 * K, pano)
fio(m, 'lanca', [p(*q) for q in (mi(J1, (118, 1127, 262), .1), mi(J1, (118, 1127, 262), .5), (118, 1127, 262.5))], 2.6 * K, verm, True, 6); anel_('lanca', mi(J1, PT0, .42), mi(J1, PT0, .47), 5, verm, 8, 4)
def lam(t): t.cor(CR); t.cor(CRE, t.c > .5); t.cor(OU, t.r < .10); return t.img
LP = [(104, 1115, 238, 1.6), (112, 1121, 251, 6), (121, 1129, 266, 11), (131, 1137, 286, 7), (140, 1144, 306, .4)]; lamina(m, 'lanca', [(*p(*q[:3]), q[3] * K) for q in SV(LP, 1)], 5 * K, lam, (.75, 0, .66), 4 * K, True, 1.8)
# cordao vermelho do carretel ao lancador: acompanha os dois ossos
CO = SV([(58, 1104, 128), (66, 1106, 138), (74, 1109, 148), (82, 1111, 156)], 1); th = np.linspace(0, 2 * np.pi, 7); ce = uni(np.array(p(*CO[-1])) - np.array(p(*CO[0]))); cu = uni(np.cross(ce, V(0, 0, 1))); cv = np.cross(ce, cu); w = np.linspace(0, 1, len(CO))
couro(m, ['ombro_E', 'lanca_E'], np.array([[np.array(p(*q)) + (cu * np.cos(g) + cv * np.sin(g)) * 2.2 * K for g in th] for q in CO]), np.repeat(np.stack([1 - w, w], -1)[:, None], 7, 1), lambda t: t.cor(VM).img, 1., p(*CO[len(CO) // 2]))
# ---- cauda: tres membranas de pipa, em telhado, com vara no meio e nas beiras
no_bola(m, 'cauda1', p(0, 1114, 238), 10 * K, *_PT, (0, 0, -1), False, .9)
FO = ([(1114, 226), (1134, 203), (1164, 210), (1192, 238), (1209, 272)], [(1114, 236), (1138, 238), (1168, 250), (1194, 282), (1209, 320)], [(1112, 248), (1136, 266), (1160, 280), (1180, 306), (1190, 338)])
for i, L in enumerate(FO):
    Q = SV(L, 1); n = len(Q); ab = lambda k: (7 + 40 * np.sin(np.pi * min(1, (k + .4) / (n + .2))) ** .8) * (1, .94, .74)[i]
    def foi(t): t.cor(TU); t.cor(TUE, (abs(t.r - .5) > .30) | (t.c < .10)); return t.img
    f_ = lambda s, k: p(s * ab(k) * (1 if k < n - 1 else .1), Q[k][0], Q[k][1] + abs(s) ** 1.4 * ab(k) * .52 * (1 if k < n - 1 else .1))
    chapa(m, 'cauda1', [[f_(s, k) for k in range(n)] for s in (-1, -.5, 0, .5, 1)], 2 * K, foi, (0, 1, 0), False, 1.4); fio(m, 'cauda1', [p(0, X, Y - 1.5) for X, Y in Q], 3 * K, ouro, False, 6); elip(m, 'cauda1', p(0, *Q[-1]), (5.8 * K,) * 3, ouro, False, 9); fio(m, 'cauda1', [f_(1, k) for k in range(n)], 2.4 * K, ouro, True, 5); elip(m, 'cauda1', p(0, Q[n // 2][0], Q[n // 2][1] - 1.5), (4.6 * K,) * 3, ouro, False, 8)
no_bola(m, 'cauda2', p(0, 1191, 345), 6.4 * K, *_VM, (0, 0, -1), False, .9)
for s, c, d in ((-1, creme, 0), (1, verm, 6)): fio(m, 'cauda2', [p(0, 1191, 345), p(s * 4, 1192, 350), p(s * 6, 1193, 355 + d)], 1.7 * K, verm, False, 6); lamina(m, 'cauda2', [(*p(s * a, 1192 + e, Y + d), w * K) for a, Y, w, e in ((6, 353, .6, 0), (9, 369, 10, 3), (12, 391, .4, 7))], 4 * K, c, (.6, 0, -.8), 2 * K, False, 1.4)
# ---- cabeca de galo com bico que abre
LB = y_(98.6); Kr = rv.Cranio([rv.massa((0, y_(88), z_(1096)), (18.6 * K, 16 * K, 16 * K, 21 * K, 20 * K), 2.4), rv.massa((0, y_(95), z_(1076)), (8.6 * K, 7 * K, 8.4 * K, 20 * K, 22 * K), 1.8)], y_(95), LB, z_(1078), ceu=3 * K, solda=6); OV, KO = [], 62 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(LJ); t.cor(LJE, (t.n[..., 1] < -.5) | (X > 1108)); t.cor(CR, (X > 1074) & poli(X, Y, [(1077, 98), (1084, 93), (1096, 90), (1092, 95), (1103, 96), (1094, 100), (1098, 106), (1086, 103), (1080, 104)])); t.cor(RX, (Y < 84) & (X > 1080)); olho_solto(t, OV, KO, 'f6ce3a', '1c0c16'); q = X < 1074.5 + .25 * (Y - 92) - .12 * a; t.cor(AM, q); t.cor(AME, q & (t.n[..., 1] < -.2)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 1074)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1116, 1113, 1106, 1098, 1090, 1084, 1078, 1073, 1069, 1065, 1061, 1058)], 3.8); m.pecas[-1]['P'][0] = p(0, 1117, 88); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1082, 98))
def queixo(t): t.cor(AM); t.cor(AME, t.n[..., 1] < -.35); d = (t.u < .297) & (t.z < Kr.zl - 1.2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 4 * K) & (R.X(t.z) < 1074)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1079, 1075, 1071, 1067, 1063)], 2.4, fundo=2.6 * K)
m.tubo('cabeca', [(*p(0, X, Y), w * K, h * K) for X, Y, w, h in ((1066, 94, 6.4, 5), (1059, 95.4, 5, 4.6), (1054, 99, 3, 3), (1052, 105, 0, 0))], amar, 8, (0, 1, 0), livre=True, tampa=False, dens=1.4)
elip(m, 'queixo', p(6.4, 1078, 111), (4.2 * K, 8.8 * K, 4 * K), verm, True, 10)
# viseira dourada: V sobre a testa, bico para cima e disco no lado
def sobe(a, Y, h=2.): z = np.linspace(z_(1052), z_(1112), 400); r = np.array([max((v[1] if 0 else 0) for v in [(0, 0)]) for _ in z]) if 0 else None; ang = np.arctan2(a * K, y_(Y) - Kr.eixo); d = np.hypot(a * K, y_(Y) - Kr.eixo); ok = [zz for zz in z if Kr.raio(zz, np.array([ang]))[0] >= d]; zf = max(ok) if ok else z_(1090); return (a * K, y_(Y), zf + h * K)
VA = np.linspace(-17, 17, 13)
def vis(t): t.cor(OU); t.cor(OUE, (t.r > .74) | (abs(t.c - .5) < .02)); return t.img
chapa(m, 'cabeca', [[sobe(a, (76 - .06 * abs(a)) * (1 - r) + (94.5 - 1.05 * abs(a)) * r, 1.6 + 1.6 * np.sin(np.pi * r)) for a in VA] for r in (0, .35, .7, 1)], 3 * K, vis, (0, .3, 1), False, 1.8)
lamina(m, 'cabeca', [(*p(0, X, Y), w * K) for X, Y, w in ((1069, 88, 3.4), (1070, 78, 6.6), (1075, 67, 5), (1083, 52, .3))], 4 * K, lambda t: (t.cor(OU), t.cor(OUE, t.c > .5), t.img)[-1], (0, .3, 1), 5 * K, False, 1.7)
fio(m, 'cabeca', [p(*q) for q in SV([(15, 1080, 80), (19.4, 1092, 79), (19.4, 1104, 80), (14, 1114, 81), (0.01, 1118, 82)])], 3 * K, ouro, True, 6)
for h, r, f in ((-2, 8.6, ouro), (2.4, 5.6, folha_('f8d070', 'd89a2c'))): m.tubo('cabeca', [(*p(20 + h + d, 1106, 82), r * k * K, r * k * K) for d, k in ((-2.6, .9), (-1.6, 1), (1.6, 1), (2.6, .8))], ouro, 12, (0, 1, 0), True, tang=[(1, 0, 0)] * 4)
mc = lambda q, f, h=.6, v=2: mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, None, 7, 1.5, v)
for q in ([(12, 1104, 94, 8), (16, 1114, 102, 7), (17, 1122, 114, 0)], [(9, 1108, 100, 8), (13, 1116, 114, 7), (14, 1120, 130, 0)], [(0, 1112, 92, 8), (0, 1122, 102, 7), (0, 1129, 118, 0)], [(0, 1108, 106, 8), (0, 1118, 122, 7), (0, 1124, 138, 0)]): mc(q, lara, .5, 1)
# crista: aparece larga de frente e varrida para tras de lado
def cri(t): t.cor(VM); t.cor(VME, t.c > .5); return t.img
for q, o_, pr in (([(0, 1074, 78, 4), (0, 1080, 62, 9.4), (0, 1092, 46, 8), (0, 1112, 24, .3)], (0, .5, 1), False), ([(6, 1076, 78, 3), (13, 1084, 64, 7.4), (18, 1094, 56, 6.4), (26, 1108, 42, .3)], (-.3, .4, 1), True), ([(10, 1086, 78, 3), (22, 1092, 68, 6), (33, 1100, 70, 5.6), (41, 1110, 88, .3)], (-.2, .8, .7), True)): lamina(m, 'cabeca', [(*p(*x[:3]), x[3] * K) for x in SV(q, 1)], 5 * K, cri, o_, 3 * K, pr, 1.6)
for q in ([(0, 1080, 78, 6), (0, 1104, 58, 12), (0, 1138, 42, 10), (0, 1190, 35, .3)], [(0, 1092, 80, 6), (0, 1124, 62, 11), (0, 1160, 57, 9), (0, 1200, 73, .3)], [(0, 1104, 84, 6), (0, 1128, 72, 8), (0, 1148, 76, 6), (0, 1166, 92, .3)]): lamina(m, 'cabeca', [(*p(*x[:3]), x[3] * K) for x in SV(q, 1)], 6 * K, cri, (1, 0, 0), 2 * K, False, 1.4)
# ---- movimento: recolhe o braco e crava a lamina com o corpo todo
cs, fs = repouso(m); firme = lambda b=0.: dois(m, (cs[0] + .05 * b, cs[1], cs[2]), (fs[0] + .05 * b, fs[1], fs[2] + .05 * b)); ra = lambda f, a, b: float(np.clip((f - a) / b, 0, 1))
def crava(Z, pn):
    Z = {**Z, **firme()}
    def pose(pE, pD, t, q, bx, lv, cD, fD, cE, fE): c = {**pes(pE, pD), 'baixa': bx, 'leva': lv, 'quadril': (0, t * .4, 0), 'tronco': (q, t, 0), 'cabeca': (-q, -t * 1.3, 0)}; return mira(m, mira(m, c, 'D', cD, fD), 'E', cE, fE)
    arma = pose((.1, 0, .16, 0), (.16, 0, -.42, 12), -26, -4, .24, -.05, (.62, -.30, -.72), (.16, .10, .98), (.40, -.55, .70), (.30, .10, .95)); bate = pose((.1, 0, .56, 0), (.16, 0, -.62, 34), 34, 8, .36, .12, (.10, .04, 1.), (.02, .06, 1.), (.75, -.25, -.60), (.60, -.55, -.60))
    return cena((0, Z), (.24, arma), (.36, {**arma, 'baixa': .29}), (.45, bate, 'cai'), (.50, {**bate, 'leva': .14}), (.66, bate), (.84, {**Z, 'baixa': .12, 'leva': .04}), (1, Z))
anima_bipede(m, (cs, fs), 'garra', 'joelho', passo=24, cenas=dict(ataque=crava), troca=dict(espera=lambda f: firme(S(f)), andar=lambda f: firme(S(f, 2)), vitoria=lambda f: dois(m, (.80, .35 + .12 * S(f, 2), .10), (.62, .75 + .12 * S(f, 2), .10))), extra=dict(ataque=lambda f: {'cauda2': (22 * np.sin(np.pi * f), 0, 0)}, queda=lambda f: {'cauda1': (34 * ra(f, .12, .22), 0, 0), 'cauda2': (40 * ra(f, .12, .22), 0, 0)}), mexe={'saia': (2, 0, 2), 'cauda1': (3, 0, 0), 'cauda2': (6, 0, 4)}, tempos=dict(espera=2.4, ataque=1.2))
saia_segue(m, [], ['saia'], [], teto=40)
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 11.4 * K, y_(91), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.85, .3, 1))
MED = rv.medidas('galofuso', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(7 * K, 4), fim=round(z_(1076), 4), k=.08, teto=round(LB + 3 * K, 4), pintada=0), iris=[[255, 232, 120], [246, 200, 48], [186, 120, 16]], longe=5.); MED['olho'] = plano(OV, 20)
CARAS = rv.caras(dict(abre=1.05, bravo=1.2, pupila=.5, boca=0, sorriso=0), feliz=dict(boca=.3, bravo=.2), animado=dict(abre=1.3, boca=.7, bravo=.4), bravo=dict(boca=1., bravo=1.6), assustado=dict(abre=1.6, bravo=0, boca=.4), dormindo=dict(boca=0, arco=.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
