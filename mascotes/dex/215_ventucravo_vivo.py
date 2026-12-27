"""215 Ventucravo, crianca Cravofenda: bicho baixo e robusto, roxo-escuro, capuz em gomos que desce em V na testa, bigodes de marfim, olhos turquesa zangados, patas da frente em cone com divisa de marfim e grande membrana dorsal de arco vermelho numa vara. A arte mostra a boca redonda sempre aberta, cheia de dentes: o labio e um anel que estica com a mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=794)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cerbero import *
from chas_vivo import cranio
from corpos import *
from cenas import *
from vivo import couro, elip
from potro import mecha, corpo
_RX, _MF, _VM = ('562a4e', '3a1d38'), ('fdebd2', 'dcb894'), ('d4203e', '9a1630')
roxo, marfim = dupla(*_RX), dupla(*_MF); RX, RXE, MF, MFE, VE, VEE, TINTA_, GOE, BOC = map(c1, (*_RX, *_MF, *_VM, '160a16', '5a0c1c', 'b01c36'))
R = Regua(.0031, 1095, 501); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Ventucravo', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1150, 415), p(0, 1090, 415), p(0, 1052, 405), p(66, 1048, 420), p(78, 1038, 455), p(88, 1024, 488), p(50, 1156, 428), p(66, 1172, 462), p(70, 1186, 484))
m.osso('queixo', 'cabeca', p(0, 1000, 428)); m.osso('vela', 'cabeca', p(0, 1046, 366)); m.osso('asa', 'vela', p(8, 1080, 330), True)
# ---- corpo de cintas
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, t.n[..., 1] < -.4); u = X - .16 * (Y - 420)
    for x0, w in ((1102, 9), (1138, 9)): q = abs(u - x0) < w; t.cor(MF, q); t.cor(MFE, q & (t.n[..., 1] < -.1))
    b = (X < 1100) & (Y > 432 + .5 * np.clip(a - 14, 0, 99)); t.cor(MF, b); t.cor(MFE, b & ((t.n[..., 1] < -.55) | (abs(Y - 456 + .35 * a) < 1.6))); return t.img
corpo(m, R, [(1200, 432, 1200, 432, 0), (1194, 408, 1190, 456, 28 * K), (1168, 386, 1164, 468, 46 * K), (1130, 372, 1130, 470, 52 * K), (1092, 374, 1092, 472, 53 * K), (1056, 382, 1054, 472, 54 * K), (1026, 392, 1022, 466, 46 * K), (1008, 408, 1006, 450, 28 * K), (1002, 428, 1002, 428, 0)], (2, 3.6), (90, 91), pele, 1.7)
# ---- cabeca; atras do labio a pele e o fundo da boca
L_ = [(350, 1016, 1016, 0), (353, 1042, 1000, 21), (361, 1057, 983, 38), (375, 1064, 968, 55), (390, 1064, 962, 62), (405, 1060, 964, 60), (418, 1055, 972, 55), (430, 1048, 979, 49), (442, 1040, 984, 41), (452, 1030, 990, 28), (459, 1010, 1010, 0)]
BY, BX = 434, 976
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1010; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.5) | (X > 1040) | (f & (a < 48) & (Y > 404 - .5 * a) & (Y < 422 - .2 * a)))
    b = poli(a, Y, [(0, 420), (24, 420), (38, 416), (50, 400), (70, 384), (70, 470), (0, 470)]) & (X < 1040); t.cor(MF, b); t.cor(MFE, b & (t.n[..., 1] < -.75))
    t.cor(GOE, f & ((a / 29) ** 2 + ((Y - BY) / 16.5) ** 2 < 1)); return t.img
cranio(m, R, L_, cara, 3.2); m.pecas[-1]['espelho'] = True
# ---- capuz em gomos, com aba em V sobre os olhos
LL = np.array([(y, (b + f) / 2, (b - f) / 2, w) for y, b, f, w in L_[:7]], float); ab = lambda f: np.interp(f, [0, 12, 30, 48, 70, 95, 130, 180], [420, 412, 400, 389, 381, 381, 380, 378])
def ca(f, s):
    Y = 342 + (ab(f) - 342) * s ** 1.6; q = [np.interp(Y + 4, LL[:, 0], LL[:, i]) for i in (1, 2, 3)]; g = 5.5 + 2.2 * abs(np.cos(np.radians(f * 2.2))); r = np.radians(f); k = min(1, s * 4)
    return p(max(0, (q[2] + g * k) * np.sin(r)) if 0 < f < 180 else 0, q[0] - (q[1] + g * k) * np.cos(r), Y)
def capuz(t): t.cor(RX); g = t.c * 180; t.cor(RXE, (t.r > .30) & (np.minimum.reduce([abs(g - x) for x in (0, 38, 82, 124)]) < 1.7) | (t.r > .955)); return t.img
chapa(m, 'cabeca', [[ca(f, s) for f in np.linspace(0, 180, 17)] for s in (.03, .3, .55, .78, 1)], 3.4 * K, capuz, (0, 1, .3), True, 2.)
# ---- bigodes de marfim em pontas
for q in ([(44, 996, 408, 15), (68, 1018, 396, 13), (95, 1052, 385, 0)], [(46, 998, 416, 16), (70, 1018, 412, 12), (94, 1048, 411, 0)], [(40, 992, 428, 15), (58, 1008, 428, 11), (76, 1032, 429, 0)], [(28, 996, 414, 10), (50, 994, 404, 11), (70, 1012, 392, 5), (78, 1024, 386, 0)]): mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], marfim, .6, True, 7, 1.3, 2)
# ---- labio em anel: a metade de baixo segue a mandibula
AN = [(33, 20, 996), (34, 21, 982), (33, 20, 970), (30.5, 17.6, 964), (27.5, 14.6, 963), (25.5, 13, 968), (25, 13, 984)]; N_ = 20; th = np.linspace(0, 2 * np.pi, N_ + 1)
G = np.array([[p(w * np.sin(g), X - 4 * np.cos(g) + 5 * np.sin(g) ** 2, BY - h * np.cos(g)) for g in th] for w, h, X in AN]); w1 = np.clip(.5 - .9 * np.cos(th), 0, 1); W = np.zeros((*G.shape[:2], 2)); W[..., 1] = w1; W[..., 0] = 1 - w1
def labio(t): t.cor(MF); t.cor(MFE, (t.n[..., 1] < -.55) & (R.X(t.z) < 990)); d = t.v > .66; t.cor(BOC, d); t.cor(GOE, d & (R.X(t.z) > 975)); return t.img
couro(m, ['cabeca', 'queixo'], G, W, labio, 2., tuple(G.mean((0, 1)))); m.pecas[-1].update(par=False, livre=True)
for g, h in [(g, h) for g, h in ((0, 6), (24, 8), (48, 7), (74, 6), (106, 6), (132, 7.5), (156, 8), (180, 6))]:
    r = np.radians(g); c = V(27.4 * np.sin(r), 0, 0); q = lambda k, dx=0: p(26.6 * k * np.sin(r), 966 + dx - 4 * np.cos(r) + 5 * np.sin(r) ** 2, BY - 14 * k * np.cos(r)); cc = V(*q(1)); dd = uni(V(-np.sin(r) * .8, -np.cos(r), 0)); m.tubo('cabeca' if g < 90 else 'queixo', [(*cc, 3.3 * K, 3.3 * K), (*(cc + dd * h * K), 0, 0)], marfim, 5, (0, 0, 1), 0 < g < 180, 1., livre=g in (0, 180), tampa=False)
m.tubo('queixo', [(*p(0, 990, 444), 15 * K, 2 * K), (*p(0, 978, 442), 17 * K, 3.4 * K), (*p(0, 970, 443), 11 * K, 2.6 * K), (*p(0, 967, 444), 0, 0)], lambda t: t.cor(VE).img, 8, (0, 1, 0), livre=True, tampa=False)
# ---- patas da frente em cone, com divisa
def fren(t):
    Y = R.Y(t.y); g = np.arccos(np.clip(volta(t, 14), -1, 1)); t.cor(RX); t.cor(RXE, (g > 1.7) | (Y > 498)); q = (Y > 446 + 26 * g) & (Y < 474 + 24 * g); t.cor(MF, q); t.cor(MFE, q & (volta(t, 100) > .72)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((52, 1056, 402, 16, 20), (62, 1052, 414, 26, 29), (72, 1046, 434, 32, 35), (80, 1036, 458, 36, 38), (86, 1027, 482, 39, 40), (88, 1024, 496, 40, 41), (88, 1024, 500, 38, 39), (88, 1024, 501, 0, 0))], (446, 482), fren, 1.7, 14)
# ---- patas de tras
def tras(t): t.cor(RX); t.cor(RXE, (volta(t, 210) > .5) | (R.Y(t.y) > 470)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((36, 1154, 402, 20, 26), (50, 1156, 420, 28, 35), (60, 1160, 442, 29, 35), (66, 1172, 462, 24, 28), (69, 1183, 477, 22, 25), (70, 1186, 490, 23, 27))], (458, 480), tras, 1.5, 12)
m.tubo('pe', [(*p(70, 1214, 490), 18 * K, 9 * K), (*p(70, 1200, 485), 26 * K, 15 * K), (*p(70, 1172, 486), 28 * K, 15 * K), (*p(70, 1154, 489), 26 * K, 11.5 * K)], roxo, 12, (0, 1, 0), True, 1.4)
for a, X, r in ((50, 1148, 10.5), (70, 1142, 11.5), (90, 1149, 10.5)): elip(m, 'pe', p(a, X, 501 - r * .95), (r * K, r * .95 * K, r * 1.35 * K), marfim, True, 9)
# ---- vara e membrana
m.tubo('vela', [(*p(0, 1030, 362), 7.4 * K, 7.4 * K), (*p(0, 1116, 274), 7.4 * K, 7.4 * K), (*p(0, 1121, 268.5), 5.6 * K, 5.6 * K), (*p(0, 1124, 265.5), 0, 0)], marfim, 10, (1, 0, 0), livre=True, dens=1.2)
S1 = suave(np.array([(0, 1121, 276), (24, 1128, 279), (48, 1140, 288), (74, 1158, 303), (100, 1181, 322), (120, 1199, 336), (138, 1214, 349)], float), 2); S2 = suave(np.array([(0, 1052, 384), (30, 1066, 386), (62, 1090, 382), (84, 1112, 374), (102, 1144, 362), (120, 1180, 354), (138, 1214, 350)], float), 2)
ARCO = [(-1, 314), (8, 310), (22, 299), (45, 293), (66, 298), (82, 310), (92, 326), (138, 349), (110, 345), (84, 344), (85, 334), (76, 322), (56, 314), (38, 315), (20, 323), (8, 334), (-1, 336)]
def memb(t): a, Y = abs(t.x) / K, R.Y(t.y); t.cor(RX); t.cor(RXE, t.r > .72); t.cor(VE, poli(a, Y, ARCO)); return t.img
ROD = lambda s: V(0, np.interp(s, [0, .8, 1], [1121, 1040, 1054]), np.interp(s, [0, .8, 1], [276, 357, 386]))
chapa(m, 'asa', [[p(*(((1 - s) * a + s * b) * min(1, i / 4) + ROD(s) * (1 - min(1, i / 4)) + V(0, 1, .4) * 16 * np.sin(np.pi * s) * np.sin(np.pi * min(1, i / 12)))) for i, (a, b) in enumerate(zip(S1, S2))] for s in (0, .2, .4, .6, .8, 1)], 2.4 * K, memb, (0, .2, 1), True, 2.4)
# ---- movimento: firma as patas, a vela pega vento e ele investe
def rajada(Z, pn, P):
    arma = {**P((0, 0, .06, 0), None, (.06, 0, .10, 0)), 'pos': (0, 0, -.16 * pn.L), 'baixa': .24, 'quadril': (6, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (10, 0, 0), 'vela': (24, 0, 0), **par('asa', 0, 16, 0)}
    bate = {**P((.06, 0, .38, 0), (.06, 0, .24, 0), (0, 0, -.28, 14)), 'pos': (0, 0, .14 * pn.L), 'leva': .10, 'baixa': .16, 'quadril': (-3, 0, 0), 'tronco': (-3, 0, 0), 'cabeca': (-14, 0, 0), 'vela': (-20, 0, 0), **par('asa', 0, -20, 8)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'baixa': .30, 'vela': (30, 0, 0)}), (.48, bate, 'bate'), (.66, {**bate, 'baixa': .20, 'vela': (-14, 0, 0)}), (.86, {**Z, 'baixa': .10}), (1, Z))
anima_quadrupede(m, 15, nuca=.5, queda='barriga', marcha='passo', mexe={'vela': (3, 0, 0), 'asa': (0, 4, 3)}, cenas=dict(ataque=rajada), extra=dict(vitoria=lambda f: par('asa', 0, -16 * abs(S(f)), 8 * abs(S(f)))), tempos=dict(ataque=1.4))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 24, 13.5 * K, 9.5 * K; OC, NO = rv.pousa(m, cara, 27 * K, R.p(0, 0, 407)[1], 7 * K); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '22c4a4', '8a5a80', '160a16', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('ventucravo', OC, NO, KO, dict(y=round(float(R.p(0, 0, BY)[1]), 4), z=round(float(R.p(0, 976, 0)[2]), 4), l=round(20 * K, 4), fim=round(float(R.p(0, 990, 0)[2]), 4), k=.12, teto=round(float(R.p(0, 0, 424)[1]), 4), pintada=0), iris=[[120, 244, 214], [34, 196, 164], [14, 116, 104]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14, sobe=.004)
CARAS = rv.caras(dict(abre=1.5, bravo=1., pupila=.55, sorriso=0, boca=.35), feliz=dict(boca=.5, sorriso=0, arco=.35), animado=dict(boca=.9, sorriso=0), bravo=dict(abre=1.45, bravo=1.5, boca=.9, sorriso=0), triste=dict(boca=.1, sorriso=0), assustado=dict(sorriso=0), piscadinha=dict(arco=.35, sorriso=0), dormindo=dict(boca=0, arco=.3, sorriso=0), desconfiado=dict(boca=0, sorriso=0), ferido=dict(boca=.2, sorriso=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
