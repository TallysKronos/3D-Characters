"""379 Redemastro, adulto (linha Saciventim): morcego de vento sobre uma mola preta de fio creme, base de cupula, asas de capa com faixa creme e barra vermelha, espiral no peito, espiral vermelha na bochecha, lamina creme na testa e um rotor vermelho de aro creme preso por cordas, com fita atras. O rotor gira de verdade no ataque.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=826)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from potro import casco
from voo import poli, molde
from preguica import Peles, Rosto, SV
import rosto_vivo as rv
_PR, _VM, _CR = ('4c3e3e', '2c2223'), ('cc363c', '86242a'), ('fce6c6', 'd8b088')
preto, verm, creme = (dupla(*c) for c in (_PR, _VM, _CR)); PR, PRE, VM, VME, CR, CRE, TINTA, GOELA = map(c1, (*_PR, *_VM, *_CR, '160e10', '5c1820'))
R = Regua(.0053, 1072, 530); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Redemastro', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
TOMBO = np.radians(21); CX, CY, RA, RB = 1131, 267, 133, 82      # rotor: centro no perfil, inclinacao, raio de fora e de dentro
m.osso('base', None, p(0, 1072, 500)); m.osso('mola1', 'base', p(0, 1072, 496)); m.osso('mola2', 'mola1', p(0, 1072, 456)); m.osso('tronco', 'mola2', p(0, 1072, 414)); m.osso('cabeca', 'tronco', p(0, 1050, 366)); m.osso('asa', 'tronco', p(30, 1072, 362), True); m.osso('rotor', 'cabeca', p(0, CX, CY)); m.osso('fita1', 'rotor', p(0, 1220, 228)); m.osso('fita2', 'fita1', p(0, 1212, 280))
def solta(o, G, W, f, dens=1.6):
    """Pele sem espelho: cada lado tem a propria pintura."""
    G = np.array(G); couro(m, o, G, np.array(W), f, dens, tuple(G.mean((0, 1)))); m.pecas[-1].update(par=False, livre=True)
# ---- base em cupula: bico escuro entre bocas creme, quatro lados iguais
def bas(t):
    Y = R.Y(t.y); g = (np.degrees(np.arctan2(t.x, t.z)) + 45) % 90 - 45; t.cor(PR); t.cor(PRE, t.n[..., 1] < -.3); c = (Y > 513 - 3 * abs(g) / 45) & (abs(g) > 17) & ~(abs(abs(g) - 45) < (526 - Y) * .85); arco = (abs(g) / 21) ** 2 + ((531 - Y) / 14) ** 2 < 1; t.cor(CR, c & ~arco); t.cor(PRE, arco); return t.img
m.tubo('base', [(*p(0, 1072, Y), r * K, r * K) for Y, r in ((494, 0), (495, 9), (498, 15), (503, 27), (510, 37.5), (518, 45), (525, 49), (530, 50.5))], bas, 32, (0, 0, 1), livre=True, dens=2.6)
# ---- mola: fita grossa em helice que encolhe para baixo, fio creme na beira de fora
TV = 3.1; n = 60; s = np.linspace(0, 1, n); g = 2 * np.pi * TV * s + 2.2; Yh = 414 + 86 * s ** .93; Rh = I(s, [0, .1, .4, .72, .92, 1], [14, 25, 24, 17, 9, 5]); rw = I(s, [0, .08, .5, .85, 1], [4, 8.6, 8, 6.4, 5]); G, W = [], []
for a, Y, r, w in zip(g, Yh, Rh, rw):
    c = np.array(p(r * np.sin(a), 1072 - r * np.cos(a), Y)); f = V(np.sin(a), 0, np.cos(a)); u = V(0, 1, 0); G.append([c + (f * np.cos(q) * w * .78 + u * np.sin(q) * w * .92) * K for q in np.linspace(-np.pi, np.pi, 9)]); a1, a2 = float(degrau(-Y, -474, -440)), float(degrau(-Y, -430, -412)); W.append([[1 - a1, a1 - a2, a2]] * 9)
def mol(t): t.cor(PR); t.cor(PRE, (t.u < .30) | (t.u > .93)); t.cor(CR, (t.u > .36) & (t.u < .60)); return t.img
solta(['mola1', 'mola2', 'tronco'], G, W, mol, 1.8)
# ---- tronco em cunha e espiral creme no peito
TY, TX_, TA, TB = [342, 356, 370, 386, 402, 418, 430, 438], [1062, 1064, 1066, 1068, 1070, 1073, 1075, 1076], [24, 38, 42, 36, 27, 16, 8, 0], [18, 23, 26, 28, 26, 19, 9, 0]
def tor(t): t.cor(PR); t.cor(PRE, (t.n[..., 1] < -.62) | (t.n[..., 2] < -.3) & (R.Y(t.y) < 380)); return t.img
m.tubo('tronco', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in zip(TY, TX_, TA, TB)], tor, 18, livre=True, dens=1.6, tampa=False)
def peito(a, Y, f=1.): A_, B_, X = (float(I(Y, TY, q)) for q in (TA, TB, TX_)); return p(a, X - B_ * np.sqrt(max(.02, 1 - min(1, abs(a) / A_) ** 2)) - f, Y)
Q = SV([(-3, 427, .3), (-11, 416, 4.4), (-15, 404, 6.4), (-12, 392, 6.4), (-2, 385, 5.6), (9, 386, 4.8), (15, 393, 4.), (13, 402, 3.2), (4, 406, 2.), (-2, 404, .3)], 3); T = np.gradient(Q[:, :2], axis=0); T /= np.hypot(*T.T)[:, None]
solta(['tronco', 'cabeca'], [[peito(q[0] - t_[1] * q[2] * h, q[1] + t_[0] * q[2] * h, 2.4 if abs(h) < .9 else -.6) for h in (-1, -.8, 0, .8, 1)] for q, t_ in zip(Q, T)], [[[1, 0]] * 5] * len(Q), creme, 1.6)
# ---- asas: ombro preto, membrana vermelha e capa em tres pontas
def braco(t): t.cor(PR); t.cor(PRE, t.n[..., 1] < -.3); return t.img
P.mc('asa', [(20, 1068, 356, 13), (48, 1078, 352, 11), (76, 1086, 348, 9), (92, 1094, 340, 0)], braco, .8, 9)
def memb(t): t.cor(VM); t.cor(VME, (t.c > .62) | (t.r < .16)); return t.img
AR = [0, .2, .4, .6, .8, 1]; cima = SV([(24, 1062, 358), (52, 1072, 354), (80, 1080, 352)], 3); baixo = SV([(22, 1070, 404), (36, 1068, 398), (52, 1066, 402), (70, 1066, 420)], 2); G = chapa(m, 'asa', [[p(*(np.array([I(c, np.linspace(0, 1, 7), cima[:, k]) for k in range(3)]) * (1 - r) + np.array([I(c, np.linspace(0, 1, 7), baixo[:, k]) for k in range(3)]) * r)) for c in np.linspace(0, 1, 8)] for r in AR], 2.4 * K, memb, (.2, 0, 1), True, 1.6)
C0, C5, C1 = [SV(q, 4) for q in ([(80, 1078, 349), (68, 1062, 404), (49, 1052, 460)], [(86, 1084, 345), (116, 1084, 396), (80, 1118, 505)], [(90, 1098, 342), (132, 1128, 374), (155, 1164, 450)])]; cs = np.linspace(0, 1, 15); L = []
for i in range(9):
    r = i / 8; q = SV([C0[i], C5[i], C1[i]], 7); u = np.sin(np.pi * np.clip(cs / .5, 0, 1)) * (cs < .5); v = np.sin(np.pi * np.clip((cs - .5) / .5, 0, 1)) * (cs > .5); L.append([p(x[0] + 5 * v_ * r, x[1] - 5 * np.sin(np.pi * c) * np.sin(np.pi * r), x[2] - 40 * u_ * r ** 3 - 9 * v_ * r ** 3) for x, c, u_, v_ in zip(q, cs, u, v)])
def capa(t):
    b = 1 - .50 * np.sin(np.pi * np.clip(t.c * .92 + .03, 0, 1)) ** .75; t.cor(PR); t.cor(PRE, (t.c < .34) & (t.r > .30 + .5 * t.c)); ba = t.r > b; t.cor(VM, ba); t.cor(VME, ba & ((t.c < .40) | (abs(t.c - .5) < .012))); t.cor(CR, (t.r > b - .13) & (t.r < b)); o = t.r < .17 * (1 - abs(t.c - .25) * 1.2); t.cor(VM, o & (t.c < .75)); t.cor(CR, (t.c < .8) & (abs(t.r - .19 * (1 - abs(t.c - .25) * 1.2)) < .028)); return t.img
G = chapa(m, 'asa', L, 3 * K, capa, (.6, .2, .7), True, 2.4); forro(m, 'asa', G, (.6, .2, .7), 4.4 * K, lambda t: (t.cor(VM), t.cor(VME, abs((t.c * 4) % 1 - .5) > .44), t.img)[-1])
P.bola('asa', (75, 1072, 376), 7.4, creme, True, 9); P.fio('asa', [(88, 1088, 348), (82, 1074, 352), (76, 1069, 362), (75, 1071, 374)], 3., creme, True, 7)
# ---- cabeca
C = Rosto(P, [((0, 346, 1044), (32, 24, 22, 29, 30), 2.2), ((0, 360, 1020), (19, 12, 14, 15, 24), 2.1)], 1044., 988., ([1002, 1070], [360, 348]), (362, 15, 13)); BO, OV = [], []
sorri = lambda a: 366 - 5.5 * np.clip(a / 16, 0, 1.2) ** 1.6; funda = lambda a: 366 + 9.5 * np.sqrt(np.clip(1 - (a / 14) ** 2, 0, 1))
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1040; t.cor(PR); t.cor(PRE, t.n[..., 1] < -.72); t.cor(CR, f & (a < (350 - Y) * .34) & (Y < 350))
    u = f & (Y > sorri(a)) & (Y < funda(a)) & (a < 14); t.cor(TINTA, f & (Y > sorri(a) - 1.1) & (Y < funda(a) + 1) & (a < 15)); t.cor(TINTA, f & risco(a, Y, [(0, 365.4, .9), (10, 363, .9), (17.5, 358.5, .3)])); t.cor(VM, u); t.cor(GOELA, u & (Y < sorri(a) + 3.4))
    if BO:
        d = (np.stack([abs(t.x), t.y, t.z], -1) - BO[0]) / K; x, y = d @ BO[2], d @ BO[3]; q = np.hypot(x, y); o = (abs(d @ BO[1]) < 6); t.cor(VM, o & (q < 7.6)); g = np.degrees(np.arctan2(y, x)) / 360; t.cor(PRE, o & (q > 1.2) & (q < 6.2) & (((q / 4.4 - g) % 1) < .30))
    return t.img
C.pele((1073, 1070, 1062, 1052, 1042, 1033, 1026, 1019, 1013, 1009, 1006.3), cara, 3.6)
def frente(a, Y, h=0.): return C.sup(a, Y, h)
for a, h in ((9.5, 7.6),): y = float(sorri(a)) - .6; m.tubo('cabeca', [(*frente(a, y, .3), 2.4 * K, 2 * K), (*frente(a - .3, y + h * .45, 1.4), 1.9 * K, 1.5 * K), (*frente(a - .8, y + h, 1.6), 0, 0)], dupla('fff6e6', 'e0cdb4'), 6, par=True, tampa=False)
for q in ([(15, 1038, 336, 11), (27, 1046, 328, 9.4), (36, 1056, 318, 5.4), (35, 1062, 303, 0)], [(23, 1040, 345, 11), (37, 1054, 345, 8.6), (47, 1066, 338, 5), (52, 1076, 325, 0)], [(24, 1040, 356, 10), (37, 1056, 358, 7.4), (50, 1072, 350, 0)], [(22, 1044, 366, 9), (33, 1058, 369, 6.4), (43, 1070, 365, 0)]): P.mc('cabeca', q, preto, .62, 7)
for q in ([(0, 1056, 332, 15), (0, 1070, 326, 9), (0, 1080, 312, 0)], [(0, 1062, 348, 16), (0, 1078, 344, 10), (0, 1092, 334, 0)], [(9, 1062, 362, 13), (12, 1078, 362, 8), (14, 1090, 356, 0)]): P.mc('cabeca', q, preto, .8, 7, True)
# ---- no da testa, lamina e cordas (ficam na cabeca; so o rotor gira)
KN = (0, 1014, 329); no_bola(m, 'cabeca', p(*KN), 10 * K, _CR[0], _CR[1], (0, .1, 1), False, .8)
P.mc('cabeca', [(0, 1010, 326, 7), (-3, 996, 308, 9), (-3, 1006, 282, 10), (6, 1044, 248, 9), (24, 1106, 224, 6), (44, 1160, 206, 0)], lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 0] > .55), t.img)[-1], .55, 8, False)
UZ = V(0, np.sin(TOMBO), -np.cos(TOMBO)); UN = V(0, np.cos(TOMBO), np.sin(TOMBO)); CC = V(*p(0, CX, CY))
def rot(g, r, h=0.): return CC + V(1, 0, 0) * r * K * np.sin(g) - UZ * r * K * np.cos(g) + UN * h * K      # g = 0 na frente
def cordel(o, L, r=1.7): P.fio(o, np.array(L), r, creme, True, 6, None)
A1 = rot(np.radians(74), RB + 2, 9); no = np.array(p(4, 1006, 324)); B1 = rot(np.radians(52), RA, 3); C1_ = rot(np.radians(15), RA, 4); D1 = rot(np.radians(136), RB + 2, 9)
for a, b in ((no, A1), (A1, B1), (np.array(p(27, 1040, 338)), A1), (no, D1), (D1, rot(np.radians(146), RA, 3))): cordel('cabeca', [a, a * .5 + b * .5, b])
for c in (A1, D1): m.tubo('cabeca', [(*(c + V(0, h * K, 0)), r * K, r * K) for h, r in ((-4, 1), (-2, 3.8), (2, 3.8), (4, 1))], creme, 7, (0, 0, 1), True)
# ---- rotor: aba conica, parede de dentro, aro creme e faixa que cruza a aba
SEC = [(RA, 0), (RA - 17, 4.4), (RA - 34, 7.6), (RB, 9), (RB - 1.5, 8), (RB - 3, -8), (RB, -8), (RB + 2.4, 4), (RA - 26, 1), (RA, -2.6), (RA, 0)]; gs = np.linspace(0, 2 * np.pi, 49)
def rotc(t):
    d = np.stack([t.x, t.y, t.z], -1) - CC; x, z = d[..., 0] / K, -(d @ UZ) / K; r = np.hypot(x, z); g = np.degrees(np.arctan2(x, z)) % 360; c = t.u < .39; t.cor(VME); t.cor(VM, c); f = np.clip((g - 195) / 150, 0, 1); meio = RA - 4 - (RA - RB - 6) * (1 - f) ** 1.2; w = 8.5 * np.sin(np.pi * f) ** .7; t.cor(CR, c & (abs(r - meio) < w) & (f > 0) & (f < 1)); f2 = np.clip((g - 20) / 130, 0, 1); t.cor(VME, c & (abs(r - (RA - 6 - 40 * f2)) < 5 * np.sin(np.pi * f2)) & (f2 > 0) & (f2 < 1)); return t.img
solta(['rotor', 'fita1'], [[rot(a, r, h) for r, h in SEC] for a in gs], [[[1, 0]] * len(SEC)] * 49, rotc, 2.)
L = np.array([rot(a, RA + .5, -1) for a in gs]); T = np.gradient(L, axis=0); T[0] = T[-1] = L[1] - L[-2]; T = uni(T); m.tubo('rotor', [(*q, 4.4 * K, 4.4 * K) for q in L], creme, 7, tuple(UN), livre=True, dens=.9, tampa=False, tang=T, corte=[uni(np.cross(t, UN)) for t in T])
for a in (52, -52, 146, -146):
    c, d = rot(np.radians(a), RA + .5, -1), rot(np.radians(a + 3), RA + .5, -1) - rot(np.radians(a - 3), RA + .5, -1); d = uni(d); m.tubo('rotor', [(*(c + d * h * K), r * K, r * K) for h, r in ((-5, 4), (-3.4, 6.4), (-.4, 6.4), (0, 5), (.4, 6.4), (3.4, 6.4), (5, 4))], creme, 8, tuple(UN), livre=True, tang=[tuple(d)] * 7)
# ---- fita vermelha em S atras
QF = SV([(0, 1206, 240, 4), (5, 1220, 252, 9), (3, 1222, 270, 10.5), (-5, 1206, 288, 10.5), (-6, 1210, 308, 11), (2, 1224, 326, 11), (8, 1218, 346, 9.6), (4, 1200, 360, 6.4), (-6, 1192, 380, .5)], 3); QF = QF + (0, 6, -16, 0); PF = np.array([p(*q[:3]) for q in QF]); T = uni(np.gradient(PF, axis=0)); NF = V(.86, 0, .5); LF = uni(np.cross(T, NF)); w2 = degrau(-QF[:, 2], -296, -264)
G = almofada(np.array([[c + l * q[3] * K * h + NF * (1.6 - 1.2 * abs(h)) * K for h in (-1, -.5, 0, .5, 1)] for c, l, q in zip(PF, LF, QF)]), 2.6 * K, tuple(NF)); w2 = np.r_[w2[0], w2, w2[-1]]
def fit(t): t.cor(VM); k = (R.Y(t.y) > 262) & (R.Y(t.y) < 300) | (R.Y(t.y) > 332); t.cor(VME, k); return t.img
solta(['fita1', 'fita2'], G, np.repeat(np.stack([w2, 1 - w2], -1)[:, None], G.shape[1], 1), fit, 1.5)
# ---- movimento: a mola encolhe em zigue-zague e estica; o rotor gira
def eixo(g): g = np.radians(g) / 2; return (*(UN * np.sin(g)), np.cos(g))
def mola(k, x=0., z=0.): return {'mola1': (24 * k + x, 0, z), 'mola2': (-50 * k + x, 0, z), 'tronco': (27 * k + x, 0, z)}
def esp(f): a = S(f); return {**mola(.16 + .12 * a), 'base': (0, 0, 0), 'cabeca': (-2 * S(f, 1, -.1), 4 * S(f, 1, .3), 0), 'rotor': eixo(8 * S(f, 1, .15)), **par('asa', 0, 3 * a, 4 * a), 'fita1': (4 * S(f), 0, 5 * S(f, 1, -.1)), 'salto': 0.}
Z = esp(0); H_ = 326 * K
def gira(c, G): return lambda f: {**c(f), 'rotor': eixo(float(I(f, *zip(*G))))}
def anda(f):
    h, g = pula(f, 1); return {**mola(.12 + 1. * g - .28 * h, 3 * h), 'base': (14 * h, 0, 0), 'cabeca': (-6 * h + 4 * g, 0, 0), 'rotor': eixo(360 * f), **par('asa', 0, -6 * h, 24 * h - 8 * g), 'fita1': (18 * h, 0, 0), 'fita2': (12 * h, 0, 0), 'salto': .11 * H_ * h}
def vit(f): h, g = pula(f); return {**mola(.12 + 1.1 * g - .3 * h), 'base': (0, 0, 5 * S(f) * h), 'cabeca': (-10 * h, 0, 5 * S(f)), 'rotor': eixo(720 * f), **par('asa', 0, -8 * h, 42 * h - 8 * g), 'salto': .17 * H_ * h}
fundo = {**Z, **mola(1.25, -2), 'cabeca': (8, 0, 0), **par('asa', 0, 6, -10)}
at = gira(cena((0, Z), (.28, fundo), (.36, {**fundo, **mola(1.4, -3)}), (.46, {**Z, **mola(-.25, 9), 'base': (20, 0, 0), 'pos': (0, 0, .22), 'salto': .26 * H_, 'cabeca': (12, 0, 0), **par('asa', 0, -14, 46), 'fita1': (30, 0, 0)}, 'cai'), (.58, {**Z, **mola(.95, 8), 'pos': (0, 0, .30), 'cabeca': (10, 0, 0), **par('asa', 0, 4, 8)}, 'bate'), (.74, {**Z, **mola(.0, -2), 'pos': (0, 0, .14)}), (1, Z)), ((0, 0), (.28, -60), (.36, -70), (.58, 760), (.8, 1060), (1, 1080)))
da = cena((0, Z), (.14, {**Z, **mola(.2, -7, 4), 'cabeca': (-14, 12, 6), **par('asa', 0, 0, 26)}, 'bate'), (.32, {**Z, **mola(.5, 6, -4), 'cabeca': (12, 0, -6)}), (.50, {**Z, **mola(.2, -6, 3)}), (.68, {**Z, **mola(.3, 4, -1)}), (1, Z))
C_ = {**Z, 'base': (0, 0, 54), 'mola1': (4, 0, 6), 'mola2': (-6, 0, 6), 'tronco': (2, 0, 4), 'cabeca': (6, 0, 0), 'asa_E': (0, 0, -34), 'asa_D': (0, 0, 32), 'fita1': (0, 0, -40), 'fita2': (0, 0, -30)}
qu = gira(cena((0, Z), (.10, {**Z, **mola(.2, -7, -5), 'cabeca': (-12, 0, -8)}, 'bate'), (.28, {**Z, **mola(1., 8, 6), 'cabeca': (14, 0, 8)}), (.40, {**Z, **mola(.4, 2, -10), 'cabeca': (8, 0, -8)}), (.58, C_, 'cai'), (.65, {**C_, 'base': (0, 0, 47), 'salto': .02 * H_}, 'bate'), (.74, C_, 'cai'), (1, C_)), ((0, 0), (.3, 80), (.6, 260), (.8, 330), (1, 340)))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {}, {}, dict(espera=2.4, andar=.8, ataque=1.4, dano=.9, vitoria=1.5, queda=2.), {}); m.voa = True      # sem quadril: o encosto automatico da queda entortava o rotor
rv.separa_forro(m); rv.margem(m); BO[:] = rv.pousa(m, cara, 23.5 * K, y_(356), 3 * K); BO[1] = uni(BO[1]); BO[2:] = eixos(BO[1], 0)
GIRO, A, B = 24, 8.6 * K, 5.2 * K; OC, NO = rv.pousa(m, cara, 13.5 * K, y_(349), 3 * K); print('olho', OC, NO); NO = uni(NO * V(.8, .3, 1)); OC = OC - NO * .5 * K
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '98ecc0', _PR[0], '140c0e', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('redemastro', OC, NO, KO, iris=[[196, 250, 220], [140, 232, 184], [70, 168, 124]], longe=5.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 12)
CARAS = rv.caras(dict(abre=1.6, bravo=.9, pupila=.6, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(bravo=0, pupila=.35), animado=dict(bravo=.3), triste=dict(bravo=.1), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # sorriso pintado: a boca nao mexe
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
