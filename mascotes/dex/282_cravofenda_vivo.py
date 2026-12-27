"""282 Cravofenda, adulto, Terra: bicho atarracado de carapaca escura e creme, cabeca baixa de peixe com barbatanas e boca de serra, bracos enormes de manopla em V, garras creme, pipa de varetas armada nas costas como abrigo, tirantes vermelhos ate o disco do peito, etiquetas e duas fitas listradas atras. A boca abre pelo queixo.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=772)."""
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
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
def anel_(o, a, b, r, cor, n=10, w=2.2, par=True): a, b = V(*p(*a)), V(*p(*b)); e = uni(b - a); m.tubo(o, [(*(a + e * h * K), q * K, q * K) for h, q in ((-w, r - 1.4), (-w * .5, r), (w * .5, r), (w, r - 1.4))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
def traco(u, v, pts, n=4):
    Q = suave(np.array(pts, float), n); d = np.zeros(np.shape(u), bool)
    for a, b in zip(Q, Q[1:]): e = b[:2] - a[:2]; k = np.clip(((u - a[0]) * e[0] + (v - a[1]) * e[1]) / (e @ e + 1e-9), 0, 1); d |= np.hypot(u - a[0] - k * e[0], v - a[1] - k * e[1]) < a[2] + k * (b[2] - a[2])
    return d
_ES, _CR, _VM = ('42213a', '241020'), ('ffe9d2', 'd0a88e'), ('d92f3c', '981a2c')
esc, creme, verm = (dupla(*c) for c in (_ES, _CR, _VM)); ES, ESE, CR, CRE, VM, VME, TINTA, DEN, LING, BR = map(c1, (*_ES, *_CR, *_VM, '160a14', '4a0c18', 'c8283a', 'fff8ee'))
R = Regua(.0062, 1055, 478); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Cravofenda', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
bipede(m, p(0, 1056, 345), p(0, 1056, 312), p(0, 1044, 238), p(60, 1056, 250), p(98, 1056, 292), p(113, 1022, 374), p(30, 1054, 350), p(50, 1049, 402), p(68, 1057, 448))
m.osso('queixo', 'cabeca', p(0, 1004, 258)); m.osso('pipa', 'tronco', p(0, 1062, 230)); m.osso('fita1', 'quadril', p(6, 1092, 336)); m.osso('fita2', 'fita1', p(12, 1124, 396)); m.osso('fita3', 'quadril', p(-6, 1092, 336)); m.osso('fita4', 'fita3', p(-12, 1120, 404)); m.osso('pingo', 'tronco', p(25, 994, 296), True)
fc, fe = folha_(*_CR), folha_(*_ES)
def zig(o, base, pont, olha, cor=None, esp=3, par=True):
    """Barbatana: raizes (base) e bicos alternados com reentrancias (pont), em (a, X, Y)."""
    n = len(pont); B_ = np.array([[np.interp(s, np.linspace(0, 1, len(base)), [q[i] for q in base]) for i in range(3)] for s in np.linspace(0, 1, n)])
    chapa(m, o, [[p(*(a + (np.array(b, float) - a) * f)) for a, b in zip(B_, pont)] for f in (0, .5, 1)], esp * K, cor or (lambda t: (t.cor(CR), t.cor(CRE, t.r < .30), t.img)[-1]), olha, par, 1.8)
# ---- tronco: carapaca escura e peito creme em divisas
TR = [(394, 1054, 1054, 0), (382, 1074, 1034, 14), (366, 1088, 1022, 32), (346, 1093, 1014, 42), (326, 1090, 1015, 40), (306, 1092, 1008, 47), (286, 1098, 1001, 57), (266, 1100, 1001, 62), (247, 1096, 1010, 56), (233, 1086, 1020, 38), (222, 1070, 1030, 18), (217, 1052, 1050, 0)]; fr = rente_(TR, -1)
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1050; t.cor(ES); t.cor(ESE, (t.n[..., 1] < -.3) | (X > 1080) & (a < 12)); q = f & (Y > 252) & (a < np.interp(Y, (252, 272, 300, 322, 340, 366, 384), (24, 34, 30, 19, 22, 14, 0))); t.cor(CR, q); u = Y + .75 * a; t.cor(CRE, q & (((u - 6) % 24) < 6)); t.cor(TINTA, q & ((u % 24) < 2.)); return t.img
tronco_(m, R, TR, (332, 302), corpo_, 1.7)
sk = lambda a, Y, h=2.: p(a, fr(a, Y, h), Y)
for L, c_, w in (([(36, 1078, 262, 14), (50, 1096, 282, 14), (54, 1110, 306, 0)], fe, (.5, .4, -1)), ([(14, 1088, 250, 14), (22, 1108, 270, 14), (24, 1120, 298, 0)], fe, (.2, .5, -1))): petala(m, p, K, 'tronco', L, c_, w, True, 4, 6, 1.4)
# ---- bracos: ombro listrado e manopla enorme
def bra(t): Y = R.Y(t.y); g = volta(t, 60); t.cor(ES); t.cor(ESE, volta(t, 235) > .35); u = Y + 7 * g; q = (u > 254) & (u < 266) | (u > 276) & (u < 287); q &= g > -.55; t.cor(CR, q); t.cor(CRE, q & (volta(t, 150) > .75)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((52, 1056, 244, 17, 23), (70, 1056, 254, 25, 28), (84, 1056, 272, 24, 26), (95, 1056, 288, 19, 21), (104, 1050, 306, 22, 26), (110, 1042, 330, 25, 30), (113, 1033, 354, 22, 26), (113, 1025, 371, 17, 19), (113, 1020, 382, 14, 15))], (290, 372), bra, 1.5, 13)
def man(t):
    c, r = abs(t.c - .5) * 2, t.r; t.cor(ES); t.cor(ESE, (t.c > .66) | (r < .05)); u = r + .62 * c; q = (abs(u - .74) < .10) & (c < .62); t.cor(CR, q); t.cor(CRE, q & (t.c > .62)); q = (r > .10) & (r < .60) & (t.c < .5) & (abs(c - .30 - .75 * r) < .13 * (r - .10) * (r < .48) + .4 * (.60 - r) * (r >= .48)); t.cor(CR, q); t.cor(CR, r > .955); t.cor(ESE, t.c > .996); return t.img
cano(m, p, K, 'antebraco', (100, 1054, 292), (113, 1024, 374), ((-.14, 21, 22), (.12, 30, 8), (.42, 33, 0), (.74, 30, 0), (1., 22, -8)), (-178, 178), 5, man, 19, 1.7)
zig('braco', [(74, 1048, 236), (92, 1066, 250), (98, 1070, 268)], [(90, 1052, 222), (112, 1070, 226), (108, 1070, 238), (142, 1078, 252), (116, 1074, 256), (146, 1080, 276), (106, 1072, 274)], (.1, .3, 1), lambda t: (t.cor(CR), t.cor(ES, t.r < .34), t.cor(CRE, (t.r > .34) & (t.c > .7)), t.img)[-1], 4)
zig('antebraco', [(84, 1040, 314), (82, 1034, 346)], [(80, 1036, 306), (64, 1026, 318), (73, 1030, 328), (62, 1022, 350), (80, 1030, 352)], (0, .1, 1), None, 4)
elip(m, 'mao', p(112, 1014, 386), (17 * K, 16 * K, 18 * K), esc, True, 10)
def garra(L, L2, r):
    A, B_ = SV(L), SV(L2); m.tubo('mao', [(*p(*q), a * K, a * K) for q, a in zip(A, np.linspace(r, r * .86, len(A)))], esc, 7, (1, 0, 0), True, tampa=False); w = np.linspace(1, 0, len(B_)) ** .65; m.tubo('mao', [(*p(*q), a * r * 1.02 * K, a * r * 1.02 * K) for q, a in zip(B_, w)], creme, 8, (1, 0, 0), True, 1.3, tampa=False)
for da in (-13, 2, 17): b = abs(da - 2) * .25; garra([(112 + da * .8, 1006, 386), (113 + da * 1.1, 994, 392 - b), (114 + da * 1.2, 988, 404 - b)], [(114 + da * 1.2, 988, 402 - b), (115 + da * 1.25, 984, 416 - b), (113 + da * 1.15, 988, 428 - b), (110 + da, 998, 438 - b)], 7.6)
garra([(98, 1010, 380), (87, 1002, 380), (82, 996, 388)], [(82, 996, 386), (79, 990, 398), (83, 988, 410), (91, 992, 418)], 6.8)
# ---- pernas, barbatanas do quadril e pes de tres garras
per = lambda t: (t.cor(ES), t.cor(ESE, (volta(t, 230) > .3) | (abs(R.Y(t.y) - 400 + 8 * volta(t, 0)) < 2) & (volta(t, 10) > .2)), t.img)[-1]
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((24, 1056, 336, 21, 28), (36, 1052, 356, 29, 36), (44, 1049, 378, 30, 35), (50, 1048, 398, 22, 26), (55, 1051, 414, 16, 19), (61, 1056, 430, 14, 16), (67, 1058, 446, 16, 17), (70, 1057, 456, 19, 20))], (403, 446), per, 1.5, 13)
zig('coxa', [(48, 1034, 336), (64, 1054, 346), (70, 1062, 372)], [(50, 1024, 326), (74, 1036, 328), (68, 1046, 340), (90, 1056, 344), (78, 1060, 354), (92, 1070, 368), (76, 1066, 374)], (.3, .3, 1), None, 4); zig('canela', [(60, 1066, 404), (66, 1070, 430)], [(62, 1078, 396), (76, 1092, 406), (66, 1078, 414), (78, 1094, 426), (66, 1074, 434)], (1, .2, .2), None, 4)
elip(m, 'pe', p(74, 1050, 460), (24 * K, 15 * K, 24 * K), esc, True, 11)
for dx, dz, g in ((-.72, .72, .92), (.04, 1., 1.06), (.80, .62, .92), (.10, -1., .80)):
    d = uni(V(dx, 0, dz)); c = V(*p(75, 1048, 462)); q = lambda s, h, r: (*(c + d * s * g * K + V(0, h * K, 0)), r * K, r * K)
    m.tubo('pe', [q(6, 1, 13), q(22, 1, 13.5), q(32, -1, 12)], esc, 9, (0, 1, 0), True, 1.2); m.tubo('pe', [q(24, .5, 12.6), q(36, 0, 12), q(48, -4, 8.6), q(58, -15.4, 0)], creme, 9, (0, 1, 0), True, 1.4, tampa=False)
# ---- pipa de varetas: pano da frente, pano de tras e nos vermelhos
P1, P2, P3 = (0, 1062, 121), (94, 1104, 150), (142, 1146, 207); Q1, Q2, Q3 = (0, 1040, 202), (64, 1042, 216), (122, 1088, 238); H = (0, 1098, 250); mix = lambda a, b, s: tuple(np.array(a, float) * (1 - s) + np.array(b, float) * s)
topo = [mix(P1, P2, s) for s in (0, .25, .5, .75)] + [mix(P2, P3, s) for s in (0, .33, .67, 1)]; baix = [mix(Q1, Q2, s) for s in (0, .25, .5, .75)] + [mix(Q2, Q3, s) for s in (0, .33, .67, 1)]
def pano_(t):
    a, Y = abs(t.x) / K, R.Y(t.y); t.cor(ES); t.cor(ESE, t.r > .88); t.cor(VM, traco(a, Y, [(4, 188, .8), (15, 170, 3), (30, 154, 6), (46, 152, 8.5), (59, 162, 9), (62, 177, 8), (58, 188, 5), (50, 193, 1)])); t.cor(VM, traco(a, Y, [(58, 182, 8), (76, 183, 6.5), (98, 190, 5), (120, 200, 3), (138, 207, .6)])); t.cor(VM, traco(a, Y, [(66, 186, 6), (76, 196, 4), (84, 207, .5)])); t.cor(VM, traco(a, Y, [(88, 189, 5), (102, 199, 3), (112, 210, .5)])); return t.img
def tras_(t): t.cor(ES); t.cor(ESE, (t.c > .5) == (t.r < .5)); q = (abs(t.r - .62 + .16 * np.sin(t.c * 12.56)) < .06); t.cor(VM, q); return t.img
chapa(m, 'pipa', [[p(*mix(a, b, r)) for a, b in zip(topo, baix)] for r in (0, .5, 1)], 1.8 * K, pano_, (.2, .3, 1), True, 2.); chapa(m, 'pipa', [[p(*(np.array(mix(a, H, r)) + np.array([0, 7 * np.sin(np.pi * r), 0]))) for a in topo] for r in (0, .33, .67, .97)], 1.8 * K, tras_, (.2, .3, -1), True, 1.4)
vt = lambda a, b, r=4.2, cor=creme, par=True, o='pipa': fio(m, o, [p(*a), p(*mix(a, b, .5)), p(*b)], r * K, cor, par, 7)
vt(P1, P2); vt(P2, P3, 3.8); vt(P1, Q1, 4.6, creme, False); vt(P2, Q2); vt(Q1, Q2); vt(Q2, Q3, 3.6)
bk = lambda a, b, par=True: fio(m, 'pipa', [p(*(np.array(mix(a, b, s)) + np.array([0, 7 * np.sin(np.pi * s) + 1.5, 0]))) for s in (0, .33, .67, 1)], 3.8 * K, creme, par, 6)
bk(P1, H, False); bk(P2, H); bk(P3, H)
def novel(o, c, par, r=8.6): c = V(*p(*c)); elip(m, o, c, (r * K, r * .86 * K, r * K), verm, par, 9); fio(m, o, [c + V(r * 1.02 * np.cos(g), r * .35 * np.sin(g), r * 1.02 * np.sin(g)) * K for g in np.linspace(0, 2 * np.pi, 11)], 1.9 * K, verm, par, 5, True)
for c_, par_ in ((P1, False), (P2, True), (P3, True), (Q1, False), (Q2, True), (H, False)): novel('pipa', c_, par_, 8.6 if c_ is not Q2 else 7.8)
# ---- tirantes, disco do peito e etiquetas
D0 = (0, 990, 316); vt(Q2, (25, 994, 292), 4., verm, True, 'tronco'); vt((25, 994, 292), (9, 991, 312), 4., verm, True, 'tronco'); fio(m, 'pipa', [p(*q) for q in SV([P3, (118, 1098, 214), (92, 1048, 220), (62, 1020, 238), (42, 1008, 262)])], 4 * K, verm, True, 7); novel('tronco', (25, 994, 292), True, 5.6)
c = V(*p(*D0)); m.tubo('tronco', [(*(c + V(0, 0, z * K)), r * K, r * K) for z, r in ((-3, 11), (-3, 13), (3, 13), (4.4, 10.5), (4.2, 5.5), (3, 4.6), (2.6, 0))], lambda t: (t.cor(CR), t.cor(TINTA, np.hypot(t.x, t.y - c[1]) < 5.4 * K), t.img)[-1], 14, (0, 1, 0), livre=True, dens=2., tampa=False)
fio(m, 'tronco', [p(*q) for q in ((0, 985, 304), (0, 984, 316), (0, 985, 330), (0, 987, 344))], np.array([2.4, 2.4, 3.8, .3]) * K, verm, False, 6)
def etq(t): t.cor(VM); u = t.r - .20 * abs(t.c - .5) * 2; t.cor(CR, abs(u - .42) < .10); t.cor(VME, u > .70); return t.img
fio(m, 'pingo', [p(25, 992, Y) for Y in (296, 304, 312)], 2.4 * K, verm, True, 6); chapa(m, 'pingo', [[p(25 + u * 9.5 * (.55 if r == 0 else 1), 991, 310 + 34 * r - (6 * (1 - abs(u)) if r == 1 else 0)) for u in (-1, -.5, 0, .5, 1)] for r in (0, .16, .58, 1)], 3 * K, etq, (0, 0, 1), True, 2.4)
# ---- fitas de tras
def tira(n0): return lambda t: (t.cor(VM), t.cor(ES, ((t.r * n0 + t.c * .5) % 1) < .45), t.cor(VME, (t.c > .7) & (((t.r * n0 + t.c * .5) % 1) >= .45)), t.img)[-1]
no_bola(m, 'quadril', p(0, 1094, 334), 11 * K, *_VM, (0, .2, -1), False, .8)
FT = [('fita1', [(5, 1094, 336, 7), (9, 1108, 362, 9), (12, 1125, 398, 10)]), ('fita2', [(12, 1124, 396, 10), (22, 1144, 430, 11), (34, 1176, 440, 10), (46, 1204, 446, 8), (54, 1222, 456, .4)]), ('fita3', [(-5, 1094, 338, 7), (-9, 1106, 370, 9), (-12, 1120, 406, 10)]), ('fita4', [(-12, 1119, 404, 10), (-20, 1136, 446, 11), (-30, 1164, 464, 10), (-42, 1196, 466, 8), (-52, 1220, 474, .4)])]
for o, L in FT: G = lamina(m, o, [(*p(*q[:3]), q[3] * K) for q in SV(L)], 2.6 * K, tira(2 if o in ('fita1', 'fita3') else 3), (.75, .55, -.35), .003, False, 1.5)
# ---- cabeca de peixe: fatias do focinho a nuca, a boca corta em Y=258
BX = (960, 962, 968, 978, 990, 1004, 1020, 1038, 1052, 1056); BT = (250, 240, 232, 225, 218, 212, 208, 212, 226, 240); BB = (250.5, 264, 271, 275, 277, 277, 275, 270, 260, 240.5); BW = (0, 12, 21, 28, 32, 34, 34, 29, 16, 0); bi = lambda T, X: np.interp(X, BX, T); BOCA = 256; ANG = np.radians(np.linspace(0, 180, 19))
def lado(X, Y, h=0.): T, B, w = bi(BT, X), bi(BB, X), bi(BW, X); return p((w + h) * np.sqrt(max(0, 1 - ((2 * Y - T - B) / (B - T)) ** 2)), X - h * .5 * (X < 975), Y)
def frente(a, Y, h=0.):
    for X in np.arange(960.2, 1040, .3):
        T, B, w = bi(BT, X), bi(BB, X), bi(BW, X)
        if (a / max(w, .1)) ** 2 + ((2 * Y - T - B) / (B - T)) ** 2 <= 1: break
    return p(a, X - h, Y)
def anel_b(X, corta):
    T, B, w = bi(BT, X), bi(BB, X), bi(BW, X); C, H_ = (T + B) / 2, (B - T) / 2; L = []; k = np.clip((C - BOCA) / max(H_, .1), -1, 1); ae = w * np.sqrt(max(0, 1 - k * k)); qe = np.arccos(k)
    for q in ANG:
        Y, a = C - H_ * np.cos(q), w * abs(np.sin(q))
        if corta == 1 and Y > BOCA: Y, a = BOCA, ae * (np.pi - q) / max(np.pi - qe, .01)
        if corta == 2 and Y < BOCA + .8: Y, a = BOCA + .8, ae * q / max(qe, .01)
        L.append(p(a, X, Y))
    return L
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(ES); t.cor(ESE, X > 1034); q = (Y > 249.5 - .20 * np.maximum(0, X - 975)) & (X < 1004); t.cor(CR, q); t.cor(CR, (Y > 262) & (X >= 1004)); t.cor(CRE, (Y > 270)); t.cor(TINTA, (abs(a - 2.8 - .10 * (244 - Y)) < .8) & (Y > 238) & (Y < 247) & (X < 975)); t.cor(DEN, (X < 1003) & (Y > 254) & (t.n[..., 1] < -.7)); return t.img
FX = [960, 962, 965, 970, 978, 988, 998]; molde(m, 'cabeca', [anel_b(X, 1) for X in FX] + [anel_b(X, 0) for X in (1001, 1010, 1022, 1036, 1048, 1054, 1056)], cara, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def queix(t): X, a = R.X(t.z), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); d = t.n[..., 1] > .7; t.cor(DEN, d); t.cor(LING, d & (a < 11) & (X > 970)); return t.img
molde(m, 'queixo', [anel_b(X, 2) for X in FX] + [[p(0, 1000, 266)] * len(ANG)], queix, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
dente = lambda o, q, s, h, r: m.tubo(o, [(q[0], q[1] - s * 1.6 * K, q[2], r * K, r * .7 * K), (q[0], q[1] + s * h * .35 * K, q[2] + .5 * K, r * .8 * K, r * .6 * K), (q[0] * .985, q[1] + s * h * K, q[2], 0, 0)], lambda t: t.cor(BR).img, 5, par=True, tampa=False)
for X, h in ((962.4, 6), (966, 7.5), (973, 7), (981, 6), (989, 5)): dente('cabeca', lado(X, BOCA - .6, .4), -1, h, 2.7)
for X, h in ((964, 5.6), (969.5, 6.6), (977, 6.2), (985, 5)): dente('queixo', lado(X, BOCA + 1.6, .6), 1, h, 2.5)
petala(m, p, K, 'cabeca', [(3, 963, 238.5, 3), (13, 968, 234, 5), (24, 984, 226, 5), (31, 1006, 217, 0)], fe, (.4, .7, .8), True, 3, 2.5, 2.)
zig('cabeca', [(27, 998, 226), (32, 1004, 242), (27, 1000, 260)], [(34, 1006, 212), (50, 1020, 206), (42, 1014, 220), (56, 1026, 228), (43, 1014, 236), (52, 1024, 252), (38, 1008, 254), (40, 1014, 268), (28, 1004, 266)], (.3, .1, 1), None, 3)
for L in ([(0, 1000, 211, 9), (0, 1026, 203, 9), (0, 1054, 206, 0)], [(0, 1030, 209, 9), (0, 1056, 214, 8), (0, 1078, 226, 0)]): petala(m, p, K, 'cabeca', L, fe, (0, 1, 0), False, 4, 5, 1.6)
petala(m, p, K, 'cabeca', [(14, 1008, 212, 8), (22, 1034, 211, 8), (26, 1060, 220, 0)], fe, (.6, .8, 0), True, 4, 4, 1.6)
# ---- movimento: pesado, bracos soltos; inclina a pipa por cima da cabeca como abrigo
cs, fs = repouso(m); ra = lambda f, a, b: float(np.clip((f - a) / b, 0, 1))
anima_bipede(m, (cs, fs), 'garra', 'frente', passo=17, pesado=.8, mexe={'pipa': (1.5, 0, 1.5), 'pingo': (5, 0, 4), 'fita1': (4, 4, 0), 'fita2': (5, 6, 0), 'fita3': (4, -4, 0), 'fita4': (5, -6, 0)}, extra=dict(ataque=lambda f: {'pipa': (16 * np.sin(np.pi * f) ** 2, 0, 0)}, dano=lambda f: {'pipa': (8 * np.sin(np.pi * f), 0, 0)}, queda=lambda f: {'fita1': (-62 * ra(f, .25, .3), 0, 0), 'fita3': (-62 * ra(f, .25, .3), 0, 0)}), tempos=dict(espera=3., andar=1.3, ataque=1.5))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 24, 6.6 * K, 3.3 * K
OC = V(*frente(16, 241.5)); NO = uni(np.cross(V(*frente(20, 241.5)) - V(*frente(12, 241.5)), V(*frente(16, 238.5)) - V(*frente(16, 244.5)))); NO = NO if NO[2] > 0 else -NO; NO = uni(NO * V(1, .5, 1)); OC = OC + NO * .001; print('olho', OC, NO)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, '22c4a4', _ES[0], '160a14', (-.022, .0015, .0026, .0038, .0046))
MED = rv.medidas('cravofenda', OC, NO, KO, iris=[[140, 246, 216], [32, 196, 164], [12, 124, 108]], longe=4.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 14, .0045)
CARAS = rv.caras(dict(abre=1.45, bravo=.9, pupila=.45, boca=.5, sorriso=0), feliz=dict(boca=.6), animado=dict(abre=1.6, bravo=.4, boca=1.), bravo=dict(bravo=1.4, boca=1.), assustado=dict(abre=1.9, bravo=0, pupila=.35, boca=.8), triste=dict(boca=0), desconfiado=dict(boca=0), piscadinha=dict(boca=.4), dormindo=dict(arco=.2, boca=0), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
