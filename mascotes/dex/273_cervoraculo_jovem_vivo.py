"""273 Cervoraculo, jovem: cervo creme de dobradura, galhada de bambu com duas velas por lado, cada vela com um olho pintado, cordas verdes que descem das velas ate a gola em V, aneis vermelhos, tufos na bochecha, rabo de tranca com folha de duas pontas. Olhar semicerrado; ruge de boca aberta.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=719)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from canino_vivo import corpo, perna
from voo import poli, molde, anima_voa
import rosto_vivo as rv
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
from potro import casco
_CR, _VD, _OU, _CS, _VM = ('fdeadc', 'cdb2a2'), ('356a3c', '1f4426'), ('eeb878', 'b87c44'), ('4c4852', '302c38'), ('cc2c3c', '8a1628')
creme, verde, ouro, casc, verm = (dupla(*c) for c in (_CR, _VD, _OU, _CS, _VM)); CR, CRE, VD, VDE, OU, OUE, TINTA, RX, LIN, DEN, LING = map(c1, (*_CR, *_VD, *_OU, '1c1820', '6a3e8c', '8c766a', '6a1c30', 'e88490'))
R = Regua(.0040, 1010, 527); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Cervoraculo jovem', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
quadrupede(m, p(0, 1075, 335), p(0, 975, 335), p(0, 945, 285), p(26, 952, 338), p(25, 953, 412), p(26, 953, 492), p(30, 1070, 345), p(46, 1112, 405), p(48, 1128, 490))
m.osso('queixo', 'cabeca', p(0, 928, 240)); m.osso('orelha', 'cabeca', p(19, 946, 220), True); m.osso('cauda1', 'quadril', p(0, 1100, 306)); m.osso('cauda2', 'cauda1', p(0, 1180, 300))
linha = lambda a, Y, a0, Y0, a1, Y1: abs((a - a0) * (Y1 - Y0) - (Y - Y0) * (a1 - a0)) / np.hypot(a1 - a0, Y1 - Y0)
def bola(o, c, r, cor, par=False, n=10):
    q = np.radians([-90, -60, -25, 25, 60, 90]); m.tubo(o, [(c[0], c[1] + r * np.sin(g), c[2], r * np.cos(g) * (abs(g) < 1.5), r * np.cos(g) * (abs(g) < 1.5)) for g in q], cor, n, (0, 0, 1), par, livre=not par, tampa=False, tang=[(0, 1, 0)] * 6)
def anel_(o, a, b, r, cor, n=10, w=2.2, par=True): a, b = V(*p(*a)), V(*p(*b)); e = uni(b - a); m.tubo(o, [(*(a + e * h * K), q * K, q * K) for h, q in ((-w, r - 1.4), (-w * .5, r), (w * .5, r), (w, r - 1.4))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
# ---- corpo e pescoco
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.5) | poli(X, Y, [(972, 350), (1030, 326), (1026, 346), (1036, 362), (972, 380)]) & (a > 14)); t.cor(CRE, (X > 1094) & (Y > 318) & (abs(a - 17) < 5)); t.cor(CRE, (X < 935) & (Y > 352) & (Y < 372 - .5 * a))
    for A_, B_ in (((950, 312), (934, 350)), ((934, 350), (950, 378)), ((982, 318), (990, 334)), ((990, 334), (980, 366)), ((1038, 358), (1046, 336)), ((1066, 308), (1100, 326))): t.cor(LIN, (a > 12) & (linha(X, Y, *A_, *B_) < .8) & (X > min(A_[0], B_[0]) - .5) & (X < max(A_[0], B_[0]) + .5) & (Y > min(A_[1], B_[1]) - .5) & (Y < max(A_[1], B_[1]) + .5))
    return t.img
corpo(m, R, [(1110, 328, 1110, 328, 0), (1103, 308, 1106, 352, 24 * K), (1082, 296, 1085, 368, 37 * K), (1045, 299, 1045, 364, 38 * K), (1008, 304, 1008, 372, 38 * K), (975, 302, 973, 381, 42 * K), (945, 302, 944, 380, 39 * K), (922, 314, 926, 364, 26 * K), (914, 338, 914, 338, 0)], (2.2, 4.), (30, 31), pele, 1.5)
def pesc(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 2] > .2) & (Y < 264 - .8 * a) | (t.n[..., 2] < -.3) & (Y < 292)); t.cor(LIN, (t.n[..., 2] > 0) & (linha(a, Y, 18, 262, 8, 300) < .7) & (Y > 266) & (Y < 300)); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((332, 950, 32, 33), (312, 944, 30, 31), (290, 941, 25, 28), (268, 939, 21, 25), (248, 938, 19.5, 23), (228, 941, 18, 19))], pesc, 12, livre=True, tampa=False, dens=1.4)
# ---- cabeca e maxilar
HX, HW, HT, HB = (959, 952, 938, 922, 908, 895, 886, 880, 877), (0, 14, 20.5, 20.5, 16, 11.5, 9.2, 6.6, 0), (222, 211, 204.5, 206.5, 213, 221, 227.5, 231.5, 236), (238, 245, 248, 246.5, 244.5, 243.8, 243, 241.5, 239)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (Y > 243) & (X > 926) | (X > 948) & (Y > 228)); t.cor(LIN, (linha(X, Y, 934, 205, 912, 219) < .6) & (X < 933) & (X > 912) & (a > 5)); t.cor(DEN, (t.n[..., 1] < -.86) & (X < 922)); t.cor(TINTA, (X < 886) & (Y < 238.5) & (a < 5.8 - .85 * (Y - 230.6)) & (Y > 230.6)); return t.img
molde(m, 'cabeca', [[p(w * abs(np.sin(q)) ** .9, X, (yt + yb) / 2 - (yb - yt) / 2 * np.cos(q)) for q in np.radians(np.linspace(0, 180, 13))] for X, w, yt, yb in zip(HX, HW, HT, HB)], cara, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def queix(t): X = R.X(t.z); t.cor(CR); t.cor(CRE, t.n[..., 1] < -.6); d = t.n[..., 1] > .62; t.cor(DEN, d); t.cor(LING, d & (abs(t.x) / K < 5.5) & (X > 886)); return t.img
molde(m, 'queixo', [[p(w * abs(np.sin(q)) ** .6, X, (yt + yb) / 2 - (yb - yt) / 2 * np.cos(q)) for q in np.radians(np.linspace(0, 180, 11))] for X, w, yt, yb in ((931, 0, 240, 243), (929, 13.5, 234, 249), (916, 13.6, 235, 249.5), (904, 10.8, 236, 249), (894, 8.6, 237.5, 248.5), (886, 6.8, 238.5, 247), (881.5, 0, 240.5, 244))], queix, 2.6); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
for L in ([(14, 948, 224, 6), (30, 962, 232, 6), (50, 980, 243, .3)], [(14, 946, 231, 6), (29, 960, 243, 6.5), (46, 977, 262, .3)], [(13, 942, 238, 5), (22, 951, 249, 5), (31, 958, 263, .3)]): lamina(m, 'cabeca', [(*p(*q[:3]), q[3] * K) for q in L], 3.4 * K, lambda t: (t.cor(CR), t.cor(CRE, t.c > .55), t.img)[-1], (.6, .25, .75), .008, True, 1.8)
lamina(m, 'cabeca', [(*p(0, 930, 209), 5 * K), (*p(0, 938, 203), 3.4 * K), (*p(0, 945, 194), .3 * K)], 4 * K, creme, (0, .5, 1), .004, False, 1.8)
for L in ([(0, 918, 258, 6), (0, 910, 276, 5), (0, 903, 290, .3)], [(0, 917, 276, 6), (0, 911, 292, 5), (0, 906, 307, .3)]): lamina(m, 'cabeca', [(*p(*q[:3]), q[3] * K) for q in L], 6 * K, creme, (0, .2, 1), .006, False, 1.6)
# ---- orelhas de folha dobrada
def ore(t): t.cor(CR); t.cor(CRE, (t.r > .34) & (t.r < .66) & (t.c < .9)); return t.img
UP, RG, LO = [(17, 948, 214), (34, 958, 209), (50, 974, 204), (69, 993, 200)], [(18, 944, 220), (37, 953, 218), (54, 971, 211), (69.3, 993, 200.5)], [(18, 950, 227), (36, 959, 230), (55, 976, 221), (69.6, 993, 201)]
G = chapa(m, 'orelha', [[p(*q) for q in L] for L in (UP, [tuple((np.array(a) + b) / 2) for a, b in zip(UP, RG)], RG, [tuple((np.array(a) + b) / 2) for a, b in zip(RG, LO)], LO)], 3 * K, ore, (.6, 0, 1), True, 1.8); forro(m, 'orelha', G, (.6, 0, 1), 4.5 * K, creme)
# ---- galhada: haste, vara em arco e duas velas de olho por lado
H0, H1, H2 = V(11, 938, 211), V(28, 954, 199), V(56, 992, 173)
m.tubo('cabeca', [(*p(*q), 5 * K, 5 * K) for q in (H0, H1)], creme, 9, (0, 0, 1), True); m.tubo('cabeca', [(*p(*q), 5 * K, 5 * K) for q in (H1, H2)], ouro, 9, (0, 0, 1), True)
for f in (-.10, .10): q = H1 + (H2 - H1) * f; anel_('cabeca', q, q + (H2 - H1), 7.8, verm, w=2.4)
for f in (.62, 1.): q = H1 + (H2 - H1) * f; anel_('cabeca', q, q + (H2 - H1), 7.2, ouro, w=2.4)
VR = SV([(26, 1008, 146), (43, 1026, 135.5), (70, 1058, 129), (101, 1092, 128), (134, 1130, 138), (163, 1166, 157)], 3); fio(m, 'cabeca', [p(*q) for q in VR[::2]] + [p(*VR[-1])] * (len(VR) % 2 == 0), 3.1 * K, ouro, True, 7); fio(m, 'cabeca', [p(*q) for q in SV([H2, (62, 1040, 160), (66, 1062, 131)])], 2.8 * K, ouro, True, 7)
for q in ((43, 1026, 135.5), (101, 1092, 128)): anel_('cabeca', q, np.array(q) + (31, 34, -4), 6.4, ouro, w=2.6)
for q, r in (((26, 1008, 146), 3.8), ((163, 1166, 157), 4.6)): bola('cabeca', p(*q), r * K, verde if r > 4 else ouro, True)
def olho_v(t, a, Y, c, W, H):
    u, v = a - c[0], Y - c[1]; q = lambda W, H: abs(v) < H * (1 - np.clip(abs(u) / W, 0, 1) ** 1.6); t.cor(TINTA, q(W, H)); w = q(W * .80, H * .70); t.cor(CR, w); r = np.hypot(u, v); t.cor(TINTA, w & (r < H * .74)); t.cor(RX, w & (r < H * .62)); t.cor(CR, r < H * .20)
def vela(t):
    a, Y = abs(t.x) / K, R.Y(t.y); t.cor(CR); t.cor(CRE, (t.beira < .012) & (t.r > .8) | (linha(a, Y, 58, 173, 101, 131) < 2.4)); olho_v(t, a, Y, (113, 156), 27, 10.5); olho_v(t, a, Y, (57, 148), 20, 8); return t.img
def pano(cima, baixo, olha=(.45, 0, 1)):
    a, b = SV(cima, 2), SV(baixo, 2); G = chapa(m, 'cabeca', [[p(*(u * (1 - r) + v * r)) for u, v in zip(a, b)] for r in (0, .33, .67, 1)], 1.6 * K, vela, olha, True, 3.4); forro(m, 'cabeca', G, olha, 2.6 * K, lambda t: (t.cor(CR), t.cor(CRE, abs((t.c * 4) % 1 - .5) > .46), t.img)[-1])
pano([(101, 1092, 128), (118, 1112, 131), (134, 1130, 138), (150, 1150, 147), (163, 1166, 157)], [(60, 1000, 175), (76, 1050, 177), (97, 1084, 181), (130, 1130, 173), (162, 1165, 159)]); pano([(27, 1009, 146), (43, 1026, 136), (62, 1050, 130), (82, 1072, 128), (100, 1091, 128)], [(28, 1008, 147), (42, 1003, 160), (57, 1000, 174), (78, 1046, 154), (100, 1091, 130)])
# ---- cordas das velas ate a gola: presas na cabeca e no tronco
def corda(a, b, r=.95):
    P = np.array([p(*(np.array(a) * (1 - s) + np.array(b) * s)) for s in np.linspace(0, 1, 5)]); T = uni(P[-1] - P[0]); u = uni(np.cross(T, V(0, 0, 1))); v = np.cross(T, u); s = np.linspace(0, 1, 5)
    couro(m, ['cabeca', 'tronco'], np.array([[c + (u * np.cos(g) + v * np.sin(g)) * r * K for g in np.linspace(0, 2 * np.pi, 6)] for c in P]), np.repeat(np.stack([1 - s, s], -1)[:, None], 6, 1), verde, 1., tuple(P[2]))
corda((163, 1166, 157), (41, 974, 296)); corda((97, 1084, 181), (41, 974, 296)); bola('cabeca', p(97, 1084, 182), 3.2 * K, verde, True); bola('tronco', p(41, 974, 296), 5 * K, verde, True)
# ---- gola verde em V, com ponta nas costas
GG = np.linspace(-180, 180, 25); it = lambda g, *v: float(np.interp(abs(g), (0, 25, 55, 85, 115, 145, 180), v))
def gol(t): t.cor(VD); t.cor(VDE, (t.r > .84) & (abs(t.c - .5) > .04)); return t.img
G = chapa(m, 'tronco', [[(lambda s: p((it(g, 0, 16, 33, 40, 38, 25, 0) * (1 - r) + it(g, 0, 19, 39, 46, 43, 28, 0) * r) * s, it(g, 908, 912, 928, 954, 976, 992, 998) * (1 - r) + it(g, 906, 910, 924, 952, 978, 994, 1000) * r, it(g, 330, 316, 301, 293, 290, 291, 292) * (1 - r) + it(g, 350, 337, 322, 312, 306, 304, 304) * r))(1 if g > 0 else -1) for g in GG] for r in (0, .33, .67, 1)], 4 * K, gol, (0, 0, 1), False, 1.8); forro(m, 'tronco', np.array(G), (0, 0, 1), 6 * K, lambda t: t.cor(VDE).img, False)
lamina(m, 'tronco', [(*p(0, 988, 295), 20 * K), (*p(0, 1016, 300), 11 * K), (*p(0, 1048, 297), .4 * K)], 5 * K, verde, (0, 1, 0), .004, False, 1.6)
# ---- pernas, tufos e cascos
def per(t): t.cor(CR); t.cor(CRE, (t.n[..., 0] * np.sign(t.x) < -.62) & (R.Y(t.y) < 486)); return t.img
def membro(os_, L, J): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, per, 1.6, 10)
membro(('braco', 'antebraco', 'mao'), [(24, 954, 322, 18, 27), (27, 954, 356, 16, 21), (26, 959, 386, 11, 13), (25, 958, 412, 11, 13), (25.5, 958, 438, 7.8, 9.4), (26, 956, 468, 8, 9.6), (26, 953, 490, 11, 12.6), (26, 949, 508, 11, 13)], (412, 492)); membro(('coxa', 'canela', 'pe'), [(28, 1072, 318, 20, 32), (36, 1076, 350, 20, 31), (42, 1088, 376, 15, 22), (46, 1111, 402, 11.4, 14.6), (47, 1113, 428, 8.2, 9.6), (47.5, 1117, 460, 7.8, 9), (48, 1127, 488, 11, 12.6), (48, 1127, 508, 11, 13)], (405, 490))
cas = lambda t: (t.cor(c1(_CS[0])), t.cor(c1('a89a9c'), abs((t.u + .5) % 1 - .5) < .02), t.img)[-1]
for o, a, X, X2 in (('mao', 26, 943, 952), ('pe', 48, 1122, 1127)):
    casco(m, R, o, a * K, X, 501, 527, (16 * K, 19 * K), cas, 4 * K); chapa(m, o, [[p(a + (rx + 1) * np.sin(g), X2 - (rz + 1) * np.cos(g) - dx, Y + (10 if (i % 2) else 0) * (Y > 495)) for i, g in enumerate(np.linspace(-np.pi, np.pi, 13))] for Y, rx, rz, dx in ((484, 10, 12, 0), (496, 14.5, 17, 3))], 1.6 * K, creme, (0, 0, 1), True, 1.4)
# ---- rabo de tranca, aneis e folha
Q = SV([(0, 1098, 306), (0, 1118, 315), (0, 1142, 318), (0, 1164, 311), (0, 1180, 299)], 3); P = np.array([p(*q) for q in Q]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Tg = uni(np.gradient(P, axis=0)); n = 9; fio(m, 'cauda1', [p(*q) for q in Q[::2]], 4.2 * K, lambda t: t.cor(VDE).img, False, 6)
for i in range(n):
    f = s[-1] * (i + .5) / n; c = np.array([np.interp(f, s, P[:, k]) for k in range(3)]); tg = uni(np.array([np.interp(f, s, Tg[:, k]) for k in range(3)])); e = 1 if i % 2 else -1; up = uni(np.cross(tg, V(1, 0, 0))); d = uni(tg + V(e * .55, 0, 0) + up * .25 * e); m.tubo('cauda1', [(*(c + V(e * 2 * K, 0, 0) + d * h * K), r * K, r * K) for h, r in ((-7, 0), (-4, 4.8), (0, 6.2), (4, 4.8), (7, 0))], verde, 7, (0, 1, 0), livre=True, tampa=False, tang=[tuple(d)] * 5)
for h in (0, 5): anel_('cauda2', (0, 1178 + h * .7, 300 - h * .7), (0, 1190, 288), 8.4, verm, par=False, w=2.6)
NF = (.80, 0, -.60)
def fol(t): t.cor(CR); t.cor(CRE, t.c > .62); return t.img
for L, sd in (([(1183, 294, 6), (1182, 272, 13), (1194, 256, 12), (1224, 241, .4)], -3), ([(1187, 294, 6), (1204, 278, 12), (1224, 270, 11), (1254, 263, .4)], 5)): q = SV(L, 2); G = lamina(m, 'cauda2', [(*p(sd * .4, X, Y), w * K) for X, Y, w in q], 3 * K, fol, NF, .004, False, 1.8); forro(m, 'cauda2', G, NF, 4.5 * K, fol, False)
def olho_claro(m, osso, OC, NO, A, B, giro, reto, pele_, iris, nome, longe):
    """Olho com branco nos cantos: folha da cor da pele, maior que o olho, e a abertura inteira do desenho (2A por 2B) dentro dela."""
    from vivo import eixos
    LA, AL = eixos(NO, giro); k = B / .084; s = .135 * k / A; f = lambda v: [round(float(x), 5) for x in v]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / A, d @ AL / B; l = np.clip(1 - abs(u) ** 1.75, 0, 1); t.cor(c1(pele_))
        if not rv.LIMPA: w = (abs(v) < .84 * l) & (abs(u) < .92); t.cor(TINTA, abs(v) < l); t.cor(c1('fffaf2'), w); r = np.hypot((u + .15) / .5, v); t.cor(c1('%02x%02x%02x' % tuple(iris[1])), w & (r < 1)); t.cor(TINTA, w & (r < .5))
        return t.img
    amendoa(m, osso, OC + NO * .001, NO, A * 1.32, B * 1.34, giro, pele_, pele_, '1a1420', (-.022, .0015, .0028, .0042, .0050), oval=True); m.pecas[-1]['pinta'] = pinta; rente(m, OC, NO, A * 1.32, B * 1.34, giro, k, reto, .0040, oval=True); LA, AL = eixos(NO, reto)
    MED = rv.medidas(nome, OC, NO, k, iris=iris, longe=longe); MED['olho'] = [f(OC - LA * .005 * k / s + AL * .006 * k), f(NO), f(LA * s), f(AL)]; return pinta, MED
# ---- movimento
reta = lambda Z, pn, P: lambda f: {**P(), 'pos': (.010 * pn.H * S(f, 1, .1), 0, 0), 'baixa': .008 - .006 * S(f), 'tronco': (1.2 * S(f), 0, 0), 'cabeca': (-2.5 * S(f, 1, -.1), 4 * S(f, 1, .3), 0)}
anima_quadrupede(m, 20, cenas=dict(espera=reta), nuca=.5, queda='lado', marcha='passo', mexe={'orelha': (0, 4, 4), 'cauda2': (0, 8, 0)}, extra=dict(dano=lambda f: {'cabeca': (15 * np.sin(np.pi * min(1, f / .4)), 0, 0)}, vitoria=lambda f: {'cabeca': (11 * abs(np.sin(2 * np.pi * f)), 0, 0)}), tempos=dict(espera=2.6, andar=1.))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m)
OC = V(*p(17.2, 913, 226)); NO = uni(V(.82, .20, .54))
pinta, MED = olho_claro(m, 'cabeca', OC, NO, 10.4 * K, 5. * K, 10, 6, _CR[0], [[150, 96, 176], [106, 54, 136], [66, 28, 92]], 'cervoraculoJovem', 5.4)
CARAS = rv.caras(dict(abre=.75, bravo=.55, pupila=.7, boca=0, sorriso=0), animado=dict(abre=1.1, bravo=.1, boca=.35), bravo=dict(abre=.85, bravo=.95, boca=1.), assustado=dict(abre=1.4, bravo=0, pupila=.5, boca=.6), feliz=dict(boca=0), piscadinha=dict(boca=0), triste=dict(boca=0), desconfiado=dict(abre=.5, boca=0), dormindo=dict(arco=.3, boca=0), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
