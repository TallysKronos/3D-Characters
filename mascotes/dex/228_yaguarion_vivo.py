"""228 Yaguarion, adulto Sombra: guerreiro de elmo de onca sobre o rosto humano de queixo exposto, faixas de mumia em relevo cruzando o tronco, ombreira grande de placa num ombro e de pano no outro, manoplas com tres garras, cinto de corda com no e borlas, saiote de paineis, joelheiras em losango, pes de garra, cauda enrolada e duas fitas. O rosto humano abre a boca; o elmo leva os olhos vivos.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=763)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import boca_humana as bh
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import tronco_
from corpos import *
from cerbero import pata3
from lynx import saia_segue
from general_vivo import grade
from vivo import *
from voo import molde, poli
_LA, _MR, _CR, _OU, _VM, _VD = ('f5a327', 'c8751a'), ('5c3027', '3d1a14'), ('fbe1bd', 'dcb48c'), ('f3b04a', 'b8761c'), ('d6342c', '942214'), ('2c5038', '1b3424')
lar, mar, creme, ouro, verm, verd = (dupla(*c) for c in (_LA, _MR, _CR, _OU, _VM, _VD)); LA, LAE, MR, MRE, CR, CRE, OU, OUE, VM, VME, VD, VDE, TINTA, RS, PL, PLE, BOCA, LING, DENTE = map(c1, (*_LA, *_MR, *_CR, *_OU, *_VM, *_VD, '180c0a', 'f0a070', 'eeb488', 'c4805c', '54141e', 'd8707c', 'fff6ea'))
R = Regua(.0044, 1032, 485); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Yaguarion', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1030, 225), p(0, 1030, 195), p(0, 1038, 100), p(50, 1040, 128), p(83, 1046, 190), p(99, 1042, 240), p(28, 1026, 242), p(48, 1030, 342), p(62, 1036, 435))
m.osso('orelha', 'cabeca', p(20, 1026, 46), True); m.osso('saia', 'quadril', p(34, 1022, 216), True); m.osso('pano', 'quadril', p(0, 984, 218)); m.osso('cauda1', 'quadril', p(-24, 1056, 232)); m.osso('cauda2', 'cauda1', p(-81, 1074, 292)); m.osso('fita1', 'cauda1', p(-81, 1074, 292))
def fila(m, o, c, eixo, r, n=3, passo=.8, par=True, cor=None):      # no de corda: gomos lado a lado no eixo da vareta
    c, e = V(*c), uni(V(*eixo)); f = V(0, 0, 1) if abs(e[2]) < .8 else V(0, 1, 0)
    for i in range(n): b = c + e * r * passo * (i - (n - 1) / 2); m.tubo(o, [(*(b + e * r * s), r * w, r * w) for s, w in ((-.46, .66), (-.2, 1), (.2, 1), (.46, .66))], cor or verm, 9, tuple(f), par, livre=not par, tang=[tuple(e)] * 4, dens=.8)
def ros(t, u, v, on=True, oco=True): d = np.maximum(np.maximum(abs(u), abs(v)), (abs(u) + abs(v)) / 1.42); t.cor(MR, on & (d < 1) & ((d > .55) | (not oco)))
co = lambda L, r, c, par=True, o='tronco', fe=False: friso(m, o, [p(*q) for q in L], r * K, c, par, 7, fe)
# ---- tronco
TR = [(262, 1030, 1030, 0), (252, 1052, 1008, 18), (236, 1058, 996, 32), (216, 1054, 992, 35), (198, 1048, 990, 32), (180, 1054, 987, 37), (160, 1062, 982, 44), (142, 1066, 982, 48), (126, 1064, 988, 43), (114, 1060, 1000, 31), (106, 1054, 1008, 19), (92, 1052, 1012, 16)]
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MR); t.cor(MRE, (t.n[..., 1] < -.35)); w = np.interp(Y, [q[0] for q in TR[::-1]], [q[3] for q in TR[::-1]]); g = a / np.maximum(w, 1); v = (Y > 108) & (Y < 192); t.cor(VD, v & (g > .74)); t.cor(OU, v & (abs(g - .74) < .055)); t.cor(CR, Y < 108); t.cor(CRE, (Y < 108) & (abs((Y + .3 * a) % 8 - 4) < .7)); return t.img
tronco_(m, R, TR, (224, 194), corpo_, 1.5)
TI = np.array(TR[::-1], float)
def pele(g, Y, s=0.):      # ponto da pele do tronco: g em graus, 0 = frente, 90 = esquerda dele
    b, f, w = (np.interp(Y, TI[:, 0], TI[:, i]) for i in (1, 2, 3)); c, d = (b + f) / 2, (b - f) / 2; r = np.radians(g); return p((w + s) * np.sin(r), c - (d + s) * np.cos(r), Y)
def fx(t): t.cor(CR); t.cor(CRE, (t.r > .82) | (abs(t.r - .42 - .1 * np.sin(t.c * 5)) < .035)); t.cor(CRE, t.c > .995); return t.img
def faixa(o, g0, g1, Y0, Y1, h, s=2.2, n=11):      # faixa de pano em relevo, na diagonal
    G = np.linspace(g0, g1, n); Y = Y0 + (Y1 - Y0) * (.5 - .5 * np.cos(np.linspace(0, np.pi, n))); chapa(m, o, [[pele(g, y + d, s) for g, y in zip(G, Y)] for d in (-h, h)], 2 * K, fx, (0, 0, 1) if abs(g0 + g1) < 180 else (0, 0, -1), False, 1.7)
faixa('tronco', -78, 88, 112, 164, 8.5, 4.4); faixa('tronco', 82, -88, 134, 178, 7.5, 2.4); faixa('tronco', -90, 90, 168, 190, 6.5, 3.4); faixa('tronco', 92, 268, 122, 166, 8, 2.6); faixa('tronco', 268, 92, 134, 180, 7.5, 3.8)
for s, Y in ((-1, 126), (1, 133)): no_bola(m, 'tronco', pele(34 * s, Y, 8), 9 * K, *_VM, (0, 0, 1), False)
co([(36, 1002, 112), (30, 990, 122), (27, 983, 130)], 2.2, ouro)
# ---- ombreiras: placa de onca de um lado, pano do outro
def omb(t):
    t.cor(LA); t.cor(LAE, (t.r > .55) & (t.r < .80) & (abs(t.c - .5) > .3)); ros(t, (t.c - .40) / .15, (t.r - .56) / .20); ros(t, (t.c - .12) / .09, (t.r - .50) / .16, oco=False); ros(t, (t.c - .74) / .13, (t.r - .56) / .18); ros(t, (t.c - .5) / .08, (t.r - .16) / .10, oco=False); t.cor(OU, (t.r > .82) | (t.c < .045) | (t.c > .955) | (t.r < .04)); t.cor(OUE, abs(t.r - .83) < .018); t.cor(OUE, t.c > .995); return t.img
def barra(c, s, b, bs): return lambda t: (t.cor(c), t.cor(s, t.c > .75), t.cor(b, t.r > .62), t.cor(bs, abs(t.r - .62) < .05), t.img)[-1]
sx = lambda s, L: [[p(s * a, X, Y) for a, X, Y in l] for l in L]
chapa(m, 'braco_D', sx(-1, [[(64, 1004, 140), (94, 1016, 142), (108, 1042, 140), (94, 1068, 142), (64, 1080, 140)], [(68, 1006, 158), (90, 1016, 163), (103, 1042, 162), (90, 1068, 163), (68, 1078, 158)]]), 3 * K, barra(LA, LAE, OU, OUE), (-1, .2, .3), False, 1.8)
chapa(m, 'braco_D', sx(-1, [[(31, 1004, 118), (35, 1022, 104), (37, 1042, 99), (35, 1062, 104), (31, 1078, 118)], [(52, 999, 112), (57, 1020, 90), (59, 1042, 84), (57, 1064, 90), (52, 1084, 112)], [(68, 998, 126), (89, 1014, 109), (99, 1042, 104), (89, 1070, 109), (68, 1086, 126)], [(72, 999, 147), (108, 1010, 148), (126, 1042, 146), (108, 1074, 148), (72, 1085, 147)]]), 4 * K, omb, (-1, .6, .3), False, 2.4)
def pano_(t): t.cor(CR); t.cor(CRE, (abs((t.r * 3 + .5 * t.c) % 1 - .5) < .05) | (t.r > .93)); t.cor(CRE, t.c > .995); return t.img
chapa(m, 'braco_E', sx(1, [[(58, 1006, 144), (80, 1018, 146), (90, 1042, 146), (80, 1066, 146), (58, 1076, 144)], [(60, 1008, 160), (76, 1018, 164), (86, 1042, 165), (76, 1066, 164), (60, 1074, 160)]]), 3 * K, pano_, (1, .2, .3), False, 1.7)
chapa(m, 'braco_E', sx(1, [[(33, 1006, 122), (38, 1022, 110), (40, 1042, 106), (38, 1062, 110), (33, 1074, 122)], [(56, 1002, 124), (68, 1020, 110), (74, 1042, 106), (68, 1064, 110), (56, 1080, 124)], [(66, 1003, 143), (90, 1015, 146), (102, 1042, 146), (90, 1069, 146), (66, 1080, 143)]]), 3.4 * K, pano_, (1, .6, .3), False, 1.9)
# ---- bracos, manoplas, punhos e tres garras
esc_ = lambda t: (t.cor(MR), t.cor(MRE, (volta(t, 200) > .3)), t.img)[-1]
def bra(t): Y = R.Y(t.y); esc_(t); f = (Y > 158) & (Y < 180); t.cor(CR, f); t.cor(CRE, f & ((volta(t, 200) > .4) | (abs(Y - 169) < .7))); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((46, 1040, 120, 14, 18), (62, 1042, 140, 18, 20), (74, 1044, 164, 17.5, 18.5), (83, 1046, 190, 14, 15), (90, 1046, 212, 15, 16), (98, 1043, 236, 10.5, 11.5), (100, 1042, 246, 10, 11))], (190, 238), bra, 1.4, 11)
def manop(t): t.cor(LA); t.cor(LAE, (t.c > .74)); ros(t, (t.c - .50) / .125, (t.r - .50) / .24); ros(t, (t.c - .24) / .08, (t.r - .35) / .15, oco=False); ros(t, (t.c - .76) / .08, (t.r - .62) / .15, oco=False); t.cor(OU, (t.r < .12) | (t.r > .86) | (t.c < .04) | (t.c > .96)); t.cor(OUE, t.c > .995); return t.img
cano(m, p, K, 'antebraco', (83, 1046, 190), (99, 1042, 240), ((-.18, 23, 13), (.10, 25, 6), (.55, 25, 0), (.92, 20, -3)), (-20, 250), 4, manop, 13, 1.9)
cano(m, p, K, 'antebraco', (83, 1046, 190), (99, 1042, 240), ((.28, 18, 0), (.86, 15, 0)), (-180, 180), 2.4, lambda t: (t.cor(VD), t.cor(OU, (t.r < .22) | (t.r > .78)), t.img)[-1], 13, 1.4)
elip(m, 'mao', p(93, 1040, 262), (12.5 * K, 16 * K, 15 * K), mar, True, 10)
for i in range(4): m.tubo('mao', [(*p(99, 1027 + 8.4 * i, 262), 5 * K, 5 * K), (*p(96, 1027 + 8.4 * i, 276), 5.4 * K, 5.4 * K), (*p(84, 1028 + 8 * i, 275), 5 * K, 5 * K), (*p(82, 1029 + 7.6 * i, 264), 3.4 * K, 3.4 * K)], mar, 7, (0, 0, 1), True, .9)
m.tubo('mao', [(*p(88, 1024, 254), 5 * K, 5 * K), (*p(84, 1021, 266), 5 * K, 5 * K), (*p(88, 1024, 273), 3 * K, 3 * K)], mar, 7, (0, 0, 1), True, .9)
co([(84, 1023, 240), (103, 1020, 238), (119, 1030, 236), (124, 1043, 236), (118, 1057, 237), (104, 1063, 239)], 5, verm, o='mao')
for a, X, d in ((116, 1025, -3), (123, 1041, 0), (117, 1057, 4)): m.tubo('mao', [(*p(a, X, 236), 6 * K, 6 * K), (*p(a + 9, X + d, 252), 6.6 * K, 6.6 * K), (*p(a + 10, X + 1.6 * d, 270), 4.6 * K, 4.6 * K), (*p(a + 3, X + 1.8 * d, 293), 0, 0)], creme, 8, (0, 0, 1), True, 1.4, tampa=False)
fila(m, 'braco_E', p(91, 1036, 170), (0, 1, 0), 5 * K, 1, par=False, cor=creme)
for L in ([(92, 1036, 170, 3), (106, 1034, 163, 7), (118, 1032, 160, 5)], [(92, 1036, 171, 3), (104, 1034, 180, 7), (113, 1031, 189, 5)]): lamina(m, 'braco_E', [(*p(a, X, Y), w * K) for a, X, Y, w in L], 2 * K, creme, (0, 0, 1), 2 * K, False)
# ---- cinto, no, borlas e saiote
an = lambda Y, s: [pele(g, Y, s) for g in np.linspace(0, 360, 17)[:-1]]
chapa(m, 'quadril', [an(Y, s) + [an(Y, s)[0]] for Y, s in ((197, 3), (203, 6), (210, 6))], 3 * K, lambda t: (t.cor(OU), t.cor(OUE, t.r > .75), t.img)[-1], (0, 0, 1), False, 1.4)
friso(m, 'quadril', an(217, 5), 5 * K, verm, False, 8, True)
LC = lambda cx, cy, rx, ry, n=13: [(cx + rx * np.cos(g), 981 + 2 * np.cos(2 * g), cy + ry * np.sin(g)) for g in np.linspace(0, 2 * np.pi, n)[:-1]]
co(LC(11, 216, 10, 7.4), 3.4, verm, o='pano', fe=True); co(LC(5.5, 205, 6, 5.6, 11), 2.8, verm, o='pano', fe=True); no_bola(m, 'pano', p(0, 976, 214), 6.4 * K, *_VM, (0, 0, 1), False)
for a in (10,):
    co([(5, 980, 222), (a, 977, 236), (a, 975, 246)], 2.6, verm, o='pano')
    m.tubo('pano', [(*p(a, 975, 243), 4.6 * K, 4.6 * K), (*p(a, 974.6, 248), 5.4 * K, 5.4 * K), (*p(a, 974, 252), 4 * K, 4 * K), (*p(a, 973, 262), 4.4 * K, 4.4 * K), (*p(a, 972, 275), 6.6 * K, 6.6 * K)], lambda t: (t.cor(OU), t.cor(VM, (R.Y(t.y) > 251) & (R.Y(t.y) < 263)), t.cor(OUE, t.n[..., 0] < -.4), t.img)[-1], 8, (0, 0, 1), True, 1.6)
def painel(t):
    u = (t.c + .22 * t.r) * 3.1; k = u % 1; t.cor(VD); t.cor(VM, (u % 3 >= 1) & (u % 3 < 2)); t.cor(CR, (u % 3 >= 2)); f = t.r < .30 + .20 * abs(t.c - .4); t.cor(CR, f); t.cor(CRE, f & (abs((t.r * 6 + t.c * 2.4) % 1 - .5) < .08)); t.cor(OU, (t.r > .87) | (t.c < .07) | (t.c > .94)); t.cor(OUE, t.c > .995); return t.img
grade(m, p, K, 'saia', ([(15, 985, 222), (30, 988, 217), (40, 1004, 214), (43, 1030, 214), (41, 1050, 218)], [(20, 980, 252), (38, 983, 254), (55, 1002, 256), (61, 1028, 258), (55, 1056, 254)], [(21, 977, 284), (46, 983, 299), (67, 1003, 313), (69, 1030, 317), (59, 1060, 291)]), painel, (.6, .1, .8), 3.4, 2.2)
def aba(t): t.cor(LA); t.cor(LAE, t.c > .5); ros(t, (t.c - .5) / .34, (t.r - .42) / .12); t.cor(OU, (t.beira < 2.4 * K)); return t.img
for L, o in (([(14, 1058, 212, 12), (20, 1068, 244, 16), (26, 1072, 286, 0)], (0, .2, -1)), ([(36, 1052, 214, 12), (50, 1062, 246, 17), (58, 1068, 300, 0)], (.5, .2, -.9))): petala(m, p, K, 'saia', L, aba, o, True, 3.4, 5, 1.8)
# ---- pernas: joelheira em losango, faixas, corda, tornozeleira e garras
def per(t): Y = R.Y(t.y); esc_(t); c = Y > 392; g = volta(t, 0); t.cor(OU, c & (abs(np.degrees(np.arccos(np.clip(g, -1, 1))) - (Y - 388) * 1.5) < 9) & (Y < 424)); t.cor(VD, (Y > 424)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((25, 1026, 240, 18, 27), (36, 1022, 270, 22, 27), (43, 1022, 302, 20, 25), (48, 1030, 340, 17.5, 19), (53, 1034, 370, 21, 23), (58, 1035, 398, 15.5, 18), (61, 1035, 422, 12, 14), (62, 1036, 440, 13, 15), (64, 1034, 458, 15, 18))], (340, 434), per, 1.5, 12)
def fai(t): t.cor(CR); d = (t.r * 2.2 + .8 * abs(t.c * 2 - 1)) % 1; t.cor(CRE, (abs(d - .5) < .05) | (t.r > .92) | (t.c > .97)); return t.img
meia(m, p, K, 'canela', [(49, 1031, 348, 20, 4), (53, 1034, 368, 25, 0), (56, 1035, 392, 20, 6)], (-180, 180), 3, fai, 13, 1.8)
meia(m, p, K, 'canela', [(61, 1036, 431, 14, 4), (62, 1036, 440, 20, 0), (63, 1036, 452, 20, 5)], (-180, 180), 3.4, lambda t: (t.cor(OU), t.cor(OUE, (t.r > .72) | (abs(t.r - .3) < .04)), t.img)[-1], 13, 1.5)
friso(m, 'canela', [V(*p(60.5, 1035, 416)) + V(15.5 * np.sin(g), 0, 17.5 * np.cos(g)) * K for g in np.linspace(0, 2 * np.pi, 13)[:-1]], 3.2 * K, verm, True, 7, True); no_bola(m, 'canela', p(60, 1016, 416), 7 * K, *_VM, (0, 0, 1), True)
def joe(t): d = abs(t.c - .5) + abs(t.r - .5); t.cor(CR, True); t.cor(OU, True); t.cor(LA, (t.c > .16) & (t.c < .84) & (t.r > .16) & (t.r < .84)); ros(t, (t.c - .5) / .23, (t.r - .5) / .23); t.cor(OUE, t.c > .995); return t.img
JQ = [np.array(q, float) for q in ((48, 999, 308), (72, 1014, 340), (24, 1006, 340), (50, 1000, 370))]      # losango: cima, fora, dentro, baixo
chapa(m, 'canela', [[p(*((JQ[0] * (1 - c) + JQ[1] * c) * (1 - r) + (JQ[2] * (1 - c) + JQ[3] * c) * r - np.array((0, 9 * np.sin(np.pi * c) * np.sin(np.pi * r), 0)))) for c in (0, .33, .67, 1)] for r in (0, .33, .67, 1)], 4 * K, joe, (.2, .1, 1), True, 2.4)
meia(m, p, K, 'canela', [(48, 1031, 336, 21, 0), (49, 1031, 346, 23, 0)], (-180, 180), 3, ouro, 13, 1.2)
pata3(m, p, K, 'pe', 72, 1056, 962, 446, 485, 27, mar, creme)
# ---- cauda enrolada e fitas
CP = [(-22, 1052, 230, 9), (-44, 1062, 254, 10), (-66, 1070, 278, 11), (-84, 1076, 298, 12), (-104, 1090, 322, 13), (-128, 1106, 339, 14), (-152, 1123, 339, 14.5), (-168, 1134, 320, 14), (-168, 1134, 300, 12.5), (-154, 1124, 289, 11), (-137, 1112, 293, 9), (-132, 1108, 306, 6), (-139, 1113, 311, 0)]
Q = suave(np.array([(*p(a, X, Y), r * K) for a, X, Y, r in CP]), 2); TQ = uni(np.gradient(Q[:, :3], axis=0))
def rabo(o, a, b):
    def f(t): v = (a + t.v * (b - a)) / (len(Q) - 1) * 9.; k = v % 1; t.cor(LA); t.cor(LAE, t.n[..., 1] < -.5); t.cor(CR, k < .32); s = abs(t.n[..., 2]); t.cor(MR, (k > .42) & (k < .92) & (s > .5) & ~((abs(k - .67) < .11) & (s > .82))); return t.img
    m.tubo(o, [(*q[:3], max(q[3], 0), max(q[3], 0)) for q in Q[a:b + 1]], f, 9, (.6, 0, .8), livre=True, tampa=False, tang=list(TQ[a:b + 1]), dens=1.8)
rabo('cauda1', 0, 6); rabo('cauda2', 6, 24); fila(m, 'cauda1', p(-81, 1075, 294), (-.7, -.7, -.3), 14 * K, 2, .7, False)
for L, c in (([(-82, 1078, 296, 5), (-104, 1082, 330, 9), (-128, 1088, 362, 12), (-150, 1098, 396, 13), (-164, 1100, 442, 9)], verd), ([(-78, 1078, 298, 5), (-92, 1084, 340, 10), (-112, 1092, 380, 13), (-122, 1100, 418, 14), (-134, 1086, 464, 10)], verm)): lamina(m, 'fita1', [(*p(a, X, Y), w * K) for a, X, Y, w in suave(np.array(L, float), 2)], 2 * K, c, (.5, 0, .85), 3 * K, False, 1.4)
# ---- cabeca: capuz, rosto humano que abre a boca e elmo de onca
m.tubo('cabeca', [(*p(0, 1040, 60), 20 * K, 20 * K), (*p(0, 1036, 76), 20 * K, 21 * K), (*p(0, 1034, 88), 17 * K, 19 * K), (*p(0, 1035, 100), 14.5 * K, 16 * K)], lambda t: (t.cor(MRE), t.cor(CR, R.Y(t.y) > 93), t.img)[-1], 12, tampa=False)
SR = (19.5 * K / 63, 25 * K / 114, 36 * K / 144); bh.rosto(m, SR, (0, y_(99.5) + 252 * SR[1], z_(996.5) - 144 * SR[2]), PL, PLE, TINTA, BOCA, LING, DENTE)
AN = [(1068, [(0, 60)] * 8), (1062, [(0, 47), (8, 48), (17, 52), (22, 60), (22, 70), (18, 80), (10, 82), (0, 82)]), (1050, [(0, 41), (10, 42), (22, 47), (29, 56), (30, 68), (27, 82), (16, 84), (0, 80)]), (1034, [(0, 37), (11, 38), (24, 44), (32, 54), (33, 68), (30, 84), (23, 84), (0, 66)]), (1018, [(0, 38), (11, 39), (23, 45), (30, 54), (31, 66), (28, 81), (22, 81), (0, 70)]), (1007, [(0, 44), (9, 45), (19, 50), (26.5, 57), (27.5, 66), (24, 78), (20, 78), (0, 73)]),
    (998, [(0, 51), (7, 52), (15, 56), (21, 62), (22, 69), (19, 77), (15, 77), (0, 75)]), (991, [(0, 59), (5, 60), (10, 62.5), (14, 66), (15.5, 71), (13, 77), (10, 77), (0, 76.5)]), (986, [(0, 66), (3.4, 66.6), (6.5, 68.4), (9, 71), (9.4, 74), (8, 77.4), (5, 77.6), (0, 77.6)]), (983.5, [(0, 72.5)] * 8)]
def elmo(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; av = (t.u > .86) & (X < 1040); t.cor(LA); t.cor(LAE, (X > 1052) | (t.n[..., 1] < -.4)); f = X < 1022
    ros(t, a / 9, (Y - 47) / 5.5, f & (X < 1016)); ros(t, (a - 18) / 5.5, (Y - 50) / 5, f, False); g = X > 1016; ros(t, (X - 1036) / 11, (Y - 62) / 11, g & (a > 14)); ros(t, (X - 1024) / 6, (Y - 74) / 6, g & (a > 14)); ros(t, (X - 1053) / 6, (Y - 74) / 7, g & (a > 14), False); t.cor(MR, f & poli(a, Y, [(3, 60), (6, 57.5), (7, 60), (4, 63)]))
    c = f & (Y > np.interp(a, [0, 5, 9, 16, 24, 30], [90, 74.5, 72, 72, 67, 63])); t.cor(CR, c); t.cor(CRE, c & (t.n[..., 1] < -.6)); t.cor(CR, f & poli(a, Y, [(6, 66.5), (13, 60.5), (24, 55.5), (26, 57.5), (15, 63), (8, 69)])); t.cor(TINTA, f & poli(a, Y, [(4.5, 74.5), (8, 68), (16, 62.5), (26, 58.5), (25, 65), (21, 70.5), (12, 73)])); t.cor(TINTA, av); return t.img
molde(m, 'cabeca', [[p(a, X, Y) for a, Y in q] for X, q in AN], elmo, 3.4); m.pecas[-1]['solido'] = True
m.tubo('cabeca', [(*p(0, 988, 68), 4 * K, 2 * K), (*p(0, 984.5, 70), 6 * K, 3 * K), (*p(0, 982.5, 73), 4.4 * K, 2.6 * K), (*p(0, 983, 77), 0, 0)], verm, 9, (0, 0, 1), livre=True, dens=2.)
petala(m, p, K, 'cabeca', [(22, 1006, 74, 4.5), (22, 1007, 84, 5.4), (18.5, 1008, 105, 0)], folha_(*_CR), (.6, 0, .8), True, 4, 3, 2.)
for L in ([(27, 1036, 50, 6), (33, 1046, 53, 6), (38, 1060, 55, 0)], [(28, 1030, 64, 7), (34, 1040, 69, 6.5), (38, 1054, 74, 0)], [(26, 1026, 78, 6), (32, 1036, 83, 6), (34, 1048, 91, 0)], [(12, 1056, 47, 7), (14, 1066, 50, 7), (15, 1078, 56, 0)], [(11, 1060, 64, 8), (13, 1068, 70, 7), (14, 1078, 76, 0)]): petala(m, p, K, 'cabeca', L, folha_(*_LA), (1, .2, .1) if L[0][0] > 20 else (.6, .3, -.8), True, 4, 4, 1.8)
ow = uni(V(.95, 0, -.30)); oc = V(*p(22, 1026, 38))
def ore(t): d = np.hypot((t.c - .5) / .5, (t.r - .52) / .52); t.cor(MR); t.cor(RS, (d < .66) | (t.r < .3) & (abs(t.c - .5) < .3)); t.cor(LA, (d < .66) & (t.c < .32)); t.cor(MRE, t.c > .995); return t.img
chapa(m, 'orelha', [[oc + (ow * w * s + V(0, h, 0) + uni(V(.30, 0, .95)) * (2.6 * s * s * w / 12 - 2)) * K for s in (-1, -.55, 0, .55, 1)] for h, w in ((-13, 8.5), (-7, 11), (1, 12), (7.4, 9.6), (11, 5.4), (12.4, 1.8))], 3.6 * K, ore, (.35, 0, 1), True, 2.4)
# ---- movimento: arma baixo, salta e rasga com as garras
cs, fs = repouso(m); FF = lambda b=0.: {**aponta(m, 'E', (.52, -.85, .04 + .03 * b), (.36, -.90, .22 + .03 * b)), **aponta(m, 'D', (.52, -.85, .04 + .03 * b), (.36, -.90, .22 + .03 * b))}
def bote(Z, pn):
    Z = {**Z, **FF()}
    arma = {**mira(m, mira(m, {**pes((.16, 0, .40, 0), (.16, 0, -.34, 14)), 'baixa': .40, 'leva': -.06, 'quadril': (14, -14, 0), 'tronco': (20, -16, 0), 'cabeca': (-28, 28, 0)}, 'D', (.60, .30, -.70), (.70, .20, -.60)), 'E', (.45, -.70, .55), (.10, -.60, .80)), 'cauda1': (12, 0, 0)}
    bate = {**mira(m, mira(m, {**pes((.10, 0, -.62, 36), (.10, 0, .62, 0)), 'baixa': .36, 'leva': .16, 'quadril': (12, 18, 0), 'tronco': (26, 28, 0), 'cabeca': (-32, -42, 0)}, 'D', (.05, -.05, 1.), (-.25, -.45, .86)), 'E', (.72, .10, -.68), (.76, .30, -.55)), 'cauda1': (-14, 0, 0), 'fita1': (40, 0, 0)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'baixa': .46, 'leva': -.08}), (.47, bate, 'bate'), (.64, {**bate, 'leva': .19}), (.86, {**Z, 'baixa': .14}), (1, Z))
cai_ = lambda f: min(1, max(0, (f - .12) / .22))
anima_bipede(m, (cs, fs), 'garra', 'joelho', passo=23, pesado=.4, cenas=dict(ataque=bote), troca=dict(espera=lambda f: FF(S(f)), queda=lambda f: {**aponta(m, 'E', (.60, -.76, .24), (.45, -.70, .55)), **aponta(m, 'D', (.60, -.76, .24), (.45, -.70, .55)), 'cauda1': (30 * cai_(f), 0, 0), 'fita1': (24 * cai_(f), 0, 0)}, vitoria=lambda f: {**FF(), **aponta(m, 'D', (.70, .30, .30), (.10, .95, .25))}), tempos=dict(ataque=1.35), mexe={'saia': (2, 0, 2), 'pano': (3, 0, 0), 'orelha': (2, 0, 2), 'cauda1': (2, 4, 0), 'cauda2': (2, 5, 0), 'fita1': (4, 0, 5)})
saia_segue(m, ['pano'], ['saia'], teto=45)
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 26, 7.6 * K, 3.4 * K; OC, NO = rv.pousa(m, elmo, 14.6 * K, y_(66.6), .008); print('olho', OC, NO); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'f8b424', '180c0a', '180c0a', (-.018, .0010, .0018, .0026, .0032))
MED = rv.medidas('yaguarion', OC, NO, KO, iris=[[255, 218, 96], [248, 180, 36], [196, 112, 14]], longe=5.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 16, .0045)
S0 = dict(sorriso=0); CARAS = rv.caras(dict(abre=1.4, bravo=.7, pupila=.45, sorriso=0, boca=0), feliz=dict(sorriso=0, boca=.2), animado=dict(sorriso=0, boca=.45), bravo=dict(sorriso=0, bravo=1.3, boca=.3), triste=S0, assustado=dict(sorriso=0, boca=.42), desconfiado=S0, piscadinha=dict(sorriso=0, boca=.12), dormindo=dict(sorriso=0, arco=.2), ferido=dict(sorriso=0, boca=.2))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
