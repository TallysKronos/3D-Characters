"""232 Alvorraia, adulta: arraia-manta de pe no ar, barriga creme de costura no meio com redemoinhos, lobos da cabeca enrolados em caracol, asas de pano em vareta de bambu com nos verdes, encaixes cor de laranja, no trancado embaixo, cauda em tranca de tres cabos e leque. Sem boca na ficha: so a dobra do bico.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=897)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from vivo import *
from voo import anima_voa, molde, poli
_CR, _CO, _VD, _RX, _OU, _LJ = ('fdecd4', 'd8b698'), ('f56364', 'b83c44'), ('3dc3b7', '248478'), ('4d4096', '2c2657'), ('eab868', 'ac7838'), ('e27c3a', 'a04c1e')
creme, coral, verde, roxo, ouro, lar = (dupla(*c) for c in (_CR, _CO, _VD, _RX, _OU, _LJ)); CR, CRE, CO, COE, VD, VDE, RX, RXE, OU, OUE, LJ, LJE, TINTA = map(c1, (*_CR, *_CO, *_VD, *_RX, *_OU, *_LJ, '1c1430'))
R = Regua(.0060, 1110, 471); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Alvorraia', (1024, 1024), 15000, min_tri=300)
m.osso('corpo', None, p(0, 1112, 225)); m.osso('cabeca', 'corpo', p(0, 1116, 166)); m.osso('lobo', 'cabeca', p(46, 1108, 156), True); m.osso('asa', 'corpo', p(97, 1132, 200), True)
m.osso('cauda1', 'corpo', p(0, 1100, 300)); m.osso('cauda2', 'cauda1', p(0, 1101, 345)); m.osso('cauda3', 'cauda2', p(0, 1115, 388))
def traco(u, v, pts, n=5):      # redemoinho: curva de largura variavel; pts = (u, v, meia largura)
    Q = suave(np.array(pts, float), n); d = np.zeros(np.shape(u), bool)
    for a, b in zip(Q, Q[1:]):
        e = b[:2] - a[:2]; k = np.clip(((u - a[0]) * e[0] + (v - a[1]) * e[1]) / (e @ e + 1e-9), 0, 1); d |= np.hypot(u - a[0] - k * e[0], v - a[1] - k * e[1]) < a[2] + k * (b[2] - a[2])
    return d
# ---- corpo: disco de barriga cheia e costas arredondadas
YS = [148, 158, 175, 195, 215, 230, 248, 265, 285, 302]; LW = [22, 40, 62, 79, 89, 84, 64, 38, 15, 0]; LF = [1100, 1092, 1085, 1081, 1081, 1083, 1087, 1092, 1097, 1101]; LB = [1126, 1134, 1144, 1148, 1144, 1137, 1127, 1117, 1108, 1101]
def corte(Y):
    w, f, b = (float(np.interp(Y, YS, L)) for L in (LW, LF, LB)); q = f + .62 * (b - f); g = np.linspace(0, np.pi, 17); s, c = np.sin(g), np.cos(g)
    return [(w * s_ ** .85 if 0 < i < 16 else 0, q - (q - f) * abs(c_) ** .8 if c_ > 0 else q + (b - q) * abs(c_) ** .8, Y) for i, (s_, c_) in enumerate(zip(s, c))]
def pele(a, Y, s=0., tras=False): C = np.array(corte(Y)); C = C[8:][::-1] if tras else C[:9]; return a, float(np.interp(abs(a), C[:, 0], C[:, 1])) + (s if tras else -s), Y
def tronco(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; w = np.interp(Y, YS, LW); f = t.n[..., 2] > .10; t.cor(RX); t.cor(RXE, ~f & (Y > 235)); b = f & (a < w * .97)
    t.cor(CR, b); t.cor(CRE, b & ((t.n[..., 1] < -.52) | (a < 9 - .06 * (Y - 180)) & (Y > 180) & (t.x < 0)))
    t.cor(CO, b & traco(a, Y, [(88, 200, 3), (80, 212, 10), (66, 222, 8), (54, 218, 5), (50, 209, 3), (56, 204, 1)])); t.cor(VD, b & traco(a, Y, [(8, 282, 2), (24, 262, 6), (42, 240, 8), (58, 233, 6), (64, 240, 3), (58, 246, 1)]))
    t.cor(CO, b & traco(a, Y, [(5, 270, 2), (13, 248, 5), (23, 228, 6), (27, 213, 5), (20, 205, 3), (14, 210, 1)])); t.cor(VD, b & traco(a, Y, [(34, 243, 1), (41, 224, 3), (38, 212, 2), (32, 209, .5)]))
    for d in (0, 11, 22): t.cor(COE, b & traco(a, Y, [(40, 173 + d, .6), (29, 178 + d, 2.1), (18 + d * .1, 185 + d, .5)], 3))
    t.cor(CRE, b & (a < .9) & (Y > 180)); c = ~f
    t.cor(VD, c & traco(a, Y, [(0, 262, 2), (14, 236, 6), (34, 222, 7), (46, 230, 4), (40, 238, 1)])); t.cor(CO, c & traco(a, Y, [(70, 214, 2), (52, 204, 6), (30, 203, 6), (18, 212, 3), (26, 218, 1)])); return t.img
molde(m, 'corpo', [[p(*q) for q in corte(Y)] for Y in (148, 152, 158, 166, 175, 185, 195, 205, 215, 223, 230, 239, 248, 257, 265, 275, 285, 294, 302)], tronco, 2.6); m.pecas[-1]['solido'] = True
# ---- cabeca: bico de mascara
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; v = 164 - .40 * a; t.cor(RX); t.cor(CO, (Y < v - 3) & (Y > v - 8) & (a > 5)); t.cor(VD, (a < 13 - .9 * (Y - 143)) & (X < 1104)); t.cor(OU, abs(Y - v) < 2.3)
    b = Y > 175 - .34 * a; t.cor(CR, b); t.cor(CRE, b & (t.n[..., 1] < -.55)); t.cor(RXE, X > 1112); t.cor(TINTA, b & (abs(Y - (171 + .20 * a)) < .75) & (a < 17)); return t.img
FT = [(1128, 152, 1128, 172, 0), (1122, 147, 1122, 178, 32), (1110, 143, 1110, 182, 39), (1098, 143, 1097, 184, 38), (1088, 147, 1087, 183, 31), (1079, 154, 1080, 181, 22), (1073, 161, 1075, 177, 13), (1070, 166, 1071, 172, 6), (1068.5, 169, 1068.5, 169, 0)]
molde(m, 'cabeca', [[(x * (1.0), y, z) for x, y, z in ((*(np.array(R.p(0, *(q[0], q[1]))) * .5 + np.array(R.p(0, *(q[2], q[3]))) * .5 + (np.array(R.p(0, q[0], q[1])) - np.array(R.p(0, q[2], q[3]))) / 2 * np.cos(g) + V(q[4] * K * np.sin(g) ** 1.05 if 0 < g < 3.14 else 0, 0, 0)),) for g in np.linspace(0, np.pi, 17))] for q in suave(np.array(FT, float), 2).clip(0)], cara, 4.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- lobos em caracol: fita larga com vareta na beira da frente
F_ = [(42, 158, 1096), (62, 151, 1090), (75, 139, 1086), (70, 125, 1082), (57, 118, 1079), (43, 116, 1078), (30, 118, 1078), (21, 125, 1080), (23, 133, 1084), (31, 134, 1089), (35, 128, 1093)]
B_ = [(44, 158, 1124), (66, 151, 1134), (80, 133, 1143), (77, 108, 1147), (59, 93, 1146), (38, 90, 1139), (18, 99, 1129), (9, 117, 1117), (15, 134, 1107), (30, 137, 1100), (37, 128, 1096)]
Fs, Bs = suave(np.array(F_, float), 2), suave(np.array(B_, float), 2); Mi = (Fs + Bs) / 2; T_ = np.gradient(Mi[:, :2], axis=0); Nr = uni(np.stack([-T_[:, 1], T_[:, 0]], -1)); Nr *= np.sign(((Mi[:, :2] - (45, 124)) * Nr).sum(1, keepdims=True).sum()); W_ = np.linalg.norm(Fs - Bs, axis=1)
def lobo(t):
    v, c = t.r, t.c; t.cor(CR); t.cor(CO, v > .70 + .10 * np.sin(c * 7)); t.cor(CO, (v > .16) & (v < .27 + .05 * np.sin(c * 8)) & (c > .25)); t.cor(VD, traco(c * 1.0, v * 1.6, [(1., .46, .02), (.72, .56, .09), (.62, .74, .11), (.74, .92, .08), (.88, .90, .03)])); t.cor(VD, traco(c, v * 1.6, [(.2, .60, .01), (.34, .74, .07), (.30, .92, .05), (.22, .98, .01)]))
    t.cor(CRE, c > .995); return t.img
chapa(m, 'lobo', [[p(a, X, Y) for a, Y, X in ((*(f[:2] * (1 - s) + b[:2] * s + n * .13 * w * np.sin(np.pi * s)), f[2] * (1 - s) + b[2] * s) for s in (0, .25, .5, .75, 1))] for f, b, n, w in zip(Fs, Bs, Nr, W_)], 2.6 * K, lobo, (0, 1, .4), True, 1.7)
friso(m, 'lobo', [p(a, X + .4, Y) for a, Y, X in Fs], 3.2 * K, ouro, True, 7, ponta=True)
def talo(t): t.cor(CR); t.cor(CRE, (t.r > .72) | (t.c > .995) | (abs(t.c - .5) < .02)); return t.img
chapa(m, 'lobo', [[p(a, X, Y) for a in np.linspace(a0, a1, 5)] for Y, a0, a1, X in ((160, 34, 50, 1100), (152, 38, 64, 1104), (143, 43, 74, 1108), (133, 46, 77, 1110), (124, 47, 73, 1111), (115, 48, 68, 1112))], 3 * K, talo, (0, 0, 1), True, 1.4)
# ---- ombros: pano roxo, placa coral com estrela
rx = lambda t: (t.cor(RX), t.cor(RXE, t.c > .995), t.img)[-1]
chapa(m, 'corpo', [[p(*q) for q in L] for L in ([(34, 1120, 157), (58, 1124, 162), (84, 1134, 169), (108, 1146, 168)], [(44, 1114, 178), (66, 1118, 184), (88, 1130, 190), (106, 1142, 184)], [(56, 1108, 200), (74, 1112, 206), (92, 1124, 210), (102, 1134, 204)])], 3 * K, rx, (0, 0, 1), True, 1.2)
def placa_(t):
    t.cor(CO); t.cor(COE, t.r > .80); d = np.hypot((t.c - .5) * 1.5, t.r - .42); an = np.arctan2(t.r - .42, (t.c - .5) * 1.5); t.cor(VD, d < .12 + .22 * abs(np.cos(2 * an)) ** 3); t.cor(OU, (t.beira < 1.6 * K)); t.cor(COE, t.c > .995); return t.img
chapa(m, 'corpo', [[p(*q) for q in L] for L in ([(44, 1102, 161), (58, 1106, 166), (74, 1114, 171), (90, 1124, 170), (104, 1132, 168)], [(48, 1097, 175), (62, 1100, 181), (76, 1108, 185), (89, 1118, 184), (99, 1126, 180)], [(53, 1093, 190), (66, 1096, 194), (78, 1104, 200), (88, 1113, 195), (96, 1122, 191)])], 3 * K, placa_, (0, 0, 1), True, 1.8)
# ---- membrana roxa de baixo, em bicos
def saia(t): t.cor(RX); t.cor(RXE, (t.c > .995) | (abs(t.c * 4 % 1 - .5) < .04) | (t.r < .22)); return t.img
chapa(m, 'corpo', [[p(*q) for q in L] for L in ([(94, 1130, 214), (80, 1124, 230), (68, 1118, 238), (54, 1114, 246), (42, 1111, 252), (30, 1109, 262), (16, 1107, 274), (4, 1105, 285)], [(106, 1138, 238), (88, 1130, 248), (74, 1124, 258), (58, 1118, 267), (45, 1114, 270), (30, 1111, 278), (16, 1108, 288), (4, 1105, 296)], [(114, 1144, 258), (96, 1136, 260), (78, 1129, 266), (58, 1122, 288), (44, 1117, 286), (30, 1112, 292), (18, 1109, 301), (5, 1105, 312)])], 2.6 * K, saia, (0, 0, 1), True, 1.2)
# ---- asa de pano
ang = np.radians(16)
def W(a, Y, X, c): da, dY = a - 110, Y - 170; return a + c * (1.26 * (da * np.cos(ang) + dY * np.sin(ang)) - da), X + 6 * c, Y + c * (1.26 * (dY * np.cos(ang) - da * np.sin(ang)) - dY)
TP = suave(np.array([(110, 170, 1146), (124, 173, 1151), (140, 187, 1156), (151, 206, 1160), (155, 226, 1162), (151, 247, 1160), (143, 272, 1156)], float), 2); BX = np.array([(87, 226, 1121), (92, 240, 1126), (97, 254, 1131), (103, 262, 1136), (110, 262, 1140), (117, 268, 1143), (123, 266, 1146), (128, 274, 1149), (132, 272, 1151), (136, 279, 1153), (138, 276, 1154), (141, 283, 1155), (143, 280, 1156)], float); NC = len(TP); cs = np.linspace(0, 1, NC); cw = cs ** .8
def asa(t):
    c, r = t.c, t.r; t.cor(CR); t.cor(RX, r < .20 * (1 - c * 1.1)); t.cor(CO, traco(c, r, [(.0, .95, .05), (.14, .82, .12), (.27, .84, .07), (.31, .93, .03)])); t.cor(VD, traco(c, r, [(.02, .55, .03), (.20, .58, .09), (.40, .48, .13), (.56, .52, .08), (.58, .66, .05), (.50, .72, .02)]))
    t.cor(CO, traco(c, r, [(.40, .97, .02), (.55, .86, .08), (.70, .72, .10), (.84, .62, .14), (1., .5, .24)])); t.cor(COE, (c > .80) & (r > .82)); t.cor(CRE, (r < .82) & (r > .12) & ((abs(c - .34) < .008) | (abs(c - .66) < .008)))
    e = t.c > .995; t.cor(RX, e & (R.Y(t.y) > 0)); return t.img
PT = [W(*q, c) for q, c in zip(TP, cw)]; PB = [W(*q, c) for q, c in zip(BX, cw)]; bo = lambda r: 9 * np.sin(np.pi * r)
chapa(m, 'asa', [[p(a * (1 - r) + a2 * r, X * (1 - r) + X2 * r + bo(r) * (.4 + c), Y * (1 - r) + Y2 * r) for (a, X, Y), (a2, X2, Y2), c in zip(PT, PB, cs)] for r in (0, .2, .4, .6, .8, 1)], 2.6 * K, asa, (.2, 0, 1), True, 2.)
friso(m, 'asa', [p(a, X - 1.5, Y) for a, X, Y in PT[:-2]], 3.3 * K, ouro, True, 8); friso(m, 'asa', [p(a, X, Y) for a, X, Y in PT[-3:]], 1.6 * K, ouro, True, 6)
friso(m, 'asa', [p(*q) for q in suave(np.array([(108, 1143, 172), (106, 1135, 197), (98, 1124, 215), (88, 1114, 226)], float), 2)], 3.1 * K, ouro, True, 8)
def noz(o, c, eixo, r, n=3, cor=verde, par=True):      # no de corda em gomos
    c, e = V(*c), uni(V(*eixo)); f = V(0, 0, 1) if abs(e[2]) < .8 else V(0, 1, 0)
    for i in range(n): b = c + e * r * .72 * (i - (n - 1) / 2); m.tubo(o, [(*(b + e * r * s), r * w, r * w) for s, w in ((-.46, .66), (-.2, 1), (.2, 1), (.46, .66))], cor, 9, tuple(f), par, livre=not par, tang=[tuple(e)] * 4, dens=.8)
D = lambda a, b: np.array(p(*b)) - np.array(p(*a))
noz('asa', p(*PT[0]), (1, -.1, 0), 7.2 * K); noz('asa', p(*PT[6]), D(PT[5], PT[7]), 5.8 * K); noz('asa', p(100, 1127, 211), D((104, 1132, 202), (96, 1121, 218)), 5 * K, 2)
# ---- alcas de bambu na beira da barriga e encaixes
AL_ = [(38, 160), (46, 174), (54, 190), (70, 200), (84, 212), (86, 226), (68, 243), (44, 258), (20, 271)]
def fora(a, Y, s): x, X, Y = pele(min(a, float(np.interp(Y, YS, LW)) * .97), Y, s); return a, X, Y
friso(m, 'corpo', [p(*fora(a, Y, 2.4)) for a, Y in suave(np.array(AL_, float), 2)], 3. * K, ouro, True, 8)
def caixa(a, Y, h, giro):
    x, X, Y = fora(a, Y, 5.6); c = np.array(p(x, X, Y)); w = min(.9, a / 95.); u = uni(V(np.cos(giro), np.sin(giro), -w * .7)); v = uni(V(-np.sin(giro), np.cos(giro), 0)); q = lambda t: (t.cor(LJ), t.cor(LJE, (t.c > .995) | (np.hypot(t.c - .5, t.r - .5) < .17)), t.img)[-1]
    chapa(m, 'corpo', [[c + (u * i + v * j) * h * K for i in (-1, 0, 1)] for j in (1, 0, -1)], 5 * K, q, (0, 0, 1), True, 2.5)
for a, Y, h, g in ((54, 190, 5.6, 0), (87, 224, 5.6, -.8), (68, 243, 5.6, -.2), (22, 270, 5., .5)): caixa(a, Y, h, g)
# ---- no trancado
def laco(c, r1, r2, giro, on, cor, r=2.7):
    k, s = np.cos(giro), np.sin(giro); P = [(c[0] + r1 * np.cos(g) * k - r2 * np.sin(g) * s, c[1] - 0 + on * np.sin(3 * g + giro) * 1.6, c[2] + r1 * np.cos(g) * s + r2 * np.sin(g) * k) for g in np.linspace(0, 2 * np.pi, 15)[:-1]]; friso(m, 'corpo', [p(*q) for q in P], r * K, cor, False, 6, True)
laco((0, 1086, 275), 15, 8, .75, 1, coral); laco((0, 1086, 275), 15, 8, -.75, -1, verde); laco((0, 1085, 274), 12, 13, 0, 1, ouro)
elip(m, 'corpo', p(0, 1090, 275), (10 * K, 9 * K, 5 * K), lar, False, 10)
for a in (0,): friso(m, 'corpo', [p(12, 1088, 283), p(9, 1093, 292), p(4, 1098, 301)], 3 * K, ouro, True, 7); friso(m, 'corpo', [p(0, 1087, 280), p(0, 1093, 292), p(0, 1099, 302)], 3.4 * K, coral, False, 7)
noz('cauda1', p(0, 1100, 306), (0, 1, .03), 9.5 * K, 2, par=False)
# ---- tranca de tres cabos e leque
EX = suave(np.array([(0, 1100, 308), (0, 1099, 330), (0, 1102, 350), (0, 1109, 370), (0, 1115, 388)], float), 6); NE = len(EX) - 1
for j, cor in enumerate((coral, creme, verde)):
    P = [p(5. * np.cos(g), X + 4.6 * np.sin(g), Y) for i, (_, X, Y) in enumerate(EX) for g in [2 * np.pi * (j / 3 + 1.5 * i / NE)]]; friso(m, 'cauda1', P[:13], 4.7 * K, cor, False, 7); friso(m, 'cauda2', P[12:], 4.7 * K, cor, False, 7)
noz('cauda3', p(0, 1115, 389), (0, 1, -.2), 9. * K, 1, lar, False); noz('cauda3', p(0, 1116, 395), (0, 1, -.2), 8.4 * K, 1, ouro, False)
def leque_(t):
    c, r = abs(t.c - .5) * 2, t.r; t.cor(CR); t.cor(CO, (c > .74) | (r > .80 + .06 * np.cos(c * 14))); t.cor(VD, (r > .1) & (r < .84) & (abs(c - .16 - .34 * r) < .10 * np.sin(np.pi * np.clip((r - .1) / .74, 0, 1)))); t.cor(CRE, abs((c * 5 + .5) % 1 - .5) < .05); t.cor(COE, t.c > .995); return t.img
LQ = [];
for r in (0, .3, .62, .88, 1):
    L = []
    for j, g in enumerate(np.linspace(-1, 1, 17)):
        th = g * 1.65; bico = (4 if j % 4 == 0 else -4 if j % 4 == 2 else 0) * (r > .9); w = 4 + 52 * r ** 1.1; L.append((w * np.sin(th) * (1 + .04 * (j % 2)), 1117 + 6 * r - (3 + 34 * r) * np.cos(th) * (1 + .10 * (j % 2)) + 14 * r, 396 + (74 - 26 * abs(g) ** 2) * r + bico))
    LQ.append([p(*q) for q in L])
chapa(m, 'cauda3', LQ, 2.4 * K, leque_, (0, 0, 1), False, 2.)
# ---- movimento: abre, gira e bate com as pontas
anima_voa(m, .10, bate=17., golpe='giro', mexe={'lobo': (3, 0, 5)})
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 20, 9.6 * K, 6.2 * K; OC, NO = rv.pousa(m, cara, 19 * K, R.p(0, 0, 162.5)[1], .02); print('olho', OC, NO); NO = uni(NO * V(.7, .3, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '8c70e0', '7c6cd0', '1c1430', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('alvorraia', OC, NO, KO, iris=[[190, 160, 255], [130, 96, 224], [66, 44, 140]], longe=5.0); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 12, .006)
CARAS = rv.caras(dict(abre=1.4, bravo=.8, pupila=.6, boca=0, sorriso=0), bravo=dict(bravo=1.2), dormindo=dict(arco=.3))
for c_ in CARAS.values(): c_['boca'] = 0      # sem boca
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
