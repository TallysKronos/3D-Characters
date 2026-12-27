"""265 Cavalume, crianca: cavalo-marinho de abobora: cabeca redonda de gomos com talo em caracol, mascara roxa, olho ambar, focinho em tubo creme, corpo de lanterna com varetas e losango, gola verde, nadadeiras de petala e cauda listrada com duas flores penduradas. Boca e so o furo do focinho.
Medidas lidas na ficha com regua (frente com centro em X=681; o perfil olha para a direita: aqui X = 1970 - X da ficha). Talo e cauda vao na diagonal: a ficha os mostra de lado na frente e no perfil."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from canino_vivo import corpo, perna
from voo import poli, molde, anima_voa
import rosto_vivo as rv
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
_LA, _RX, _CR, _OU, _OL, _AM = ('f5701c', 'c44c10'), ('6b2a58', '461a3c'), ('fdefd2', 'e0bf94'), ('f3b45a', 'c98436'), ('74902c', '4c6420'), ('fcb81c', 'd88c10')
lar, roxo, creme, cana_, oliva, ambar = (dupla(*c) for c in (_LA, _RX, _CR, _OU, _OL, _AM)); LA_, LAE, RX, RXE, CR, CRE, OU, OUE, OL, OLE, AM, AME, TINTA = map(c1, (*_LA, *_RX, *_CR, *_OU, *_OL, *_AM, '1a0a10'))
R = Regua(.0025, 985, 500); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Cavalume', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
m.osso('corpo', None, p(0, 985, 312)); m.osso('cabeca', 'corpo', p(0, 980, 205)); m.osso('broto', 'cabeca', p(0, 985, 62)); m.osso('asa', 'corpo', p(28, 997, 222), True); m.osso('gola', 'corpo', p(30, 970, 226), True)
# ---- lanterna de abobora com varetas
AY, AR = (227, 232, 240, 252, 275, 303, 330, 355, 375, 388, 396), (26, 40, 52, 68, 89, 102, 104, 96, 77, 54, 28)
def abob(t): Y = R.Y(t.y); g = np.arctan2(abs(t.x), t.z); t.cor(LA_); t.cor(LAE, Y > 362 - 12 * np.sin(g * 4) ** 2); return t.img
molde(m, 'corpo', [[(r * K * np.sin(g) if 0 < g < 3.14 else 0, p(0, 0, Y)[1], r * K * np.cos(g) * .97) for g in np.radians(np.linspace(0, 180, 21))] for Y, r in SV(list(zip(AY, AR)), 1)], abob, 1.8); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
S_ = lambda g, Y, h=0.: (lambda r: p(r * np.sin(np.radians(g)), 985 - r * .97 * np.cos(np.radians(g)), Y))(np.interp(Y, AY, AR) + h)
for g in (0, 45, 90, 135, 180):
    e = 0 < g < 180; fio(m, 'corpo', [S_(g, Y, 1.5) for Y in np.r_[312 if g == 0 else 231, np.linspace(318 if g == 0 else 244, 384, 9), 394]], 3.6 * K, cana_, e, 7); elip(m, 'corpo', S_(g, 395, 0), (8 * K, 6 * K, 8 * K), oliva, e, 8)
    if g: u, v = V(*S_(g, 336 if g != 90 else 324, 1.5)), V(*S_(g, 350 if g != 90 else 338, 1.5)); [elip(m, 'corpo', u + (v - u) * h, (7.4 * K, 4.6 * K, 7.4 * K), oliva, e, 8) for h in (.2, .8)]
G = chapa(m, 'corpo', [[S_(np.degrees(np.arcsin(min(.9, w * s / np.interp(Y, AY, AR)))), Y, 4) for s in (-1, -.5, 0, .5, 1)] for Y, w in ((249, .6), (264, 10), (281, 20), (297, 10), (314, .6))], 3 * K, lambda t: (t.cor(AM), t.cor(AME, t.beira < .008), t.img)[-1], (0, 0, 1), False, 2.4)
fio(m, 'corpo', [p(36 * np.sin(g), 985 - 34 * np.cos(g), 227) for g in np.linspace(0, 2 * np.pi, 25)], 5.4 * K, oliva, False, 8, True)
for g in (0, 45, 100, 150): elip(m, 'corpo', p(37 * np.sin(np.radians(g)), 985 - 35 * np.cos(np.radians(g)), 228), (8.6 * K, 8.6 * K, 8.6 * K), oliva, g > 0, 8)
# ---- nadadeiras de petala: grande para fora e para tras, pequena caida na frente
def pet(t): t.cor(CR); e = ((2 * t.c - 1) / .74) ** 2 + ((t.r - .50) / .39) ** 2 < 1; t.cor(RX, e | (abs(2 * t.c - 1) < .55) & (t.r < .5)); t.cor(RXE, (abs(2 * t.c - 1) < .12 * (1 - t.r)) & (t.r < .75)); return t.img
def petala(o, raiz, ponta, w, olha, dob=.10):
    a, b = V(*p(*raiz)), V(*p(*ponta)); L = np.linalg.norm(b - a); q = V(*uni(V(*olha))); l = uni(np.cross(b - a, q)); G = chapa(m, o, [[a + (b - a) * f + q * (dob * L * np.sin(np.pi * f) + 2.5 * K * (1 - s * s)) + l * s * w * K * h for s in (-1, -.5, 0, .5, 1)] for f, h in ((0, .22), (.2, .50), (.42, .84), (.64, 1), (.80, .95), (.92, .68), (1, .30))], 3 * K, pet, olha, True, 2.); forro(m, o, G, olha, 4 * K, pet)
for P_, w, X0 in (((84, 1060, 173), 25, 1007), ((121, 1086, 211), 25, 1000), ((112, 1062, 256), 23, 993)): petala('asa', (30, X0, 221), P_, w, (.75, .1, 1))
for P_, w in (((74, 952, 236), 12), ((62, 944, 262), 13)): petala('gola', (33, 972, 228), P_, w, (.8, .5, .9))
# ---- pescoco e cabeca
def pesc(t): Y = R.Y(t.y); t.cor(LA_); f = (t.n[..., 2] > .25); t.cor(CR, f); t.cor(CRE, f & ((abs(Y - 193) < 1) | (abs(Y - 209) < 1) | (Y < 178))); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((230, 982, 33, 32), (216, 980, 27, 28), (200, 978, 23, 25), (184, 978, 23, 26), (166, 980, 27, 30))], pesc, 16, livre=True, tampa=False, dens=1.4)
MASC = [(60, 104), (36, 116), (22, 127), (12, 158), (32, 153), (52, 160), (60, 140)]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; g = np.degrees(np.arctan2(a, 982 - X)); t.cor(LA_); t.cor(LAE, (abs((g + 22) % 44 - 22) < 1.1) & ((g > 12) | (Y < 122)) & (Y < 150)); f = X < 978; t.cor(CR, f & (Y > 150 - 9 * np.clip(1 - a / 16, 0, 1))); t.cor(CRE, Y > 164); t.cor(RX, f & poli(a, Y, MASC)); t.cor(LAE, (X > 985) & (Y > 150)); t.cor(TINTA, f & (abs(Y - 98 - .035 * (a - 31) ** 2) < 1.3) & (abs(a - 31) < 8)); return t.img
CAB = lambda l, v, k=1.: p(71 * k * np.sin(l) * np.sin(v), 982 - 73 * k * np.cos(l), 117 - 55 * k * np.sin(l) * np.cos(v))
molde(m, 'cabeca', [[CAB(l, v) for v in np.radians(np.linspace(0, 180, 21))] for l in np.radians([179.9, 160, 140, 122, 106, 92, 78, 64, 50, 36, 22, 10, .1])], cara, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def capuz(t): t.cor(LA_); t.cor(LAE, (t.r > .90) | (abs((t.c * 4) % 1 - .5) > .47)); return t.img
GG = np.radians(np.linspace(-92, 92, 17)); chapa(m, 'cabeca', [[(lambda y: (lambda q: p(q * 73 * np.sin(g), 982 + q * 75 * np.cos(g), y))(np.sqrt(max(0, 1 - ((117 - min(y, 158)) / 57) ** 2)) + .055 * r))((1 - r) * 62 + r * (124 + 38 * np.cos(g) + 14 * (abs(np.sin(2 * g)) < .05) * (abs(g) < .1))) for g in GG] for r in (0, .25, .5, .75, 1)], 3 * K, capuz, (0, 0, -1), False, 1.6)
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((928, 149, 26, 20), (912, 151, 19, 16.5), (896, 154, 13.5, 13), (878, 157, 12, 12), (866, 159, 14, 14), (859, 160, 17, 17), (856, 160.5, 16, 16), (856.4, 160.5, 9.5, 9.5), (866, 159, 7.5, 7.5), (867, 159, 0, 0))], lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 1] < -.45), t.cor(TINTA, (R.X(t.z) < 868) & (np.hypot(t.x, t.y - p(0, 0, 160)[1]) < 9.6 * K)), t.img)[-1], 14, (0, 1, 0), livre=True, tampa=False, tang=[tuple(uni(V(0, -.10, 1)))] * 10, dens=1.8)
# ---- talo em caracol, na diagonal
m.tubo('cabeca', [(*p(0, 985, Y), r * K, r * K) for Y, r in ((55, 0), (56, 14), (60, 22), (66, 27), (69, 20))], oliva, 12, livre=True, tampa=False)
for g in range(0, 360, 45): elip(m, 'cabeca', p(24 * np.sin(np.radians(g)), 985 - 24 * np.cos(np.radians(g)), 67), (9 * K, 5 * K, 9 * K), oliva, False, 7)
dg = lambda h, Y, k=.8: p(h * k, 985 - h * k, Y)      # para o lado e para a frente (h > 0) ou para tras (h < 0)
TL = SV([(0, 62, 11), (5, 48, 9), (6, 34, 8.4), (-2, 20, 8), (-20, 12, 7.4), (-38, 18, 6.8), (-44, 32, 6), (-36, 43, 5.2), (-24, 41, 4.4), (-21, 32, 3), (-26, 29, 0)], 2); fio(m, 'broto', [dg(*q[:2]) for q in TL], np.maximum(TL[:, 2], .2) * K, oliva, False, 9)
# ---- cauda listrada em caracol e flores penduradas
CA = [(-8, 386, 27), (-20, 406, 27), (-26, 430, 26.5), (-19, 456, 25), (2, 473, 22), (28, 472, 19), (47, 456, 16), (51, 436, 12.5), (40, 422, 9.5), (26, 424, 7.5), (22, 435, 5.5), (31, 441, 2)]; C1 = [(*dg(h, Y, .85), r * K) for h, Y, r in CA]
def anda_c(P):
    P = SV(P, 2); X_ = P[:, :3]; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(X_, axis=0), axis=1))]; return P, s / s[-1]
PC, SC = anda_c(C1); NOR = V(-.707, 0, .707)
def cauda_(t):
    q = t.s; w = (q * 9.5 + .1) % 1; t.cor(RX); t.cor(OL, w < .45); y, h = R.Y(t.y), ((t.x + t.z) / 2 / K / .85); d = abs(h + 25) / 10 + abs(y - 430) / 15; f = (t.n @ NOR > .1) if t.n.ndim == 2 else (t.n[..., 0] * NOR[0] + t.n[..., 2] * NOR[2] > .1); t.cor(RX, f & (d < 1.7) & (q < .4)); t.cor(AM, f & (d < 1) & (q < .4)); return t.img
nn = len(PC) - 1; m.osso('cauda1', 'corpo', PC[2][:3]); m.osso('cauda2', 'cauda1', PC[9][:3]); m.osso('cauda3', 'cauda2', PC[15][:3]); cobra(m, [('cauda1', 0, 9), ('cauda2', 9, 15), ('cauda3', 15, nn)], PC, [tuple(NOR)] * len(PC), cauda_, 12, 1.5)
for i, o in ((3, 'cauda1'), (8, 'cauda1')): d = uni(PC[i + 1][:3] - PC[i - 1][:3]); u = uni(NOR - d * (NOR @ d)); v = np.cross(d, u); fio(m, o, [PC[i][:3] + (u * np.cos(g) + v * np.sin(g)) * PC[i][3] * 1.05 for g in np.linspace(0, 2 * np.pi, 19)], 4 * K, cana_, False, 7, True)
u0 = V(*dg(60, 433, .85)); m.osso('fita1', 'cauda3', u0); elip(m, 'fita1', u0, (6 * K,) * 3, oliva, False, 8)
for (h, Y), k_, D_ in (((74, 462), _CR, (-.02, -1)), ((96, 452), _LA, (.30, -1))):
    b0 = V(*dg(h, Y, .85)); fio(m, 'fita1', [u0, u0 * .5 + b0 * .5 + V(0, 7 * K, 0), b0], 2.6 * K, oliva, False, 7); elip(m, 'fita1', b0, (6.4 * K, 5.4 * K, 6.4 * K), oliva, False, 8); d = uni(V(.707 * D_[0], D_[1], .707 * D_[0])); la = uni(np.cross(d, NOR)); c_ = dupla(*k_)
    G = [[b0 + d * (y + dp * (r == 1)) * K + la * s * w * K + NOR * (6 * (1 - s * s) - 2) * K * (.4 + .6 * r) for s, dp in ((-1, 7), (-.66, -4), (-.33, 2), (0, 11), (.33, 2), (.66, -4), (1, 7))] for r, y, w in ((0, 3, 4), (.3, 10, 12), (.65, 20, 16), (1, 30, 17))]; G = chapa(m, 'fita1', G, 3 * K, c_, tuple(NOR), False, 1.8); forro(m, 'fita1', G, tuple(NOR), 7 * K, c_, False)
# ---- movimento: flutua batendo as nadadeiras; o golpe e um rodopio
anima_voa(m, .05, 13, 2, golpe='giro', queda='costas', mexe={'broto': (3, 0, 4), 'gola': (0, 4, 5), 'cauda1': (4, 5, 0), 'cauda2': (0, 7, 0), 'cauda3': (0, 8, 0), 'fita1': (4, 0, 7)}, tempos=dict(espera=2.6))
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 0, 17 * K, 18 * K
def pousa_(a, Y): s = np.sqrt(max(0, 1 - (a / 71) ** 2 - ((117 - Y) / 55) ** 2)); return V(*p(a, 982 - 73 * s, Y)), uni(V(a / 71 ** 2, (117 - Y) / 55 ** 2, s / 73))
OC, NO = pousa_(32, 134); NO = uni(NO * V(1, .5, 1)); pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'fcc030', _RX[0], '1a0a10', (-.022, .0015, .0028, .0042, .0050), oval=True)
MED = rv.medidas('cavalume', OC, NO, KO, iris=[[255, 206, 60], [250, 176, 24], [214, 126, 8]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 4, .0030, oval=True)
CARAS = rv.caras(dict(abre=1.5, bravo=.35, pupila=.8, boca=0, sorriso=0), animado=dict(abre=2.1, pupila=.9), bravo=dict(abre=1.3, bravo=1.05, pupila=.6), assustado=dict(abre=2.6, pupila=.5), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # so o furo do focinho
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
