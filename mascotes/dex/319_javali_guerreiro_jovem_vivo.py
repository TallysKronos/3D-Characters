"""319 Javali guerreiro, jovem: javali de quatro patas, pele terracota, crina alta listrada, mascara petroleo, presas grandes, placas nos ombros com esporao, manto petroleo no flanco, corda creme que desce das costas ate o no amarelo do peito, babador em ponta e dois losangos pendurados atras. A ficha mostra o rugido: a boca abre.
Medidas lidas na ficha com regua (frente com centro em X=767). O perfil da ficha olha para a direita: aqui o X dele foi espelhado (2200 - X)."""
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
SV = lambda L, n=2: suave(np.array(L, float), n)
def lado(X, Y, f=0.):      # meia largura do corpo nesse ponto do perfil
    C = np.array(CP[::-1]); yt, yb, w = (np.interp(X, C[:, 0], C[:, i]) for i in (1, 3, 4)); v = np.clip((Y - (yt + yb) / 2) / ((yb - yt) / 2), -1, 1); return w * (1 - v * v) ** .45 + f
def pano_(o, T_, M_, B_, ol, pinta, verso, par=True, esp=4, dens=1.6):
    """Pano em tres curvas: beira de cima, barriga e beira de baixo."""
    T_, M_, B_ = (np.array(q, float) for q in (T_, M_, B_)); G = [[p(*(a * (1 - r) ** 2 + (2 * c - (a + b) / 2) * 2 * r * (1 - r) + b * r * r)) for a, c, b in zip(T_, M_, B_)] for r in (0, .3, .55, .8, 1)]; chapa(m, o, G, esp * K, pinta, ol, par, dens); forro(m, o, np.array(G), ol, (esp + 1) * K, verso, par)
def membro(os_, L, J, pinta, d=1.5): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, pinta, d)
def garras(o, a, X, w, Y, r, cor, D=(-1, 0, 1)):
    for d in D: b, x = a + d * w, X + 2.4 * abs(d); m.tubo(o, [(*p(b, x + 1.7 * r, Y - 3.2 * r), r * K, r * K), (*p(b, x, Y - 2.9 * r), 1.1 * r * K, 1.15 * r * K), (*p(b, x - 1.2 * r, Y - 1.8 * r), .8 * r * K, .9 * r * K), (*p(b, x - 1.6 * r, Y), 0, 0)], cor, 7, (0, 1, 0), True, 1.2, tampa=False)
_PE, _VM, _TE, _CR, _AM, _FO = ('b04a34', '7e2e22'), ('e64a32', 'b23222'), ('14586e', '0c3c4e'), ('fde8c6', 'd6b48c'), ('f8c020', 'bc860e'), ('74342c', '4e201c')
pele_, verm, teal, creme, amar, foc = (dupla(*c) for c in (_PE, _VM, _TE, _CR, _AM, _FO)); PE, PEE, VM, VME, TE, TEE, CR, CRE, AM, AME, FO, FOE, TINTA, BOCA, GOELA, LING, TEL = map(c1, (*_PE, *_VM, *_TE, *_CR, *_AM, *_FO, '200c10', '8c2430', '3c0e1a', 'e88080', '4f93a8'))
def no_amarelo(o, c, olha, k, par=False):
    """No de corda: botao e cinco alcas."""
    c, w = V(*c), uni(V(*olha)); u = uni(np.cross(V(0, 1, 0), w)); v = np.cross(w, u); elip(m, o, tuple(c), (8 * k * K, 8 * k * K, 5 * k * K), dupla('d89c10', '94680c'), par, 8)
    for g0 in range(5): e = np.radians(72 * g0 + 18); fio(m, o, [c + (u * (8 * np.cos(e) + 5.6 * np.cos(g)) + v * (8 * np.sin(e) + 5.6 * np.sin(g)) + w * 3.4) * k * K for g in np.linspace(0, 2 * np.pi, 10)], 3.1 * k * K, amar, par, 5, True)
def casco_(o, a, Xt, Xf, Y0_, Y1, w):
    """Casco fendido: dois dedos creme de sola reta, estreitos em cima e abertos no chao."""
    L, H = Xt - Xf, Y1 - Y0_
    for d in (-1, 1): m.tubo(o, [(*p(a + d * w * (.40 + .10 * f), Xt - L * (.42 + .08 * f), Y0_ + H * f), w * .50 * s * K, L * .5 * s * K) for f, s in ((.02, .45), (.10, .66), (.34, .84), (.70, .96), (.97, 1), (1, .97))], creme, 12, (0, 0, 1), True, 1.6)
def losango_(o, c, w, h, par, olha=(0, 0, 1), e=5):
    """Losango pendurado: miolo vermelho com beira petroleo."""
    def f(t): g = np.interp(t.r, (0, .25, .46, .72, 1), (0, .56, 1, .54, 0)); q = (1 - 2 * abs(t.c - .5)) * g < .30; t.cor(VM); t.cor(VME, t.c > .5); t.cor(TE, q); t.cor(TEE, q & (t.c > .5)); return t.img
    lamina(m, o, [(*p(c[0], c[1], c[2] + h * f), max(.4, w * g) * K) for f, g in ((0, 0), (.25, .56), (.46, 1), (.72, .54), (1, 0))], e * K, f, olha, 0, par, 1.8)
def crina(q, par=None, ach=.62, n=8, corte=.40): mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], lambda t: (t.cor(CR), t.cor(PE, .8 * t.n[..., 1] + .6 * t.n[..., 2] < corte), t.cor(PEE, .8 * t.n[..., 1] + .6 * t.n[..., 2] < -.45), t.img)[-1], ach, par, n, 1.5, 2)
R = Regua(.0056, 1100, 433); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Javali jovem', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1190, 280), p(0, 1100, 275), p(0, 1030, 254), p(66, 1080, 275), p(70, 1062, 348), p(68, 1046, 404), p(44, 1194, 278), p(56, 1212, 342), p(57, 1216, 402))
m.osso('babador', 'tronco', p(0, 986, 296)); m.osso('fita1', 'quadril', p(8, 1206, 222), True); m.osso('fita2', 'fita1', p(22, 1268, 258), True)
CP = [(1246, 264, 1246, 264, 0), (1238, 238, 1240, 300, 38), (1212, 222, 1214, 322, 60), (1172, 217, 1172, 324, 66), (1130, 212, 1130, 336, 72), (1090, 206, 1088, 350, 78), (1050, 210, 1048, 350, 76), (1020, 226, 1016, 332, 60), (998, 246, 996, 306, 42), (986, 276, 986, 276, 0)]
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(PE); t.cor(PEE, t.n[..., 1] < -.45); q = (Y > np.interp(X, (1040, 1100, 1140, 1176, 1200), (346, 322, 292, 262, 236))) & (X > 1050) & (X < 1196 - .25 * (Y - 236)); t.cor(TE, q); t.cor(TEE, q & (t.n[..., 1] < -.3)); return t.img
corpo(m, R, [(*q[:4], q[4] * K) for q in CP], (2.2, 3.8), (90, 91), pele, 1.2)
MA = SV([(1164, 274), (1154, 282), (1140, 293), (1100, 322), (1062, 340)], 1); fio(m, 'tronco', [p(lado(X, Y, 3), X, Y) for X, Y in MA], 4.4 * K, creme, True, 7)
# ---- pernas e cascos
def per(t): s = t.n[..., 0] * np.sign(t.x) < -.5; t.cor(PE); t.cor(PEE, s | (abs(R.Y(t.y) - 392) < 1.) & (t.n[..., 2] > .3)); return t.img
membro(('braco', 'antebraco', 'mao'), [(52, 1080, 252, 24, 42), (70, 1080, 282, 30, 45), (74, 1074, 312, 28, 39), (71, 1063, 342, 23.5, 29), (68, 1054, 368, 21, 23), (68, 1049, 392, 20, 22), (69, 1046, 410, 23, 25), (69, 1044, 420, 23, 25)], (348, 402), per)
membro(('coxa', 'canela', 'pe'), [(34, 1190, 250, 22, 38), (50, 1194, 280, 30, 42), (56, 1203, 312, 27, 32), (57, 1214, 342, 21, 23), (57, 1219, 370, 17.5, 19), (57, 1217, 394, 18.5, 21), (57, 1213, 410, 21, 24), (57, 1211, 420, 21, 24)], (342, 400), per)
casco_('mao', 70, 1064, 1004, 398, 433, 29); casco_('pe', 58, 1232, 1180, 400, 433, 27)
# ---- placas do ombro com esporao, placa do quadril
def pla(t): t.cor(TE); t.cor(TEE, t.c > .68); q = t.beira < 6.4 * K; t.cor(CR, q); t.cor(CRE, q & (t.c > .74)); return t.img
AG = np.radians(np.linspace(-14, 194, 15)); G = [[p(a + u * np.sin(g), X - v * np.cos(g), Y + b * abs(np.sin(g)) ** 2 * s) for g in AG] for Y, a, X, u, v, b, s in ((286, 70, 1080, 33, 49, 24, -1), (304, 74, 1077, 34, 48, 8, -1), (328, 73, 1070, 33, 42, 0, 1), (346, 71, 1062, 31, 36, 14, 1))]; chapa(m, 'braco', G, 5 * K, pla, (1, 0, 0), True, 1.6)
mecha(m, 'braco', R, [(100 * K, 1072, 306, 14), (112 * K, 1064, 306, 11.5), (122 * K, 1054, 309, 6), (130 * K, 1044, 314, 0)], creme, .8, True, 8, 1.4, 2)
QP = [[(52, 1168, 228), (54, 1200, 224), (46, 1230, 236)], [(76, 1164, 252), (80, 1202, 252), (66, 1242, 260)], [(84, 1166, 270), (88, 1204, 278), (72, 1246, 284)], [(86, 1168, 278), (91, 1208, 294), (74, 1244, 302)]]; chapa(m, 'quadril', [[p(*q) for q in SV(l, 2)] for l in QP], 5 * K, pla, (1, .4, 0), True, 1.6)
# ---- babador em ponta, corda creme e nos
def bab(t): t.cor(PE); t.cor(PEE, t.c > .5); q = (abs(t.c - .5) > .5 - .10 / np.clip(1.12 - t.r, .16, 1)) | (t.r > .90); t.cor(CR, q); t.cor(CRE, q & (t.c > .5)); return t.img
BB = [[(a * w, X + abs(a) ** 2 * d, Y) for a in (-1, -.6, -.2, .2, .6, 1)] for Y, w, X, d in ((268, 66, 976, 44), (296, 62, 980, 38), (326, 44, 988, 22), (360, 20, 1000, 8), (390, .6, 1012, 0))]; chapa(m, 'babador', [[p(*q) for q in l] for l in BB], 5 * K, bab, (0, 0, 1), False, 1.6)
CO = SV([(8, 1196, 219), (30, 1160, 217), (52, 1120, 210), (68, 1086, 212), (75, 1056, 232), (68, 1024, 256), (46, 990, 282), (22, 974, 298), (4, 968, 304)], 2); fio(m, 'tronco', [p(*q) for q in CO], 6.4 * K, creme, True, 8)
for i in (6, 10): anel_('tronco', tuple(CO[i]), tuple(CO[i] + (CO[i + 1] - CO[i]) * .3), 10, creme, 10, 7)
no_amarelo('tronco', p(0, 962, 306), (0, 0, 1), 1.35); no_amarelo('quadril', p(0, 1200, 212), (0, 1, -.15), 1.5)
Q = SV([(6, 1210, 216), (12, 1234, 220), (22, 1256, 234), (32, 1268, 256)], 2); fio(m, 'fita1', [p(*q) for q in Q], 4.6 * K, amar, True, 7); elip(m, 'fita2', p(32, 1269, 262), (8.6 * K,) * 3, amar, True, 9); losango_('fita2', (33, 1271, 268), 20, 88, True, (.75, 0, -.66), 7)
# ---- cabeca com mandibula
LB = y_(277); Kr = rv.Cranio([rv.massa((0, y_(243), z_(1008)), (55 * K, 38 * K, 46 * K, 40 * K, 42 * K), 2.2), rv.massa((0, y_(261), z_(972)), (29 * K, 19 * K, 28 * K, 34 * K, 42 * K), 2.4)], y_(261), LB, z_(984), ceu=5 * K, solda=8)
MASC = [(0, 236), (9, 228), (26, 220), (58, 206), (66, 226), (60, 252), (44, 258), (36, 246), (14, 247), (4, 243)]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(PE); t.cor(PEE, t.n[..., 1] < -.5); f = X < 1022; t.cor(TE, f & poli(a, Y, MASC)); t.cor(TEL, f & risco(a, Y, [(3, 234, 1.2), (20, 224.5, 3.2), (50, 211, 1.2)])); t.cor(TINTA, f & risco(a, Y, [(6, 240, 1.), (19, 232, 2.4), (36, 225, .6)])); t.cor(CR, (X < 990) & (Y > 268)); t.cor(FO, (X < 948) & (Y < 270)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 968)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1048, 1042, 1031, 1018, 1005, 993, 982, 972, 962, 953, 946, 940)], 3.2); m.pecas[-1]['P'][0] = p(0, 1050, 246); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 992, 276))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.35); d = (t.u < .297) & (t.z < Kr.zl - 1.8 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 13 * K) & (R.X(t.z) < 970)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (984, 977, 968, 959, 951, 944)], 2.2, fundo=5 * K)
def foci(t): t.cor(FO); t.cor(FOE, t.n[..., 1] < -.35); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((950, 259, 20, 14), (943, 259, 23, 16.5), (936, 260, 22, 15.6), (933, 260.6, 18, 12.6))], foci, 14, (0, 1, 0), livre=True, dens=2.2); elip(m, 'cabeca', p(8.6, 933, 260), (4.4 * K, 6 * K, 3 * K), lambda t: t.cor(TINTA).img, True, 8)
mc = lambda q, f, h=.6: mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, True, 8, 1.5, 2)
mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in ((20, 974, 278, 8), (38, 962, 285, 11.5), (53, 952, 276, 11), (58, 946, 258, 7.6), (50, 942, 238, 0))], creme, .95, True, 9, 1.6, 3)
for q, f in (([(46, 1000, 234, 14), (60, 1016, 232, 12), (78, 1038, 226, 0)], teal), ([(46, 996, 250, 14), (60, 1010, 252, 11), (74, 1030, 254, 0)], teal), ([(42, 994, 264, 13), (54, 1006, 270, 10), (64, 1024, 284, 0)], teal), ([(34, 1016, 270, 14), (44, 1032, 280, 11), (50, 1048, 296, 0)], pele_)): mc(q, f, .5)
lamina(m, 'cabeca', [(*p(a, X, Y), w * K) for a, X, Y, w in ((38, 1014, 222, 11), (52, 1022, 210, 14), (68, 1032, 198, 10), (86, 1044, 182, .4))], 6 * K, lambda t: (t.cor(PE), t.cor(PEE, abs(t.c - .5) < .24), t.img)[-1], (.35, 0, 1), -5 * K, True, 1.8)
for q in ([(0, 978, 224, 12), (0, 988, 188, 25), (0, 1022, 152, 25), (0, 1066, 134, 17), (0, 1126, 130, 0)], [(0, 1016, 216, 16), (0, 1044, 180, 25), (0, 1086, 162, 20), (0, 1166, 156, 0)], [(0, 1044, 222, 16), (0, 1084, 190, 23), (0, 1126, 180, 16), (0, 1190, 189, 0)]): crina(q, False, .8)
for q in ([(18, 994, 216, 12), (32, 1010, 184, 18), (46, 1040, 156, 13), (60, 1086, 136, 0)], [(26, 1016, 220, 12), (48, 1036, 194, 17), (64, 1066, 176, 12), (82, 1108, 162, 0)]): crina(q, True, .7)
# ---- movimento: pisa pesado e investe de presas
anima_quadrupede(m, 18, nuca=.7, bote='mordida', queda='barriga', deitado={**par('braco', -62, 0, 16), **par('antebraco', -4), **par('mao', 60), **par('coxa', 56, 0, 18), **par('canela', 6), **par('pe', -56), 'cabeca': (4, 10, 5), 'babador': (74, 0, 0)}, marcha='passo', mexe={'babador': (2, 0, 0), 'fita1': (4, 0, 4), 'fita2': (6, 0, 6)}, tempos=dict(espera=2.6, andar=1.05, ataque=1.2))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 20, 16 * K, 10 * K; OC, NO = rv.pousa(m, cara, 22 * K, y_(241.5), 6 * K); print('olho', OC, NO); NO = uni(NO * V(.62, .3, 1)); OC = OC + NO * 2.4 * K
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'ffc020', '14586e', '200c10', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('javaliJovem', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(21 * K, 4), fim=round(z_(974), 4), k=.10, teto=round(LB + 5 * K, 4), pintada=0), iris=[[255, 226, 100], [255, 188, 24], [190, 104, 10]], longe=5.2); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 18, .005)
CARAS = rv.caras(dict(abre=1.5, bravo=.65, pupila=.5, boca=0, sorriso=0), feliz=dict(boca=.4, bravo=.1, arco=.8), animado=dict(abre=1.4, boca=.8, bravo=.4), bravo=dict(boca=1., bravo=1.6), assustado=dict(abre=1.8, bravo=0, boca=.5, pupila=.3), dormindo=dict(boca=0, arco=.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
