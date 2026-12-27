"""414 Borealvo crianca, Gelo: ursinho polar de pe com casaco de gola alta marinho e forro vermelho, amarras douradas com no vermelho no peito e nas costas, faixa marinho atravessada, calcao marinho, mangas e tornozeleiras turquesa, garras marinho e rabo de corda vermelha com duas folhas. A arte mostra o riso de boca aberta: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=703)."""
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
from canino_vivo import corpo, perna, olho_solto, plano, mecha, sem_espelho
from potro import casco
from voo import poli, molde, anima_voa
from preguica import Peles, SV
import rosto_vivo as rv
from tiras import *
_CR, _TQ, _MA, _OU, _VM = ('fdf6ea', 'bccad8'), ('39b0b6', '23828a'), ('273c5f', '15263e'), ('f3af5c', 'b8783c'), ('db3734', '991a1a')
creme, turq, mari, ouro, verm = (dupla(*c) for c in (_CR, _TQ, _MA, _OU, _VM)); CR, CRE, TQ, TQE, MA, MAE, OU, OUE, VM, VME, TINTA, BOCA, GOELA, LING = map(c1, (*_CR, *_TQ, *_MA, *_OU, *_VM, '16203a', '8c2c3a', '3c0e1a', 'ec8080'))
R = Regua(.0028, 1020, 547); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Borealvo crianca', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
bipede(m, p(0, 1020, 404), p(0, 1020, 366), p(0, 1022, 236), p(84, 1030, 262), p(122, 1027, 312), p(134, 1025, 346), p(48, 1020, 416), p(57, 1018, 466), p(62, 1020, 500))
m.osso('queixo', 'cabeca', p(0, 972, 199)); m.osso('orelha', 'cabeca', p(48, 1026, 118), True); m.osso('cauda1', 'quadril', p(0, 1086, 416)); m.osso('cauda2', 'cauda1', p(54, 1144, 430))
mc = lambda o, L, cor, h=.6, par=True, n=7, v=2: P.mc(o, L, cor, h, n, par, v)
def noz(o, c, n, r, par=False):
    """No em bola: miolo e gomos em volta."""
    c, n = V(*p(*c)), uni(V(*n)); u = uni(np.cross(n, V(0, 1, .01))); v = np.cross(u, n); elip(m, o, tuple(c), (r * .84 * K,) * 3, verm, par, 9)
    for g in np.radians((0, 60, 120, 180, 240, 300)): elip(m, o, tuple(c + (u * np.cos(g) + v * np.sin(g)) * r * .60 * K), (r * .43 * K,) * 3, verm, par, 7)
    elip(m, o, tuple(c + n * r * .60 * K), (r * .42 * K,) * 3, verm, par, 7)
# ---- casaco: uma pele so em volta inteira, porque a faixa marinho e atravessada
TR = SV([(222, 1062, 990, 34), (238, 1076, 966, 56), (258, 1083, 953, 70), (285, 1083, 941, 76), (315, 1085, 934, 82), (350, 1091, 933, 90), (382, 1093, 938, 96), (408, 1086, 947, 92), (430, 1070, 964, 66), (446, 1050, 985, 26), (450, 1040, 996, 0)], 1); th = np.linspace(-np.pi, np.pi, 33)
def giro_(w, c, d, s): q = np.sin(s); return w * np.sign(q) * abs(q) ** .9, c - d * np.cos(s)
G = np.array([[p(giro_(w, (b + f) / 2, (b - f) / 2, s)[0], giro_(w, (b + f) / 2, (b - f) / 2, s)[1], Y) for s in th] for Y, b, f, w in TR]); w1 = degrau(TR[:, 0], 352, 400)
def cas(t):
    X, Y, s = R.X(t.z), R.Y(t.y), t.x / K; a = abs(s); fr = X < 1016; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.74)
    t.cor(MA, (abs(Y - 324 + .88 * s) < 14) & fr | ~fr & (abs(Y - 324 - .92 * s) < 14) & (Y > 322))
    f = lambda c, h: (abs(Y - c) < h + 1.6, abs(Y - c) < h)
    def tira(q, c, h): t.cor(OUE, q & (abs(Y - c) < h + 1.5)); t.cor(OU, q & (abs(Y - c - -.8) < h))
    t.cor(OU, fr & (Y > 258) & (Y < 300) & (abs(a - 5 - (300 - Y) * .16) < 2.6))
    tira(fr, 254 + 20 * (a / 75) ** 2, 6.4); tira(~fr, 308 - .80 * a, 7.4 + .02 * a); tira(True, 306 + 38 * (a / 88) ** 1.7, 6.6)
    v = 443 - .72 * a; t.cor(MA, Y > v); t.cor(MAE, (Y > v) & (t.n[..., 1] < -.45)); tira(True, v, 7.); return t.img
couro(m, ['tronco', 'quadril'], G, np.repeat(np.stack([1 - w1, w1], -1)[:, None], len(th), 1), cas, 2.6, tuple(p(0, 1015, 330))); m.pecas[-1].update(par=False, livre=True)
noz('tronco', (0, 932, 307), (0, 0, 1), 18); noz('tronco', (0, 1086, 309), (0, 0, -1), 18)
# ---- gola alta: marinho por fora, vermelha por dentro, friso dourado
SU = SV([(34, 962, 250), (52, 982, 221), (82, 1008, 214), (102, 1045, 211), (94, 1086, 207), (52, 1108, 204), (0, 1113, 203)], 2); IN = SV([(30, 958, 262), (50, 972, 256), (66, 1000, 250), (74, 1030, 248), (66, 1062, 247), (38, 1080, 246), (0, 1085, 246)], 2)
def gol(t): t.cor(MA); t.cor(MAE, t.v > .80); t.cor(OU, (t.v < .15) | (t.u < .035)); return t.img
GO = np.array([[p(*(a * (1 - r) + b * r)) for a, b in zip(SU, IN)] for r in (0, .33, .67, 1)]); GO[:, -1, 0] = 0
def lados_(G, d, inv):
    N = uni(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1))); N = N if (N[..., 0]).sum() > 0 else -N; return G - N * d * inv
H = lados_(GO, 5 * K, 1); H[..., 0] = np.maximum(H[..., 0], 0)
def dupla_(A, B, cor, dens):      # face de fora ou de dentro, sem espessura propria: a outra fecha
    couro(m, ['tronco'], A, np.ones((*A.shape[:2], 1)), cor, dens, tuple(B))
dupla_(GO, p(0, 1030, 235), gol, 2.)
def forr(t): t.cor(VM); t.cor(VME, t.v > .62); t.cor(OU, t.v < .07); return t.img
couro(m, ['tronco'], H, np.ones((*H.shape[:2], 1)), forr, 1.6, tuple(p(0, 1030, 235))); q = m.pecas[-1]; q['carta'] = q['carta'][:, ::-1]; q['q'] = q['q'][:, ::-1]
M.fio('tronco', [tuple(x) for x in np.concatenate([IN[:1], SU])], 3.2, ouro, True, 5)
# ---- bracos
def bra(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; n = t.n[..., 0] * np.sign(t.x); t.cor(CR); t.cor(CRE, n < -.5); t.cor(TQ, Y < 280 - .10 * (a - 80)); b = 327 + (146 - a) * .34; u = abs(X - 1024); q = (Y > b) & (n > .1) & (u < (Y - 326) * .62) & (Y < 393); t.cor(TQ, q); t.cor(OU, (Y > b) & (n > .1) & (abs(u - (Y - 326) * .62) < 4) & (Y < 393)); t.cor(OUE, abs(Y - b) < 7.6); t.cor(OU, abs(Y - b + .8) < 6.2); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((66, 1030, 246, 16, 26), (80, 1030, 258, 25, 35), (98, 1029, 280, 29, 40), (113, 1028, 304, 29, 39), (123, 1026, 328, 29, 38), (129, 1025, 352, 32, 42), (131, 1023, 374, 33, 44), (131, 1023, 390, 28, 38), (131, 1023, 399, 17, 25))], (306, 342), bra, 2.4, 14)
noz('antebraco', (150, 1025, 327), (1, .1, 0), 11, True)
for a, X in ((148, 996), (155, 1020), (149, 1044), (122, 984)): mc('mao', [(a, X, 382, 6), (a + 1, X - 2, 392, 6.4), (a - 2, X - 3, 403, 0)], mari, .9, True, 7)
# ---- pernas de calcao
def per(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; n = t.n[..., 0] * np.sign(t.x); t.cor(CR); t.cor(CRE, n < -.55); c = 476 - 7 * np.cos((X - 1012) / 13); t.cor(TQ, abs(Y - c) < 10); t.cor(TQE, (abs(Y - c) < 10) & (n < -.55)); q = Y < 462 - (a - 22) * .52; t.cor(MA, q); t.cor(MAE, q & (n < -.5)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((42, 1020, 396, 30, 42), (54, 1018, 416, 45, 55), (59, 1015, 436, 44, 53), (59, 1016, 456, 37, 44), (59, 1020, 474, 34, 38), (60, 1022, 492, 34, 38), (62, 1022, 506, 35, 39))], (462, 498), per, 1.9, 14)
m.tubo('pe', [(*p(66, X, Y), u * K, v * K) for Y, X, u, v in ((492, 1022, 30, 33), (504, 1017, 37, 42), (518, 1011, 42, 49), (532, 1008, 44, 53), (542, 1008, 44, 53), (547, 1008, 41, 50))], lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 1] < -.2), t.img)[-1], 16, par=True, dens=1.6)
for d, X in ((-30, 966), (-10, 957), (11, 957), (31, 967)): mc('pe', [(66 + d * .94, X + 8, 526, 6), (66 + d, X, 533, 7), (66 + d * 1.04, X - 5, 545, 0)], mari, .9, True, 7)
# ---- cabeca com mandibula
LB = y_(199); EX = y_(191); Kr = rv.Cranio([rv.massa((0, y_(168), z_(1034)), (93 * K, 73 * K, 62 * K, 86 * K, 78 * K), 2.), rv.massa((0, EX, z_(966)), (35 * K, 23 * K, 29 * K, 42 * K, 44 * K), 2.4)], EX, LB, z_(966), ceu=6 * K, solda=8)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.55); f = X < 1000; t.cor(TINTA, f & risco(a, Y, [(26, 149.5, 2.3), (47, 142.5, 2.3)])); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 950)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1111, 1104, 1092, 1076, 1058, 1040, 1022, 1004, 988, 974, 963, 955, 949, 943, 937, 931, 927)], 3.); m.pecas[-1]['P'][0] = p(0, 1112, 170); m.pecas[-1]['espelho'] = True
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.30); d = (t.u < .297) & (t.z < Kr.zl - 2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 14 * K) & (R.X(t.z) < 950)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (962, 955, 948, 941, 935, 930)], 2.2, fundo=7 * K)
elip(m, 'cabeca', p(0, 926, 173), (14.5 * K, 8.4 * K, 9 * K), lambda t: (t.cor(MA), t.cor(c1('62749c'), (t.n[..., 1] > .55) & (t.n[..., 2] > 0)), t.img)[-1], False, 12)
disco(P, 'orelha', (53, 1027, 101), (.12, .04, 1), (28, 27), creme, dupla('b4c4d6', '8ea2b8'), 14); elip(m, 'orelha', p(52, 1039, 102), (19 * K, 18.5 * K, 5 * K), creme, True, 14)
# ---- faixa marinho da testa
cl = np.array([(x / K, R.X(z), R.Y(y)) for zz in np.linspace(z_(1110), z_(935), 130) for x, y, z in np.array([q if len(q) == 3 else (*q, zz) for q in Kr.fatia(zz)])]); cl = np.concatenate([cl[i::3] for i in range(3)])
def pele_(a, Y, h, tras):
    q = cl[(cl[:, 1] > 1030) == tras]; d = np.hypot(q[:, 0] - abs(a), q[:, 2] - Y); i = np.argsort(d)[:4]; w = 1 / (d[i] + .3); X = (q[i, 1] * w).sum() / w.sum(); y = (q[i, 2] * w).sum() / w.sum(); return p(a, X + (h if tras else -h), max(Y, y) - h * .6)
E1 = [(-36, 138), (-23, 124), (-9, 109), (5, 97)]; E2 = [(-36, 138), (-6, 128), (12, 114), (29, 101)]; L = [(e1, e2, False) for e1, e2 in zip(E1, E2)] + [(e1, e2, True) for e1, e2 in zip(E1[::-1], E2[::-1])]
L = [tuple(np.array(L[i][k]) * (1 - f) + np.array(L[i + 1][k]) * f for k in (0, 1)) + (L[i][2] if f < .5 else L[i + 1][2],) for i in range(len(L) - 1) for f in (0, .33, .67)] + L[-1:]
def fora_(q, h): q = V(*q); return q + uni(q - V(*p(0, 1034, 170))) * h * K
chapa(m, 'cabeca', [[fora_(pele_(*(np.array(a) * (1 - c) + np.array(b) * c), 0., tr), 2.6) for c in (0, .25, .5, .75, 1)] for a, b, tr in L], 6 * K, mari, (0, .9, .1), False, 1.6)
# ---- rabo de corda com duas folhas
BR = SV([(0, 1080, 412), (8, 1098, 430), (22, 1116, 434), (40, 1132, 429), (54, 1144, 430)], 3); M.fio('cauda1', [tuple(q) for q in BR], 7.4, verm, False, 8); noz('cauda2', (56, 1147, 432), (.7, 0, .7), 13)
def fol(c, e): return lambda t: (t.cor(c), t.cor(e, t.c > .74), t.img)[-1]
D = lambda d, Y: p(56 + .7 * d, 1148 + .7 * d, Y)
for L, c, e in ((((1, 440), (-31, 468)), CR, CRE), (((-1, 440), (36, 470)), TQ, TQE)):
    s = np.sign(L[1][0]); W = abs(L[1][0]); chapa(m, 'cauda2', [[D(s * (x0 * (1 - q) + x1 * q), y0 * (1 - q) + y1 * q) for q in (0, .33, .67, 1)] for (x0, y0), (x1, y1) in (((0, 440), (2, 441)), ((0, 452), (W * .55, 455)), ((0, 466), (W, 470)), ((0, 484), (W * .86, 496)), ((W * .42, 503), (W * .72, 512)), ((W * .56, 522), (W * .60, 523)))], 3.6 * K, fol(c, e), (.7, 0, .7), False, 2.)
# ---- movimento: patada, e cai de barriga
anima_bipede(m, repouso(m), 'garra', 'costas', passo=20, pesado=.2, mexe={'orelha': (2, 0, 3), 'cauda1': (3, 7, 0), 'cauda2': (5, 9, 0)}, tempos=dict(espera=2.4, andar=.85, ataque=1.15))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 0, 7.6 * K, 11.6 * K; OC, NO = rv.pousa(m, cara, 37 * K, y_(163), 6 * K); print('olho', OC, NO); NO = uni(NO * V(.8, .4, 1.05))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '1f8c92', _CR[0], '16203a', (-.018, .0012, .0024, .0034, .0040), oval=True)
MED = rv.medidas('borealvoCrianca', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(15 * K, 4), fim=round(z_(944), 4), k=.13, teto=round(LB + 6 * K, 4), pintada=0), iris=[[100, 210, 212], [31, 140, 146], [14, 80, 88]], longe=5.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 0, .004, oval=True)
CARAS = rv.caras(dict(abre=1.8, bravo=.4, pupila=.7, boca=0, sorriso=0), feliz=dict(boca=.8, bravo=0), animado=dict(boca=1., bravo=0), bravo=dict(boca=.7, bravo=1.4), assustado=dict(boca=.5, bravo=0, pupila=.4), triste=dict(bravo=0), dormindo=dict(arco=.3), ferido=dict(boca=.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
