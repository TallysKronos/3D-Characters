"""193 Singravel, Cavaleiro da Alvorada Austral, adulto: ave marinha de armadura pesada, crista de penas, bico fino, peitoral de sol nascente, asas de pipa, lanca de prisma e escudo-pipa do amanhecer; bico fechado em traco, sem cavidade.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=335)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from alado_vivo import *
from chas_vivo import tronco_, cranio
from dragao_pipa import rente_
from corpos import *
from lynx import saia_segue
_NV, _CR, _OU = ('403a6c', '28234a'), ('fdf0de', 'd6c4b4'), ('fcaa1c', 'c47a10')
navy, creme, ouro = (dupla(*c) for c in (_NV, _CR, _OU)); NV, NVE, CR, CRE, OU, OUE, TINTA = map(c1, (*_NV, *_CR, *_OU, '140f22'))
R = Regua(.0022, 845, 618); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Singravel', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 848, 470), p(0, 850, 400), p(0, 830, 268), p(100, 850, 290), p(185, 858, 364), p(248, 825, 345), p(85, 848, 465), p(116, 846, 522), p(125, 846, 566))
m.osso('asa', 'tronco', p(70, 915, 280), True); m.osso('saia', 'quadril', p(84, 850, 430), True); m.osso('crista', 'cabeca', p(0, 822, 190)); m.osso('lanca', 'mao_D', p(-250, 822, 345)); m.osso('escudo', 'mao_E', p(248, 822, 345)); m.osso('fita1', 'quadril', p(40, 915, 470)); m.osso('fita2', 'quadril', p(-40, 915, 470))
# ---- corpo de barril
TR = [(556, 848, 848, 0), (540, 885, 815, 40), (505, 905, 786, 72), (460, 915, 766, 88), (410, 920, 753, 97), (360, 925, 749, 100), (315, 925, 756, 98), (285, 912, 768, 88), (262, 895, 780, 70), (245, 880, 790, 48), (232, 868, 790, 36)]; fr = rente_(TR, -1); tr_ = rente_([(y, f, b, l) for y, b, f, l in TR], 1)
tronco_(m, R, TR, (470, 400), lambda t: (t.cor(NV), t.cor(NVE, t.n[..., 1] < -.25), t.img)[-1], 1.4)
def barriga(t): t.cor(CR); t.cor(CRE, (t.c > .52) | (t.r < .16)); t.cor(NVE, t.c > .995); return t.img
WB = lambda Y: np.interp(Y, [365, 410, 460, 510, 556], [96, 92, 72, 37, 1]); chapa(m, 'tronco', [[p(c * WB(Y), fr(c * WB(Y) * .93, Y, 7 + 8 * (1 - c)), Y) for c in np.linspace(0, 1, 6)] for Y in np.linspace(366, 555, 8)], 6 * K, barriga, (0, 0, 1), True, 1.6)
def peitoral(t):
    a, Y = abs(t.x) / K, R.Y(t.y); t.cor(CR); t.cor(CRE, t.r > .84 - .1 * t.c); q = np.hypot(a / 1.15, Y - 352); t.cor(OU, (q < 29) & (Y < 346 + .32 * a))
    for g in (0, 38, 76): s, c = np.sin(np.radians(g)), np.cos(np.radians(g)); u, v = a * s - (Y - 352) * c, abs(a * c + (Y - 352) * s); t.cor(OU, (u > 36) & (u < 74 - .12 * g) & (v < 8 * (74 - .12 * g - u) / 38))
    t.cor(NVE, t.c > .995); return t.img
def linha_(c, r): a = 106 * c; Y = (270 + 74 * c ** 2.2) * (1 - r) + (430 - 72 * c) * r; return p(a, fr(a * .90, Y, 13 + 10 * r * (1 - c)), Y)
chapa(m, 'tronco', [[linha_(c, r) for c in np.linspace(0, 1, 7)] for r in np.linspace(0, 1, 7)], 7 * K, peitoral, (0, 0, 1), True, 2.4)
co = lambda t: (t.cor(NV), t.cor(NVE, t.c > .55), t.cor(CR, t.r > .80), t.cor(CRE, (t.r > .80) & (t.c > .55)), t.cor(NVE, t.c > .995), t.img)[-1]
for Y0, Y1, w, d in ((352, 498, 88, 6), (268, 396, 104, 14)): chapa(m, 'tronco', [[(lambda a, Y: p(a, tr_(a * .90, Y, d + 8 * r), Y))(w * c * (1 - .28 * r), (Y0 + 40 * c * c) * (1 - r) + (Y1 - (Y1 - Y0) * .42 * c) * r) for c in np.linspace(0, 1, 6)] for r in np.linspace(0, 1, 6)], 6 * K, co, (0, 0, -1), True, 1.4)
# ---- cabeca de ave marinha
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(NV); t.cor(NVE, (t.n[..., 1] < -.35) | (X > 850) & (Y > 214)); c = (X < np.interp(Y, [218, 228, 245, 264, 292], [842, 838, 824, 808, 786])) & (Y > 219); t.cor(CR, c); t.cor(CRE, c & (Y > 262)); t.cor(OU, poli(X, Y, [(778, 212), (806, 213), (828, 216), (846, 228), (853, 262), (836, 246), (820, 229), (800, 221), (778, 220)])); return t.img
cranio(m, R, [(296, 884, 786, 42), (270, 876, 783, 38), (246, 871, 784, 35), (226, 870, 782, 33), (212, 869, 782, 32), (199, 865, 788, 29), (189, 854, 800, 21), (183, 830, 828, 0)][::-1], cara, 3.2)
def bic(t): Y = R.Y(t.y); t.cor(NV); t.cor(OU, t.n[..., 1] < .12); t.cor(OUE, t.n[..., 1] < -.55); t.cor(TINTA, abs(t.n[..., 1] - .12) < .05); return t.img
m.tubo('cabeca', [(*p(0, 794, 209), 19 * K, 13 * K), (*p(0, 779, 208), 13 * K, 9.5 * K), (*p(0, 760, 207), 6 * K, 5 * K), (*p(0, 736, 206), 0, 0)], bic, 10, (0, 1, 0), livre=True, dens=3.)
for q, c in (([(0, 806, 192, 9), (0, 846, 164, 15), (0, 884, 146, 10), (0, 922, 140, 0)], ouro), ([(9, 806, 193, 8), (15, 850, 172, 14), (19, 900, 162, 9), (21, 944, 164, 0)], creme), ([(17, 814, 196, 8), (25, 856, 184, 13), (31, 906, 180, 9), (34, 954, 190, 0)], ouro), ([(24, 822, 202, 7), (32, 862, 200, 11), (38, 900, 204, 8), (40, 938, 220, 0)], creme)): Q = suave(np.array([(*p(a, X, Y), r * K) for a, X, Y, r in q]), 3); Q[:, 3] = np.maximum(Q[:, 3], 0); Q[-1, 3] = 0; m.tubo('crista', [(*x[:3], x[3] * .42, x[3]) for x in Q], c, 8, (0, 1, .2), q[1][0] > 0, 1.6, tampa=False, livre=q[1][0] == 0)
# ---- ombreiras, bracos e penas do antebraco
def omb(t): t.cor(NV); t.cor(NVE, t.c > .60); b = t.r > .74; t.cor(CR, b); t.cor(CRE, b & (t.c > .60)); t.cor(OU, t.r < .16); t.cor(NVE, t.c > .995); return t.img
chapa(m, 'braco', [[p(*q) for q in l] for l in ([(64, 796, 292), (72, 810, 264), (78, 850, 252), (72, 890, 264), (64, 904, 292)], [(108, 780, 300), (126, 798, 262), (134, 850, 247), (126, 902, 262), (108, 920, 300)], [(146, 776, 326), (170, 798, 288), (180, 850, 274), (170, 902, 288), (146, 924, 326)], [(158, 780, 356), (190, 802, 322), (212, 850, 326), (190, 898, 322), (158, 920, 356)])], 7 * K, omb, (.6, 1, 0), True, 1.6)
seg = lambda o, L, c, n=12: m.tubo(o, [(*p(a, X, Y), u * K, v * K) for a, X, Y, u, v in L], c, n, (.13, .1, .95), True, 1.5)
seg('braco', [(92, 850, 284, 32, 34), (128, 853, 316, 36, 38), (160, 856, 344, 32, 34), (184, 858, 364, 29, 30)], navy); elip(m, 'antebraco', p(185, 858, 364), (31 * K,) * 3, navy, True, 11); seg('antebraco', [(184, 858, 364, 29, 30), (208, 847, 358, 31, 32), (232, 834, 350, 24, 25), (246, 826, 345, 19, 20)], navy)
def pen(t): t.cor(CR); t.cor(CRE, t.c > .5); return t.img
for L, c in (([(186, 846, 340, 15), (240, 862, 372, 26), (292, 872, 452, 0)], folha_(*_CR)), ([(182, 862, 360, 15), (226, 880, 400, 26), (264, 890, 474, 0)], folha_(*_NV, *_CR, .2)), ([(172, 870, 372, 14), (198, 890, 414, 24), (218, 902, 482, 0)], folha_(*_CR))): petala(m, p, K, 'antebraco', L, c, (.8, .3, .3), True, 5, 9, 1.3)
for s in (1, -1): punho_v(m, p(250 * s, 822, 345), K, 1.55, s, navy, navy)
# ---- lanca de prisma (em pe)
LX = -250; q_ = lambda Y, r, r2=None: (*p(LX, 822, Y), r * K, (r if r2 is None else r2) * K)
m.tubo('lanca', [q_(588, 10), q_(232, 10)], creme, 9, (0, 0, 1), livre=True)
def pon(t): a, Y = abs(t.x / K - LX), R.Y(t.y); t.cor(CR); t.cor(CRE, t.n[..., 2] < -.1); k = np.clip((205 - Y) / 160, 0, 1); e = (a / 56 < (1 - k) * .16) | (abs(a / 56 - .40 * (1 - k) - .02) < .10 * (1 - k)) & (k < .62) | (abs(a / 56 - .76 * (1 - k)) < .07 * (1 - k)) & (k < .30); t.cor(OU, e & (k > .10)); return t.img
m.tubo('lanca', [q_(218, 12, 10), q_(204, 56, 24), q_(196, 55, 24), q_(120, 27, 13), q_(42, 0)], pon, 4, (0, 0, 1), livre=True, dens=2.4, tampa=False)
m.tubo('lanca', [q_(252, 14), q_(240, 24), q_(222, 15), q_(206, 30, 18)], lambda t: (t.cor(NV), t.cor(OU, (R.Y(t.y) > 234)), t.img)[-1], 9, (0, 0, 1), livre=True); m.tubo('lanca', [q_(552, 11), q_(562, 17), q_(578, 21), q_(594, 24)], lambda t: (t.cor(OU), t.cor(CR, R.Y(t.y) < 577), t.img)[-1], 9, (0, 0, 1), livre=True)
# ---- escudo-pipa do amanhecer
EC = 205; w_ = lambda Y: np.interp(Y, [240, 300, 330, 400, 470, 540, 590], [58, 93, 92, 82, 62, 32, 1]); xe = lambda a, Y: 786 + 16 * (a / 93) ** 2 + 10 * abs(Y - 330) / 260
def esc(t):
    a, Y = abs(t.x / K - EC), R.Y(t.y); t.cor(OU); g = np.degrees(np.arctan2(a, 474 - Y)); q = np.hypot(a, Y - 474); alto = Y < 474; t.cor(CR, alto & (abs((g - 9) % 25 - 6) < 4.2) & (q > 50) & (Y > 330)); t.cor(CR, alto & (q < 42)); t.cor(OUE, (Y >= 474) & (t.x / K > EC)); return t.img
def linha_e(c, r): t0 = 292 - 44 * (1 - abs(abs(c) * 2 - 1)) * (abs(c) > .18) + 20 * (abs(c) < .2); Y = t0 * (1 - r) + 590 * r if abs(c) < .01 else t0 * (1 - r) + np.interp(abs(c), [0, 1], [590, 470]) * r; Y = t0 + (588 - t0) * r; a = c * w_(Y); return p(EC + a, xe(a, Y), Y)
chapa(m, 'escudo', [[linha_e(c, r) for c in np.linspace(-1, 1, 11)] for r in np.linspace(0, 1, 9)], 5 * K, esc, (0, 0, 1), False, 2.2)
TP, LE, LD, CZ, BT = (EC, 790, 226), (EC - 93, 800, 292), (EC + 93, 800, 292), (EC, 778, 332), (EC, 790, 590)
for A_, B_ in ((TP, LE), (TP, LD), (LE, CZ), (LD, CZ), (CZ, BT), (TP, CZ)): friso(m, 'escudo', [p(*A_), p(*misto(A_, B_, .5)), p(*B_)], 4.2 * K, navy, False, 6)
for q in (TP, LE, LD, CZ): aro(m, 'escudo', p(q[0], q[1] - 5, q[2]), 9 * K, 9 * K, 4.2 * K, creme, 10, (0, 0, 1))
friso(m, 'escudo', [p(EC + 40, 800, 345), p(248, 822, 345), p(EC + 60, 800, 375)], 6 * K, navy, False, 6)
# ---- saiote de penas
fo, fn = folha_(*_CR), folha_(*_NV, *_OU, .20)
for L, c, o in (([(74, 800, 408, 24), (112, 782, 436, 34), (150, 776, 484, 0)], fn, (.5, .2, 1)), ([(84, 838, 396, 26), (142, 834, 420, 36), (204, 838, 464, 0)], fo, (.7, .7, .3)), ([(84, 850, 430, 28), (138, 852, 470, 38), (194, 858, 530, 0)], fn, (1, .3, 0)), ([(80, 884, 420, 26), (124, 904, 460, 36), (164, 922, 530, 0)], fo, (.8, .3, -.6))): petala(m, p, K, 'saia', L, c, o, True, 5, 10, 1.5)
for L, c, par_ in (([(44, 912, 440, 26), (66, 936, 500, 34), (78, 948, 562, 0)], fn, True), ([(0, 916, 450, 28), (0, 944, 520, 36), (0, 948, 590, 0)], fn, False)): petala(m, p, K, 'quadril', L, c, (.2 * par_, .1, -1), par_, 5, 10, 1.4)
for i, L in ((1, [(40, 915, 470, 9), (58, 985, 500, 15), (70, 1045, 530, 16), (78, 1092, 566, 0)]), (2, [(-40, 915, 470, 9), (-54, 975, 510, 15), (-70, 1030, 548, 16), (-82, 1066, 592, 0)])): petala(m, p, K, f'fita{i}', L, ouro, (.35 if i == 1 else -.35, 1, 0), False, 3, 2, 1.4)
# ---- pernas curtas e pes de membrana
def per(t): Y = R.Y(t.y); t.cor(NV); t.cor(NVE, volta(t, 235) > .5); w = volta(t, 40 - .9 * (Y - 480)); t.cor(CR, (Y < 542) & (Y > 455) & (w > .80)); t.cor(CRE, (Y < 542) & (Y > 455) & (w > .80) & (w < .86)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((84, 848, 440, 46, 58), (100, 846, 478, 53, 63), (114, 846, 512, 47, 54), (122, 846, 540, 34, 39), (125, 846, 562, 27, 31), (127, 846, 580, 30, 37))], (522, 566), per, 1.5, 14)
def pe_(t): t.cor(NV); u = t.x / K - 130; t.cor(NVE, (t.n[..., 1] < .1) | (abs(abs(u) - 34) < 3) & (R.X(t.z) < 815)); return t.img
m.tubo('pe', [(*p(a, X, Y), u * K, v * K) for a, X, Y, u, v in ((128, 908, 602, 14, 12), (128, 885, 592, 32, 24), (128, 848, 583, 40, 33), (129, 806, 588, 56, 27), (130, 768, 598, 74, 17), (130, 742, 605, 74, 10), (130, 736, 608, 60, 6))], pe_, 14, (0, 1, 0), True, 1.6)
for d, X in ((-62, 742), (0, 730), (62, 742)): m.tubo('pe', [(*p(130 + d * .94, X + 34, 597), 13 * K, 12 * K), (*p(130 + d, X + 8, 602), 13 * K, 12 * K), (*p(130 + d * 1.10, X - 14, 613), 2 * K, 2 * K)], creme, 8, (0, 1, 0), True, tampa=True)
# ---- asas de pipa
AP = (113, 928, 60); TO = [AP, (148, 962, 84), (180, 998, 114), (212, 1034, 154), (241, 1068, 208)]; BA = [(72, 916, 276), (118, 950, 300), (192, 1058, 432), (212, 1034, 240), (243, 1072, 222)]
def asa_(t): t.cor(CR); t.cor(CRE, (t.c * 4) % 1 > .78); n_ = t.r < .46 - .10 * t.c; t.cor(NV, n_); t.cor(OU, t.r < .20 + .04 * t.c); return t.img
chapa(m, 'asa', [[p(*(misto(a, b, r) + np.array((8, 0, -10)) * np.sin(np.pi * r) * (i in (0, 1)))) for i, (a, b) in enumerate(zip(TO, BA))] for r in np.linspace(0, 1, 7)], 4 * K, asa_, (.8, 0, .6), True, 1.5)
haste(m, p, K, 'asa', [(72, 916, 280), (92, 934, 225), (106, 938, 165), (112, 934, 108), AP], (9, 6), navy); haste(m, p, K, 'asa', [AP, *TO[1:]], (6, 2), navy); petala(m, p, K, 'asa', [(120, 936, 64, 9), (92, 906, 42, 9), (50, 868, 26, 0)], ouro, (.5, .3, 1), True, 5, 3)
aro(m, 'asa', p(113, 924, 60), 12 * K, 12 * K, 5 * K, creme, 10, (.2, 0, 1), True); elip(m, 'asa', p(113, 926, 60), (8 * K,) * 3, navy, True, 8); elip(m, 'asa', p(70, 914, 282), (14 * K,) * 3, creme, True, 9)
# ---- movimento: lanca e escudo ficam em pe; estocada com o escudo a frente
cs, fs = (.74, -.67, -.07), (.85, .27, .45); firme = lambda f=0, k=0.: {**aponta(m, 'E', (cs[0], cs[1] + .03 * k, cs[2]), fs), **aponta(m, 'D', (cs[0], cs[1] + .03 * k, cs[2]), fs)}
def estocada(Z, pn):
    Z = {**Z, **firme()}; L = lambda c, f, pose: mira(m, pose, 'D', c, f)
    guarda = {**mira(m, L((.70, -.35, -.62), (.45, .10, .88), {**pes((.06, 0, .22, 0), (.10, 0, -.26, 8)), 'baixa': .22, 'leva': -.04, 'quadril': (2, -16, 0), 'tronco': (4, -16, 0), 'cabeca': (-4, 30, 0)}), 'E', (.45, -.55, .70), (-.35, .15, .92)), 'lanca': (84, 0, 0), 'escudo': (0, 0, 0)}
    bate = {**mira(m, L((.30, -.20, .93), (.05, .05, 1), {**pes((.06, 0, .52, 0), (.10, 0, -.44, 28)), 'baixa': .34, 'leva': .10, 'quadril': (4, 18, 0), 'tronco': (14, 26, 0), 'cabeca': (-14, -42, 0)}), 'E', (.70, -.60, .30), (.50, .10, .86)), 'lanca': (88, 0, 0), 'escudo': (-34, 0, 0)}
    return cena((0, Z), (.24, guarda), (.38, {**guarda, 'baixa': .28}), (.48, bate, 'bate'), (.66, {**bate, 'leva': .11}), (.86, {**guarda, 'lanca': (30, 0, 0), 'baixa': .14}), (1, Z))
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=17, pesado=.6, cenas=dict(ataque=estocada), troca=dict(espera=lambda f: firme(f, S(f)), andar=lambda f: firme(f, S(f, 2)), dano=lambda f: firme(), queda=lambda f: (lambda k: {'lanca': (60 * k, 0, 0), 'escudo': (-52 * k, 0, 0)})(min(1, max(0, (f - .12) / .22)))), tempos=dict(ataque=1.5), mexe={'asa': (3, 5, 3), 'crista': (3, 0, 0), 'fita1': (6, 0, 5), 'fita2': (6, 0, -5)})
nivela(m, 'lanca'); nivela(m, 'escudo'); saia_segue(m, [], ['saia'], teto=30)
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 16, 11 * K, 5.2 * K; OC, NO = rv.pousa(m, cara, 27 * K, R.p(0, 0, 206)[1], .012); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'f8f0f4', '403a6c', '140f22', (-.022, .0018, .0032, .0046, .0056))
MED = rv.medidas('singravel', OC, NO, KO, iris=[[206, 132, 244], [150, 70, 208], [92, 34, 150]], longe=4.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 8, .0045)
CARAS = rv.caras(dict(abre=1.35, bravo=.75, pupila=.4, boca=0, sorriso=0), bravo=dict(bravo=1.4), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # bico so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
