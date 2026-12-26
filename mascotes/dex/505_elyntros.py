"""505 Elyntros: guerreiro de armadura ciano e ouro com dois dragoes de energia nas costas, escudo que e uma cara de felino, manto rasgado ate o chao e espada de luz maior que ele. Elmo com mandibula e rosto vivo com 10 caras.
Medidas em pontos de dex/pranchas/505_elyntros_volta.png: P(x, y, z) com x a partir do meio (186), y como no desenho (918 = chao) e z para a frente (perfil: z = x - 480). No elmo, q(x, a, z) na regua antiga: a = altura acima do queixo."""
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
U = .0032; P = lambda x, y, z, *r: (x * U, (918 - y) * U, z * U, *[k * U for k in r]); H = (0, 1, 0)
QX, QY, QZ = .0040, .0040, .0034; YC, ZC = (918 - 408) * U, .004; q = lambda x, a, z, *r: (x * QX, YC + a * QY, ZC + z * QZ, *[k * QX for k in r])
# cor chapada: um tom e uma sombra por material, na mesma forca dos outros mons; ACC, OUC, MTC e D4 (brilhos) repetem a cor de base de proposito
AC, ACE, ACS, ACC, NO_, NOE, OU, OUE, OUC, G1, G2, G3, MT, MTE, MTC, D1, D2, D3, D4, D5, OS, OSE = map(c1, ('58a9c4', '3a7c9e', '2b3358', '58a9c4', '2b3358', '20264a', 'f2ae44', 'c67f2a', 'f2ae44', 'ee86b6', 'd8407f', '8c2858', '47448c', '332f69', '47448c', 'dccff0', 'b7a1dc', 'b7a1dc', 'dccff0', '5c4496', 'fcefd8', 'e0c49e'))
A_ = Prancha(os.path.join(AQUI, 'pranchas', '505_elyntros_volta.png'), [('58caf8', AC), ('1c6aab', ACE), ('1b3a6d', ACS), ('0e1031', NOE), ('f9cc54', OU), ('c98a34', OUE), ('2c40a6', MT), ('1c226b', MTE), ('ec2aa6', G2), ('fbeecb', OS), ('c8f0ff', ACC)], U, 918, (186, -1), (480, 1), (748, 1))
m = Mascote('Elyntros', (1024, 1024), 15000)
bipede(m, P(0, 545, 0), P(0, 505, 0), P(0, 402, 0), P(82, 424, -16), P(101, 502, -18), P(136, 588, -6), P(38, 566, 0), P(62, 690, 0), P(78, 836, -14))
m.osso('queixo', 'cabeca', q(0, 19, 2)); m.osso('saiaf', 'quadril', P(0, 552, 40)); m.osso('saia', 'quadril', P(46, 540, 0), True); m.osso('saiat', 'quadril', P(0, 540, -40)); m.osso('espada', 'mao_D', P(-144, 612, 6))
# ---- malha escura e armadura colada, com as cores do desenho
p = Pele(m, 3200, .0150, .026)
p.gomo('tronco', [P(0, 572, 0, 52, 40), P(0, 542, 0, 50, 38), P(0, 508, 2, 41, 32), P(0, 474, 2, 50, 38), P(0, 440, 0, 60, 44), P(0, 414, -4, 52, 36), P(0, 398, -4, 28, 26), P(0, 372, -2, 22, 23)], [('quadril', 0), ('tronco', 2), ('cabeca', 7)])
p.gomo('braco', [P(78, 418, -16, 28, 32), P(90, 446, -18, 28, 32), P(96, 476, -18, 22, 26), P(102, 504, -18, 20, 23)], 'braco', .016); p.gomo('antebraco', [P(102, 504, -18, 23, 26), P(116, 538, -14, 32, 35), P(128, 566, -10, 25, 28), P(134, 582, -8, 20, 23)], 'antebraco', .010); p.gomo('mao', [P(137, 590, -6, 16, 22), P(144, 612, -2, 15, 25)], 'mao', .008)
p.gomo('coxa', [P(36, 572, 0, 36, 40), P(50, 624, 2, 34, 38), P(60, 672, 2, 27, 31), P(63, 696, 0, 25, 28)], 'coxa'); p.gomo('canela', [P(63, 698, 0, 25, 28), P(70, 744, -10, 29, 32), P(75, 796, -13, 23, 27), P(78, 838, -14, 20, 24)], 'canela', .012)
def malha(t):
    a, y, z = abs(t.x) / U, 918 - t.y / U, t.z / U; f = t.n[..., 2] > .1; t.cor(NO_); t.cor(NOE, (t.oc > .5) | (t.n[..., 1] < -.4)); c = t.eh('tronco') & f & (y > 470) & (a < 34 - .22 * (y - 470)); t.cor(AC, c); t.cor(ACE, c & ((a > 24 - .22 * (y - 470)) | traco(a, y, [(0, 497), (13, 500), (30, 492)], 1.3) | traco(a, y, [(0, 517), (11, 520), (26, 512)], 1.3)))
    dentro = (t.n[..., 0] < -.35) | (t.n[..., 1] < -.35)                       # sombra unica: o lado de dentro e o de baixo
    x = t.eh('braco') & (y > 440); t.cor(AC, x); t.cor(ACE, x & dentro); x = t.eh('antebraco'); t.cor(AC, x); t.cor(ACE, x & dentro); x = t.eh('canela') & (y > 716) & (t.n[..., 2] > -.45); t.cor(AC, x); t.cor(ACE, x & (t.n[..., 0] < -.45)); h = t.eh('mao'); t.cor(AC, h); t.cor(ACE, h & dentro)
    x = t.eh('coxa'); t.cor(NO_, x); t.cor(NOE, x & (t.n[..., 0] < -.3)); return t.img
p.faz(malha, [(P(0, 470, 40), .20, 1.5)])
def pl(ouro=5., base=AC, esc=ACE, claro=ACC, corte=.66):
    def f(t): t.cor(base); t.cor(esc, t.c > corte + .08 * np.sin(t.r * 5)); t.cor(OU, t.beira < ouro * U); return t.img
    return f
ouro_ = lambda t: (t.cor(OU), t.cor(OUE, t.n[..., 1] < -.35), t.img)[-1]
ouro_c = lambda t: (t.cor(OU), t.cor(OUE, t.c > .70), t.img)[-1]
LA = lambda o, pts, e, f, olha, dob=0., par=True, d=1.2: lamina(m, o, [(*P(*k[:3]), k[3] * U) for k in pts], e * U, f, olha, dob * U, par, d)
# ---- peitoral em relevo com o arabesco do desenho, e dois frisos de ouro saltados
fila = lambda y, xs, z, dy=0: [P(x, y + dy * i / (len(xs) - 1), z) for i, x in enumerate(xs)]
def peito(t): a, y = abs(t.x) / U, 918 - t.y / U; t.cor(AC); t.cor(ACE, (y > 455 + .012 * (a - 26) ** 2) & (y < 472) | (a > 52)); return t.img
veste_inteira(m, p, 'tronco', [fila(404, (0, 12, 25, 38, 48), 40, 4), fila(424, (0, 15, 30, 46, 60), 46, 0), fila(446, (0, 15, 31, 47, 60), 50, 0), fila(466, (0, 13, 26, 38, 49), 46, -4), fila(488, (0, 9, 18, 27, 35), 40, -14)], lambda r, c: (6 + 10 * (1 - c) ** 1.2 * np.sin(np.pi * min(1, .25 + r * .7))) * U, 4 * U, peito)
for g0, w in (([(18, 418), (30, 410), (46, 412), (56, 424), (50, 440), (36, 444)], 3.2), ([(10, 470), (26, 462), (42, 460), (58, 446)], 3.0), ([(4, 484), (20, 478), (38, 476), (50, 466)], 2.6), ([(20, 446), (32, 450), (46, 448), (58, 434)], 2.4), ([(22, 428), (32, 420), (42, 426), (40, 434)], 2.2)): friso(m, 'tronco', p.pousa([P(a, y, 46) for a, y in curva(g0, 2)], 13 * U), w * U, ouro_, True, 4, ponta=True)
veste_inteira(m, p, 'tronco', [fila(404, (0, 14, 28, 42), -40, 4), fila(434, (0, 18, 36, 54), -44, 0), fila(466, (0, 14, 28, 42), -40, -4), fila(496, (0, 8, 16, 24), -34, -14)], 7 * U, 4 * U, pl(5., AC, ACE, ACC, .95), (0, 0, -1))
gema(m, 'tronco', P(0, 426, 66), (0, 1, .05), 30 * U, 17 * U, 8 * U, (OUC, OU, OUE)); gema(m, 'tronco', P(0, 426, 70), (0, 1, .05), 22 * U, 11 * U, 8 * U, (G1, G2, G3))
LA('tronco', [(22, 414, 10, 9), (38, 396, 4, 13), (48, 372, -4, .5)], 4, pl(0, ACE, ACS, AC), (.7, .2, .7), 3); LA('tronco', [(20, 410, -24, 12), (30, 390, -32, 13), (36, 368, -38, .5)], 4, pl(0, ACE, ACS, AC), (.8, 0, -.6), 3)
# ---- ombreira em duas camadas com chifre de ouro
def ombro_(t): t.cor(AC); t.cor(ACE, t.r > .64 + .05 * np.sin(t.c * 6)); t.cor(OU, t.beira < 7 * U); return t.img
chapa(m, 'braco', [[P(*c) for c in l] for l in ([(92, 468, 20), (94, 444, 12), (96, 432, -16), (94, 444, -44), (92, 468, -52)], [(116, 476, 18), (120, 456, 10), (122, 446, -16), (120, 456, -42), (116, 476, -50)], [(130, 492, 8), (134, 478, 4), (136, 472, -16), (134, 478, -36), (130, 492, -40)])], 4 * U, pl(4., ACE, ACE, AC), (.8, .6, 0), True)
chapa(m, 'braco', [[P(*c) for c in l] for l in ([(48, 424, 22), (48, 406, 8), (48, 400, -16), (48, 406, -40), (48, 424, -54)], [(84, 432, 34), (84, 404, 14), (84, 394, -16), (84, 404, -46), (84, 432, -66)], [(118, 446, 34), (121, 414, 14), (122, 402, -16), (121, 414, -46), (118, 446, -66)], [(144, 462, 16), (148, 436, 6), (150, 424, -16), (148, 436, -38), (144, 462, -48)])], 5 * U, ombro_, (.4, 1, 0), True, 1.3)
LA('braco', [(70, 392, -16, 12), (100, 394, -16, 20), (128, 400, -16, 20), (148, 390, -16, 13), (156, 370, -16, 6), (152, 350, -16, .4)], 7, ouro_c, (-.35, 1, 0), 5)
# ---- manopla: aneis de ouro, losango em relevo, dedos
A0, A1 = V(*P(102, 504, -18)), V(*P(134, 582, -8)); ei = lambda t, a, b: (*(A0 + (A1 - A0) * t), a * U, b * U)
for k0, k1, a, b in ((-.06, .12, 30, 33), (.86, 1.06, 25, 29)): m.tubo('antebraco', [ei(k0, a - 7, b - 7), ei(k0 + .02, a, b), ei(k1 - .02, a + 2, b + 2), ei(k1, a - 6, b - 6)], ouro_, 12, (.6, 0, .8), True, tampa=False)
NM = uni(V(.55, .1, .83)); cm = V(*P(130, 532, 14)); gema(m, 'antebraco', cm + NM * 2 * U, (-.24, 1, .1), 50 * U, 27 * U, 11 * U, (OUC, OU, OUE), tuple(NM), True); gema(m, 'antebraco', cm + NM * 7 * U, (-.24, 1, .1), 38 * U, 19 * U, 12 * U, (ACC, AC, ACE), tuple(NM), True)
dedo_ = lambda t: (t.cor(AC), t.cor(ACE, (t.n[..., 0] < -.35) | (abs(t.v - .52) < .035)), t.img)[-1]
for z, k, a in ((-22, 34, -.16), (-7, 40, -.05), (8, 40, .05), (22, 34, .16)): b = V(*P(146, 618, z)); e = uni(V(.10, -1, a)); m.tubo('mao', [(*b, 8 * U, 7.6 * U), (*(b + e * k * .52 * U + V(3 * U, 0, 0)), 8 * U, 7.4 * U), (*(b + e * k * .88 * U), 6 * U, 5.8 * U), (*(b + e * k * U), 1.5 * U, 1.5 * U)], dedo_, 8, par=True)
m.tubo('mao', [P(130, 600, 14, 7, 7), P(122, 614, 22, 7, 7), P(120, 632, 24, 5.4, 5.4), P(122, 640, 23, 1.5, 1.5)], dedo_, 8, par=True)
# ---- escudo: cara de felino no braco esquerdo
def cara(t):
    a, y = abs(t.x / U - 123) / 1.18, 918 - t.y / U; t.cor(AC); t.cor(ACE, (a > 35) | (y > 590 - .5 * a)); t.cor(NOE, traco(a, y, [(10, 541), (22, 547), (34, 541)], 1.2))
    t.cor(NOE, poli(a, y, [(6, 530), (12, 517), (36, 505), (44, 508), (32, 528), (16, 536)])); t.cor(G2, poli(a, y, [(12, 529), (18, 519), (35, 511), (27, 526)])); t.cor(G1, poli(a, y, [(17, 526), (21, 520), (28, 517), (24, 524)])); t.cor(NOE, poli(a, y, [(0, 541), (10, 539), (6, 548), (0, 551)])); b = poli(a, y, [(0, 556), (17, 552), (21, 568), (15, 594), (0, 599)]); t.cor(NOE, b); t.cor(G3, b & (np.hypot(a / 9, (y - 588) / 10) < 1)); t.cor(OS, b & (y < 563) & (abs(a - 6) < 3.4)); return t.img
EX = np.array([-1, -.8, -.55, -.28, 0, .28, .55, .8, 1.]); L = []
for y, c0, w, d, s in ((488, 124, 26, 16, 1.6), (504, 122, 42, 24, 1.8), (522, 121, 45, 32, 2.0), (540, 122, 45, 42, 1.5), (556, 124, 41, 50, 1.3), (574, 126, 34, 42, 1.4), (592, 127, 25, 30, 1.6), (606, 128, 15, 20, 1.6)): L.append([P(123 + 1.18 * w * e, y, 20 + 1.1 * d * (1 - abs(e) ** s)) for e in EX])
chapa(m, 'antebraco_E', L, 5 * U, cara, (0, 0, 1), False, 2.2)
pres = lambda t: (t.cor(OS), t.cor(OSE, t.u > .5), t.img)[-1]
for x, z in ((103, 58), (143, 58)): m.tubo('antebraco_E', [P(x, 554, z, 8, 8), P(x, 578, z + 7, 9, 9.6), P(x + 2, 606, z + 6, 6, 6.4), P(x + 4, 640, z - 4, 0, 0)], pres, 8, livre=True, tampa=False)
for pts in ([(121, 518, 60, 4), (100, 504, 50, 7), (78, 494, 34, 7), (58, 472, 18, .4)], [(125, 518, 60, 4), (146, 504, 50, 7), (168, 494, 34, 7), (188, 472, 18, .4)], [(123, 516, 60, 4), (123, 498, 52, 9), (123, 476, 36, 7), (123, 450, 16, .4)]): LA('antebraco_E', pts, 5, ouro_c, (0, .5, .9), 4, False)
# ---- cinto em V com gema
gs = np.linspace(-180, 180, 25); volta = lambda rx, rz, y, dy: [P(rx * np.sin(np.radians(g)), y + dy * max(0, np.cos(np.radians(g))) ** 1.8, rz * np.cos(np.radians(g))) for g in gs]
m.pecas.append(dict(osso='quadril', P=np.array([volta(44, 34, 506, 16), volta(52, 42, 506, 18), volta(57, 48, 522, 26), volta(55, 46, 534, 34), volta(46, 38, 536, 34)]), n=24, pinta=lambda t: (t.cor(OU), t.cor(OUE, t.v > .66), t.img)[-1], par=False, dens=1., tampa=False, livre=True))
gema(m, 'quadril', P(0, 542, 52), (0, 1, 0), 30 * U, 19 * U, 8 * U, (OUC, OU, OUE)); gema(m, 'quadril', P(0, 542, 57), (0, 1, 0), 21 * U, 12 * U, 8 * U, (G1, G2, G3))
# ---- saiotes de aco
for pts, o in (([(34, 524, 40, 12), (56, 552, 48, 23), (78, 580, 48, 18), (98, 606, 42, .5)], (.45, .1, .9)), ([(40, 548, 36, 14), (68, 594, 46, 26), (96, 634, 46, 18), (122, 668, 38, .5)], (.5, .1, .85)), ([(50, 526, 4, 20), (72, 560, 0, 32), (90, 596, -8, 24), (106, 634, -16, .5)], (1, .2, .1)), ([(38, 526, -36, 18), (56, 560, -56, 28), (70, 596, -74, 20), (82, 632, -88, .5)], (.6, .1, -.8))): LA('saia', pts, 4, pl(5.), o, 6)
# ---- manto ate o chao, forro escuro e pano do meio
def manto(larg, fd):
    def f(t): o = np.sin(t.c * np.pi * fd + .5 * t.r); t.cor(MT); t.cor(MTE, o < -.72 + .30 * (1 - t.r)); b = np.minimum(t.c, 1 - t.c) * larg * (.35 + .65 * t.r); t.cor(OU, (b < 4 + 3 * t.r) | (t.r > .965 - .02 * np.sin(t.c * np.pi * fd * 1.7))); return t.img
    return f
def pano3(osso, topo, base, y0, dentes, pinta, olha, par, bojo=0., n=5):
    K = np.linspace(0, 1, len(dentes)); L = []
    for r in np.linspace(0, 1, n): L.append([P(topo(k)[0] + (base(k)[0] - topo(k)[0]) * r ** 1.15, y0 + ((dentes[i] if r == 1 else 838) - y0) * r, topo(k)[1] + (base(k)[1] - topo(k)[1]) * r ** 1.1 + bojo * np.sin(np.pi * r)) for i, k in enumerate(K)])
    chapa(m, osso, L, 3 * U, pinta, olha, par, 1.)
cv = lambda a, b, n: (lambda k: (a[0] + (b[0] - a[0]) * k + n[0] * np.sin(np.pi * k), a[1] + (b[1] - a[1]) * k + n[1] * np.sin(np.pi * k)))
escuro = lambda t: (t.cor(NO_), t.img)[-1]
pano3('saia', cv((38, 38), (34, -40), (24, -4)), cv((112, 30), (60, -128), (92, -8)), 530, [904, 846, 884, 838, 806, 852, 896, 848, 902], manto(170, 4.2), (.8, 0, -.5), True); pano3('saiat', cv((-36, -40), (36, -40), (0, -6)), cv((-66, -122), (66, -122), (0, -18)), 526, [886, 846, 902, 850, 878, 842, 908, 842, 878, 850, 902, 846, 886], manto(140, 4.4), (0, 0, -1), False, -4)
pano3('saia', cv((40, 20), (30, -34), (10, -3)), cv((110, 18), (56, -114), (76, -8)), 536, [840, 806, 850, 812, 838, 806, 846], escuro, (.8, 0, -.5), True, 0, 4); pano3('saiat', cv((-32, -34), (32, -34), (0, -4)), cv((-62, -108), (62, -108), (0, -14)), 534, [846, 820, 852, 816, 850, 820, 846], escuro, (0, 0, -1), False, 0, 4)
XS = np.array([-1, -.72, -.48, -.24, 0, .24, .48, .72, 1.]); L = [[P(w * x, y if d is None else d[i], z - 7 * x * x) for i, x in enumerate(XS)] for y, w, z, d in ((556, 21, 48, None), (640, 24, 54, None), (740, 27, 56, None), (0, 40, 52, [798, 766, 804, 836, 890, 836, 804, 766, 798]))]
chapa(m, 'saiaf', L, 3.5 * U, lambda t: A_.pinta(t.cor(MT), None, 'f', False, None, (4, 6)).img, (0, 0, 1), False, 1.4)
# ---- joelheira em losango, tornozeleira, bota de garras de ouro
for s_, dz in ((34, 0),): gema(m, 'canela', P(63, 690, 27), (0, 1, .08), 46 * U, 29 * U, 9 * U, (OUC, OU, OUE), (.12, 0, 1), True); gema(m, 'canela', P(63, 690, 33), (0, 1, .08), 35 * U, 20 * U, 15 * U, (ACC, AC, ACE), (.12, 0, 1), True)
for x, dx in ((44, -14), (82, 16)): LA('canela', [(x, 706, 22, 8), (x + dx * .7, 690, 20, 8), (x + dx, 668, 14, .4)], 4, ouro_c, (dx * .02, 0, 1), 2)
gt = np.linspace(0, 2 * np.pi, 13); an = lambda y, r0, k: [P(78 + r0 * np.sin(g), y + k * np.cos(g * 2) ** 2 * np.sign(np.cos(g * 2)), -14 + r0 * 1.16 * np.cos(g)) for g in gt]
m.pecas.append(dict(osso='canela', P=np.array([an(822, 20, -4), an(822, 27, -8), an(838, 31, 6), an(848, 29, 8), an(846, 20, 6)]), n=12, pinta=ouro_, par=True, dens=1., tampa=False, livre=False))
def bota(t): t.cor(AC); t.cor(ACE, (t.n[..., 1] < -.1) | (t.n[..., 0] < -.6)); g = abs(t.v - .80) < .05; t.cor(OU, g); return t.img
m.tubo('pe', [P(80, 872, -44, 20, 20), P(82, 868, -34, 27, 34), P(84, 866, -12, 30, 40), P(90, 878, 14, 36, 32), P(97, 888, 36, 40, 24), P(100, 894, 50, 34, 17), P(101, 896, 56, 0, 0)], bota, 12, H, True)
m.tubo('pe', [P(80, 909, -48, 18, 8), P(82, 909, -36, 29, 9), P(88, 909, 8, 37, 9), P(98, 909, 42, 42, 9), P(101, 909, 56, 34, 8)], lambda t: (t.cor(OU), t.cor(OUE, 918 - t.y / U > 911), t.img)[-1], 12, H, True)
for x, k in ((68, .92), (101, 1.06), (133, .92)): m.tubo('pe', [P(x - (x - 100) * .2, 888, 40, 9, 9), P(x, 888, 52, 14 * k, 14 * k), P(x + (x - 100) * .08, 896, 68, 11 * k, 12 * k), P(x + (x - 100) * .12, 908, 82 * k, 6 * k, 7 * k), P(x + (x - 100) * .14, 917, 90 * k, 0, 0)], ouro_, 8, (0, .3, 1), True, tampa=False)
# ---- dois dragoes de energia
def en(t, k=1.): t.cor(D1); t.cor(D2, abs(t.u - .5) < .17 + .05 * np.sin(t.v * 19)); return t.img             # sombra so na barriga, com beira em ondas
fl = lambda t: (t.cor(D1), t.cor(D2, t.c > .62), t.img)[-1]
for s in (1, -1):
    C = np.array(curva([P(x * s, y, z, r) for x, y, z, r in ((30, 446, -38, 14), (50, 410, -58, 25), (92, 382, -74, 31), (114, 346, -88, 31), (102, 308, -98, 30), (80, 278, -96, 29), (74, 246, -78, 28), (94, 224, -50, 27), (114, 226, -26, 23))], 2)); u_ = rabiola(m, 'drag' + ('E' if s > 0 else 'D'), 'tronco', [tuple(c) for c in C], en, (0, 5, 10), 10, 1., (.5 * s, 0, .86)); kd = 76 * U; d = V(.58 * s, -.30, .76); c = V(*P(120 * s, 236, -14))
    pt, jj = vibora(m, u_, c, d, (0, 1, .1), kd, D1, D2, D4, 'd8407f', 46, .85, c1('5c4496'), None, False, G3, 12, D5)
    f_ = lambda a, b, c_, w, o=(0, .4, .9): lamina(m, u_, [(*pt(*a), w * .7 * U), (*(V(*pt(*a)) * .5 + V(*pt(*b)) * .5), w * U), (*pt(*b), w * .8 * U), (*pt(*c_), .4 * U)], 4 * U, fl, o, 4 * U, False)
    for a, b, c_, w in (((.14, .14, .16), (.24, .34, -.18), (.20, .52, -.60), 9), ((-.14, .14, .16), (-.24, .34, -.18), (-.20, .52, -.60), 9), ((0, .17, .05), (0, .42, -.36), (0, .50, -.86), 12), ((.26, .06, 0), (.46, .10, -.36), (.54, .28, -.80), 10), ((-.26, .06, 0), (-.46, .10, -.36), (-.54, .28, -.80), 10), ((.24, -.05, -.04), (.42, -.20, -.36), (.50, -.20, -.74), 9), ((-.24, -.05, -.04), (-.42, -.20, -.36), (-.50, -.20, -.74), 9), ((0, .13, .62), (0, .24, .52), (0, .32, .36), 5)): f_(a, b, c_, w)
    T = uni(np.gradient(C[:, :3], axis=0)); cen = V(*P(122 * s, 304, -8))
    for k, L_, w, g in ((2, 50, 13, .5), (3, 60, 15, -.6), (5, 62, 16, .7), (6, 66, 17, -.5), (8, 70, 18, .5), (9, 72, 18, -.7), (11, 72, 18, .6), (12, 70, 18, -.4), (14, 66, 17, .5), (15, 60, 16, -.6)):
        n = C[k, :3] - cen; n = uni(n - T[k] * (n @ T[k])); n = uni(n + np.cross(T[k], n) * g * .8); a = C[k, :3] + n * C[k, 3] * .6; b = a + (n * .75 - T[k] * .55) * L_ * .55 * U; e = a + (n * .72 - T[k] * 1.05) * L_ * U; lamina(m, f'drag{"E" if s > 0 else "D"}{1 if k < 5 else 2 if k < 10 else 3}', [(*a, w * .7 * U), (*((a + b) / 2), w * U), (*b, w * .85 * U), (*e, .4 * U)], 5 * U, fl, tuple(np.cross(T[k], n) * s), 5 * U, False)
# ---- elmo felino
AN = [(-30, [(0, 54), (8, 53), (15, 49), (19, 42), (20, 34), (18, 25), (13, 21), (0, 23)]), (-18, [(0, 73), (10, 71), (19, 64), (25, 53), (27, 40), (25, 25), (19, 16), (0, 18)]), (-2, [(0, 78), (10, 75), (19.5, 67), (26, 55), (28.5, 40), (27, 24), (21, 13), (0, 16)]),
    (12, [(0, 75), (9, 72), (17.5, 63.5), (24.5, 52), (27.5, 40), (26.5, 26), (21.5, 12), (0, 15)]), (23, [(0, 65), (8, 62), (15.5, 55), (21, 46), (24, 36), (24, 26), (20, 12.5), (0, 15)]), (31, [(0, 53), (6.5, 50.5), (12.5, 45), (17, 38), (19.4, 31), (19.2, 23), (16, 13), (0, 15)]),
    (38.5, [(0, 41), (5, 39), (9.5, 34.5), (12.6, 29.8), (13.8, 25), (13, 19), (10.8, 14), (0, 15)]), (45, [(0, 32), (3.4, 30.4), (6.4, 27.6), (8.2, 24.6), (8.6, 21.5), (7.8, 18), (6, 15.8), (0, 16)]), (49.5, [(0, 24.5)] * 8)]
def elmo(t):
    a, h, z = abs(t.x) / QX, (t.y - YC) / QY, (t.z - ZC) / QZ; av = t.u > .87; t.cor(AC); t.cor(ACE, (z < 6 + .30 * (44 - h)) & (h < 60 - .5 * (z + 20)) | (a > 20)); t.cor(ACC, (h > 60) & (abs(a - 9) < 2.) & (z < 20)); f = z > 12
    t.cor(NOE, f & poli(a, h, [(3.6, 30), (8, 39.5), (16, 46), (25, 49), (25.5, 40), (20, 31.5), (13, 27), (7, 27)])); t.cor(ACS, f & poli(a, h, [(8, 30), (13, 30), (19, 34), (23, 40), (22, 44), (16, 42), (10, 37)])); t.cor(ACE, f & (h < 19)); t.cor(NOE, f & poli(a, h, [(0, 25.5), (4, 26), (5.4, 23), (2.4, 20.4), (0, 20)])); t.cor(NOE, f & traco(a, h, [(8, 24), (15, 20.5), (21, 23)], .9)); t.cor(NOE, av); return t.img
molde(m, 'cabeca', [[q(x, h, z) for x, h in l_] for z, l_ in AN], elmo, 3.4); m.pecas[-1]['solido'] = True
la = lambda o, pts, e, f, olha, dob=0., par=True: lamina(m, o, [(*q(*k[:3]), k[3] * QX) for k in pts], e * QX, f, olha, dob * QX, par, 1.6)
la('cabeca', [(0, 33, 47, 4), (6, 42, 42, 6), (14, 53, 33, 6.4), (22, 64, 20, 5), (29, 74, 6, 3), (33, 82, -4, .2)], 3.4, lambda t: (t.cor(OU), t.cor(OUE, t.c > .72), t.img)[-1], (.25, .45, 1), 2.)
gema(m, 'cabeca', q(0, 57, 33), (0, 1, -.62), 23 * QX, 12 * QX, 5 * QX, (OUC, OU, OUE), (0, .6, 1)); gema(m, 'cabeca', q(0, 57.5, 36), (0, 1, -.62), 17 * QX, 8 * QX, 6 * QX, (G1, G2, G3), (0, .6, 1))
ore = lambda t: (t.cor(AC), t.cor(ACE, t.c > .6), t.img)[-1]; ore2 = lambda t: (t.cor(ACE), t.img)[-1]
la('cabeca', [(15, 64, -4, 9), (19, 74, -14, 8), (22, 82, -26, 4.6), (24, 88, -38, .2)], 3.4, ore, (.6, .5, .5), 2.4); la('cabeca', [(24, 46, -8, 10), (30, 53, -20, 8), (35, 60, -33, 4), (38, 66, -44, .2)], 3.2, ore2, (.9, .2, .4), 2.2); la('cabeca', [(24.5, 28, -2, 9), (30, 29, -14, 7.4), (36, 33, -26, 4), (40, 38, -36, .2)], 3.0, ore, (.9, 0, .4), 2.); la('cabeca', [(0, 74, -6, 7), (0, 82, -20, 8), (0, 84, -36, 5), (0, 80, -52, .2)], 3.4, ore, (.2, 1, 0), 2.4, False)
m.tubo('cabeca', [q(12.4, 19, 34, 4.6, 5), q(13.8, 11.5, 37, 4.8, 5.2), q(14.4, 2, 38, 3.6, 4), q(13.6, -11, 35, 0, 0)], pres, 8, par=True, tampa=False)
gj = np.linspace(-98, 98, 11); vq = lambda c, rx, rz, a, k: [q(rx * np.sin(np.radians(g)), a + k * (abs(g) / 98) ** 2, c + rz * np.cos(np.radians(g))) for g in gj]
chapa(m, 'queixo', [vq(2, 18.5, 31, 14, 9), vq(2, 19, 32, 7, 9), vq(1, 15.5, 26, -2, 10), vq(0, 8, 14, -6, 8)], 2.4 * QX, lambda t: (t.cor(AC), t.cor(ACE, (t.r > .55) | (abs(t.c - .5) > .30)), t.cor(NOE, t.r < .10), t.img)[-1], (0, 0, 1), False, 1.6)
m.tubo('queixo', [q(0, 9, -4, 14, 5), q(0, 10, 12, 15, 5), q(0, 10, 24, 10, 4), q(0, 10, 29, 0, 0)], cor(GOELA), 8, H); m.tubo('queixo', [q(0, 14.5, 6, 6, 1.6), q(0, 15, 18, 6, 2), q(0, 14.5, 26, 3, 1), q(0, 14, 28, 0, 0)], cor(LING), 7, H)
# ---- espada de luz: cabo, guarda em lua com gema, lamina larga com ombro
FIO = uni(V(-.44, -.50, .75)); GE = 1.5; lado_ = uni(np.cross(V(0, 1, 0), FIO)); alto_ = np.cross(FIO, lado_); O = V(*P(-146, 622, 8)) + FIO * 26 * U * GE; ep = lambda s, h, w=0: tuple(O + (FIO * s + alto_ * h + lado_ * w) * U * GE)
def luz_(t):
    k = (t.p - O) / U / GE; s, h = k @ FIO, k @ alto_; t.cor(D1); t.cor(D2, (h < 0) | (s < 14)); t.cor(D5, (s < -46) | (abs(h) > 48)); return t.img
eb = lambda s, a, b: (*ep(s, 0), b * U * GE, a * U * GE)
m.tubo('espada', [eb(s, a, b) for s, a, b in ((-60, 3, 3), (-56, 7.5, 6), (-48, 7.5, 6), (-43, 4.4, 4), (-20, 4.0, 3.6), (0, 4.6, 4), (18, 5.5, 4.5))], luz_, 8, tuple(alto_), livre=True, tang=[tuple(FIO)] * 7)
m.tubo('espada', [eb(s, a, b) for s, a, b in ((14, 7, 4.4), (28, 15, 5.4), (44, 13, 5), (62, 11, 4.6), (80, 21, 5), (92, 18.5, 4.6), (150, 17.5, 4.2), (206, 16, 3.6), (218, 19, 3.2), (262, 0, 0))], luz_, 4, tuple(alto_), livre=True, tang=[tuple(FIO)] * 10, tampa=False, dens=1.4)
LU = ((14, 5, 0), (24, 6, 4.4), (36, 5, 0)), ((12, 20, 0), (21, 21, 4.4), (31, 19, 0)), ((18, 36, 0), (25, 36, 3.4), (33, 32, 0)), ((33, 50, 0), (38, 48, 2), (43, 44, 0)), ((58, 58, 0), (58.6, 57.6, .4), (59, 57, 0))
for h_ in (1, -1):
    for w_ in (1, -1): chapa(m, 'espada', [[ep(a, h * h_, w * w_) for a, h, w in l_] for l_ in LU], 1.6 * U, luz_, tuple(lado_ * w_), False)
gema(m, 'espada', ep(24, 0), tuple(FIO), 19 * U * GE, 11 * U * GE, 8 * U * GE, (G1, G2, G3), tuple(alto_))
# ---- movimento: chama, ergue e corta
def invocacao(Z, pn):
    def ar(corpo, cD, fD, rumo):                                            # rumo: para onde a lamina aponta no mundo (+x = esquerda dele); nivela desconta o giro do braco
        b = uni(V(*rumo)); e = np.cross(FIO, b); return {**corpo, **aponta(m, 'D', cD, fD), 'espada': tuple(uni(V(*e, 1 + FIO @ b)))}
    Z = {**Z, 'espada': (0, 0, 0, 1)}
    chama = ar({**aponta(m, 'E', (.55, -.80, -.10), (.35, -.85, .35)), **pes((.05, 0, .16, 0), (.08, 0, -.18, 6)), 'baixa': .16, 'quadril': (0, -8, 0), 'tronco': (4, -8, 0), 'cabeca': (4, 14, 0)}, (.55, -.45, .70), (.10, .20, .97), (.50, .66, .56))
    ergue = ar({**aponta(m, 'E', (.60, -.72, .30), (.10, -.35, .92)), **pes((.05, 0, .10, 0), (.10, 0, -.34, 10)), 'baixa': .20, 'leva': -.04, 'quadril': (0, -18, 0), 'tronco': (-10, -24, 0), 'cabeca': (6, 38, 0)}, (.62, .72, -.10), (.10, .96, -.25), (.10, .80, -.58))
    corta = ar({**aponta(m, 'E', (.75, -.55, -.35), (.55, -.60, .55)), **pes((.05, 0, .48, 0), (.10, 0, -.46, 32)), 'baixa': .30, 'leva': .10, 'quadril': (4, 18, 0), 'tronco': (18, 26, 0), 'cabeca': (-16, -38, 0)}, (.05, -.10, 1.), (-.25, -.10, .96), (.18, .02, .98))
    segue = ar({**corta, 'baixa': .34, 'tronco': (24, 36, 0), 'quadril': (4, 22, 0)}, (-.25, -.50, .83), (-.75, -.35, .55), (.90, -.06, .42))
    return cena((0, Z), (.16, chama), (.30, {**chama, 'baixa': .18}), (.44, ergue), (.52, {**ergue, 'baixa': .24, 'tronco': (-13, -28, 0)}), (.59, corta, 'cai'), (.65, segue, 'bate'), (.78, {**segue, 'baixa': .30}), (1, Z))
nivela(m, 'espada')
anima_bipede(m, ((.32, -.94, .04), (.42, -.88, .22)), 'pesado', 'joelho', passo=20, pesado=.5, cenas=dict(ataque=invocacao), tempos=dict(ataque=1.8, andar=1.15), mexe={'saiaf': (3, 0, 0), 'saia': (2, 0, 3), 'saiat': (3, 0, 0), **{f'drag{l}{i}': (3, 2 * i, 3) for l in 'ED' for i in (1, 2, 3)}})
saia_segue(m, ['saiaf'], ['saia'], ['saiat'])
rv.margem(m); OL, NO = rv.pousa(m, elmo, *(float(k) for k in q(14.5, 37.5, 0)[:2]), .022)
MED = olho_livre(rv.medidas('elyntros', OL, NO, .200, iris=[[238, 134, 182], [216, 64, 127], [140, 40, 88]], longe=4.8), 24, 1.05, .80)
CARAS = rv.caras(dict(abre=.95, bravo=.95, pupila=.6, boca=0), feliz=dict(boca=.25), animado=dict(abre=1.2, bravo=.4, boca=.45), bravo=dict(abre=.9, bravo=1.2, boca=.4), triste=dict(abre=1.0, bravo=-.4), assustado=dict(abre=1.45, bravo=0, boca=.4, pupila=.4), desconfiado=dict(abre=.55), piscadinha=dict(abre=1., bravo=.4, boca=.15), ferido=dict(boca=.2))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', elmo, MED, CARAS, tudo=True) else 1)
