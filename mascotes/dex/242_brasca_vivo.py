"""242 Brasca, bebe: brasa redonda vermelha dentro de uma casca de castanha com duas petalas creme cruzadas na frente, olho verde de gato, talo creme com galhinhos, no verde e uma labareda enorme amarrada na ponta com duas fitas verdes. A arte mostra a boca aberta: o queixo e uma tampa vermelha que escorrega para dentro da casca.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=627). A labareda pende para tras no perfil e para o lado na frente: aqui vai na diagonal, que serve as duas vistas."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from canino_vivo import olho_solto, plano
from voo import molde, poli, anima_voa
import rosto_vivo as rv
_VM, _CR, _MR, _VD = ('c93a39', '8c1f2f'), ('fbe0bf', 'd9ab80'), ('84492f', '5a2e20'), ('6a9a3c', '3f6a2a')
verm, creme, marrom, verde = (dupla(*c) for c in (_VM, _CR, _MR, _VD)); VM, VME, CR, CRE, MR, MRE, VD, VDE, TINTA, BOCA, LING = map(c1, (*_VM, *_CR, *_MR, *_VD, '1e0c10', '5a1020', 'ee6a68'))
R = Regua(.0022, 925, 533); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Brasca', (1024, 1024), 15000, min_tri=300)
m.osso('cabeca', None, p(0, 925, 450)); m.osso('queixo', 'cabeca', p(0, 925, 408)); m.osso('crina1', 'cabeca', p(0, 912, 322)); m.osso('crina2', 'crina1', p(52, 992, 185)); m.osso('fita1', 'crina2', p(116, 1087, 88))
def traco(u, v, pts, n=5):
    Q = suave(np.array(pts, float), n); d = np.zeros(np.shape(u), bool)
    for a, b in zip(Q, Q[1:]):
        e = b[:2] - a[:2]; k = np.clip(((u - a[0]) * e[0] + (v - a[1]) * e[1]) / (e @ e + 1e-9), 0, 1); d |= np.hypot(u - a[0] - k * e[0], v - a[1] - k * e[1]) < a[2] + k * (b[2] - a[2])
    return d
# ---- bola: brasa em cima, castanha embaixo da linha das petalas
RX, RY, RZ, YC = 95, 88.5, 95, 443; C0 = V(*p(0, 925, YC)); BA = np.array([(0, 531), (14, 512), (30, 489), (48, 468), (66, 452), (85, 441), (105, 434), (125, 428), (150, 423), (180, 419)], float)      # beira da petala: azimute em graus (0 = frente) e altura
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; g = np.degrees(np.arctan2(a, 925 - X)); f = X < 925; b = np.interp(g, BA[:, 0], BA[:, 1]); t.cor(VM); t.cor(VME, (Y > b - 9) & f | (X > 962)); t.cor(CR, f & (Y > 340) & poli(a, Y, [(-1, 340), (30, 340), (29, 368), (32, 380), (24, 381), (18, 374), (9, 383), (0, 406), (-1, 406)])); t.cor(TINTA, f & (a < 5.5) & (abs(Y - 435.5 + .10 * a * a / 3) < .9))
    q = Y > b + 8; t.cor(MR, q); t.cor(MRE, q & ((Y > 505) | (g > 100))); s = 66 + .010 * np.maximum(0, 531 - Y) ** 1.9; t.cor(MRE, q & (abs(g - s) < 1.6)); t.cor(TINTA, q & (abs(g - s) < .5))
    olho_solto(t, OV, KO, '86b83c', '1e0c10', 'eef2b4'); u = f & (a < 27) & (Y > 442.5 + 3 * np.cos(np.pi * np.clip(a / 13, 0, 2)) + .5) & ((a / 27.5) ** 2.2 + (np.maximum(0, Y - 444) / 37) ** 2 < 1); t.cor(BOCA, u); t.cor(TINTA, f & (a < 27) & (abs(Y - 441.6 - 3 * np.cos(np.pi * np.clip(a / 13, 0, 2))) < 1.)); t.cor(LING, u & ((a / 17) ** 2 + ((Y - 478) / 19) ** 2 < 1)); return t.img
OV, KO = [], 178 * K
molde(m, 'cabeca', [[p(RX * np.sin(l) * np.sin(v), 925 - RZ * np.cos(l), YC - RY * np.sin(l) * np.cos(v)) for v in np.radians(np.linspace(0, 180, 17))] for l in np.radians([179.9, 168, 153, 137, 120, 103, 86, 69, 53, 38, 24, 11, .1])], cara, 2.8); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def sup(a, Y, f=1.): q = 1 - (a / RX) ** 2 - ((Y - YC) / RY) ** 2; return p(a, 925 - (RZ * np.sqrt(max(q, 1e-4)) + f), Y)
# ---- queixo: tampa vermelha
def bt(a): return 442.5 + 3 * np.cos(np.pi * np.clip(abs(a) / 13, 0, 2))
def tampa(t): return t.cor(VM).img
chapa(m, 'queixo', [[sup(s * 31 * np.sqrt(1 - (r * .93) ** 2.4), bt(s * 27) - .2 + (490 - bt(s * 27)) * r, -2.8 if abs(s) == 1 or r in (0, 1) else -.4 if r == .9 else 1.) for s in np.linspace(-1, 1, 13)] for r in (0, .06, .26, .44, .62, .78, .9, 1)], 1.6 * K, tampa, (0, 0, 1), False, 2.4)
# ---- petalas creme
def fora(q, f): d = V(*q) - C0; e = np.sqrt((d[0] / (RX * K)) ** 2 + (d[1] / (RY * K)) ** 2 + (d[2] / (RZ * K)) ** 2); return tuple(C0 + d / e * f)
U = suave(np.array([(1, 866, 531), (13, 858, 505), (29, 852, 477), (54, 862, 452), (76, 880, 434), (93, 912, 422), (99, 945, 414), (88, 982, 409), (55, 1012, 405), (14, 1026, 404)], float), 2); L_ = suave(np.array([(3, 880, 533), (22, 880, 522), (47, 880, 503), (70, 884, 480), (88, 902, 463), (101, 935, 455), (104, 962, 450), (90, 996, 447), (57, 1018, 441), (14, 1027, 437)], float), 2)
def pet(t): t.cor(CR); t.cor(CRE, (t.r > .80) | (t.c < .10) & (t.r > .5)); return t.img
chapa(m, 'cabeca', [[fora(p(*(u * (1 - r) + l * r)), f) for u, l in zip(U, L_)] for r, f in ((0, 1.0), (.10, 1.065), (.35, 1.115), (.65, 1.125), (.90, 1.075), (1, .99))], 3 * K, pet, (.6, 0, 1), True, 1.7)
def bico(o, L, cor, h=.55): Q = suave(np.array(L, float), 2); P = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); m.tubo(o, [(*q, max(r, 0) * K, max(r, 0) * h * K) for q, r in zip(P, Q[:, 3])], cor, 8, (0, 0, 1), True, 1.4, tampa=False, tang=list(T), livre=True)
bico('cabeca', [(93, 940, 446, 9), (104, 958, 436, 12), (109, 975, 420, 11), (107, 988, 402, 7), (99, 996, 383, 0)], creme, .9)
# folhas marrons que sobem por dentro, e a folha de tras
chapa(m, 'cabeca', [[fora(p(a, X, Y), f) for a, X, Y in l] for l, f in (([(86, 916, 420), (90, 950, 420), (70, 992, 418)], 1.05), ([(78, 916, 392), (78, 948, 390), (62, 978, 396)], 1.07), ([(65, 920, 371), (62, 942, 368), (55, 960, 376)], 1.10), ([(54, 930, 353), (52, 936, 350), (51, 942, 355)], 1.17))], 3.4 * K, lambda t: (t.cor(MR), t.cor(MRE, t.c > .5), t.img)[-1], (1, .3, 0), True, 1.5)
FT = [(531, 3, 1.03), (505, 30, 1.055), (470, 48, 1.10), (440, 47, 1.13), (415, 30, 1.13), (397, 14, 1.13), (386, 2, 1.13)]; chapa(m, 'cabeca', [[fora(p(w * s, 1000 + 40 * (1 - s * s), Y), f + .03) for s in (-1, -.5, 0, .5, 1)] for Y, w, f in FT], 4 * K, lambda t: (t.cor(MR), t.cor(MRE, abs(t.c - .5) > .43), t.img)[-1], (0, 0, -1), False, 1.4)
# ---- no do pescoco, talo e galhinhos
for Y, r in ((356, 19.5), (347, 17.5)): m.tubo('cabeca', [(*p(0, 909, Y + d), r * k * K, r * k * K) for d, k in ((6, .82), (3.6, 1), (-3.6, 1), (-6, .82))], verde, 14, (0, 0, 1), livre=True)
m.tubo('crina1', [(*p(0, X, Y), r * K, r * K) for X, Y, r in ((910, 350, 14), (911, 336, 13), (914, 324, 14), (917, 312, 15), (919, 302, 12))], creme, 12, (0, 0, 1), livre=True)
def galho(L): Q = suave(np.array(L, float), 2); P = np.array([p(*q[:3]) for q in Q]); m.tubo('crina1', [(*q, max(r, 0) * K, max(r, 0) * K) for q, r in zip(P, Q[:, 3])], creme, 9, (0, 0, 1), livre=True, tampa=False, tang=list(uni(np.gradient(P, axis=0))))
galho([(4, 914, 322, 10), (17, 909, 314, 9.5), (29, 905, 306, 8), (32, 904, 297, 6), (27, 905, 290, 0)]); galho([(-4, 916, 322, 10), (-16, 924, 314, 9.5), (-28, 932, 306, 8), (-32, 936, 297, 6), (-27, 936, 290, 0)])
# ---- labareda
HQ = suave(np.array([(0, 919, 314, 9), (1, 922, 296, 14), (4, 930, 272, 27), (14, 946, 243, 45), (31, 968, 212, 58), (54, 997, 180, 62), (77, 1031, 149, 54), (97, 1060, 121, 38), (110, 1079, 99, 18), (116, 1087, 88, 9)], float), 2); HP = np.array([p(*q[:3]) for q in HQ]); HT = uni(np.gradient(HP, axis=0)); hs = np.r_[0, np.cumsum(np.linalg.norm(np.diff(HP, axis=0), axis=1))]; hs /= hs[-1]; AF = uni(V(.45, 0, 1)); n = 20; HG = []
for q, t, r in zip(HP, HT, HQ[:, 3]):
    f = uni(AF - t * (AF @ t)); l = np.cross(t, f); HG.append([q + (f * np.cos(g) + l * np.sin(g)) * r * K for g in np.linspace(-np.pi, np.pi, n + 1)])
CH = [(0, -.05, .34), (.02, .12, .26), (.03, .26, .17), (.10, .40, .15), (.17, .52, .17), (.10, .64, .15), (-.10, .74, .10), (-.26, .84, .045), (-.32, .91, .004)]; CB = [(.10, .56, .14), (.32, .60, .10), (.46, .70, .06), (.44, .80, .004)]
def fogo(t):
    w = ((t.u - .5) * 4 + 1) % 2 - 1; v = np.interp(t.v, np.linspace(0, 1, len(hs)), hs) * 0 + t.v; t.cor(VM); t.cor(VME, (abs(w) > .55) & (v > .12) & (w > 0) | (v > .955)); q = traco(w, v, CH) | traco(w, v, CB); t.cor(CR, q); return t.img
b = degrau(hs, .30, .62); couro(m, ('crina1', 'crina2'), np.array(HG), np.repeat(np.stack([1 - b, b], -1)[:, None], n + 1, 1), fogo, 2., tuple(HP[10])); m.pecas[-1].update(par=False, livre=True)
e = HT[-1]; c = V(*p(116, 1087, 88))
for h, r in ((-4, 14.5), (5, 13)): m.tubo('crina2', [(*(c + e * (h + d) * K), r * k * K, r * k * K) for d, k in ((-6, .8), (-3.4, 1), (3.4, 1), (6, .8))], verde, 12, (0, 0, 1), livre=True, tang=[tuple(e)] * 4)
m.tubo('crina2', [(*p(119, 1091, 80), 8 * K, 8 * K), (*p(125, 1099, 71), 6.5 * K, 6.5 * K), (*p(129, 1102, 62), 0, 0)], verm, 9, (0, 0, 1), livre=True, tampa=False)
def fitav(t): t.cor(VD); t.cor(VDE, t.r > .62); return t.img
for A, B in (([(118, 78), (148, 68), (183, 80), (218, 95), (248, 79)], [(122, 88), (150, 88), (180, 108), (214, 119), (249, 80)]), ([(119, 84), (150, 88), (180, 110), (212, 135), (244, 128)], [(118, 95), (142, 104), (166, 136), (206, 157), (245, 129)])):
    A, B = (suave(np.array(q, float), 3) for q in (A, B)); z = lambda a: 1088 + (a - 116) * 1.02
    chapa(m, 'fita1', [[p(*(lambda q: (q[0] - 4 * np.sin(np.pi * r), z(q[0]) - 5 * np.sin(np.pi * r), q[1]))(a * (1 - r) + b * r)) for a, b in zip(A, B)] for r in (0, .33, .67, 1)], 2.6 * K, fitav, (1, 0, 1), False, 1.6)
# ---- movimento: flutua baixo; no ataque encosta a ponta quente no chao e gira riscando o espiral
def risca(Z):
    g = lambda y, k=10, s=.004: {'cabeca': (k * np.cos(np.radians(y)), y, k * np.sin(np.radians(y))), 'crina1': (10, 0, 0), 'crina2': (8, 0, 6), 'salto': s, 'pos': (0, 0, .10)}
    return cena((0, Z), (.20, {'cabeca': (-20, -30, 0), 'crina1': (-10, 0, 0), 'crina2': (-8, 0, 0), 'salto': .20, 'pos': (0, 0, -.05)}), (.32, g(0, 16), 'cai'), (.44, g(120), 'reto'), (.55, g(240), 'reto'), (.66, g(360), 'reto'), (.76, {'cabeca': (-8, 360, 0), 'salto': .10, 'pos': (0, 0, .06)}, 'bate'), (1, {**Z, 'cabeca': (Z['cabeca'][0], 360 + Z['cabeca'][1], Z['cabeca'][2])}))
anima_voa(m, .05, queda='costas', deita={'cabeca': (12, 14, 58), 'crina1': (0, 0, 12), 'crina2': (0, 0, 14)}, mexe={'crina1': (3, 0, 3), 'crina2': (4, 0, 5), 'fita1': (6, 0, 7)}, cenas=dict(ataque=risca), tempos=dict(ataque=1.5))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 42 * K, float(R.p(0, 0, 418)[1]), 10 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.85, .4, 1))
yb = float(R.p(0, 0, 446)[1]); MED = rv.medidas('brasca', OV[0], OV[1], KO, dict(y=round(yb, 4), z=round(float(p(0, 830, 446)[2]), 4), l=.004, fim=round(float(p(0, 822, 446)[2]), 4), k=.08, teto=round(yb, 4), pintada=0), iris=[[206, 232, 120], [134, 184, 60], [74, 122, 32]], longe=4.2); MED['olho'] = plano(OV, 13)
CARAS = rv.caras(dict(abre=2., bravo=.85, pupila=.55, boca=1., sorriso=0), feliz=dict(boca=1., sorriso=0), animado=dict(boca=1., sorriso=0), bravo=dict(boca=.7, sorriso=0), assustado=dict(boca=.9, pupila=.35), piscadinha=dict(boca=1., sorriso=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0), ferido=dict(boca=.6))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
