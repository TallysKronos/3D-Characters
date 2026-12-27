"""356 Fulguar, adulto Eletrico (linha Pangolim trovejante, com o Bastiao): dragao guerreiro de pe, corpo roxo largo, peito creme com raio roxo e varetas douradas em V, ombreiras e saiote de escamas azuis e ciano de friso dourado, dois leques enormes de vareta com nos laranja que sobem em hastes de ponta de raio, mascara azul de crista dourada sobre focinho creme, garras em gancho e rabo couracado que curva para o lado com dois raios na ponta. A arte mostra o rugido de boca aberta: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=766). Os raios entre as hastes sao efeito e ficam para o jogo."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import tronco_
from dragao_pipa import rente_
from cenas import *
from corpos import *
from vivo import *
from canino_vivo import olho_solto, plano
from potro import mecha as pmecha, perna, Regua
from maka import Molde, risco
from voo import molde, poli
import rosto_vivo as rv
SV = lambda L, n=2: suave(np.array(L, float), n)
_AZ, _CI, _OU, _CR, _RX, _LR = ('1e41cb', '14287e'), ('3cd2e4', '1f8fa6'), ('f0bb33', 'a87a1c'), ('fbf0da', 'cfb9a0'), ('76258d', '4a1262'), ('e8641c', 'a03c0a')
azul, ciano, ouro, creme, roxo, laran, cabo = (dupla(*c) for c in (_AZ, _CI, _OU, _CR, _RX, _LR, ('a010c8', '6c1b99'))); AZ, AZE, CI, CIE, OU, OUE, CR, CRE, RX, RXE, LR, LRE, TINTA, BOCA, GOELA, LING, CB = map(c1, (*_AZ, *_CI, *_OU, *_CR, *_RX, *_LR, '160c24', '7c1c4c', '3a0c2c', 'ec7c9c', 'a010c8'))
R = Regua(.0054, 1012, 500); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Fulguar', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
bipede(m, p(0, 1012, 326), p(0, 1012, 290), p(0, 1016, 196), p(46, 1016, 222), p(66, 1018, 264), p(96, 1010, 316), p(28, 1012, 346), p(46, 1014, 408), p(56, 1022, 470))
m.osso('asa', 'tronco', p(40, 1046, 214), True); m.osso('cauda1', 'quadril', p(0, 1044, 352)); m.osso('cauda2', 'cauda1', p(50, 1094, 410)); m.osso('cauda3', 'cauda2', p(116, 1120, 458)); m.osso('raio', 'cauda3', p(99, 1078, 489))
def mj(o, L, pinta, ach=.8, par=True, n=6, dens=1.3, v=2): pmecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in L], pinta, ach, par, n, dens, v)
def bola(o, c, r, par=True, cor=laran): elip(m, o, p(*c), (r * K,) * 3, cor, par, 6)
def cano_(o, L, cor, n=9, par=True, dens=1., f=(0, 0, 1), tampa=True):
    P = np.array([p(*q[:3]) for q in L]); T = uni(np.gradient(P, axis=0)); m.tubo(o, [(*q, w[3] * K, w[4] * K) for q, w in zip(P, L)], cor, n, f, par, dens, livre=not par, tang=[tuple(t) for t in T], corte=[uni(np.cross(t, V(*f) - t * (V(*f) @ t))) for t in T], tampa=tampa)
# ---- corpo roxo de peito creme
TR = [(384, 1016, 1008, 0), (368, 1032, 994, 16), (346, 1044, 985, 34), (322, 1048, 978, 36), (300, 1045, 972, 32), (280, 1045, 970, 33), (258, 1050, 966, 40), (238, 1053, 965, 47), (220, 1051, 969, 46), (206, 1045, 980, 34), (196, 1040, 988, 23), (186, 1035, 994, 17)]; fr, tr = rente_(TR, -1), rente_([(q[0], q[2], q[1], q[3]) for q in TR], 1); sk, st = (lambda a, Y, h=2.: p(a, fr(a, Y, h), Y)), (lambda a, Y, h=2.: p(a, tr(a, Y, h), Y))
VA = lambda Y: I(Y, [186, 206, 222, 240, 262, 285, 300], [15, 27, 34, 33, 25, 10, 1])      # meia largura do creme, entre as varetas
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1014; t.cor(RX); t.cor(RXE, t.n[..., 1] < -.4); q = f & (a < VA(Y) + 7 * (Y > 224) * (Y < 276)) & (Y < 300); t.cor(CR, q); t.cor(CRE, q & (Y > 262 - .5 * a) & (a > VA(Y))); t.cor(CRE, q & risco(a, Y, [(0, 214, .7), (22, 203, .5)]))
    t.cor(CB, f & (risco(a, Y, [(33, 221, 1.8), (20, 222, 1.8), (12, 232, 2.), (16, 238, 2.), (0, 254, 2.4)]) | (a < 1.9) & (Y > 252) & (Y < 302))); return t.img
tronco_(m, R, [TR[i] for i in (0, 2, 3, 4, 5, 6, 7, 8, 9, 11)], (330, 296), corpo_, 2.2)
def pesc(t): f = (t.n[..., 2] > .15); t.cor(RX); t.cor(CR, f); t.cor(CRE, f & ((R.Y(t.y) - .3 * abs(t.x) / K) % 11 < 1.3)); return t.img
cano_('cabeca', SV([(0, 1018, 206, 19, 20), (0, 1015, 192, 15.4, 17), (0, 1011, 178, 13.6, 15), (0, 1008, 166, 12, 13)], 1), pesc, 12, False, 1.4)
# varetas do peito: do no do ombro ao no do cinto
PV = SV([(34, 222), (33.4, 240), (25, 262), (12, 284), (2, 298)], 2); M.fio('tronco', [(a, fr(a, Y, 2.4), Y) for a, Y in PV], 3., ouro, True, 6); NP = (34, fr(34, 221, 3), 220)
bola('tronco', NP, 7); M.fio('tronco', SV([NP, (37, 990, 208), (41, 1014, 199), (42, 1036, 202), (41, 1048, 213)], 1), 3., ouro, True, 6)
M.no('quadril', (0, fr(0, 301, 4), 301), (1, 0, 0), 8.6, laran, False, 3); lamina(m, 'quadril', [(*p(0, fr(0, 300, 9) , Y), w * K) for Y, w in ((306, 3.4), (314, 3), (326, .4))], 2.4 * K, cabo, (0, 0, 1), 1 * K, False, 1.3)
# ---- escamas: base, friso dourado na beira de baixo; `alto` = cor da ponta de cima
def esca(c, e, f=.84, luz=None):
    def pin(t):
        t.cor(c); t.cor(e, t.r < .22)
        if luz is not None: t.cor(luz, t.r > .52)
        q = (t.r > f) | (t.c < .035) | (t.c > .965); t.cor(OU, q); t.cor(OUE, q & (t.n[..., 1] < -.35)); return t.img
    return pin
PL = lambda o, T, M_, B, c, e, olha=(1, .3, .3), nc=7, luz=None, f=.84: placa3(m, p, K, o, T, M_, B, 3., esca(c, e, f, luz), olha, nc, (0, .3, .62, .84, 1), 1.6)
# ombreiras: duas escamas em ponta para fora
PL('braco', [(44, 990, 230), (54, 1002, 224), (58, 1016, 222), (54, 1032, 225), (44, 1042, 232)], [(56, 986, 238), (70, 1000, 232), (76, 1016, 231), (70, 1034, 233), (56, 1046, 240)], [(60, 986, 256), (74, 1000, 252), (93, 1018, 263), (74, 1036, 254), (60, 1048, 258)], AZ, AZE)
PL('braco', [(28, 988, 212), (34, 1000, 203), (36, 1016, 200), (34, 1032, 203), (28, 1044, 212)], [(48, 984, 218), (58, 1000, 209), (62, 1016, 207), (58, 1034, 210), (48, 1048, 220)], [(54, 984, 234), (68, 1000, 229), (84, 1018, 236), (68, 1036, 231), (54, 1048, 236)], AZ, AZE, luz=CI)
# ---- bracos
def pern(t): t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.35) | (t.u > .54) & (t.u < .80)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((42, 1016, 218, 14, 17), (52, 1017, 236, 14, 16.5), (63, 1018, 258, 12, 13.5), (72, 1016, 276, 12, 13), (88, 1012, 302, 10, 11), (97, 1009, 318, 10, 11))], (264, 312), pern, 1.4, 9)
def guar(t):
    a = volta_(t); t.cor(AZ); t.cor(CI, t.v < .40 + .12 * a); f = abs(t.v - .43 - .12 * a) < .035; t.cor(AZE, (t.v > .43 + .12 * a) & (t.n[..., 1] < -.45)); t.cor(OU, f | (t.v > .90) | (t.v < .06)); return t.img
def volta_(t): return abs((t.u * 4) % 2 - 1)
cano_('antebraco', [(68, 1017, 268, 14, 15), (70, 1017, 269, 19, 20), (78, 1015, 284, 20.6, 21), (87, 1013, 299, 19.6, 20), (94, 1011, 311, 17, 17.6), (94.6, 1011, 312, 12, 13)], guar, 11, True, 1.7, tampa=False)
lamina(m, 'antebraco', [(*p(a, X, Y), max(w, .4) * K) for a, X, Y, w in ((88, 1016, 294, 9), (90, 1022, 280, 11), (93, 1028, 264, 7), (96, 1032, 252, 0))], 3 * K, esca(CI, CIE, 2.), (1, .3, -.3), 2 * K, True, 1.5)
bola('antebraco', (106, 1000, 309), 6.4); bola('antebraco', (84, 996, 309), 5)
# maos: palma roxa, tres garras em gancho e polegar
elip(m, 'mao', p(103, 1006, 329), (16 * K, 14 * K, 16 * K), roxo, True, 10)
for L in ([(90, 1000, 326, 6.8), (83, 993, 333, 7.2), (80, 988, 344, 5), (84, 988, 356, 0)], [(100, 994, 332, 7.6), (98, 985, 341, 7.8), (97, 983, 355, 5.4), (102, 989, 369, 0)], [(113, 1000, 332, 7.6), (117, 993, 342, 7.8), (117, 990, 356, 5.4), (110, 994, 371, 0)], [(114, 1014, 330, 7.2), (123, 1013, 341, 7.4), (125, 1009, 355, 5), (119, 1005, 369, 0)]): mj('mao', L, creme, 1., True, 7, 1.3)
# ---- pernas roxas de caneleira
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((27, 1012, 338, 21, 27), (36, 1011, 366, 23.5, 27), (45, 1012, 394, 22, 24), (49, 1015, 418, 19.4, 21), (52, 1018, 444, 19, 20.6), (55, 1021, 468, 21, 23), (57, 1018, 484, 25, 27), (57, 1016, 498, 27, 29))], (404, 462), pern, 1.4, 12)
def cane(t): z = .74 - .22 * (1 - abs(t.c - .5) * 2) * 0; t.cor(CI); t.cor(CIE, (t.c < .22) | (t.c > .80)); q = t.r > .84; t.cor(OU, q); t.cor(OU, (t.c < .03) | (t.c > .97)); return t.img
G = []
for r in (0, .3, .62, .86, 1):
    l = []
    for c in np.linspace(-1, 1, 9):
        g = np.radians(105 * c); Y0, Y1 = 404 + 32 * abs(c) ** 1.1, 462 + 15 * abs(c); Y = Y0 + (Y1 - Y0) * r; h = 1.5 + 4 * r; u, v, cx, ax = I(Y, [394, 418, 444, 468, 484], [22, 19.4, 19, 21, 25]), I(Y, [394, 418, 444, 468, 484], [24, 21, 20.6, 23, 27]), I(Y, [394, 418, 444, 468, 484], [1012, 1015, 1018, 1021, 1018]), I(Y, [394, 418, 444, 468], [45, 49, 52, 55]); l.append(p(ax + (u + h) * np.sin(g), cx - (v + h) * np.cos(g), Y))
    G.append(l)
chapa(m, 'canela', G, 3 * K, cane, (0, 0, 1), True, 1.6)
for d, X in ((-24, 986), (-8.4, 981), (8.4, 981), (24, 987)): elip(m, 'pe', p(57 + d, X, 489), (9.6 * K, 11 * K, 14 * K), creme, True, 9)
# ---- saiote: tres andares de escamas em volta do quadril, bico do meio e abas da frente
PL('quadril', [(24, 1000, 372), (40, 1000, 356), (46, 1014, 352), (40, 1034, 354), (22, 1050, 362)], [(44, 984, 384), (60, 998, 372), (66, 1014, 370), (58, 1040, 374), (36, 1058, 384)], [(56, 984, 396), (70, 998, 394), (86, 1016, 416), (68, 1044, 396), (44, 1062, 398)], AZ, AZE, nc=9)
PL('quadril', [(16, 978, 326), (36, 988, 318), (43, 1012, 314), (36, 1036, 318), (16, 1052, 328)], [(38, 972, 346), (54, 988, 340), (60, 1014, 338), (52, 1044, 342), (28, 1062, 350)], [(50, 974, 366), (64, 990, 362), (75, 1016, 378), (62, 1046, 364), (36, 1068, 370)], AZ, AZE, nc=9)
PL('quadril', [(14, 972, 292), (30, 985, 288), (36, 1010, 285), (30, 1036, 288), (12, 1048, 294)], [(30, 970, 306), (44, 986, 304), (50, 1012, 302), (43, 1042, 305), (22, 1056, 312)], [(38, 972, 322), (52, 988, 320), (64, 1014, 330), (50, 1046, 322), (28, 1062, 326)], AZ, AZE, nc=9)
def aba(t): t.cor(CI); t.cor(AZ, t.c > .60); t.cor(OU, (t.r > .82) | (t.c < .05) & (t.r > .1)); return t.img
A0, A1 = SV([(34, 980, 288), (44, 970, 316), (50, 966, 344), (53, 970, 376)], 2), SV([(5, 962, 304), (24, 958, 317), (40, 958, 340), (52, 968, 375)], 2)
chapa(m, 'quadril', [[p(*(np.array(a) * (1 - r) + np.array(b) * r + np.array((0, -5, 0)) * np.sin(np.pi * r))) for a, b in zip(A0, A1)] for r in (0, .35, .7, .86, 1)], 3 * K, aba, (.3, .1, 1), True, 1.6)
def bico(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(CI); t.cor(AZ, Y < 371 - 1.36 * a); t.cor(CIE, (Y > 371 - 1.36 * a) & (Y < 376 - 1.36 * a)); return t.img
chapa(m, 'quadril', [[p(c * w, X + 6 * abs(c), Y) for c in (-1, -.5, 0, .5, 1)] for Y, w, X in ((302, 12, 972), (322, 30, 969), (340, 26, 966), (372, 13, 965), (400, .4, 967))], 3 * K, bico, (0, 0, 1), False, 1.6)
chapa(m, 'quadril', [[p(c * w, 1000, Y) for c in (-1, 0, 1)] for Y, w in ((372, 22), (404, 20), (430, .4))], 3 * K, dupla('4a1262', '361045'), (0, 0, 1), False, 1.1)
# ---- costas: cascata de escamas da nuca ate o cinto
def casc(c, e):
    def f(t): t.cor(c); t.cor(e, abs(t.c - .5) < .03); t.cor(OU, (t.r > .55) & ((abs(t.c - .5) > .40) | (t.r > .90))); return t.img
    return f
for Y0, Y1, w, c, e in ((262, 296, 19, AZ, AZE), (232, 272, 23, CI, CIE), (204, 246, 25, AZ, AZE)): chapa(m, 'tronco', [[st(w * k * c_, Y0 + (Y1 - Y0) * r - 7 * abs(c_) * r, 1.5 + 5 * r) for c_ in (-1, -.5, 0, .5, 1)] for r, k in ((0, .7), (.35, 1), (.7, .8), (1, .03))], 3 * K, casc(c, e), (0, 0, -1), False, 1.5)
# ---- leques: haste de ponta de raio, varetas, nos e tres panos
J, H, A_, B_, C_, D_, E_, F_, G_ = (np.array(q, float) for q in ((41, 1048, 214), (74, 1070, 202), (70, 1076, 140), (111, 1094, 159), (148, 1118, 200), (165, 1140, 268), (119, 1100, 232), (104, 1088, 297), (77, 1066, 259)))
def pano(t): c = t.q >= 2; t.cor(AZ); t.cor(AZE, ~c & (t.r < .26)); t.cor(CI, c); t.cor(CIE, c & (t.r < .26)); return t.img
OL = (.55, .1, .83); L_ = lambda a, b, n, k=(0, 0, 0): [a + (b - a) * f + np.array(k) * np.sin(np.pi * f) for f in np.linspace(0, 1, n)]
M.leque('asa', [H, H + (C_ - H) * .04, H + (D_ - H) * .06], [A_, B_, C_, D_], pano, 2.4, por=4, linhas=4, olha=OL, dens=1.2, barriga=[-.10, -.10, -.10])
T_ = L_(H, E_, 4) + L_(E_, D_, 4)[1:]; U_ = L_(J, G_, 4) + L_(G_, F_, 4)[1:]
def pan2(t): t.cor(AZ); t.cor(AZE, t.r < .16); return t.img
chapa(m, 'asa', [[p(*(a * (1 - r) + b * r + (np.array((-16, -4, -12)) * np.sin(np.pi * r) * max(0, i - 3) / 3))) for i, (a, b) in enumerate(zip(T_, U_))] for r in (0, .33, .67, 1)], 2.4 * K, pan2, OL, True, 1.2)
HS = SV([J, (52, 1056, 194), (63, 1067, 176), (69, 1074, 158), (71, 1077, 138), (72, 1078, 128)], 2); HB = SV([J, (62, 1062, 208), H, (80, 1078, 178), (77, 1080, 156), (72, 1078, 130)], 2)
chapa(m, 'asa', [[p(*(a * (1 - r) + b * r)) for a, b in zip(HS, HB)] for r in (0, .5, 1)], 2.4 * K, azul, OL, True, 1.2)
w_ = np.linspace(3.6, 3, len(HS)); M.fio('asa', HS, w_, ouro, True, 6)
for L, r in ((L_(J, H, 3), 2.8), (L_(H, HB[-3], 4, (2, 2, 0)), 2.6), (L_(A_, B_, 5, (4, 2, -6)), 3), (L_(B_, C_, 5, (6, 3, -6)), 3), (L_(C_, D_, 5, (8, 3, 2)), 3), (L_(H, B_, 3), 2.8), (L_(H, C_, 4, (0, 0, -3)), 2.8), (T_[::2], 3), (U_[::2], 2.6), (L_(E_, G_, 3), 2.4)): M.fio('asa', L, r, ouro, True, 6)
for c, r in ((J, 6), (H, 7.4), (B_, 7), (C_, 7), (D_, 7.4), (E_, 6.6), (G_, 5)): bola('asa', c, r)
for L in ([(72, 1078, 136, 4.6), (71, 1078, 124, 6), (62, 1076, 118, 4), (55, 1074, 107, 0)], [(72, 1078, 126, 5), (78, 1079, 120, 4), (74, 1078, 114, 3.6), (80, 1078, 101, 0)], [(72, 1078, 128, 5), (80, 1079, 128, 3.6), (88, 1080, 122, 3), (94, 1081, 129, 0)]): mj('asa', L, ouro, .7, True, 6, 1.2, 1)
# ---- rabo couracado que curva para o lado
RB = SV([(0, 1036, 350, 37, 34), (16, 1062, 378, 35, 32), (44, 1090, 406, 31, 29), (80, 1110, 430, 27, 25), (110, 1120, 452, 22, 21), (123, 1112, 470, 16.5, 16), (116, 1095, 483, 11, 11), (99, 1078, 489, 7, 7)], 3); ln = np.r_[0, np.cumsum(np.linalg.norm(np.diff(RB[:, :3], axis=0), axis=1))]; ln /= ln[-1]; em = lambda f: np.array([I(f, ln, RB[:, k]) for k in range(5)]); tg = lambda f: uni(np.array(p(*em(min(1, f + .02))[:3])) - np.array(p(*em(max(0, f - .02))[:3])))
FS = [.04, .20, .35, .49, .62, .74, .86, .98]; os_ = ('quadril', 'cauda1', 'cauda1', 'cauda2', 'cauda2', 'cauda3', 'cauda3')
def lado(f): t = tg(np.clip(f, .02, .98)); return uni(np.cross(V(0, 1, 0) + V(.6, 0, -.3) * max(0, f - .5), t))
def fora(f): t = tg(np.clip(f, .02, .98)); n = np.cross(t, lado(f)); return n if n[1] > 0 else -n
for i, (f0, f1) in enumerate(zip(FS, FS[1:])):
    c_, e = (CI, CIE) if i % 2 else (AZ, AZE)
    def gomo(t, c_=c_, e=e): t.cor(c_); t.cor(e, (t.v < .30) | (t.n[..., 1] < -.55)); q = (t.v > .74) & (t.v < .97); t.cor(OU, q); t.cor(OUE, q & (t.n[..., 1] < -.4)); return t.img
    A3, T3, C3 = [], [], []
    for f, k in ((max(0, f0 - .03), .90), ((f0 + f1) / 2, 1.0), (f1 - .03, 1.05), (f1 + .012, 1.10), (f1 + .012, .80)): q = em(f); A3.append((*p(*q[:3]), q[3] * k * K, q[4] * k * K)); T3.append(tuple(tg(np.clip(f, .02, .98)))); C3.append(tuple(lado(f)))
    m.tubo(os_[i], A3, gomo, 12, (0, 1, .02), tang=T3, corte=C3, livre=True, dens=1.3, tampa=False)
def dorso(f, h=2.): q = em(f); w = np.array(p(*q[:3])) + fora(f) * (q[4] * 1.09 + h) * K; return (w[0] / K, R.X(w[2]), R.Y(w[1]))
for o, a, b in (('quadril', 0, 1), ('cauda1', 1, 3), ('cauda2', 3, 5), ('cauda3', 5, 7)): M.fio(o, [dorso(f) for f in np.linspace(FS[a], FS[b], 2 * (b - a) + 2)], 2.6, ouro, False, 6)
for i, f in enumerate(FS[1:-1]): bola('cauda1' if i < 2 else 'cauda2' if i < 4 else 'cauda3', dorso(f + .005), 6 - .3 * i, False)
M.no('cauda3', (98, 1077, 489.4), tg(.98), 7.6, ouro, False, 1)
Zz = [(0, -3, 3), (10, -7, 5), (22, -9, 6), (24, -2, 10), (34, -5, 9), (36, 1, 12), (56, 6, 7)]
for s, cor in ((-1, cabo), (1, creme)):
    b = np.array((104. + s * 2, 1046 + s * 9, 482 - s * 5)); M.fio('raio', SV([(98, 1077, 489), (102 + s * 4, 1062 + s * 6, 487), b], 2), 2.6, laran, False, 6); M.no('raio', b, (-.7, 0, .7), 4.4, laran, False, 2); d_, l_ = np.array((.93, .30, -.10 - s * .16)), np.array((-.10 - s * .16, .05, -.98)) * 1.1
    chapa(m, 'raio', [[p(*(b + d_ * (d + 3) + l_ * u + np.array((0, 0, .03 * d)))) for u in ((l0 + l1) / 2 + (l1 - l0) / 2 * w for w in (-1, 0, 1))] for d, l0, l1 in Zz], 2.6 * K, cor, (0, 1, 0), False, 1.6)
# ---- cabeca: mascara azul, focinho comprido creme com mandibula
LB = y_(175.4); Kr = rv.Cranio([rv.massa((0, y_(158.6), z_(1001)), (17.4 * K, 15 * K, 18.6 * K, 20 * K, 17 * K)), rv.massa((0, y_(172), z_(985)), (8.4 * K, 6.6 * K, 8.2 * K, 25.6 * K, 24 * K), 2.2)], y_(172), LB, z_(991), ceu=2.2 * K, solda=6); OV, KO = [], 52 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.75)); azu = (Y < I(X, [966, 976, 990, 1004, 1022], [165, 163.6, 164, 163, 161])) & (X > 973 - .3 * a); t.cor(AZ, azu)
    t.cor(CI, risco(a, Y, [(2, 158, .5), (5, 152, 2.2), (9, 146, 1.4)]) & azu & (X < 1004)); t.cor(OU, risco(a, Y, [(0, 162, .5), (0, 154, 2.), (0, 142, 3.)]) & azu & (X < 1004)); t.cor(TINTA, np.hypot((X - 964.5) / 1.7, (Y - 170.4) / 1.1) < 1); olho_solto(t, OV, KO, 'a72ee6', '160c24', 'f2e8fc'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 978)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1016.5, 1013, 1007, 1001, 995, 989, 983, 977, 970, 965)], 3.6); m.pecas[-1]['P'][0] = p(0, 1018.4, 160); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 993, 174))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); d = (t.u < .297) & (t.z < Kr.zl - 1.2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 4 * K) & (R.X(t.z) < 986)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (992, 986, 980, 974, 968, 963)], 2.2, fundo=2.2 * K); dente = dupla('fffdf4', 'dccdb0')
for o, a, X, Y0, Y1, r in (('cabeca', 5.4, 971, 174.4, 178, 1.1), ('queixo', 3, 965, 176.8, 172.6, 1.2), ('queixo', 5.4, 976, 176.8, 173.4, 1.)): m.tubo(o, [(*p(a, X, Y0), r * K, r * K), (*p(a, X + .3, Y1), 0, 0)], dente, 5, par=True, tampa=False)
# crista dourada, tufos azuis e bochechas creme em ponta
for q, c in (([(0, 981, 153, 4), (0, 990, 143, 4.6), (0, 1002, 133, 0)], ouro), ([(0, 990, 148, 5), (0, 1003, 139, 5.4), (0, 1024, 129, 0)], ouro), ([(0, 1003, 150, 7), (0, 1018, 146, 7), (0, 1036, 146, 0)], azul)): mj('cabeca', q, c, .7, False)
for q, c in (([(8, 984, 152, 3.6), (12, 994, 143, 4), (17, 1008, 132, 0)], ouro), ([(12, 996, 150, 5.4), (18, 1010, 143, 5.4), (25, 1032, 138, 0)], azul), ([(15, 1002, 157, 5.6), (24, 1018, 153, 5), (36, 1044, 151, 0)], azul), ([(14, 1006, 166, 6), (21, 1022, 166, 5.6), (31, 1044, 170, 0)], azul), ([(11, 1008, 174, 5), (16, 1022, 180, 5), (22, 1038, 192, 0)], azul), ([(14, 994, 162, 4.4), (22, 1004, 160, 5), (34, 1022, 158, 0)], creme), ([(14, 995, 169, 5), (22, 1006, 170, 5), (32, 1024, 175, 0)], creme), ([(12, 994, 176, 4.4), (17, 1002, 181, 4.4), (22, 1014, 191, 0)], creme)): mj('cabeca', q, c, .5)
for Y0, Y1, X0, X1, w in ((172, 200, 1022, 1038, 15), (156, 182, 1017, 1036, 14)): chapa(m, 'cabeca', [[p(w * k * c, X0 + (X1 - X0) * r - 6 * abs(c), Y0 + (Y1 - Y0) * r) for c in (-1, -.5, 0, .5, 1)] for r, k in ((0, .8), (.4, 1), (.75, .75), (1, .03))], 3 * K, azul, (0, 0, -1), False, 1.4)
# ---- movimento: garra que rasga com os leques abertos
def abre(f): k = float(I(f, [0, .24, .36, .46, .66, 1], [0, -16, -20, 16, 14, 0])); return {**par('asa', 0, -.7 * k, k), 'cauda1': (0, -.5 * k, 0)}
def cede(f): k = float(np.clip((f - .2) / .3, 0, 1)); return par('asa', 0, 16 * k, -16 * k)
anima_bipede(m, repouso(m), 'garra', 'joelho', passo=20, pesado=.35, extra=dict(ataque=abre, queda=cede), mexe={'asa': (0, 2.4, 2), 'cauda1': (0, 2.4, 0), 'cauda2': (0, 3, 0), 'cauda3': (0, 4, 0), 'raio': (0, 6, 0)}, tempos=dict(espera=3., andar=1.15, ataque=1.35))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 10.6 * K, y_(159.6), 1.8 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.72, .3, 1))
MED = rv.medidas('fulguar', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(6 * K, 4), fim=round(z_(980), 4), k=.09, teto=round(LB + 2.2 * K, 4), pintada=0), iris=[[214, 130, 255], [167, 46, 230], [88, 16, 134]], longe=5.6); MED['olho'] = plano(OV, 20)
CARAS = rv.caras(dict(abre=1.3, bravo=1.2, pupila=.75, boca=0, sorriso=0), feliz=dict(boca=.5, arco=.8), animado=dict(boca=.8, bravo=.4), bravo=dict(bravo=1.4, boca=1.), assustado=dict(boca=.5, bravo=0), dormindo=dict(arco=.3), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
