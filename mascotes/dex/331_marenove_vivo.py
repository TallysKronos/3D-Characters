"""331 Marenove, adulto: guardiao dos mares sobre duas pernas encouracadas verde-azuladas fincadas na agua, chapeu-mascara creme riscado de carmim, olhos amarelos, barba de tentaculos com ponta listrada, corneta dourada de hastes trancadas na testa, concha espiral listrada nas costas com toldo de varetas, cordas e uma esfera violeta pendurada. A arte nao mostra boca: nao tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=857)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from lobo_vivo import volta
from maka import Molde, risco
import rosto_vivo as rv
from potro import mecha as pmecha
SV = lambda L, n=2: suave(np.array(L, float), n)
_CR, _VM, _VA, _OU, _VI, _AR = ('fcebe3', 'cfa9a6'), ('b44a5e', '7c2c42'), ('0f7084', '094350'), ('eab452', '945c23'), ('bd80da', '7d58a8'), ('5d6a88', '394260')
creme, carm, agua, ouro, viol, arde = (dupla(*c) for c in (_CR, _VM, _VA, _OU, _VI, _AR)); CR, CRE, CM, CME, AG, AGE, OU, OUE, VI, VIE, TINTA, FUNDO = map(c1, (*_CR, *_VM, *_VA, *_OU, *_VI, '1c1020', '4a2412'))
R = Regua(.0079, 1100, 461); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Marenove', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
m.osso('corpo', None, p(0, 1088, 385)); m.osso('perna', 'corpo', p(40, 1086, 380), True); m.osso('cabeca', 'corpo', p(0, 1084, 352)); m.osso('corneta', 'cabeca', p(0, 1060, 308)); m.osso('barba', 'cabeca', p(0, 1040, 352)); m.osso('chicote', 'cabeca', p(36, 1044, 342), True); m.osso('tenta', 'corpo', p(40, 1096, 354), True); m.osso('concha', 'corpo', p(0, 1120, 356)); m.osso('globo', 'concha', p(0, 1149, 234)); m.osso('faixa', 'perna', p(82, 1108, 392), True)
def mj(o, L, pinta, ach=.8, par=True, n=7, dens=1.3, v=2): pmecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in L], pinta, ach, par, n, dens, v)
# ---- concha espiral listrada
CC = SV([(0, 1086, 354, 27), (0, 1120, 357, 33), (0, 1160, 351, 38), (0, 1198, 330, 40), (0, 1224, 298, 38), (0, 1232, 264, 34), (0, 1222, 234, 28), (0, 1200, 216, 22), (0, 1172, 212, 16), (0, 1146, 221, 10), (0, 1126, 239, 5), (0, 1116, 260, 0)], 2); Pc = np.array([p(*q[:3]) for q in CC]); sc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Pc, axis=0), axis=1))]; sc /= sc[-1]
def listra(t): f = np.interp(t.v * (len(CC) - 1), range(len(CC)), sc) * (len(CC) - 1); q = (t.v * 11.5 + .10 * np.cos(t.u * 4 * np.pi)) % 1 < .47; e = t.n[..., 1] < -.45; t.cor(CR); t.cor(CRE, e); t.cor(CM, q); t.cor(CME, q & e); return t.img
m.tubo('concha', [(*q, r * K, r * K) for q, r in zip(Pc, CC[:, 3])], listra, 16, (1, 0, 0), livre=True, dens=1.3, tampa=False, tang=uni(np.gradient(Pc, axis=0)))
elip(m, 'corpo', p(0, 1090, 374), (40 * K, 27 * K, 34 * K), carm, False, 13)
# ---- cara e chapeu-mascara
FC, FR = V(*p(0, 1068, 347)), V(41, 30, 38) * K
def face(t): t.cor(CM); t.cor(CME, (t.n[..., 1] < -.3) | (R.Y(t.y) < 334)); return t.img
elip(m, 'cabeca', tuple(FC), tuple(FR), face, False, 15)
BE = SV([(1, 1021, 348), (15, 1023, 336.5), (31, 1034, 328), (49, 1055, 333), (60, 1070, 339), (84, 1096, 347), (60, 1110, 335), (46, 1134, 339), (28, 1166, 350)], 2); TO = SV([(1, 1028, 337), (7, 1036, 325), (11, 1047, 315), (13, 1060, 309), (13, 1073, 306), (13, 1088, 304), (11, 1106, 306), (7, 1126, 316), (1, 1160, 345)], 2)
def chap(t):
    t.cor(CR); t.cor(CRE, t.r > .93); k = t.c * 7.; f = abs(k % 1 - .5); t.cor(CM, (f < .17 * np.sin(np.pi * np.clip(t.r * .98 + .02, 0, 1)) ** .6 + .02) & (t.r < .90) & (t.c > .07) & (t.c < .97)); t.cor(CM, (t.c < .10) & (t.r < .55)); return t.img
G = [[p(*(TO[j] * (1 - r) + BE[j] * r + np.array((3, 0, -9)) * np.sin(np.pi * r))) for j in range(len(TO))] for r in np.linspace(0, 1, 6)]; chapa(m, 'cabeca', G, 4.4 * K, chap, (.3, 1, .3), True, 2.)
mj('cabeca', [(0, 1030, 336, 6), (0, 1046, 319, 11), (0, 1068, 311, 15), (0, 1094, 308, 15), (0, 1122, 317, 11), (0, 1160, 342, 0)], creme, 1.1, False, 8)
for L in ([(20, 1052, 317, 8), (23, 1048, 308, 5), (24, 1042, 297, 0)], [(26, 1092, 314, 9), (32, 1098, 305, 6), (38, 1110, 297, 0)], [(54, 1078, 334, 8), (72, 1092, 338, 7), (90, 1102, 346, 4), (97, 1106, 360, 0)]): mj('cabeca', L, creme, .8)
# ---- barba de tentaculos
def ponta(t): q = abs((t.v * 3.2 + .55 * abs(t.n[..., 0])) % 1 - .5) < .24; t.cor(AG); t.cor(VI, q); return t.img
mj('barba', [(0, 1046, 358, 15), (0, 1040, 380, 19), (0, 1041, 404, 13), (0, 1046, 430, 0)], ponta, 1.15, False, 10, 1.8)
def tent(t): t.cor(CR); t.cor(CRE, volta(t, 180) > .5); t.cor(CM, (t.v < .16)); return t.img
for L in ([(8, 1031, 350, 6), (13, 1025, 368, 8), (12, 1022, 388, 6.5), (4, 1024, 407, 0)], [(19, 1035, 349, 7), (30, 1027, 368, 8.4), (33, 1022, 390, 7), (24, 1022, 409, 0)], [(29, 1042, 347, 7), (45, 1034, 358, 8), (55, 1029, 374, 6.6), (50, 1028, 392, 0)], [(36, 1052, 344, 7), (58, 1046, 347, 7.6), (74, 1042, 356, 5.4), (80, 1042, 370, 0)]): mj('barba', L, tent, .85)
for L in ([(20, 1052, 372, 10), (30, 1050, 396, 9), (25, 1050, 426, 0)], [(38, 1062, 374, 9), (46, 1060, 392, 8), (42, 1058, 412, 0)]): mj('corpo', L, arde, .7)
def chic(t): t.cor(CR); t.cor(CM, volta(t, 180) > .25); return t.img
def tubo_(o, L, r, pinta, n=8, frente=(0, 1, 0), dens=1.2): Q = SV(L, 2); P = np.array([p(*q) for q in Q]); w = np.interp(np.linspace(0, 1, len(Q)), np.linspace(0, 1, len(r)), r) * K; m.tubo(o, [(*q, e, e) for q, e in zip(P, w)], pinta, n, frente, True, dens, tang=uni(np.gradient(P, axis=0)), tampa=False)
tubo_('chicote', [(40, 1062, 350), (58, 1034, 345), (78, 1006, 336), (96, 982, 344), (99, 969, 364), (87, 975, 388)], [6, 7, 6.4, 5.4, 3.6, 0], chic)
tubo_('tenta', [(34, 1088, 352), (54, 1128, 361), (66, 1164, 384), (74, 1200, 403), (82, 1232, 393), (88, 1254, 377), (94, 1272, 385), (94, 1266, 404)], [9, 9, 8.6, 7.6, 6.6, 5.4, 3.6, 0], chic)
# ---- pernas: braco listrado e couraca verde-agua que afina ate a agua
def bra(t): k = t.v * 4.6; q = (k % 1 > .5) & (k < 3.6); e = volta(t, 200) > .6; t.cor(CR); t.cor(CRE, e); t.cor(CM, q); t.cor(CME, q & e); t.cor(VI, k > 3.6); return t.img
BR = SV([(20, 1090, 372), (42, 1090, 374), (62, 1086, 384), (74, 1080, 398)], 2); Pb = np.array([p(*q) for q in BR]); m.tubo('perna', [(*q, w * K, w * K) for q, w in zip(Pb, np.linspace(22, 26, len(Pb)))], bra, 12, (0, 1, .3), True, 1.4, tang=uni(np.gradient(Pb, axis=0)))
LG = SV([(66, 1082, 380), (76, 1078, 394), (77, 1070, 412), (72, 1059, 432), (66, 1050, 450), (64, 1048, 461)], 2); Pl = np.array([p(*q) for q in LG]); Wl = np.interp(np.linspace(0, 1, len(LG)), [0, .12, .3, .5, .75, 1], [19, 28, 27, 18, 12.5, 12]); Tl = uni(np.gradient(Pl, axis=0)); Tl[-1] = (0, -1, 0)
def cour(t):
    f = volta(t, 0); g = volta(t, 180); l = volta(t, 90); t.cor(AG); t.cor(AGE, (g > .35)); h = np.clip((t.v - .10) / .5, 0, 1); t.cor(OU, (t.v < .10)); return t.img
m.tubo('perna', [(*q, w * K, w * K) for q, w in zip(Pl, Wl)], cour, 14, (0, .1, 1), True, 1.8, tang=Tl)
def gume(t): t.cor(AG); t.cor(AGE, t.n[..., 1] < -.35); return t.img
for L in ([(74, 1090, 390, 23), (80, 1112, 392, 19), (82, 1130, 406, 12), (78, 1132, 436, 0)], [(86, 1078, 392, 19), (102, 1082, 380, 14), (110, 1090, 362, 7), (106, 1098, 346, 0)], [(66, 1068, 400, 20), (48, 1056, 396, 15), (34, 1048, 404, 9), (27, 1046, 426, 0)], [(70, 1096, 384, 13), (74, 1118, 378, 10), (76, 1138, 392, 6), (74, 1144, 412, 0)]): mj('perna', L, gume, .8)
# estrela dourada da couraca: nervura da frente e dois bracos ate os ganchos
fr = lambda f, d=.4: (float(np.interp(f, L__, LG[:, 0])), float(np.interp(f, L__, LG[:, 1])) - float(np.interp(f, L__, Wl)) - d, float(np.interp(f, L__, LG[:, 2]))); L__ = np.linspace(0, 1, len(LG))
M.fio('perna', [fr(f) for f in np.linspace(.26, .86, 8)], np.linspace(4.6, .4, 8), ouro, True, 6); e0 = fr(.27)
M.fio('perna', SV([e0, (90, 1056, 389), (101, 1068, 377), (108, 1082, 361)], 2), np.linspace(4.6, .6, len(SV([e0] * 4, 2))), ouro, True, 6); M.fio('perna', SV([e0, (62, 1044, 390), (46, 1040, 393), (32, 1038, 404)], 2), np.linspace(4.6, .6, len(SV([e0] * 4, 2))), ouro, True, 6)
def fx(t): t.cor(AG); t.cor(VI, np.sin(t.r * 14) * .3 + .5 < t.c); return t.img
M.fita('faixa', SV([(82, 1112, 392, 4), (92, 1134, 402, 8), (98, 1158, 394, 9), (104, 1182, 402, 8), (112, 1206, 388, 4)], 2), (.75, .65, 0), fx, 2.4, True)
# ---- corneta: campanula aberta e hastes trancadas
N = uni(V(0, .13, .99)); C0 = V(*p(0, 976, 225)); UP = uni(np.cross(N, V(1, 0, 0))); UP = UP if UP[1] > 0 else -UP; PF = [(-44, 13), (-34, 17), (-24, 23), (-14, 32), (-5, 43), (-1, 50), (2, 52), (3, 50), (1, 46), (-4, 40), (-13, 29), (-23, 20), (-33, 14), (-36, .1)]
def bel(t): d = np.stack([t.x, t.y, t.z], -1) - C0; h = d @ N / K; r = np.linalg.norm(d - (d @ N)[..., None] * N, axis=-1) / K; dentro = t.v > .56; t.cor(OU); t.cor(OUE, ~dentro & (t.n[..., 1] < -.5)); t.cor(OUE, dentro & (r < 45)); t.cor(FUNDO, dentro & (r < 22)); return t.img
m.tubo('corneta', [(*(C0 + N * h * K), r * K, r * K) for h, r in PF], bel, 22, tuple(UP), livre=True, dens=1.4, tampa=False, tang=[tuple(N)] * len(PF))
EX = SV([(0, 1000, 230), (0, 1020, 236), (0, 1038, 251), (0, 1050, 272), (0, 1058, 294), (0, 1064, 316)], 2); Pe = np.array([p(*q) for q in EX]); Te = uni(np.gradient(Pe, axis=0)); L_ = np.linspace(0, 1, len(EX)); Re = np.interp(L_, [0, .25, .6, 1], [24, 18, 13, 9])
for i in range(5):
    P = [q + (V(1, 0, 0) * np.cos(g) + np.cross(tg, V(1, 0, 0)) * np.sin(g)) * r * K for q, tg, r, g in zip(Pe, Te, Re, 2 * np.pi * i / 5 + L_ * 3.4)]; m.tubo('corneta', [(*q, w * K, w * K) for q, w in zip(P, np.interp(L_, [0, .2, 1], [2, 5, 4.6]))], ouro, 6, (1, 0, 0), livre=True, dens=.9, tampa=False)
# ---- toldo de varetas
H = (0, 1187, 185); RY_ = np.array([[H, (30, 1156, 184), (60, 1122, 189), (80, 1088, 212), (95, 1063, 243)], [H, (28, 1170, 188), (52, 1150, 197), (70, 1130, 216), (80, 1116, 240)], [H, (24, 1190, 189), (45, 1188, 200), (60, 1182, 220), (68, 1178, 244)], [H, (16, 1208, 191), (32, 1218, 203), (44, 1230, 222), (52, 1240, 248)], [H, (0, 1216, 196), (0, 1243, 213), (0, 1266, 234), (0, 1284, 260)]], float)
C_ = np.linspace(0, 4, 21); G = []
for r in np.linspace(0, 1, 7):
    l = []
    for c in C_:
        w = np.sin(np.pi * (c % 1)) ** .8; q = r * (1 - .20 * w * r) * 4; j = min(int(q), 3); i = min(int(c), 3); f = c - i; g = q - j; A = RY_[i] * (1 - f) + RY_[i + 1] * f; l.append(p(*(A[j] * (1 - g) + A[j + 1] * g + np.array((0, 0, 2.4)) * w)))
    G.append(l)
def tol(t): k = t.c * 4; f = abs(k % 1 - .5) * 2; t.cor(AG); t.cor(AGE, f > .93); t.cor(VI, (k < 2) & (t.r > .22) & (t.r < .84 - .10 * (1 - f)) & (f < .74)); return t.img
chapa(m, 'concha', G, 3. * K, tol, (.4, 1, .1), True, 1.4)
for i, par_ in ((0, True), (4, False)): Q_ = SV([RY_[i][k] + np.array((0, 0, -2)) for k in range(5)], 2); M.fio('concha', Q_, np.interp(np.linspace(0, 1, len(Q_)), [0, .7, 1], [4.4, 4, 3.4] if i == 0 else [4.4, 4, .4]), ouro, par_, 7)
elip(m, 'concha', p(0, 1187, 183), (9 * K, 7 * K, 9 * K), ouro, False, 9); elip(m, 'concha', p(60, 1122, 187), (8 * K, 7 * K, 8 * K), ouro, True, 9); elip(m, 'concha', p(0, 1243, 211), (8 * K, 7 * K, 8 * K), ouro, False, 9); mj('concha', [(62, 1118, 186, 5), (68, 1130, 180, 3.6), (70, 1142, 180, 0)], ouro, 1., True, 6)
# cordas listradas e argolas
def cord(t): t.cor(AG); t.cor(VI, (t.v * 7 + t.u) % 1 < .5); return t.img
for A, B in (((95, 1063, 245), (58, 1102, 304)), ((48, 1128, 326), (41, 1205, 298))):
    M.fio('concha', [tuple(np.array(A) * (1 - f) + np.array(B) * f) for f in np.linspace(0, 1, 5)], 3.6, cord, True, 7, dens=1.8)
    for q in (A, B): elip(m, 'concha', p(*q), (6.4 * K, 6.4 * K, 6.4 * K), ouro, True, 9)
# esfera pendurada
M.fio('concha', SV([(4, 1185, 188), (19, 1174, 198), (23, 1160, 213), (12, 1151, 227), (0, 1149, 235)], 2), 3.6, ouro, False, 7)
m.tubo('globo', [(*p(0, 1149, Y), r * K, r * K) for Y, r in ((231, 4), (233, 7), (237, 7), (239, 4), (247, 4), (249, 7.4), (254, 8.4))], ouro, 9, (0, 0, 1), livre=True)
def esf(t): d = V(1, 0, 0); X, Y = R.X(t.z), R.Y(t.y); t.cor(VI); t.cor(VIE, (Y > 270) | (t.n[..., 1] < -.3)); t.cor(CR, (np.hypot((X - 1141) / 4, (Y - 259) / 3.4) < 1) & (abs(t.x) > 5 * K)); return t.img
elip(m, 'globo', p(0, 1149, 266), (15.5 * K,) * 3, esf, False, 14); mj('globo', [(0, 1149, 277, 9), (0, 1149, 283, 5), (0, 1149, 295, 0)], ouro, 1., False, 8)
# ---- movimento: balanca sobre as pernas; no ataque recua e toca a corneta para a frente
c_ = lambda x=0, y=0, z=0, h=0, n=0, **k: {'corpo': (x, y, z), 'cabeca': (h, 0, 0), 'corneta': (n, 0, 0), 'perna_E': (-x, 0, -z), 'perna_D': (-x, 0, -z), **k}
esp = lambda f: c_(1.6 * S(f), 0, 1.2 * S(f, 1, .25), -2.4 * S(f, 1, -.1), 2 * S(f, 1, -.2))
def anda(f): s = S(f); return c_(3, 5 * s, 3 * S(f, 1, .25), 3 * S(f, 2), 0, perna_E=(16 * s, 0, -2), perna_D=(-16 * s, 0, 2))
def vit(f): s = S(f, 2); return c_(-7 + 4 * s, 0, 5 * S(f), -10 + 6 * s, -14 + 10 * s)
Z = esp(0); arma = c_(-12, 0, 0, -14, -14, pos=(0, 0, -.12)); toca = c_(12, 0, 0, 10, 16, pos=(0, 0, .22)); tre = lambda z: c_(11, 0, z, 9, 14, pos=(0, 0, .20))
at = cena((0, Z), (.30, arma), (.38, c_(-14, 0, 0, -16, -16, pos=(0, 0, -.14))), (.46, toca, 'bate'), (.52, tre(1.6)), (.58, tre(-1.6)), (.64, tre(1.4)), (.70, tre(-1)), (.84, c_(-3, 0, 0, -3, -2)), (1, Z))
leva = c_(-10, 8, 7, -12, -8, pos=(0, 0, -.12)); da = cena((0, Z), (.14, leva, 'bate'), (.30, {**leva, 'cabeca': (-8, 6, 5)}), (.58, c_(5, -3, -3, 6)), (1, Z))
fim = {'corpo': (12, 6, 9), 'cabeca': (10, 0, 6), 'corneta': (10, 0, 0), 'perna_E': (-30, 0, 66), 'perna_D': (-30, 0, -72), 'chicote_E': (-34, 0, 0), 'chicote_D': (-34, 0, 0), 'tenta_E': (22, 0, 0), 'tenta_D': (22, 0, 0), 'barba': (-30, 0, 0), 'pos': (0, -.62, 0)}
qu = cena((0, Z), (.10, leva, 'bate'), (.28, c_(6, 0, -8, 6)), (.40, c_(-4, 0, 6, -4)), (.62, fim, 'cai'), (.70, {**fim, 'corpo': (13, 6, 7)}, 'bate'), (.80, fim, 'cai'), (1, fim))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {'barba': (3, 0, 2), 'chicote': (4, 7, 5), 'tenta': (3, 6, 0), 'concha': (1.2, 0, 0), 'globo': (7, 0, 6), 'faixa': (5, 6, 0)}, {}, dict(espera=3.2, andar=1.6, ataque=1.6, dano=1., vitoria=2., queda=2.2), {})
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 20, 13 * K, 8 * K
e_ = V(18 * K, float(V(*p(0, 0, 343.5))[1] - FC[1]), 0); e_[2] = FR[2] * np.sqrt(1 - (e_[0] / FR[0]) ** 2 - (e_[1] / FR[1]) ** 2); OC = FC + e_; NO = uni(e_ / FR ** 2); OC = OC + NO * 2.4 * K; NO = uni(NO * V(.9, .4, 1.05)); print('olho', OC, NO)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'f6cc3c', 'b44a5e', '1c1020', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('marenove', OC, NO, KO, iris=[[255, 240, 140], [246, 200, 52], [176, 112, 20]], longe=5.8); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14, .005)
CARAS = rv.caras(dict(abre=1.6, bravo=1.0, pupila=.42, boca=0, sorriso=0), feliz=dict(bravo=.2, arco=.8, boca=0, sorriso=0), animado=dict(abre=1.75, bravo=.4, boca=0, sorriso=0), bravo=dict(bravo=1.4, boca=0, sorriso=0), assustado=dict(abre=1.9, bravo=0, boca=0, pupila=.3, sorriso=0), piscadinha=dict(boca=0, sorriso=0), triste=dict(boca=0, sorriso=0), dormindo=dict(boca=0, arco=.3, sorriso=0), desconfiado=dict(boca=0, sorriso=0), ferido=dict(boca=0, sorriso=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
