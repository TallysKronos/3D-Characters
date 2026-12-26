"""503 Leapardx: leopardo da selva de juba de folhas, dorso azul-escuro em chamas, garras de foice e cauda que e uma vibora maior que o corpo. Rosto vivo com 10 caras.
Medidas em pontos de dex/pranchas/503_leapardx_volta.png: P(x, y, z) com x a partir do meio, y como no desenho (893 = chao) e z para a frente (perfil: z = x - 470)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, uni
from voo import molde, poli, rabiola
from cenas import *
from pele import Pele
from projeta import Prancha
from lynx import *
U = .00165; P = lambda x, y, z, *r: (x * U, (893 - y) * U, z * U, *[q * U for q in r]); H = (0, 1, 0)
# cor chapada: um tom e uma sombra por material; os brilhos repetem a cor de base de proposito
VD, VDE, VDC, AZ, AZE, AZC, FO, FOE, FOS, RS, RSE, RSC, MA, OS, OSE, OI = map(c1, ('a0d3ac', '6a9f8a', 'a0d3ac', '2c4a6e', '1d3350', '2c4a6e', '3a7f55', '235a3c', '235a3c', 'f29bbd', 'c06f98', 'f29bbd', '7c4a7c', 'fcefd8', 'e0c49e', '2c4a6e'))
A_ = Prancha(os.path.join(AQUI, 'pranchas', '503_leapardx_volta.png'), [('9bd7a5', VD), ('3e6b69', VDE), ('1a3d60', AZ), ('0e2032', AZ), ('fb94bf', RS), ('914a7f', RSE), ('75397a', MA)], U, 893, (138, -1), (470, 1), (827, 1))
m = Mascote('Leapardx', (1024, 1024), 10000)
quadrupede(m, P(0, 580, -116), P(0, 580, -20), P(0, 505, 118), P(50, 590, 98), P(50, 706, 92), P(54, 836, 96), P(46, 600, -116), P(50, 712, -148), P(54, 836, -172))
m.osso('orelha', 'cabeca', P(52, 394, 150), True); m.osso('queixo', 'cabeca', P(0, 474, 170)); m.osso('broto', 'cabeca', P(0, 390, 180)); m.osso('juba', 'cabeca', P(0, 430, 130)); m.osso('laco', 'tronco', P(66, 518, 150)); m.osso('babado', 'tronco', P(0, 560, 196))
# ---- corpo: peito fundo, cintura recolhida, coxa cheia, pata enorme
p = Pele(m, 2600, .0092, .030)
p.gomo('tronco', [P(0, 588, -142, 40, 44), P(0, 580, -108, 58, 58), P(0, 576, -62, 50, 54), P(0, 588, -4, 52, 60), P(0, 594, 66, 66, 74), P(0, 594, 120, 62, 66), P(0, 588, 158, 42, 48)], [('quadril', 0), ('tronco', 2)], frente=H)
p.gomo('pescoco', [P(0, 560, 108, 54, 58), P(0, 512, 128, 42, 48), P(0, 462, 150, 38, 42)], [('tronco', 0), ('cabeca', 2)], .03)
p.gomo('ombro', [P(46, 580, 92, 36, 50), P(56, 630, 100, 36, 38)], 'braco')
p.gomo('braco', [P(56, 632, 100, 34, 37), P(50, 690, 96, 27, 31), P(51, 740, 94, 24, 27), P(53, 790, 95, 23, 25), P(54, 832, 97, 27, 31)], [('braco', 0), ('antebraco', 2), ('mao', 4)], .02)
p.gomo('coxa', [P(40, 588, -108, 40, 54), P(52, 630, -116, 38, 50), P(52, 676, -130, 30, 38), P(50, 716, -154, 24, 27)], [('coxa', 0), ('canela', 3)], .03)
p.gomo('canela', [P(50, 716, -156, 23, 26), P(51, 762, -166, 21, 22), P(53, 812, -170, 22, 23), P(54, 838, -170, 26, 29)], [('canela', 0), ('pe', 3)], .014)
for o, z in (('mao', 122), ('pe', -150)):
    p.gomo('pata', [P(62, 862, z - 18, 34, 27), P(68, 862, z + 16, 44, 27)], o, .014, frente=H)
    for x, k in ((32, .8), (57, 1.), (84, 1.), (106, .8)): p.gomo('dedo', [P(x, 860, z + 22, 14, 25), P(x + (x - 66) * .06, 866, z + 40 + 12 * k, 14, 22)], o, .003, frente=H)
def couro(t):
    a, y, z = abs(t.x) / U, 893 - t.y / U, t.z / U; t.cor(VD); t.cor(VDE, (t.n[..., 1] < -.5)); corpo = t.eh('tronco', 'coxa', 'canela', 'braco', 'ombro') & (y < 836)
    t.cor(VDE, corpo & ((t.n[..., 0] < -.35) | (t.n[..., 1] < -.35))); A_.pinta(t, corpo & (y < 690), None, False, None, (2, 3), 1.0); t.cor(AZ, t.eh('tronco') & (t.n[..., 1] > .55) & (z < 120)); t.cor(AZ, t.eh('tronco') & (z < -136)); t.cor(FOE, t.eh('pescoco') & (z < 150)); t.cor(VDE, t.eh('pescoco') & (z >= 150))
    dz = np.where(t.z > 0, z - 95, z + 160); perna = t.eh('braco', 'canela') & (y > 744 + 17 * np.sin(np.arctan2(a - 52, dz) * 4 + .6)); t.cor(AZ, perna); t.cor(AZE, perna & (t.n[..., 0] < -.40)); t.cor(AZC, perna & (abs(a - 60 - .04 * (y - 780)) < 1.7 * np.clip(1.2 - abs(y - 790) / 40, 0, 1)) & (dz > 0))
    q = t.eh('pata', 'dedo'); t.cor(AZ, q); t.cor(AZE, q & ((y > 886) | (a < 26))); t.cor(AZC, q & (t.n[..., 1] > .80) & t.eh('dedo')); return t.img
p.faz(couro, [(P(68, 862, 150), .08, 1.5), (P(68, 862, -120), .08, 1.4)])
unha = lambda t: (t.cor(OS), t.cor(OSE, (t.u > .50) | (t.v < .14)), t.img)[-1]
for o, z in (('mao', 122), ('pe', -150)):
    for x, k in ((32, .85), (58, 1.05), (86, 1.05), (109, .9)): m.tubo(o, [P(x, 848, z + 50 + 6 * k, 5, 5), P(x + 1, 852, z + 62 + 6 * k, 9 * k, 10 * k), P(x + 2, 868, z + 74 + 6 * k, 8 * k, 9 * k), P(x + 2, 884, z + 78 + 6 * k, 5 * k, 5.5 * k), P(x, 898, z + 74 + 6 * k, 0, 0)], unha, 7, (0, .3, 1), True, tampa=False, dens=1.1)
claro = lambda t: (t.cor(VD), t.cor(VDE, (t.u > .52) | (t.v < .12)), t.cor(VDC, (t.u < .10) & (t.v > .3)), t.img)[-1]
for o, L in (('antebraco', (((58, 734, 82), (78, 716, 60), (92, 692, 44), 14), ((60, 748, 84), (84, 742, 58), (99, 720, 40), 14), ((58, 760, 78), (78, 762, 56), (92, 750, 38), 13))), ('canela', (((54, 728, -164), (72, 710, -188), (82, 690, -204), 15), ((56, 744, -166), (78, 736, -196), (88, 718, -216), 15), ((54, 756, -168), (72, 758, -194), (80, 750, -214), 13)))):
    for a, b, c, r in L: mecha(m, o, P(*a), P(*b), P(*c), r * U, claro, True, .5, 6, (.6, 0, .8))
# ---- cabeca: cranio felino de cara curta, na medida nova
X_, Y_, Z_ = .00211, .00208, .00168; q = lambda x, y, z: (x * X_, (893 - 372) * U - (y - 166) * Y_, .172 + z * Z_); M = lambda c, r, e=2.: rv.massa(q(*c), (r[0] * X_, r[1] * Y_, r[2] * Y_, r[3] * Z_, r[4] * Z_), e); E, L = q(0, 236, 0)[1], q(0, 248, 0)[1]
K = rv.Cranio([M((0, 214, 64), (41.9, 47.7, 39.2, 47.2, 40), 2.4), M((17, 222.3, 64), (14.6, 25.5, 22.6, 32.9, 43)), M((0, 236, 85.7), (28.4, 21.8, 24.9, 45, 28.7), 2.1), M((0, 208.6, 80.2), (15.5, 16.6, 20.6, 36.7, 45.5))], E, L, q(0, 0, 88)[2], ceu=.017, solda=3.2, n=13)
def cabeca(t):
    a, y, z = abs(t.x) / U, 893 - t.y / U, t.z / U; f = z > 170; t.cor(VD); t.cor(VDE, (y > 474 - .10 * np.clip(z - 150, 0, 90)) | (z < 156 - .25 * (y - 400)))
    t.cor(FO, (y < 422 - 2.7 * a) & (z > 150)); t.cor(FOE, (y < 392 - 1.0 * a) & (z > 120)); t.cor(VDC, f & poli(a, y, [(20, 404), (40, 398), (46, 408), (30, 412)]))
    dx, dy = a - 15.5, y - 424; u, v = dx * .92 + dy * .38, dy * .92 - dx * .38; r = np.hypot(u / 3.6, v / 6.0); t.cor(TINTA, f & (r < 1.3)); t.cor(RS, f & (r < 1)); t.cor(VDE, f & poli(a, y, [(5, 440), (9, 462), (13, 464), (9, 438)]))
    t.cor(TINTA, (z > 220) & (a < .9) & (y > 468) & (y < 477)); d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < q(0, 0, 96)[2])); return t.img
K.molda(m, molde, cabeca, [q(0, 0, z)[2] for z in (27, 31, 38, 48, 60, 72, 82, 87, 88.8, 90.3, 92.3, 101.6, 104.3, 119, 122)], 2.4); w = m.pecas[-1]; k = w['P'][0].mean(0) - V(0, 0, 2 * U); w['P'] = np.concatenate([np.broadcast_to(k, (1, *w['P'].shape[1:])), w['P']])
def queixo(t): t.cor(VDE); d = (t.u < .30) & (t.z < K.zl - .006); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < q(0, 0, 96)[2])); return t.img
K.mandibula(m, molde, queixo, [q(0, 0, z)[2] for z in (56, 68, 80, 87, 91, 97, 104, 111, 116, 121)], 1.5, fundo=.012)
Q = lambda x, y, z, a, b: (*q(x, y, z), a * X_, b * Y_)
m.tubo('queixo', [Q(0, 252, 82, 11, 2), Q(0, 251, 94, 12, 2.6), Q(0, 251, 106, 9, 2.2), Q(0, 252, 113, 0, 0)], cor(LING), 8, H)
m.tubo('cabeca', [Q(0, 242, 129, 2, 2), Q(0, 238, 132, 6, 4), Q(0, 233.5, 132, 9.5, 5), Q(0, 230.5, 129.5, 8.5, 4.5), Q(0, 229, 125, 0, 0)], lambda t: (t.cor(TINTA), t.cor(NARIZC, (t.y > q(0, 232.4, 0)[1]) & (t.u < .25)), t.img)[-1], 10, livre=True)
d0 = V(*q(14, 246, 0)); d0[2] = na_pele(K, d0[0], d0[1])[2] - 2 * U; m.tubo('cabeca', [(*(d0 + V(0, 3, 0) * U), 5.4 * U, 5.4 * U), (*(d0 + V(.4, -8, 1) * U), 4.4 * U, 4.6 * U), (*(d0 + V(1, -20, 0) * U), 2.4 * U, 2.6 * U), (*(d0 + V(.6, -29, -3) * U), 0, 0)], unha, 8, par=True, tampa=False)
def orelha_(t): t.cor(VD); f = t.n[..., 2] > .2; t.cor(OI, f & (t.u < .34) & (t.v > .10) & (t.v < .84)); t.cor(AZE, f & (t.u < .30) & (t.v > .10) & (t.v < .40) & (t.c_ if hasattr(t, 'c_') else t.x > 0)); t.cor(VDE, t.n[..., 2] < -.3); return t.img
m.tubo('orelha', [P(44, 402, 158, 25, 13), P(53, 387, 150, 22, 11), P(61, 372, 141, 15, 7), P(67, 360, 134, 7, 3.5), P(70, 353, 131, 0, 0)], orelha_, 10, (.45, 0, 1), True, 1.4, tampa=False)
# ---- juba de folhas
def fo(c, s, e): return lambda t: (t.cor(c), t.cor(s, t.c > .56), t.img)[-1]
F1, F2, F3 = fo(VD, FO, FOE), fo(FO, FOE, FOS), fo(FOE, FOS, TINTA)
def FL(o, a, b, c, w, f, par=True, olha=None):
    C = curva([P(*a), P(*b), P(*c)], 3); g = (.45, .85, 1., .92, .70, .38, .02); lamina(m, o, [(*c_, w * U * k) for c_, k in zip(C, g)], 4.5 * U, f, olha or ((.8, .6, .1) if par else (0, .9, .45)), 6 * U, par, 1.)
FL('broto', (0, 424, 238), (0, 380, 226), (-4, 306, 164), 15, F1, False, (0, .2, 1)); FL('broto', (6, 414, 234), (22, 366, 216), (34, 318, 168), 13, F2, True, (.4, .3, 1)); FL('broto', (12, 398, 224), (34, 374, 200), (52, 342, 158), 12, F2, True, (.5, .4, 1))
for a, b, c, w, f in (((16, 388, 190), (28, 344, 150), (22, 318, 92), 15, F1), ((30, 392, 160), (46, 356, 108), (40, 346, 38), 17, F2), ((38, 412, 156), (64, 392, 100), (62, 400, 16), 18, F1), ((44, 432, 154), (80, 424, 108), (92, 446, 30), 19, F2), ((46, 450, 154), (86, 450, 112), (108, 478, 36), 18, F1), ((44, 464, 150), (82, 476, 104), (104, 512, 28), 18, F2), ((38, 476, 142), (70, 500, 92), (84, 528, 20), 17, F3)): FL('juba', a, b, c, w, f)
for a, b, c, w, f in (((0, 380, 160), (0, 336, 120), (0, 326, 62), 17, F2), ((0, 392, 132), (0, 358, 76), (0, 372, 8), 19, F1), ((0, 420, 116), (0, 402, 58), (0, 426, -10), 20, F2), ((0, 450, 106), (0, 446, 46), (0, 476, -22), 20, F1), ((0, 480, 100), (0, 486, 44), (0, 516, -14), 19, F3)): FL('juba', a, b, c, w, f, False)
# ---- lenco: gola, triangulo com dobra, no e duas pontas de um lado so
R = [(490, 476, 130, 48, 46), (498, 478, 126, 62, 62), (528, 494, 124, 72, 74), (558, 516, 118, 75, 80), (574, 528, 112, 66, 70)]
def gola(t): t.cor(RS); t.cor(RSE, t.v > .80); return manchas(t, [(.10, .50, .022, .017), (.32, .62, .020, .016), (.55, .42, .021, .016), (.80, .60, .020, .015)], np.pi * 74 * U, 90 * U, .0018, MA).img
m.tubo('tronco', [(0, (893 - (f + b) / 2) * U, z * U, a * U, d * U) for f, b, z, a, d in R], gola, 18, livre=True, tampa=False, tang=[uni(V(0, 1, (f - b) / (2 * d))) for f, b, z, a, d in R], dens=1.1)
XS = np.array([-1, -.75, -.5, -.25, 0, .25, .5, .75, 1.]); fr_ = lambda x, y: P(x, y, 205 - .0105 * x * x + .06 * (560 - y))
chapa(m, 'babado', [[fr_(x * w, y + s * (1 - abs(x))) for x in XS] for y, w, s in ((520, 74, 12), (556, 72, 14), (592, 54, 20), (622, 30, 26), (648, 6, 38))], 5 * U, lambda t: A_.pinta(t.cor(RS).cor(RSE, (t.r < .16) | (t.c > .80)), None, 'f', False, None, (6,), real=True).img, (0, 0, 1), False, 1.6)
m.tubo('laco', [P(66, 498, 150, 5, 5), P(66, 502, 154, 14, 13), P(66, 514, 158, 17, 15), P(66, 526, 156, 13, 12), P(66, 531, 152, 5, 5)], lambda t: (t.cor(RS), t.cor(RSE, t.u > .5), t.img)[-1], 9, livre=True)
def tira(pts, dentes):
    C = curva([P(*c) for c in pts], 3); lamina(m, 'laco', [(*c[:4],) for c in C], 4 * U, lambda t: A_.pinta(t.cor(RS).cor(RSE, t.c > .62), None, 'f', False, None, (6,), real=True).img, (.45, 0, .9), 4 * U, False, 1.6)
tira([(66, 520, 160, 9), (76, 556, 172, 17), (92, 586, 160, 14), (118, 616, 132, .5)], 0); tira([(62, 522, 164, 9), (66, 572, 186, 19), (74, 622, 192, 19), (68, 700, 178, .5)], 0)
# ---- cauda: vibora em S por cima do corpo
C = np.array(curva([P(*q_) for q_ in ((0, 560, -150, 20), (-10, 524, -140, 28), (-34, 482, -92, 30), (-62, 436, -52, 30), (-72, 392, -66, 30), (-68, 340, -122, 30), (-30, 286, -160, 30), (22, 244, -166, 29), (64, 204, -152, 28), (80, 162, -118, 27), (62, 128, -76, 25), (34, 118, -40, 22))], 2)); LG = np.linspace(0, 1, len(C))
def cobra_(t):
    k = np.linalg.norm(t.p[..., None, :] - C[:, :3], axis=-1).argmin(-1); T = uni(np.gradient(C[:, :3], axis=0)); t.cor(RS); ce = C[k, :3]; b = (t.p - ce); dentro = uni(V(0, 0, 1) + 0 * ce); t.cor(RSE, (t.n @ uni(V(.25, -.72, .30))) > .50)
    for i, kk in enumerate(range(2, len(C) - 2, 2)):
        for s in ((1, -1) if i % 2 else (0,)):
            n = uni(np.cross(T[kk], V(1, 0, .2))); n = uni(n * (.35 if s else -.9) + V(s * .95 if s else .25, 0, 0)); o = C[kk, :3] + n * C[kk, 3]; d = t.p - o; l = d @ T[kk]; w = np.linalg.norm(d - l[..., None] * T[kk], axis=-1); t.cor(MA, np.hypot(l / (19 * U), w / (11 * U)) < 1)
    return t.img
u_ = rabiola(m, 'vibora', 'quadril', [tuple(c) for c in C], cobra_, (0, 6, 12, 18), 10, 1., (.7, 0, .7)); vibora(m, u_, P(8, 134, 10), (-.42, -.22, .88), (0, 1, .2), 88 * U, RS, RSE, RSC, 'f4cc1e', 44, 1.05)
# ---- movimento
def cacada(Z, pn, P_):
    espreita = {**P_((.04, 0, .16, 0), (.04, 0, .02, 0), (.03, 0, .06, 0), (.03, 0, -.08, 8)), 'baixa': .30, 'pos': (0, 0, -.10), 'quadril': (-5, 0, 0), 'tronco': (10, 0, 0), 'cabeca': (-4, 0, 0)}; fundo = {**espreita, 'baixa': .38, 'pos': (0, 0, -.16), 'quadril': (-7, 0, 5)}
    voa = {'salto': .24, 'pos': (0, 0, .22), 'quadril': (-22, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (16, 0, 0), **par('braco', -58, 0, 5), **par('antebraco', -6), **par('mao', -22), **par('coxa', 46), **par('canela', -10), **par('pe', 32)}; desce = {**voa, 'salto': .16, 'pos': (0, 0, .36), 'quadril': (4, 0, 0), 'cabeca': (2, 0, 0), **par('braco', -48, 0, 4), **par('coxa', 24)}
    crava = {**P_((.06, 0, .32, 0), (.04, 0, .24, 0), (.03, 0, .02, 0)), 'baixa': .32, 'pos': (0, 0, .36), 'quadril': (9, 0, 0), 'tronco': (6, 0, 0), 'cabeca': (2, 0, 0)}
    return cena((0, Z), (.18, espreita), (.32, fundo), (.42, voa, 'bate'), (.50, desce), (.57, crava, 'cai'), (.70, {**crava, 'baixa': .28, 'cabeca': (-4, 12, 0)}), (.86, {**Z, 'pos': (0, 0, .12), 'baixa': .10}), (1, Z))
passo_ = marcha4(.85, (.16, .14), .64, 6, 26, 30, .0, (.25, .75, .5, .0), (.08, .02), (0, 0), (4, 7), (3, 4), (-2, 3), lambda u: {'vibora1': (4 * np.cos(2 * u(-.1)), 0, 4 * np.sin(u(-.1))), 'vibora2': (0, 0, 5 * np.sin(u(-.2))), 'vibora3': (0, 0, 5 * np.sin(u(-.3))), 'vibora4': (4 * np.sin(u(-.3)), 0, -5 * np.sin(u(-.4)))})
anima_quadrupede(m, 20, queda='lado', cenas=dict(ataque=cacada, andar=passo_), tempos=dict(andar=.95, ataque=1.25), mexe={'orelha': (4, 0, 3), 'laco': (3, 0, 4), 'babado': (3, 0, 0), 'broto': (2, 0, 0), 'juba': (2, 0, 1), **{f'vibora{i}': (2, 0, 2 + i) for i in range(1, 5)}})
rv.margem(m); OL, NO = rv.pousa(m, cabeca, 27 * U, P(0, 436, 0)[1], .018); NO = uni(NO * V(.62, .5, 1))
MED = olho_livre(rv.medidas('leapardx', OL, NO, .185, dict(y=L + .002, z=float(na_pele(K, 0, L + .001)[2]), l=.022, fim=q(0, 0, 92)[2], k=.22, teto=q(0, 240, 0)[1], pintada=0), iris=[[250, 214, 60], [222, 160, 24], [120, 78, 14]], longe=4.8), 17, 1.1, .92)
CARAS = rv.caras(dict(abre=1.0, bravo=.95, sorriso=.25, boca=0, pupila=.75), animado=dict(abre=1.5, bravo=.2), triste=dict(abre=1.15), assustado=dict(abre=1.7), desconfiado=dict(abre=.6))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS, tudo=True) else 1)
