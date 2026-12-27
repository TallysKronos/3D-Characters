"""219 Vesperalia, adulta Sombra: cavaleira-morcego de armadura magenta e marfim com debrum de ouro, elmo em losango de olho dourado, uma orelha em ponta e outra enrolada, asas-capa de pipa em varetas de flauta, estandarte-flauta com a lua ao vento, espada de marfim, saiote de petalas e rabiola azul com guizo. Elmo sem boca.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=779)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import tronco_
from corpos import *
from general_vivo import borda, gola
from lynx import saia_segue
from cerbero import pata3
from vivo import elip, suave
from voo import molde, poli
_MG, _RX, _CR, _OU, _AZ, _RS = ('bc1c60', '8c1448'), ('5c1c4a', '3c1030'), ('fce5c6', 'dfb88e'), ('f3b926', 'bf8019'), ('0c607a', '063f54'), ('ec92c2', 'c4689a')
magenta, roxo, creme, ouro, azul = (dupla(*c) for c in (_MG, _RX, _CR, _OU, _AZ)); MG, MGE, RX, RXE, CR, CRE, OU, OUE, AZ, AZE, RS, RSE, TINTA = map(c1, (*_MG, *_RX, *_CR, *_OU, *_AZ, *_RS, '1c0a16'))
R = Regua(.0047, 1056, 449); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Vesperalia', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
bipede(m, p(0, 1056, 246), p(0, 1054, 218), p(0, 1050, 150), p(36, 1054, 180), p(52, 1055, 222), p(73, 1054, 272), p(20, 1056, 256), p(32, 1054, 332), p(36, 1064, 404))
m.osso('orelha', 'cabeca', p(20, 1052, 122), True); m.osso('asa', 'tronco', p(34, 1078, 170), True); m.osso('saia', 'quadril', p(24, 1054, 238), True); m.osso('pano', 'quadril', p(0, 1026, 238)); m.osso('capa', 'quadril', p(14, 1074, 238), True)
m.osso('lanca', 'mao_D', p(-78, 1048, 284)); m.osso('espada', 'mao_E', p(78, 1048, 284)); m.osso('fita1', 'quadril', p(-30, 1068, 238)); m.osso('fita2', 'fita1', p(-92, 1086, 313))
def no5(o, c, r, olha=(0, 0, 1), par=True):      # no de corda em gomos
    c, w = V(*c), uni(V(*olha)); u = uni(np.cross(V(0, 1, 0), w)); v = np.cross(w, u)
    bol = lambda q, s: m.tubo(o, [(*(q + V(0, h * s, 0)), s * k, s * k) for h, k in ((-1, 0), (-.48, .9), (.48, .9), (1, 0))], creme, 6, (0, 0, 1), par, livre=not par, tampa=False)
    for i in range(4): g = np.pi / 4 + i * np.pi / 2; bol(c + (u * np.cos(g) + v * np.sin(g)) * r * .62, r * .64)
    bol(c + w * r * .38, r * .54)
# ---- corpo
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.3) | (X > 1064)); f = (X < 1050) & (Y > 196) & (Y < 236); d = a - .62 * (232 - Y); t.cor(MG, f & (abs(d) < 5)); t.cor(CR, f & (d > -9) & (d < -5)); return t.img
tronco_(m, R, [(270, 1056, 1056, 0), (260, 1070, 1041, 21), (246, 1074, 1033, 25), (231, 1067, 1031, 19), (217, 1065, 1031, 16.5), (202, 1072, 1027, 21), (186, 1078, 1025, 28), (174, 1075, 1030, 27), (165, 1066, 1036, 15), (156, 1062, 1038, 10.5), (140, 1058, 1038, 9.5)], (246, 214), corpo_, 1.6)
def peito(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(MG); q = (Y > 184 - .42 * a) & (a < np.interp(Y, [172, 184, 208], [27, 25, 0])); t.cor(CR, q); t.cor(CRE, q & (a > 7) & (Y > 188) | q & (Y > 200)); t.cor(MGE, t.c > .995); return t.img
grade(m, p, K, 'tronco', ([(0, 1026, 173), (14, 1027, 172), (27, 1044, 171)], [(0, 1014, 187), (16, 1018, 186), (31, 1044, 185)], [(0, 1021, 210), (9, 1024, 203), (25, 1046, 198)]), peito, esp=5, dens=1.8)
grade(m, p, K, 'tronco', ([(0, 1080, 170), (16, 1080, 170), (30, 1066, 172)], [(0, 1087, 188), (18, 1085, 187), (32, 1064, 187)], [(0, 1075, 214), (9, 1075, 208), (25, 1064, 200)]), borda(*_MG, *_OU, .12), (0, 0, -1), 5)
gola(m, p, K, 1050, -1, [(173, 15, 15, 0), (164, 21, 20, 7), (152, 31, 29, 21)], borda(*_RX, *_OU, .20), 'tronco', 3)
def guizo(o, c, r, livre=True):
    c = V(*c)
    def f(t): q = np.stack([t.x, t.y, t.z], -1) - c; t.cor(OU); t.cor(OUE, q[..., 1] < -.35 * r); t.cor(TINTA, (q[..., 2] > 0) & ((abs(q[..., 0]) < .10 * r) & (q[..., 1] < 0) | (np.hypot(q[..., 0], q[..., 1]) < .24 * r))); return t.img
    elip(m, o, tuple(c), (r,) * 3, f, False, 11, dens=2.4)
guizo('tronco', p(0, 1019, 173), 7.5 * K); friso(m, 'tronco', [p(6, 1021, 172), p(18, 1028, 171), p(27, 1040, 168)], 2.4 * K, ouro, True, 6); no5('tronco', p(21, 1027, 171), 5.4 * K, (.3, .1, 1))
# ---- ombreiras de tres pontas
def omb(t):
    s = abs(((t.c * 3) % 1) - .5) * 2; t.cor(MG); t.cor(MGE, (t.c * 6) % 2 > 1); q = (t.r > .50 + .20 * s) | (abs(t.c - .42) < .10) & (t.r < .5); t.cor(CR, q); t.cor(CRE, q & ((t.c * 6) % 2 > 1)); g = (t.r < .13) | (t.c < .045); t.cor(OU, g); t.cor(MGE, t.c > .995); return t.img
placa3(m, p, K, 'braco', [(23, 1032, 168), (34, 1034, 164), (44, 1040, 162), (50, 1050, 163), (53, 1060, 166), (50, 1070, 168), (42, 1078, 170)], [(24, 1026, 180), (38, 1024, 177), (52, 1034, 176), (61, 1048, 178), (64, 1062, 180), (60, 1075, 181), (48, 1084, 182)], [(30, 1024, 206), (38, 1028, 190), (56, 1034, 205), (60, 1048, 192), (73, 1060, 210), (61, 1074, 193), (52, 1088, 206)], 5, omb, (.7, .5, .3), 7, dens=1.6)
# ---- bracos
def bra(t): t.cor(RX); t.cor(RXE, volta(t, 200) > .3); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((35, 1053, 174, 10, 13), (42, 1054, 198, 10.5, 11.5), (50, 1055, 217, 8.5, 9.5), (56, 1055, 232, 10, 11), (65, 1055, 254, 8.5, 9), (73, 1054, 273, 6.8, 7.4))], (221, 270), bra, 1.4, 11)
cano(m, p, K, 'braco', (36, 1054, 180), (52, 1055, 222), ((.60, 13, 0), (.78, 13, 0)), (-172, 172), 4, ouro, 11, 1.); cano(m, p, K, 'antebraco', (52, 1055, 222), (73, 1054, 272), ((.20, 13, 7), (.50, 14, 0), (.82, 10.5, 0)), (-172, 172), 4, borda(*_MG, *_OU, .16, 0, .12), 13, 1.4); cano(m, p, K, 'antebraco', (52, 1055, 222), (73, 1054, 272), ((.84, 12, 0), (.97, 12, 0)), (-172, 172), 4, ouro, 11, 1.)
petala(m, p, K, 'antebraco', [(70, 1056, 256, 7), (74, 1058, 238, 9.5), (68, 1062, 214, 0)], folha_(*_CR, *_MG, .16), (1, .1, .2), True, 4, 5, 1.5)
for s in (1, -1): punho_v(m, p(78 * s, 1050, 284), K, .82, s, roxo, creme)
# ---- cinto, saiote de petalas
friso(m, 'quadril', [p(25 * np.sin(g), 1052 - 23 * np.cos(g), 231 - 4 * np.cos(g) * -1) for g in np.linspace(0, 2 * np.pi, 19)[:-1]], 4 * K, ouro, False, 7, True); no5('quadril', p(0, 1025, 236), 9 * K, (0, 0, 1), False); no5('quadril', p(25, 1041, 230), 6 * K, (.8, 0, .6))
fc, fm = folha_(*_CR), folha_(*_MG)
petala(m, p, K, 'pano', [(0, 1027, 238, 9), (0, 1016, 268, 15), (0, 1013, 288, 12), (0, 1013, 316, 0)], fc, (0, 0, 1), False, 4, 7, 1.5)
for L, c, o in (([(9, 1028, 238, 8), (21, 1020, 272, 12), (25, 1017, 306, 0)], fm, (.4, 0, 1)), ([(17, 1032, 236, 11), (38, 1026, 260, 16), (57, 1026, 286, 0)], fc, (.6, .2, .8)), ([(25, 1046, 236, 14), (45, 1044, 274, 18), (51, 1044, 316, 0)], fm, (1, .2, .1)), ([(24, 1060, 236, 14), (45, 1068, 268, 17), (56, 1074, 300, 0)], fc, (1, .2, -.4))): petala(m, p, K, 'saia', L, c, o, True, 4, 7, 1.4)
petala(m, p, K, 'capa', [(14, 1072, 236, 15), (24, 1084, 276, 19), (28, 1088, 318, 0)], fm, (.4, .1, -1), True, 4, 7, 1.4); petala(m, p, K, 'quadril', [(0, 1077, 238, 11), (0, 1090, 268, 14), (0, 1093, 300, 0)], fc, (0, .1, -1), False, 4, 6, 1.4)
# ---- pernas com joelheira de marfim, greva e tornozeleira
def per(t): t.cor(RX); t.cor(RXE, volta(t, 200) > .3); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((18, 1056, 250, 15, 19), (25, 1055, 280, 17, 20), (30, 1054, 308, 14, 16), (33, 1054, 332, 13, 15), (34, 1058, 356, 14, 15.5), (35, 1062, 380, 10.5, 12.5), (36, 1064, 400, 9, 11), (36, 1064, 420, 12, 14))], (332, 403), per, 1.4, 12)
meia(m, p, K, 'canela', [(33, 1055, 338, 16.5, 10), (34, 1059, 352, 19.5, 5), (35, 1062, 372, 14.5, 0), (36, 1063, 388, 12, 0)], (-172, 172), 4, lambda t: (t.cor(MG), t.cor(MGE, (t.c < .34) | (t.c > .66)), t.cor(OU, (abs(t.c - .5) < .035) | (t.r < .09) | (t.r > .93)), t.img)[-1], 15, 1.5)
def joe(t): e = t.c > .5; t.cor(CR); t.cor(CRE, e ^ (t.r > .55)); t.cor(OU, t.r > .87); return t.img
meia(m, p, K, 'canela', [(31, 1052, 305, 9, -10), (32, 1052, 321, 16.5, -2), (33, 1053, 334, 18.5, 7), (34, 1054, 340, 17.5, 16)], (-88, 88), 5, joe, 11, 1.6); no5('canela', p(34, 1043, 366), 6.4 * K, (.1, 0, 1))
meia(m, p, K, 'canela', [(36, 1064, 389, 15, -7), (36, 1064, 402, 13.5, 0), (37, 1064, 416, 18.5, -9)], (-172, 172), 4, lambda t: (t.cor(MG), t.cor(MGE, t.c > .6), t.cor(OU, (t.r < .22) | (t.r > .84)), t.img)[-1], 13, 1.4); no5('canela', p(36, 1046, 403), 5.4 * K, (0, 0, 1))
pata3(m, p, K, 'pe', 42, 1082, 1016, 414, 449, 25, roxo, creme); m.tubo('pe', [(*p(41, 1078, 438), 7 * K, 9 * K), (*p(41, 1086, 441), 5.4 * K, 7 * K), (*p(41, 1095, 449), 0, 0)], creme, 7, (0, 1, 0), True, tampa=False)
# ---- asas-capa de pipa: varetas de flauta e membrana em leque
J = (65, 1101, 150); H1, H2, H3, H4 = (110, 1124, 203), (139, 1132, 269), (137, 1128, 330), (136, 1127, 352)
BE = [H1, (128, 1130, 238), H2, (141, 1131, 300), H3, (118, 1118, 292), (103, 1108, 279), (98, 1105, 258), (84, 1100, 246), (72, 1096, 264), (62, 1090, 234), (44, 1080, 214)]
def memb(t):
    x = t.c * 11; t.cor(RX); t.cor(MG, (x > 1.6) & (x < 4.6)); t.cor(CR, (x > 4.6) & (x < 7.2 - 1.6 * (1 - t.r)) & (t.r > .10) | (x > .2) & (x < 1.6) & (t.r > .45)); t.cor(CRE, (x > 5.9) & (x < 7.2 - 1.6 * (1 - t.r)));t.cor(MG, (x > 7.2) & (x < 9)); t.cor(RXE, (x > 9.8)); return t.img
leque_(m, p, K, 'asa', J, BE, (0, 0, 0), memb, (0, 0, 1), 2, 5, 1.3)
def flauta(t): f = volta(t, 0); t.cor(OU); t.cor(OUE, abs(f) < .35); return t.img
for A, B in ((J, H1), (H1, H2), (H2, H3)): haste(m, p, K, 'asa', [A, B], 4.2, ouro)
for A, B, n in ((J, H1, 5), (H1, H2, 0), (J, (103, 1108, 279), 0)):
    if n:
        for f in np.linspace(.22, .78, n): elip(m, 'asa', p(*(np.array(A) * (1 - f) + np.array(B) * f - np.array([0, 3.6, 0]))), (1.7 * K, 1.7 * K, 1.2 * K), lambda t: t.cor(TINTA).img, True, 6)
haste(m, p, K, 'asa', [J, (84, 1104, 214), (103, 1108, 278)], (2.6, 1.4), ouro); haste(m, p, K, 'asa', [(40, 1080, 176), J], 3.4, ouro)
no5('asa', p(65, 1099, 152), 9.5 * K, (0, 0, 1)); no5('asa', p(110, 1122, 203), 8 * K, (0, 0, 1)); m.tubo('asa', [(*p(62, 1100, 140), 5 * K, 5 * K), (*p(61, 1100, 133), 8 * K, 8 * K), (*p(60, 1100, 126), 4 * K, 4 * K)], ouro, 6, (0, 0, 1), True)
elip(m, 'asa', p(*H2), (6.6 * K,) * 3, ouro, True, 8); m.tubo('asa', [(*p(137, 1128, 328), 4 * K, 4 * K), (*p(137, 1128, 333), 7.6 * K, 7.6 * K), (*p(*H4), 0, 0)], ouro, 6, (0, 0, 1), True, tampa=False)
# ---- estandarte-flauta na mao direita e espada na esquerda
q_ = lambda h, r, r2=None, a=0., dz=0.: (*p(-78 + a, 1048 - dz, 284 - h), r * K, (r if r2 is None else r2) * K)
def tubo_(t): h = (t.y - p(0, 0, 284)[1]) / K; f = volta(t, 0); t.cor(OU); t.cor(OUE, volta(t, 120) > .5); t.cor(TINTA, (h > 18) & (h < 78) & (abs((h % 11) - 5.5) < 1.9) & (f > .72)); return t.img
m.tubo('lanca', [q_(-158, 3), q_(-150, 4.6), q_(-60, 4.6), q_(60, 4.6), q_(170, 4.6)], tubo_, 8, (0, 0, 1), livre=True, dens=2.)
for h in (-146, -92, -36, 14, 82): m.tubo('lanca', [q_(h - 4, 5), q_(h - 2.5, 6.6), q_(h + 2.5, 6.6), q_(h + 4, 5)], ouro, 8, (0, 0, 1), livre=True, tampa=False)
m.tubo('lanca', [q_(170, 4), q_(175, 9.5), q_(183, 8), q_(200, 0)], ouro, 4, (.7, 0, .7), livre=True, tampa=False)
for h in (92, 160): elip(m, 'lanca', q_(h, 1)[:3], (8 * K, 5 * K, 8 * K), magenta, False, 8); elip(m, 'lanca', q_(h, 1, a=5, dz=5)[:3], (4 * K, 5 * K, 4 * K), magenta, False, 7)
TB = SV([(3, 157, 90), (24, 155, 94), (48, 160, 95), (70, 163, 104), (90, 161, 122), (108, 153, 136), (133, 138, 137.6)], 2)
def lua_(t):
    x, h = (t.x - p(-78, 0, 0)[0]) / K, (t.y - p(0, 0, 284)[1]) / K; t.cor(CR); lo, hi = np.interp(x, TB[:, 0], TB[:, 2]), np.interp(x, TB[:, 0], TB[:, 1]); f = (hi - h) / np.maximum(hi - lo, .1); t.cor(MG, (f > .84 - .55 * np.clip((x - 45) / 50, 0, 1)) | (x < 5.5))
    c = (x - 35) ** 2 + (h - 127) ** 2 < 17.5 ** 2; c &= (x - 42) ** 2 + (h - 130) ** 2 > 14 ** 2; t.cor(MG, c)
    for x0, x1, h0, k, w in ((38, 72, 128, 5, 2.2), (42, 80, 136, 6, 2.), (44, 66, 121, 4, 1.8)): u = (x - x0) / (x1 - x0); t.cor(MG, (u > 0) & (u < 1) & (abs(h - h0 - k * np.sin(u * 5.2) * .8) < w * np.sin(np.pi * np.clip(u, 0, 1)) ** .7))
    t.cor(MG, abs(np.hypot(x - 64, h - 146) - 4.4) < 1.3); return t.img
chapa(m, 'lanca', [[q_(b + (a - b) * f, 1, 1, x, 7 * np.sin(x / 21.) * min(1, x / 30))[:3] for x, a, b in TB] for f in (1, .66, .33, 0)], 1.6 * K, lua_, (0, 0, 1), False, 2.4)
e_ = lambda h, x=0., z=0.: tuple(V(*p(78, 1048, 284 - h)) + V(x, 0, z) * K)
m.tubo('espada', [(*e_(h), r * K, r * K) for h, r in ((20, 3), (17, 5.4), (12, 3.4), (-16, 3.4))], ouro, 8, (0, 0, 1), livre=True); m.tubo('espada', [(*e_(-18, x), r * K, r * K) for x, r in ((-21, 5.4), (-15, 5.4), (-14, 3.6), (14, 3.6), (15, 5.4), (21, 5.4))], ouro, 8, (0, 1, 0), livre=True)
def lam(t): t.cor(CR); t.cor(CRE, t.c > .5); return t.img
for z in (1, -1): chapa(m, 'espada', [[e_(h, -w), e_(h, 0, 3.4 * z * min(1, w / 5)), e_(h, w)] for h, w in ((-20, 6), (-34, 11.5), (-60, 10.5), (-110, 6.5), (-142, .5))], 1.6 * K, lam, (0, 0, z), False, 1.5); m.placa('espada', [e_(-17, 0, 6 * z), e_(-29, 8, 5.4 * z), e_(-43, 0, 5.4 * z), e_(-29, -8, 5.4 * z)], ouro, None, (0, 0, z), False, 1.6, livre=True); m.placa('espada', [e_(-20, 0, 6.6 * z), e_(-29, 5.4, 6.2 * z), e_(-39, 0, 6.2 * z), e_(-29, -5.4, 6.2 * z)], magenta, None, (0, 0, z), False, 1.6, livre=True)
# ---- rabiola azul com guizo
FT = SV([(-28, 1070, 238, 4), (-52, 1080, 250, 9), (-90, 1086, 266, 11), (-112, 1088, 288, 11), (-94, 1086, 312, 10), (-78, 1086, 336, 11), (-104, 1088, 358, 11), (-116, 1088, 380, 8), (-114, 1088, 394, 3)], 2)
def fx(t): t.cor(AZ); t.cor(AZE, (t.c > .5) ^ (np.sin(t.r * 9) > .3)); return t.img
for o, a, b in (('fita1', 0, 8), ('fita2', 8, 16)): lamina(m, o, [(*p(*q[:3]), q[3] * K) for q in FT[a:b + 1]], 2.4 * K, fx, (.25, .35, 1), 2 * K, False, 1.2)
no5('quadril', p(-30, 1068, 238), 6.5 * K, (-.6, 0, .4), False); no5('fita2', p(-114, 1086, 394), 7 * K, (0, 0, 1), False); guizo('fita2', p(-114, 1088, 408), 11 * K)
# ---- cabeca: elmo em losango
LI = SV([(107, 1036, 1036, 0), (115, 1050, 1025, 12), (125, 1057, 1016, 22), (134, 1055, 1018, 20), (144, 1050, 1023, 14.5), (151, 1044, 1027, 8), (158, 1033, 1033, 0)], 2)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); fr = X < 1041; t.cor(MG, fr); t.cor(CR, fr & (Y > 130) & (a < np.interp(Y, [130, 138, 147, 158], [16, 13, 8, 3]))); t.cor(CRE, fr & (Y > 143) & (a < np.interp(Y, [138, 147, 158], [13, 8, 3])) & (a > 3))
    l = 134 - .56 * a; b = fr & (Y > l) & (Y < l + 6.5 - .06 * a); t.cor(CR, b); t.cor(MGE, fr & (Y < l) & (a > 9)); t.cor(CR, fr & ((a / 4.2) ** .62 + (abs(Y - 120) / 7.) ** .62 < 1)); t.cor(TINTA, fr & poli(a, Y, [(3, 141), (7, 134.5), (20, 127), (20.5, 132), (13, 138), (7, 141.5)]))
    t.cor(OU, fr & (Y < 107.5 + .82 * a + 2.4) & (a < 24) | (abs(X - 1041) < 2.6) & (Y > 122)); return t.img
G = []
for Y, b, f, l in LI:
    l = max(0, l); c, d = (b + f) / 2, (f - b) / 2; row = []
    for g in np.linspace(0, np.pi, 17): s, k = np.sin(g), np.cos(g); q = .5 if k > 0 else 0; n = s + abs(k); row.append(R.p(l * K * ((1 - q) * s ** .92 + q * s / n) if 0 < g < 3.14 else 0, c + d * ((1 - q) * k + q * k / n), Y))
    G.append(row)
molde(m, 'cabeca', G, cara, 5.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# orelha em ponta (lado direito dela) e orelha enrolada (lado esquerdo)
XO = lambda Y: 1048 + .55 * (125 - Y)
def frente_(pt):
    def f(t): X_, Y = 779 + t.x / K, R.Y(t.y); t.cor(MG); t.cor(RX, t.c > .93); t.cor(MGE, t.n[..., 2] > 0); pt(t, X_, Y, t.n[..., 2] < 0); return t.img
    return f
def pto(t, X, Y, f): d = X - np.interp(Y, [69, 95, 138], [738, 752, 763]); q = f & (d < 0); t.cor(CR, q); t.cor(RS, q & ((Y < 84 + .5 * (X - 727)) | (Y > 103) & (Y < 118 + .8 * (733 - X) + 6))); t.cor(MG, q & (Y > 124 - .2 * (X - 740)))
E1 = [(140, 750, 763), (130, 742, 769), (120, 734, 772), (104, 733, 769), (98, 727, 765), (84, 731, 757), (69, 736.5, 738.5)]
chapa(m, 'orelha_D', [[tuple(R.p((x0 + (x1 - x0) * s - 779) * K, XO(Y) + 7 * (2 * s - 1) ** 2 * -1 + 3, Y)) for s in (0, .25, .5, .75, 1)] for Y, x0, x1 in E1], 3 * K, frente_(pto), (0, 0, 1), False, 1.8)
rod = lambda o, L, i: haste(m, p, K, o, L, 2.3, ouro, i, 4, ouro, False)
rod('orelha_D', [(-16, 1041, 124), (-26, 1052, 98), (-34, 1065, 82), (-40, 1076, 70)], (1, 2))
C2 = SV([(20, 1050, 137, 9), (25, 1056, 118, 11.5), (27, 1064, 101, 11), (33, 1074, 86, 8.5), (43, 1084, 77, 6.5), (54, 1094, 79, 5.6), (59, 1100, 88, 4.6), (55, 1100, 96, 3.8), (49, 1097, 94, 3), (50, 1095, 89, 1.6)], 2)
def enr(t): f = t.n[..., 2] < 0; t.cor(MG); t.cor(MGE, ~f); q = f & (t.c > .42) & (t.r < .55); t.cor(CR, q); t.cor(RS, q & (((t.r * 9) % 2) > 1.1)); return t.img
for s in (1,): lamina(m, 'orelha_E', [(*p(a, X, Y), w * K) for a, X, Y, w in C2], 3 * K, enr, (0, 0, 1), -2 * K, False, 1.8)
rod('orelha_E', [(16, 1041, 124), (20, 1052, 104), (26, 1064, 90), (36, 1075, 77)], (1, 2))
# ---- movimento
cs, fs = repouso(m); FD = lambda b=0.: aponta(m, 'D', (.70, -.68, .12), (.42, .66 + .03 * b, .60)); FE = lambda b=0.: aponta(m, 'E', (.46, -.88, .02 + .03 * b), (.34, -.92, .22)); firme = lambda b=0.: {**FD(b), **FE(b)}
def avanco(Z, pn):
    Z = {**Z, **firme()}; ab = lambda q: par('asa', 0, q, 0)
    chama = {**mira(m, {**pes((.06, 0, .10, 0), (.10, 0, -.26, 6)), 'baixa': .20, 'leva': -.06, 'quadril': (0, -18, 0), 'tronco': (-6, -22, 0), 'cabeca': (-2, 36, 0)}, 'E', (.70, -.20, -.70), (-.10, -.10, .98), 'espada', (0, -1, 0), (0, .05, 1)), **aponta(m, 'D', (.70, -.10, .40), (.35, .92, .20)), **ab(-14)}
    bate = {**mira(m, {**pes((.10, 0, .66, 0), (.10, 0, -.52, 28)), 'baixa': .34, 'leva': .16, 'quadril': (6, 20, 0), 'tronco': (22, 24, 0), 'cabeca': (-24, -40, 0)}, 'E', (.14, -.12, .98), (.02, -.05, .99), 'espada', (0, -1, 0), (0, -.10, 1)), **aponta(m, 'D', (.80, -.30, -.60), (.60, .30, -.70)), 'lanca': (-34, 0, 0), 'fita1': (28, 0, 0), 'fita2': (16, 0, 0), **ab(24)}
    return cena((0, Z), (.26, chama), (.38, {**chama, 'baixa': .27, 'leva': -.09}), (.47, bate, 'bate'), (.66, {**bate, 'leva': .18}), (.86, {**Z, 'baixa': .14}), (1, Z))
cai_ = lambda f: min(1, max(0, (f - .12) / .22))
anima_bipede(m, (cs, fs), 'soco', 'joelho', passo=22, pesado=.2, cenas=dict(ataque=avanco), troca=dict(espera=lambda f: firme(S(f)), andar=lambda f: {**FD(S(f, 2))}, dano=lambda f: FD(), queda=lambda f: {**FD(), **aponta(m, 'E', (.75, -.50, .30), (.75, .05, .60)), 'fita1': (40 * cai_(f), 0, 0), 'fita2': (24 * cai_(f), 0, 0)}, vitoria=lambda f: {**FD(), **mira(m, {}, 'E', (.60, .60, .30), (.15, .97, .15)), **par('asa', 0, -12 * abs(S(f)), 0)}), tempos=dict(ataque=1.4), mexe={'asa': (0, 4, 1), 'saia': (2, 0, 2), 'pano': (3, 0, 0), 'capa': (3, 0, 2), 'orelha': (3, 0, 2), 'fita1': (4, 0, 4), 'fita2': (6, 0, 6)})
nivela(m, 'lanca'); saia_segue(m, ['pano'], ['saia'], teto=45)
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 26, 7.4 * K, 3.0 * K; OC, NO = rv.pousa(m, cara, 12 * K, R.p(0, 0, 134.2)[1], .010); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'ffcc2e', '1c0a16', '1c0a16', (-.022, .0015, .0026, .0038, .0046))
MED = rv.medidas('vesperalia', OC, NO, KO, iris=[[255, 236, 130], [255, 204, 46], [214, 136, 20]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14, .0050)
CARAS = rv.caras(dict(abre=1.45, bravo=.6, pupila=.12, boca=0, sorriso=0), bravo=dict(bravo=1.3), dormindo=dict(arco=.2))
for c in CARAS.values(): c.update(boca=0, pupila=.12)      # elmo sem boca; olho de luz
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
