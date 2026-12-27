"""245 Cacau bebe: bichinho vinho de carinha creme, olhos enormes, orelhas de folha, topete, casca de cacau verde com nervuras amarelas nas costas, no de corda e duas folhas creme no rabo. A arte mostra a boca aberta entre duas presinhas: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=825)."""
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
_VI, _CR, _VE, _CS, _NV, _NO = ('8e4548', '6a2d36'), ('fde8c4', 'dcb890'), ('a6ae38', '7c842a'), ('b6b42c', '8f8622'), ('dccb40', 'a8962a'), ('9a4c3a', '6c3028')
vinho, creme, verde, casca_, nerv, corda = (dupla(*c) for c in (_VI, _CR, _VE, _CS, _NV, _NO)); VI, VIE, CR, CRE, VE, VEE, CS, CSE, NV, NVE, TINTA, BOCA, LING, FUN = map(c1, (*_VI, *_CR, *_VE, *_CS, *_NV, '1c0c0e', '6a2630', 'f0908c', '555a1e'))
R = Regua(.0025, 1110, 567); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Cacau bebe', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
quadrupede(m, p(0, 1165, 485), p(0, 1105, 480), p(0, 1040, 470), p(43, 1056, 484), p(43, 1053, 522), p(41, 1046, 550), p(58, 1164, 484), p(60, 1164, 524), p(58, 1160, 550)); m.osso('orelha', 'cabeca', p(48, 1018, 425), True); m.osso('cauda1', 'quadril', p(0, 1224, 484))
# ---- corpo
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VI); t.cor(VIE, t.n[..., 1] < -.55); q = (X < 1046 + .25 * (545 - Y)) & (a < 30 + 5 * abs(((Y / 14) % 1) * 2 - 1)) & (Y > 480); t.cor(CR, q); t.cor(CRE, q & (Y > 534)); return t.img
corpo(m, R, [(1210, 480, 1210, 480, 0), (1200, 456, 1201, 520, 46 * K), (1168, 432, 1170, 546, 66 * K), (1120, 420, 1120, 551, 72 * K), (1076, 425, 1076, 549, 68 * K), (1044, 440, 1048, 540, 57 * K), (1026, 465, 1030, 526, 40 * K), (1016, 500, 1016, 500, 0)], (2.4, 3.6), (90, 91), pele, 1.7)
def perna_(t): t.cor(VI); t.cor(VIE, t.n[..., 0] * np.sign(t.x) < -.55); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(36 * K, 1056, 476, 12 * K, 20 * K), (42 * K, 1056, 494, 21 * K, 29 * K), (44 * K, 1055, 512, 24 * K, 30 * K), (42 * K, 1050, 534, 21.5 * K, 27 * K), (41 * K, 1046, 554, 20.5 * K, 26 * K)], (522, 548), perna_, 1.7)
perna(m, R, ('coxa', 'canela', 'pe'), [(48 * K, 1164, 476, 12 * K, 24 * K), (58 * K, 1165, 494, 22 * K, 34 * K), (61 * K, 1165, 512, 24 * K, 33 * K), (59 * K, 1162, 534, 21.5 * K, 28 * K), (58 * K, 1160, 554, 20.5 * K, 26 * K)], (524, 548), perna_, 1.7)
def patinha(o, a, X, w=20):
    H = (0, 1, 0); m.tubo(o, [(*p(a, X + 22, 556), w * .80 * K, 9 * K), (*p(a, X + 8, 554), w * 1.03 * K, 12.5 * K), (*p(a, X - 10, 555), w * 1.05 * K, 12 * K), (*p(a, X - 24, 558), w * .86 * K, 8.4 * K)], creme, 12, H, True)
    for d in (-1, 0, 1): elip(m, o, p(a + d * w * .62, X - 22 + 2.5 * abs(d), 557.5), (w * .40 * K, 9 * K, 9 * K), creme, True, 8)
patinha('mao', 41, 1047); patinha('pe', 58, 1161)
# ---- casca de cacau: meia fava com beira e nervuras
CX, CY, RX, RY, RZ = 1133, 478, 93, 128, 85
def fav(a, X, Y, f=1.): d = np.array([a / RX, (X - CX) / RZ, (Y - CY) / RY]); d = d / np.linalg.norm(d) * f; return p(d[0] * RX, CX + d[1] * RZ, CY + d[2] * RY)
def fava(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CS); t.cor(CSE, (Y > 436 + .16 * (1150 - X)) & (a > 0) | (t.n[..., 1] < -.2)); return t.img
AN = []
for X in CX - RZ * np.cos(np.radians([179.9, 163, 147, 130, 112, 94, 76, 58, 41, 24, 10, .1])):
    c = np.sqrt(max(0, 1 - ((X - CX) / RZ) ** 2)); g = np.radians(np.linspace(0, 90, 12)); AN.append([p(RX * c * np.sin(q), X, CY - RY * c * np.cos(q)) for q in g] + [p(RX * c, X, 487), p(RX * c * .6, X, 489), p(0, X, 489)])
molde(m, 'tronco', AN, fava, 1.8); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def fio(o, L, r, cor, par=True, n=8):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva (no friso, a curva que passa pela direcao de referencia da um no)."""
    P = np.array([tuple(q) for q in L], float); T = uni(np.gradient(P, axis=0)); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; m.tubo(o, [(*q, r, r) for q in P], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C)
cano = lambda o, L, r, cor, par=True, n=8: fio(o, L, r * K, cor, par, n)
BE = SV([(0, 1217, 494), (34, 1211, 488), (64, 1192, 482), (86, 1165, 484), (93, 1136, 489), (89, 1104, 482), (72, 1072, 474), (50, 1054, 478)]); cano('tronco', [fav(a, X, 478, 1.0) * V(1, 0, 1) + V(0, R.p(0, 0, Y)[1], 0) for a, X, Y in BE], 6.6, nerv, True, 9)
cano('tronco', [fav(*q, 1.005) for q in SV([(0, 1080, 360), (0, 1115, 350), (0, 1160, 358), (0, 1195, 390), (0, 1213, 430), (0, 1218, 474)])], 4.6, nerv, False); cano('tronco', [fav(*q, 1.005) for q in SV([(30, 1072, 380), (42, 1105, 366), (52, 1145, 368), (56, 1180, 393), (56, 1200, 430), (58, 1206, 478)])], 4.6, nerv); cano('tronco', [fav(*q, 1.005) for q in SV([(46, 1122, 368), (66, 1132, 392), (84, 1140, 430), (92, 1144, 480)])], 4.6, nerv)
# ---- no e folhas do rabo
for X, Y, r in ((1219, 488, 12), (1227, 484, 11), (1235, 480, 9)): elip(m, 'cauda1', p(0, X, Y), (r * K, r * 1.05 * K, 6 * K), corda, False, 11, 'z')
def folhao(o, L, lado, cor, esp=3., arco=4, par=False):
    Q = SV(L, 3); P = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); E = uni(np.cross(T, V(*lado))); N = np.cross(E, T); return chapa(m, o, [[P[k] + E[k] * Q[k, 3] * K * h - N[k] * (1 - h * h) * arco * K * min(1, Q[k, 3] / 10) for h in (-1, -.5, 0, .5, 1)] for k in range(len(Q))], esp * K, cor, lado, par, 1.9)
def fcreme(t): t.cor(CR); t.cor(CRE, (t.c > .72) & (t.r < .8) | (abs(t.c - .5) < .035) & (t.r < .55)); return t.img
for e in (1, -1): folhao('cauda1', [(3 * e, 1236, 479, 3), (13 * e, 1247, 467 + 4 * (e < 0), 11), (24 * e, 1260, 452 + 10 * (e < 0), 14), (33 * e, 1272, 440 + 14 * (e < 0), 9), (39 * e, 1282, 428 + 18 * (e < 0), 1)], (.78 * e, .15, .62), fcreme)
# ---- cabeca
MA = [((0, 450, 1018), (76, 58, 53, 52, 50), 2.15), ((0, 466, 986), (27, 13, 41, 28, 30), 2.1)]      # (centro a, Y, X), (lado, cima, baixo, frente, tras), expoente
def campo(a, X, Y):
    G = []
    for (_, y0, x0), (l, c, b, fr, tr), e in MA: dy, dx = y0 - Y, x0 - X; G.append((abs(a / l) ** e + abs(dy / np.where(dy > 0, c, b)) ** e + abs(dx / np.where(dx > 0, fr, tr)) ** e) ** (1 / e))
    return -np.log(np.exp(-9 * np.array(G)).sum(0)) / 9
def raiz(g, A, B):      # A dentro, B fora
    for _ in range(34): c = (A + B) / 2; A, B = (c, B) if g(c) < 1 else (A, c)
    return (A + B) / 2
def sup(a, Y, h=0.): return p(a, raiz(lambda X: campo(a, X, Y), 1010., 930.) - h, Y)
def anel(X): y0 = float(np.interp(X, [960, 1000], [470, 458])); return [p(r * np.sin(v), X, y0 - r * np.cos(v)) for v in np.radians(np.linspace(0, 180, 21)) for r in [raiz(lambda q: campo(q * np.sin(v), X, y0 - q * np.cos(v)), 0., 120.) if campo(0., X, y0) < 1 else 0.]]
OV, KO = [], 170 * K; bt = lambda a: 477 - 3 * np.cos(np.pi * np.clip(abs(a) / 12, 0, 2))
MS = [(-1, 461), (12, 460), (17, 447), (21, 430), (32, 418), (50, 417), (62, 427), (67, 444), (66, 462), (80, 470), (72, 478), (82, 488), (76, 492), (70, 520), (-1, 520)]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1034; t.cor(VI); t.cor(VIE, X > 1052); q = f & poli(a, Y, MS); t.cor(CR, q); t.cor(CRE, (t.n[..., 1] < -.72) & q); olho_solto(t, OV, KO, '3a1c16', '1c0c0e')
    f = X < 992; u = f & (Y > bt(a)) & ((a / 23) ** 2.2 + (np.maximum(0, Y - 478) / 21) ** 2 < 1); t.cor(TINTA, f & ((a / 24.4) ** 2.2 + (np.maximum(0, Y - 478) / 22.4) ** 2 < 1) & (Y > bt(a) - 1.4)); t.cor(BOCA, u); t.cor(LING, u & ((a / 15) ** 2 + ((Y - 500) / 13) ** 2 < 1)); return t.img
molde(m, 'cabeca', [anel(X) for X in (1066, 1060, 1048, 1034, 1020, 1006, 995, 986, 979, 973, 968, 964, 961, 959.2)], cara, 2.6); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1000, 440))
# ---- queixo: tampa creme que escorrega para dentro da cabeca quando a boca abre
chapa(m, 'queixo', [[sup(s * 27 * np.sqrt(1 - (r * .93) ** 2.4), bt(s * 24) - .2 + (502 - bt(s * 24)) * r, -2.8 if abs(s) == 1 or r in (0, 1) else -.4 if r == .9 else 1.) for s in np.linspace(-1, 1, 13)] for r in (0, .06, .26, .44, .62, .78, .9, 1)], 1.4 * K, lambda t: t.cor(CR).img, (0, 0, 1), False, 2.4)
elip(m, 'cabeca', p(0, 959.5, 460), (6.6 * K, 4 * K, 3.4 * K), lambda t: t.cor(TINTA).img, False, 10)
m.tubo('cabeca', [(*sup(24, 473, .8), 5 * K, 4.2 * K), (*sup(24.5, 480, 3.4), 4.8 * K, 4 * K), (*sup(24.5, 489, 4.4), 3.2 * K, 2.8 * K), (*sup(24, 498, 5), 0, 0)], lambda t: t.cor(c1('fff6e4')).img, 9, par=True, tampa=False)
mc = lambda o, q, f=vinho, h=.55: mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, n=7, voltas=2)
for q in ([(0, 984, 408, 11), (0, 984, 386, 9), (0, 1002, 356, 0)], [(8, 988, 406, 9), (13, 990, 388, 7), (17, 1000, 368, 0)], [(0, 972, 416, 7), (0, 968, 404, 5), (0, 973, 390, 0)]): mc('cabeca', q)
tf = lambda o, q, f=vinho: m.tubo(o, [(*p(a, X, Y), r * K, r * .5 * K) for a, X, Y, r in SV(q)], f, 6, (0, 0, 1), True, 1.4, tampa=False)      # tufo para o lado
for q in ([(58, 1012, 460, 17), (80, 1014, 465, 12), (98, 1022, 462, 0)], [(56, 1012, 477, 16), (76, 1014, 484, 11), (91, 1021, 488, 0)], [(46, 1014, 492, 15), (62, 1018, 501, 9), (74, 1026, 508, 0)]): tf('cabeca', q)
for q in ([(12, 1012, 506, 12), (14, 1010, 520, 8), (15, 1016, 536, 0)],): mc('cabeca', q, creme)
# ---- orelhas de folha: beira de dentro e beira de fora
def orelha_(o, I, F, fundo, dobra, dens=2.):
    I, F = SV(I), SV(F); G = [[a * (1 - s) + b * s + V(0, dobra * np.sin(np.pi * s) * np.sin(np.pi * min(1, .12 + i / (len(I) - 1))), 0) for s in (0, .2, .4, .6, .8, 1)] for i, (a, b) in enumerate(zip(I, F))]
    def f(t): c = t.c + .10 * np.sin(t.r * 4); t.cor(VE); t.cor(VEE, c > .86); q = (c > .40 + .10 * t.r) & (c < .74 + .12 * (1 - t.r)) & (t.r < .80); t.cor(FUN, q); return t.img
    H = chapa(m, o, [[p(*q) for q in l] for l in G], 3 * K, f, (.2, 0, 1), True, dens); forro(m, o, H, (.2, 0, 1), 4.2 * K, verde, True)
orelha_('orelha', [(23, 986, 408), (27, 995, 384), (40, 1014, 360), (60, 1038, 340), (84, 1063, 317)], [(74, 1022, 454), (100, 1052, 442), (113, 1080, 406), (107, 1084, 362), (87, 1066, 316)], None, 16)
# ---- movimento
orl = lambda f: {**par('orelha', 0, 0, -58 * min(1, max(0, (f - .30) / .25)))}
anima_quadrupede(m, 18, bote='mordida', nuca=.35, queda='barriga', mexe={'orelha': (3, 0, 4), 'cauda1': (4, 7, 0)}, extra=dict(queda=orl, dano=lambda f: par('orelha', 0, 0, -30 * np.sin(np.pi * f))), tempos=dict(andar=.7))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 43 * K, y_(445), 10 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .5, 1))
MED = rv.medidas('cacauBebe', OV[0], OV[1], KO, dict(y=round(y_(478), 4), z=round(z_(957), 4), l=round(22 * K, 4), fim=round(z_(930), 4), k=.10, teto=round(y_(470), 4), pintada=0), iris=[[66, 38, 30], [36, 19, 17], [24, 11, 12]], longe=4.2); MED['olho'] = plano(OV, 6)
CARAS = rv.caras(dict(abre=2.0, bravo=0, pupila=1.55, boca=1., sorriso=0), feliz=dict(boca=1., sorriso=0), animado=dict(boca=1., sorriso=0), bravo=dict(boca=.6, sorriso=0), piscadinha=dict(boca=.7, sorriso=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.4), desconfiado=dict(boca=0), assustado=dict(boca=.6, pupila=.8))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
