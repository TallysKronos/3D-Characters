"""388 Saciventim, crianca Vento (linha Pirilo, Saciventim, Rodamastro): diabrete escuro de barriga redonda em cima de uma mola de vento creme, gorro vermelho de bico com faixa creme e ponta que voa, tufos dos lados, espiral na bochecha, patinhas com membrana vermelha e sorriso de uma presa so.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=727)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from potro import casco
from voo import poli, molde
from preguica import Peles, Rosto, SV
import rosto_vivo as rv
from tiras import *
_PR, _VM, _CR = ('4a3a3a', '302426'), ('dc3a35', '962424'), ('fce3bd', 'd8ad82')
preto, verm, creme = (dupla(*c) for c in (_PR, _VM, _CR)); PR, PRE, VM, VME, CR, CRE, TINTA, GOELA, LING, FOR = map(c1, (*_PR, *_VM, *_CR, '160e10', '8a1c20', 'ec5c56', '7c1c1e'))
R = Regua(.0030, 1030, 527); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Saciventim', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
m.osso('base', None, p(4, 1034, 516)); m.osso('mola1', 'base', p(-30, 1000, 508)); m.osso('mola2', 'mola1', p(42, 1064, 476)); m.osso('corpo', 'mola2', p(4, 1030, 446)); m.osso('cabeca', 'corpo', p(0, 1016, 336)); m.osso('queixo', 'cabeca', p(0, 980, 312)); m.osso('gorro', 'cabeca', p(0, 1020, 236)); m.osso('fita1', 'gorro', p(92, 1116, 124)); m.osso('fita2', 'fita1', p(150, 1176, 158)); m.osso('asa', 'corpo', p(72, 984, 350), True)
mc = lambda o, L, cor, h=.6, par=True, n=7, v=2: P.mc(o, L, cor, h, n, par, v)
# ---- barriga redonda com caracol creme de um lado so, e mola de vento
def bar(t):
    a, X, Y = t.x / K, R.X(t.z), R.Y(t.y); t.cor(PR); t.cor(PRE, t.n[..., 1] < -.55); f = X < 1026; t.cor(CR, f & risco(a, Y, [(-44, 464, 16), (-62, 446, 15), (-54, 430, 13), (-30, 413, 11), (2, 404, 10), (32, 406, 9.4), (47, 418, 8), (40, 431, 5.6), (22, 437, 3), (6, 438, .4)])); return t.img
sem_espelho(m, 'corpo', 'cabeca', [(0, y_(Y), z_((a + b) / 2), w * K, (b - a) / 2 * K) for Y, a, b, w in [(324, 1008, 1020, 0), (330, 984, 1044, 38), (340, 962, 1062, 58), (355, 952, 1080, 75), (374, 947, 1089, 86), (395, 945, 1092, 90), (415, 951, 1088, 86), (433, 966, 1076, 73), (448, 988, 1058, 50), (458, 1010, 1046, 24), (462, 1028, 1030, 0)]], bar, 2., n=22)
def mol(t): g = ang(t); t.cor(CR); t.cor(CRE, (g > -120) & (g < -40)); t.cor(PR, (g > 20) & (g < 150) & (R.Y(t.y) < 494)); return t.img
cobra(P, ('base', 'mola1', 'mola2'), [(-6, 1024, 513, 1.4), (6, 1038, 510, 3), (21, 1050, 514, 4.4), (8, 1036, 520, 5.4), (-17, 1009, 517, 7), (-30, 1000, 507, 8.6), (-14, 1014, 497, 10), (18, 1046, 489, 10.6), (42, 1064, 476, 12), (34, 1056, 462, 15), (12, 1036, 450, 20), (4, 1030, 440, 22)], (.40, .72), mol, 11, olha=(0, 1, 0))
# ---- cabeca, sorriso de presa unica e espirais
C = Riso(P, [((0, 284, 1014), (80, 70, 62, 77, 78), 2.25), ((0, 290, 962), (15, 11, 13, 34, 30), 2.)], 1010., 900., ([940, 1000], [290, 284]), (311, 35, 25))
BO = []
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1004; t.cor(PR); t.cor(PRE, t.n[..., 1] < -.7); d, e = (a - 63, Y - 303) if not BO else ((np.stack([abs(t.x), t.y, t.z], -1) - BO[0]) @ BO[2] / K, -(np.stack([abs(t.x), t.y, t.z], -1) - BO[0]) @ BO[3] / K); q = np.hypot(d, e); g = np.degrees(np.arctan2(e, d)) / 360; t.cor(VM, f & (q < 16.5)); t.cor(PR, f & (q < 13.6) & (q > 2.2) & (((q / 8.4 - g) % 1) < .32)); C.boca(t, X, Y, a, 990, TINTA, GOELA, LING); return t.img
C.pele((C.costas(), 1091, 1086, 1074, 1056, 1036, 1016, 998, 982, 968, 957, 949, 943, 939, 935, 931, 928.6, C.ponta()), cara, 3.4); C.tampa(lambda t: t.cor(PR).img)
y0 = float(C.bt(20)) - 1.5; m.tubo('cabeca', [(*C.sup(20, y0, .6), 4.6 * K, 4 * K), (*C.sup(20, y0 + 5, 2.6), 3.8 * K, 3.2 * K), (*C.sup(19.4, y0 + 13, 3.2), 0, 0)], dupla('fff6e6', 'e0cdb4'), 8, par=False, tampa=False); m.pecas[-1]['livre'] = True
for q in ([(60, 1046, 266, 21), (86, 1074, 272, 17), (106, 1098, 264, 10), (114, 1112, 242, 0)], [(60, 1046, 292, 19), (88, 1076, 299, 15), (108, 1100, 297, 8), (120, 1114, 283, 0)]): mc('cabeca', q, lambda t: (t.cor(PR), t.cor(PRE, t.n[..., 1] < -.5), t.img)[-1], .62)
# ---- gorro de bico: cada anel tem frente, costas, lado, centro, meia largura e desvio do bico
AN = SV([(935, 264, 1100, 246, 217, 5, 96, -16), (943, 226, 1097, 214, 190, 13, 76, -9), (962, 188, 1090, 184, 165, 21, 58, 2), (990, 154, 1085, 160, 141, 32, 40, 14), (1024, 126, 1086, 140, 123, 45, 26, 32), (1060, 107, 1094, 124, 109, 62, 14, 52), (1090, 98, 1104, 110, 100, 80, 6, 76)], 2); TH = np.linspace(-np.pi, np.pi, 25)
def anel(q, e=1., dy=0.):
    Xf, Yf, Xb, Yb, Yl, A, w, Af = q; L = []; Xm = (Xf + Xb) / 2
    for g in TH: c, s = np.cos(g), np.sin(g); fr, tr = max(s, 0), max(-s, 0); L.append(p(A + w * e * np.sign(c) * abs(c) ** .9 + (Af - A) * fr ** 3, Xm - (Xb - Xf) / 2 * e * np.sign(s) * abs(s) ** (1.15 if s > 0 else .95), Yl + (Yf - Yl) * (1 - abs(c) ** .9 if s > 0 else 0) + (Yb - Yl) * tr ** 1.6 + dy))
    return L
def solta(o, L, f, dens): G = np.array(L); W = np.zeros((*G.shape[:2], 2)); W[..., 0] = 1; couro(m, [o, 'cabeca'], G, W, f, dens, tuple(G.mean((0, 1)))); m.pecas[-1].update(par=False, livre=True)
def gor(t): Y = R.Y(t.y); g = ang(t); t.cor(VM); t.cor(VME, (g < -14) & (g > -166)); t.cor(CR, abs(g - 90) < I(Y, [100, 112, 140, 190, 262], [30, 17, 10, 7, 5.4])); return t.img
solta('gorro', [anel(q) for q in AN] + [[p(84, 1100, 100)] * len(TH)], gor, 2.2); solta('gorro', [anel(AN[0], .74, -14), anel(AN[0], .94, 1), anel(AN[0])], lambda t: t.cor(FOR).img, 1.2)
def pon(t): t.cor(VM); g = ang(t); t.cor(VME, (g < -30) & (g > -150)); return t.img
cobra(P, ('gorro', 'fita1', 'fita2'), [(62, 1080, 122, 14), (76, 1098, 124, 24), (98, 1120, 121, 23), (118, 1140, 126, 19), (134, 1158, 140, 16), (150, 1176, 157, 13), (170, 1197, 150, 10.4), (188, 1215, 138, 8), (206, 1234, 140, 5), (221, 1248, 149, 0)], (.34, .62), pon, 10, .55, (.6, .2, 1))
# ---- patinhas: dorso redondo, tres dedos e membrana vermelha recortada
mc('asa', [(60, 998, 354, 20), (74, 974, 347, 28), (91, 948, 348, 34), (93, 928, 354, 31), (93, 915, 361, 14), (93, 911, 365, 2)], preto, .74, True, 10)
for a, X, Y in ((68, 922, 379), (93, 906, 383), (118, 922, 379)): mc('asa', [(92 + (a - 92) * .55, X + 16, 350, 14), (a, X + 5, 361, 11), (a + (a - 92) * .12, X, Y, 0)], preto, .8, True, 7)
vela(P, 'asa', [(56, 950, 356), (68, 936, 354), (80, 928, 354), (92, 925, 354), (104, 928, 354), (116, 936, 354), (128, 950, 356)], [(52, 940, 386), (66, 928, 379), (80, 918, 382), (92, 912, 400), (104, 918, 382), (118, 928, 379), (134, 940, 386)], verm, 2.2, (0, -.2, 1), True, (0, .5, 1), 0, 2.4)
# ---- movimento: encolhe a mola, salta e bate as patas no chao
def mola(k, x=0., z=0.): return {'mola1': (0, 0, 13 * k + z), 'mola2': (10 * k + x, 0, -30 * k + z), 'corpo': (-6 * k + x, 0, 16 * k)}
def esp(f): a = S(f); return {**mola(.12 * a), 'base': (0, 0, 0), 'cabeca': (-2 * S(f, 1, -.1), 4 * S(f, 1, .3), 2 * a), 'gorro': (1.5 * S(f, 1, .15), 0, 1.5 * S(f, 1, .1)), 'fita1': (0, 4 * S(f, 1, -.1), 6 * S(f, 1, -.1)), 'fita2': (0, 5 * S(f, 1, -.2), 9 * S(f, 1, -.2)), **par('asa', 4 * a, 0, 5 * a), 'salto': 0.}
Z = esp(0); H_ = 430 * K; fz = lambda k: {'fita1': (0, 0, k), 'fita2': (0, 0, 1.3 * k)}
def anda(f): h, g = pula(f, 1); return {**mola(1.1 * g - .4 * h), 'base': (12 * h - 3 * g, 0, 0), 'cabeca': (-7 * h + 4 * g, 0, 3 * S(f)), 'gorro': (-4 * h, 0, 0), **fz(14 * h - 8 * g), **par('asa', -14 * h, 0, 26 * h - 8 * g), 'salto': .10 * H_ * h}
def vit(f): h, g = pula(f); return {**mola(1.2 * g - .4 * h), 'base': (0, 360 * f * f * (3 - 2 * f), 5 * S(f) * h), 'cabeca': (-9 * h, 0, 6 * S(f)), 'gorro': (-5 * h, 0, 0), **fz(18 * h - 8 * g), **par('asa', -30 * h, 0, 40 * h), 'salto': .16 * H_ * h}
fundo = {**Z, **mola(1.7, 4), 'cabeca': (10, 0, 0), 'gorro': (5, 0, 0), **fz(-14), **par('asa', 14, 0, -6)}
at = cena((0, Z), (.28, fundo), (.36, {**fundo, **mola(1.9, 5)}), (.47, {**Z, **mola(-.5), 'base': (16, 0, 0), 'pos': (0, 0, .20), 'salto': .30 * H_, 'cabeca': (-4, 0, 0), **fz(26), **par('asa', -70, 0, 22)}, 'cai'), (.58, {**fundo, 'base': (10, 0, 0), 'pos': (0, 0, .34), **par('asa', 34, 0, -4)}, 'bate'), (.76, {**Z, **mola(-.2), 'pos': (0, 0, .15)}), (1, Z))
da = cena((0, Z), (.14, {**Z, 'base': (-8, 0, 4), **mola(.4), 'cabeca': (-12, 12, 8), 'gorro': (-8, 0, 0), **fz(16), **par('asa', -20, 0, 28)}, 'bate'), (.34, {**Z, **mola(1.), 'cabeca': (10, 0, -6)}), (.55, {**Z, **mola(-.2), 'cabeca': (-3, 0, 2)}), (1, Z))
C_ = {**Z, 'base': (0, 0, 66), 'mola1': (0, 0, 0), 'mola2': (0, 0, 8), 'corpo': (0, 0, 6), 'cabeca': (0, 0, 4), 'gorro': (0, 0, -4), 'fita1': (0, 0, -30), 'fita2': (0, 0, -40), 'asa_E': (0, 0, -20), 'asa_D': (0, 0, -30)}
qu = cena((0, Z), (.10, {**Z, 'base': (-6, 0, 4), 'cabeca': (-12, 0, 8)}, 'bate'), (.28, {**Z, **mola(1.3), 'cabeca': (14, 0, -8)}), (.40, {**Z, **mola(.5), 'base': (0, 0, -8), 'cabeca': (8, 0, -8)}), (.58, C_, 'cai'), (.65, {**C_, 'base': (0, 0, 60), 'salto': .015 * H_}, 'bate'), (.74, C_, 'cai'), (1, C_))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {}, {}, dict(espera=2.2, andar=.8, ataque=1.3, dano=.9, vitoria=1.5, queda=2.), {}); m.voa = True
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); BO[:] = rv.pousa(m, cara, 62 * K, y_(303), 5 * K); BO[1] = uni(BO[1]); BO[2:] = eixos(BO[1], 0); OC, NO = rv.pousa(m, cara, 36 * K, y_(277), 6 * K); print('olho', OC, NO); NO = uni(NO * V(.85, .4, 1.1)); OC = OC + NO * 1.2 * K; A, B, GIRO = 20 * K, 20 * K, 18
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'bce8a8', _PR[0], '160e10', (-.018, .0012, .0024, .0034, .0040), oval=True)
MED = rv.medidas('saciventim', OC, NO, KO, dict(y=round(y_(311), 4), z=round(z_(936), 4), l=round(35 * K, 4), fim=round(z_(918), 4), k=.17, teto=round(y_(305), 4), pintada=0), iris=[[214, 246, 196], [180, 226, 158], [112, 172, 104]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 12, .0036, oval=True)
CARAS = rv.caras(dict(abre=1.8, bravo=1.1, pupila=.6, boca=1., sorriso=0), feliz=dict(boca=1., arco=.9, bravo=0, sorriso=0), animado=dict(boca=1., bravo=.5, sorriso=0), bravo=dict(bravo=1.5, boca=.8, sorriso=0), assustado=dict(abre=1.8, bravo=0, pupila=.3, boca=.9), piscadinha=dict(boca=1., sorriso=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.4), desconfiado=dict(boca=0, abre=.7), ferido=dict(boca=.6))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
