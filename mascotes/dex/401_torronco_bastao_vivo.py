"""401 Torronco Bastao, adulto Terra: bisao-tatu macico de pelo castanho, manta e juba creme em bico, casco em dois blocos com janelas verdes, bastao creme ao longo do dorso preso por dois encaixes, quatro fitas castanhas na garupa, elmo com losango verde e chifres creme, molduras creme na bochecha e braceletes com losango nas patas da frente. A arte mostra o rugido de boca aberta: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=748)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni, vira
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from potro import casco
from voo import poli, molde, anima_voa
from preguica import Peles, SV
import rosto_vivo as rv
from tiras import *
_MR, _CR, _CS, _FT, _VD = ('6d3d2f', '402218'), ('fbe9cb', 'cea784'), ('5a2e22', '381f16'), ('905240', '512a1e'), ('cdd662', '98a03a')
marr, creme, casq, fitc, verde = (dupla(*c) for c in (_MR, _CR, _CS, _FT, _VD)); MR, MRE, CR, CRE, CS, CSE, FT, FTE, VD, VDE, QN, TINTA, BOCA, GOELA, LING = map(c1, (*_MR, *_CR, *_CS, *_FT, *_VD, '8a4a38', '1c0e0a', '6e2028', '30100e', 'e87c80'))
R = Regua(.0066, 1050, 498); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Torronco Bastao', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
quadrupede(m, p(0, 1130, 370), p(0, 1010, 350), p(0, 962, 352), p(62, 985, 366), p(75, 972, 416), p(77, 962, 466), p(52, 1124, 372), p(70, 1144, 428), p(74, 1156, 468))
m.osso('queixo', 'cabeca', p(0, 926, 378)); m.osso('bastao', 'tronco', p(0, 974, 300)); m.osso('fita1', 'tronco', p(20, 1112, 240), True); m.osso('fita2', 'tronco', p(24, 1116, 250), True)
mc = lambda o, L, cor, h=.6, par=True, n=8, v=2: P.mc(o, L, cor, h, n, par, v)
# ---- corpo castanho com manta creme de barra em onda
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MR); t.cor(MRE, t.n[..., 1] < -.35); b = I(X, [960, 985, 1020, 1050, 1080, 1100, 1120, 1150, 1163], [386, 380, 371, 351, 334, 332, 340, 366, 362]) - (X > 1150) * 12 * np.clip(1 - a / 70, 0, 1); q = Y < b; t.cor(CR, q); t.cor(CRE, q & (Y > b - 9)); return t.img
corpo(m, R, [(a, b, c, d, w * K) for a, b, c, d, w in [(1174, 376, 1168, 396, 0), (1168, 326, 1154, 424, 54), (1150, 286, 1128, 432, 80), (1110, 262, 1090, 420, 92), (1060, 262, 1050, 426, 97), (1010, 280, 1005, 430, 95), (975, 302, 968, 420, 78), (950, 330, 948, 396, 46), (936, 352, 936, 378, 0)]], (2., 4.4), (30, 31), pele, 1.8)
# ---- casco: dois blocos de quina, com janelas
def bloco(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; r, c = t.r, t.c; t.cor(CS); lado = (r > .60) | (c < .13) | (c > .90); t.cor(CSE, lado); t.cor(QN, (abs(r - .60) < .016) & (c > .12) & (c < .91)); t.cor(QN, ((abs(c - .13) < .009) | (abs(c - .90) < .009)) & (r < .60)); t.cor(QN, (r < .03) & ~lado)
    for c0, c1_ in ((.24, .46), (.58, .79)): t.cor(VD, (r > .18) & (r < .50) & (c > c0) & (c < c1_)); t.cor(VDE, (r > .18) & (r < .50) & (c > c0) & (c < c0 + .012))
    return t.img
XS = [(978, 303, 976, 304, 306), (984, 290, 990, 300, 336), (1012, 266, 1016, 280, 338), (1044, 250, 1048, 264, 322), (1076, 240, 1082, 254, 304), (1104, 235, 1108, 248, 297), (1112, 244, 1116, 258, 298)]; G = []      # (X e Y da crista, X da quina, Y da quina, Y de baixo)
for i, (X, Y, Xq, Yq, Yb) in enumerate(XS):
    e = i in (0, 6); q = np.array((68 if not e else 58, Xq, Yq + 6)); b = np.array((100 if not e else 88, Xq + (6 if i else 14), Yb)); c = np.array((13, X, Y)); G.append([p(*x) for x in (c, c * .5 + q * .5 + (0, 0, -3), q, q * .45 + b * .55 + (4, 0, -3), b, b * (.86, 1, 1) + (0, 0, 5))])
G = np.array(G).transpose(1, 0, 2)
def chp(t): return bloco(t)
chapa(m, 'tronco', G, 5 * K, chp, (.7, .8, .2), True, 2.6)
# ---- bastao creme e encaixes
def cano_(o, L, cor, n=9, par=False, dens=1., f=(1, 0, 0), tampa=True):
    PT = np.array([p(*q[:3]) for q in L]); T = uni(np.gradient(PT, axis=0)); m.tubo(o, [(*q, w[3] * K, w[4] * K) for q, w in zip(PT, L)], cor, n, f, par, dens, livre=not par, tang=[tuple(t) for t in T], corte=[uni(np.cross(t, V(*f) - t * (V(*f) @ t))) for t in T], tampa=tampa)
cl = lambda t: (t.cor(CR), t.cor(CRE, abs(t.n[..., 0]) > .82), t.img)[-1]
cano_('bastao', [(0, 962, 309, 9, 9), (0, 990, 285, 9, 9), (0, 1024, 260, 9, 9), (0, 1062, 243, 9, 9), (0, 1100, 233, 9, 9)], cl, 8)
def cx(o, A, B, w): a, b = np.array(A, float), np.array(B, float); d = b - a; cano_(o, [(*(a + d * f), w * k, w * k) for f, k in ((-.02, .74), (.08, 1), (.92, 1), (1.02, .74))], cl, 8, dens=1.2)
cx('bastao', (0, 958, 314), (0, 984, 292), 15.5); cx('bastao', (0, 1084, 238), (0, 1116, 231), 15.5)
# ---- fitas castanhas da garupa, com no creme
for o, L in (('fita1', [(18, 1110, 238, 7), (38, 1130, 225, 12), (62, 1154, 219, 16), (96, 1190, 232, 18), (134, 1236, 246, 24)]), ('fita2', [(22, 1114, 248, 6), (46, 1140, 262, 12), (78, 1174, 280, 15), (108, 1204, 298, 17), (134, 1230, 315, 21)])): Molde(m, R).fita(o, SV(L, 2), (.7, .1, .7), lambda t: (t.cor(FT), t.cor(FTE, t.c > .62), t.img)[-1], 3., True, .55)
Molde(m, R).no('tronco', (21, 1112, 240), (.75, .1, -.65), 9.4, creme, True, 2)
# ---- pernas
def pf(t): t.cor(MR); t.cor(MRE, t.n[..., 0] * np.sign(t.x) < -.5); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((58, 988, 346, 34, 42), (66, 984, 376, 36, 40), (73, 978, 404, 29, 33), (76, 973, 432, 27, 31), (77, 967, 456, 27, 30), (77, 961, 472, 31, 32))], (404, 462), pf, 1.5, 13)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((50, 1118, 346, 40, 46), (60, 1128, 384, 36, 42), (69, 1141, 418, 28, 32), (73, 1150, 444, 26, 27), (74, 1156, 468, 29, 29))], (418, 462), pf, 1.5, 13)
for o, X, r in (('mao', 959, (35, 37)), ('pe', 1158, (33, 35))): casco(m, R, o, 78 * K, X, 464, 498, (r[0] * K, r[1] * K), lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 0] * np.sign(t.x) < -.45), t.cor(TINTA, (abs(abs(abs(t.x) / K - 78) - 12) < 1.) & (t.n[..., 2] > .3)), t.img)[-1], 6 * K)
EX_ = lambda Y: (I(Y, [404, 432, 456, 472], [73, 76, 77, 77]), I(Y, [404, 432, 456, 472], [978, 973, 967, 961]))
def anel(Y, u, v, h, cor, k=.8, dens=1.2): a, X = EX_(Y); m.tubo('antebraco', [(*p(a, X, Y + h * f), u * w * K, v * w * K) for f, w in ((-1, k), (-.7, 1), (.7, 1), (1, k))], cor, 14, par=True, dens=dens, tampa=False)
def brac(t): t.cor(CS); t.cor(CSE, t.n[..., 0] * np.sign(t.x) < -.45); return t.img
anel(414, 33, 37, 8, creme); anel(438, 33.5, 37, 18, brac, .97); anel(461, 34, 36.5, 7.6, creme)
def gema(o, c, n, w, h, alto, par=False):
    """Losango lapidado: dois tons, vertice no meio."""
    c, n = V(*p(*c)), uni(V(*n)); u = uni(np.cross(V(0, 1, 0), n)); v = np.cross(n, u); g = lambda a, b, z: c + (u * a * w + v * b * h + n * z) * K; q = lambda t: (t.cor(VD), t.cor(VDE, (t.c > .5)), t.img)[-1]; chapa(m, o, [[g(0, 1, 0), g(0, 1, 0), g(0, 1, 0)], [g(-.5, .5, 0), g(0, .5, alto * .5), g(.5, .5, 0)], [g(-1, 0, 0), g(0, 0, alto), g(1, 0, 0)], [g(-.5, -.5, 0), g(0, -.5, alto * .5), g(.5, -.5, 0)], [g(0, -1, 0), g(0, -1, 0), g(0, -1, 0)]], 2 * K, q, tuple(n), par, 2.4)
gema('antebraco', (77, 933.5, 437), (0, .1, 1), 13, 14, 5, True)
# ---- juba em bico: a da cabeca e a do peito
JU = c1('f4dcb6')
def jub(t): t.cor(JU); t.cor(CRE, (t.n[..., 1] < -.42) | (t.n[..., 2] < -.5)); return t.img
m.tubo('tronco', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((330, 984, 60, 30), (360, 980, 76, 40), (394, 974, 72, 42), (420, 964, 52, 34), (442, 954, 27, 20), (461, 946, 0, 0))], jub, 16, livre=True, dens=1.2, tampa=False)
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((304, 966, 18, 12), (314, 966, 46, 22), (336, 968, 70, 28), (362, 970, 76, 28), (380, 966, 70, 30), (394, 951, 56, 34), (410, 934, 36, 27), (424, 926, 17, 16), (435, 920, 0, 0))], jub, 18, livre=True, dens=1.6, tampa=False)
for q in ([(46, 956, 398, 20), (52, 954, 412, 12), (46, 952, 428, 0)], [(62, 970, 368, 24), (76, 974, 386, 14), (78, 976, 406, 0)], [(58, 974, 330, 24), (76, 980, 340, 15), (86, 984, 356, 0)], [(24, 940, 402, 18), (26, 936, 420, 10), (20, 934, 436, 0)]): mc('cabeca', q, jub, .6)
for q in ([(58, 984, 330, 26), (78, 1000, 336, 18), (88, 1016, 356, 0)], [(60, 984, 370, 26), (78, 996, 386, 15), (80, 1002, 410, 0)], [(30, 966, 420, 18), (36, 962, 436, 10), (30, 958, 454, 0)]): mc('tronco', q, jub, .55)
# ---- cabeca castanha de focinho curto, com mandibula
LB = y_(383); EX = y_(374); Kr = rv.Cranio([rv.massa((0, y_(350), z_(926)), (30 * K, 27 * K, 32 * K, 25 * K, 28 * K), 2.2), rv.massa((0, EX, z_(909)), (17 * K, 13 * K, 15 * K, 21 * K, 28 * K), 2.4)], EX, LB, z_(922), ceu=3 * K, solda=7); OV, KO = [], 58 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 926; t.cor(MR); t.cor(MRE, (t.n[..., 1] < -.6) | f & (Y < 366) & (a < 8 + .2 * (366 - Y))); n = (X < 906) & (np.hypot(a / 16, (Y - 375) / 10.5) < 1); t.cor(CS, n); t.cor(TINTA, n & (np.hypot((a - 7.4 - .5 * (Y - 374)) / 3., (Y - 374) / 2.) < 1)); olho_solto(t, OV, KO, 'c6dc3c', '1c0e0a', 'e9e2a0'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 908)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (951, 946, 938, 930, 922, 915, 908, 902, 897, 893, 890)], 3.6); m.pecas[-1]['P'][0] = p(0, 953, 352); m.pecas[-1]['espelho'] = True
def queixo(t): t.cor(CS); t.cor(CSE, t.n[..., 1] < -.5); d = (t.u < .292) & (t.z < Kr.zl - 2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 8 * K) & (R.X(t.z) < 914)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (924, 918, 911, 904, 898, 892.4)], 2.2, fundo=5 * K); dente = dupla('fffaf0', 'd8c4a4')
def lado_(X): f = Kr.fatia(z_(X)); return f[np.argmin(abs(f[:, 1] - LB) + 9 * (f[:, 0] < .001)), 0] / K
for o, X, y0, y1, r in (('cabeca', 899, 381, 390, 2.8), ('queixo', 902, 387, 378, 2.8)): a = lado_(X) - r * 1.4; m.tubo(o, [(*p(a, X, y0), r * K, r * K), (*p(a, X, (y0 + y1) / 2), r * .8 * K, r * .8 * K), (*p(a, X + .4, y1), 0, 0)], dente, 6, par=True, tampa=False)
# ---- elmo: cupula de bico na testa, losango, chifres e moldura da bochecha
def elm(t):
    Y, a = R.Y(t.y), abs(t.x) / K; g = abs(t.c - .5) * 2; t.cor(CS); t.cor(CSE, g > .62); b = I(a, [0, 6, 14, 24, 34], [365, 361, 353, 350, 352]); t.cor(QN, (Y > b - 6) & (Y < b - 2.6) & (g < .6)); t.cor(QN, (t.r < .10) & (g < .5)); return t.img
EL = [(310, 2, 922, 932), (320, 13, 912, 942), (331, 24, 904, 950), (340, 31, 900, 955), (350, 33, 897.6, 957), (358, 33.4, 896.6, 957), (366, 33, 896.4, 957)]; G = []
for r in (0, .14, .32, .52, .72, .88, 1):
    l = []
    for g in np.linspace(-150, 150, 19): h = abs(g); fim = I(h, [0, 14, 30, 55, 80, 150], [365, 359, 352, 349, 352, 352]); Y = 310 + (fim - 310) * r; w, f, b = (I(Y, [q[0] for q in EL], [q[i] for q in EL]) for i in (1, 2, 3)); cx_ = f + .52 * (b - f); c_, s_ = np.cos(np.radians(h)), np.sin(np.radians(h)); l.append(p(np.sign(g) * w * s_ ** .85, cx_ - ((cx_ - f) if c_ > 0 else (b - cx_)) * c_, Y))
    G.append(l)
chapa(m, 'cabeca', G, 2.6 * K, elm, (0, .2, 1), False, 2.6); gema('cabeca', (0, 900.2, 342), (0, .22, 1), 14.6, 16, 5)
mc('cabeca', [(28, 926, 347, 13), (43, 925, 352, 15.4), (59, 927, 345, 14.4), (67, 931, 330, 10.4), (62, 934, 317, 6), (50, 935, 308, 0)], creme, .95, True, 10, 3); m.tubo('cabeca', [(*p(a, 928.4, 347.6), r * K, r * K) for a, r in ((29, 11), (30, 16), (36, 16.4), (37, 11))], creme, 12, (0, 1, 0), True, 1.2)
MO = [(26, 913, 364), (20, 910, 376), (21, 911, 402), (31, 916, 394), (40, 926, 384), (45, 938, 376), (45, 940, 362)]
for a, b in zip(MO, MO[1:]): P.fio('cabeca', [tuple(np.array(a) + (np.array(b) - np.array(a)) * f) for f in (-.04, .5, 1.04)], 3.3, lambda t: t.cor(CR).img, True, 4, False)
vela(P, 'cabeca', [(24, 913, 366), (32, 922, 364), (42, 934, 363)], [(22, 911, 395), (32, 918, 388), (43, 936, 376)], casq, 2.4, (.7, 0, .7), True, (0, .5, 1))
# ---- movimento: passo pesado; no ataque o bastao tomba por cima da cabeca e bate na frente
d0 = V(*p(0, 1100, 233)) - V(*p(0, 974, 300)); alto, frente_ = vira(d0, (-.35, 1, .1)), vira(d0, (-.52, -.52, .72))
def golpe(Z, pn, Pt):
    arma = {**Pt((.06, 0, .10, 0), None, (.06, 0, .06, 0)), 'pos': (0, 0, -.16 * pn.L), 'baixa': .16, 'quadril': (-3, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (-12, 10, 0), 'bastao': alto, **par('fita1', 0, 0, 8)}
    bate = {**Pt((.08, 0, .30, 0), (.06, 0, .20, 0), (0, 0, -.20, 14)), 'pos': (0, 0, .10 * pn.L), 'baixa': .22, 'leva': .06, 'quadril': (4, 0, 0), 'tronco': (7, 0, 0), 'cabeca': (-6, 18, 0), 'bastao': frente_, **par('fita1', 0, 0, -10)}; treme = {**bate, 'baixa': .18, 'tronco': (4, 0, 0)}
    return cena((0, Z), (.24, arma), (.36, {**arma, 'pos': (0, 0, -.20 * pn.L), 'tronco': (-8, 0, 0)}), (.47, bate, 'bate'), (.54, treme), (.62, bate), (.80, {**Z, 'bastao': alto, 'baixa': .10}), (1, Z))
anima_quadrupede(m, 20, nuca=.2, queda='barriga', marcha='passo', deitado={**par('braco', -48, 0, 14), **par('antebraco', -4), **par('mao', 50), **par('coxa', 50, 0, 18), **par('canela', -40), **par('pe', -6), 'cabeca': (6, 8, 4)}, mexe={'fita1': (3, 5, 4), 'fita2': (3, 6, 5)}, cenas=dict(ataque=golpe), tempos=dict(espera=3., andar=1.3, ataque=1.6))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 17 * K, y_(358.6), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.7, .3, 1))
MED = rv.medidas('torronco', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(12 * K, 4), fim=round(z_(908), 4), k=.18, teto=round(LB + 3 * K, 4), pintada=0), iris=[[226, 240, 110], [190, 210, 50], [120, 134, 24]], longe=6.); MED['olho'] = plano(OV, 16)
CARAS = rv.caras(dict(abre=1.3, bravo=1.2, pupila=.75, boca=0, sorriso=0), feliz=dict(boca=.5), animado=dict(boca=.9, bravo=.3), bravo=dict(boca=1.1, bravo=1.5), assustado=dict(abre=1.8, boca=.5, bravo=0), dormindo=dict(arco=.3), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
