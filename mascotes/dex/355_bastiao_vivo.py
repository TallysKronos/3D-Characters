"""355 Bastiao, adulto quadrupede Eletrico (linha Pangolim trovejante): pangolim pesado de couraca em cupula, escamas azuis e ciano de friso dourado, varetas douradas com nos laranja pela espinha, quatro leques de vareta no lombo, mascara azul de raios dourados sobre focinho comprido creme, peitoral em V, cabos roxos do pescoco ao punho, garras creme enormes e rabo couracado com dois raios pendurados. O rugido mostra a boca aberta com dentes: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=826.5)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from cenas import *
from corpos import *
from vivo import *
from canino_vivo import corpo, perna, olho_solto, plano
from potro import mecha as pmecha, Regua
from maka import Molde, risco
from voo import molde, poli
import rosto_vivo as rv
SV = lambda L, n=2: suave(np.array(L, float), n)
_AZ, _CI, _OU, _CR, _RX, _LR = ('1240c0', '0f2c80'), ('2ccfdc', '17848f'), ('f0bf3c', 'a87a1c'), ('faf4eb', 'd2c09c'), ('6c1b99', '400c5c'), ('e8621a', 'a03c0a')
azul, ciano, ouro, creme, roxo, laran, cabo = (dupla(*c) for c in (_AZ, _CI, _OU, _CR, _RX, _LR, ('a72ee6', '6c1b99'))); AZ, AZE, CI, CIE, OU, OUE, CR, CRE, RX, RXE, LR, LRE, TINTA, BOCA, GOELA, LING, CB = map(c1, (*_AZ, *_CI, *_OU, *_CR, *_RX, *_LR, '160c24', '7c1c4c', '3a0c2c', 'ec7c9c', 'a72ee6'))
R = Regua(.0078, 1130, 388); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Bastiao', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
quadrupede(m, p(0, 1195, 262), p(0, 1110, 258), p(0, 1022, 254), p(60, 1078, 286), p(62, 1082, 324), p(61, 1070, 358), p(54, 1192, 292), p(58, 1184, 326), p(57, 1196, 362))
m.osso('asa', 'tronco', p(38, 1066, 182), True); m.osso('leque', 'tronco', p(38, 1160, 190), True); m.osso('cauda1', 'quadril', p(0, 1236, 262)); m.osso('cauda2', 'cauda1', p(0, 1282, 306)); m.osso('cauda3', 'cauda2', p(0, 1266, 354)); m.osso('raio', 'cauda3', p(0, 1228, 380))
def mj(o, L, pinta, ach=.8, par=True, n=6, dens=1.3, v=2): pmecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in L], pinta, ach, par, n, dens, v)
def bola(o, c, r, par=True): elip(m, o, p(*c), (r * K,) * 3, laran, par, 6)
# ---- corpo roxo de barriga creme
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, t.n[..., 1] < -.45); b = (Y > 300 + .30 * a) & (X > 1030) & (X < 1190) | (X < 1046) & (a < 26) & (Y > 266); t.cor(CR, b); t.cor(CRE, b & ((t.n[..., 1] < -.8) | (abs((X - 1030) % 34 - 17) < 1.2) & (X > 1040))); return t.img
corpo(m, R, [(1244, 256, 1244, 262, 0), (1236, 232, 1240, 296, 34 * K), (1206, 210, 1210, 318, 50 * K), (1150, 185, 1152, 331, 60 * K), (1090, 186, 1088, 332, 58 * K), (1054, 202, 1042, 318, 46 * K), (1030, 222, 1012, 286, 28 * K), (1012, 236, 1002, 264, 16 * K), (1004, 250, 1003, 252, 0)], (1.4, 2.8), (4.8, 6.6), pele, 1.3)
def membro(os_, L, J, pin): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, pin, 1.2)
def pern(t): t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.35) | (t.u > .56) & (t.u < .80)); return t.img
membro(('braco', 'antebraco', 'mao'), [(46, 1078, 270, 13, 24), (54, 1078, 294, 16, 25), (61, 1080, 318, 17, 21), (62, 1076, 340, 16, 18), (61, 1070, 360, 17, 18), (61, 1066, 374, 19, 20)], (322, 356), pern)
membro(('coxa', 'canela', 'pe'), [(46, 1194, 266, 15, 30), (53, 1192, 292, 20, 31), (58, 1186, 318, 18, 23), (58, 1190, 340, 16, 18), (57, 1196, 360, 16.4, 18), (57, 1194, 374, 19, 21)], (324, 360), pern)
# patas: a da frente com tres garras enormes, a de tras com dedos creme
elip(m, 'mao', p(61, 1062, 374), (27 * K, 14 * K, 24 * K), roxo, True, 12); elip(m, 'pe', p(57, 1190, 376), (23 * K, 12 * K, 24 * K), roxo, True, 11)
for d in (-1, 0, 1):
    a, X = 61 + d * 18.6, 1046 + 4 * abs(d); elip(m, 'mao', p(a, X, 372), (10.6 * K, 11.6 * K, 12 * K), roxo, True, 9); mj('mao', [(a, X - 2, 370, 9.6), (a + d * 1.6, X - 13, 370, 9.4), (a + d * 2.6, X - 25, 376, 6), (a + d * 3, X - 33, 387.6, 0)], creme, 1., True, 8, 1.4); elip(m, 'pe', p(57 + d * 14.6, 1168 + 3 * abs(d), 378), (8.4 * K, 9.4 * K, 10 * K), creme, True, 9)
# ---- couraca: escamas em tres fileiras, cada uma com o canto de baixo em ponta para tras
CX, CT, CW, CH = [1030, 1050, 1068, 1100, 1140, 1172, 1210, 1244], [226, 200, 183, 171, 166, 181, 212, 240], [38, 52, 64, 73, 76, 72, 58, 40], [52, 66, 78, 88, 92, 82, 62, 44]
def cas(X, g, h=0.):
    g = np.radians(g); t_, w, H = I(X, CX, CT), I(X, CX, CW), I(X, CX, CH); return ((w + h) * np.sin(g), X, t_ + H - (H + h) * np.cos(g))
def esca(c, e, f=.90):
    def pin(t): t.cor(c); t.cor(e, (t.r < .30) & (t.c > .02)); q = (t.r > f) | (t.c > .95); t.cor(OU, q); t.cor(OUE, q & (t.n[..., 1] < -.2)); return t.img
    return pin
def fila(o_, itens, g0, g1, c, e, h0, h1, bico, n=6):
    """itens = [(X da frente, comprimento)]; bico = quanto o canto de baixo avanca para tras."""
    for X0, L in itens:
        G = []
        for r in (0, .55, 1): G.append([p(*cas(X0 + L * r * (1 - .16 * (1 - abs(2 * u - 1))) + bico * r * u ** 2.2, g0 + (g1 - g0) * u + (11 * r * u ** 3), h0 + (h1 - h0) * r + 1.5 * np.sin(np.pi * u))) for u in np.linspace(0, 1, n)])
        chapa(m, o_ if X0 < 1155 else 'quadril', G, 3. * K, esca(c, e), (1, .3, 0) if g0 > 30 else (.2, 1, 0), True, 1.5)
fila('tronco', [(1030, 48), (1068, 56), (1112, 56), (1156, 54), (1194, 40)], 66, 108, AZ, AZE, 0, 15, 20)
fila('tronco', [(1036, 50), (1076, 56), (1118, 54), (1160, 50), (1198, 38)], 34, 77, CI, CIE, 3, 15, 22)
fila('tronco', [(1040, 40), (1070, 50), (1110, 50), (1150, 46), (1188, 46)], 0, 42, AZ, AZE, 5, 13, 16)
# escamas do ombro, em ponta para fora: sao elas que fazem o recorte de frente
def ponta_(c, e):
    def f(t): t.cor(c); t.cor(e, t.r < .28); t.cor(OU, (abs(t.c - .5) > .37) & (t.r > .10) | (t.r > .86)); return t.img
    return f
for L, c, e in (([(38, 1034, 212, 8), (64, 1044, 224, 15), (84, 1056, 240, 11), (99, 1070, 260, 0)], AZ, AZE), ([(44, 1034, 242, 8), (68, 1042, 252, 14), (86, 1054, 268, 10), (99, 1068, 289, 0)], CI, CIE), ([(28, 1026, 228, 6), (40, 1026, 238, 9), (50, 1030, 250, 6.4), (57, 1036, 265, 0)], AZ, AZE)): lamina(m, 'tronco', [(*p(a, X, Y), max(w, .4) * K) for a, X, Y, w in L], 3 * K, ponta_(c, e), (.45, .75, .6), 2.4 * K, True, 1.8)
# varetas: a espinha e a linha do ombro, com nos
SP = [(1052, 9), (1068, 10), (1100, 12), (1140, 12), (1172, 12), (1206, 12), (1236, 11)]; e_ = lambda X, g, h: cas(X, g, h)
M.fio('tronco', [e_(X, 0, h + 1) for X, h in SP[:5]], 2.8, ouro, False, 6); M.fio('quadril', [e_(X, 0, h + 1) for X, h in SP[4:]], 2.8, ouro, False, 6)
for X, h in SP[:-1]: bola('tronco' if X < 1180 else 'quadril', e_(X, 0, h + 1), 6.4, False)
LX = [1040, 1066, 1096, 1130, 1162]; M.fio('tronco', [e_(X, 41, 11) for X in LX], 2.6, ouro, True, 6); M.fio('quadril', [e_(X, 41, 11) for X in (1162, 1186, 1212, 1236)], 2.6, ouro, True, 6)
for X in LX + [1190, 1220]: bola('tronco' if X < 1180 else 'quadril', e_(X, 41, 11), 5.2)
# ---- quatro leques de vareta
def pano(t): c = t.q < 1; t.cor(CI); t.cor(CIE, ~c & (t.r < .30)); t.cor(AZ, c); t.cor(AZE, c & (t.r < .30)); return t.img
for o, H, A_, B_, C_, ol in (('asa', (38, 1066, 184), (62, 1051, 129), (103, 1008, 164), (113, 989, 211), (.6, .2, .7)), ('leque', (38, 1160, 192), (62, 1187, 137), (103, 1227, 172), (113, 1237, 218), (.6, .2, -.7))):
    H, A_, B_, C_ = (np.array(q, float) for q in (H, A_, B_, C_)); M.leque(o, [H, H + (B_ - H) * .04, H + (C_ - H) * .06], [A_, B_, C_], pano, 2.4, por=5, linhas=4, olha=ol, dens=1.3, barriga=[-.13, -.05]); arco = lambda a, b, k: [tuple((a + (b - a) * f) + ((a + b) / 2 - H) * k * np.sin(np.pi * f)) for f in (0, .25, .5, .75, 1)]
    M.fio(o, [H, (H + A_) / 2, A_], 3.2, ouro, True, 6); M.fio(o, SV([H, (H + B_) / 2 + (0, 0, -5), B_], 1), 2.8, ouro, True, 6); M.fio(o, arco(A_, B_, .13), 3, ouro, True, 6); M.fio(o, arco(B_, C_, .05), np.linspace(3, 2, 5), ouro, True, 6); bola(o, H, 6.6); bola(o, A_, 7); bola(o, B_, 6.4)
# ---- peitoral em V creme de friso roxo, cabos do pescoco ao punho
def pei(t): t.cor(CR); t.cor(CRE, abs(t.r - .52) < .03); t.cor(CB, (t.r > .84) | (t.c < .05) | (t.c > .95)); return t.img
CA = (-1, -.7, -.35, 0, .35, .7, 1); chapa(m, 'tronco', [[p(c * w, X + 15 * abs(c) ** 1.8, Y - 24 * abs(c) * (.4 + .6 * f)) for c in CA] for f, Y, X, w in ((0, 272, 1003, 23), (.35, 290, 1006, 31), (.7, 306, 1013, 34), (1, 320, 1022, 34))], 3.4 * K, pei, (0, 0, 1), False, 2.)
CBO = SV([(25, 1024, 238), (38, 1032, 252), (44, 1038, 276), (50, 1042, 296), (60, 1050, 314), (63, 1050, 334), (62, 1048, 352)], 4); i_ = 12; M.fio('tronco', CBO[:i_ + 1], 4.2, cabo, True, 7); M.fio('braco', CBO[i_ - 1:19], 4.2, cabo, True, 7); M.fio('antebraco', CBO[18:], 4.2, cabo, True, 7); elip(m, 'braco', tuple(p(*CBO[i_])), (5 * K,) * 3, cabo, True, 7); elip(m, 'antebraco', tuple(p(*CBO[18])), (4.6 * K,) * 3, cabo, True, 7)
c = np.array((61, 1067, 359.)); M.fio('mao', [tuple(c + (22.6 * np.sin(g), -23 * np.cos(g), 4 * -np.cos(g) * -1 - 2)) for g in np.linspace(0, 2 * np.pi, 15)], 3.4, ouro, True, 5, True); bola('mao', (61, 1044, 360), 8.4); bola('mao', (54, 1046, 361), 5.4); bola('mao', (68, 1046, 361), 5.4)
def guar(t): t.cor(CI); t.cor(CIE, t.r > .62); t.cor(OU, (t.beira < 2.4 * K)); return t.img
G = [[(70, 1054, 306), (82, 1070, 306), (86, 1092, 300), (88, 1114, 290)], [(74, 1053, 322), (87, 1070, 322), (90, 1090, 318), (90, 1108, 312)], [(74, 1053, 338), (86, 1069, 340), (86, 1086, 340), (82, 1100, 336)], [(72, 1052, 350), (80, 1066, 353), (80, 1080, 352), (76, 1090, 348)]]; chapa(m, 'antebraco', [[p(*q) for q in SV(l, 1)] for l in G], 3.4 * K, guar, (1, 0, 0), True, 1.5)
# ---- rabo couracado
RB = SV([(1228, 254, 41, 40), (1252, 270, 38, 37), (1272, 292, 33, 32), (1281, 316, 28, 27), (1276, 340, 23, 22), (1260, 360, 17, 16), (1242, 373, 11, 11), (1229, 380, 7, 7)], 3); ln = np.r_[0, np.cumsum(np.hypot(*np.diff(RB[:, :2], axis=0).T))]; ln /= ln[-1]; em = lambda f: np.array([I(f, ln, RB[:, k]) for k in range(4)]); tg = lambda f: uni(np.array(p(0, *em(min(1, f + .02))[:2])) - np.array(p(0, *em(max(0, f - .02))[:2])))
FS = [0, .16, .32, .47, .61, .74, .87, .985]; FO_ = []
for i, (f0, f1) in enumerate(zip(FS, FS[1:])):
    o = 'quadril' if i == 0 else 'cauda1' if i < 3 else 'cauda2' if i < 5 else 'cauda3'; c_, e = (CI, CIE) if i % 2 else (AZ, AZE)
    def gomo(t, c_=c_, e=e): t.cor(c_); t.cor(e, (t.v < .30) | (t.n[..., 1] < -.55)); t.cor(OU, (t.v > .74) & (t.v < .97)); t.cor(OUE, (t.v > .74) & (t.v < .97) & (t.n[..., 1] < -.4)); return t.img
    A3 = []; T3 = []
    for f, k in ((f0 - .03 * (i > 0), .90), ((f0 + f1) / 2, 1.0), (f1 - .03, 1.05), (f1 + .012, 1.10), (f1 + .012, .80)): q = em(max(0, f)); A3.append((*p(0, q[0], q[1]), q[2] * k * K, q[3] * k * K)); T3.append(tuple(tg(np.clip(f, .02, .98))))
    m.tubo(o, A3, gomo, 12, (0, 1, .02), tang=T3, corte=[(1, 0, 0)] * 5, livre=True, dens=1.3, tampa=False)
def dorso(f, h=2.):      # lado de fora da curva
    q = em(f); t = tg(np.clip(f, .02, .98)); n = np.cross(V(1, 0, 0), t); n = n if n @ (np.array(p(0, q[0], q[1])) - np.array(p(0, 1225, 330))) > 0 else -n; w = np.array(p(0, q[0], q[1])) + n * (q[3] * 1.09 + h) * K; return (0, R.X(w[2]), R.Y(w[1]))
for o, a, b in (('quadril', 0, 1), ('cauda1', 1, 3), ('cauda2', 3, 5), ('cauda3', 5, 7)): M.fio(o, [dorso(f) for f in np.linspace(FS[a], FS[b], 2 * (b - a) + 2)], 2.8, ouro, False, 6)
for i, f in enumerate(FS[1:-1]): bola('cauda1' if i < 2 else 'cauda2' if i < 4 else 'cauda3', dorso(f + .005), 6 - .3 * i, False)
M.no('cauda3', (0, 1228, 380.5), tg(.98), 8.4, ouro, False, 1)
RAIO = [(0, 0, 3), (.20, 0, 7), (.44, 0, 8.4), (.45, 5, 6.4), (.60, 4, 6.4), (1, 6, 0)]
for s, cor in ((-1, cabo), (1, creme)):
    a1 = s * 9; M.fio('raio', SV([(s * 2, 1224, 381), (s * 6, 1214, 381), (a1, 1204, 380)], 2), 2.6, laran, False, 6); M.no('raio', (a1, 1204, 380), (0, 0, 1), 4.6, laran, False, 2)
    Z = [(0, -3, 3), (10, -7, 5), (22, -9, 6), (24, -2, 10), (34, -5, 9), (36, 1, 12), (58, 6, 7)]      # raio em zigue-zague: (para a frente, beira de dentro, beira de fora)
    chapa(m, 'raio', [[p(a1 + s * (u + d * .10) , 1202 - d, 380 - .30 * u * s * s + .05 * d) for u in ((l0 + l1) / 2 + (l1 - l0) / 2 * w for w in (-1, 0, 1))] for d, l0, l1 in Z], 3 * K, cor, (.2, 1, 0), False, 1.6)
# ---- cabeca de focinho comprido com mandibula
LB = y_(275.4); Kr = rv.Cranio([rv.massa((0, y_(252), z_(1004)), (25 * K, 24 * K, 26 * K, 27 * K, 24 * K)), rv.massa((0, y_(271), z_(980)), (11 * K, 9 * K, 11.6 * K, 32 * K, 34 * K), 2.2)], y_(271), LB, z_(990), ceu=3 * K, solda=6); OV, KO = [], 72 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.75)); azu = (Y < I(X, [950, 966, 984, 1006, 1030], [262, 261, 262, 263, 262])) & (X > 966 - .4 * a); t.cor(AZ, azu); t.cor(CB, azu & (Y > I(X, [966, 984, 1006, 1030], [257.6, 258.6, 260, 259])))
    t.cor(OU, risco(a, Y, [(0, 262, .6), (3, 250, 2.4), (6, 238, 1.6), (12, 230, 1.2)]) & azu & (X < 1000)); t.cor(OU, risco(a, Y, [(5, 254, .5), (13, 246, 1.9), (22, 238, 1.2)]) & azu & (X < 1006)); olho_solto(t, OV, KO, 'a72ee6', '160c24', 'f2e8fc'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 972)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1026, 1021, 1013, 1004, 996, 988, 981, 974, 967, 960)], 3.4); m.pecas[-1]['P'][0] = p(0, 1028, 254); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 992, 273))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 5 * K) & (R.X(t.z) < 982)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (991, 984, 977, 970, 963, 957)], 2.2, fundo=3 * K)
dente = dupla('fffdf4', 'dccdb0')
for o, a, X, Y0, Y1, r in (('cabeca', 4.4, 953, 274, 280, 1.5), ('cabeca', 7.6, 964, 274, 278.6, 1.4), ('cabeca', 9, 974, 274, 278, 1.2), ('queixo', 4, 956, 277, 271.4, 1.4), ('queixo', 7, 968, 277, 272.6, 1.3)): m.tubo(o, [(*p(a, X, Y0), r * K, r * K), (*p(a, X + .3, Y1), 0, 0)], dente, 6, par=True, tampa=False)
elip(m, 'cabeca', p(0, 949, 268.4), (4.4 * K, 3.6 * K, 4 * K), dupla('7c2ab0', '4a1470'), False, 10)
# crista de raios, tufos azuis e bochecha creme
for q, c in (([(0, 984, 244, 6), (0, 998, 227, 7), (0, 1014, 207, 0)], ouro), ([(0, 1000, 232, 8), (0, 1016, 222, 7), (0, 1036, 214, 0)], azul)): mj('cabeca', q, c, .6, False)
for q, c in (([(8, 984, 244, 5), (12, 996, 228, 6), (16, 1010, 209, 0)], azul), ([(14, 988, 242, 5), (20, 998, 228, 5.4), (27, 1009, 210, 0)], ouro), ([(18, 996, 242, 7), (27, 1010, 232, 6.4), (36, 1026, 224, 0)], azul), ([(22, 1002, 250, 7), (32, 1016, 244, 6.4), (43, 1032, 238, 0)], azul), ([(22, 1000, 262, 8), (31, 1012, 261, 7), (42, 1032, 258, 0)], creme), ([(20, 996, 270, 7.6), (28, 1008, 273, 6.8), (36, 1028, 276, 0)], creme), ([(15, 992, 277, 6), (21, 1001, 283, 5.4), (25, 1013, 293, 0)], creme)): mj('cabeca', q, c, .55)
# ---- movimento: firma as garras, carrega de cabeca baixa e solta o rugido com os leques abertos
def descarga(Z, pn, P):
    arma = {**P((.06, 0, .06, 0), None, (.05, 0, .04, 0)), 'pos': (0, 0, -.12 * pn.L), 'baixa': .26, 'quadril': (5, 0, 0), 'tronco': (5, 0, 0), 'cabeca': (12, 0, 0), **par('asa', 0, 0, -22), **par('leque', 0, 0, -22), 'cauda1': (4, 0, 0)}; fundo = {**arma, 'baixa': .34, 'pos': (0, 0, -.17 * pn.L), 'cabeca': (18, 0, 0), **par('asa', 0, 0, -28), **par('leque', 0, 0, -28)}
    solta = {**P((.08, 0, .16, 0), None, (.05, 0, .04, 0)), 'pos': (0, 0, .14 * pn.L), 'baixa': .20, 'quadril': (-3, 0, 0), 'tronco': (-4, 0, 0), 'cabeca': (-24, 0, 0), **par('asa', 0, 0, 16), **par('leque', 0, 0, 16), 'cauda1': (-5, 0, 0), 'cauda2': (-6, 0, 0)}; treme = lambda s: {**solta, 'cabeca': (-22, 3 * s, 2 * s), **par('asa', 0, 0, 16 + 4 * s), **par('leque', 0, 0, 16 - 4 * s)}
    return cena((0, Z), (.22, arma), (.36, fundo), (.44, solta, 'bate'), (.52, treme(1)), (.60, treme(-1)), (.68, treme(1)), (.76, treme(-.6)), (1, Z))
anima_quadrupede(m, 15, nuca=.4, queda='barriga', deitado={**par('braco', -58, 0, 16), **par('antebraco', -8), **par('mao', 60), **par('coxa', 44, 0, 14), **par('canela', -80), **par('pe', 34), 'cabeca': (10, 8, 4), **par('asa', 0, 0, -20), **par('leque', 0, 0, -20), 'cauda1': (2, 0, 0)}, marcha='passo', mexe={'asa': (0, 0, 4), 'leque': (0, 0, 4), 'cauda1': (0, 2.4, 0), 'cauda2': (0, 3, 0), 'cauda3': (0, 4, 0), 'raio': (0, 6, 0)}, cenas=dict(ataque=descarga), tempos=dict(espera=3., andar=1.25, ataque=1.6))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 15 * K, y_(251.5), 2.4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.72, .3, 1))
MED = rv.medidas('bastiao', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(8 * K, 4), fim=round(z_(976), 4), k=.09, teto=round(LB + 3 * K, 4), pintada=0), iris=[[214, 130, 255], [167, 46, 230], [88, 16, 134]], longe=5.8); MED['olho'] = plano(OV, 24)
CARAS = rv.caras(dict(abre=1.25, bravo=1.35, pupila=.75, boca=0, sorriso=0), feliz=dict(boca=.5, arco=.8), animado=dict(boca=.8, bravo=.4), bravo=dict(bravo=1.4, boca=1.), assustado=dict(boca=.5, bravo=0), dormindo=dict(arco=.3), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
