"""292 Esporilho, jovem: galo de briga com asas de armacao dourada (varas, cubos escuros, pano roxo, cordas vermelhas e laminas creme), crista em leque, saiote de penas, cauda de tres foices de pano em vara e pes de garra. O golpe e o chute com o esporao.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=855). Na frente e nas costas as duas asas sao iguais, e assim ficaram."""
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
_LJ, _VM, _RX, _CR, _AM, _OU, _PT, _TU = ('ea562c', 'b43a1a'), ('e4242c', 'a01420'), ('802c50', '561a36'), ('fee9cd', 'd6b090'), ('fcb82e', 'cc8416'), ('f2be54', 'ae7a24'), ('4c4c5a', '2e2e3a'), ('2ea8a4', '1c7672')
lara, verm, roxo, creme, amar, ouro, preto, turq = (dupla(*c) for c in (_LJ, _VM, _RX, _CR, _AM, _OU, _PT, _TU)); LJ, LJE, VM, VME, RX, RXE, CR, CRE, AM, AME, OU, OUE, PT, PTE, TU, TUE, TINTA = map(c1, (*_LJ, *_VM, *_RX, *_CR, *_AM, *_OU, *_PT, *_TU, '1c0c16')); fr_, fc = folha_(*_RX), folha_(*_CR)
R = Regua(.0036, 1090, 500); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Esporilho', (1024, 1024), 15000, min_tri=300)
S_, N_, W_, M_, V_ = (27, 1092, 232), (43, 1130, 203), (88, 1192, 246), (54, 1122, 278), (84, 1186, 282)
bipede(m, p(0, 1086, 322), p(0, 1078, 290), p(0, 1072, 206), p(*S_), p(*N_), p(*W_), p(24, 1086, 342), p(37, 1112, 403), p(53, 1108, 480))
m.osso('saia', 'quadril', p(22, 1072, 300), True); m.osso('cauda1', 'quadril', p(0, 1120, 338)); m.osso('cauda2', 'cauda1', p(0, 1200, 400))
zig = lambda v, h: h * abs((v % 1) * 2 - 1)
# ---- corpo e pescoco
TR = [(374, 1092, 1088, 0), (358, 1108, 1072, 17), (340, 1116, 1057, 26), (318, 1114, 1047, 29), (298, 1107, 1041, 27), (280, 1106, 1032, 29), (262, 1108, 1025, 33), (244, 1108, 1027, 33), (230, 1104, 1037, 29), (216, 1100, 1046, 22), (200, 1096, 1051, 18), (182, 1094, 1052, 17), (172, 1092, 1054, 15)]; fr, tr = rente_(TR, -1), rente_([(q[0], q[2], q[1], q[3]) for q in TR], 1)
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1072; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.4) | (X > 1090) & (a < 14) & (Y > 250)); q = Y < 232 + zig(t.u * 9, 12); t.cor(LJ, q); t.cor(LJE, q & ((X > 1082) & (a > 8) | (Y < 196) & f)); c = f & poli(a, Y, [(-1, 250), (8, 238), (16, 226), (20, 236), (34, 240), (28, 262), (33, 272), (20, 286), (21, 300), (10, 306), (11, 326), (-1, 346)]); t.cor(CR, c); t.cor(CRE, c & (abs(Y - 268 - (18 - a) * 1.0) < 1.1) & (a < 20)); return t.img
tronco_(m, R, TR, (322, 300), corpo_, 1.7)
sk = lambda a, Y, h=2.: p(a, fr(a, Y, h), Y)
PA = np.linspace(-32, 32, 17); topo = lambda a: np.interp(abs(a), (0, 14, 22, 32), (247, 229, 238, 243)); pe_ = lambda a: np.interp(abs(a), (0, 14, 20, 32), (299, 280, 282, 258))
def placa(t): a, Y = abs(t.x) / K, R.Y(t.y); t.cor(CR); t.cor(CRE, (abs(Y - (274 - 1.1 * a)) < 1.2) & (a < 17) | (abs(Y - (258 + .2 * a)) < 1.) & (a > 17)); return t.img
chapa(m, 'tronco', [[sk(a, topo(a) + (pe_(a) - topo(a)) * r, 1 + 3.4 * min(1, r * 3)) for a in PA] for r in (0, .33, .66, 1)], 3 * K, placa, (0, 0, 1), False, 1.7)
for L in ([(16, 1090, 206, 8), (22, 1104, 216, 8), (28, 1120, 226, 0)], [(6, 1096, 196, 9), (8, 1112, 212, 8), (8, 1126, 230, 0)], [(20, 1060, 218, 8), (28, 1058, 230, 7), (32, 1056, 244, 0)]): mecha(m, 'tronco', R, [(a * K, X, Y, r) for a, X, Y, r in L], lara, .5, True, 6, 1.2, 1)
# ---- saiote
for L in ([(10, 1050, 298, 10), (22, 1038, 328, 16), (28, 1032, 362, 0)], [(20, 1056, 300, 12), (37, 1048, 336, 19), (45, 1042, 384, 0)], [(26, 1072, 300, 12), (47, 1072, 338, 20), (55, 1066, 392, 0)], [(24, 1090, 302, 12), (44, 1098, 338, 19), (50, 1108, 386, 0)], [(12, 1102, 304, 12), (22, 1118, 338, 17), (24, 1128, 378, 0)], [(22, 1058, 290, 9), (50, 1052, 310, 15), (68, 1052, 344, 0)], [(24, 1084, 290, 9), (48, 1092, 306, 14), (62, 1104, 334, 0)], [(10, 1102, 290, 9), (18, 1122, 298, 11), (22, 1144, 316, 0)]):
    a, X = L[1][0], L[1][1]; petala(m, p, K, 'saia', L, fr_, (a / 40, .35, (1076 - X) / 40), True, 4, 7, 1.4)
# ---- pernas e pes de garra
def per(t): Y = R.Y(t.y); t.cor(AM); t.cor(AME, volta(t, 225) > .3); q = Y < 390 + zig(t.u * 4, 14); t.cor(RX, q); t.cor(RXE, q & (volta(t, 225) > .3)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((20, 1086, 336, 18, 24), (30, 1089, 360, 21, 26), (34, 1100, 384, 16, 18), (37, 1114, 404, 10, 11.5), (42, 1114, 428, 7.4, 8.4), (48, 1111, 455, 7.4, 8.4), (53, 1108, 476, 9, 10), (54, 1107, 488, 10, 11))], (402, 478), per, 1.7, 11)
for dx, dz, g in ((-.66, .75, .92), (.06, 1., 1.12), (.80, .60, .92), (.05, -1., .74)):
    d = uni(V(dx, 0, dz)); c = V(*p(54, 1106, 489)); q = lambda s, h, r: (*(c + d * s * g * K + V(0, h * K, 0)), r * K, r * K); m.tubo('pe', [q(2, 1, 9), q(16, 2, 9.4), q(28, .4, 8.6), q(38, 0, 9.4), q(45, -2, 7.4)], amar, 8, (0, 1, 0), True, 1.2); m.tubo('pe', [q(40, 1.4, 6.6), q(50, 3, 6.4), q(60, 0, 4.6), q(68, -10.6, 0)], preto, 7, (0, 1, 0), True, 1.2, tampa=False)
# ---- asa de armacao
mi = lambda a, b, f=.5: tuple(np.array(a, float) * (1 - f) + np.array(b, float) * f)
def vara(o, a, b, r=3.8, an=(.25, .75), f=ouro):
    m.tubo(o, [(*p(*a), r * K, r * K), (*p(*b), r * K, r * K)], f, 8, (0, .3, 1), True, .9)
    for k in an: q = mi(a, b, k); anel_(o, q, mi(a, b, k + .05), r + 1.8, f, 8, 2.4)
def cubo(o, c, r): m.tubo(o, [(*p(c[0], c[1], c[2] + h * r), q * r * K, q * r * K) for h, q in ((-.9, .6), (-.6, 1), (.6, 1), (.9, .6))], preto, 6, (0, 0, 1), True, tang=[(0, -1, 0)] * 4); elip(m, o, p(c[0] + r * .35, c[1] - r * .85, c[2]), (r * .46 * K, r * .46 * K, r * .3 * K), ouro, True, 8); elip(m, o, p(c[0] - r * .1, c[1] + r * .85, c[2]), (r * .46 * K, r * .46 * K, r * .3 * K), ouro, True, 8)
def pano(t): t.cor(RX); t.cor(RXE, (t.r > .70) | (abs((t.c * 4) % 1 - .5) > .47)); return t.img
G = [[p(*q) for q in L] for L in ([S_, mi(S_, N_), N_], [mi(S_, M_, .35), mi(mi(S_, N_), M_, .35), mi(N_, M_, .35)], [mi(S_, M_, .7), mi(mi(S_, N_), M_, .7), mi(N_, M_, .7)], [mi(S_, M_, .97), M_, mi(M_, N_, .03)])]; chapa(m, 'braco', G, 1.8 * K, pano, (.4, 0, 1), True, 1.4); forro(m, 'braco', np.array(G), (.4, 0, 1), 2.8 * K, pano)
T_, B_ = [mi(N_, W_, f) for f in (0, .33, .67, 1)], [mi(M_, V_, f) for f in (0, .33, .67, 1)]; B2 = [(q[0], q[1] + 2, q[2] + (8 if i in (1, 3) else 0)) for i, q in enumerate(B_)]
G = [[p(*mi(t_, b_, r)) for t_, b_ in zip(T_, B2)] for r in (0, .35, .7, 1)]; chapa(m, 'antebraco', G, 1.8 * K, pano, (.4, 0, 1), True, 1.6); forro(m, 'antebraco', np.array(G), (.4, 0, 1), 2.8 * K, pano)
m.tubo('braco', [(*p(14, 1080, 236), 14 * K, 17 * K), (*p(24, 1088, 236), 12 * K, 14 * K), (*p(34, 1098, 240), 8 * K, 10 * K), (*p(44, 1108, 248), 0, 0)], roxo, 9, (0, 0, 1), True, 1.2, tampa=False)
vara('braco', S_, N_, 3.8, (.5,)); vara('braco', S_, M_, 3.6, (.5,)); vara('antebraco', N_, W_, 4.2, (.22, .5, .84)); vara('antebraco', M_, V_, 3.8, (.3, .7, .95)); fio(m, 'antebraco', [p(*q) for q in (mi(S_, W_, .34), mi(S_, W_, .6), (mi(S_, W_, .98)[0], mi(S_, W_, .98)[1], mi(S_, W_, .98)[2] + .5))], 1.9 * K, verm, True, 6)
cubo('braco', S_, 8.6); cubo('antebraco', N_, 8.4); cubo('antebraco', M_, 7); m.tubo('mao', [(*p(a, X, Y), w * K, w * .62 * K) for a, X, Y, w in ((88, 1186, 246, 3), (89, 1200, 250, 7.6), (91, 1218, 256, 8.6), (94, 1244, 267, 5), (96, 1268, 278, 0))], lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 1] < -.1), t.img)[-1], 6, (0, 1, 0), True, 1.4, tampa=False)
anel_('mao', W_, (92, 1202, 251), 6.6, verm, 9, 5)
for L, w in (([W_, (103, 1204, 282), (117, 1216, 338)], 10), ([(84, 1186, 250), (90, 1194, 292), (97, 1200, 350)], 10), ([(78, 1178, 256), (77, 1182, 294), (78, 1186, 344)], 9)):
    Q = [(*L[0], w * .45), (*mi(L[0], L[1], .5), w), (*L[1], w * 1.05), (*mi(L[1], L[2], .5), w * .72), (*L[2], .4)]; lamina(m, 'mao', [(*p(*q[:3]), q[3] * K) for q in Q], 4 * K, fc, (.55, 0, 1), 3 * K, True, 1.5)
fio(m, 'tronco', [p(29, 1046, 246), p(33, 1062, 240), p(30, 1084, 232)], 2.4 * K, verm, True, 6); anel_('tronco', (28, 1044, 247), (30, 1050, 245), 4.4, ouro, 8, 3)
# ---- cauda: tres foices em telhado, vara no meio
no_bola(m, 'cauda1', p(0, 1120, 338), 10 * K, *_PT, (0, 0, -1), False, .9)
FO = ([(1122, 336), (1142, 306), (1172, 290), (1204, 304), (1228, 340)], [(1124, 341), (1150, 326), (1180, 325), (1206, 346), (1218, 382)], [(1126, 346), (1152, 347), (1176, 357), (1193, 380), (1200, 402)])
for i, L in enumerate(FO):
    Q = SV(L, 2); n = len(Q); ab = lambda k: (9 + 30 * np.sin(np.pi * min(1, (k + .5) / (n + .5))) ** .8) * (1 - .12 * i)
    def foi(t): c = t.c; z = .44 + .10 * abs(((t.r * 2) % 1) * 2 - 1); t.cor(RX); t.cor(RXE, abs(t.r - .5) > .38); t.cor(TU, c > z); t.cor(TUE, (c > z) & (abs(t.r - .5) > .38)); return t.img
    G = [[p(s * ab(k) * (1 if k < n - 1 else .1), X, Y + abs(s) ** 1.4 * ab(k) * .62 * (1 if k < n - 1 else .1)) for k, (X, Y) in enumerate(Q)] for s in (-1, -.5, 0, .5, 1)]; chapa(m, 'cauda1', G, 2 * K, foi, (0, 1, 0), False, 1.5); fio(m, 'cauda1', [p(0, X, Y - 1.5) for X, Y in Q], 3 * K, ouro, False, 7); elip(m, 'cauda1', p(0, *Q[-1]), (5.4 * K,) * 3, ouro, False, 9)
no_bola(m, 'cauda2', p(0, 1201, 410), 6.4 * K, *_VM, (0, 0, -1), False, .9)
for s, c, d in ((-1, creme, 0), (1, verm, 8)): fio(m, 'cauda2', [p(0, 1201, 410), p(s * 4, 1203, 418), p(s * 7, 1205, 426 + d)], 1.7 * K, verm, False, 6); lamina(m, 'cauda2', [(*p(s * a, 1205 + e, Y + d), w * K) for a, Y, w, e in ((7, 424, .6, 0), (11, 440, 8, 2), (15, 462, .4, 4))], 4 * K, c, (.7, 0, -.7), 2 * K, False, 1.4)
# ---- cabeca
OV, KO = [], 62 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(LJ); t.cor(LJE, (t.n[..., 1] < -.45) | (X > 1080) & (Y > 172)); t.cor(CR, (X > 1046) & poli(X, Y, [(1052, 171), (1061, 163), (1074, 156), (1072, 163), (1084, 163), (1076, 169), (1082, 175), (1070, 174), (1065, 182), (1059, 175)])); t.cor(RX, (X < 1066) & (a > 4) & poli(a, Y, [(4, 160), (9, 151), (24, 141), (26, 152), (24, 163), (16, 166), (8, 165)])); olho_solto(t, OV, KO, 'f4b41c', '1c0c16'); return t.img
cranio(m, R, [(136, 1074, 1062, 0), (140, 1086, 1049, 13), (149, 1093, 1041, 20), (159, 1095, 1038, 23), (169, 1093, 1039, 22), (179, 1089, 1045, 18.5), (189, 1082, 1052, 12), (195, 1068, 1064, 0)], cara, 3.8)
mc = lambda q, f, h=.6, par_=None, v=2: mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, par_, 7, 1.6, v)
def bico(t): t.cor(AM); t.cor(AME, t.n[..., 1] < -.2); return t.img
mecha(m, 'cabeca', R, [(0, 1046, 163, 10), (0, 1034, 165, 8.6), (0, 1024, 171, 5.4), (0, 1019, 182, 0)], bico, .85, False, 8, 2., 2); mecha(m, 'cabeca', R, [(0, 1046, 174, 6.4), (0, 1036, 176, 5), (0, 1028, 179, 0)], bico, .8, False, 7, 1.6, 1)
for X, Y, r in ((1040, 189, 1.),): elip(m, 'cabeca', p(7, X, Y), (6.4 * K, 11 * K, 5.4 * K), verm, True, 10)
lamina(m, 'cabeca', [(*p(a, X, Y), w * K) for a, X, Y, w in ((3, 1036, 159, 1.6), (12, 1037, 151, 3), (22, 1045, 144, 2.8), (31, 1058, 137, .3))], 3 * K, folha_('4a1c3c', '321028'), (.3, .5, 1), 1.4 * K, True, 1.6)
for q in ([(12, 1084, 148, 8), (17, 1096, 152, 7), (19, 1110, 162, 0)], [(14, 1086, 162, 9), (18, 1100, 170, 8), (19, 1116, 184, 0)], [(13, 1086, 176, 9), (17, 1098, 188, 8), (18, 1110, 206, 0)], [(0, 1088, 146, 9), (0, 1102, 150, 8), (0, 1120, 162, 0)], [(0, 1090, 164, 9), (0, 1106, 174, 8), (0, 1120, 192, 0)]): mc(q, lara, .5, None, 1)
# crista em leque: aparece larga de frente e comprida de lado
def cri(t): t.cor(VM); t.cor(VME, t.c > .5); return t.img
for q, o_, pr in (([(0, 1036, 160, 3), (0, 1042, 128, 14), (0, 1056, 104, 13), (0, 1074, 74, .4)], (0, .5, 1), False), ([(5, 1040, 156, 3), (17, 1050, 130, 11), (26, 1062, 114, 10), (35, 1080, 94, .4)], (-.3, .4, 1), True), ([(10, 1046, 150, 3), (25, 1064, 137, 9), (34, 1080, 131, 8), (44, 1104, 122, .4)], (-.4, .7, 1), True)): lamina(m, 'cabeca', [(*p(*x[:3]), x[3] * K) for x in q], 6 * K, cri, o_, 3 * K, pr, 1.7)
for q in ([(0, 1050, 146, 6), (0, 1070, 120, 17), (0, 1088, 100, 16), (0, 1112, 78, .4)], [(0, 1062, 142, 6), (0, 1090, 124, 16), (0, 1112, 110, 14), (0, 1138, 92, .4)], [(0, 1072, 140, 6), (0, 1100, 134, 11), (0, 1124, 132, 10), (0, 1152, 134, .4)]): lamina(m, 'cabeca', [(*p(*x[:3]), x[3] * K) for x in q], 6 * K, cri, (1, 0, 0), 2 * K, False, 1.5); G_ = m.pecas[-1]
# ---- movimento: guarda alta, chute com o esporao
cs, fs = repouso(m); firme = lambda b=0.: dois(m, (cs[0], cs[1] + .06 * b, cs[2]), (fs[0] + .05 * b, fs[1], fs[2])); ra = lambda f, a, b: float(np.clip((f - a) / b, 0, 1))
anima_bipede(m, (cs, fs), 'chute', 'frente', passo=24, chute=84, troca=dict(espera=lambda f: firme(S(f)), andar=lambda f: firme(S(f, 2)), vitoria=lambda f: dois(m, (.75, .60 + .15 * S(f, 2), -.20), (.90, -.10 + .30 * S(f, 2), -.10))), extra=dict(espera=lambda f: {'cauda2': (8, 0, 0)}, andar=lambda f: {'cauda2': (24, 0, 0)}, dano=lambda f: {'cauda2': (34 * np.sin(np.pi * f), 0, 0)}, ataque=lambda f: {'cauda2': (26 * np.sin(np.pi * f), 0, 0)}, vitoria=lambda f: {'cauda2': (24, 0, 0)}, queda=lambda f: {'cauda1': (24 * ra(f, .1, .2), 0, 0), 'cauda2': (30 * ra(f, .1, .2), 0, 0)}), mexe={'saia': (2, 0, 3), 'cauda1': (3, 0, 0)}, tempos=dict(espera=2.2))
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 16 * K, float(R.p(0, 0, 158)[1]), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .3, 1))
MED = rv.medidas('esporilho', OV[0], OV[1], KO, iris=[[255, 220, 90], [246, 182, 30], [180, 104, 12]], longe=4.2); MED['olho'] = plano(OV, 20)
CARAS = rv.caras(dict(abre=1.15, bravo=1., pupila=.5, boca=0, sorriso=0), bravo=dict(bravo=1.5), animado=dict(abre=1.4, bravo=.4), assustado=dict(abre=1.7, bravo=0, pupila=.35), dormindo=dict(arco=.3))
for c_ in CARAS.values(): c_['boca'] = 0      # bico fechado
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
