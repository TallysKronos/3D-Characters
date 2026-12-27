"""251 Calquim, bebe (linha Rexestrato): pipa de papel em losango com carinha de dinossauro, capuz creme de faixa dourada, varetas, nos azuis, focinho com duas presas e uma pipinha pendurada no cordao, so de um lado. A arte mostra a boca aberta: o queixo e uma tampa laranja.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=805)."""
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
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; m.tubo(o, [(*q, r, r) for q in P], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
_CR, _LA, _OU, _AZ = ('fdedcb', 'd9b98c'), ('fb9d0a', 'bf6204'), ('f6b80c', 'c08408'), ('4875a4', '2e5075')
creme, lar, ouro, azul = (dupla(*c) for c in (_CR, _LA, _OU, _AZ)); CR, CRE, LA_, LAE, OU, OUE, TINTA, BOCA, LING = map(c1, (*_CR, *_LA, *_OU, '2a1408', '5e1a12', 'ee7a62'))
R = Regua(.0030, 1085, 405); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Calquim', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
m.osso('cabeca', None, p(0, 1085, 280)); m.osso('queixo', 'cabeca', p(0, 1095, 290)); m.osso('cauda1', 'cabeca', p(166, 1124, 278)); m.osso('cauda2', 'cauda1', p(178, 1142, 332))
# ---- corpo de pipa: lente em losango
YT = (148, 156, 170, 190, 215, 240, 262, 274, 290, 310, 335, 358, 378, 390); WT = (8, 26, 53, 84, 112, 130, 140, 142, 136, 121, 93, 60, 27, 6); FT = (1094, 1085, 1071, 1054, 1038, 1027, 1022, 1022, 1023, 1027, 1040, 1060, 1078, 1088); BT = (1104, 1111, 1119, 1127, 1133, 1137, 1138, 1138, 1137, 1134, 1126, 1114, 1104, 1096); ST = (1099, 1100, 1101, 1102, 1102, 1102, 1102, 1102, 1102, 1101, 1099, 1096, 1092, 1091)
g_ = lambda T, Y: np.interp(Y, YT, T)
def sup(a, Y, h=0.): w, s, f = g_(WT, Y), g_(ST, Y), g_(FT, Y); return p(a, s - (s - f) * np.sqrt(max(0, 1 - min(1, abs(a) / w) ** 2)) ** 1.1 - h, Y)
YH = lambda a: np.interp(abs(a), (0, 12, 25, 40, 55, 80, 110, 142), (257, 253, 243, 237, 237, 244, 256, 269))
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < g_(ST, Y); t.cor(CR); q = f & (Y > YH(a) - 6); t.cor(LA_, q); t.cor(LAE, q & (a + .95 * (Y - 270) > 124) & ((a > 40) | (Y > 370)))
    t.cor(CRE, ~f & (Y > 262 + .05 * a)); t.cor(OU, ~f & (abs(Y - 206 - .0026 * (a - 30) ** 2) < 4.5 * np.clip((122 - a) / 60, 0, 1)))
    u = f & ((a / 30) ** 3 + (abs(Y - 349) / 14.6) ** 3 < 1) & (Y > 330); t.cor(TINTA, f & ((a / 31.6) ** 3 + (abs(Y - 349) / 16.2) ** 3 < 1) & (Y > 330)); t.cor(BOCA, u); t.cor(LING, u & ((a / 21) ** 2 + ((Y - 366) / 13) ** 2 < 1)); return t.img
molde(m, 'cabeca', [[p(g_(WT, Y) * np.sin(q), g_(ST, Y) - ((g_(ST, Y) - g_(FT, Y)) * np.cos(q) ** 1.1 if q <= np.pi / 2 else (g_(ST, Y) - g_(BT, Y)) * abs(np.cos(q)) ** 1.1), Y) for q in np.radians(np.linspace(0, 180, 19))] for Y in YT], pele, 2.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- capuz de papel, com faixa dourada
def capuz(t):
    Y, a = R.Y(t.y), abs(t.x) / K; t.cor(CR); yb = np.interp(a, (0, 8, 20, 35, 60, 90, 124), (224, 217, 209, 206, 209, 222, 248)); t.cor(OU, abs(Y - yb) < np.interp(a, (0, 35, 90, 122), (5.5, 5, 4, 0))); t.cor(CRE, (a < 1.2 + .03 * (Y - 160)) & (Y > 164) & (Y < 198)); t.cor(CRE, Y > YH(a) - 2.4); return t.img
YA = lambda a: float(np.interp(abs(a), WT[:8], YT[:8]))
chapa(m, 'cabeca', [[sup(a, YA(a) + (YH(a) - YA(a)) * r, -1. if r == 0 else 3.8) for a in np.linspace(-137, 137, 25)] for r in (0, .08, .35, .68, 1)], 3.6 * K, capuz, (0, .2, 1), False, 2.2)
# ---- varetas e nos azuis
def bola(o, c, r, cor, par=True, n=14):
    """Bolinha oval com mais aneis que elip, para no grande nao ficar quadrado."""
    q = np.radians([-90, -72, -52, -30, -10, 10, 30, 52, 72, 90]); m.tubo(o, [(c[0], c[1] + r[1] * np.sin(g), c[2], r[0] * np.cos(g) * (abs(g) < 1.5), r[2] * np.cos(g) * (abs(g) < 1.5)) for g in q], cor, n, (0, 0, 1), par, livre=not par, tampa=False, tang=[(0, 1, 0)] * 10)
for s in (1,): fio(m, 'cabeca', [p(*q) for q in SV([(134, 1099, 290), (104, 1097, 325), (68, 1094, 354), (20, 1089, 381)])], 8.5 * K, creme, True, 9)
for c, r in (((9, 1099, 147), (16, 13.5, 23)), ((137, 1103, 263), (17, 13.5, 18)), ((133, 1102, 283), (16, 13.5, 17)), ((9.5, 1089, 385), (14.5, 18, 20))): bola('cabeca', p(*c), tuple(x * K for x in r), azul)
# ---- focinho, narinas e presas
def foc(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, Y > 330 - .0016 * a ** 2); t.cor(TINTA, ((a - 17 + .5 * (Y - 303)) / 2.4) ** 2 + ((Y - 303) / 4.6) ** 2 < 1); return t.img
FY = ((284, 6), (287, 20), (293, 34), (303, 45), (315, 51), (325, 51), (332, 46), (336, 38)); chapa(m, 'cabeca', [[sup(w * s, Y + (2.5 * (1 - s * s) if i > 5 else 0), -2 if abs(s) == 1 or i == 0 else 1 if i == 7 else 11 * (1 - s ** 4) * min(1, .35 + i / 4)) for s in np.linspace(-1, 1, 15)] for i, (Y, w) in enumerate(FY)], 2 * K, foc, (0, 0, 1), False, 2.4)
m.tubo('cabeca', [(*sup(34, 325, 7), 6 * K, 5 * K), (*sup(34.5, 333, 7), 5 * K, 4 * K), (*sup(34, 343, 5), 0, 0)], lambda t: t.cor(c1('fffaf0')).img, 8, par=True, tampa=False)
chapa(m, 'queixo', [[sup(s * 42 * (1 - .8 * max(0, r - .1) ** 5) ** .5, 329 + 43 * r, -5 if abs(s) == 1 or r in (0, 1) else .6) for s in np.linspace(-1, 1, 13)] for r in (0, .08, .3, .52, .74, .92, 1)], 1.2 * K, lambda t: t.cor(LA_).img, (0, 0, 1), False, 2.4)
# ---- rabo: rolinhos creme, cordao e pipinha de quatro faces
for c, r in (((150, 1112, 272), 15.5), ((160, 1119, 275), 13), ((168, 1126, 279), 10)): elip(m, 'cabeca' if r > 14 else 'cauda1', p(*c), (r * .8 * K, r * K, r * K), creme, False, 10)
fio(m, 'cauda1', [p(*q) for q in SV([(166, 1125, 278), (174, 1133, 288), (178, 1140, 306), (178, 1142, 334)])], 5 * K, lar, False)
m.tubo('cauda2', [(*p(178, 1142, Y), r * K, r * K) for Y, r in ((328, 0), (368, 27), (418, 0))], lambda t: (t.cor(OU), t.cor(CR, R.Y(t.y) > 367), t.cor(CRE, (R.Y(t.y) > 367) & (t.n[..., 0] > .2) & (t.n[..., 2] < 0)), t.img)[-1], 4, (0, 0, 1), livre=True, tampa=False, dens=1.4)
# ---- movimento: flutua como pipa; no ataque sobe, embica e bate o maxilar no chao
def bate_(Z):
    c = lambda x, y=0, z=0, **k: {'cabeca': (x, y, z), 'cauda1': (-x * .4, 0, 0), **k}
    return cena((0, Z), (.24, c(-24, 0, -10, salto=.26, pos=(0, 0, -.12))), (.36, c(-30, 0, -14, salto=.32, pos=(0, 0, -.14))), (.47, c(34, 0, 4, salto=0, pos=(0, 0, .22)), 'cai'), (.53, c(26, 0, -4, salto=.05, pos=(0, 0, .24)), 'bate'), (.60, c(36, 0, 3, salto=0, pos=(0, 0, .26)), 'cai'), (.70, c(33, 0, 0, salto=0, pos=(0, 0, .26))), (.86, c(-8, 0, 0, salto=.10, pos=(0, 0, .08))), (1, Z))
anima_voa(m, .05, queda='costas', deita={'cabeca': (-74, 16, 6), 'cauda1': (10, 0, 0)}, mexe={'cauda1': (3, 0, 5), 'cauda2': (4, 0, 6)}, cenas=dict(ataque=bate_), tempos=dict(ataque=1.3))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 0, 11.5 * K, 19.5 * K; OC = V(*sup(43, 275)); NO = uni(np.cross(V(*sup(53, 275)) - V(*sup(33, 275)), V(*sup(43, 265)) - V(*sup(43, 285)))); print('olho', OC, NO); NO = uni(NO * V(.9, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '18b4b8', 'c86c06', '10202c', (-.022, .0015, .0028, .0042, .0050), oval=True)
yb = y_(340); MED = rv.medidas('calquim', OC, NO, KO, dict(y=round(yb, 4), z=round(z_(1000), 4), l=.004, fim=round(z_(990), 4), k=.08, teto=round(yb, 4), pintada=0), iris=[[96, 232, 222], [24, 184, 188], [8, 118, 136]], longe=4.2); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 0, .004, oval=True)
CARAS = rv.caras(dict(abre=1.95, bravo=0, pupila=.75, boca=0, sorriso=0), feliz=dict(boca=.7, arco=.9, sorriso=0), animado=dict(boca=1., sorriso=0), bravo=dict(boca=1., sorriso=0, bravo=.9), assustado=dict(boca=.8), piscadinha=dict(boca=.6, sorriso=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
