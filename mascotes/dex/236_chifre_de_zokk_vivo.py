"""236 Chifre de Zokk, especial: ave-arraia de asas de pano azul e creme em vareta dourada, aro de vareta em volta da cara com nos verde-agua, sobrancelhas de pena, leques creme nas bochechas, bico amarelo curto e fechado, chifre grande listrado e duas folhas atras. Bico fechado em toda a ficha: sem boca.
Medidas lidas na ficha com regua (perfil para a esquerda; a frente, centro em X=1192, fica 205 pontos acima do perfil)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from vivo import *
from voo import anima_voa, molde, poli
import rosto_vivo as rv
_AZ, _CR, _CY, _OU, _SB, _CH = ('0a50c4', '05347e'), ('fbf0da', 'd9c2a0'), ('14c0d6', '0b85a6'), ('f8c440', 'c88a22'), ('4a62e0', '2c3fa4'), ('38358e', '1f1d5c')
azul, creme, cyan, ouro, sob, chif = (dupla(*c) for c in (_AZ, _CR, _CY, _OU, _SB, _CH)); AZ, AZE, CR, CRE, CY, CYE, OU, OUE, SB, SBE, CH, CHE, TINTA = map(c1, (*_AZ, *_CR, *_CY, *_OU, *_SB, *_CH, '0e1228'))
R = Regua(.0042, 1120, 420); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Chifre de Zokk', (1024, 1024), 15000, min_tri=300)
m.osso('corpo', None, p(0, 1130, 350)); m.osso('cabeca', 'corpo', p(0, 1090, 355)); m.osso('asa', 'corpo', p(80, 1125, 340), True); m.osso('cauda', 'corpo', p(28, 1218, 316), True)
def traco(u, v, pts, n=5):
    Q = suave(np.array(pts, float), n); d = np.zeros(np.shape(u), bool)
    for a, b in zip(Q, Q[1:]):
        e = b[:2] - a[:2]; k = np.clip(((u - a[0]) * e[0] + (v - a[1]) * e[1]) / (e @ e + 1e-9), 0, 1); d |= np.hypot(u - a[0] - k * e[0], v - a[1] - k * e[1]) < a[2] + k * (b[2] - a[2])
    return d
anel = lambda q, n=19: [p(q[4] * np.sin(g) ** .9 if 0 < g < 3.14 else 0, (q[0] + q[2]) / 2 + (q[0] - q[2]) / 2 * np.cos(g), (q[1] + q[3]) / 2 + (q[1] - q[3]) / 2 * np.cos(g)) for g in np.linspace(0, np.pi, n)]
def pele_(o, L, pinta, dens=2.): molde(m, o, [anel(q) for q in suave(np.array(L, float), 2).clip(0)], pinta, dens); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- corpo em gota atras do aro
def dorso(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AZ); t.cor(AZE, (t.n[..., 1] < .1) & (Y > 345)); t.cor(CR, (Y > 372) & (t.n[..., 1] < .2)); t.cor(CRE, (Y > 372) & (t.n[..., 1] < -.75)); t.cor(CY, (X < 1128) & (Y < 340) & (a > 26)); t.cor(AZE, (abs(a - 15 * (1 - abs(X - 1165) / 60)) < 1.1) & (Y < 340) & (X > 1105)); return t.img
pele_('corpo', [(1248, 334, 1248, 334, 0), (1236, 322, 1238, 346, 26), (1210, 314, 1212, 368, 42), (1175, 309, 1175, 390, 54), (1140, 306, 1138, 400, 64), (1112, 306, 1104, 402, 68), (1096, 316, 1088, 392, 58), (1090, 350, 1090, 350, 0)][::-1], dorso)
# ---- cabeca
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.6) | (abs(a - 12 - .3 * (Y - 380)) < .9) & (Y > 384)); t.cor(AZ, (Y < 356 + .16 * a) & (a < 44 - .3 * (Y - 340))); t.cor(CY, (Y < 326) & (a > 22)); t.cor(AZ, Y < 318); return t.img
pele_('cabeca', [(1019, 362, 1019, 362, 0), (1021, 346, 1024, 380, 17), (1030, 332, 1034, 392, 32), (1044, 316, 1048, 402, 45), (1062, 306, 1062, 405, 53), (1084, 304, 1082, 402, 56), (1104, 310, 1100, 392, 50), (1112, 345, 1112, 345, 0)], cara, 3.)
# ---- bico amarelo
def bico(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(OU); l = np.interp(X, [996, 1012, 1034], [378, 371, 369]); t.cor(OUE, Y > l); t.cor(TINTA, (abs(Y - l) < .8) & (X > 998)); t.cor(TINTA, (((X - 1019) / 2.2) ** 2 + ((Y - 358) / 1.3) ** 2 < 1)); return t.img
molde(m, 'cabeca', [[p(w * s, X, Yt + (Yb - Yt) * f) for s, f in ((0, 0), (.30, .06), (.62, .24), (1, .52), (.72, .82), (.34, .97), (0, 1))] for X, Yt, Yb, w in ((1036, 345, 383, 23), (1024, 346, 384, 22), (1014, 350, 383, 18), (1005, 356, 384, 12.5), (998, 365, 386, 7), (994, 375, 389, 2.6), (993, 390, 390, 0))], bico, 3.); m.pecas[-1]['solido'] = True
# ---- leques creme das bochechas
def leque_c(t): t.cor(CR); t.cor(CRE, (abs((t.c * 5) % 1 - .78) < .20) & (t.r > .25) | (t.c > .995)); return t.img
FO = [(66, 1078, 339), (81, 1092, 342), (73, 1084, 352), (71, 1082, 357), (84, 1092, 367), (74, 1082, 372), (68, 1078, 378), (68, 1078, 391), (56, 1068, 384), (49, 1064, 384), (43, 1060, 397), (38, 1056, 388), (32, 1052, 382)]
FI = suave(np.array([(40, 1046, 345), (37, 1040, 356), (32, 1034, 366), (24, 1032, 376)], float), 4)
chapa(m, 'cabeca', [[p(*(np.array(FI[i], float) * (1 - r) + np.array(o, float) * r - V(-3, 7, 0) * np.sin(np.pi * min(1, r * .8 + .1)))) for i, o in enumerate(FO)] for r in (0, .35, .7, 1)], 3.4 * K, leque_c, (.6, 0, 1), True, 2.2)
# ---- sobrancelhas de pena
def pena_s(t): t.cor(SB); t.cor(SBE, (t.r > .62) | (t.c > .995)); return t.img
def lam(L, U, pt, esp=4.5): chapa(m, 'cabeca', [[p(*(np.array(u, float) * (1 - f) + np.array(l, float) * f - V(-1.5, 4, 0) * np.sin(np.pi * f))) for u, l in zip(U, L)] for f in (0, .5, 1)], esp * K, pt, (.3, .4, 1), True, 2.4)
lam([(1, 1012, 354), (12, 1017, 346), (24, 1027, 339), (38, 1041, 333), (54, 1062, 326), (72, 1088, 316)], [(1, 1016, 338), (12, 1021, 332), (24, 1030, 328), (38, 1043, 323), (54, 1064, 317), (72, 1089, 315)], pena_s)
lam([(1, 1016, 340), (11, 1022, 334), (22, 1031, 329), (36, 1044, 322), (48, 1060, 305)], [(1, 1020, 328), (11, 1026, 322), (22, 1036, 314), (36, 1049, 306), (48, 1061, 303)], lambda t: (t.cor(AZ), t.cor(AZE, t.c > .995), t.img)[-1], 4)
# ---- chifre listrado
CF = suave(np.array([(1046, 344, 20, 13), (1057, 324, 27, 21), (1072, 304, 28, 25), (1092, 283, 24, 23), (1118, 263, 17, 18), (1146, 249, 11, 12), (1174, 241, 6, 6.6), (1197, 242, 0, 0)], float), 3).clip(0); CF[-3:, 2:] = [[3.6, 4], [1.8, 2], [0, 0]]; CP = np.array([p(0, X, Y) for X, Y in CF[:, :2]]); CT = uni(np.gradient(CP, axis=0)); NV = len(CF) - 1
def chifre_(t): X = R.X(t.z) - .55 * (R.Y(t.y) - 290); a = abs(t.x) / K; t.cor(CH); t.cor(CHE, (t.n[..., 1] < -.1) & (t.n[..., 2] < .3)); t.cor(CY, (a < 2.1) & (t.n[..., 2] > -.2) & (X < 1090)); d = (t.v > .30) & (t.v < .40) | (t.v > .60) & (t.v < .70) | (t.v > .80) & (t.v < .87); t.cor(CR, d); t.cor(CRE, d & (t.n[..., 1] < -.1)); return t.img
m.tubo('cabeca', [(*q, ra * K, r * K) for q, (X, Y, r, ra) in zip(CP, CF)], chifre_, 14, (0, 1, 0), livre=True, tampa=False, tang=list(CT), corte=[V(1, 0, 0)] * len(CP), dens=1.9)
# ---- aro de vareta em volta da cara e nos
fz = lambda o, L, r=4.2, par=True, n=2: friso(m, o, [p(*q) for q in suave(np.array(L, float), n)], r * K, ouro, par, 8)
fz('corpo', [(84, 1116, 338), (84, 1106, 358), (75, 1094, 380), (54, 1080, 397), (28, 1070, 407), (4, 1066, 411)]); fz('corpo', [(84, 1116, 338), (68, 1112, 320), (50, 1107, 308), (30, 1104, 302), (12, 1103, 300)]); fz('corpo', [(84, 1118, 338), (68, 1150, 330), (46, 1186, 322), (29, 1216, 316)], 3.8)
def no_(o, c, e, r, par=True, k=2):
    c, e = V(*c), uni(V(*e)); f = V(0, 0, 1) if abs(e[2]) < .8 else V(0, 1, 0)
    for i in range(k): b = c + e * r * .72 * (i - (k - 1) / 2); m.tubo(o, [(*(b + e * r * s), r * w, r * w) for s, w in ((-.46, .66), (-.2, 1), (.2, 1), (.46, .66))], cyan, 10, tuple(f), par, livre=not par, tang=[tuple(e)] * 4, dens=.8)
no_('corpo', p(84, 1116, 338), (.3, 1, .2), 9.5 * K); no_('corpo', p(0, 1066, 411), (1, 0, 0), 8.5 * K, False); no_('cauda', p(28, 1218, 316), (0, .1, -1), 8 * K)
# ---- folhas de tras
def folha_t(t): t.cor(CY); t.cor(CYE, t.c > .995); t.cor(CR, (t.c < .52)); return t.img
for A0, A1, w in (((30, 1224, 312), (58, 1262, 272), 11), ((26, 1226, 314), (40, 1294, 278), 11)):
    a, b = np.array(p(*A0)), np.array(p(*A1)); d = b - a; s = uni(np.cross(d, V(.55, .2, 1.))); chapa(m, 'cauda', [[a + d * f + s * w * K * h * k + V(0, 0, 2 * K) * (1 - k * k) for k in (-1, 0, 1)] for f, h in ((0, .15), (.25, .8), (.5, 1), (1, .04))], 3.4 * K, folha_t, (0, .2, 1), True, 1.8)
# ---- asas de pano
TP = np.array([(50, 1134, 330), (80, 1120, 338), (108, 1152, 322), (140, 1192, 304), (190, 1265, 291), (240, 1340, 276), (287, 1412, 254)], float); TQ = suave(TP, 3); cT = np.clip((TQ[:, 0] - 50) / 237, 0, 1)
BX = np.array([(0, 40, 1130, 396), (.09, 66, 1150, 409), (.175, 92, 1172, 417), (.285, 118, 1192, 407), (.42, 150, 1218, 401), (.56, 184, 1250, 400), (.68, 212, 1274, 377), (.80, 240, 1296, 353), (.90, 264, 1326, 332), (1, 288, 1410, 262)], float)
cc = np.unique(np.r_[np.linspace(0, 1, 11), BX[:, 0]]); rod = lambda c: np.array([np.interp(c, cT, TQ[:, i]) for i in range(3)]); bei = lambda c: np.array([np.interp(c, BX[:, 0], BX[:, i]) for i in (1, 2, 3)])
def asa(t):
    c, r = np.interp(t.c, np.linspace(0, 1, len(cc)), cc), t.r; t.cor(AZ); t.cor(AZE, (r < .30 - .1 * c) & (c < .42)); q = r > np.interp(c, [0, .12, .35, .50, .58, .64, .70], [.36, .42, .52, .52, .60, .86, 1.2]); t.cor(CR, q); t.cor(CRE, q & (abs(c - .12 - .05 * r) < .010) | q & (abs(c - .33) < .008))
    t.cor(CR, traco(c * 1.6, r, [(.66, .80, .10), (.80, .56, .075), (.94, .47, .06), (1.05, .56, .055), (1.04, .69, .04), (.96, .68, .015)])); t.cor(AZ, traco(c * 1.6, r, [(1.0, .92, .05), (.92, .78, .045), (.90, .66, .03), (.95, .60, .01)]))
    t.cor(CY, (c > .70) & (r > .30 + 1.1 * (.98 - c)) & (r < .30 + 3.2 * (.99 - c) + .1)); t.cor(CYE, (c > .90) & (r > .62))
    for k in (.60, .66): t.cor(CY, abs(c - k - .06 * (r - .24)) / .018 + abs(r - .25) / .10 < 1)
    t.cor(AZE, (t.c > .995)); return t.img
GA = chapa(m, 'asa', [[p(*(rod(c) * (1 - r) + bei(c) * r + V(0, 6, -5) * np.sin(np.pi * r) * (1 - .5 * c))) for c in cc] for r in (0, .25, .5, .75, 1)], 3 * K, asa, (0, .1, 1), True, 1.8); forro(m, 'asa', GA, (0, .1, 1), 4.6 * K, asa, True, 1.6)
friso(m, 'asa', [p(*q) for q in TQ[3:]], 4.6 * K, ouro, True, 8, ponta=False); D = np.array(p(*TP[4])) - np.array(p(*TP[2])); no_('asa', p(*TP[3]), D, 9.5 * K)
friso(m, 'asa', [p(*q) for q in suave(np.array([(140, 1194, 304), (108, 1168, 310), (78, 1142, 314), (54, 1126, 312)], float), 2)], 3.4 * K, ouro, True, 7)
def ponta_(t): t.cor(OU); t.cor(OUE, t.n[..., 1] < -.3); return t.img
elip(m, 'asa', p(288, 1413, 252), (6.4 * K, 8 * K, 6.4 * K), ponta_, True, 8)
for c in (.55, .78): a, b = np.array(p(*rod(c - .012))), np.array(p(*rod(c + .012))); m.tubo('asa', [(*(a * (1 - f) + b * f), r * K, r * K) for f, r in ((0, 5), (.2, 5.8), (.8, 5.8), (1, 5))], ouro, 8, (0, 0, 1), True, dens=.8)
# ---- movimento: mergulha de chifre
anima_voa(m, .30, bate=17., golpe='mergulho', queda='frente', deita={'corpo': (8, -16, 10), 'cabeca': (10, 14, 10), 'asa_E': (0, 0, -20), 'asa_D': (0, 0, 8)}, mexe={'cauda': (4, 0, 5)})
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 20, 12.5 * K, 9.5 * K; OC, NO = rv.pousa(m, cara, 24 * K, R.p(0, 0, 352)[1], .03); print('olho', OC, NO); NO = uni(NO * V(.8, .3, 1.1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '4ce8d8', '2a68dc', '0e1228', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('chifre_de_zokk', OC, NO, KO, iris=[[150, 255, 240], [48, 220, 208], [14, 132, 140]], longe=5.0); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 12, .006)
CARAS = rv.caras(dict(abre=1.5, bravo=.9, pupila=.6, boca=0, sorriso=0), bravo=dict(bravo=1.4), feliz=dict(arco=.5), piscadinha=dict(arco=.5), dormindo=dict(arco=.3))
for c_ in CARAS.values(): c_['boca'] = 0      # bico fechado
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
