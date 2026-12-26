"""188 Rolandor, adulto: cavaleiro serpente de elmo de dragao, ombreiras de cabeca de dragao, faixas de prata em bico, corpo listrado de creme, carmim e verde enrolado no chao, asa-capa em vara de bambu, espadao de guarda, corneta de alerta e rabiola de tres pontas; boca so em traco, sem cavidade.
Medidas lidas na ficha com regua (perfil para a direita; frente com centro em X=330)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from alado_vivo import *
from chas_vivo import cranio
from canino_vivo import ReguaD
from etrusco import tranca
from corpos import *
from general_vivo import borda, gola
from potro import mecha
import serpente as sp
_VD, _VM, _CR, _PR, _OU = ('1a5c38', '0e3a24'), ('b81c38', '741024'), ('f4e8d8', 'cdbcaa'), ('dcdce2', '9c9ca8'), ('f0b030', 'b0761a')
verde, verm, creme, prata, ouro = (dupla(*c) for c in (_VD, _VM, _CR, _PR, _OU)); VD, VDE, VM, VME, CR, CRE, PR, PRE, OU, OUE, TINTA = map(c1, (*_VD, *_VM, *_CR, *_PR, *_OU, '0e1214'))
R = ReguaD(.0022, 895, 719); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Rolandor', (1024, 1024), 15000, min_tri=300)
m.osso('tronco', None, p(0, 895, 640)); m.osso('pescoco1', 'tronco', p(-38, 885, 530)); m.osso('pescoco2', 'pescoco1', p(0, 905, 385)); m.osso('cabeca', 'pescoco2', p(0, 905, 158)); m.osso('braco', 'pescoco2', p(108, 893, 205), True); m.osso('antebraco', 'braco', p(157, 885, 290), True); m.osso('mao', 'antebraco', p(172, 916, 346), True)
m.osso('capa', 'pescoco2', p(62, 850, 190), True); m.osso('espada', 'mao_D', p(-175, 930, 365)); m.osso('corneta', 'mao_E', p(175, 930, 365)); m.osso('fita1', 'tronco', p(115, 1010, 535)); m.osso('fita2', 'fita1', p(200, 1072, 596))
# ---- corpo de serpente: ponta do rabo, rolo no chao e tronco que sobe
PT = [(112, 1008, 536, 13, 13), (122, 988, 566, 34, 34), (112, 935, 612, 60, 60), (78, 862, 638, 76, 76), (12, 818, 641, 78, 78), (-52, 846, 641, 78, 78), (-64, 912, 641, 78, 78), (-12, 962, 641, 78, 78), (62, 948, 640, 76, 76), (80, 890, 625, 70, 70), (40, 846, 606, 66, 66), (-14, 842, 586, 62, 62), (-48, 864, 556, 58, 56), (-50, 886, 520, 55, 52), (-36, 898, 480, 53, 47), (-14, 903, 438, 54, 45), (0, 905, 395, 56, 46), (0, 905, 350, 59, 48), (0, 902, 300, 66, 54), (0, 899, 250, 76, 60), (0, 897, 210, 78, 56), (0, 899, 180, 54, 42), (0, 905, 158, 24, 24), (0, 908, 134, 19, 19)]
rad = lambda a, X: ((a - 12), -.25 * 78, (X - 890)); BAR = [rad(a, X) if i < 12 else (0, .1, 60) for i, (a, X, Y, u, v) in enumerate(PT)]; BAR[12] = (-30, 0, 45)
c = sp.Corpo(m, ['tronco', 'pescoco1', 'pescoco2'], [p(-49, 872, 538), p(-2, 905, 395)], [(*p(a, X, Y), u * K, v * K) for a, X, Y, u, v in PT], [uni(V(*b)) for b in BAR], .06)
s1 = c.perto(p(0, 903, 320))
def lista(t):
    g = t.ang * t.lado / 360; k = ((t.s / .62 + g * 1.0) * 1.0) % 1; e = (t.n[..., 1] < -.35); t.cor(CR); t.cor(CRE, e); r_ = (k > .36) & (k < .66); t.cor(VM, r_); t.cor(VME, r_ & e); v = k >= .66; t.cor(VD, v); t.cor(VDE, v & e)
    al = t.s > s1; t.cor(VD, al); t.cor(VDE, al & (t.ang > 100)); f = al & (t.ang > 48) & (t.ang < 82) & (t.s < s1 + .24); t.cor(VM, f); t.cor(VDE, al & (t.s > c.s[-1] - .05)); return t.img
c.pele(lista, 14, 1.5)
# ---- faixas de prata em bico
YT = np.array([(q[2], q[0], q[1], q[3], q[4]) for q in PT[12:]][::-1]); eixo = lambda Y: [np.interp(Y, YT[:, 0], YT[:, i]) for i in range(1, 5)]
def pr_(t): t.cor(PR); t.cor(PRE, (t.r > .62) | (t.c < .24)); t.cor(TINTA, t.beira < 0); return t.img
def faixa(o, Y, h, bico, sobe=16, gira=0., abre=9, larga=1., ang=128):
    G = []
    for r in (0, .5, 1):
        l = []
        for g in np.linspace(-ang, ang, 15):
            q = np.radians(g); f = max(0, np.cos(q)); y = Y + h * (r - .5) + bico * f ** 2.4 * (.35 + .65 * r) - sobe * (abs(g) / ang) ** 3; a, X, u, v = eixo(np.clip(y, 140, 556)); w = q + np.radians(gira); e = 5 + abre * r + 7 * (abs(g) / ang) ** 4; l.append(p(a + (u * larga + e) * np.sin(w), X + (v * larga + e) * np.cos(w), y))
        G.append(l)
    chapa(m, o, G, 5 * K, pr_, (0, 0, 1), False, 1.5)
faixa('pescoco2', 318, 15, 52, 22, ang=104); faixa('pescoco2', 384, 17, 58, 24, ang=104); faixa('pescoco1', 458, 18, 60, 26, gira=-6, ang=104); faixa('pescoco1', 526, 20, 56, 28, gira=-14, ang=104)
for Y, o in ((338, 'pescoco2'), (400, 'pescoco2'), (478, 'pescoco1')): faixa(o, Y - 6, 15, 36, 10, 180, 7, 1., 72)
def big(t): t.cor(PR); t.cor(PRE, (t.c > .5) | (t.r > .8)); return t.img
petala(m, p, K, 'tronco', [(6, 1036, 588, 1), (2, 1052, 612, 78), (6, 1056, 640, 52), (14, 1046, 706, 0)], big, (0, .12, 1), False, 6, 16, 1.6)
# ---- peitoral, gola e gorjal
def pei(t): t.cor(VD); t.cor(VDE, t.c > .60); b = (t.r > .80) | (t.r < .10); t.cor(PR, b); t.cor(PRE, (t.r > .80) & (t.c > .5)); t.cor(VDE, t.c > .995); return t.img
chapa(m, 'pescoco2', [[p(*q) for q in l] for l in ([(0, 950, 176), (34, 946, 172), (62, 926, 168), (74, 896, 172)], [(0, 972, 206), (38, 966, 202), (72, 940, 200), (88, 896, 206)], [(0, 978, 238), (40, 970, 234), (74, 942, 232), (88, 896, 238)], [(0, 966, 272), (34, 960, 258), (64, 938, 246), (80, 896, 250)], [(0, 958, 304), (28, 954, 280), (58, 934, 258), (76, 896, 262)])], 6 * K, pei, (0, 0, 1), True, 1.9)
chapa(m, 'pescoco2', [[p(*q) for q in l] for l in ([(0, 842, 172), (44, 846, 170), (74, 894, 176)], [(0, 828, 216), (48, 834, 212), (86, 894, 216)], [(0, 836, 268), (36, 842, 252), (76, 894, 250)])], 6 * K, pr_, (0, 0, -1), True, 1.4)
gola(m, p, K, 905, 1, [(146, 25, 26, 0), (160, 33, 34, 4), (176, 50, 44, 8)], borda(*_VM, *_PR, .22), 'pescoco2', 5)
# ---- cabeca: elmo de dragao, viseira funda e mandibula de prata
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(PR); t.cor(PRE, (t.n[..., 1] < -.35) | (X < 902)); f = X > 906; y1 = 116 + .10 * (X - 940) * 0 - .20 * a; t.cor(TINTA, f & (Y > y1) & (Y < y1 + 11)); q = f & (Y > 127) & (X > 912); t.cor(TINTA, q & (abs(Y - 134 + .18 * a) < .8)); t.cor(TINTA, q & (abs(Y - 142 + .22 * a) < .7)); t.cor(TINTA, q & (Y > 127) & (Y < 148) & (abs(a - 9) < .6)); t.cor(VD, (X < 898) & (Y > 112)); return t.img
cranio(m, R, [(95, 916, 916, 0), (98, 894, 938, 16), (106, 886, 952, 23), (116, 884, 955, 24.5), (126, 886, 953, 24), (137, 890, 950, 21.5), (147, 895, 943, 17.5), (154, 902, 930, 11), (157, 916, 916, 0)], cara, 4.6)
def bic(t): t.cor(PR); t.cor(PRE, t.n[..., 1] < -.1); t.cor(TINTA, (R.X(t.z) > 960) & (abs(abs(t.x) / K - 4) < 1.4) & (t.n[..., 1] > 0)); return t.img
m.tubo('cabeca', [(*p(0, 898, 100), 14 * K, 6 * K), (*p(0, 922, 101), 23 * K, 10 * K), (*p(0, 944, 106), 21 * K, 9 * K), (*p(0, 962, 112), 13 * K, 7.5 * K), (*p(0, 973, 117), 6 * K, 5 * K), (*p(0, 977, 122), 0, 0)], bic, 10, (0, 1, 0), livre=True, dens=3.6)
for q, k in (([(20, 912, 108, 8), (27, 884, 98, 9), (33, 862, 82, 6), (36, 850, 62, 0)], dupla(*_VD)), ([(16, 930, 100, 6), (21, 906, 91, 7), (24, 888, 76, 0)], prata), ([(0, 938, 98, 6), (0, 912, 88, 7), (0, 888, 74, 0)], prata), ([(22, 916, 122, 6), (29, 892, 122, 7), (32, 868, 114, 0)], prata), ([(19, 918, 136, 5), (25, 898, 142, 6), (27, 878, 142, 0)], prata)): mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], k, .6, q[1][0] > 0, 7, 1.6)
# ---- ombreiras de cabeca de dragao, bracos e manoplas
DC, DE = V(*p(112, 928, 178)), uni(V(-.60, -.46, .74)); DV = V(.45, 1, 0); DV = uni(DV - DE * (DV @ DE)); DU = np.cross(DV, DE); DU = DU if DU[2] > 0 else -DU; kd = .00255; dq = lambda s, y, x=0.: tuple(DC + (DE * s + DV * y + DU * x) * kd)
def drg(t):
    r = (t.p - DC) / kd; s, x, y = r @ DE, abs(r @ DU), r @ DV; t.cor(PR); t.cor(PRE, (y < -7 - .10 * s) | (y > 20) & (x < 9)); t.cor(TINTA, poli(s, y, [(0, 21), (22, 15), (46, 1), (40, -4), (22, 2), (4, 11)]) & (x > 9)); t.cor(c1('5cd8dc'), poli(s, y, [(10, 16), (24, 11), (38, 1), (26, 4), (13, 11)]) & (x > 9))
    t.cor(TINTA, (s > 4) & (abs(y + 15 + 2.2 * abs(((s / 8) % 1) * 2 - 1)) < 1.1)); t.cor(TINTA, (abs(s - 61) < 3) & (abs(y + 3 + .4 * (s - 61)) < 1.3) & (x > 4)); return t.img
m.tubo('braco', [(*dq(s, y), a * kd, b * kd) for s, y, a, b in ((-44, 0, 26, 22), (-6, 6, 37, 30), (22, 5, 34, 23), (40, -4, 26, 17), (58, -10, 20, 13), (69, -15, 11, 8), (74, -19, 0, 0))], drg, 12, tuple(DV), True, 2.6)
for P_ in (((36, 13, 10, 8), (6, 34, 12, 9), (-40, 50, 14, 0)), ((14, 24, 16, 9), (-16, 44, 16, 9), (-52, 60, 20, 0)), ((-10, 22, 24, 11), (-36, 36, 27, 10), (-60, 44, 36, 0)), ((-14, 2, 32, 12), (-40, 8, 42, 11), (-62, 8, 54, 0)), ((-6, -14, 32, 10), (-32, -20, 42, 10), (-62, -34, 56, 0)), ((14, -18, 26, 8), (-10, -32, 34, 8), (-46, -52, 46, 0))):
    for x in (1, -1): m.tubo('braco', [(*dq(s, y, x * w), a * kd, a * .42 * kd) for s, y, w, a in P_], prata, 5, tuple(DU), True, 1.4, tampa=False)
petala(m, p, K, 'braco', [(92, 900, 200, 24), (134, 896, 212, 38), (166, 890, 250, 0)], folha_(*_PR), (.6, 1, .1), True, 6, 12, 1.4)
def man(t): Y = R.Y(t.y); t.cor(VM); t.cor(VME, volta(t, 240) > .4); q = Y > 262; t.cor(VD, q); t.cor(VDE, q & (volta(t, 240) > .4)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((100, 894, 196, 26, 30), (122, 892, 224, 31, 34), (140, 888, 256, 28, 31), (155, 886, 288, 25, 28), (164, 897, 314, 24, 26), (171, 912, 340, 18, 20), (174, 924, 356, 16, 17))], (290, 344), man, 1.6, 12)
aneis(m, 'braco', [p(120, 892, 222), p(129, 890, 238), p(138, 888, 252)], 1, 36 * K, verm)
cano(m, p, K, 'antebraco', (154, 886, 282), (173, 918, 350), ((-.16, 36, 26), (.22, 34, 4), (.60, 27, -4), (.96, 25, -10)), (-172, 172), 5, lambda t: (t.cor(PR), t.cor(PRE, t.c > .62), t.cor(VD, (t.r > .36) & (t.r < .66)), t.cor(VDE, (t.r > .36) & (t.r < .66) & (t.c > .62)), t.img)[-1], 13, 1.6)
for s in (1, -1): punho_v(m, p(175 * s, 930, 365), K, 1.25, s, prata, prata)
# ---- espadao em pe
q_ = lambda Y, r, r2: (*p(-175, 930, Y), r * K, r2 * K); m.tubo('espada', [q_(334, 7, 7), q_(420, 7, 7)], verm, 8, (0, 0, 1), livre=True); elip(m, 'espada', p(-175, 930, 330), (10 * K,) * 3, prata, False, 8)
m.tubo('espada', [q_(440, 24, 7), q_(672, 21, 6), q_(708, 0, 0)], lambda t: (t.cor(PR), t.cor(PRE, t.x / K > -175), t.img)[-1], 4, (0, 0, 1), livre=True, dens=1.6, tampa=False)
for s in (1, -1): lamina(m, 'espada', [(*p(-175 + s * d, 930, Y), w * K) for d, Y, w in ((0, 430, 16), (24, 418, 15), (46, 424, 10), (62, 450, .5))], 16 * K, folha_(*_PR), (0, 0, 1), 8 * K, False, 1.4)
lamina(m, 'espada', [(*p(-175, 930, Y), w * K) for Y, w in ((412, 12), (440, 26), (484, .5))], 20 * K, folha_(*_PR, *_VD, .24), (0, 0, 1), 8 * K, False, 1.8)
# ---- corneta de alerta (boca para fora e para cima)
hc, d = V(*p(175, 930, 365)), uni(V(.58, .74, .34)); e = lambda s, r: (*(hc + d * s * K), r * K, r * K); T5 = [tuple(d)] * 9
m.tubo('corneta', [e(-92, 2), e(-78, 7), e(-70, 5), e(-60, 9), e(-51, 6.5), e(-40, 11), e(-30, 8), e(-18, 13), e(-8, 11)], verm, 9, (0, 0, 1), livre=True, tang=T5)
def cor_(t): s = ((t.p - hc) @ d) / K; t.cor(PR); t.cor(PRE, t.n[..., 1] < -.25); w_ = abs(t.n @ uni(np.cross(d, V(0, 0, 1)))); z_ = t.n[..., 2] > 0; t.cor(TINTA, z_ & poli(s, w_, [(8, .55), (22, .50), (40, .72), (24, .86)])); t.cor(c1('5cd8dc'), z_ & poli(s, w_, [(14, .62), (23, .58), (34, .72), (24, .78)])); return t.img
m.tubo('corneta', [e(-12, 12), e(8, 20), e(30, 22), e(48, 17), e(62, 19)], cor_, 9, (0, 0, 1), livre=True, tang=T5[:5]); m.tubo('corneta', [e(58, 17), e(80, 24), e(100, 36), e(114, 50)], verm, 14, (0, 0, 1), livre=True, tang=T5[:4], tampa=False); m.tubo('corneta', [e(110, 49), e(115, 54), e(119, 50), e(112, 44), e(92, 26), e(80, 4)], lambda t: (t.cor(VME), t.cor(PR, ((t.p - hc) @ d) / K > 111.5), t.img)[-1], 14, (0, 0, 1), livre=True, tang=T5[:6], tampa=False)
w = uni(np.cross(d, V(0, 0, 1))); [lamina(m, 'corneta', [(*(hc + (d * a + w * b * s + V(0, 0, 1) * z) * K), r * K) for a, b, z, r in L], 4 * K, folha_(*_PR), (0, 0, 1), 3 * K, False, 1.4) for s in (1, -1) for L in ([(6, 14, 8, 9), (34, 26, 8, 10), (72, 40, 4, .5)], [(20, 12, 14, 8), (50, 18, 16, 8), (88, 22, 18, .5)])]
# ---- asa-capa em vara de bambu
TO = [(290, 719, 318), (291, 727, 238), (246, 755, 137), (194, 786, 82), (135, 812, 55), (62, 848, 184)]; BA = [(284, 711, 628), (212, 748, 500), (152, 775, 470), (104, 800, 410), (84, 822, 330), (60, 845, 300)]
def pano(t): t.cor(VD); t.cor(VDE, ((t.c * 5) % 1 > .62) & (t.r > .06)); return t.img
chapa(m, 'capa', [[p(*(misto(a, b, r) + np.array((0, 7 * (-1) ** i * r, 0)))) for i, (a, b) in enumerate(zip(TO, BA))] for r in np.linspace(0, 1, 6)], 4 * K, pano, (.1, 0, -1), True, 1.2)
haste(m, p, K, 'capa', [(62, 848, 186), (92, 836, 140), (118, 822, 92), (135, 812, 55)], 7, ouro, (1,), 11); haste(m, p, K, 'capa', [(135, 812, 55), (194, 784, 82), (246, 755, 137), (278, 738, 190), (291, 727, 240), (293, 720, 296), (290, 716, 350)], (7, 5.5), ouro, (2, 4, 6), 10); haste(m, p, K, 'capa', [(290, 716, 350), (292, 713, 480), (284, 711, 630)], (3, .5), verde)
no(m, 'capa', p(63, 848, 184), 11 * K, ouro, (.5, .8, 0), True, 8); no_laco(m, 'capa', p(135, 806, 52), 17 * K, 6 * K, ouro, (.2, .1, -1), 4, True); no(m, 'capa', p(135, 812, 55), 14 * K, ouro, (1, 0, 0), True, 9)
# ---- rabiola que estabiliza
no(m, 'tronco', p(113, 1010, 536), 18 * K, ouro, (.5, .6, .6), False, 10); tranca(m, 'fita1', [p(118, 1014, 530), p(150, 1034, 536), p(180, 1056, 564), p(200, 1072, 596)], 9 * K, verm, 15 * K); no_laco(m, 'fita2', p(203, 1078, 606), 15 * K, 5.4 * K, verm, (.4, 0, 1), 4); elip(m, 'fita2', p(203, 1074, 606), (13 * K,) * 3, verm, False, 9)
for dx, dX, g in ((-28, -6, -14), (6, 4, 2), (48, 16, 20)):
    a = p(203 + dx * .6, 1076 + dX * .6, 638); friso(m, 'fita2', [p(203, 1076, 610), a], 4 * K, verm, False, 5); elip(m, 'fita2', a, (6 * K, 7 * K, 6 * K), ouro, False, 7)
    m.tubo('fita2', [(*p(203 + dx * k, 1076 + dX * k, Y), u * K, v * K) for k, Y, u, v in ((.62, 640, 5, 4), (.85, 664, 13, 5), (1.05, 698, 15, 3))], prata, 4, (0, 0, 1), livre=True)
# ---- movimento: tronco de serpente, espada de guarda e corneta erguida
E_ = aponta(m, 'E', (.40, -.82, .42), (.10, .62, .74)); D_ = aponta(m, 'D', tuple(uni(V(49, -85, -8))), tuple(uni(V(15, -56, 31)))); A0 = {**E_, **D_}
Pz = lambda a, b, c, esp=0, D=None, pos=(0, 0, 0), **k: {**A0, **(D or {}), 'pescoco1': a, 'pescoco2': b, 'cabeca': c, 'espada': (esp, 0, 0), 'pos': pos, **k}
def golpe(Z):
    Z = Pz((0, 0, 0), (0, 0, 0), (0, 0, 0)); arma = Pz((-8, -8, 0), (-10, -18, 0), (12, 22, 0), -95, aponta(m, 'D', (.70, .10, .70), (.25, .80, .55)), (0, 0, -.03)); alto = Pz((-12, -10, 0), (-14, -22, 0), (18, 28, 0), -200, aponta(m, 'D', (.60, .78, .15), (.10, .95, -.28)), (0, 0, -.05))
    bate = Pz((22, 8, 0), (20, 18, 0), (-30, -20, 0), -78, aponta(m, 'D', (.10, -.10, .99), (-.10, -.12, .99)), (0, 0, .10)); return cena((0, Z), (.18, arma), (.32, alto), (.40, {**alto, 'pescoco2': (-17, -24, 0)}), (.50, bate, 'cai'), (.66, {**bate, 'pescoco1': (24, 8, 0)}), (.84, {**arma, 'espada': (-50, 0, 0), 'pescoco1': (0, 0, 0), 'pescoco2': (0, 0, 0), 'cabeca': (0, 0, 0)}), (1, Z))
def cede(Z):
    Z = Pz((0, 0, 0), (0, 0, 0), (0, 0, 0)); rec = Pz((-10, 5, 4), (-12, 5, 4), (-10, -6, 4), pos=(0, 0, -.04)); t1 = Pz((14, 0, 6), (18, 0, 5), (24, 0, 4)); M = {**aponta(m, 'E', (.45, -.75, .45), (.10, -.55, .82)), **aponta(m, 'D', (.35, -.70, .62), (-.10, -.55, .82))}
    C = {**Pz((40, 4, 8), (38, 0, 6), (24, 0, 6)), **M, 'espada': (-28, 0, 0), 'corneta': (60, 0, 0)}; return cena((0, Z), (.10, rec, 'bate'), (.30, t1), (.52, C, 'cai'), (.60, {**C, 'pescoco1': (36, 4, 8)}, 'bate'), (.72, C), (1, C))
def viva(Z): return lambda f: (lambda h, g: {**Pz((-5 * h + 4 * g, 0, 3 * S(f)), (-6 * h + 4 * g, 0, -3 * S(f)), (-10 * h, 0, 0), -178 + 6 * S(f, 2), aponta(m, 'D', (.62, .70, .30), (.20, .95, .20))), **aponta(m, 'E', (.60, .40 + .2 * h, .55), (.05, .85, .52))})(*pula(f))
brando = lambda k: lambda f: A0
anima_rasteja(m, cenas=dict(ataque=golpe, queda=cede, vitoria=viva), extra={n: (lambda f: A0) for n in ('espera', 'andar', 'dano')}, tempos=dict(ataque=1.5, espera=2.8, andar=1.3), mexe={'capa': (2, 3, 2), 'fita1': (0, 5, 3), 'fita2': (0, 6, 4)})
nivela(m, 'espada'); nivela(m, 'corneta')
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 14, 8.5 * K, 3.4 * K; OC, NO = rv.pousa(m, cara, 13 * K, R.p(0, 0, 119)[1], .010); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, '5cd8dc', '0e1214', '0e1214', (-.022, .0015, .0026, .0038, .0046))
MED = rv.medidas('rolandor', OC, NO, KO, iris=[[190, 255, 250], [92, 220, 224], [36, 150, 170]], longe=4.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 8, .0045)
CARAS = rv.caras(dict(abre=1.45, bravo=.8, pupila=.12, boca=0, sorriso=0), bravo=dict(bravo=1.4), dormindo=dict(arco=.2))
for c_ in CARAS.values(): c_.update(boca=0, pupila=.12)      # boca so em traco; olho de luz
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
