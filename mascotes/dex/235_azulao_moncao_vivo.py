"""235 Azulao Moncao, crianca: besouro de seis patas sob uma cupula de pano azul com nuvens creme, varetas douradas na crista e na beira, saia verde-agua plissada por dentro, mascara creme de olhos de gema, antenas de vareta com folha, arreio com bolas azuis e duas fitas atras. A arte mostra a boca aberta entre as presas, por isso tem mandibula, pequena.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=789)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from vivo import *
from canino_vivo import corpo
from voo import poli, molde
import rosto_vivo as rv
_AZ, _CR, _OU, _VD, _CA = ('1258ea', '0b389c'), ('fbeddb', 'dcc0a2'), ('f0b440', 'b0762a'), ('b4dccf', '7fb3a4'), ('4c4a84', '2c2a56')
azul, creme, ouro, verd, cas = (dupla(*c) for c in (_AZ, _CR, _OU, _VD, _CA)); AZ, AZE, CR, CRE, OU, OUE, VD, VDE, CA, CAE, TINTA, BOCA, GOELA, LING = map(c1, (*_AZ, *_CR, *_OU, *_VD, *_CA, '10122a', '8c2c40', '3c0e22', 'f08c94'))
R = Regua(.0026, 1095, 392); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Azulao Moncao', (1024, 1024), 15000, min_tri=300)
def traco(u, v, pts, n=5):      # redemoinho: curva de largura variavel; pts = (u, v, meia largura)
    Q = suave(np.array(pts, float), n); d = np.zeros(np.shape(u), bool)
    for a, b in zip(Q, Q[1:]):
        e = b[:2] - a[:2]; k = np.clip(((u - a[0]) * e[0] + (v - a[1]) * e[1]) / (e @ e + 1e-9), 0, 1); d |= np.hypot(u - a[0] - k * e[0], v - a[1] - k * e[1]) < a[2] + k * (b[2] - a[2])
    return d
# ---- seis patas: (a, X, Y, raio) do corpo ate a ponta
FR = [(30, 1026, 322, 8), (38, 1020, 315, 9), (45, 1014, 311, 12), (51, 1009, 322, 15), (56, 1003, 338, 12.5), (59, 994, 357, 8), (61, 989, 371, 8), (66, 981, 383, 6), (74, 972, 392, 0)]
ME = [(42, 1070, 322, 8), (56, 1069, 313, 9), (72, 1067, 308, 12), (84, 1066, 320, 15), (93, 1065, 337, 12.5), (101, 1063, 357, 8), (105, 1062, 371, 8), (113, 1060, 383, 6), (124, 1057, 392, 0)]
TR = [(38, 1112, 322, 8), (48, 1117, 313, 9), (58, 1121, 309, 12), (66, 1125, 320, 15), (73, 1129, 337, 12.5), (79, 1134, 357, 8), (82, 1137, 371, 8), (88, 1142, 383, 6), (96, 1149, 392, 0)]
quadrupede(m, p(0, 1110, 305), p(0, 1060, 300), p(0, 1012, 290), *[p(*L[i][:3]) for L in (FR, TR) for i in (0, 3, 6)])
for o, pai, i in (('meia', 'quadril', 0), ('meia2', 'meia', 3), ('meia3', 'meia2', 6)): m.osso(o, pai, p(*ME[i][:3]), True)
m.osso('antena', 'cabeca', p(22, 983, 267), True); m.osso('fita', 'quadril', p(6, 1184, 326), True)
def gancho(ossos, L, n=10):
    Q = suave(np.array([(*p(*q[:3]), q[3] * K) for q in L]), 2); Q[:, 3] = np.maximum(Q[:, 3], 0); C = Q[:, :3]; T = uni(np.gradient(C, axis=0)); w = uni(np.cross(V(0, 1, 0), C[6] - C[0])); G = []; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; s /= s[-1]
    for c, t, r in zip(C, T, Q[:, 3]): l = uni(w - t * (w @ t)); f = np.cross(t, l); G.append([c + (l * np.sin(g) + f * np.cos(g)) * r for g in np.linspace(0, 2 * np.pi, n + 1)])
    a, b = degrau(s, s[4], s[7]), degrau(s, s[10], s[13]); W = np.stack([1 - a, a - b, b], -1); q3 = L[3]
    def f(t):
        X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; u, v = (t.u * 2 % 1) * 40, Y; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.55); s_ = (Y > 316) & (Y < 366) & (a > q3[0] - 14)
        t.cor(AZ, s_ & (Y > 340 + 10 * np.sin(t.u * 4 * np.pi)) & (Y < 357)); t.cor(AZ, s_ & traco(u, v, [(4, 344, 4), (6, 330, 4), (15, 321, 4), (25, 324, 3.4), (28, 332, 2.4), (22, 336, .8)])); t.cor(CA, Y > 373); t.cor(CAE, (Y > 373) & (t.n[..., 1] < -.1)); return t.img
    couro(m, [o + '_E' for o in ossos], np.array(G), np.repeat(np.clip(W, 0, 1)[:, None], n + 1, 1), f, 2.2, tuple(C[7]))
    for o, i, r, h in ((ossos[1], 6, 16.2, 3.4), (ossos[2], 11, 10.6, 4.2)):      # aneis dourados: joelho e tornozelo
        e = T[i] if i > 6 else uni(T[i] * .7 + V(0, -.7, 0)); c = C[i]; m.tubo(o, [(*(c + e * h * K * d), r * k * K, r * k * K) for d, k in ((-1, .80), (-.55, 1), (.55, 1), (1, .80))], ouro, 10, tuple(uni(np.cross(e, V(1, 0, 0)))), True, dens=.8, tang=[tuple(e)] * 4)
gancho(('braco', 'antebraco', 'mao'), FR); gancho(('meia', 'meia2', 'meia3'), ME); gancho(('coxa', 'canela', 'pe'), TR)
# ---- corpo azul de manchas creme
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AZ); t.cor(AZE, (t.n[..., 1] < -.45) | (Y < 282))
    for P in ([(1052, 292), (1074, 283), (1080, 303), (1062, 308)], [(1092, 296), (1112, 288), (1116, 312), (1098, 316)], [(1136, 300), (1152, 294), (1154, 314), (1140, 316)]): t.cor(CR, poli(X, Y, P) & (a > 20))
    return t.img
corpo(m, R, [(1192, 306, 1192, 306, 0), (1180, 286, 1180, 325, 26 * K), (1150, 268, 1150, 336, 46 * K), (1110, 260, 1110, 342, 54 * K), (1070, 260, 1070, 342, 54 * K), (1035, 264, 1035, 337, 47 * K), (1010, 276, 1010, 325, 34 * K), (1002, 300, 1002, 300, 0)], (2.4, 3.6), (90, 91), pele, 1.6)
# ---- cupula: crista no meio e beira em volta
Cr = [(1004, 244), (1016, 230), (1034, 210), (1062, 184), (1090, 167), (1120, 158), (1147, 156), (1152, 170), (1166, 171), (1186, 190), (1206, 214), (1222, 238), (1237, 261)]
Be = [(0, 1003, 247), (30, 1012, 253), (62, 1024, 260), (92, 1039, 268), (117, 1062, 262), (131, 1094, 257), (134, 1126, 258), (127, 1162, 263), (112, 1192, 271), (98, 1206, 276), (92, 1211, 263), (56, 1229, 262), (0, 1238, 263)]
TH = np.radians([0, 13, 27, 41, 55, 69, 81, 90])
def cupo(i, g): (Xc, Yc), (a, Xb, Yb) = Cr[i], Be[i]; a = 26 if i == len(Cr) - 1 else a; q = 1 - np.cos(g); return p(a * np.sin(g) ** 1.12 if g else 0, Xc * (1 - q) + Xb * q, Yc * (1 - q) + Yb * q)
N1 = [(1073, 230), (1075, 214), (1090, 205), (1112, 205), (1117, 194), (1135, 186), (1156, 187), (1180, 199), (1200, 212), (1211, 222), (1198, 228), (1182, 223), (1166, 231), (1152, 230), (1142, 235), (1136, 246), (1120, 251), (1104, 247), (1112, 240), (1096, 242), (1084, 238)]
def pano(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AZ); 
    q = poli(X, Y, N1) & (a > 42); t.cor(CR, q); t.cor(AZ, q & traco(X, Y, [(1121, 246, 2.4), (1119, 230, 3), (1107, 221, 3), (1096, 224, 2.4), (1095, 232, 1.8), (1101, 234, .8)])); t.cor(AZ, q & traco(X, Y, [(1143, 236, 2.4), (1136, 221, 3), (1140, 209, 3), (1150, 206, 2.4), (1157, 212, 1.8), (1152, 218, .8)]))
    f = X < 1072; t.cor(CR, f & traco(a, Y, [(108, 238, 1), (98, 233, 6), (86, 226, 9), (76, 213, 9), (64, 203, 8), (50, 203, 6.5), (42, 212, 5), (46, 222, 4), (55, 222, 2.6), (56, 216, 1)])); return t.img
GC = chapa(m, 'tronco', [[(V(*cupo(i, abs(g))) * V(np.sign(g) or 1, 1, 1)) for g in np.r_[-TH[:0:-1], TH]] for i in range(len(Cr))], 3.6 * K, pano, (0, 1, 0), False, 1.7)      # inteira: sem emenda na crista
forro(m, 'tronco', GC, (0, 1, 0), 5 * K, lambda t: (t.cor(VD), t.cor(VDE, t.r < .5), t.img)[-1], False)
# saia verde-agua plissada, por dentro da beira
def saia(t): t.cor(VD); t.cor(VDE, (t.c * 7 % 1 < .16) | (t.r < .16) | (t.c > .995)); return t.img
S0 = [(86, 1042, 264), (104, 1062, 259), (118, 1094, 255), (121, 1126, 256), (113, 1160, 261), (98, 1190, 269), (72, 1206, 270)]; S1 = [(80, 1044, 270), (94, 1062, 285), (102, 1092, 297), (103, 1126, 300), (95, 1158, 294), (78, 1186, 304), (48, 1196, 306)]
S0, S1 = suave(np.array(S0, float), 2), suave(np.array(S1, float), 2); chapa(m, 'tronco', [[p(*(a * (1 - f) + b * f + V(5, 0, 0) * np.sin(np.pi * f))) for a, b in zip(S0, S1)] for f in (0, .5, 1)], 3 * K, saia, (1, 0, 0), True, 1.5)
# ---- varetas da crista e da beira
friso(m, 'tronco', [p(0, X, Y - 3) for X, Y in suave(np.array([(1006, 243), (1034, 208), (1062, 182), (1090, 165), (1120, 156), (1153, 152)], float), 2)], 5.2 * K, ouro, False, 8)
BR = suave(np.array(Be[:10], float), 2); friso(m, 'tronco', [p(a + 1, X, Y + .5) for a, X, Y in BR], 4.4 * K, ouro, True, 7); friso(m, 'tronco', [p(*q) for q in suave(np.array(Be[10:], float), 2)], 4. * K, ouro, True, 7); friso(m, 'tronco', [p(98, 1206, 276), p(95, 1210, 263)], 4. * K, ouro, True, 7)
def bola(t): t.cor(AZ); t.cor(AZE, t.n[..., 1] < -.35); return t.img
elip(m, 'tronco', p(0, 1004, 244), (11.5 * K, 11.5 * K, 10 * K), bola, False, 12)
# ---- arreio
fz = lambda o, L, r=2.9, par=True, n=2: friso(m, o, [p(*q) for q in suave(np.array(L, float), n)], r * K, ouro, par, 7)
fz('tronco', [(6, 1007, 252), (30, 1016, 270), (47, 1026, 298)]); fz('tronco', [(47, 1026, 298), (51, 1040, 282), (52, 1052, 264)]); fz('tronco', [(47, 1026, 298), (53, 1046, 300), (56, 1064, 294)]); fz('tronco', [(47, 1026, 298), (38, 1014, 318), (20, 1006, 332), (2, 1003, 341)])
fz('tronco', [(47, 1026, 299), (51, 1034, 318), (40, 1040, 336)]); fz('tronco', [(52, 1088, 268), (57, 1088, 300), (46, 1088, 331), (30, 1088, 341)]); fz('quadril', [(48, 1130, 268), (54, 1130, 300), (43, 1130, 330), (28, 1130, 339)])
elip(m, 'tronco', p(48, 1025, 298), (7.4 * K, 7.4 * K, 7.4 * K), bola, True, 10); elip(m, 'tronco', p(0, 1002, 341), (7.4 * K, 6.6 * K, 7 * K), bola, False, 10); elip(m, 'quadril', p(0, 1183, 324), (10 * K, 9.6 * K, 10 * K), bola, False, 11)
# ---- fitas de tras, cada uma de um lado
def rabo(o, L):
    Q = suave(np.array(L, float), 3); P = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); s = np.sign(L[-1][0]); E = uni(np.cross(T, V(1, .2, .35 * s)))
    f = lambda t: (t.cor(AZ), t.cor(AZE, t.c > .55), t.cor(CR, t.r > .70), t.cor(CRE, (t.r > .70) & (t.c > .55)), t.img)[-1]
    chapa(m, o, [[P[k] + E[k] * Q[k, 3] * K * h + V(1, 0, 0) * (1 - h * h) * 2 * K for h in (-1, 0, 1)] for k in range(len(Q))], 2.6 * K, f, (1, .2, 0), False, 1.7)
rabo('fita_E', [(5, 1188, 326, 4), (9, 1206, 331, 9), (13, 1224, 344, 13), (15, 1226, 362, 13), (17, 1236, 376, 11), (18, 1243, 390, 1)]); rabo('fita_D', [(-5, 1187, 330, 4), (-9, 1194, 342, 9), (-13, 1198, 356, 12), (-15, 1198, 368, 12), (-17, 1207, 380, 10), (-18, 1214, 391, 1)])
# ---- cabeca: mascara creme com mandibula pequena
LB = y_(311.5); Kr = rv.Cranio([rv.massa((0, y_(286), z_(993)), (46 * K, 35 * K, 31 * K, 30 * K, 27 * K), 2.3), rv.massa((0, y_(306), z_(974)), (23 * K, 13 * K, 14 * K, 20 * K, 26 * K), 2.4)], y_(306), LB, z_(969), ceu=4 * K, solda=7)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1004; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.55) | (X > 1004)); t.cor(AZ, (a < (299 - Y) * .52) & (Y > 256) & f); t.cor(AZ, (Y < 268 - .30 * a) & (a > 0) & (X < 1010)); t.cor(CR, f & (abs(a - (299 - Y) * .52 - 5.5) < 5) & (Y < 290) & (Y > 252))
    t.cor(TINTA, (X < 995) & poli(a, Y, [(13, 303), (19, 287), (32, 274), (48, 272), (48, 298), (34, 309), (22, 308)]) & (Y > 274 + .55 * np.maximum(0, X - 978)) & (Y < 309 - .8 * np.maximum(0, X - 980))); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 962)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1019, 1015, 1008, 1000, 991, 983, 976, 970, 965, 961, 958, 955.5)], 3.); m.pecas[-1]['P'][0] = p(0, 1020, 287); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 972, 312))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 7 * K) & (R.X(t.z) < 966)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (970, 966, 962, 959, 956.5)], 2., fundo=4 * K)
# presas facetadas ao lado da boca
PR = np.array([(20, 964, 299, 4), (21, 957, 304, 8), (20, 954, 313, 8.4), (16, 954, 322, 5.5), (12, 956, 331, 0)], float); PP = np.array([p(*q[:3]) for q in PR]); PT = uni(np.gradient(PP, axis=0)); m.tubo('cabeca', [(*q, r * K, r * .8 * K) for q, r in zip(PP, PR[:, 3])], creme, 7, (0, 0, 1), True, 1.6, tang=list(PT), livre=True, tampa=False)
# ---- antenas: bola, vareta e folha
elip(m, 'antena', p(22, 981, 266), (7.4 * K, 7.4 * K, 7.4 * K), bola, True, 10); AN = [(22, 981, 262), (25, 979, 250), (32, 973, 241), (43, 965, 236), (52, 959, 236)]; friso(m, 'antena', [p(*q) for q in suave(np.array(AN, float), 2)], 3.4 * K, ouro, True, 7)
def folha_a(t): t.cor(CR); t.cor(AZ, (t.r > .42) & (t.c < .55)); t.cor(CRE, t.c > .995); return t.img
FO = suave(np.array([(50, 960, 236, 3), (59, 954, 238, 7), (69, 947, 246, 7), (77, 941, 258, .5)], float), 2); FP = np.array([p(*q[:3]) for q in FO]); FT_ = uni(np.gradient(FP, axis=0)); FE = uni(np.cross(FT_, V(.35, .1, 1))); chapa(m, 'antena', [[q + e * w * K * h + V(0, 0, 1.6 * K) * (1 - h * h) for h in (-1, 0, 1)] for q, e, w in zip(FP, FE, FO[:, 3])], 3 * K, folha_a, (0, .3, 1), True, 2.)
# ---- movimento: abre as patas e bate a cupula para a frente, como guarda-chuva
def cobre(Z, pn, P):
    arma = {**P((.05, 0, .10, 0), None, (.05, 0, .05, 0)), 'pos': (0, 0, -.04), 'baixa': .30, 'quadril': (-8, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (-6, 0, 0)}; alto = {**P((.05, .30, .30, 10), None, (.05, 0, -.05, 0)), 'baixa': .02, 'leva': .05, 'quadril': (-20, 0, 0), 'tronco': (-8, 0, 0), 'cabeca': (-10, 0, 0)}
    bate = {**P((.12, 0, .38, 0), None, (.05, 0, -.10, 0)), 'leva': .13, 'baixa': .30, 'quadril': (15, 0, 0), 'tronco': (12, 0, 0), 'cabeca': (6, 0, 0)}
    return cena((0, Z), (.20, arma), (.32, alto, 'bate'), (.38, {**alto, 'quadril': (-22, 0, 0)}), (.47, bate, 'cai'), (.55, {**bate, 'baixa': .22, 'tronco': (6, 0, 0)}, 'bate'), (.64, bate), (1, Z))
tripe = marcha4(.50, (.22, .22), .56, 0, 0, 6, .0, (.0, .5, .0, .5), (.08, .03), (0, 0), (4, 3), (3, 2), (0, 4))
anima_quadrupede(m, 14, nuca=.4, queda='barriga', deitado={**par('meia', 0, 0, 40), **par('braco', -6, 0, 42), **par('antebraco', 0), **par('mao', 0), **par('coxa', 6, 0, 42)}, mexe={'antena': (4, 0, 3)}, cenas=dict(ataque=cobre, andar=tripe), tempos=dict(ataque=1.3, andar=.7))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 24, 16.5 * K, 12.5 * K; OC, NO = rv.pousa(m, cara, 32.5 * K, y_(291), 8 * K); print('olho', OC, NO); NO = uni(NO * V(1.1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '18c4b4', 'dcc0a2', '10122a', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('azulao_moncao', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(15 * K, 4), fim=round(z_(968), 4), k=.08, teto=round(LB + 4 * K, 4), pintada=0), iris=[[150, 250, 236], [24, 200, 184], [8, 128, 128]], longe=4.6); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14, .004)
CARAS = rv.caras(dict(abre=1.5, bravo=.6, pupila=.05, sorriso=0, boca=.15), feliz=dict(boca=.5, sorriso=0, arco=.4), animado=dict(boca=.9, sorriso=0, bravo=.3), bravo=dict(boca=1., sorriso=0, bravo=1.2), piscadinha=dict(sorriso=0, arco=.4), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
