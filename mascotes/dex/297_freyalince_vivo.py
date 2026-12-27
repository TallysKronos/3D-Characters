"""297 Freyalince, adulto: fera de juba creme, meio tigre e meio leao, com tres pares de chifres varridos para tras, manto vinho de raios creme preso por uma flor dourada no peito, braceletes e cauda de pincel com uma fita. O bote abre o manto como asas.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=903). A arte mostra o rugido: tem mandibula."""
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
def patao(osso, a, X0, X1, topo, w, cor, dedo, D=(-1, 0, 1)):
    """Pata grossa: calcanhar em X0, ponta em X1, dedos redondos de outra cor."""
    H = (0, 1, 0); L = X0 - X1; h = R.Y0 - topo; q = lambda a, f, y: p(a, X0 - L * f, R.Y0 - y); m.tubo(osso, [(*q(a, 0, h * .46), w * .68 * K, h * .44 * K), (*q(a, .24, h * .53), w * .93 * K, h * .53 * K), (*q(a, .54, h * .50), w * .96 * K, h * .50 * K), (*q(a, .76, h * .40), w * .85 * K, h * .38 * K)], cor, 12, H, True)
    for d in D: elip(m, osso, q(a + d * w * 1.28 / len(D) * 1.5, .74 - .04 * abs(d), h * .45), (w * 1.13 / len(D) * K, h * .45 * K, L * .27 * K), dedo, True, 10)
SV = lambda L, n=2: suave(np.array(L, float), n)
_LJ, _CR, _VN, _OU, _MR = ('ec8132', 'bb591c'), ('fdebd8', 'd9bca6'), ('a52234', '701524'), ('f4b722', 'ba820f'), ('5e3a2e', '3b241d')
lara, creme, vinho, ouro, marr = (dupla(*c) for c in (_LJ, _CR, _VN, _OU, _MR)); LJ, LJE, CR, CRE, VN, VNE, OU, OUE, MR, MRE, TINTA, BOCA, GOELA, LING, LS = map(c1, (*_LJ, *_CR, *_VN, *_OU, *_MR, '1c1012', '8c2c3a', '3c0e1a', 'e88490', '6b3a24'))
R = Regua(.0056, 1140, 460); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Freyalince', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1212, 298), p(0, 1130, 295), p(0, 1086, 250), p(30, 1086, 300), p(31, 1092, 362), p(30, 1086, 430), p(26, 1220, 308), p(31, 1248, 376), p(30, 1244, 430))
m.osso('capa', 'tronco', p(34, 1110, 262), True); m.osso('cauda1', 'quadril', p(0, 1230, 284)); m.osso('cauda2', 'cauda1', p(0, 1260, 299)); m.osso('fita1', 'cauda2', p(0, 1272, 304)); m.osso('fita2', 'fita1', p(0, 1302, 360))
listra = lambda u, n, w: abs((u * n) % 1 - .5) < w
# ---- corpo e pernas de tigre
def pele(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(LJ); t.cor(LS, listra((X + .5 * (Y - 300)) / 23, 1, .15 * np.clip((326 - Y) / 30, 0, 1)) & (X > 1100)); q = (t.n[..., 1] < -.35) | (Y > 338); t.cor(CR, q); t.cor(CRE, t.n[..., 1] < -.75); return t.img
corpo(m, R, [(1242, 306, 1242, 306, 0), (1234, 282, 1236, 336, 25 * K), (1206, 277, 1210, 352, 33 * K), (1166, 278, 1170, 356, 36 * K), (1126, 272, 1130, 362, 38 * K), (1092, 262, 1094, 362, 38 * K), (1066, 264, 1064, 348, 31 * K), (1048, 300, 1048, 300, 0)], (2, 3.4), (90, 91), pele, 1.3)
def per(t):
    Y = R.Y(t.y); fora = t.n[..., 0] * np.sign(t.x); t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.5) | (fora < -.6)); q = (Y < 372 + 10 * abs(((t.u * 6) % 1) * 2 - 1)) & (fora > -.5); t.cor(LJ, q); t.cor(LJE, q & (t.n[..., 1] < -.5)); t.cor(LS, q & (fora > -.1) & listra((Y - .45 * R.X(t.z)) / 21, 1, .14)); return t.img
def membro(os_, L, J): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, per, 1.4)
membro(('braco', 'antebraco', 'mao'), [(26, 1090, 282, 14, 27), (31, 1090, 310, 19, 28), (32, 1092, 338, 18, 23), (31, 1093, 362, 15, 18), (30, 1091, 388, 13.5, 15), (30, 1088, 412, 13.5, 15), (30, 1086, 430, 15, 17), (30, 1084, 446, 16, 18)], (362, 428))
membro(('coxa', 'canela', 'pe'), [(18, 1214, 288, 14, 27), (27, 1218, 314, 20, 33), (31, 1226, 340, 19, 28), (32, 1240, 364, 15, 19), (31, 1250, 386, 12.5, 14), (30, 1249, 410, 12.5, 14), (30, 1245, 430, 14, 16), (30, 1242, 446, 15, 17)], (372, 428))
for o, X0, X1 in (('mao', 1106, 1042), ('pe', 1264, 1202)):
    patao(o, 31, X0, X1, 424, 24, creme, creme)
    for d in (-1, 0, 1): a, X = 31 + d * 15.4, X1 + 3 + 2 * abs(d); m.tubo(o, [(*p(a, X + 6, 444), 4 * K, 4 * K), (*p(a, X - 2, 445), 4 * K, 4.4 * K), (*p(a, X - 7, 450), 2.8 * K, 3 * K), (*p(a, X - 9, 459), 0, 0)], marr, 7, (0, 1, 0), True, 1.2, tampa=False)
def bra(t): t.cor(OU); t.cor(OUE, (t.v > .84) | (t.v < .22)); return t.img
m.tubo('antebraco', [(*p(30, X, Y), r * K, (r + 1.6) * K) for X, Y, r in ((1092, 389, 14), (1092, 390, 18), (1090, 402, 17), (1087, 418, 19), (1087, 420, 15))], bra, 12, (0, 0, 1), True, 1.8, tampa=False)
# ---- cauda, pincel e fita
def rab(t): t.cor(LJ); t.cor(LS, listra(t.v, 4, .2)); return t.img
m.tubo('cauda1', [(*p(0, X, Y), r * K, r * K) for X, Y, r in SV([(1222, 288, 9), (1238, 291, 7), (1252, 298, 6), (1264, 299, 6)])], rab, 9, (0, 1, 0), livre=True); anel_('cauda2', (0, 1258, 299), (0, 1266, 299), 9, creme, 10, 4, False)
def pin(t): t.cor(CR); t.cor(LJ, t.v > .34); t.cor(MR, t.v > .56); return t.img
for q in ([(0, 1264, 297, 8), (0, 1284, 288, 9), (0, 1310, 276, 0)], [(5, 1264, 299, 8), (8, 1286, 296, 9), (9, 1318, 296, 0)], [(-5, 1264, 299, 8), (-8, 1286, 300, 9), (-9, 1314, 308, 0)], [(0, 1264, 302, 8), (0, 1284, 310, 8), (0, 1306, 324, 0)]): mecha(m, 'cauda2', R, [(a * K, X, Y, r) for a, X, Y, r in q], pin, .7, False, 7, 1.6, 2)
FI = SV([(0, 1268, 304, 5), (0, 1288, 318, 9), (0, 1303, 344, 11), (0, 1307, 376, 11), (0, 1300, 410, 9), (0, 1288, 446, .4)], 3); i = 7
def fit(t): t.cor(VN); t.cor(CR, abs(t.c - .5 - .22 * np.sin(5 * t.r)) < .13); t.cor(VNE, t.c > .92); return t.img
for o, Q in (('fita1', FI[:i + 1]), ('fita2', FI[i:])): lamina(m, o, [(*p(*q[:3]), q[3] * K) for q in Q], 2.4 * K, fit, (.8, .1, .5), 2 * K, False, 1.8)
# ---- manto: sai da flor, contorna o ombro e cai ate a ponta do lado
T_ = [(3, 1036, 280), (22, 1046, 262), (38, 1076, 252), (40, 1112, 262), (28, 1152, 270), (13, 1198, 272), (.6, 1236, 279)]; M_ = [(8, 1034, 286), (42, 1042, 294), (74, 1070, 314), (95, 1124, 336), (86, 1168, 332), (52, 1214, 316), (8, 1244, 296)]; B_ = [(9, 1035, 292), (46, 1048, 328), (74, 1086, 388), (86, 1138, 450), (74, 1182, 418), (46, 1220, 366), (7, 1246, 316)]
T_, M_, B_ = (SV(q, 2) for q in (T_, M_, B_)); G = [[p(*(t_ * (1 - r) ** 2 + (2 * c - (t_ + b) / 2) * 2 * r * (1 - r) + b * r * r)) for t_, c, b in zip(T_, M_, B_)] for r in (0, .2, .4, .6, .8, 1)]
def man(t):
    c, r = t.c, t.r; t.cor(VN); t.cor(VNE, (c > .30) & (c < .36) & (r < .5)); C_ = np.zeros(c.shape, bool)
    for L in ([(0, .30), (.14, .30), (.30, .52), (.40, .86), (.26, .62), (.12, .60), (0, .72)], [(.47, 1), (.42, .50), (.485, .66), (.53, .24), (.56, .62), (.53, .70)], [(.58, .96), (.60, .50), (.64, .62), (.71, .20), (.70, .66)], [(.76, .96), (.77, .56), (.80, .66), (.88, .22), (.86, .80)]): C_ |= poli(c, r, L)
    t.cor(CR, C_); return t.img
G = chapa(m, 'capa', G, 2.6 * K, man, (1, .3, .2), True, 2.); forro(m, 'capa', np.array(G), (1, .3, .2), 3.4 * K, lambda t: t.cor(VNE).img)
# ---- juba, peito e flor
mc = lambda o, q, f=creme, h=.5, v=1: mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, None, 6, 1.3, v)
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((172, 1082, 0, 0), (176, 1082, 20, 17), (192, 1084, 34, 27), (212, 1085, 41, 33), (234, 1083, 42, 34), (254, 1078, 37, 30), (276, 1072, 28, 25), (298, 1068, 0, 0))], creme, 14, livre=True, dens=1.2, tampa=False)
for q in ([(30, 1080, 190, 13), (48, 1088, 188, 11), (68, 1100, 182, 0)], [(37, 1080, 206, 14), (56, 1088, 212, 12), (76, 1100, 213, 0)], [(36, 1080, 226, 14), (54, 1088, 238, 12), (67, 1100, 256, 0)], [(20, 1094, 182, 13), (26, 1118, 180, 11), (28, 1148, 179, 0)], [(0, 1096, 190, 16), (0, 1132, 194, 13), (0, 1178, 189, 0)], [(20, 1098, 206, 16), (27, 1134, 214, 12), (30, 1178, 230, 0)], [(0, 1098, 224, 16), (0, 1130, 238, 13), (0, 1162, 266, 0)], [(30, 1090, 236, 14), (36, 1114, 248, 11), (38, 1144, 262, 0)], [(24, 1062, 232, 13), (32, 1052, 250, 11), (32, 1048, 276, 0)], [(12, 1056, 234, 13), (15, 1042, 254, 11), (13, 1036, 278, 0)], [(0, 1054, 230, 13), (0, 1040, 250, 11), (0, 1034, 274, 0)]): mc('cabeca', q)
for q in ([(0, 1052, 296, 20), (0, 1040, 330, 15), (0, 1052, 364, 0)], [(15, 1056, 298, 17), (20, 1048, 326, 13), (15, 1058, 352, 0)], [(28, 1066, 300, 15), (32, 1062, 324, 11), (28, 1070, 344, 0)]): mc('tronco', q)
def pet(t): t.cor(OU); t.cor(OUE, t.c > .5); return t.img
F0 = (1027, 283)
for a, Y, f, par_ in ((25, 255, pet, True), (25, 310, pet, True), (0, 246, vinho, False), (0, 330, vinho, False)): lamina(m, 'tronco', [(*p(a * r, F0[0] + (4 if f is vinho else 0) + 5 * r * r, F0[1] + (Y - F0[1]) * r), w * K) for r, w in ((.02, .6), (.3, 6.4), (.58, 8), (.8, 5.4), (1, .3))], 3.4 * K, f, (0, 0, 1), 3 * K, par_, 1.7)
elip(m, 'tronco', p(0, F0[0] - 2, F0[1]), (4.4 * K,) * 3, ouro, False, 8)
# ---- cabeca com mandibula, orelhas e chifres
LB = y_(219); Kr = rv.Cranio([rv.massa((0, y_(198), z_(1064)), (26 * K, 25 * K, 26 * K, 24 * K, 30 * K)), rv.massa((0, y_(212), z_(1046)), (12.4 * K, 10 * K, 14.5 * K, 15 * K, 24 * K), 2.3)], y_(212), LB, z_(1049), ceu=4 * K, solda=6); OV, KO = [], 62 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(LJ); q = (Y > 203 + .10 * a + .10 * (X - 1040)) | (a < 7) & (X < 1044) & (Y > 199); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.55)); w = ~q & (Y < 193)
    t.cor(CR, (X > 1040) & risco(a, Y, [(6, 193, .5), (12, 188, 2.4), (20, 185, .5)])); t.cor(LS, w & (a < 1.5 + .05 * (193 - Y)) & (Y < 190)); t.cor(LS, w & risco(a, Y, [(6, 186, .4), (10, 178, 2), (12, 172, 1.6)])); t.cor(LS, (X > 1054) & (risco(X, Y, [(1056, 200, .4), (1066, 197, 2), (1078, 198, .6)]) | risco(X, Y, [(1056, 208, .4), (1066, 206, 2), (1078, 208, .6)]))); olho_solto(t, OV, KO, '2fa04e', '1c1012')
    d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 1043)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1092, 1087, 1078, 1068, 1060, 1053, 1048, 1044, 1040, 1036, 1033)], 3.6); m.pecas[-1]['P'][0] = p(0, 1094, 198); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1058, 219))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.35); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 6 * K) & (R.X(t.z) < 1046)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1050, 1046, 1042, 1038, 1034)], 2.4, fundo=4 * K)
for o, a, X, Y0, Y1 in (('cabeca', 6.4, 1037, 216, 222.4), ('cabeca', 8.4, 1042, 216.6, 220.6), ('queixo', 5.6, 1036, 221.5, 214), ('queixo', 8, 1040, 221.5, 216)): m.tubo(o, [(*p(a, X, Y0), 1.7 * K, 1.7 * K), (*p(a, X - .4, Y1), 0, 0)], dupla('fff6ec', 'd8c4b4'), 6, par=True, tampa=False)
elip(m, 'cabeca', p(0, 1032, 207), (6 * K, 4 * K, 4 * K), lambda t: t.cor(c1('5a3230')).img, False, 10)
def ore(t): t.cor(LJ); t.cor(CR, (abs(t.c - .5) < .26) & (t.r < .74)); t.cor(MR, t.r > .80); return t.img
lamina(m, 'cabeca', [(*p(*q[:3]), q[3] * K) for q in SV([(19, 1062, 186, 5), (27, 1066, 181, 8), (36, 1071, 176, 6), (47, 1078, 169, .3)])], 4 * K, ore, (.2, .3, 1), 2 * K, True, 2.); mc('cabeca', [(22, 1062, 196, 7), (32, 1066, 193, 6), (44, 1072, 190, 0)], lara); mc('cabeca', [(21, 1058, 208, 8), (31, 1062, 212, 7), (42, 1068, 220, 0)])
def chi(t): t.cor(MR); t.cor(MRE, t.n[..., 1] < -.15); return t.img
for q in ([(17, 1064, 180, 6), (32, 1068, 166, 5.6), (43, 1076, 152, 4.6), (43, 1094, 132, 0)], [(8, 1066, 178, 7), (14, 1078, 156, 6.4), (19, 1102, 134, 5), (30, 1150, 113, 0)], [(11, 1082, 180, 8), (24, 1108, 160, 7.2), (34, 1144, 145, 5.4), (32, 1194, 130, 0)]): mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], chi, .75, None, 7, 1.7, 3)
mc('cabeca', [(0, 1058, 178, 6), (0, 1066, 166, 5), (0, 1078, 152, 0)], lara)
# ---- movimento: bote de garra com o manto aberto feito asa
on = lambda f, a, b, c, d: float(np.interp(f, (a, b, c, d), (0, 1, 1, 0)))
anima_quadrupede(m, 20, nuca=.7, bote='garra', queda='barriga', deitado={**par('braco', -62, 0, 16), **par('antebraco', -4), **par('mao', 60), **par('coxa', 56, 0, 18), **par('canela', 6), **par('pe', -56), **par('capa', 0, 0, 34), 'cabeca': (4, 10, 5)}, marcha='passo', extra=dict(ataque=lambda f: par('capa', 0, 14 * on(f, .1, .3, .6, .95), 74 * on(f, .1, .32, .62, .95)), vitoria=lambda f: par('capa', 0, 0, 46 * np.sin(np.pi * f) ** .7 if 0 < f < 1 else 0), dano=lambda f: par('capa', 0, 0, 26 * np.sin(np.pi * f))), mexe={'capa': (0, 0, 3), 'cauda1': (4, 0, 6)}, tempos=dict(espera=2.6, andar=1.1, ataque=1.3))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 14 * K, y_(195), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .3, 1))
MED = rv.medidas('freyalince', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(10 * K, 4), fim=round(z_(1047), 4), k=.08, teto=round(LB + 4 * K, 4), pintada=0), iris=[[150, 226, 130], [52, 168, 84], [18, 92, 44]], longe=5.4); MED['olho'] = plano(OV, 20)
CARAS = rv.caras(dict(abre=1.1, bravo=.9, pupila=.6, boca=0, sorriso=0), feliz=dict(boca=.3, bravo=.2), animado=dict(abre=1.3, boca=.7, bravo=.3), bravo=dict(boca=1., bravo=1.5), assustado=dict(abre=1.6, bravo=0, boca=.4), dormindo=dict(boca=0, arco=.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
