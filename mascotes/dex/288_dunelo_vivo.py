"""288 Dunelo, crianca: camelinho enfaixado em tiras creme sobre retalho azul e coral, topete macio, orelha caida, corcova de tenda armada em bambu, fivela trancada no peito, argolas nas patas e rabo de corda com bandeirola. A boca e so um traco.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=785)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from vivo import *
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from voo import poli, molde
import rosto_vivo as rv
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
def anel_(o, a, b, r, cor, n=10, w=2.2, par=True): a, b = V(*p(*a)), V(*p(*b)); e = uni(b - a); m.tubo(o, [(*(a + e * h * K), q * K, q * K) for h, q in ((-w, r - 1.4), (-w * .5, r), (w * .5, r), (w, r - 1.4))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
def risco(u, v, L):
    """Traco de largura variavel: L = (u, v, meia largura)."""
    q = np.zeros(u.shape, bool)
    for (a, b, w), (c, d, z) in zip(L, L[1:]): s = np.clip(((u - a) * (c - a) + (v - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2 + 1e-9), 0, 1); q |= np.hypot(u - a - s * (c - a), v - b - s * (d - b)) < w + s * (z - w)
    return q
def tranca(o, Q, r, cores, n):
    """Rabo de corda: um fio por dentro e gomos inclinados que alternam de lado."""
    P = np.array([p(*q) for q in Q]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Tg = uni(np.gradient(P, axis=0)); h_ = s[-1] / n / K * .95; fio(m, o, [tuple(q) for q in P[::2]], r * .7 * K, cores[0], False, 6)
    for i in range(n):
        f = s[-1] * (i + .5) / n; c = np.array([np.interp(f, s, P[:, k]) for k in range(3)]); tg = uni(np.array([np.interp(f, s, Tg[:, k]) for k in range(3)])); e = 1 if i % 2 else -1; up = uni(np.cross(tg, V(1, 0, 0))); d = uni(tg + V(e * .55, 0, 0) + up * .25 * e); m.tubo(o, [(*(c + V(e * r * .33 * K, 0, 0) + d * h * h_ * K), q * r * K, q * r * K) for h, q in ((-1, 0), (-.55, .78), (0, 1), (.55, .78), (1, 0))], cores[i % 2], 7, (0, 1, 0), livre=True, tampa=False, tang=[tuple(d)] * 5)
def patao(osso, a, X0, X1, topo, w, cor, dedo, D=(-1, 0, 1)):
    """Pata grossa: calcanhar em X0, ponta em X1, dedos redondos de outra cor."""
    H = (0, 1, 0); L = X0 - X1; h = R.Y0 - topo; q = lambda a, f, y: p(a, X0 - L * f, R.Y0 - y); m.tubo(osso, [(*q(a, 0, h * .46), w * .68 * K, h * .44 * K), (*q(a, .24, h * .53), w * .93 * K, h * .53 * K), (*q(a, .54, h * .50), w * .96 * K, h * .50 * K), (*q(a, .76, h * .40), w * .85 * K, h * .38 * K)], cor, 12, H, True)
    for d in D: elip(m, osso, q(a + d * w * 1.28 / len(D) * 1.5, .74 - .04 * abs(d), h * .45), (w * 1.13 / len(D) * K, h * .45 * K, L * .27 * K), dedo, True, 10)
SV = lambda L, n=2: suave(np.array(L, float), n)
_CR, _CO, _AZ, _BA = ('fce6c9', 'dab692'), ('de5c3c', 'a83c2c'), ('4a4088', '322a62'), ('f29a50', 'b8622e')
creme, coral, azul, bambu = (dupla(*c) for c in (_CR, _CO, _AZ, _BA)); CR, CRE, CO, COE, AZ, AZE, BA, BAE, TINTA, LIN = map(c1, (*_CR, *_CO, *_AZ, *_BA, '1c1420', '8a5a44'))
R = Regua(.0027, 1085, 519); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Dunelo', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1175, 325), p(0, 1085, 325), p(0, 1005, 290), p(48, 1026, 338), p(55, 1018, 410), p(56, 1006, 478), p(46, 1180, 338), p(51, 1190, 412), p(52, 1188, 478))
m.osso('orelha', 'cabeca', p(38, 1024, 140), True); m.osso('cauda1', 'quadril', p(0, 1206, 330)); m.osso('cauda2', 'cauda1', p(0, 1256, 288))
def retalho(t, X, Y, k=1.):      # tiras de pano por baixo: azul e coral em cantos vivos
    a = np.floor((X + .42 * Y + 9 * np.sin(Y / 23)) / (47 * k)); b = np.floor((Y - .55 * X + 12) / (64 * k)); f = (a + b) % 2 < .5; s = t.n[..., 1] < -.35; t.cor(AZ); t.cor(AZE, s); t.cor(CO, f); t.cor(COE, f & s)
def faixa(t, q): t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.4))
# ---- corpo
CP = [(1212, 312, 1212, 312, 0), (1205, 288, 1206, 346, 34), (1185, 272, 1188, 374, 52), (1150, 267, 1150, 384, 60), (1110, 268, 1108, 390, 64), (1070, 268, 1066, 391, 65), (1030, 268, 1022, 388, 63), (990, 274, 985, 378, 54), (962, 288, 966, 350, 38), (946, 318, 946, 318, 0)]
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; retalho(t, X, Y); faixa(t, risco(X, Y, [(1212, 330, 13), (1160, 356, 14), (1096, 392, 17)]) | risco(X, Y, [(1096, 300, 20), (1080, 340, 22), (1050, 392, 24)]) | (X < 1000) & (Y > 340) | (t.n[..., 1] < -.75)); t.cor(CRE, (t.n[..., 1] < -.4) & ((X < 1000) | (t.n[..., 1] < -.75))); return t.img
corpo(m, R, [(*q[:4], q[4] * K) for q in CP], (2.2, 4.), (90, 91), pele, 1.8)
def lado(X, Y, f=0.):      # meia largura do corpo nesse ponto do perfil
    C = np.array(CP[::-1]); yt, yb, w = (np.interp(X, C[:, 0], C[:, i]) for i in (1, 3, 4)); v = np.clip((Y - (yt + yb) / 2) / ((yb - yt) / 2), -1, 1); return w * (1 - v * v) ** .45 + f
# ---- pescoco com duas faixas cruzadas
NX = lambda Y: np.interp(Y, (185, 205, 225, 245, 270, 295, 322), (1004, 1000, 990, 985, 984, 985, 988)); NA = lambda Y: np.interp(Y, (185, 205, 225, 245, 270, 295, 322), (32, 34, 37, 41, 45, 47, 47)); NB = lambda Y: np.interp(Y, (185, 205, 225, 245, 270, 295, 322), (32, 35, 39, 42, 44, 44, 43))
def pesc(t): X, Y = R.X(t.z), R.Y(t.y); retalho(t, X * .8, Y, .8); return t.img
m.tubo('cabeca', [(*p(0, NX(Y), Y), NA(Y) * K, NB(Y) * K) for Y in (322, 295, 270, 245, 225, 205, 185)], pesc, 14, livre=True, tampa=False, dens=1.8)
def volta(o, fY, w, folga, n=19, esp=3.):
    L = []
    for r in (-1, 0, 1):
        l = []
        for g in np.linspace(-np.pi, np.pi, n):
            a, d = np.sin(g), np.cos(g); Y = fY(a, d) + r * w; l.append(p((NA(Y) + folga - .8 * abs(r)) * a, NX(Y) - (NB(Y) + folga - .8 * abs(r)) * d, Y))
        L.append(l)
    chapa(m, o, L, esp * K, lambda t: (t.cor(CR), t.cor(CRE, t.r > .80), t.img)[-1], (0, 0, 1), False, 1.2)
volta('cabeca', lambda a, d: 236 + 17 * a + 15 * d, 13, .6); volta('cabeca', lambda a, d: 240 - 17 * a + 16 * d, 13, 3.)
# ---- gola larga em V, no tronco, ate a fivela
def gola(sg, folga):
    L = []
    for r in (-1, -.33, .33, 1):
        l = []
        for f in np.linspace(0, 1, 8): a, X, Y = SV([(sg * 4, 937, 322), (sg * 26, 941, 300), (sg * 48, 960, 278), (sg * 57, 992, 262), (sg * 46, 1024, 254), (sg * 0.01, 1040, 252)], 4)[int(round(f * 20))]; l.append(p(a * (1 + folga * .012), X - folga * .4, Y + r * 14))
        L.append(l)
    chapa(m, 'tronco', L, 3.4 * K, lambda t: (t.cor(CR), t.cor(CRE, abs(t.r - .5) > .44), t.img)[-1], (sg * .7, .2, .7), False, 1.2)
gola(1, 0); gola(-1, 2)
# ---- faixa grande: da fivela ate o rabo, por cima do ombro
FX = SV([(6, 938, 336), (34, 948, 344), (62, 976, 344), (79, 1016, 330), (76, 1056, 308), (67, 1100, 293), (60, 1146, 287), (50, 1184, 296), (26, 1206, 314), (.01, 1213, 326)], 2)
chapa(m, 'tronco', [[p(max(a, lado(X, Y + r * 14, 3.) if 990 < X < 1196 else a) - 1.2 * abs(r), X, Y + r * 14) for a, X, Y in FX[:13]] for r in (-1, 0, 1)], 3.4 * K, lambda t: (t.cor(CR), t.cor(CRE, t.r > .84), t.img)[-1], (1, .1, .2), True, 1.4)
chapa(m, 'quadril', [[p(max(a, lado(X, Y + r * 14, 3.) if 990 < X < 1196 else a) - 1.2 * abs(r), X + (2 if X > 1200 else 0), Y + r * 14) for a, X, Y in FX[12:]] for r in (-1, 0, 1)], 3.4 * K, lambda t: (t.cor(CR), t.cor(CRE, t.r > .84), t.img)[-1], (1, .1, -.6), True, 1.4)
# ---- fivela trancada
for d, s in ((-1, 0), (1, 1)):
    c = (d * 9, 326 + d * 8); Q = [(c[0] + 17 * np.sign(np.cos(g)) * abs(np.cos(g)) ** .55, c[1] + 17 * np.sign(np.sin(g)) * abs(np.sin(g)) ** .55) for g in np.arange(12) * np.pi / 6 + .26]; friso(m, 'tronco', [p(a, 928 + .010 * a * a - (3 if (i // 3) % 2 == s else 0), Y) for i, (a, Y) in enumerate(Q)], 5.6 * K, creme, False, 6, True)
m.tubo('tronco', [(*p(0, X, Y), 14 * K, 4 * K) for X, Y in ((940, 300), (930, 326), (940, 362))], creme, 8, (0, 0, 1), livre=True)
# ---- pernas enfaixadas, argolas e patas
def per(t):
    X, Y = R.X(t.z), R.Y(t.y); retalho(t, X, Y, .8); u = (t.u * 2 * np.pi); h = Y + 10 * np.sin(u) ; q = (h > 384) & (h < 410) | (h > 436) & (h < 454); h2 = Y - 12 * np.sin(u); q |= (h2 > 410) & (h2 < 432); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 0] * np.sign(t.x) < -.5)); return t.img
def membro(os_, L, J): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, per, 1.7)
membro(('braco', 'antebraco', 'mao'), [(44, 1028, 318, 20, 30), (50, 1025, 350, 25, 33), (54, 1020, 385, 26, 30), (55, 1016, 414, 25, 27), (56, 1009, 445, 25, 27), (56, 1005, 470, 26, 28), (56, 1002, 498, 26, 28)], (410, 476))
membro(('coxa', 'canela', 'pe'), [(38, 1178, 312, 20, 32), (45, 1178, 345, 26, 37), (50, 1184, 380, 27, 32), (52, 1190, 412, 25, 28), (52, 1190, 445, 25, 27), (52, 1188, 470, 26, 28), (52, 1186, 498, 26, 28)], (412, 476))
patao('mao', 56, 1033, 944, 478, 38, azul, creme); patao('pe', 52, 1226, 1136, 478, 38, azul, creme)
def arg(t): t.cor(BA); t.cor(BAE, t.n[..., 1] < -.3); t.cor(CO, abs(t.v - .5) > .30); g = (t.u * 8) % 1; t.cor(CR, ((g - .5) / .13) ** 2 + ((t.v - .5) / .10) ** 2 < 1); return t.img
for o, a, X in (('mao', 56, 1004), ('pe', 52, 1187)): m.tubo(o, [(*p(a, X - s * 2, 474 + d), (33 + e) * K, (34 + e) * K) for d, e, s in ((-12, -5, -1), (-10, 0, -1), (10, 2.4, 1), (12, -4, 1))], arg, 14, (0, 0, 1), True, 2., tang=[(0, -1, 0)] * 4)
# ---- corcova: tenda de bambu
AR = SV([(1044, 272), (1056, 243), (1080, 217), (1106, 202), (1128, 197), (1152, 206), (1174, 228), (1190, 254), (1200, 282)], 1)
def ten(t): X, Y = R.X(t.z), R.Y(t.y); f = X > 1128 - .30 * (Y - 197); t.cor(AZ); t.cor(CO, f); t.cor(COE, f & poli(X, Y, [(1108, 290), (1112, 268), (1146, 240), (1172, 262), (1200, 268), (1200, 300)])); t.cor(AZE, ~f & (Y > 262)); return t.img
chapa(m, 'tronco', [[p(54 * np.sin(np.pi * min(1, (i + .6) / 9.2)) * (.75 * r + .25 * np.sin(r * np.pi / 2)), X + (1120 - X) * .10 * r, Y + 3 + (284 - Y) * r ** 1.12) for i, (X, Y) in enumerate(AR)] for r in (0, .25, .5, .75, 1)], 2 * K, ten, (1, .5, 0), True, 1.8)
fio(m, 'tronco', [p(0, *q) for q in AR], 6.6 * K, bambu, False, 8)
def no_(o, c, r, f=creme, par=False):
    for d in ((-.55, 0, .3), (.5, .15, -.3), (0, -.4, .1)): elip(m, o, p(c[0] + d[0] * r, c[1] + d[1] * r * 1.6, c[2] + d[2] * r), (r * .85 * K, r * .72 * K, r * .8 * K), f, par, 8)
no_('tronco', (0, 1128, 196), 12.5); no_('tronco', (0, 1056, 246), 10.5); no_('tronco', (0, 1192, 262), 9.5)
# ---- rabo de corda e bandeirola
anel_('quadril', (0, 1206, 326), (0, 1214, 332), 13, bambu, 12, 4.5, False); tranca('cauda1', SV([(0, 1210, 330), (0, 1226, 342), (0, 1243, 337), (0, 1253, 314), (0, 1256, 286)], 3), 9, (azul, creme), 9)
gx = lambda X: .45 * (X - 1254); c2 = lambda X, Y: p(gx(X), X, Y); m.tubo('cauda2', [(*c2(X, Y), r * K, r * K) for X, Y, r in ((1236, 278, 4), (1238, 276.6, 6), (1298, 238, 6), (1300, 236.6, 4))], bambu, 9, (0, 1, 0), livre=True); no_('cauda2', (0, 1254, 270), 9.5); elip(m, 'cauda2', c2(1288, 244), (8 * K, 8 * K, 6 * K), creme, False, 8)
def ban(t): t.cor(CO); t.cor(COE, t.c + t.r * .5 < .42); return t.img
G = [[c2(*q) for q in L] for L in ([(1258, 268), (1272, 259), (1286, 250), (1300, 241)], [(1272, 288), (1286, 276), (1299, 266), (1314, 264)], [(1294, 322), (1297, 300), (1303, 286), (1331, 290)])]; FN = uni(V(1, 0, .45)); chapa(m, 'cauda2', G, 2.4 * K, ban, tuple(FN), False, 1.8); forro(m, 'cauda2', np.array(G), tuple(FN), 3.2 * K, ban, False)
# ---- cabeca
HX, HW, HT, HB = (1060, 1055, 1042, 1022, 1000, 980, 960, 945, 932, 921, 916), (0, 21, 36, 43.5, 43, 39.5, 33.5, 29, 26, 17, 0), (161, 142, 127, 119, 118, 124, 138, 147.5, 150, 156, 174), (161, 180, 192, 199, 201, 201, 199, 198, 197, 191, 174)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (Y > 196) & (X < 1000)); s = a > 14
    q = poli(X, Y, [(950, 141), (962, 128), (992, 114), (1010, 122), (1014, 150), (1010, 180), (996, 204), (974, 204), (988, 186), (984, 178), (996, 172), (988, 164), (1000, 152), (996, 138), (980, 132), (966, 138)]); t.cor(CO, q); t.cor(AZ, poli(X, Y, [(958, 138), (970, 122), (980, 118), (976, 131)])); t.cor(AZ, poli(X, Y, [(996, 112), (1016, 112), (1024, 150), (1014, 204), (996, 206), (1010, 180), (1014, 150), (1008, 124)])); t.cor(CRE, (X > 1024) & (Y > 184))
    ln = np.interp(a, [0, 7, 16, 25, 30], [185, 188.5, 187.5, 181, 177]); t.cor(LIN, (abs(Y - ln) < 1.1) & (X < 950) & (a < 28)); t.cor(LIN, (np.hypot((a - 13) / 5, (Y - 164 + .35 * (a - 13)) / 1.6) < 1) & (X < 940)); return t.img
molde(m, 'cabeca', [[p(w * abs(np.sin(q)) ** .9, X, (yt + yb) / 2 - (yb - yt) / 2 * np.cos(q)) for q in np.radians(np.linspace(0, 180, 15))] for X, w, yt, yb in zip(HX, HW, HT, HB)], cara, 3.4); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# topete macio, dobrado para a frente
def top(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.2)); t.cor(CO, poli(X, Y, [(990, 118), (997, 104), (1006, 110), (1012, 118)]) & (abs(t.n[..., 0]) > .35)); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1050, 131, 0, 0), (1042, 122, 17, 10), (1022, 112, 24, 16), (1000, 107, 25.5, 17), (979, 111, 24, 16), (966, 119, 17, 12), (960, 127, 0, 0))], top, 14, (0, 1, 0), livre=True, tampa=False, dens=1.8)
def ore(t): t.cor(CR); t.cor(CRE, t.c > .93); t.cor(CO, (abs(t.c - .48) < .27 * np.sin(np.pi * np.clip((t.r - .12) / .80, 0, 1)) ** .5) & (t.r > .12) & (t.r < .92)); t.cor(COE, (abs(t.c - .36) < .10) & (t.r > .24) & (t.r < .74)); return t.img
E = SV([(36, 1022, 138, 9), (50, 1036, 150, 17), (68, 1056, 174, 17), (90, 1080, 200, .4)], 2); G = lamina(m, 'orelha', [(*p(*q[:3]), q[3] * K) for q in E], 4 * K, ore, (.62, .10, .78), -3 * K, True, 2.2); forro(m, 'orelha', np.array(G), (.62, .10, .78), 6 * K, creme)
def olho_claro(m, osso, OC, NO, A, B, giro, reto, pele_, iris, nome, longe):
    """Olho com branco nos cantos: folha da cor da pele, maior que o olho, e a abertura inteira do desenho (2A por 2B) dentro dela."""
    from vivo import eixos
    LA, AL = eixos(NO, giro); k = B / .084; s = .108 * k / A; f = lambda v: [round(float(x), 5) for x in v]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / A, d @ AL / B; l = np.clip(1 - abs(u) ** 1.75, 0, 1); t.cor(c1(pele_))
        if not rv.LIMPA: w = (abs(v) < .84 * l) & (abs(u) < .92); t.cor(TINTA, abs(v) < l); t.cor(c1('fffaf2'), w); r = np.hypot((u + .15) / .5, v); t.cor(c1('%02x%02x%02x' % tuple(iris[1])), w & (r < 1)); t.cor(TINTA, w & (r < .5))
        return t.img
    amendoa(m, osso, OC + NO * .001, NO, A * 1.32, B * 1.34, giro, pele_, pele_, '1a1420', (-.022, .0015, .0028, .0042, .0050), oval=True); m.pecas[-1]['pinta'] = pinta; rente(m, OC, NO, A * 1.32, B * 1.34, giro, k, reto, .0040, oval=True); LA, AL = eixos(NO, reto)
    MED = rv.medidas(nome, OC, NO, k, iris=iris, longe=longe); MED['olho'] = [f(OC - LA * .005 * k / s + AL * .006 * k), f(NO), f(LA * s), f(AL)]; return pinta, MED
# ---- movimento: bate a pata no chao para sentir se e firme
reta = lambda Z, pn, P: lambda f: {**P(), 'pos': (.010 * pn.H * S(f, 1, .1), 0, 0), 'baixa': .008 - .006 * S(f), 'tronco': (1.2 * S(f), 0, 0), 'cabeca': (-3 * S(f, 1, -.1), 5 * S(f, 1, .3), 0)}
def pisa(Z, pn, P):
    ergue = {**P((0, .34, .16, 14), (.02, 0, 0, 0), (.02, 0, 0, 0)), 'baixa': .05, 'leva': .03, 'quadril': (-9, 0, 3), 'tronco': (-5, 0, 3), 'cabeca': (-10, 0, 0)}; bate = {**P((.03, 0, .22, 0), (.05, 0, 0, 0), (.02, 0, -.06, 0)), 'baixa': .15, 'leva': .05, 'quadril': (6, 0, 0), 'tronco': (5, 0, 0), 'cabeca': (22, 0, 0)}
    return cena((0, Z), (.20, {**P(), 'baixa': .10, 'cabeca': (8, 0, 0)}), (.36, ergue, 'bate'), (.44, ergue), (.52, bate, 'cai'), (.62, {**bate, 'baixa': .11}), (.72, bate), (1, Z))
anima_quadrupede(m, 18, cenas=dict(espera=reta, ataque=pisa), nuca=.6, queda='lado', marcha='passo', mexe={'orelha': (0, 0, 7), 'cauda2': (0, 7, 0)}, tempos=dict(espera=2.6, andar=.95))
rv.separa_forro(m); rv.margem(m)
OC, NO = rv.pousa(m, cara, 32 * K, float(R.p(0, 0, 152)[1]), 6 * K); print('olho', OC / K, NO); NO = uni(NO * V(1, .5, 1) + V(0, 0, .22))
pinta, MED = olho_claro(m, 'cabeca', OC, NO, 16.4 * K, 12.2 * K, 4, 2, _CR[0], [[120, 214, 250], [44, 150, 216], [24, 82, 150]], 'dunelo', 4.6)
CARAS = rv.caras(dict(abre=1., bravo=0, pupila=.85, boca=0, sorriso=0), animado=dict(abre=1.25, pupila=1.), bravo=dict(abre=.95, bravo=.8), assustado=dict(abre=1.5, pupila=.5), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
