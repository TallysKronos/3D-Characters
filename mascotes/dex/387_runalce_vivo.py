"""387 Runalce, adulto: alce de pelo verde e pernas roxas, mascara e galhada creme em palma, juba comprida em mechas, armadura creme em voluta no ombro e no dorso, lua branca no flanco, grevas de prata, rabo comprido de fita e dois corvos-pipa presos na galhada por cordas de ouro. A arte nao mostra a boca aberta: nao tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=832)."""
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
_VE, _RX, _CR, _PT, _OU = ('26614e', '17403a'), ('5a4266', '3a2a48'), ('fdebd2', 'd0a68c'), ('d8d2e0', '9a92aa'), ('b08a50', '6e5230')
verde, roxo, creme, prata, ouro = (dupla(*c) for c in (_VE, _RX, _CR, _PT, _OU)); VE, VEE, RX, RXE, CR, CRE, PT, PTE, TINTA, LUA, CAS, CASE = map(c1, (*_VE, *_RX, *_CR, *_PT, '181224', 'f6f4fa', '3e3560', '29223f'))
R = Regua(.0094, 1095, 392); K = R.k; I = np.interp; m = Mascote('Runalce', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
quadrupede(m, p(0, 1132, 272), p(0, 1062, 272), p(0, 1044, 222), p(18, 1048, 284), p(19, 1054, 322), p(20, 1049, 368), p(15, 1136, 284), p(18, 1156, 325), p(19, 1165, 368))
m.osso('pipa', 'cabeca', p(48, 1087, 207), True); m.osso('orelha', 'cabeca', p(10, 1046, 209), True); m.osso('cauda1', 'quadril', p(0, 1148, 264)); m.osso('cauda2', 'cauda1', p(0, 1212, 302))
mc = lambda o, L, cor, h=.6, par=True, n=6, v=2: P.mc(o, L, cor, h, n, par, v)
# ---- corpo verde de barriga roxa e lua no flanco
BX, BT, BB, BW = [1022, 1030, 1050, 1075, 1105, 1130, 1147, 1154], [276, 262, 250, 252, 254, 256, 262, 274], [280, 300, 307, 304, 296, 301, 300, 284], [0, 16, 23, 22, 20, 20, 13, 0]
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VE); t.cor(VEE, t.n[..., 1] < -.35); t.cor(RX, (Y > 292) & (X > 1070) | (X > 1140) & (Y > 280)); t.cor(LUA, (a > 7) & (np.hypot(X - 1111, Y - 281) < 10) & (np.hypot(X - 1106.6, Y - 277.4) > 9.4) & (Y > 271)); return t.img
corpo(m, R, [(x, a, x, b, w * K) for x, a, b, w in zip(BX[::-1], BT[::-1], BB[::-1], BW[::-1])], (2.2, 4.), (30, 31), pele, 1.7)
def fundo(X, Y): t, b, w = I(X, BX, BT), I(X, BX, BB), I(X, BX, BW); q = np.clip((Y - (t + b) / 2) / ((b - t) / 2), -.97, .97); return w * (1 - q * q) ** .45
def pes_(t): t.cor(VE); t.cor(VEE, (t.n[..., 1] < -.4) | (t.n[..., 2] < -.75)); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((284, 1046, 20, 21), (264, 1047, 21, 22), (244, 1049, 17, 18), (226, 1047, 12.4, 14), (210, 1043, 9, 10.6))], pes_, 12, livre=True, tampa=False, dens=1.4)
# ---- armadura creme em voluta, colada no corpo
def faixa(L, cor=creme, o='tronco', folga=2.2):
    Q = SV(L, 3); d = np.gradient(Q[:, :2], axis=0); d /= np.hypot(*d.T)[:, None]; G = []
    for (X, Y, w), (dx, dy) in zip(Q, d): G.append([p(fundo(X - dy * w * h, Y + dx * w * h) + folga * (1 if abs(h) < .9 else .5), X - dy * w * h, Y + dx * w * h) for h in (-1, -.5, 0, .5, 1)])
    chapa(m, o, G, 1.8 * K, cor, (1, .3, 0), True, 1.7)
faixa([(1035, 304, .3), (1034, 290, 3.4), (1040, 278, 5.4), (1052, 271, 6.6), (1066, 273, 7.6), (1080, 270, 6.8), (1092, 262, 5.4), (1104, 256, .4)]); faixa([(1062, 272, 3), (1069, 281, 4), (1067, 291, 2.6), (1063, 299, .3)]); faixa([(1044, 276, 2), (1041, 288, 3), (1044, 299, 2.4), (1052, 309, .3)]); faixa([(1056, 266, 3), (1064, 260, 3), (1076, 256, .3)])
faixa([(1088, 268, 1), (1102, 262, 3), (1118, 262, 4), (1131, 268, 4.4), (1139, 279, 3.6), (1144, 291, 2.6), (1150, 304, .3)], creme, 'quadril')
mc('quadril', [(6, 1128, 259, 6), (7, 1140, 256, 5), (6, 1152, 251, 0)], creme, .5); mc('quadril', [(5, 1140, 262, 7), (6, 1152, 270, 5), (5, 1160, 284, 0)], verde, .5); mc('tronco', [(5, 1074, 253, 6), (6, 1090, 250, 4.6), (6, 1106, 246, 0)], verde, .5)
# ---- juba em mechas compridas
for o, q in (('cabeca', [(5, 1030, 226, 8), (9, 1018, 244, 8.4), (9, 1006, 258, 6), (8, 999, 274, 0)]), ('tronco', [(9, 1034, 238, 10), (16, 1020, 262, 10), (18, 1010, 281, 7), (15, 1015, 300, 0)]), ('tronco', [(13, 1040, 250, 11), (22, 1030, 278, 9.4), (25, 1027, 296, 6), (24, 1033, 315, 0)]), ('cabeca', [(10, 1046, 224, 8), (26, 1046, 238, 7), (38, 1048, 252, 0)]), ('tronco', [(13, 1044, 240, 11), (32, 1040, 258, 9), (45, 1040, 276, 6), (47, 1044, 291, 0)]),
    ('tronco', [(16, 1046, 254, 11), (32, 1044, 276, 8), (34, 1046, 299, 0)]), ('cabeca', [(5, 1054, 214, 7), (7, 1067, 223, 6), (8, 1084, 241, 0)]), ('tronco', [(5, 1058, 230, 9), (7, 1070, 240, 7), (8, 1084, 250, 0)]), ('cabeca', [(8, 1050, 212, 6), (18, 1056, 218, 5), (27, 1062, 230, 0)])): mc(o, q, pes_, .6)
mc('tronco', [(0, 1028, 250, 13), (0, 1022, 276, 12), (0, 1024, 298, 7), (0, 1031, 317, 0)], pes_, .7, False, 7); mc('cabeca', [(0, 1030, 232, 9), (0, 1020, 252, 9), (0, 1018, 276, 0)], pes_, .7, False, 7)
mc('cabeca', [(9.6, 1042, 216, 2.4), (14, 1038, 230, 5.4), (18, 1031, 246, 6), (20, 1024, 264, 4.6), (19, 1021, 282, 0)], creme, .8)
# ---- pernas, grevas de prata e cascos
def per(t): Y = R.Y(t.y); t.cor(RX); t.cor(RXE, t.n[..., 0] * np.sign(t.x) < -.55); t.cor(VE, (R.X(t.z) > 1100) & (Y < 291)); return t.img
def membro(o, L, J): perna(m, R, o, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, per, 1.6, 10)
membro(('braco', 'antebraco', 'mao'), [(15, 1048, 276, 10, 15), (17, 1050, 292, 9.6, 12), (18, 1053, 308, 7, 8.4), (19, 1054, 322, 6, 7), (19, 1054, 338, 4.6, 5.2), (19.6, 1052, 356, 5, 5.8), (20, 1048, 368, 6, 7), (20, 1046, 378, 7, 8)], (322, 364))
membro(('coxa', 'canela', 'pe'), [(12, 1132, 274, 11, 18), (15, 1138, 292, 11.6, 16), (17, 1147, 308, 8.6, 11.4), (18, 1155, 322, 6.4, 7.6), (18.4, 1159, 338, 4.8, 5.4), (19, 1163, 356, 5, 5.8), (19, 1165, 368, 6, 7), (19, 1164, 378, 7, 8)], (323, 364))
def gre(a, X):
    c, z = a * K, float(R.p(0, X, 0)[2])
    def f(t): Y = R.Y(t.y); t.cor(PT); t.cor(PTE, t.n[..., 0] * np.sign(t.x) < -.3); g = (np.degrees(np.arctan2(abs(t.x) - c, t.z - z)) + Y * 6) % 120; t.cor(CASE, (g < 26 * np.sin(np.pi * np.clip((Y - 350) / 27, 0, 1))) & (Y > 350)); return t.img
    return f
for o, a, X0, X1, Xc in (('mao', 20, 1052, 1045, 1040), ('pe', 19, 1162, 1165, 1161)):
    m.tubo(o, [(*p(a, X, Y), u * K, v * K) for Y, X, u, v in ((349, X0, 5.6, 6.4), (351, X0, 6.8, 7.6), (364, (X0 + X1) / 2, 7.4, 8.6), (374, X1, 9.4, 11), (379, X1 - 1, 10.6, 12.4), (377, X1 - 1, 8, 9))], gre(a, X1), 10, (0, 0, 1), True, 1.6, tampa=False)
    for d, X, h in ((0, X0 - 7, 12), (0, X0 + 7, 9), (6, X0, 10)): mc(o, [(a + d, X, 354, 4.4), (a + d * 1.1, X + (X - X0) * .12, 354 - h * .5, 3), (a + d * 1.2, X + (X - X0) * .3 + 1, 352 - h, 0)], prata, .7, True, 6, 1)
    casco(m, R, o, a * K, Xc + 2, 377, 392, (10 * K, 11 * K), (lambda t, c=a * K: (t.cor(CAS), t.cor(CASE, t.n[..., 0] * np.sign(t.x) < -.3), t.cor(TINTA, (abs(abs(t.x) - c) < .7 * K) & (t.n[..., 2] > .3)), t.img)[-1]), 5 * K)
# ---- cabeca de alce, mascara creme e orelhas
HX, HW, HT, HB = (1053, 1049, 1041, 1033, 1025, 1018, 1012, 1008.6), (0, 9.4, 12.4, 11.4, 9, 7, 6, 0), (209, 203, 201.4, 204.6, 210.6, 217, 222, 226.4), (215, 220, 223.6, 224.6, 227.4, 231.4, 232, 229.4)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.5)); t.cor(CR, Y < I(X, [1011, 1020, 1030, 1038, 1050], [219, 219.4, 214.6, 216, 219])); t.cor(CRE, (Y < I(X, [1011, 1020, 1030, 1038, 1050], [219, 219.4, 214.6, 216, 219])) & (abs(a - 5 - .16 * (X - 1020)) < .7) & (X < 1040)); d = np.hypot((X - 1025.6 - .2 * (Y - 213.6)) / 5.6, (Y - 213.4 + .22 * (X - 1026)) / 3.3) < 1; t.cor(RXE, d & (a > 6.4)); t.cor(TINTA, (X < 1016) & (np.hypot((X - 1012.4) / 1.5, (Y - 224.6) / 1.1) < 1) & (a > 2)); t.cor(TINTA, risco(X, Y, [(1009, 229, .5), (1015, 228.4, .6), (1022, 226, .3)]) & (a > 2)); return t.img
molde(m, 'cabeca', [[p(w * abs(np.sin(q)) ** .8, X, (yt + yb) / 2 - (yb - yt) / 2 * np.cos(q)) for q in np.radians(np.linspace(0, 180, 13))] for X, w, yt, yb in zip(*(np.array(suave(np.array([HX, HW, HT, HB]).T, 2)).T))], cara, 4.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
P.folha('orelha', [(9, 1046, 210, 2.4), (15, 1050, 208.6, 4.2), (21, 1055, 208, 3.4), (27, 1060, 206, .2)], (.4, .1, 1), lambda t: (t.cor(RX), t.cor(RXE, (t.c > .3) & (t.c < .7) & (t.r < .8)), t.img)[-1], 1.8, 1.4, True)
for o, q in (('cabeca', [(0, 1030, 206, 3.6), (0, 1036, 201, 3), (0, 1043, 194, 0)]), ('cabeca', [(5, 1034, 205, 3.6), (6, 1041, 200, 3), (7, 1050, 194, 0)]), ('cabeca', [(9, 1036, 210, 3.4), (12, 1046, 206, 2.8), (15, 1058, 203, 0)]), ('cabeca', [(10.4, 1038, 216, 3.4), (12, 1048, 217, 2.8), (14, 1060, 214, 0)])): mc(o, q, creme, .7, q[0][0] > 0, 6, 1)
# ---- galhada em palma
def gal(t): t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.35) | (t.n[..., 2] < -.8)); return t.img
mc('cabeca', [(7, 1044, 204, 4), (17, 1052, 205.4, 4.4), (29, 1064, 201, 5.4), (38, 1076, 193, 8.6), (41.4, 1084, 180, 9.4), (38, 1090, 167, 6.8), (32, 1090, 155.6, 5), (22, 1082, 148, 4.2), (10, 1068, 145, 3.4), (8.6, 1066, 145, 2.6)], gal, .5, True, 8, 3)
for q in ([(38, 1088, 168, 5), (45, 1094, 163, 3.4), (43, 1098, 154, 0)], [(43, 1084, 184, 6), (54, 1092, 184, 3.8), (57, 1102, 171, 0)], [(40, 1080, 194, 6), (52, 1086, 199, 3.6), (58, 1092, 193, 0)], [(36, 1080, 184, 5), (26, 1074, 184, 3.2), (18, 1068, 174, 0)], [(20, 1055, 205, 3.6), (17, 1055, 199, 2.4), (18, 1056, 192, 0)], [(39, 1078, 193, 6), (46, 1084, 200, 4), (48, 1087, 206, 2.6)]): mc('cabeca', q, gal, .56, True, 6)
def aro_(o, c, par=True, r=3.6): P.fio(o, [(c[0] + r * np.sin(g), c[1], c[2] - r * np.cos(g)) for g in np.linspace(0, 2 * np.pi, 11)], 1.3, ouro, par, 5, False); P.bola(o, c, 2.7, dupla('2a2438', '181224'), par, 7)
aro_('cabeca', (48, 1087, 207))
def queda_(o, A, B, h): A, B = np.array(A, float), np.array(B, float); P.fio(o, [tuple(A * (1 - s) + B * s + np.array((0, 0, 4 * h * s * (1 - s)))) for s in np.linspace(0, 1, 9)], 1., ouro, True, 5, False)
queda_('cabeca', (10, 1046, 211), (46, 1086, 209), 14); queda_('cabeca', (10, 1046, 212), (47, 1086, 210), 20)
# ---- corvos-pipa: um claro, um escuro, cada um no seu osso
CIMA = [(67, 182.4), (74, 180.4), (80, 182.4), (85, 187), (91, 187.6), (94, 180), (103, 179.6), (112, 182.6), (118, 186), (122, 189), (128, 195), (134, 202), (139, 208)]; BAIXO = [(67, 183), (74, 184.6), (80, 189), (85, 196), (90, 202.6), (96, 204), (106, 207.4), (115, 216), (122, 231), (115, 206), (120, 200.4), (130, 202.4), (139, 208.6)]
XC = lambda a: 1100 + (a - 86) * .62
for sg, o, cor, som, cl in ((1, 'pipa_E', '7468a8', '574c88', '8d83c0'), (-1, 'pipa_D', '3c3566', '272146', '57508a')):
    A, B, C = map(c1, (cor, som, cl))
    def cor_(t, A=A, B=B, C=C): a, Y = abs(t.x) / K, R.Y(t.y); t.cor(A); t.cor(B, (Y > 193 + .30 * (a - 86)) & (a > 86)); t.cor(C, (abs(Y - 184.4 - .012 * (a - 96) ** 2) < 1.2) & (a > 98)); t.cor(LUA, (np.hypot(a - 104, Y - 190) < 6.6) & (np.hypot(a - 100.6, Y - 187.4) > 6.2) & (a > 98)); t.cor(LUA, np.hypot(a - 74, Y - 182.4) < .9); return t.img
    vela(P, o, [(sg * a, XC(a), Y) for a, Y in CIMA], [(sg * a, XC(a), Y) for a, Y in BAIXO], cor_, 1.8, (.55 * sg, 0, .85), False, (0, .33, .67, 1), 0, 2.4)
aro_('pipa', (86, 1098, 195)); queda_('pipa', (49, 1088, 208), (86, 1098, 197), 13); queda_('pipa', (48, 1088, 209), (86, 1098, 198), 20)
for q in ([(86, 1099, 197), (91, 1101, 201), (94, 1102, 207)], [(86, 1099, 197), (84, 1098, 203), (85, 1098, 209)]): P.fio('pipa', q, .9, ouro, True, 5)
# ---- rabo comprido
def rab(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(VE); g = ang(t); t.cor(VEE, (g > 20) & (g < 70) | (g < -110)); t.cor(LUA, (abs(Y - 324) < 12) & (abs(X - 1210 - .05 * (Y - 324) ** 2) < 1.6)); return t.img
cobra(P, ('quadril', 'cauda1', 'cauda2'), [(0, 1138, 262, 4), (0, 1152, 266, 6.4), (0, 1172, 276, 9), (0, 1194, 284, 10.6), (0, 1210, 299, 10.6), (0, 1214, 320, 9.4), (0, 1204, 341, 7), (0, 1196, 358, 5), (0, 1198, 370, 2.6), (0, 1205, 378, 0)], (.08, .46), rab, 10, .62, (1, 0, 0))
# ---- movimento: trote nobre, investida de galhada
anima_quadrupede(m, 22, nuca=.1, bote='mordida', queda='barriga', marcha='passo', deitado={'quadril': (4, 0, 0), **par('braco', -62, 0, 12), **par('antebraco', -8), **par('mao', -8), **par('coxa', 66, 0, 14), **par('canela', 6), **par('pe', -44), 'cabeca': (8, 0, 6)}, mexe={'pipa': (2, 3, 3), 'orelha': (0, 4, 4), 'cauda1': (3, 6, 0), 'cauda2': (4, 9, 0)}, tempos=dict(espera=2.8, andar=1.05, ataque=1.3))
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 16, 5. * K, 2.7 * K; NO = uni(V(.80, .22, .56)); OC = V(*p(9.5, 1024.6, 213.4))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'c4e2f4', '181224', '181224', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('runalce', OC, NO, KO, iris=[[232, 246, 255], [186, 218, 240], [110, 150, 196]], longe=6.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8)
CARAS = rv.caras(dict(abre=1.6, bravo=.8, pupila=.55, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(bravo=0, pupila=.35), animado=dict(bravo=.3), triste=dict(bravo=.1), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so de traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
