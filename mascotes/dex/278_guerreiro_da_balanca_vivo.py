"""278 Guerreiro da balanca, adulto (linha Coruja da balanca), Luz: homem-coruja de mascara creme e olho ambar, peitoral turquesa de varetas creme, nos de corda magenta, ombros e asas de penas roxas e turquesa, manoplas, grevas, garras de ave, cordao com dois losangos e uma balanca-arma maior que ele. Bico, sem boca.
Medidas lidas na ficha com regua (frente com centro em X=766). O perfil da ficha olha para a direita: aqui o X dele foi espelhado (2040 - X)."""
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
_RX, _PE, _MG, _TU, _CR = ('5c2a66', '3a1842'), ('86308c', '5a1f64'), ('b02fa2', '751a70'), ('18b9bf', '0e8088'), ('ffeac4', 'd4b28a')
roxo, pena, mag, turq, creme = (dupla(*c) for c in (_RX, _PE, _MG, _TU, _CR)); RX, RXE, PE, PEE, MG, MGE, TU, TUE, CR, CRE, TINTA = map(c1, (*_RX, *_PE, *_MG, *_TU, *_CR, '1c0c20'))
R = Regua(.0056, 1010, 524); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Guerreiro da balanca', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
bipede(m, p(0, 1010, 338), p(0, 1010, 306), p(0, 1010, 212), p(50, 1012, 232), p(74, 1018, 288), p(110, 1004, 338), p(28, 1010, 344), p(54, 1006, 406), p(64, 1015, 486))
MD = (-112, 1002, 342); m.osso('asa', 'tronco', p(50, 1040, 228), True); m.osso('ombro', 'tronco', p(30, 1010, 224), True); m.osso('saia', 'quadril', p(28, 1000, 332), True); m.osso('pano', 'quadril', p(0, 972, 330)); m.osso('pano2', 'quadril', p(0, 1044, 330)); m.osso('cauda1', 'quadril', p(32, 1040, 356)); m.osso('cauda2', 'cauda1', p(112, 1058, 410))
m.osso('lanca', 'mao_D', p(*MD)); m.osso('trave', 'lanca', p(MD[0], MD[1], MD[2] - 215)); m.osso('prato1', 'trave', p(MD[0] - 65, MD[1], MD[2] - 202)); m.osso('prato2', 'trave', p(MD[0] + 65, MD[1], MD[2] - 202))
fp, fpt, ft, fc, fr_ = folha_(*_PE, *_CR, .13), folha_(*_PE), folha_(*_TU), folha_(*_CR), folha_(*_RX)
# ---- corpo e peitoral
TR = [(394, 1012, 1012, 0), (380, 1030, 994, 15), (356, 1042, 982, 31), (336, 1044, 978, 35), (316, 1040, 976, 31), (296, 1042, 971, 36), (272, 1048, 963, 47), (250, 1052, 959, 52), (232, 1048, 965, 47), (218, 1040, 977, 32), (206, 1032, 987, 20), (194, 1028, 991, 16), (184, 1024, 996, 13)]; fr, tr = rente_(TR, -1), rente_([(q[0], q[2], q[1], q[3]) for q in TR], 1)
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1010; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.35) | (X > 1040) & (a < 20))
    q = f & (Y > 262 - .82 * a) & (Y < 318) & (a < np.interp(Y, (226, 246, 268, 286, 302, 318), (40, 52, 50, 33, 22, 15))); t.cor(TU, q); t.cor(TUE, q & ((Y > 268) & (Y < 284) | (a > 40))); v = f & (Y < 246) & (Y > 200); t.cor(CR, v & (abs(a - (246 - Y) * .52) < 1.7)); t.cor(CR, v & (abs(a - 9 - (236 - Y) * .62) < 1.6) & (Y < 236)); return t.img
tronco_(m, R, TR, (330, 300), corpo_, 1.6)
sk = lambda a, Y, h=2.: p(a, fr(a, Y, h), Y); va = lambda L, r, o='tronco': fio(m, o, [sk(*q) for q in SV(L)], r * K, creme, True, 6)
va([(8, 256), (20, 246), (33, 236), (42, 226)], 4.); va([(8, 269), (18, 275), (31, 283)], 3.); va([(31, 283), (40, 279), (48, 268), (50, 254)], 3.); va([(31, 283), (24, 296), (16, 312)], 3.); fio(m, 'tronco', [sk(0, Y) for Y in (272, 284, 296, 310)], 3 * K, creme, False, 6)
for a, Y, r in ((31, 283, 4.8), (42, 227, 5.4), (0, 290, 4.6)): elip(m, 'tronco', sk(a, Y), (r * K,) * 3, creme, a > 0, 8)
def nozao(o, c, olha, k, par=False):
    c, w = V(*c), uni(V(*olha)); u = uni(np.cross(V(0, 1, 0), w)); v = np.cross(w, u); no_bola(m, o, c, 11 * k * K, *_MG, olha, par, .6)
    for g0 in range(5): e = np.radians(72 * g0 + 18); fio(m, o, [c + (u * (8 * np.cos(e) + 5.4 * np.cos(g)) + v * (8 * np.sin(e) + 5.4 * np.sin(g)) + w * 3.4) * k * K for g in np.linspace(0, 2 * np.pi, 8)], 2.3 * k * K, mag, par, 4, True)
nozao('tronco', sk(0, 262, 3), (0, 0, 1), 1.); no_bola(m, 'tronco', p(0, tr(0, 256, 3), 256), 12 * K, *_MG, (0, 0, -1), False, .6)
for L in ([(6, 250), (26, 240), (44, 228)], [(6, 262), (24, 272), (42, 278)]): fio(m, 'tronco', [p(a, tr(a, Y, 2), Y) for a, Y in SV(L)], 3 * K, creme, True, 6)
cin = lambda t: (t.cor(MG), t.cor(MGE, (t.r > .84) | (abs(t.r - .5) < .05)), t.img)[-1]; gola(m, p, K, 1009, -1, [(313, 35, 36, 0), (321, 38, 39, 0), (330, 39, 39, 0)], cin, 'quadril', 4); nozao('quadril', p(0, 967, 321), (0, 0, 1), 1.05)
# ---- saiote em pontas
petala(m, p, K, 'pano', [(0, 973, 328, 15), (0, 967, 362, 18), (0, 965, 402, 19), (0, 967, 450, 0)], folha_(*_PE, *_CR, .19), (0, 0, 1), False, 4, 6, 1.7)
for a in (7, -7): petala(m, p, K, 'pano', [(a * .7, 966, 330, 5), (a, 960, 354, 5.4), (a * 1.1, 959, 381, 4.6)], mag, (0, 0, 1), False, 4, 3, 1.4)
for L, c, o in (([(15, 975, 326, 11), (25, 966, 350, 15), (27, 962, 380, 0)], fp, (.3, 0, 1)), ([(24, 980, 326, 14), (50, 966, 346, 17), (80, 964, 374, 0)], folha_(*_TU, *_CR, .19), (.45, .5, .9)), ([(34, 1000, 322, 14), (56, 998, 338, 16), (84, 1000, 356, 0)], fp, (.8, .6, .2)), ([(32, 1022, 328, 15), (50, 1036, 360, 18), (58, 1046, 402, 0)], folha_(*_TU, *_CR, .15), (.8, .1, -.7))): petala(m, p, K, 'saia', L, c, o, True, 4, 7, 1.5)
petala(m, p, K, 'pano2', [(0, 1046, 328, 14), (0, 1056, 368, 17), (0, 1062, 430, 0)], folha_(*_PE, *_CR, .17), (0, 0, -1), False, 4, 6, 1.4); petala(m, p, K, 'pano2', [(14, 1044, 328, 12), (26, 1056, 362, 15), (30, 1062, 408, 0)], folha_(*_TU), (.4, 0, -1), True, 4, 6, 1.3)
# ---- bracos, manoplas e punhos
bra = lambda t: (t.cor(RX), t.cor(RXE, volta(t, 235) > .35), t.img)[-1]
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((42, 1012, 228, 15, 19), (56, 1013, 248, 16, 18), (67, 1016, 270, 14, 15), (75, 1018, 288, 12, 13), (88, 1012, 306, 13, 13.5), (102, 1007, 326, 10, 11), (110, 1004, 338, 9, 10), (112, 1003, 344, 9, 10))], (289, 336), bra, 1.5, 11)
def man(t): e = t.r > .5; t.cor(PE); t.cor(TU, ~e); t.cor(TUE, ~e & (t.c > .62)); t.cor(PEE, e & (t.c > .62)); t.cor(CR, (t.r < .15) | (t.r > .86) | (abs(t.r - .5) < .07)); t.cor(CRE, t.c > .995); return t.img
cano(m, p, K, 'antebraco', (74, 1018, 288), (110, 1004, 338), ((.0, 19, 12), (.35, 19.5, 3), (.68, 16.5, 0), (.98, 14, 0)), (-175, 175), 4, man, 15, 1.7)
petala(m, p, K, 'antebraco', [(82, 1026, 302, 9), (90, 1040, 316, 8), (94, 1052, 340, 0)], fp, (.8, .5, -.4), True, 4, 4, 1.4)
punho_v(m, p(*MD), K, .92, -1, roxo, roxo); c = V(*p(113, 1001, 350)); elip(m, 'mao_E', c, (15 * K, 16 * K, 14 * K), roxo, False, 10)
for i in range(4): x = (i - 1.5) * 7.4; m.tubo('mao_E', [(*(c + V(x, 9 - abs(x) * .2, 6) * K), 4.6 * K, 4.6 * K), (*(c + V(x, 6, 15) * K), 5 * K, 5 * K), (*(c + V(x, -5, 17) * K), 5 * K, 5 * K), (*(c + V(x, -12, 9) * K), 4.4 * K, 4.4 * K)], roxo, 7, (1, 0, 0), livre=True)
fio(m, 'mao_E', [c + V(*q) * K for q in ((-14, 4, 4), (-13, -4, 14), (-3, -7, 20))], 4.4 * K, roxo, False, 7)
# ---- ombros de penas e asas de vareta
for L, c_, w in (([(36, 1004, 270, 9), (56, 1000, 288, 12), (64, 1002, 318, 0)], fc, (.6, 0, 1)), ([(46, 1022, 262, 10), (62, 1028, 290, 12), (70, 1032, 326, 0)], ft, (1, 0, 0)), ([(30, 984, 232, 12), (52, 976, 256, 14), (62, 980, 292, 0)], fpt, (.5, .2, 1)), ([(28, 990, 222, 12), (58, 982, 236, 15), (82, 990, 268, 0)], fp, (.5, .5, .9)), ([(26, 1002, 214, 12), (54, 1000, 218, 16), (82, 1008, 244, 0)], fp, (.4, .9, .3)), ([(30, 1030, 218, 13), (54, 1040, 238, 16), (74, 1050, 276, 0)], fp, (.5, .5, -.8)), ([(14, 1040, 216, 12), (26, 1054, 250, 15), (32, 1058, 296, 0)], fpt, (.3, .3, -1))): petala(m, p, K, 'braco' if L[0][0] > 40 else 'ombro', L, c_, w, True, 4, 7, 1.4)
for L, c_ in (([(72, 1050, 246, 9), (94, 1060, 282, 13), (108, 1066, 328, 0)], ft), ([(62, 1048, 250, 9), (74, 1058, 290, 12), (82, 1064, 336, 0)], ft), ([(74, 1048, 228, 10), (104, 1058, 260, 14), (124, 1064, 304, 0)], fpt), ([(76, 1048, 217, 10), (112, 1056, 238, 14), (136, 1062, 276, 0)], fp), ([(76, 1046, 208, 8), (114, 1052, 217, 12), (142, 1058, 246, 0)], fp)): petala(m, p, K, 'asa', L, c_, (.25, .3, 1), True, 4, 6, 1.4)
va3 = lambda L, r: fio(m, 'asa', [p(*q) for q in SV(L)], r * K, creme, True, 6)
va3([(44, 1042, 232), (60, 1045, 214), (76, 1045, 203)], 4.2); va3([(76, 1045, 203), (98, 1047, 205), (118, 1050, 217), (134, 1054, 238)], 3.2); va3([(76, 1045, 203), (86, 1045, 232), (91, 1048, 262), (92, 1052, 294)], 2.8)
for q, r in (((76, 1045, 203), 5.6), ((87, 1045, 236), 4.2), ((92, 1052, 295), 4)): elip(m, 'asa', p(*q), (r * K,) * 3, creme, True, 8)
# ---- pernas, joelheiras e grevas
def per(t): Y = R.Y(t.y); t.cor(RX); u = (Y - 370) / 40; t.cor(PE, (abs(volta(t, 60)) < .8 - abs(u)) & (volta(t, 60) > -.5) & (Y < 404)); t.cor(RXE, volta(t, 230) > .35); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((22, 1010, 336, 19, 26), (35, 1007, 358, 26, 31), (45, 1005, 382, 25, 28), (53, 1007, 404, 17, 19), (57, 1010, 424, 15, 17), (61, 1013, 450, 11, 13), (63, 1015, 474, 10.5, 12), (65, 1015, 490, 13, 14), (66, 1014, 498, 13, 15))], (407, 484), per, 1.6, 13)
def gre(t): t.cor(TU); t.cor(TUE, t.c > .60); t.cor(CR, (t.r < .15) | (t.r > .90) | (abs(t.c - .5) < .012) | (t.c < .05) | (t.c > .95)); t.cor(CRE, t.c > .995); return t.img
cano(m, p, K, 'canela', (55, 1007, 408), (64, 1015, 490), ((-.02, 23, 26), (.20, 21, 8), (.50, 15.5, 0), (.78, 13.4, 0), (1., 18.5, -10)), (-140, 140), 4, gre, 15, 1.7)
elip(m, 'pe', p(66, 1012, 504), (15 * K, 14 * K, 18 * K), roxo, True, 10)
for dx, dz, g in ((-.62, .80, 1.), (0, 1., 1.12), (.72, .72, 1.), (.10, -.95, .86)):
    d = uni(V(dx, 0, dz)); c = V(*p(66, 1010, 508)); q = lambda s, h, r: (*(c + d * s * g * K + V(0, h * K, 0)), r * K, r * K)
    m.tubo('pe', [q(4, 2, 10), q(18, 3, 10.5), q(30, 1, 10), q(38, -3, 8)], roxo, 8, (0, 1, 0), True, 1.2); m.tubo('pe', [q(30, 1.5, 9.4), q(41, 1, 8.8), q(52, -4, 6), q(61, -15.4, 0)], creme, 8, (0, 1, 0), True, 1.4, tampa=False)
# ---- cordao com dois losangos
fio(m, 'cauda1', [p(*q) for q in SV([(28, 1040, 352), (52, 1054, 364), (74, 1060, 388), (96, 1060, 394), (112, 1058, 408)])], 4 * K, mag, False, 7); no_bola(m, 'cauda2', p(113, 1058, 412), 9 * K, *_MG, (0, 0, 1), False, .9)
for s in (-1, 1): lamina(m, 'cauda2', [(*p(113 + s * 3, 1058, 418), 1.5 * K), (*p(113 + s * 13, 1058 + 2 * s, 452), 11 * K), (*p(113 + s * 17, 1058 + 2 * s, 468), 10 * K), (*p(113 + s * 22, 1058 + 3 * s, 498), .5 * K)], 4 * K, folha_(*_TU, *_CR, .20), (0, 0, 1), .012, False, 1.8)
# ---- balanca-arma (h = pontos acima da mao)
q_ = lambda h, r=0., a=0., X=0.: (*p(MD[0] + a, MD[1] + X, MD[2] - h), r * K, r * K)
m.tubo('lanca', [q_(-168, 6), q_(238, 6)], pena, 9, (0, 0, 1), livre=True, dens=.8)
for h in (-30, 34, 108, 172): m.tubo('lanca', [q_(h - 5, 6.4), q_(h - 4, 8.4), q_(h + 4, 8.4), q_(h + 5, 6.4)], creme, 10, (0, 0, 1), livre=True)
m.tubo('lanca', [q_(-160, 7), q_(-164, 8.4), q_(-168, 7), q_(-170, 9), q_(-184, 0)], creme, 8, (0, 0, 1), livre=True, tampa=False); m.tubo('lanca', [q_(236, 7), q_(240, 8.4), q_(248, 7), q_(251, 9), q_(280, 0)], creme, 8, (0, 0, 1), livre=True, tampa=False)
tv = lambda x, y, r, r2=None: (*q_(215 + y, 0, x)[:3], r * K, (r2 or r) * K); m.tubo('trave', [tv(-76, -5, 3.4), tv(-50, -5, 4), (tv(-24, -3, 6)), tv(-10, 0, 13, 9), tv(10, 0, 13, 9), tv(24, -3, 6), tv(50, -5, 4), tv(76, -5, 3.4)], creme, 9, (0, 1, 0), livre=True)
for x in (-80, 80): elip(m, 'trave', tv(x, -4, 0)[:3], (7 * K,) * 3, creme, False, 9)
for z in (-1, 1): m.tubo('trave', [(*q_(215, 0, 0, z * w)[:3], r * K, r * K) for w, r in ((6, 11.5), (11, 11.5), (13, 9.5), (13.2, 5.5), (15.6, 5), (16, 0))], turq, 12, (0, 1, 0), livre=True, tampa=False)
def pra(t): t.cor(PE); g = (np.degrees(np.arctan2(t.x - q_(0, 0, x0)[0], t.z - q_(0)[2])) + 45) % 90; t.cor(TU, abs(g - 45) < 22); t.cor(TUE, (abs(g - 45) < 22) & (g > 45)); return t.img
for o, x0 in (('prato1', -65), ('prato2', 65)):
    elip(m, o, q_(204, 0, x0)[:3], (4.6 * K, 7 * K, 4.6 * K), creme, False, 8); C = [(42 * np.cos(g), 30 * np.sin(g)) for g in np.radians((0, 90, 180, 270))]; pt = lambda k, h: V(*q_(h, 0, x0 + C[k % 4][0], C[k % 4][1])[:3])
    for k in range(4): fio(m, o, [V(*q_(201, 0, x0)[:3]), pt(k, 140)], 1.15 * K, pena, False, 5); fio(m, o, [pt(k, 139), (pt(k, 139) + pt(k + 1, 139)) / 2, pt(k + 1, 139)], 3.2 * K, creme, False, 6); elip(m, o, pt(k, 139), (4.4 * K,) * 3, creme, False, 7)
    m.tubo(o, [(*q_(139, 0, x0)[:3], 40 * K, 28.5 * K), (*q_(136, 0, x0)[:3], 39 * K, 27.5 * K), (*q_(110, 0, x0)[:3], 0, 0)], (lambda x_: lambda t: (t.cor(PE), t.cor(PEE, t.x > q_(0, 0, x_)[0]), t.cor(TU, abs(t.x - q_(0, 0, x_)[0]) < .55 * abs(t.y - q_(110)[1])), t.cor(TUE, (abs(t.x - q_(0, 0, x_)[0]) < .55 * abs(t.y - q_(110)[1])) & (t.x > q_(0, 0, x_)[0])), t.img)[-1])(x0), 4, (1, 0, 0), livre=True, dens=1.6)
# ---- cabeca de coruja: elmo roxo e mascara creme de quina
def cara(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(PE); t.cor(PEE, (X > 1018) | (t.n[..., 1] < -.4)); t.cor(TU, (X < 1004) & (Y < 190) & (abs(a - np.interp(Y, (174, 180, 190), (15, 9, 1))) < 1.5)); return t.img
cranio(m, R, [(171, 1010, 1010, 0), (175, 1024, 995, 14), (183, 1031, 986, 21), (192, 1033, 981, 25), (201, 1032, 980, 24), (209, 1028, 983, 19), (216, 1022, 989, 14), (222, 1008, 1008, 0)], cara, 3.6)
MA = (0, 6, 13, 22, 34); M0 = [(0, 976, 194), (6, 976.5, 191), (13, 978.5, 188), (22, 984, 185), (34, 998, 180)]; M1 = [(0, 973, 204), (6, 975, 201.5), (13, 978, 198.5), (22, 984, 196), (32, 997, 193)]; M2 = [(0, 977, 224), (6, 979.5, 219), (12, 983, 214), (19, 989, 209), (27, 999, 203)]
def masc(t): a, Y = abs(t.x) / K, R.Y(t.y); t.cor(CR); t.cor(CRE, (Y > 208 - .1 * a) & (a > 3) | (a > 27)); t.cor(TINTA, poli(a, Y, [(4, 203.5), (6.5, 196), (14, 191.5), (23, 189.5), (20.5, 198.5), (13, 203.5)])); t.cor(CRE, t.c > .996); return t.img
GM = grade(m, p, K, 'cabeca', [M0, M1, M2], masc, (.2, 0, 1), 3, 3.4)
petala(m, p, K, 'cabeca', [(1.5, 973.5, 195, 3), (12, 975.5, 189, 4.4), (24, 982, 183.5, 3.8), (38, 998, 176, 0)], folha_(*_PE, *_CR, .16), (.2, .5, 1), True, 3, 2, 2.4)
mecha(m, 'cabeca', R, [(0, 978, 197, 5), (0, 968, 201, 4.8), (0, 963, 208, 3.4), (0, 965, 217, 0)], lambda t: (t.cor(CR), t.cor(TU, R.Y(t.y) < 207), t.img)[-1], .85, False, 7, 2.2)
for L, c_ in (([(10, 992, 180, 6), (20, 996, 171, 6.4), (27, 1002, 158, 0)], pena), ([(16, 998, 182, 5), (26, 1008, 176, 5.4), (32, 1016, 167, 0)], creme), ([(20, 1008, 186, 7), (30, 1024, 184, 7), (36, 1042, 178, 0)], pena), ([(20, 1010, 196, 7), (28, 1028, 198, 7), (33, 1048, 196, 0)], pena), ([(17, 1010, 206, 7), (25, 1028, 210, 7), (28, 1046, 214, 0)], pena), ([(12, 1022, 212, 7), (17, 1036, 222, 7), (19, 1048, 236, 0)], roxo), ([(6, 1004, 176, 6), (8, 1024, 169, 6), (9, 1046, 164, 0)], pena), ([(8, 1022, 188, 8), (10, 1038, 192, 8), (11, 1056, 196, 0)], pena)): mecha(m, 'cabeca', R, [(x * K, X, Y, r) for x, X, Y, r in L], c_, .6, True, 6, 1.4)
# ---- movimento: vigia de balanca em pe; baixa o prato e ergue a guarda
cs, fs = repouso(m); FD = lambda b=0.: aponta(m, 'D', (.42, -.90, .05 + .02 * b), (.93, -.20 + .03 * b, .30)); firme = lambda f=0., b=0.: {**aponta(m, 'E', cs, (fs[0], fs[1], fs[2] + .04 * b)), **FD(b)}; pr = lambda x, z=0: {'prato1': (-x, 0, -z), 'prato2': (-x, 0, -z)}
def golpe_(Z, pn):
    Z = {**Z, **firme()}; Lm = lambda c, f, pose: mira(m, pose, 'D', c, f)
    arma = {**mira(m, Lm((.70, .35, -.40), (.40, .85, .25), {**pes((.06, 0, .22, 0), (.10, 0, -.28, 8)), 'baixa': .22, 'leva': -.05, 'quadril': (0, -18, 0), 'tronco': (-8, -20, 0), 'cabeca': (6, 34, 0)}), 'E', (.50, -.50, .70), (-.20, .35, .90)), 'lanca': (-26, 0, 0), 'trave': (0, 0, 14), **pr(-26, 14), **par('asa', 0, 18, 8)}
    bate = {**mira(m, Lm((.20, -.25, .95), (-.05, -.20, .98), {**pes((.06, 0, .58, 0), (.10, 0, -.50, 28)), 'baixa': .36, 'leva': .10, 'quadril': (4, 20, 0), 'tronco': (18, 26, 0), 'cabeca': (-18, -42, 0)}), 'E', (.80, -.45, -.38), (.50, -.70, .20)), 'lanca': (66, 0, 0), 'trave': (0, 0, -18), **pr(66, -18), **par('asa', 0, -16, 14)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'baixa': .28, 'lanca': (-34, 0, 0), **pr(-34, 14)}), (.48, bate, 'bate'), (.66, {**bate, 'leva': .11}), (.86, {**Z, 'baixa': .14}), (1, Z))
ra = lambda f, a, b: float(np.clip((f - a) / b, 0, 1))
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=19, pesado=.4, cenas=dict(ataque=golpe_), troca=dict(espera=lambda f: firme(f, S(f)), andar=lambda f: {**FD(S(f, 2)), 'lanca': (10, 0, 0), **pr(10)}, dano=lambda f: {**FD(), 'lanca': (24 * np.sin(np.pi * ra(f, 0, 1)) ** .6, 0, 0), **pr(24 * np.sin(np.pi * ra(f, 0, 1)) ** .6)}, vitoria=lambda f: {**aponta(m, 'D', (.80, .10, .20), (.50, .85, .10)), 'trave': (0, 0, 10 * S(f)), **pr(0, 10 * S(f)), **par('asa', 0, -10 * abs(S(f)), 12 * abs(S(f)))}, queda=lambda f: {**FD(), 'lanca': (70 * ra(f, .12, .22), 0, 0), **pr(24 * ra(f, .12, .22)), **par('asa', 0, 14 * ra(f, .12, .22), -8 * ra(f, .12, .22)), 'cauda1': (30 * ra(f, .12, .25), 0, 0), 'pano2': (36 * ra(f, .12, .25), 0, 0)}), tempos=dict(ataque=1.5), mexe={'asa': (1, 4, 3), 'saia': (2, 0, 2), 'pano': (3, 0, 0), 'pano2': (3, 0, 0), 'cauda1': (4, 0, 4), 'cauda2': (6, 0, 6), 'prato1': (3, 0, 4), 'prato2': (3, 0, -4)})
nivela(m, 'lanca'); saia_segue(m, ['pano'], ['saia'], ['pano2'], teto=45)
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 17, 8.4 * K, 4.6 * K; q0 = [V(*p(*x)) for x in (M1[1], M1[2], M1[3], M0[2], M2[2])]; OC = q0[1] + (q0[3] - q0[1]) * .12; NO = uni(np.cross(q0[2] - q0[0], q0[3] - q0[4])); NO = NO if NO[2] > 0 else -NO; NO = uni(NO * V(1, .4, 1)); OC = OC + NO * .0008; print('olho', OC, NO)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'ffb81c', 'c79a74', '1c0c20', (-.022, .0015, .0026, .0038, .0046))
MED = rv.medidas('guerreiroBalanca', OC, NO, KO, iris=[[255, 214, 90], [255, 178, 22], [186, 100, 10]], longe=4.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 10, .0045)
CARAS = rv.caras(dict(abre=1.45, bravo=.8, pupila=.45, boca=0, sorriso=0), bravo=dict(bravo=1.4), dormindo=dict(arco=.2))
for c_ in CARAS.values(): c_['boca'] = 0      # bico fechado
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
