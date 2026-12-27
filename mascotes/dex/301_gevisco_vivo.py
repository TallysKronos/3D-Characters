"""301 Gevisco, crianca (linha Gevoraz): filhote de raposa vermelho que anda farejando, mascara creme, orelhas de ponta escura, crina de laminas escuras e creme, ombreira e anca de pano com barra creme, vareta de bambu nas costas com no, rabo de corda torcida com duas penas. A boca fica fechada em toda a ficha: nao abre.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=776)."""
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
def tranca(o, Q, r, cores, n):
    """Rabo de corda: um fio por dentro e gomos inclinados que alternam de lado."""
    P = np.array([p(*q) for q in Q]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Tg = uni(np.gradient(P, axis=0)); h_ = s[-1] / n / K * .95; fio(m, o, [tuple(q) for q in P[::2]], r * .7 * K, cores[0], False, 6)
    for i in range(n):
        f = s[-1] * (i + .5) / n; c = np.array([np.interp(f, s, P[:, k]) for k in range(3)]); tg = uni(np.array([np.interp(f, s, Tg[:, k]) for k in range(3)])); e = 1 if i % 2 else -1; up = uni(np.cross(tg, V(1, 0, 0))); d = uni(tg + V(e * .55, 0, 0) + up * .25 * e); m.tubo(o, [(*(c + V(e * r * .33 * K, 0, 0) + d * h * h_ * K), q * r * K, q * r * K) for h, q in ((-1, 0), (-.55, .78), (0, 1), (.55, .78), (1, 0))], cores[i % 2], 7, (0, 1, 0), livre=True, tampa=False, tang=[tuple(d)] * 5)
def patao(osso, a, X0, X1, topo, w, cor, dedo, D=(-1, 0, 1)):
    """Pata grossa: calcanhar em X0, ponta em X1, dedos redondos de outra cor."""
    H = (0, 1, 0); L = X0 - X1; h = R.Y0 - topo; q = lambda a, f, y: p(a, X0 - L * f, R.Y0 - y); m.tubo(osso, [(*q(a, 0, h * .46), w * .68 * K, h * .44 * K), (*q(a, .24, h * .53), w * .93 * K, h * .53 * K), (*q(a, .54, h * .50), w * .96 * K, h * .50 * K), (*q(a, .76, h * .40), w * .85 * K, h * .38 * K)], cor, 12, H, True)
    for d in D: elip(m, osso, q(a + d * w * 1.28 / len(D) * 1.5, .74 - .04 * abs(d), h * .45), (w * 1.13 / len(D) * K, h * .45 * K, L * .27 * K), dedo, True, 10)
SV = lambda L, n=2: suave(np.array(L, float), n)
_VM, _CR, _PT, _BA = ('bf353c', '8a222e'), ('fbe6cb', 'd9b594'), ('4c4048', '332a32'), ('f2b95e', 'bb8234')
verm, creme, preto, bambu = (dupla(*c) for c in (_VM, _CR, _PT, _BA)); no_c = dupla('c62c38', '8e1a28'); VM, VME, CR, CRE, PT, PTE, BA, BAE, TINTA, LIN = map(c1, (*_VM, *_CR, *_PT, *_BA, '1c0e14', '8a5448'))
R = Regua(.0038, 1085, 484); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Gevisco', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1170, 350), p(0, 1070, 350), p(0, 990, 366), p(44, 1052, 358), p(56, 1062, 408), p(58, 1036, 450), p(34, 1186, 352), p(48, 1222, 408), p(54, 1222, 450))
m.osso('orelha', 'cabeca', p(36, 962, 352), True); m.osso('crina1', 'tronco', p(0, 1016, 330)); m.osso('cauda1', 'quadril', p(0, 1206, 330)); m.osso('cauda2', 'cauda1', p(0, 1272, 300)); m.osso('fita1', 'cauda2', p(0, 1166, 196))
# ---- corpo
def pele(t): Y = R.Y(t.y); t.cor(VM); t.cor(VME, (t.n[..., 1] < -.35)); return t.img
CP = [(1216, 344, 1216, 344, 0), (1208, 330, 1210, 370, 28), (1188, 321, 1190, 396, 42), (1152, 314, 1150, 406, 47), (1110, 308, 1108, 410, 48), (1070, 306, 1066, 412, 47), (1030, 312, 1026, 414, 42), (1000, 328, 996, 408, 33), (976, 346, 976, 400, 22), (962, 372, 962, 372, 0)]
corpo(m, R, [(*q[:4], q[4] * K) for q in CP], (2.2, 4.), (6.2, 7.6), pele, 1.6)
def lado(X, Y, f=0.):
    C = np.array(CP[::-1]); yt, yb, w = (np.interp(X, C[:, 0], C[:, i]) for i in (1, 3, 4)); v = np.clip((Y - (yt + yb) / 2) / ((yb - yt) / 2), -1, 1); return w * (1 - v * v) ** .45 + f
# ---- pernas e patas
def per(t): Y = R.Y(t.y); s = volta_(t); t.cor(VM); t.cor(VME, s); q = (Y > 434) & (Y < 443) | (Y > 452); t.cor(CR, q); t.cor(CRE, q & s); return t.img
volta_ = lambda t: (t.n[..., 0] * np.sign(t.x) < -.45) | (t.n[..., 1] < -.5)
def membro(os_, L, J): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, per, 1.6)
membro(('braco', 'antebraco', 'mao'), [(38, 1052, 330, 14, 28), (46, 1054, 354, 19, 32), (52, 1060, 382, 20, 30), (56, 1060, 406, 19, 25), (58, 1050, 428, 18.5, 21), (58, 1038, 446, 19, 21), (58, 1030, 458, 20, 22), (58, 1026, 468, 20, 22)], (406, 450))
membro(('coxa', 'canela', 'pe'), [(30, 1184, 332, 14, 26), (38, 1186, 356, 20, 32), (44, 1198, 382, 20, 28), (49, 1218, 406, 17, 21), (52, 1228, 428, 15, 16), (54, 1226, 446, 16, 17), (54, 1224, 458, 17, 19), (54, 1222, 468, 17, 19)], (406, 450))
for o, a, X0, X1, tp, w in (('mao', 60, 1054, 976, 446, 32), ('pe', 56, 1248, 1186, 450, 28)):
    patao(o, a, X0, X1, tp, w, creme, creme)
    for d in (-1, 0, 1): b, X = a + d * w * .64, X1 + 4 + 2 * abs(d); m.tubo(o, [(*p(b, X + 10, 463), 5.6 * K, 5.6 * K), (*p(b, X, 465), 6.2 * K, 6.6 * K), (*p(b, X - 7, 472), 4.6 * K, 5 * K), (*p(b, X - 10, 484), 0, 0)], preto, 7, (0, 1, 0), True, 1.2, tampa=False)
# ---- panos: ombreira e anca, com barra creme
def pan(t): t.cor(VM); t.cor(VME, (t.c > .52) & (t.r > .3)); q = (t.r > .80) | (t.c > .93); t.cor(CR, q); t.cor(CRE, q & (t.c > .52)); return t.img
def pano_(o, T_, M_, B_, ol):
    G = [[p(*(np.array(a, float) * (1 - r) ** 2 + (2 * np.array(c, float) - (np.array(a, float) + np.array(b, float)) / 2) * 2 * r * (1 - r) + np.array(b, float) * r * r)) for a, c, b in zip(T_, M_, B_)] for r in (0, .3, .55, .8, 1)]; chapa(m, o, G, 4 * K, pan, ol, True, 1.8); forro(m, o, np.array(G), ol, 5 * K, lambda t: t.cor(VME).img)
pano_('tronco', [(20, 1000, 338), (22, 1022, 322), (24, 1046, 314), (24, 1070, 310), (22, 1092, 310)], [(46, 998, 362), (57, 1018, 352), (62, 1046, 336), (62, 1074, 332), (54, 1098, 336)], [(54, 1000, 372), (70, 1020, 414), (75, 1044, 382), (74, 1074, 366), (62, 1112, 370)], (1, .4, .2))
pano_('quadril', [(12, 1140, 312), (14, 1164, 315), (14, 1190, 320), (10, 1212, 334)], [(48, 1136, 346), (56, 1164, 352), (52, 1196, 346), (36, 1218, 346)], [(54, 1132, 384), (66, 1168, 420), (60, 1200, 372), (47, 1222, 366)], (1, .4, -.1))
# ---- vareta de bambu com no
VR = [(0, 1084, 301), (0, 1120, 307), (0, 1160, 312), (0, 1196, 319), (0, 1212, 328)]; m.tubo('quadril' if 0 else 'tronco', [(*p(*q), 6 * K, 6 * K) for q in VR[:3]], bambu, 8, (0, 1, 0), livre=True); m.tubo('quadril', [(*p(*q), 5.8 * K, 5.8 * K) for q in VR[2:]], bambu, 8, (0, 1, 0), livre=True); anel_('tronco', (0, 1112, 305.4), (0, 1117, 306.4), 7.6, bambu, 9, 2.4, False)
for d in ((-.6, -.1, .4), (.6, .1, -.4), (0, -.5, 0), (.1, .5, .1)): elip(m, 'quadril', p(d[2] * 11, 1161 + d[0] * 11, 311 + d[1] * 13), (8.4 * K, 7.4 * K, 8.4 * K), no_c, False, 9)
# ---- crina: laminas grossas varridas para tras
def lam_(faixa):
    def f(t): t.cor(PT); t.cor(PTE, t.n[..., 1] < -.25); (t.cor(CR, abs(t.n[..., 0]) > .30 + .0 * t.v) if faixa == 1 else t.cor(CR, (t.n[..., 1] > .2) & (abs(t.n[..., 0]) > .25)) if faixa == 2 else None); return t.img
    return f
for q, f, h in (([(0, 984, 366, 9), (0, 990, 330, 24), (0, 1012, 286, 33), (0, 1046, 250, 24), (0, 1100, 226, 0)], 0, .82), ([(26, 1004, 352, 11), (34, 1024, 318, 23), (40, 1052, 284, 22), (44, 1086, 262, 15), (46, 1128, 249, 0)], 1, .62), ([(34, 1020, 354, 11), (44, 1044, 326, 21), (48, 1070, 302, 19), (48, 1102, 284, 12), (46, 1144, 270, 0)], 0, .58)): mecha(m, 'crina1', R, [(a * K, X, Y, r) for a, X, Y, r in q], lam_(f), h, None, 8, 1.6, 2)
# ---- rabo de corda e duas penas
Q = SV([(0, 1206, 330), (0, 1224, 338), (0, 1246, 332), (0, 1264, 316), (0, 1272, 294), (0, 1268, 268), (0, 1250, 246), (0, 1224, 234), (0, 1198, 222), (0, 1176, 206), (0, 1166, 196)], 2); k = 9; tranca('cauda1', Q[:k + 1], 10.5, (preto, no_c), 8); tranca('cauda2', Q[k:], 9.6, (no_c, preto), 11)
for (X, Y), r in (((1167, 200), 11.6), ((1165, 190), 12.4)): m.tubo('fita1', [(*p(0, X - d * .2, Y - d), r * k_ * K, r * k_ * K) for d, k_ in ((-5.6, .78), (-3, 1), (3, 1), (5.6, .78))], no_c, 12, (0, 0, 1), livre=True)
def pe1(t): t.cor(PT); t.cor(CR, t.r > .5); t.cor(CRE, t.r > .92); return t.img
def pe2(t): t.cor(VM); t.cor(VME, t.r > .60); return t.img
for s, A_, B_, f in ((-1, [(5, 1158, 188), (22, 1160, 166), (32, 1176, 140), (42, 1230, 117)], [(0, 1168, 186), (1, 1174, 162), (12, 1196, 142), (42, 1231, 117.6)], pe1), (1, [(5, 1172, 188), (24, 1194, 176), (32, 1224, 172), (42, 1264, 135)], [(0, 1162, 186), (1, 1178, 158), (12, 1212, 134), (42, 1264, 134.4)], pe2)):
    A_, B_ = SV(A_), SV(B_); G = [[p(s * (a[0] * (1 - r) + b[0] * r), *(a[1:] * (1 - r) + b[1:] * r + np.array([0, -5 * np.sin(np.pi * r) * np.sin(np.pi * i / len(A_))]))) for i, (a, b) in enumerate(zip(A_, B_))] for r in (0, .33, .66, 1)]; ol = (s * .8, .3, .5); chapa(m, 'fita1', G, 4 * K, f, ol, False, 1.8); forro(m, 'fita1', np.array(G), ol, 4.8 * K, f, False)
# ---- cabeca abaixada, sem mandibula
OV, KO = [], 74 * K; HD = SV([(1002, 0, 386, 386), (994, 26, 356, 414), (978, 40, 342, 430), (960, 45, 337, 438), (942, 43, 343, 443), (929, 33, 366, 446), (920, 23.5, 392, 448), (911, 16.5, 414, 450), (904, 12.5, 424, 451), (898, 9, 430, 449), (895.5, 0, 440, 440)], 1).clip(0)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VM); s = t.n[..., 1] < -.5; t.cor(VME, s); q = (Y > 418 + .20 * (X - 930)) | (a < 8.5) & (Y > 404) | (X < 916); t.cor(CR, q); t.cor(CRE, q & s); f = X < 966
    t.cor(CR, f & risco(a, Y, [(8, 408, 1.), (14, 392, 4.2), (26, 383, 5), (43, 378, 1)])); t.cor(TINTA, f & risco(a, Y, [(9, 413, .4), (12, 403, 2.2), (22, 393.6, 1.8), (32, 391, .4)])); t.cor(CR, f & poli(a, Y, [(24, 410), (46, 392), (52, 420), (30, 426)])); olho_solto(t, OV, KO, 'f0a8c4', '1c0e14', 'fffaf4'); t.cor(LIN, (X < 924) & (abs(Y - 443 + .10 * (924 - X) - 1.6 * np.cos(a / 3)) < .9) & (a > 1)); return t.img
molde(m, 'cabeca', [[p(w * abs(np.sin(g)) ** .94, X, (yt + yb) / 2 - (yb - yt) / 2 * np.cos(g)) for g in np.radians(np.linspace(0, 180, 17))] for X, w, yt, yb in HD], cara, 3.4); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
m.tubo('cabeca', [(*p(0, X, Y), u * K, v * K) for X, Y, u, v in ((906, 431, 5, 3), (899, 430, 8, 5), (894, 433, 7, 5), (892, 438, 3, 2.4))], preto, 9, (0, 1, 0), livre=True)
mc = lambda q, f, h=.5, v=1: mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, None, 6, 1.3, v)
for q, f in (([(36, 950, 404, 13), (48, 964, 402, 11), (62, 984, 390, 0)], verm), ([(34, 946, 418, 12), (44, 958, 422, 10), (54, 974, 420, 0)], creme), ([(28, 944, 430, 11), (36, 956, 438, 9), (42, 970, 442, 0)], creme), ([(0, 936, 352, 9), (0, 946, 332, 10), (0, 966, 312, 0)], verm)): mc(q, f)
def ore(t): c, r = t.c, t.r; b = abs(c - .5); t.cor(VM); t.cor(CR, b > .5 - .16); t.cor(VME, (b < .20 * (1.1 - r)) & (r < .62)); t.cor(PT, r > .60 + .16 * b); return t.img
def orv(t): t.cor(VM); t.cor(CR, abs(t.r - .50) < .05); t.cor(PT, t.r > .52); return t.img
G = lamina(m, 'orelha', [(*p(*q[:3]), q[3] * K) for q in SV([(30, 946, 366, 14), (45, 954, 338, 23), (62, 968, 312, 17), (87, 988, 272, .2)])], 4 * K, ore, (.55, .05, 1), -5 * K, True, 2.2); G2 = np.array(G, float); G2[1:-1, :, 2] -= 7 * K; G2[1:-1, 1, 2] -= 4 * K; chapa(m, 'orelha', G2[:, ::-1], 3 * K, orv, (.2, 0, -1), True, 1.3)
# ---- movimento: fareja o chao de um lado para o outro; bote de garra
on = lambda f, a, b, c, d: float(np.interp(f, (a, b, c, d), (0, 1, 1, 0)))
anima_quadrupede(m, 24, nuca=.25, bote='garra', queda='lado', marcha='trote', extra=dict(andar=lambda f: {'cabeca': (4, 10 * S(f), 0)}, espera=lambda f: {'cabeca': (2.5 * S(f, 2), 7 * S(f), 0)}, ataque=lambda f: {'cabeca': (-12 * on(f, .1, .3, .55, .9), 0, 0)}, vitoria=lambda f: {'cabeca': (-14 * np.sin(np.pi * f), 0, 0)}), mexe={'orelha': (0, 0, 5), 'crina1': (2, 0, 0), 'cauda1': (3, 5, 0), 'cauda2': (4, 7, 0), 'fita1': (5, 0, 5)}, tempos=dict(espera=2.4, andar=.8, ataque=1.2))
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 21 * K, y_(404), 6 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.85, .4, 1))
MED = rv.medidas('gevisco', OV[0], OV[1], KO, iris=[[252, 208, 224], [236, 150, 184], [166, 84, 120]], longe=4.6); MED['olho'] = plano(OV, 18)
CARAS = rv.caras(dict(abre=1.45, bravo=.8, pupila=.7, boca=0, sorriso=0), bravo=dict(bravo=1.5), animado=dict(abre=1.7, bravo=.2), assustado=dict(abre=1.9, bravo=0, pupila=.4), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
