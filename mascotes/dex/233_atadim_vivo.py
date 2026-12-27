"""233 Atadim, bebe: crocodilinho em gota, verde por cima e vermelho embaixo, enfaixado em tiras creme, vareta de bambu nas costas com no de pano, aba escura dobrada, corda verde e vermelha com bandeirinha em degraus e quatro pes de tira dobrada. A boca da ficha e um ziguezague em cada bochecha: so traco.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=774)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from vivo import *
from voo import molde, poli
from canino_vivo import corpo, olho_solto, plano
OV, KO = [], .37
_VD, _VM, _CR, _OU, _ES = ('338a68', '1e4d3b'), ('d2533c', '913127'), ('feecd1', 'd1a781'), ('eeb044', 'a8721c'), ('535765', '34374a')
verd, verm, creme, ouro, esc = (dupla(*c) for c in (_VD, _VM, _CR, _OU, _ES)); VD, VDE, VM, VME, CR, CRE, OU, OUE, ES, ESE, TINTA = map(c1, (*_VD, *_VM, *_CR, *_OU, *_ES, '1a1214'))
R = Regua(.0024, 1080, 462); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Atadim', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1150, 380), p(0, 1080, 380), p(0, 1020, 385), p(44, 1016, 424), p(45, 1006, 436), p(46, 1000, 450), p(44, 1166, 422), p(45, 1160, 436), p(46, 1154, 450))
m.osso('cauda1', 'tronco', p(0, 1112, 266)); m.osso('cauda2', 'cauda1', p(3, 1155, 216)); m.osso('cauda3', 'cauda2', p(6, 1208, 212))
# ---- corpo em gota, do focinho a ponta da cauda: (X alto, Y alto, X baixo, Y baixo, meia largura)
BASE = [(907, 389, 907, 400, 0), (909, 381, 912, 410, 27), (916, 375, 924, 422, 45), (930, 370, 940, 431, 60), (945, 362, 956, 437, 72), (960, 338, 971, 441, 82), (976, 321, 986, 444, 91), (1002, 304, 1008, 447, 100), (1042, 291, 1043, 449, 107), (1085, 284, 1085, 450, 109), (1126, 285, 1130, 448, 105), (1166, 300, 1166, 441, 92), (1206, 318, 1200, 428, 70), (1241, 335, 1233, 410, 43), (1266, 348, 1259, 387, 19), (1283, 358, 1283, 358, 0)]; L = suave(np.array(BASE, float), 2).clip(0)
def anel(q, n=21): return [(q[4] * np.sin(g) ** .88 if 0 < g < 3.14 else 0, (q[0] + q[2]) / 2 + (q[0] - q[2]) / 2 * np.cos(g), (q[1] + q[3]) / 2 + (q[1] - q[3]) / 2 * np.cos(g)) for g in np.linspace(0, np.pi, n)]
def faixas(X, Y, a):
    i = lambda P: np.interp(Y, [q[0] for q in P], [q[1] for q in P])
    cr = np.zeros(X.shape, bool); red = (Y > np.interp(X, [905, 930, 985, 1058, 1100, 1145, 1200, 1240], [419, 426, 417, 392, 410, 405, 418, 418])); frente = X < i([(326, 1015), (365, 1043), (392, 1058), (434, 1066)])
    olhos = np.interp(X, [907, 941, 978, 1043, 1060], [377, 367, 391, 365, 360]); foc = np.where(X < 978, 366 + .56 * a, olhos); foc = np.where(X < 978, np.minimum(np.maximum(foc, 362), np.interp(a, [0, 25, 52, 82, 99], [373, 375, 390, 365, 358]) + 400 * (a > 200)), foc)
    cr |= frente & ~red & (Y > foc)
    testa = np.interp(a, [0, 14, 35, 60, 90, 109], [356, 340, 322, 310, 316, 330]); lado = np.interp(X, [958, 1015, 1060, 1110], [350, 325, 312, 312]); alto = np.interp(X, [945, 990, 1040, 1110], [330, 304, 292, 288])
    cr |= (X < 1100) & (Y < np.where(X < 990, np.minimum(testa, lado + 6), lado))
    e = i([(326, 1015), (365, 1043), (392, 1058), (434, 1066)]); d = i([(317, 1050), (350, 1080), (375, 1093), (400, 1096)]); cr |= (X > e) & (X < d) & (Y > 316)
    cr |= (X > 1090) & (X < 1215) & (Y > np.interp(X, [1100, 1135, 1195], [392, 375, 338])) & (Y < np.interp(X, [1100, 1115, 1207], [424, 418, 372])); cr |= (X > 1226 + .10 * abs(Y - 356)) & (X < 1250 + .10 * abs(Y - 356)) & (Y < 354 + .42 * a)
    return cr, red
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; cr, red = faixas(X, Y, a); t.cor(VD); t.cor(VDE, (Y > 388) & (X > 1100)); t.cor(VM, red); t.cor(VME, red & (t.n[..., 1] < -.62)); t.cor(CR, cr & ~red); t.cor(CRE, cr & ~red & (t.n[..., 1] < -.42))
    t.cor(TINTA, (X < 945) & (((a - 16) * .8 + (Y - 385) * .5) ** 2 / 9 + ((Y - 385) * .8 - (a - 16) * .5) ** 2 / 40 < 1) & (Y < 397) & (a > 8))
    Z = [(22, 412), (33, 401), (44, 407), (55, 396)]      # ziguezague da boca
    for (a0, y0), (a1, y1) in zip(Z, Z[1:]): k = np.clip(((a - a0) * (a1 - a0) + (Y - y0) * (y1 - y0)) / ((a1 - a0) ** 2 + (y1 - y0) ** 2), 0, 1); t.cor(TINTA, (X < 975) & (np.hypot(a - a0 - k * (a1 - a0), Y - y0 - k * (y1 - y0)) < 1.35))
    olho_solto(t, OV, KO, 'a45ccc', '1a1214', 'fffaf4'); return t.img
corpo(m, R, [(*q[:4], q[4] * K) for q in BASE[::-1]], (2.5, 4.5), (6.4, 7.8), pele, 2.6)
# ---- tiras em relevo que dao a volta na barriga
def volta(E, D, s=3.6):      # E, D = beiras (Y, X) de cima para baixo, no perfil; da a volta por baixo e por cima
    H = [q for q in E]; Ys = np.linspace(H[0][0], H[-1][0], 13); xe, xd = (np.interp(Ys, [q[0] for q in P], [q[1] for q in P]) for P in (E, D)); G = []
    def ponto(X, Y):
        i = np.array([q[0] for q in L]); q = np.array([np.interp(X, i, L[:, c]) for c in range(5)]); A = np.array(anel(q, 41)); j = np.argmin(abs(A[:, 2] - Y)); a = A[j, 0]; c_ = (q[1] + q[3]) / 2; n = np.array([a / q[4] ** 1, (Y - c_) / ((q[3] - q[1]) / 2)]); n = n / (np.hypot(*n) + 1e-6); return a + n[0] * s, X, Y + n[1] * s
    for Y, a, b in zip(Ys, xe, xd): G.append([p(*ponto(a * (1 - f) + b * f, Y)) for f in (0, .33, .67, 1)])
    return G
def tira(t): t.cor(CR); t.cor(CRE, (t.r > .74) | (abs(t.c - .5 + .3 * (t.r - .5)) < .025) & (t.r > .1) | (t.c > .995)); return t.img
chapa(m, 'tronco', volta([(286, 1078), (300, 1086), (340, 1099), (375, 1097), (415, 1081), (450, 1052)], [(286, 1112), (300, 1118), (345, 1136), (385, 1131), (420, 1111), (450, 1084)]), 4.2 * K, tira, (1, 0, 0), True, 2.)
chapa(m, 'quadril', volta([(320, 1186), (335, 1191), (362, 1206), (385, 1207), (418, 1199), (434, 1184)], [(324, 1218), (335, 1232), (370, 1239), (400, 1231), (418, 1222), (430, 1210)]), 4 * K, tira, (1, 0, 0), True, 2.)
# ---- vareta de bambu, no de pano e aba escura
friso(m, 'tronco', [p(0, X, Y) for X, Y in suave(np.array([(1090, 276), (1112, 278), (1136, 285), (1162, 298)], float), 2)], 7.4 * K, ouro, False, 9)
def sobre(a, X, s):      # ponto da pele em cima do lombo, a uma distancia do meio, levantado s
    q = np.array([np.interp(X, L[:, 0], L[:, c]) for c in range(5)]); A = np.array(anel(q, 81))[:41]; j = np.argmin(abs(A[:, 0] - a)); c_, h = (q[1] + q[3]) / 2, (q[3] - q[1]) / 2; n = np.array([a / q[4], (A[j, 2] - c_) / h]); n = n / np.hypot(*n); return a + n[0] * s, X, A[j, 2] + n[1] * s
ARCO = [sobre(a, X, s) for a, X, s in suave(np.array([(6, 1080, 8), (28, 1062, 8), (50, 1040, 7), (70, 1018, 6), (84, 1002, 4), (90, 994, -4)], float), 2)]
friso(m, 'tronco', [p(*q) for q in ARCO], 7.2 * K, ouro, True, 9)      # de frente a vareta e um arco: um braco para cada lado
def noz(o, c, eixo, r, n=3, cor=creme, par=False, passo=.72):
    c, e = V(*c), uni(V(*eixo)); f = V(0, 0, 1) if abs(e[2]) < .8 else V(0, 1, 0)
    for i in range(n): b = c + e * r * passo * (i - (n - 1) / 2); m.tubo(o, [(*(b + e * r * s), r * w, r * w) for s, w in ((-.46, .66), (-.2, 1), (.2, 1), (.46, .66))], cor, 10, tuple(f), par, livre=not par, tang=[tuple(e)] * 4, dens=.9)
noz('tronco', p(*ARCO[5]), np.array(p(*ARCO[6])) - np.array(p(*ARCO[4])), 10 * K, 2, ouro, True, .6)
def pano(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.25); return t.img
noz('tronco', p(0, 1088, 275), (1, 0, 0), 14.5 * K, 3, pano, passo=.92); elip(m, 'tronco', p(0, 1111, 270), (15 * K, 13 * K, 14 * K), pano, False, 12)
friso(m, 'tronco', [p(*q) for q in suave(np.array([(-33, 1112, 297), (-24, 1108, 279), (-9, 1102, 264), (9, 1098, 262), (24, 1094, 276), (33, 1090, 296)], float), 2)], 6.2 * K, pano, False, 9)
def aba(t): t.cor(ES); t.cor(ESE, (t.c > .995) | (t.r > .80) | (abs(t.c - .5) > .40)); return t.img
AB = []
for f in np.linspace(0, 1, 7):
    X = 1156 + 88 * f; q = np.array([np.interp(X, L[:, 0], L[:, c]) for c in range(5)]); topo = np.interp(f, [0, .3, 1], [277, 290, 327]); w = np.interp(f, [0, .5, 1], [74, 62, 34]); yb = 331; AB.append([p(s * w * abs(s) ** -.0 if s else 0, X + 2 * abs(s), topo + (yb - topo) * (1 - np.sqrt(max(0, 1 - s * s * .96))) ** .85) for s in np.linspace(-1, 1, 11)])
chapa(m, 'tronco', AB, 4 * K, aba, (0, 1, 0), False, 1.8)
# ---- corda de dois cabos e bandeirinha
EX = suave(np.array([(0, 1110, 262), (0, 1121, 249), (1, 1131, 233), (2, 1145, 219), (3, 1163, 214), (4, 1184, 217), (6, 1206, 213)], float), 5); NE = len(EX) - 1; T = uni(np.gradient(EX, axis=0)); U = uni(np.cross(T, V(1, 0, 0))); JC = 16
for j, cor in enumerate((verd, verm)):
    P = [p(*(q + (V(1, 0, 0) * np.cos(g) + u * np.sin(g)) * 4.3)) for i, (q, u) in enumerate(zip(EX, U)) for g in [np.pi * j + 2 * np.pi * 4 * i / NE]]; friso(m, 'cauda1', P[:JC + 1], 4.9 * K, cor, False, 7); friso(m, 'cauda2', P[JC:], 4.9 * K, cor, False, 7)
noz('cauda3', p(6, 1209, 212), (.3, .1, -1), 7.6 * K, 1, ouro)
TX = [0, .14, .30, .46, .62, .78, .92, 1.]; O, Ud, Vd = np.array((8, 1211, 211.)), np.array((-58, 62, -48.)), np.array((-4, 14, 40.))      # bandeira: comprimento e largura
sup, inf = [-.38, -.62, -.70, -.68, -.66, -.62, -.60, -.58], [.34, .36, .52, .40, .56, .30, .36, -.10]
def band(t):
    c, r = t.c, t.r; g = .5 + .09 * (np.floor(c * 6) % 2 * 2 - 1) - .10 * c; t.cor(VM); t.cor(CR, r < g + .16); t.cor(ES, r < g - .17); t.cor(CR, (c > .74) & (r < .30)); t.cor(CRE, (abs(r - g + .17) < .012)); return t.img
chapa(m, 'cauda3', [[p(*(O + Ud * u + Vd * (a * (1 - f) + b * f))) for u, a, b in zip(TX, sup, inf)] for f in (0, .33, .67, 1)], 3.4 * K, band, (1, 0, 1), False, 2.4)
# ---- pes de tira dobrada
def pe(t): t.cor(CR); t.cor(CRE, (t.r > .82) | (t.c > .995)); return t.img
for o, X0, X1 in (('mao', 1020, 994), ('pe', 1168, 1152)):
    G = [[(27, X - 17, Y), (44, X - 20, Y), (62, X - 17, Y), (65, X + 2, Y), (62, X + 19, Y), (44, X + 21, Y), (27, X + 19, Y), (24, X + 2, Y), (27, X - 17, Y)] for X, Y in ((X0, 424), ((X0 + X1) / 2, 443), (X1, 460.5))]
    C = lambda X, Y: [(45, X, Y)] * 9; G = [C(X0, 424)] + G + [C(X1, 461)]; m.pecas.append(dict(osso=o, P=np.array([[p(*q) for q in g] for g in G]), n=8, pinta=lambda t: (t.cor(CR), t.cor(CRE, (t.n[..., 2] < -.4) | (R.Y(t.y) < 436) | (t.n[..., 1] < -.8)), t.img)[-1], par=True, dens=1.6, tampa=False, livre=False, solido=True))
for o, q in (('braco', (44, 1017, 420)), ('antebraco', (45, 1010, 436)), ('coxa', (44, 1167, 420)), ('canela', (45, 1162, 436))): elip(m, o, p(*q), (13 * K, 9 * K, 11 * K), creme, True, 6)      # miolo da perna, dentro do pe
# ---- movimento: abaixa e da uma cabecada
anima_quadrupede(m, 15, bote='mordida', nuca=.5, rabo=8, queda='lado', mexe={'cauda1': (3, 0, 4), 'cauda2': (4, 5, 4), 'cauda3': (4, 10, 4)})
rv.separa_forro(m); rv.margem(m); guia = lambda t: t.img; molde(m, 'cabeca', [[p(*q) for q in anel(q)] for q in L], guia); OV[:] = rv.pousa(m, guia, 56 * K, R.p(0, 0, 368)[1], .035); m.pecas.pop(); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .4, 1))
MED = rv.medidas('atadim', OV[0], OV[1], KO, iris=[[206, 140, 236], [164, 84, 208], [92, 36, 132]], longe=4.2); MED['olho'] = plano(OV, 4)
CARAS = rv.caras(dict(abre=2., bravo=.05, pupila=1., boca=0, sorriso=0), dormindo=dict(arco=.4), feliz=dict(arco=1.))
for c_ in CARAS.values(): c_['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pele, MED, CARAS, folga=2))
