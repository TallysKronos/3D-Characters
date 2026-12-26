"""504 Nagarynx: lutador adulto de musculo definido, juba que desce ate as costas, mascara de gato, luvas de garra com placa de osso num braco so e uma naja viva por cima do ombro. Boca humana sob a mascara, rosto vivo com 10 caras.
Medidas em pontos de dex/pranchas/504_nagarynx_volta.png: P(x, y, z) com x a partir do meio (183), y como no desenho (905 = chao) e z para a frente (perfil: z = x - 510). Na cabeca, q(x, a, z) na regua antiga do rosto: a = altura acima do queixo."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv, boca_humana as bh
from lowpoly import Mascote, V, uni
from voo import molde, poli, rabiola
from cenas import *
from pele import Pele
from projeta import Prancha
from lynx import *
U = .00215; P = lambda x, y, z, *r: (x * U, (905 - y) * U, z * U, *[k * U for k in r]); H = (0, 1, 0)
QX, QY, QZ = .00262, .00300, .00256; YC, ZC = (905 - 245) * U, .032; q = lambda x, a, z, *r: (x * QX, YC + a * QY, ZC + z * QZ, *[k * QX for k in r])
# cor chapada: um tom e uma sombra por material; os brilhos repetem a cor de base de proposito
PL, PLE, PLS, TL, TLE, TLS, TLC, AZ, AZE, PR, PRE, PRC, CI, CIE, RS, RSE, MA, OS, OSE, OSS, VE, CR, CRE = map(c1, ('ecb48f', 'c4845f', 'c4845f', '2f9a8e', '1c6c68', '1c6c68', '2f9a8e', '24587e', '173c5c', '3d3a44', '2a2832', '3d3a44', 'f3ebe4', 'c9bfc4', 'e596b8', 'b56a90', '6e3a70', 'fcefd8', 'e0c49e', 'e0c49e', '1f4a42', 'e6d3a8', 'b89a6c'))
A_ = Prancha(os.path.join(AQUI, 'pranchas', '504_nagarynx_volta.png'), [('ebaa85', PL), ('b0714e', PLE), ('815542', PLS), ('2aa497', TL), ('04423f', TLE), ('343338', PR), ('17171c', PRE), ('eae7e4', CI), ('b4b0be', CIE), ('e994b9', RS), ('a8648c', RSE), ('6a2c70', MA)], U, 905, (183, -1), (510, 1), (815, 1))
m = Mascote('Nagarynx', (1024, 1024), 12000)
bipede(m, P(0, 452, 0), P(0, 402, 6), P(0, 238, 6), P(78, 282, 6), P(108, 378, 8), P(122, 436, 10), P(36, 470, 0), P(64, 640, -14), P(84, 830, -40))
m.osso('juba', 'cabeca', P(0, 190, -30)); m.osso('faixa', 'quadril', P(0, 440, 58))
# ---- corpo de lutador: trapezio, peitoral, dorsal, deltoide e biceps com volume proprio
p = Pele(m, 3400, .0105, .020)
p.gomo('tronco', [P(0, 466, 2, 58, 48), P(0, 436, 6, 56, 46), P(0, 400, 10, 50, 42), P(0, 362, 10, 53, 44), P(0, 322, 8, 62, 50), P(0, 290, 4, 66, 48), P(0, 264, 0, 46, 36), P(0, 246, 2, 27, 27), P(0, 214, 10, 23, 25)], [('quadril', 0), ('tronco', 2), ('cabeca', 7)])
p.gomo('peito', [P(12, 304, 40, 18, 20), P(34, 300, 38, 27, 21), P(56, 292, 26, 18, 18)], 'tronco', .016, frente=H); p.gomo('trapezio', [P(10, 238, -8, 14, 16), P(44, 262, -6, 18, 20), P(70, 270, 0, 16, 18)], 'tronco', .02); p.gomo('dorsal', [P(46, 312, -22, 24, 24), P(42, 372, -8, 16, 20)], 'tronco', .02)
p.gomo('deltoide', [P(82, 270, 6, 22, 26), P(94, 292, 8, 27, 32), P(98, 316, 8, 21, 26)], 'braco', .014); p.gomo('biceps', [P(94, 310, 8, 20, 25), P(101, 340, 10, 23.5, 29), P(108, 372, 8, 18, 22)], 'braco', .012); p.gomo('atadura', [P(108, 368, 8, 20, 23), P(113, 392, 8, 24, 28), P(119, 424, 8, 23, 27)], [('antebraco', 0)], .006)
p.gomo('coxa', [P(34, 460, -2, 38, 50), P(48, 530, -8, 44, 54), P(58, 600, -18, 47, 55), P(66, 656, -24, 43, 50), P(70, 686, -28, 38, 44)], [('coxa', 0), ('canela', 3)], .016); p.gomo('canela', [P(70, 680, -30, 34, 40), P(74, 722, -36, 35, 39), P(80, 768, -42, 24, 28), P(82, 806, -42, 20, 23), P(84, 834, -40, 25, 29)], 'canela', .010)
p.gomo('pata', [P(86, 850, -42, 30, 32), P(98, 872, -4, 44, 31), P(102, 878, 24, 46, 26)], 'pe', .014, frente=H)
for x, k in ((66, 1), (102, 1.08), (137, .94)): p.gomo('dedo', [P(102 + (x - 102) * .8, 876, 26, 18, 27), P(x, 881, 54 * k, 18.5, 23)], 'pe', .003, frente=H)
def couro(t):
    a, y, z = abs(t.x) / U, 905 - t.y / U, t.z / U; t.cor(PL); t.cor(PLE, t.n[..., 1] < -.45); c = t.eh('tronco', 'peito', 'trapezio', 'dorsal') & (y > 250) & (y < 470); f = t.n[..., 2] > .10
    t.cor(PLE, c & f & (traco(a, y, [(3, 334), (22, 343), (42, 338), (56, 320)], 2.4) | traco(a, y, [(0, 300), (0, 402)], 1.1) | traco(a, y, [(3, 364), (20, 367)], 1.2) | traco(a, y, [(3, 386), (18, 389)], 1.2) | (a > 47 - .16 * (y - 345)) & (y > 345))); t.cor(PLE, c & ~f & ((a < 3) | (t.n[..., 1] < -.2)))   # musculo: poucos tracos, na mesma sombra
    b = t.eh('deltoide', 'biceps'); t.cor(PLE, b & ((t.n[..., 0] < -.35) | (t.n[..., 1] < -.35))); t.cor(PLE, (y < 252) & (y > 214 + .3 * z)); t.cor(PLS, (y < 247) & (y > 236) & (a < 26) & (z > 8))
    w = t.eh('atadura'); t.cor(PR, w); t.cor(PRE, w & ((np.sin((y + .35 * z + .3 * a) * .52) > .82) | (t.n[..., 0] < -.4)))
    l = t.eh('coxa'); t.cor(PR, l | (y > 436) & t.eh('tronco')); t.cor(PRE, l & ((t.n[..., 0] < -.35) | (t.n[..., 1] < -.5))); k = t.eh('canela', 'pata', 'dedo'); t.cor(TL, k); t.cor(TLE, t.eh('canela') & (t.n[..., 0] < -.40))
    t.cor(TLC, t.eh('canela') & f & (abs(a - 84 - .06 * (y - 740)) < 3.2 * np.clip(1 - abs(y - 738) / 34, 0, 1))); e = t.eh('pata', 'dedo'); t.cor(TLE, e & ((y > 896) | (t.n[..., 0] < -.6))); t.cor(TLC, t.eh('dedo') & (t.n[..., 1] > .80) & (z > 34)); return t.img
p.faz(couro, [(P(0, 330, 50), .20, 1.5), (P(100, 880, 40), .10, 1.3)])
A, N = uni(V(.60, 0, -.80)), uni(V(.80, 0, .60)); C0 = V(*P(130, 514, 10))
p2 = Pele(m, 800, .0115, .014); p2.gomo('luva', [P(116, 414, 8, 25, 30), P(120, 436, 9, 32, 40), P(126, 466, 10, 39, 50), P(130, 500, 10, 40, 54), P(131, 516, 10, 34, 46)], [('antebraco', 0), ('mao', 2)], .006)
for d in (-1, 0, 1): c_ = C0 + A * d * 34 * U; p2.gomo('no', [(*(c_ - V(0, -10 * U, 0)), 19 * U, 21 * U), (*(c_ + N * 5 * U - V(0, 8 * U, 0)), 18 * U, 20 * U)], 'mao', .004)
def pelo_luva(t): y, z = 905 - t.y / U, t.z / U; t.cor(TL); t.cor(TLE, (t.n[..., 0] < -.30) | (t.n[..., 1] < -.35)); t.cor(TLS, (t.n[..., 0] < -.7)); t.cor(TLC, (abs(z - 22 + .14 * (y - 470)) < 4 * np.clip(1 - abs(y - 462) / 30, 0, 1)) & (t.n[..., 0] > 0)); return t.img
p2.faz(pelo_luva)
unha = lambda t: (t.cor(OS), t.cor(OSE, (t.u > .46) | (t.v < .16)), t.cor(OSS, t.u > .74), t.img)[-1]
for d in (-1, 0, 1):
    c_ = C0 + A * d * 34 * U + N * 8 * U; e = uni(V(0, -1, 0) + A * d * .10); r = (1.0, 1.12, .96)[d + 1]
    m.tubo('mao', [(*(c_ + e * 0 * U), 9 * U, 9 * U), (*(c_ + e * 9 * U + N * 7 * U), 17.5 * U * r, 15 * U * r), (*(c_ + e * 32 * U + N * 10 * U), 16 * U * r, 14 * U * r), (*(c_ + e * 58 * U * r + N * 5 * U), 9 * U, 8.5 * U), (*(c_ + e * 80 * U * r - N * 4 * U), 0, 0)], unha, 10, tuple(N), True, tampa=False, dens=1.2)
c_ = V(*P(98, 498, 44)); m.tubo('mao', [(*c_, 10 * U, 10 * U), (*(c_ + V(-4, -12, 8) * U), 12 * U, 11 * U), (*(c_ + V(-6, -34, 9) * U), 9 * U, 9 * U), (*(c_ + V(-3, -54, 2) * U), 0, 0)], unha, 8, (0, 0, 1), True, tampa=False)
def punho(osso, c, eixo, r0, r1, alt, n, f, fundo=1.):
    c, w = V(*c), uni(V(*eixo)); u = uni(np.cross(w, V(0, 0, 1))); v = np.cross(w, u); g = np.linspace(0, 2 * np.pi, 2 * n + 1); an = lambda r, h: [c + (u * np.sin(x) + v * fundo * np.cos(x)) * r * U + w * (h[i % 2] * (1 + .22 * np.sin(i * 2.3)) if isinstance(h, tuple) else h) * U for i, x in enumerate(g)]
    m.pecas.append(dict(osso=osso, P=np.array([an(r0, 0), an((r0 + r1) / 2, alt * .4), an(r1, (alt * .66, alt * 1.12))]), n=2 * n, pinta=f, par=True, dens=1., tampa=False, livre=False))
punho('canela', P(68, 654, -25), (.05, -1, -.04), 44, 51, 52, 10, lambda t: (t.cor(PR), t.cor(PRE, (t.u > .55) | (t.v < .16)), t.img)[-1], 1.12)
# ---- placa de osso so no braco direito
osso_ = lambda t: (t.cor(OS), t.cor(OSE, t.c > .5), t.cor(OSS, (t.c > .5) & (t.r > .72)), t.img)[-1]
lamina(m, 'antebraco_D', [(*P(-144, 500, 14), .5 * U), (*P(-170, 478, 14), 16 * U), (*P(-178, 446, 12), 32 * U), (*P(-172, 414, 10), 44 * U), (*P(-150, 390, 8), 24 * U), (*P(-128, 366, 6), .5 * U)], 5 * U, osso_, (-1, .1, .5), 10 * U, False, 1.4)
lamina(m, 'antebraco_D', [(*P(-182, 530, 18), .5 * U), (*P(-182, 502, 16), 13 * U), (*P(-178, 474, 14), 26 * U), (*P(-164, 446, 12), 28 * U)], 5 * U, osso_, (-1, 0, .5), 8 * U, False, 1.3)
for z0, dz in ((-34, -20), (52, 22)): mecha(m, 'antebraco_D', P(-160, 418, z0), P(-172, 412, z0 + dz * .6), P(-166, 392, z0 + dz * 1.3), 12 * U, lambda t: (t.cor(OS), t.cor(OSE, t.u > .5), t.img)[-1], False, .6, 6)
# ---- faixa branca, no e duas pontas
gs = np.linspace(-180, 180, 21); fx = lambda y, a, b, s=0: [P(a * np.sin(np.radians(g)), y + s * np.cos(np.radians(g)), 5 + b * np.cos(np.radians(g))) for g in gs]
m.pecas.append(dict(osso='quadril', P=np.array([fx(412, 54, 45), fx(413, 60, 52), fx(430, 62, 54), fx(436, 60, 52), fx(442, 64, 56), fx(458, 63, 55), fx(460, 56, 48)]), n=20, pinta=lambda t: (t.cor(CI), t.cor(CIE, (t.v > .72) | (abs(t.v - .48) < .05)), t.img)[-1], par=False, dens=1., tampa=False, livre=True))
bola(m, 'quadril', P(0, 432, 64), 15 * U, lambda t: (t.cor(CI), t.cor(CIE, t.u > .5), t.img)[-1], False, 7)
for s in (1, -1): mecha(m, 'quadril', P(s * 4, 430, 62), P(s * 26, 428, 64), P(s * 58, 420, 44), 13 * U, lambda t: (t.cor(CI), t.cor(CIE, t.u > .5), t.img)[-1], False, .5, 6)
tira_ = lambda t: (t.cor(CI), t.cor(CIE, t.c > .62), t.img)[-1]
def ponta_(x0, x1, y1, w, dent):
    L = []
    for r in (0, .3, .65, 1): x = x0 + (x1 - x0) * r; ww = 8 + (w - 8) * r ** .7; L.append([P(x + ww * k, (440 + (y1 - 440) * r) + (dent[i] if r == 1 else 0), 66 + 14 * np.sin(r * 2.2) - 5 * k * k) for i, k in enumerate((-1, -.6, -.2, .2, .6, 1))])
    chapa(m, 'faixa', L, 3 * U, tira_, (0, 0, 1), False, 1.2)
ponta_(-6, -30, 580, 19, (-14, 22, -18, 34, -6, 16)); ponta_(7, 32, 552, 18, (10, -14, 22, -16, 14, -10))
# ---- manto rosa rasgado, caido no ombro esquerdo
onca_ = [(-6, 274, 14, 6), (32, 266, 10, 7), (18, 290, 10, 6), (54, 275, 12, 8), (49, 301, 10, 11), (72, 288, 9, 9), (72, 324, 6, 10), (52, 334, 7, 9), (-46, 268, 9, 5)]
def onca(t):
    x, y = t.x / U, 905 - t.y / U; t.cor(RS); t.cor(RSE, (t.v > .86) | (t.n[..., 1] < -.2)); at = t.z < 0
    for i, (a, b, rx, ry) in enumerate(onca_): d = np.hypot((x - a) / rx, (y - b) / ry) / (1 + .12 * np.sin(3 * np.arctan2(y - b, x - a) + i)); t.cor(MA, d < 1)
    return t.img
gm = np.linspace(-180, 180, 41); bx = [(-180, 0, 330, -50), (-150, -38, 296, -48), (-120, -72, 270, -30), (-90, -88, 262, 0), (-62, -70, 272, 30), (-42, -44, 288, 50), (-22, -16, 306, 58), (-6, 8, 322, 58), (10, 34, 340, 58), (26, 56, 366, 50), (42, 74, 352, 40), (60, 90, 326, 34), (90, 106, 296, 6), (120, 90, 316, -34), (150, 50, 350, -50), (180, 0, 330, -50)]; bx = np.array(bx, float)
beir = [np.array([np.interp(g, bx[:, 0], bx[:, k]) for k in (1, 2, 3)]) for g in gm]; L = []
for s in (0, .30, .62, .86, 1.):
    l = []
    for i, g in enumerate(gm):
        a, b = np.array([27 * np.sin(np.radians(g)), 250 - 4 * np.cos(np.radians(g)), 2 + 27 * np.cos(np.radians(g))]), beir[i]; e = a + (b - a) * s; e[1] += (-14 * np.sin(np.pi * s) if s < 1 else (13 if i % 2 else -9) * (0 if i in (0, 40) else 1)); l.append(P(*e))
    L.append(p.pousa(l, (3.5 + 3 * s) * U))
m.pecas.append(dict(osso='tronco', P=np.array(L), n=40, pinta=onca, par=False, dens=1.3, tampa=False, livre=True, solido=True))
g2 = np.linspace(-180, 180, 23); L = []
for r, y, j in ((6, 252, 0), (24, 257, 0), (35, 274, 0), (38, 300, 0), (37, 336, 15)): L.append([P(93 + r * .95 * np.sin(np.radians(g)), y + (j if i % 2 else -j) * (1 + .3 * np.sin(i)) * (0 if i in (0, 22) else 1), 7 + r * 1.12 * np.cos(np.radians(g))) for i, g in enumerate(g2)])
m.pecas.append(dict(osso='braco_E', P=np.array(L), n=22, pinta=onca, par=False, dens=1.2, tampa=False, livre=True, solido=True))
for pts in (((38, 308), (12, 326), (-12, 348), (-31, 380)), ((56, 330), (34, 348), (14, 366), (2, 392)), ((52, 366), (40, 382), (22, 396), (8, 414))): C = p.pousa([P(x, y, 54) for x, y in curva(pts, 2)], 1.6 * U); lamina(m, 'tronco', [(*c, w * U) for c, w in zip(C, (3, 6.5, 8.5, 8.5, 7, 4, .4))], 1.5 * U, cor(VE), (0, 0, 1), 0., False, 1.)
# ---- cabeca: rosto humano, mascara de gato com orbita negra, orelha, aba branca
S_ = (.00098 * QX / .0033, .00076 * QY / .0033, .00078 * QZ / .0033); bh.rosto(m, S_, (0, YC + 252 * S_[1], ZC + 1.5 * QZ), PL, PLE, TINTA, BOCA, LING, BR, 5., sombra=-196)
m.tubo('cabeca', [q(0, 62, -14, 10, 10), q(0, 56, -14, 22, 22), q(0, 40, -14, 25, 24), q(0, 24, -14, 22, 20), q(0, 10, -12, 16, 15)], lambda t: (t.cor(PLE), t.img)[-1], 12, tampa=False)
AN = [(-20, [(0, 60), (9, 58), (17, 53), (22, 46), (24, 38), (23, 29), (20, 22), (16, 22), (0, 26)]), (-8, [(0, 69), (11, 67), (20, 60), (26, 50), (28.5, 40), (27.5, 28), (24, 17), (20, 18), (0, 24)]), (6, [(0, 71), (10, 69), (19, 62), (25, 51), (27.5, 40), (26.5, 28), (23, 15), (19.5, 16), (0, 21)]),
    (18, [(0, 67), (9, 65), (17, 58), (23, 48), (25, 38), (24, 27), (20.5, 13), (17, 15), (0, 19)]), (27, [(0, 58.5), (7.5, 57), (14.5, 51), (19.5, 43), (21.4, 34), (20, 25), (17, 13), (13, 16), (0, 17.5)]), (33, [(0, 49), (5.6, 47.5), (11, 42.5), (15, 36), (16.2, 29), (14.6, 22), (11, 16.8), (9, 16.4), (0, 16.8)]),
    (38, [(0, 39), (3.8, 38), (7.3, 34), (10.2, 29), (10.9, 24), (9.6, 20), (7.5, 17.2), (6, 16.4), (0, 16.2)]), (42.5, [(0, 28.5), (2.5, 27.8), (4.8, 25.5), (6.3, 22.8), (6.5, 20.6), (5.7, 18.6), (4.4, 17.2), (3.4, 16.6), (0, 16.4)]), (44, [(0, 21)] * 9)]
def mascara(t):
    a, h, z = abs(t.x) / QX, (t.y - YC) / QY, (t.z - ZC) / QZ; dentro = t.u > .86; t.cor(RS); t.cor(RSE, (h < 22 + .25 * np.clip(20 - z, 0, 40)) | (z < 0) | traco(a, h, [(24, 46), (19, 24), (10, 19)], 1.2))
    for x0, h0, z0, r in ((18, 59, 8, 3.4), (26, 46, 2, 3.0), (25, 24, 6, 3.4)): d = np.sqrt((a - x0) ** 2 + ((h - h0) * .85) ** 2 + (z - z0) ** 2); t.cor(MA, d < r)
    f = z > 8; t.cor(RSE, f & (traco(a, h, [(3.4, 46), (5.4, 57), (9, 66)], .9) | traco(a, h, [(0, 50), (0, 60)], .7))); t.cor(TINTA, f & poli(a, h, [(3.6, 25.5), (8, 25.5), (15, 28.5), (21, 34), (25.5, 44.5), (16, 41.5), (8, 35), (4.6, 30)])); t.cor(c1('84406c'), f & poli(a, h, [(8, 28.5), (14, 30.5), (19, 35), (21, 39.5), (15, 38), (9.5, 33)]))
    t.cor(TINTA, (z > 36) & poli(a, h, [(.6, 23.2), (3.6, 24.4), (3.0, 21.8), (.6, 20.2)])); t.cor(TINTA, (z > 40) & (a < .5) & (h < 21)); t.cor(RSE, dentro); t.cor(TINTA, dentro & (z < 30)); return t.img
molde(m, 'cabeca', [[q(x, h, z) for x, h in l] for z, l in AN], mascara, 4.); m.pecas[-1]['solido'] = True
def orelhinha(t): t.cor(RS); t.cor(MA, (t.n[..., 2] > .2) & (t.u < .30) & (t.v > .2)); t.cor(RSE, t.n[..., 2] < -.2); return t.img
m.tubo('cabeca', [q(17, 60, 4, 10, 6), q(20, 69, 2, 8.6, 5), q(22.5, 77, -1, 5.4, 3.4), q(23.5, 82, -3, 0, 0)], orelhinha, 9, (.35, 0, 1), True, tampa=False)
lamina(m, 'cabeca', [(*q(27, 28, -13), 2.6 * QX), (*q(30, 33, -14), 5.4 * QX), (*q(31.5, 40, -16), 6.2 * QX), (*q(32, 46, -18), 4 * QX), (*q(32, 49, -19), .5 * QX)], 3 * U, lambda t: (t.cor(PL), t.cor(PLE, abs(t.c - .5) < .22), t.img)[-1], (.9, 0, .45), 0., True, 1.3)
chapa(m, 'cabeca', [[q(25.6, 23, 0), q(24.6, 22, 10), q(22.4, 18, 19)], [q(25.4, 14, 0), q(24.4, 12, 9), q(21.6, 9, 18)], [q(24, 4, 1), q(22.6, 1, 8), q(20.6, 4, 15)]], 2.4 * U, lambda t: (t.cor(CI), t.cor(CIE, t.c < .4), t.img)[-1], (.9, 0, .4), True, 1.6)
# ---- juba: folhas largas, teal em cima e azul-noite embaixo
def cab(t): t.cor(AZ); t.cor(AZE, t.u > .5); return t.img
m.tubo('cabeca', [q(0, 74, -10, 8, 8), q(0, 71, -12, 21, 20), q(0, 60, -18, 28, 25), q(0, 42, -21, 28, 23), q(0, 26, -20, 24, 19), q(0, 12, -17, 15, 13)], cab, 12, tampa=False)
def fio_(inv=False):
    def f(t):
        y = 905 - t.y / U; alto = y < 176 - .22 * t.z / U - 14 * np.sin(t.c * 9); s = (t.c > .52) ^ inv; t.cor(AZ); t.cor(AZE, s | (t.r < .10)); t.cor(TL, alto); t.cor(TLE, alto & s); t.cor(TLC, alto & (abs(t.c - .30) < .055) & (t.r > .25) & (t.r < .62)); return t.img
    return f
def FL(o, a, b, c, w, par=False, olha=None):
    C = curva([P(*a), P(*b), P(*c)], 3); lamina(m, o, [(*c_, w * U * k) for c_, k in zip(C, (.55, .90, 1., .90, .66, .34, .02))], 7 * U, fio_(a[0] < 0), olha or ((.8, .5, .3) if par else (0, .9, .5)), 9 * U, par, 1.)
for a, b, c, w in (((0, 166, 44), (6, 126, 24), (12, 78, -18), 20), ((-14, 168, 38), (-24, 134, 14), (-18, 96, -30), 18), ((16, 168, 38), (32, 134, 14), (40, 92, -24), 18), ((-24, 176, 28), (-42, 146, 4), (-50, 114, -34), 18), ((26, 176, 28), (46, 146, 4), (60, 116, -30), 18)): FL('cabeca', a, b, c, w, False, (0, .4, .9))
for a, b, c, w in (((0, 156, 20), (0, 112, -22), (0, 100, -84), 26), ((0, 160, -8), (0, 126, -56), (0, 144, -118), 28), ((0, 176, -24), (0, 158, -78), (0, 188, -142), 28), ((0, 198, -30), (0, 206, -86), (0, 256, -142), 28), ((0, 216, -30), (0, 252, -84), (0, 316, -126), 28), ((0, 226, -24), (0, 288, -72), (0, 366, -92), 28)): FL('juba', a, b, c, w)
for a, b, c, w in (((26, 180, 18), (52, 158, -14), (76, 142, -56), 19), ((28, 194, 10), (60, 180, -22), (82, 172, -66), 20), ((28, 208, 4), (58, 206, -26), (76, 222, -70), 20), ((26, 218, -2), (52, 236, -34), (68, 268, -72), 20), ((20, 222, -10), (40, 266, -46), (52, 320, -86), 21), ((14, 224, -16), (26, 288, -62), (30, 356, -74), 21), ((16, 176, 4), (34, 140, -36), (40, 122, -92), 20), ((20, 190, -14), (38, 174, -64), (42, 190, -124), 21), ((18, 208, -20), (34, 224, -70), (40, 278, -120), 21)): FL('juba', a, b, c, w, True)
# ---- naja: sai do quadril, da a volta por tras e para em cima do ombro esquerdo
C = np.array(curva([P(*k) for k in ((0, 462, -34, 17), (12, 488, -80, 21), (34, 498, -128, 23), (60, 470, -168, 24), (82, 424, -178, 24), (102, 376, -164, 24), (118, 330, -138, 23), (128, 290, -112, 22), (128, 252, -94, 24), (120, 218, -84, 25), (114, 190, -70, 23), (118, 172, -46, 19))], 2)); T = uni(np.gradient(C[:, :3], axis=0)); LA = [uni(np.cross(x, V(.55, 0, .83) - x * (V(.55, 0, .83) @ x))) for x in T]
LA = np.array(LA); VT = np.array([uni(np.cross(l, x)) for l, x in zip(LA, T)]); VT = np.array([v if v @ V(.4, .2, .9) > 0 else -v for v in VT])
def cobra_(t):
    k = np.linalg.norm(t.p[..., None, :] - C[:, :3], axis=-1).argmin(-1); d = uni(t.p - C[k, :3]); s = (d * VT[k]).sum(-1); t.cor(RS); t.cor(RSE, s < -.60); an = (t.p * T[k]).sum(-1); b = s > .44; t.cor(CR, b); t.cor(CRE, b & ((np.sin(an / U * .62) > .86) | (s < .52)))
    for i, kk in enumerate(range(2, len(C) - 1, 2)):
        n = uni(LA[kk] * (1 if i % 2 else -1) - VT[kk] * .45); e = t.p - C[kk, :3] - n * C[kk, 3]; l = e @ T[kk]; w = np.linalg.norm(e - l[..., None] * T[kk], axis=-1); t.cor(MA, np.hypot(l / (13 * U), w / (8 * U)) < 1)
    return t.img
u_ = rabiola(m, 'naja', 'quadril', [tuple(c) for c in C], cobra_, (0, 5, 10, 15), 10, 1., (.55, 0, .83))
def capuz(t): k = np.linalg.norm(t.p[..., None, :] - C[14:, :3], axis=-1).argmin(-1) + 14; f = ((t.p - C[k, :3]) * VT[k]).sum(-1) > -1.5 * U; g = abs(((t.p - C[k, :3]) * LA[k]).sum(-1)) / U; t.cor(RS); t.cor(RSE, t.v > .85); b = f & (g < 27); t.cor(CR, b); t.cor(CRE, b & ((np.sin(t.p[..., 1] / U * .62) > .84) | (g > 24))); return t.img
m.tubo(u_, [(*C[k, :3], r * U, 11 * U) for k, r in ((14, 14), (15, 27), (16, 38), (17, 44), (18, 45), (19, 40), (20, 28), (21, 15))], capuz, 12, tuple(VT[18]), livre=True, tang=[tuple(T[k]) for k in range(14, 22)])
vibora(m, u_, P(122, 176, -34), (.50, -.14, .85), (0, 1, .1), .098, RS, RSE, RS, 'f4cc1e', 34, .85)
# ---- movimento: guarda, jab e direto com a luva inteira
def combo(Z, pn):
    guarda = {**aponta(m, 'E', (.20, -.72, .66), (-.42, .72, .55)), **aponta(m, 'D', (.28, -.80, .52), (-.34, .74, .58)), **pes((.06, 0, .18, 0), (.10, 0, -.22, 8)), 'baixa': .20, 'quadril': (0, -14, 0), 'tronco': (8, -10, 0), 'cabeca': (-6, 22, 0)}
    jab = {**guarda, **aponta(m, 'E', (.12, -.12, 1.), (-.12, .02, 1.)), 'leva': .06, 'baixa': .22, 'tronco': (12, -26, 0), 'cabeca': (-8, 36, 0)}
    arma = {**guarda, **aponta(m, 'D', (.72, -.45, -.62), (.25, .35, .88)), 'baixa': .30, 'leva': -.04, 'quadril': (0, -26, 0), 'tronco': (4, -30, -3), 'cabeca': (-2, 50, 0)}
    direto = {**aponta(m, 'D', (-.08, .02, 1.), (-.22, .04, 1.)), **aponta(m, 'E', (.30, -.80, .50), (-.35, .72, .60)), **pes((.06, 0, .46, 0), (.10, 0, -.48, 34)), 'baixa': .30, 'leva': .13, 'quadril': (4, 24, 0), 'tronco': (14, 34, 0), 'cabeca': (-14, -50, 0)}
    return cena((0, Z), (.14, guarda), (.24, jab, 'bate'), (.33, guarda), (.45, arma), (.52, {**arma, 'baixa': .34, 'tronco': (3, -36, -3)}), (.59, direto, 'cai'), (.74, {**direto, 'leva': .14}), (.88, {**guarda, 'baixa': .14}), (1, Z))
anima_bipede(m, ((.36, -.93, .06), (.24, -.94, .22)), 'soco', 'joelho', passo=25, cenas=dict(ataque=combo), tempos=dict(ataque=1.35, andar=.95), mexe={'juba': (2, 0, 1), 'faixa': (4, 0, 2), 'naja1': (1, 0, 1), 'naja2': (1, 0, 2), 'naja3': (2, 0, 2), 'naja4': (3, 4, 3)})
saia_segue(m, ['faixa'])
rv.margem(m); OL, NO = rv.pousa(m, mascara, *(float(k) for k in q(13.4, 34, 0)[:2]), .014); NO = uni(NO * V(.8, .6, 1))
MED = olho_livre(rv.medidas('nagarynx', OL, NO, .150, iris=[[255, 232, 60], [250, 196, 20], [170, 104, 10]], longe=4.6), 22, 1.05, .84)
CARAS = rv.caras(dict(abre=.92, bravo=1.1, pupila=.75, boca=0), feliz=dict(boca=.25), animado=dict(abre=1.3, bravo=.4, boca=.5), bravo=dict(abre=.9, bravo=1.25, boca=.35), triste=dict(abre=1.05, bravo=-.5), assustado=dict(abre=1.5, bravo=0, boca=.45), desconfiado=dict(abre=.55), piscadinha=dict(abre=1., bravo=.5, boca=.15), ferido=dict(boca=.2))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', mascara, MED, CARAS, tudo=True) else 1)
