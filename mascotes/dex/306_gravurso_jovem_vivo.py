"""306 Gravurso, jovem: urso enorme e baixo de lona dobrada creme, capa em tres abas com ponta de tenda, canga de madeira presa por duas argolas, braceletes de ouro com gancho nas patas da frente, peito e focinho escuros, rabo de corda com pingente em losango. A boca fica fechada em toda a ficha: nao abre.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=776)."""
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
def lado(X, Y, f=0.):      # meia largura do corpo nesse ponto do perfil
    C = np.array(CP[::-1]); yt, yb, w = (np.interp(X, C[:, 0], C[:, i]) for i in (1, 3, 4)); v = np.clip((Y - (yt + yb) / 2) / ((yb - yt) / 2), -1, 1); return w * (1 - v * v) ** .45 + f
def pano_(o, T_, M_, B_, ol, pinta, verso, par=True, esp=4, dens=1.6):
    """Pano em tres curvas: beira de cima, barriga e beira de baixo."""
    T_, M_, B_ = (np.array(q, float) for q in (T_, M_, B_)); G = [[p(*(a * (1 - r) ** 2 + (2 * c - (a + b) / 2) * 2 * r * (1 - r) + b * r * r)) for a, c, b in zip(T_, M_, B_)] for r in (0, .3, .55, .8, 1)]; chapa(m, o, G, esp * K, pinta, ol, par, dens); forro(m, o, np.array(G), ol, (esp + 1) * K, verso, par)
def membro(os_, L, J, pinta, d=1.5): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, pinta, d)
def garras(o, a, X, w, Y, r, cor, D=(-1, 0, 1)):
    for d in D: b, x = a + d * w, X + 2.4 * abs(d); m.tubo(o, [(*p(b, x + 1.7 * r, Y - 3.2 * r), r * K, r * K), (*p(b, x, Y - 2.9 * r), 1.1 * r * K, 1.15 * r * K), (*p(b, x - 1.2 * r, Y - 1.8 * r), .8 * r * K, .9 * r * K), (*p(b, x - 1.6 * r, Y), 0, 0)], cor, 7, (0, 1, 0), True, 1.2, tampa=False)
def orelhao(c, r, d, ol, esp):
    """Orelha redonda de urso: disco grosso com o miolo escuro na frente."""
    c, d = np.array(c, float), np.array(d, float); L = [(*(c + d * r * np.sin(g)), r * max(np.cos(g), .28)) for g in np.radians((-78, -45, -15, 15, 42, 66, 84))]
    def f(t): t.cor(CR); t.cor(CRE, t.r < .10); t.cor(PT, ((t.c - .5) / .33) ** 2 + ((t.r - .44) / .34) ** 2 < 1); return t.img
    G = lamina(m, 'cabeca', [(*p(*q[:3]), q[3] * K) for q in L], esp * K, f, ol, -3 * K, True, 1.8); forro(m, 'cabeca', np.array(G), ol, (esp + 1) * K, creme)
def aro_(o, c, e, r, h, cor, n=12): c, e = V(*c), uni(V(*e)); m.tubo(o, [(*(c + e * d * h * K), r * k * K, r * k * K) for d, k in ((-1.2, .8), (-.8, 1), (.8, 1), (1.2, .8))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), livre=True, tang=[tuple(e)] * 4)
def losango(o, c, lx, lz, h, cor): m.tubo(o, [(*p(c[0], c[1], c[2] - h), .5 * K, .5 * K), (*p(*c), lx * K, lz * K), (*p(c[0], c[1], c[2] + h), .5 * K, .5 * K)], cor, 4, (0, 0, 1), livre=True, dens=1.4, tampa=False)
def elo(o, c, r, g, cor, n=9): fio(m, o, [p(c[0] + r * .7 * np.sin(x), c[1] + r * .7 * np.sin(x), c[2] + r * np.cos(x)) for x in np.linspace(0, 2 * np.pi, n)], g * K, cor, False, 5, True)
_CR, _PT, _VI, _OU = ('f2d8bd', 'c6a488'), ('4e4460', '352d44'), ('74402f', '4e281e'), ('dc9a48', '9c6228')
creme, preto, vinho, ouro = (dupla(*c) for c in (_CR, _PT, _VI, _OU)); CR, CRE, PT, PTE, VI, VIE, OU, OUE, TINTA, LIN = map(c1, (*_CR, *_PT, *_VI, *_OU, '1a1220', '2a2234'))
R = Regua(.0076, 1080, 447); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Gravurso jovem', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1140, 325), p(0, 1055, 320), p(0, 992, 318), p(64, 1038, 312), p(78, 1030, 372), p(78, 1014, 418), p(48, 1142, 332), p(58, 1152, 388), p(58, 1157, 420))
m.osso('cauda1', 'quadril', p(0, 1170, 303)); m.osso('cauda2', 'cauda1', p(0, 1232, 270)); m.osso('fita1', 'cauda2', p(0, 1240, 336))
CP = [(1180, 330, 1180, 330, 0), (1172, 306, 1174, 362, 40), (1150, 284, 1152, 384, 62), (1120, 258, 1116, 392, 74), (1084, 238, 1080, 394, 80), (1050, 246, 1046, 392, 80), (1020, 262, 1016, 388, 70), (996, 282, 994, 382, 52), (980, 306, 980, 366, 34), (970, 336, 970, 336, 0)]
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, abs(Y - 300 - .2 * (X - 1000)) < 1.); q = (Y > 338) & (X > 1000) | (X <= 1010) & (Y > 322); t.cor(PT, q); t.cor(PTE, q & (t.n[..., 1] < -.45)); return t.img
corpo(m, R, [(*q[:4], q[4] * K) for q in CP], (2.2, 3.8), (90, 91), pele, 1.2)
# ---- pernas, patas, braceletes e ganchos
def per(t): t.cor(CR); t.cor(CRE, t.n[..., 0] * np.sign(t.x) < -.5); return t.img
membro(('braco', 'antebraco', 'mao'), [(60, 1040, 288, 24, 36), (72, 1038, 318, 33, 38), (78, 1033, 348, 36, 36), (79, 1027, 374, 34, 33), (78, 1018, 398, 33, 32), (78, 1012, 418, 34, 33), (78, 1010, 430, 34, 33)], (372, 416), per)
membro(('coxa', 'canela', 'pe'), [(44, 1140, 314, 24, 34), (55, 1142, 344, 33, 37), (58, 1147, 372, 30, 32), (59, 1155, 398, 26, 28), (59, 1157, 418, 27, 29), (59, 1156, 430, 27, 29)], (386, 416), per)
patao('mao', 78, 1042, 966, 410, 38, creme, creme); patao('pe', 59, 1188, 1118, 416, 30, creme, creme); garras('mao', 78, 968, 24, 445, 6, preto); garras('pe', 59, 1120, 19, 445, 5, preto)
def bra(t): t.cor(OU); t.cor(OUE, (t.v < .20) | (t.v > .84)); return t.img
m.tubo('antebraco', [(*p(78, X, Y), r * K, (r - 1) * K) for X, Y, r in ((1030, 373, 32), (1030, 373.4, 40), (1020, 399, 41), (1020, 399.4, 32))], bra, 14, (0, 0, 1), True, 1.6, tampa=False)
elip(m, 'antebraco', p(84, 984, 388), (6.6 * K, 6.6 * K, 4.4 * K), ouro, True, 9); GA = [(84, 981, 388), (100, 985, 397), (117, 998, 406), (126, 1006, 401), (128, 1008, 382)]
for a, b in zip(GA, GA[1:]): m.tubo('antebraco', [(*p(*a), 4.6 * K, 4.6 * K), (*p(*b), 4.6 * K, 4.6 * K)], ouro, 6, (0, 1, 0) if abs(a[2] - b[2]) < 15 else (0, 0, 1), True, 1.)
# ---- capa de lona em tres abas e tenda no alto
def aba(t): t.cor(CR); t.cor(CRE, (t.c + .25 * t.r > .72) | (abs(t.r - .5 - .16 * abs(4 * t.c % 2 - 1)) < .018)); return t.img
esc = lambda t: t.cor(PT).img
pano_('quadril', [(72, 1080, 296), (80, 1104, 290), (70, 1134, 284), (42, 1158, 292), (3, 1168, 298)], [(86, 1080, 336), (92, 1108, 328), (86, 1140, 322), (62, 1172, 330), (4, 1184, 334)], [(84, 1092, 379), (92, 1118, 362), (88, 1144, 352), (72, 1190, 367), (6, 1192, 350)], (1, .4, -.3), aba, esc, esp=5)
pano_('tronco', [(44, 1036, 244), (36, 1074, 231), (24, 1108, 238), (3, 1140, 262)], [(80, 1052, 272), (86, 1084, 262), (74, 1122, 266), (4, 1158, 282)], [(88, 1068, 298), (97, 1100, 319), (86, 1130, 307), (8, 1172, 302)], (1, .5, -.2), aba, esc, esp=5)
pano_('tronco', [(34, 986, 276), (54, 998, 258), (62, 1028, 254), (64, 1056, 258), (58, 1076, 264)], [(50, 978, 304), (84, 990, 280), (98, 1030, 276), (96, 1062, 282), (86, 1084, 294)], [(43, 976, 331), (82, 988, 303), (112, 1030, 314), (106, 1062, 312), (96, 1090, 339)], (1, .4, .4), aba, esc, esp=5)
def ten(t): t.cor(CR); t.cor(CRE, (t.c > .56) | (abs(t.c - .28) < .012)); return t.img
BA = [(0, 992, 264), (30, 994, 262), (56, 1002, 262), (72, 1040, 262), (70, 1086, 254), (44, 1120, 252), (0, 1134, 256)]; AP = np.array([0, 1070, 219.])
chapa(m, 'tronco', [[p(*(AP + (np.array(b) - AP) * r)) for b in BA] for r in (.01, .35, .7, 1)], 4 * K, ten, (0, 1, .3), True, 1.6)
# ---- canga de madeira com argolas
fio(m, 'tronco', [p(a, X, Y) for a, X, Y in ((-60, 996, 256), (-40, 988, 252), (0, 984, 251), (40, 988, 252), (60, 996, 256))], 6.4 * K, vinho, False, 8)
m.tubo('tronco', [(*p(57 + d, 994, 255), r * K, r * K) for d, r in ((-6, 9), (-4.6, 12), (4.6, 12), (6, 9))], ouro, 12, (0, 1, 0), True, tang=[(1, 0, 0)] * 4)
# ---- rabo de corda e pingente
c2 = dupla('623426', '422018'); Q = SV([(0, 1168, 304), (0, 1186, 290), (0, 1206, 272), (0, 1230, 269), (0, 1248, 284), (0, 1251, 306), (0, 1243, 326)], 2); k = len(Q) // 2; tranca('cauda1', Q[:k + 1], 9.4, (vinho, c2), 6); tranca('cauda2', Q[k:], 9.4, (vinho, c2), 6)
aro_('cauda1', p(0, 1176, 298), (0, .55, -.8), 13, 5, ouro); aro_('cauda2', p(0, 1242, 328), (0, 1, .2), 10.5, 5, ouro); elo('fita1', (0, 1240, 342), 8, 2.8, ouro)
def pin(t): t.cor(VI); t.cor(VIE, (t.n[..., 1] < -.2) | (abs(t.n[..., 0]) < .5)); return t.img
losango('fita1', (0, 1240, 373), 22, 26, 28, pin)
# ---- cabeca pesada, sem mandibula
OV, KO = [], 62 * K; HD = SV([(1000, 0, 320, 320), (992, 26, 298, 344), (974, 37, 290, 354), (956, 37, 290, 357), (942, 32, 297, 357), (931, 25, 310, 357), (923, 19.5, 318, 356), (916, 14.5, 322, 351), (912, 9, 326, 345), (910, 0, 334, 334)], 1).clip(0)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.55) & (X > 946)); q = (X < 944) & ((a / 25) ** 2 + ((Y - 343) / 21) ** 2 < 1) | (X < 926) & (Y > 324); t.cor(PT, q); t.cor(PTE, q & (t.n[..., 1] < -.4)); olho_solto(t, OV, KO, '38bfe0', '1a1220'); f = X < 950
    t.cor(TINTA, f & risco(a, Y, [(6, 321, .4), (11, 316.6, 1.8), (22, 310, 1.8), (30, 308, .3)])); t.cor(CRE, f & (a < .8) & (Y < 318) & (Y > 304)); t.cor(LIN, (X < 936) & (abs(Y - 346.5 - 2.4 * np.cos(np.pi * np.clip(a / 10, 0, 1.6))) < .8) & (a < 17)); t.cor(LIN, (X < 926) & (a < .7) & (Y > 334) & (Y < 349)); return t.img
molde(m, 'cabeca', [[p(w * abs(np.sin(g)) ** .92, X, (yt + yb) / 2 - (yb - yt) / 2 * np.cos(g)) for g in np.radians(np.linspace(0, 180, 17))] for X, w, yt, yb in HD], cara, 3.2); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
elip(m, 'cabeca', p(0, 912.5, 328), (8 * K, 5.4 * K, 4.6 * K), lambda t: (t.cor(PTE), t.cor(c1('6c6080'), t.n[..., 1] > .6), t.img)[-1], False, 10)
orelhao((27, 966, 283), 16.5, (.30, .10, -.94), (.35, .1, 1), 5)
mc = lambda q, f=creme, h=.5, v=1: mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, None, 6, 1.3, v)
for q in ([(30, 954, 314, 11), (42, 962, 314, 9), (54, 972, 309, 0)], [(30, 950, 326, 11), (43, 957, 328, 9), (59, 966, 331, 0)], [(29, 948, 338, 11), (39, 954, 343, 9), (50, 962, 350, 0)], [(24, 944, 346, 10), (32, 950, 355, 8), (38, 956, 368, 0)], [(26, 978, 336, 12), (30, 984, 350, 10), (32, 984, 368, 0)], [(0, 950, 352, 14), (0, 954, 364, 11), (0, 962, 380, 0)]): mc(q)
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((976, 318, 30, 28), (992, 322, 38, 34), (1010, 324, 40, 36))], creme, 10, (0, 1, 0), livre=True, tampa=False)
# ---- movimento: ergue as duas patas da frente e desaba com o peso
def desaba(Z, pn, P):
    ergue = {**P((0, .42, .20, 14), (0, .36, .16, 14), (.03, 0, .06, 0), (.03, 0, .06, 0)), 'baixa': .08, 'leva': -.08, 'quadril': (-17, 0, 0), 'tronco': (-9, 0, 0), 'cabeca': (6, 0, 0)}; bate = {**P((.05, 0, .30, 0), (.05, 0, .30, 0), (.03, 0, -.08, 0), (.03, 0, -.08, 0)), 'baixa': .22, 'leva': .08, 'quadril': (7, 0, 0), 'tronco': (6, 0, 0), 'cabeca': (14, 0, 0)}
    return cena((0, Z), (.20, {**P(), 'baixa': .16, 'leva': -.05, 'cabeca': (12, 0, 0)}), (.38, ergue, 'bate'), (.47, {**ergue, 'quadril': (-19, 0, 0)}), (.55, bate, 'cai'), (.63, {**bate, 'baixa': .16}), (.74, bate), (1, Z))
anima_quadrupede(m, 15, nuca=.5, queda='barriga', deitado={**par('braco', -62, 0, 16), **par('antebraco', -4), **par('mao', 60), **par('coxa', 56, 0, 18), **par('canela', 6), **par('pe', -56), 'cabeca': (4, 10, 5)}, marcha='passo', mexe={'cauda1': (2, 4, 0), 'cauda2': (3, 6, 0), 'fita1': (6, 0, 4)}, cenas=dict(ataque=desaba), tempos=dict(espera=2.8, andar=1.2, ataque=1.5))
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 16.5 * K, y_(320), 5 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .4, 1))
MED = rv.medidas('gravursoJovem', OV[0], OV[1], KO, iris=[[150, 236, 255], [60, 190, 228], [22, 108, 146]], longe=5.); MED['olho'] = plano(OV, 20)
CARAS = rv.caras(dict(abre=1.0, bravo=1.2, pupila=.55, boca=0, sorriso=0), feliz=dict(bravo=.1), bravo=dict(bravo=1.7), animado=dict(abre=1.4, bravo=.4), assustado=dict(abre=1.7, bravo=0, pupila=.35), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
