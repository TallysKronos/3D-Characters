"""290 Entreflor, especial: fera creme de tres cabecas. A do meio tem flor na testa; os bracos acabam em cabecas de boca aberta (lebre azul de um lado, tigre dentes-de-sabre do outro), cada uma com um chicote de corda. Asas de pano com flor de cerejeira em vara dourada, faixas cruzadas com no e guizo e guirlanda de lacos no quadril.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=823). A boca do meio e so um traco."""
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
def patao(osso, a, X0, X1, topo, w, cor, dedo, D=(-1, 0, 1)):
    """Pata grossa: calcanhar em X0, ponta em X1, dedos redondos de outra cor."""
    H = (0, 1, 0); L = X0 - X1; h = R.Y0 - topo; q = lambda a, f, y: p(a, X0 - L * f, R.Y0 - y); m.tubo(osso, [(*q(a, 0, h * .46), w * .68 * K, h * .44 * K), (*q(a, .24, h * .53), w * .93 * K, h * .53 * K), (*q(a, .54, h * .50), w * .96 * K, h * .50 * K), (*q(a, .76, h * .40), w * .85 * K, h * .38 * K)], cor, 12, H, True)
    for d in D: elip(m, osso, q(a + d * w * 1.28 / len(D) * 1.5, .74 - .04 * abs(d), h * .45), (w * 1.13 / len(D) * K, h * .45 * K, L * .27 * K), dedo, True, 10)
def flor(u, v, r):
    """Flor de cinco petalas com entalhe na ponta (v cresce para baixo)."""
    d, g = np.hypot(u, v), np.arctan2(u, -v); k = abs(np.cos(2.5 * g)); return (d < r * (.30 + .70 * k ** .55)) & ~((k > .975) & (d > r * .84)) & (d > r * .07)
SV = lambda L, n=2: suave(np.array(L, float), n)
_CR, _TU, _RS, _OU, _MR = ('fef2e4', 'e4c2ac'), ('12a8b0', '0b7480'), ('fa4268', 'b8123f'), ('f8c420', 'c08a10'), ('6c5654', '4a3a3a')
creme, turq, rosa, ouro, marr = (dupla(*c) for c in (_CR, _TU, _RS, _OU, _MR)); CR, CRE, TU, TUE, RS, RSE, OU, OUE, MR, MRE, TINTA, BOCA = map(c1, (*_CR, *_TU, *_RS, *_OU, *_MR, '241a1e', '5a3a3c')); ros2 = dupla('fb8aa2', 'd85c7c'); dente = dupla('fffaf2', 'dccabc')
R = Regua(.0056, 1108, 455); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Entreflor', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1108, 330), p(0, 1108, 298), p(0, 1104, 222), p(36, 1108, 256), p(82, 1105, 272), p(112, 1104, 264), p(30, 1108, 334), p(50, 1106, 388), p(66, 1110, 430))
m.osso('asa', 'tronco', p(40, 1118, 238), True); m.osso('boca', 'mao', p(120, 1104, 276), True); m.osso('corda1', 'mao', p(127, 1104, 283), True); m.osso('corda2', 'corda1', p(150, 1100, 338), True); m.osso('guirlanda', 'quadril', p(29, 1084, 315)); m.osso('cauda1', 'quadril', p(0, 1128, 326))
# ---- corpo
TR = [(364, 1110, 1104, 0), (352, 1122, 1092, 14), (336, 1130, 1084, 26), (318, 1129, 1083, 29), (300, 1126, 1086, 24), (282, 1128, 1082, 29), (264, 1132, 1078, 38), (248, 1132, 1079, 41), (236, 1127, 1085, 35), (224, 1119, 1088, 23), (210, 1113, 1087, 17), (196, 1110, 1086, 14)]; fr, tr = rente_(TR, -1), rente_([(q[0], q[2], q[1], q[3]) for q in TR], 1)
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.4) & (Y < 320) | (a > 21) & (Y > 280) & (Y < 306)); t.cor(TU, (X < 1108) & risco(a, Y, [(17, 212, .6), (13, 226, 3), (4, 246, .6)])); return t.img
tronco_(m, R, TR, (326, 300), pele, 1.5)
def faixa(L, cor, dens=1.4): Q = SV(L, 2); chapa(m, 'tronco', [[p(a + s * w, fr(a + s * w, Y, 5 if s == 0 else 3.6), Y + s * w * .35 * d) for a, Y, w, d in Q] for s in (-1, 0, 1)], 2.4 * K, cor, (0, 0, 1), False, dens)
faixa([(35, 239, 6, -1), (22, 252, 10, -1), (5, 266, 7, -1), (-11, 283, 7, -1), (-17, 302, 5, -1), (-12, 318, .6, -1)], rosa); faixa([(-35, 239, 6, 1), (-22, 252, 10, 1), (-5, 266, 7, 1), (12, 284, 5, 1), (16, 302, 3.6, 1), (10, 322, .6, 1)], turq)
# ---- cordoes dourados, no e guizo
bol = lambda o, q, r, par=True, f=ouro: elip(m, o, q, (r * K,) * 3, f, par, 10)
bol('tronco', p(39, 1112, 237), 7); bol('quadril', p(29, 1085, 315), 6.4); fio(m, 'tronco', [p(a, fr(min(a, 34), Y, 5) if Y > 244 else X, Y) for a, X, Y in SV([(38, 1104, 239), (33, 1084, 250), (29, 1084, 270), (26, 1084, 292), (28, 1084, 313)])], 3.1 * K, ouro, True, 7); fio(m, 'tronco', [p(*q) for q in SV([(38, 1118, 239), (30, 1135, 254), (17, 1135, 276), (3, 1130, 298)])], 3 * K, ouro, True, 7); bol('tronco', p(0, 1130, 299), 5.6, False)
for s in (-1, 1): fio(m, 'tronco', [p(s * (8 + 9 * np.cos(g)), fr(0, 268, 5 + s * 1.6 * np.sin(g)), 266 + 6.6 * np.sin(g)) for g in np.linspace(0, 2 * np.pi, 13)], 2.7 * K, ouro, False, 7, True)
elip(m, 'tronco', p(0, fr(0, 288, 7), 288), (9 * K, 9.4 * K, 8 * K), lambda t: (t.cor(OU), t.cor(OUE, abs(R.Y(t.y) - 286) < 1), t.cor(TINTA, (np.hypot(t.x / K, R.Y(t.y) - 289) < 2.4) | (abs(t.x) < 1. * K) & (R.Y(t.y) > 289)), t.img)[-1], False, 12)
# ---- pernas, manchas e patas
PL = [(22, 1108, 326, 18, 26), (40, 1106, 346, 27, 31), (49, 1102, 368, 27, 29), (50, 1106, 389, 19, 21), (55, 1112, 407, 13, 15), (62, 1112, 424, 12.5, 14), (67, 1108, 438, 15, 16)]
def per(t): Y = R.Y(t.y); t.cor(CR); t.cor(CRE, (volta(t, 235) > .5) & (Y > 340)); q = Y > 414 - 12 * abs(((t.u * 4) % 1) * 2 - 1); t.cor(MR, q); t.cor(MRE, q & (volta(t, 235) > .4)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in PL], (389, 428), per, 1.5, 13)
def mancha(o, s, L, cor):
    Q = np.array(PL, float); at = lambda Y: [np.interp(Y, SQ[:, 2], SQ[:, i]) for i in (0, 1, 3, 4)]; SQ = suave(Q, 2); G = []
    for Y, g0, g1 in SV(L, 2): a, X, u, v = at(Y); G.append([p(s * (a + (u + e) * np.sin(g)), X - (v + e) * np.cos(g), Y) for g, e in zip(np.radians(np.linspace(g0, g1, 4)), (.5, 1.2, 1.2, .5))])
    chapa(m, o, G, 1.6 * K, cor, (s, 0, 1), False, 1.4)
for s, c, l in ((-1, turq, '_D'), (1, rosa, '_E')): mancha('coxa' + l, s, [(334, 20, 24), (348, 28, 62), (364, 40, 80), (378, 52, 74), (387, 60, 64)], c); mancha('canela' + l, s, [(390, 6, 10), (398, 10, 52), (408, 24, 58), (418, 60, 64)], c)
patao('pe', 71, 1124, 1056, 429, 30, marr, marr)
# ---- bracos que viram pescoco
def braco_(L, pinta):
    Q = SV(L, 2); P = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); n = 13; G = []; h = Q[:, 0]
    for c, t, q in zip(P, T, Q): f = uni(V(0, 0, 1) - t * t[2]); u = np.cross(f, t); G.append([c + (u * q[3] * np.cos(g) + f * q[4] * np.sin(g)) * K for g in np.linspace(0, 2 * np.pi, n)])
    a, b = degrau(h, 72, 92), degrau(h, 104, 114); couro(m, ['braco_E', 'antebraco_E', 'mao_E'], np.array(G), np.repeat(np.stack([1 - a, a - b, b], -1)[:, None], n, 1), pinta, 1.5, tuple(P[len(P) // 2]))
def bra(t): a, Y = abs(t.x) / K, R.Y(t.y); t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.35)); t.cor(RS, poli(a, Y, [(76, 272), (90, 262), (102, 262), (90, 274)])); t.cor(RS, risco(a, Y, [(40, 246, .5), (52, 247, 3), (62, 254, .5)])); return t.img
braco_([(20, 1108, 254, 15, 18), (38, 1108, 256, 18, 19), (58, 1107, 265, 16.5, 17), (80, 1105, 274, 21, 18), (98, 1104, 268, 18, 17), (114, 1104, 262, 17, 16)], bra)
# ---- cabecas dos bracos: s = lado, focinho para fora
def cab(s, tigre):
    L = 'E' if s > 0 else 'D'; o, b = 'mao_' + L, 'boca_' + L; q = lambda a, z, Y: p(s * a, 1104 - z, Y); tx = lambda t: s * t.x / K; tz = lambda t: abs(1104 - R.X(t.z)); tg = (s, 0, 0)
    def cara_(t):
        a, Y, z = tx(t), R.Y(t.y), tz(t); t.cor(CR); f = t.n[..., 1]
        if tigre: t.cor(RS, poli(a, Y, [(112, 254), (122, 250), (130, 254), (121, 258)]) & (z > 8)); t.cor(RS, (f > .5) & flor(a - 139, (z - 0) * 1.2, 8)); t.cor(CRE, (a < 118) & (Y > 268))
        else: t.cor(TU, (f > .25) & (a > 116) & (a < 146) & (z < 12)); t.cor(TU, risco(a, Y, [(124, 254, 1), (116, 262, 4), (104, 276, .6)])); t.cor(CRE, (a < 116) & (Y > 272))
        E = [(130, 251), (138, 251.4), (146, 256), (139, 257.4), (133, 255.6)]; t.cor(TINTA, (z > 6) & poli(a, Y, [(124, 247), (138, 248.6), (149, 257), (139, 259.4), (131, 257)])); t.cor(c1('fffaf2'), (z > 6) & poli(a, Y, E)); t.cor(c1('d8203e' if tigre else '1c8ec8'), (z > 6) & (np.hypot(a - 139, Y - 254.2) < 3.3) & poli(a, Y, E)); t.cor(TINTA, (z > 6) & (np.hypot(a - 139.4, Y - 254.2) < 1.4))
        t.cor(BOCA, (f < -.55) & (a > 121) & (a < 158)); t.cor(TINTA, (a > 153) & risco(a, Y, [(152, 268, .7), (160, 266, .7)])); return t.img
    k = 1. if tigre else .92; m.tubo(o, [(*q(a, 0, Y), rz * k * K, ry * k * K) for a, Y, ry, rz in ((103, 263, 16, 15), (112, 260, 20, 18), (124, 256, 21, 20), (136, 255, 18, 18), (146, 258, 13.5, 13), (155, 260.5, 11, 11), (161, 262, 7, 7.4), (163, 262.5, 0, 0))], cara_, 14, (0, 1, 0), livre=True, tampa=False, dens=2.6, tang=[tg] * 8)
    def jaw(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); t.cor(BOCA, t.n[..., 1] > .42); t.cor(c1('d86a78'), (t.n[..., 1] > .42) & (tz(t) < 4.4) & (tx(t) > 122)); return t.img
    d = uni(V(s * .76, -.65, 0)); m.tubo(b, [(*q(a, 0, Y), rz * K, ry * K) for a, Y, ry, rz in ((108, 270, 10, 14), (117, 279, 9, 13), (127, 288, 7, 10), (137, 296.5, 6, 7.6), (143, 301.5, 4.6, 5.4), (146.5, 304, 0, 0))], jaw, 10, (0, 1, 0), livre=True, tampa=False, dens=1.8, tang=[tuple(d)] * 6)
    elip(m, o, q(121, 0, 275), (9 * K, 9 * K, 11 * K), lambda t: t.cor(BOCA).img, False, 8); elip(m, o, q(160, 0, 257.5), (4.6 * K, 4 * K, 5 * K), lambda t: t.cor(c1('5a4444')).img, False, 8)
    for z in (-1, 1):
        for a0, Y0, a1, Y1, r in (((151, 267, 146, 303, 3.6),) if tigre else ((153, 267, 151.5, 279, 2.4), (146, 268, 144, 276, 2.))): m.tubo(o, [(*q(a0, z * 7, Y0), r * K, r * K), (*q((a0 + a1) / 2 + 1.6, z * 7.4, (Y0 + Y1) / 2), r * .8 * K, r * .8 * K), (*q(a1, z * 7, Y1), 0, 0)], dente, 7, (0, 0, 1), livre=True, tampa=False)
        m.tubo(b, [(*q(141, z * 4, 297), 1.9 * K, 1.9 * K), (*q(144, z * 4.4, 288), 0, 0)], dente, 6, (0, 0, 1), livre=True, tampa=False)
        if tigre: lamina(m, o, [(*q(*x[:3]), x[3] * K) for x in ((131, z * 11, 246, 8), (122, z * 15, 236, 7), (111, z * 18, 225, .4))], 4 * K, lambda t: (t.cor(MR), t.cor(RS, (abs(t.c - .5) < .22) & (t.r < .72)), t.img)[-1], (s * .7, 0, z), 2 * K, False, 1.6)
        else:
            lamina(m, o, [(*q(a, zz * z, Y), w * K) for a, zz, Y, w in SV([(127, 9, 246, 3), (114, 14, 239, 8), (98, 18, 233, 7), (80, 20, 231, .4)] if z > 0 else [(128, 8, 244, 3), (118, 12, 232, 8), (107, 15, 222, 7), (95, 17, 211, .4)], 2)], 4 * K, lambda t: (t.cor(CR), t.cor(TU, (abs(t.c - .5) < .28)), t.img)[-1], (0, .3, z), 2 * K, False, 1.6); elip(m, o, q(128, z * 10, 245), (4.8 * K,) * 3, ouro, False, 9)
        for x in (((118, 12, 254, 9), (106, 19, 256, 7), (92, 22, 252, 0)), ((117, 13, 266, 9), (104, 20, 272, 7), (90, 22, 276, 0))) if tigre else (((114, 12, 268, 7), (102, 17, 276, 6), (90, 18, 284, 0)),): Q = SV(x, 2); m.tubo(o, [(*q(a, z * zz, Y), max(0, w) * K, max(0, w) * .5 * K) for a, zz, Y, w in Q[:-1]] + [(*q(x[-1][0], z * x[-1][1], x[-1][2]), 0, 0)], creme, 6, (0, 1, 0), livre=True, tampa=False)
    c = (rosa, RS, RSE) if tigre else (turq, TU, TUE); ax = uni(V(s * .8, -.55, 0)); cc = V(*q(127, 0, 283)); m.tubo(o, [(*(cc + ax * h * K), r * K, r * K) for h, r in ((-3, 5), (-2, 7), (2.4, 7), (3.4, 5))], ouro, 10, (0, 0, 1), livre=True, tang=[tuple(ax)] * 4)
    CQ = SV([(124, 1104, 281), (138, 1102, 287), (151, 1098, 306), (149, 1094, 332), (128, 1092, 352), (106, 1092, 368), (104, 1092, 386), (124, 1092, 402), (140, 1092, 418), (137, 1092, 438)], 3); i = 9
    lis = lambda n_: lambda t: (t.cor(OU), t.cor(c[1], (t.v * n_ + t.u) % 1 < .5), t.img)[-1]
    fio(m, 'corda1_' + L, [p(s * a, X, Y) for a, X, Y in CQ[:i + 1]], 2.9 * K, lis(9), False, 7); fio(m, 'corda2_' + L, [p(s * a, X, Y) for a, X, Y in CQ[i:]], np.linspace(2.9, .7, len(CQ) - i) * K, lis(14), False, 7)
cab(1, True); cab(-1, False)
# ---- asas de pano
AR = [(23, 1100, 111), (52, 1122, 115), (85, 1145, 128), (118, 1168, 154), (139, 1180, 184), (145, 1182, 208), (137, 1173, 227), (118, 1158, 243)]; IN = [(24, 1101, 113), (47, 1114, 138), (65, 1127, 164), (74, 1137, 188), (73, 1138, 207), (62, 1132, 221), (50, 1124, 231), (41, 1118, 239)]
def asa(t):
    a, Y = abs(t.x) / K, R.Y(t.y); t.cor(TU); t.cor(CR, poli(a, Y, [(24, 113), (39, 127), (82, 145), (120, 163), (149, 188), (126, 173), (101, 166), (76, 171), (60, 178), (38, 146)])); q = poli(a, Y, [(80, 184), (92, 172), (114, 166), (134, 171), (152, 183), (152, 262), (30, 262), (30, 232), (58, 226), (76, 206)]); t.cor(RS, q); t.cor(RSE, q & (Y > np.interp(a, (40, 60, 89, 126, 146), (234, 231, 226, 214, 194)))); t.cor(CR, flor(a - 112, Y - 190, 18)); return t.img
a_, b_ = SV(AR, 2), SV(IN, 2); n = len(a_); G = [[p(*(u * (1 - r) + v * r + np.array([0, 9 * np.sin(np.pi * r) * np.sin(np.pi * i / (n - 1)), -9 * np.sin(np.pi * r) * max(0, i / (n - 1) - .7) / .3]))) for i, (u, v) in enumerate(zip(a_, b_))] for r in (0, .25, .5, .75, 1)]
chapa(m, 'asa', G, 2 * K, asa, (0, 0, 1), True, 2.2); forro(m, 'asa', np.array(G), (0, 0, 1), 3 * K, asa); fio(m, 'asa', [p(*q) for q in a_[:-2]], np.linspace(4.2, 3.2, n - 2) * K, ouro, True, 7); bol('asa', p(23, 1099, 111), 7.4)
for i in (3, 7, 10): anel_('asa', a_[i], a_[i + 1], 5.4, ouro, 8, 2.4)
# ---- guirlanda de lacos e petalas, so de um lado
GQ = SV([(29, 1083, 316), (42, 1080, 324), (54, 1078, 318), (64, 1077, 328), (76, 1076, 333), (88, 1076, 344), (104, 1076, 350)], 2); fio(m, 'guirlanda', [p(*q) for q in GQ], 2.2 * K, ouro, False, 6)
for a, Y in ((54, 317), (76, 332), (91, 345)):
    bol('guirlanda', p(a, 1073, Y), 3.2, False)
    for s in (-1, 1): chapa(m, 'guirlanda', [[p(a + s * (1 + 10 * c), 1074 - 2 * np.sin(np.pi * c), Y + r * (2 + 5 * c)) for c in (0, .5, 1)] for r in (-1, 0, 1)], 3 * K, ouro, (0, 0, 1), False, 1.2)
for a, Y in ((58, 326), (79, 342), (93, 355), (107, 352)): lamina(m, 'guirlanda', [(*p(a + e, 1076, Y + h), w * K) for h, w, e in ((0, .6, 0), (7, 5.6, 1), (15, 7, 1.6), (21, 4, 1.6))], 2.6 * K, ros2, (0, 0, 1), 1.4 * K, False, 1.3)
mecha(m, 'cauda1', R, [(0, 1122, 326, 8), (0, 1152, 314, 7), (0, 1178, 326, 6), (0, 1192, 352, 0)], creme, 1., False, 8, 1.2, 2)
# ---- cabeca do meio
HX, HW, HT, HB = (1110, 1106, 1096, 1082, 1068, 1056, 1046, 1039, 1035, 1033), (0, 13, 22, 26, 24, 17.5, 11.5, 8.5, 6, 0), (186, 174, 166, 163, 167, 175, 184, 189, 192, 198), (186, 203, 210, 213, 213, 211.5, 210.5, 209, 205.5, 198); OV, KO = [], 68 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (Y > 209) & (X > 1046)); f = X < 1076; t.cor(RS, f & (t.n[..., 1] > .1) & flor(a, Y - 176.5, 7)); t.cor(RS, risco(X, Y, [(1060, 199, .5), (1068, 194.5, 2.2), (1077, 192, .5)]) & (a > 14)); t.cor(RS, risco(X, Y, [(1062, 206, .5), (1070, 202, 2.2), (1079, 200, .5)]) & (a > 14)); t.cor(TINTA, (a > 6) & risco(X, Y, [(1051, 190, .6), (1059, 185, 2.4), (1067, 180.5, 2.2), (1077, 177, .5)])); t.cor(TINTA, (X < 1050) & (abs(Y - 204 - .10 * (X - 1040)) < .8)); olho_solto(t, OV, KO, 'd8203e', '241a1e'); return t.img
molde(m, 'cabeca', [[p(w * abs(np.sin(q)) ** .9, X, (yt + yb) / 2 - (yb - yt) / 2 * np.cos(q)) for q in np.radians(np.linspace(0, 180, 15))] for X, w, yt, yb in zip(HX, HW, HT, HB)], cara, 3.6); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
elip(m, 'cabeca', p(0, 1035, 194), (5.4 * K, 3.8 * K, 3.8 * K), lambda t: t.cor(c1('5a4444')).img, False, 10)
mc = lambda o, q, f=creme, h=.5: mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, None, 6, 1.2, 1)
for q in ([(20, 1084, 193, 9), (30, 1093, 195, 8), (42, 1108, 194, 0)], [(20, 1083, 204, 9), (29, 1090, 209, 8), (39, 1100, 213, 0)], [(14, 1078, 208, 9), (22, 1086, 220, 8), (28, 1096, 234, 0)], [(0, 1068, 208, 11), (0, 1066, 222, 9), (0, 1060, 238, 0)], [(8, 1070, 208, 10), (13, 1070, 222, 8), (15, 1068, 236, 0)], [(10, 1100, 190, 12), (13, 1112, 204, 10), (15, 1122, 224, 0)], [(0, 1072, 170, 6), (0, 1088, 158, 5), (0, 1108, 146, 0)]): mc('cabeca', q)
def ore(t): t.cor(CR); t.cor(RS, (abs(t.c - .5) < .30 * (1.1 - t.r)) & (t.r > .10)); t.cor(RSE, t.r > .80); return t.img
G = lamina(m, 'cabeca', [(*p(*q[:3]), q[3] * K) for q in SV([(14, 1078, 173, 6), (21, 1086, 163, 10), (29, 1098, 151, 8), (37, 1112, 139, .3)], 2)], 3.6 * K, ore, (.5, 0, 1), -2 * K, True, 2.2); forro(m, 'cabeca', np.array(G), (.5, 0, 1), 5 * K, creme)
# ---- movimento: abre os bracos, estala os dois chicotes para a frente e cruza
cs, fs = repouso(m); firme = lambda b=0.: {**aponta(m, 'E', cs, (fs[0], fs[1] + .05 * b, fs[2])), **aponta(m, 'D', cs, (fs[0], fs[1] - .05 * b, fs[2])), **par('boca', 0, 0, 5 * b), **par('corda1', 0, 0, 12 + 4 * b), **par('corda2', 0, 0, 6 - 5 * b)}
def golpe_(Z, pn):
    Z = {**Z, **firme()}; arma = {**dois(m, (.80, .50, -.35), (.85, .50, -.20)), **pes((.06, 0, .12, 0), (.10, 0, -.20, 8)), 'baixa': .16, 'leva': -.05, 'tronco': (-12, 0, 0), 'cabeca': (6, 0, 0), **par('corda1', 0, 0, 60), **par('corda2', 0, 0, -20), **par('boca', 0, 0, -10), **par('asa', 0, 20, 8)}
    bate = {**dois(m, (.55, -.02, .85), (.25, .05, .97)), **pes((.06, 0, .45, 0), (.10, 0, -.35, 20)), 'baixa': .24, 'leva': .09, 'tronco': (12, 0, 0), 'cabeca': (-12, 0, 0), **par('corda1', 0, 0, 74), **par('corda2', 0, 0, 30), **par('boca', 0, 0, -16), **par('asa', 0, -14, 10)}; cruza = {**bate, **dois(m, (.30, -.02, .95), (-.12, .05, .99)), **par('corda1', 0, 0, 80), **par('corda2', 0, 0, 8)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'tronco': (-15, 0, 0)}), (.48, bate, 'bate'), (.60, cruza), (.70, cruza), (1, Z))
ra = lambda f, a, b: float(np.clip((f - a) / b, 0, 1)); lv = lambda k: {**par('corda1', 0, 0, 12 + 42 * k), **par('corda2', 0, 0, 6 + 30 * k)}
anima_bipede(m, (cs, fs), 'garra', 'costas', passo=20, cenas=dict(ataque=golpe_), troca=dict(espera=lambda f: firme(S(f)), andar=lambda f: {**firme(S(f)), **lv(.45)}, dano=lambda f: {**firme(), **lv(np.sin(np.pi * f) ** .6)}, vitoria=lambda f: {**dois(m, (.86, .42 + .08 * S(f, 2), .1), (.86, .45, .15)), **par('corda1', 0, 0, 20 + 20 * S(f, 2)), **par('corda2', 0, 0, 24 * S(f, 2, .2)), **par('asa', 0, -8 * abs(S(f)), 10 * abs(S(f)))}, queda=lambda f: {**firme(), **lv(ra(f, .08, .2))}), mexe={'asa': (1, 4, 3), 'guirlanda': (3, 0, 5), 'cauda1': (4, 0, 4)}, tempos=dict(espera=2.6, ataque=1.4))
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 15 * K, float(R.p(0, 0, 191)[1]), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .3, 1))
MED = rv.medidas('entreflor', OV[0], OV[1], KO, iris=[[250, 110, 130], [216, 32, 62], [130, 12, 40]], longe=4.6); MED['olho'] = plano(OV, 18)
CARAS = rv.caras(dict(abre=1.1, bravo=1., pupila=.6, boca=0, sorriso=0), bravo=dict(bravo=1.5), animado=dict(abre=1.3, bravo=.2), assustado=dict(abre=1.6, bravo=0, pupila=.4), dormindo=dict(arco=.3))
for c_ in CARAS.values(): c_['boca'] = 0      # boca em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
