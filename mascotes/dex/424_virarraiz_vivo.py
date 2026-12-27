"""424 Virarraiz, adulto Fogo (linha Curupira / Contrapira): portal vivo de duas pernas-tronco com os pes virados para tras, ombros em arco, bracos de raiz que seguram uma pipa vermelha de varetas creme com labareda creme, cabeca pequena de fera no meio do vao com sobrancelhas vermelhas e crista creme, duas garrinhas e rabiola verde presa por cordas. A arte mostra a boca aberta: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=844)."""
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
_MA, _VM, _CR, _VD = ('613b2c', '3a2018'), ('c42c30', '8a1a1e'), ('fce0b0', 'c99a68'), ('8cb020', '567410')
marr, verm, creme, verde = (dupla(*c) for c in (_MA, _VM, _CR, _VD)); MA, MAE, VM, VME, CR, CRE, VD, VDE, TINTA, BOCA, GOELA, LING = map(c1, (*_MA, *_VM, *_CR, *_VD, '1c0e0a', '9a2028', '3c0a0c', 'ee6a70'))
R = Regua(.0082, 1105, 452); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Virarraiz', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
bipede(m, p(0, 1122, 336), p(0, 1118, 326), p(0, 1086, 330), p(60, 1094, 334), p(50, 1070, 336), p(46, 1058, 350), p(88, 1124, 322), p(100, 1128, 382), p(96, 1126, 428))
m.osso('queixo', 'cabeca', p(0, 1064, 347)); m.osso('fita1', 'tronco', p(0, 1071, 384)); m.osso('fita2', 'fita1', p(-30, 1050, 414))
mc = lambda o, L, cor, h=.6, par=True, n=7, v=2: P.mc(o, L, cor, h, n, par, v)
def cano_(o, L, cor, n=9, par=True, dens=1., f=(0, 0, 1), tampa=True):
    PT = np.array([p(*q[:3]) for q in L]); T = uni(np.gradient(PT, axis=0)); m.tubo(o, [(*q, w[3] * K, w[4] * K) for q, w in zip(PT, L)], cor, n, f, par, dens, livre=not par, tang=[tuple(t) for t in T], corte=[uni(np.cross(t, V(*f) - t * (V(*f) @ t))) for t in T], tampa=tampa)
# ---- ombros em arco de um lado ao outro
def arco(t):
    a, X, Y = abs(t.x) / K, R.X(t.z), R.Y(t.y); t.cor(MA); t.cor(MAE, t.n[..., 1] < -.5); t.cor(CR, (X < 1120) & risco(a, Y, [(30, 318, .5), (46, 309, 4), (66, 304, 5), (84, 308, 4), (98, 318, .5)])); return t.img
cano_('tronco', [(*q[:3], q[3], q[4]) for q in SV([(-117, 1128, 350, 6, 8), (-112, 1127, 336, 20, 25), (-98, 1125, 321, 27, 31), (-74, 1121, 315, 26, 31), (-44, 1117, 321, 22, 27), (-18, 1113, 330, 18, 24), (0, 1112, 332, 17, 23), (18, 1113, 330, 18, 24), (44, 1117, 321, 22, 27), (74, 1121, 315, 26, 31), (98, 1125, 321, 27, 31), (112, 1127, 336, 20, 25), (117, 1128, 350, 6, 8)], 2)], arco, 14, False, 1.6)
# ---- pernas-tronco
def tro(t):
    a, X, Y = abs(t.x) / K, R.X(t.z), R.Y(t.y); n = t.n[..., 0] * np.sign(t.x); t.cor(MA); w = 5 * np.sin(Y * .075); t.cor(MAE, (n < -.5) | (abs(X - 1132 - w * 1.6) < 1.6) & (Y > 330) & (Y < 436) | (abs(X - 1150 - w) < 1.4) & (Y > 372)); f = X < 1112; t.cor(MAE, f & (np.hypot((a - 95) / 17, (Y - 454) / 23) < 1)); t.cor(CR, f & risco(a, Y, [(82, 342, .5), (100, 354, 3.4), (113, 368, 5.4), (111, 381, 6.4), (94, 391, 6.6), (78, 402, 6), (70, 416, 4), (72, 434, .5)])); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((86, 1122, 306, 20, 20), (87, 1123, 320, 28, 29), (89, 1127, 336, 27, 31), (94, 1132, 352, 30, 33), (100, 1137, 368, 34, 35), (102, 1137, 382, 36, 36), (100, 1132, 396, 35, 37), (95, 1127, 410, 35, 40), (93, 1126, 424, 37, 42), (92, 1125, 438, 41, 47), (91, 1123, 452, 48, 52))], (366, 418), tro, 1.8, 16, .20)
# ---- dedos de garra para tras e para fora: o pe invertido
for q, w in (((120, 1150, 420), (152, 1178, 434)), ((104, 1158, 424), (122, 1190, 436))):
    A, B = np.array(q, float), np.array(w, float); d = B - A; mc('pe', [(*A, 17), (*(A + d * .5 + (0, 0, 3)), 15), (*B, 12.5), (*(B + d * .16 + (0, 0, 4)), 7)], marr, .95, True, 9); mc('pe', [(*(B - d * .12 + (0, 0, -4)), 12), (*(B + d * .24 + (0, 0, 2)), 10.4), (*(B + d * .50 + (0, 0, 9)), 6), (*(B + d * .62 + (0, 0, 17)), 0)], creme, .95, True, 8)
# ---- bracos de raiz com gancho na ponta
def raiz(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(MA); q = Y < 292 + 6 * np.sin(a * .55); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 0] * np.sign(t.x) < -.5)); return t.img
mc('tronco', [(88, 1118, 318, 24), (108, 1114, 303, 19), (124, 1112, 288, 14), (131, 1111, 272, 10.6), (140, 1110, 260, 10), (150, 1109, 250, 9.6), (147, 1108, 240, 7), (134, 1107, 235, 0)], raiz, .95, True, 10, 2); mc('tronco', [(112, 1112, 302, 9), (100, 1108, 306, 5), (92, 1104, 312, 0)], marr, .9); mc('tronco', [(150, 1109, 252, 7), (158, 1109, 250, 5), (162, 1109, 256, 0)], creme, .9)
# ---- pipa: pano de grade inteira, porque a labareda e so de um lado
xs = lambda Y: 1098 - (Y - 170) * .155
def meia_(Y): return I(Y, (181, 215, 254, 300, 344), (3, 62, 134, 66, 2))
def pan(Y, c, h=0.): w = meia_(Y); a = c * w; f = abs(a) / 134; return p(a, xs(Y) + 24 * f + 4 + h + 5 * np.sin(np.pi * abs(c)) * (1 - abs(Y - 254) / 100), Y + 6 * np.sin(np.pi * abs(c)) * np.sign(254 - Y) * .8)
LS = [(-12, 198, .5), (-26, 212, 6), (-28, 226, 9), (-12, 233, 8.4), (14, 226, 7.4), (36, 227, 9), (45, 239, 10.4), (35, 255, 11), (16, 274, 10), (3, 294, 9), (-3, 316, 5)]; LE = [(-88, 252, .5), (-72, 244, 4), (-54, 243, 6.4), (-45, 254, 6), (-55, 266, 4), (-62, 280, .5)]; LD = [(32, 272, .5), (52, 266, 4), (70, 254, 5), (86, 247, .5)]
def pano(t): a, Y = t.x / K, R.Y(t.y); t.cor(VM); t.cor(VME, (abs(a) > meia_(Y) * .9) | (abs(a) < 9) & (Y > 258) | (abs(Y - 262) < 5)); t.cor(CR, risco(a, Y, LS) | risco(a, Y, LE) | risco(a, Y, LD)); return t.img
G = np.array([[pan(Y, c) for c in np.linspace(-1, 1, 15)] for Y in (181, 198, 215, 235, 254, 272, 290, 308, 326, 344)]); W = np.zeros((*G.shape[:2], 2)); W[..., 0] = 1
couro(m, ['tronco', 'quadril'], G, W, pano, 2.2, tuple(p(0, 1140, 250))); m.pecas[-1].update(par=False, livre=True); G2 = np.array([[pan(Y, c, 2.) for c in np.linspace(1, -1, 15)] for Y in (181, 198, 215, 235, 254, 272, 290, 308, 326, 344)]); couro(m, ['tronco', 'quadril'], G2, W, pano, 2.2, tuple(p(0, 1050, 250))); m.pecas[-1].update(par=False, livre=True)
M.fio('tronco', [(0, xs(Y), Y) for Y in (171, 210, 254, 290, 318)], 4.4, creme, False, 8); M.fio('tronco', [(a, xs(254) + 24 * abs(a) / 134 - 1, 254) for a in (-152, -130, -90, -45, 0, 45, 90, 130, 152)], 4.2, creme, False, 8)
M.no('tronco', (0, xs(182), 182), (0, 1, .15), 9.4, verde, False, 3, .7); M.no('tronco', (0, xs(254) - 1, 254), (0, 1, 0), 7.6, verde, False, 2, .8); M.no('tronco', (138, 1110, 254), (1, 0, -.2), 7.4, verde, True, 4, .62)
M.fio('tronco', [(137, 1106, 258), (68, 1088, 316), (3, 1070, 374)], 1.5, verde, True, 5)
# ---- rabiola
M.no('fita1', (0, 1071, 380), (0, 1, 0), 7.4, verde, False, 3, .74); FI = SV([(0, 1071, 386, 6), (-4, 1070, 397, 8.4), (-20, 1062, 408, 10), (-31, 1050, 419, 10.4), (-24, 1042, 431, 10), (-4, 1044, 436, 9.6), (14, 1050, 432, 9), (28, 1057, 432, 8), (28, 1062, 441, 5.4), (12, 1066, 447, .5)], 2); nf = 7
fv = lambda t: (t.cor(VD), t.cor(VDE, t.c > .66), t.img)[-1]
for o, F in (('fita1', FI[:nf + 1]), ('fita2', FI[nf - 1:])): L = lamina(m, o, [(*p(*q[:3]), q[3] * K) for q in F], 2.4 * K, fv, (.35, .25, 1), 0, False, 1.6); forro(m, o, L, (.35, .25, 1), 3.6 * K, fv, False)
# ---- cabeca com mandibula
LB = y_(347); EX = y_(339); Kr = rv.Cranio([rv.massa((0, y_(328), z_(1066)), (32 * K, 25 * K, 36 * K, 24 * K, 26 * K), 2.2), rv.massa((0, EX, z_(1050)), (16 * K, 9 * K, 27 * K, 16 * K, 26 * K), 2.4)], EX, LB, z_(1062), ceu=4 * K, solda=7)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MA); t.cor(MAE, t.n[..., 1] < -.55); t.cor(TINTA, (X < 1041) & (Y > 333) & (Y < 339.4) & (a < 5.4 - .7 * (Y - 333))); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 1054)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1091, 1086, 1077, 1068, 1060, 1053, 1047, 1042, 1038.6, 1036, 1034.6)], 4.4); m.pecas[-1]['P'][0] = p(0, 1092, 330); m.pecas[-1]['espelho'] = True
def larg_(z, y, ZS=np.linspace(Kr.zboca - 8 * K, Kr.ponta() - 1e-4, 40), YS=np.linspace(LB - 30 * K, LB + 2 * K, 48)):      # meia largura do cranio em cada altura: separa a parede de dentro da de fora
    if not hasattr(larg_, 'T'): larg_.T = np.array([np.interp(YS, f[::-1, 1], f[::-1, 0], left=0) for f in (Kr.fatia(q)[120:] for q in ZS)])
    i, j = np.clip((z - ZS[0]) / (ZS[1] - ZS[0]), 0, 38.99), np.clip((y - YS[0]) / (YS[1] - YS[0]), 0, 46.99); a, b = i.astype(int), j.astype(int); f, g = i - a, j - b; T = larg_.T; return (T[a, b] * (1 - g) + T[a, b + 1] * g) * (1 - f) + (T[a + 1, b] * (1 - g) + T[a + 1, b + 1] * g) * f
def queixo(t): X = R.X(t.z); t.cor(CR); t.cor(MA, (X > 1050) | (t.n[..., 1] < -.75)); d = (t.u < .36) & ((t.n[..., 1] > .35) | (abs(t.x) < .955 * larg_(t.z, t.y))) & (t.z < Kr.zl - 1.6 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 9 * K) & (X < 1057)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1064, 1058, 1052, 1046, 1040, 1036.6)], 3., fundo=11 * K); dente = dupla('fffaf0', 'd8c4a4')
def lado_(X): f = Kr.fatia(z_(X)); return f[np.argmin(abs(f[:, 1] - LB) + 9 * (f[:, 0] < .001)), 0] / K
for o, X, y0, y1, r in (('cabeca', 1040, 345, 354, 2.5), ('cabeca', 1050, 345, 351, 2.), ('queixo', 1044, 350, 342.5, 2.2)): a = lado_(X) - r * 1.3; m.tubo(o, [(*p(a, X, y0), r * K, r * K), (*p(a, X, y1), 0, 0)], dente, 6, par=True, tampa=False)
for q, c, h in (([(4, 1039, 330, 4), (17, 1042, 318, 8), (34, 1054, 309, 9), (48, 1070, 300, 6), (60, 1084, 287, 0)], verm, .6), ([(3, 1040, 323, 5), (11, 1042, 309, 9), (25, 1050, 299, 10), (37, 1058, 292, 7.4), (39, 1062, 282, 4.6), (30, 1062, 276, 0)], creme, .7), ([(26, 1060, 340, 10), (38, 1070, 342, 7), (50, 1084, 337, 0)], marr, .6), ([(22, 1062, 350, 8), (32, 1072, 356, 5), (40, 1082, 364, 0)], marr, .6)): mc('cabeca', q, c, h)
mc('cabeca', [(0, 1072, 330, 27), (0, 1092, 330, 25), (0, 1112, 330, 20)], marr, 1., False, 12, 1)
# ---- garrinhas
mc('braco', [(64, 1100, 334, 11), (56, 1080, 333, 9), (49, 1068, 337, 8)], marr, .95); mc('antebraco', [(51, 1071, 335, 8.4), (47, 1062, 342, 8), (46, 1057, 352, 7.4)], creme, .95)
for d, x in ((-10, 0), (0, -6), (10, 0)): mc('mao', [(46 + d * .3, 1057, 350, 5.4), (46 + d, 1053 + x, 357, 4.6), (46 + d * 1.2, 1049 + x, 365, 3), (46 + d * .8, 1046 + x, 371, 0)], creme, .95)
# ---- movimento: pisa pesado, arco balanca; na queda o portal cede e a cabeca pende
cai = lambda Z, pn: cena((0, Z), (.10, {**Z, 'tronco': (-9, 6, 3), 'cabeca': (-20, -8, 6)}, 'bate'), (.26, {**Z, **pes((.06, 0, .05, 0), (.06, 0, -.10, 0)), 'baixa': .16, 'tronco': (8, -4, -6), 'cabeca': (18, 0, -8)}), (.46, {**Z, **pes((.18, 0, .10, 0), (.18, 0, -.05, 0)), 'baixa': .40, 'tronco': (20, 0, 5), 'cabeca': (30, 0, 10)}, 'cai'), (.55, {**Z, **pes((.18, 0, .10, 0), (.18, 0, -.05, 0)), 'baixa': .36, 'tronco': (15, 0, 4), 'cabeca': (22, 0, 8)}, 'bate'), (.70, {**Z, **pes((.18, 0, .10, 0), (.18, 0, -.05, 0)), 'baixa': .42, 'tronco': (21, 0, 6), 'cabeca': (32, 0, 12)}), (1, {**Z, **pes((.18, 0, .10, 0), (.18, 0, -.05, 0)), 'baixa': .42, 'tronco': (21, 0, 6), 'cabeca': (32, 0, 12)}))
anima_bipede(m, repouso(m), 'garra', 'joelho', passo=13, pesado=.4, cenas={'queda': cai}, mexe={'fita1': (4, 0, 7), 'fita2': (6, 0, 10)}, tempos=dict(espera=3., andar=1.4, ataque=1.4))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OC, NO = rv.pousa(m, cara, 16 * K, y_(330), 4 * K); print('olho', OC, NO); NO = uni(NO * V(.8, .4, 1.1)); OC = OC + NO * 1. * K; A, B, GIRO = 10.6 * K, 8 * K, 24
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'a8d430', _MA[0], '1c0e0a', (-.018, .0012, .0024, .0034, .0040))
MED = rv.medidas('virarraiz', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(14 * K, 4), fim=round(z_(1056), 4), k=.17, teto=round(LB + 4 * K, 4), pintada=0), iris=[[214, 246, 110], [158, 206, 40], [92, 140, 20]], longe=7.5); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14, .0060)
CARAS = rv.caras(dict(abre=1.6, bravo=1.2, pupila=.55, boca=.9, sorriso=0), feliz=dict(boca=0, bravo=0, arco=.8), animado=dict(boca=1., bravo=.4), bravo=dict(boca=1.2, bravo=1.6), assustado=dict(abre=1.9, boca=.6, bravo=0), piscadinha=dict(boca=.5), triste=dict(boca=0, bravo=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=3))
