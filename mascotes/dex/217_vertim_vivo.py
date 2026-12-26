"""217 Vertim, crianca Terra: filhote de brontossauro lilas de pescoco comprido, mascara clara de olho verde grande, barriga verde entre duas cintas de marfim, fita verde do queixo ao ventre, cordas azul-noite com contas salmao, nos laranja e rabiola com dois losangos. A ficha mostra a boca aberta na cara alegre, por isso tem mandibula; em repouso e so um sorriso.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=735)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cerbero import *
from corpos import *
from cenas import *
from vivo import elip
from voo import molde, poli
from potro import corpo, fatia
_LI, _MF, _VD, _NT, _SA, _LJ = ('b4a8d2', '8478aa'), ('fdf0e2', 'd6bcb6'), ('96ecba', '4eb086'), ('2c2466', '1c1644'), ('f08c7c', 'bc5c58'), ('ea8420', 'a4500e')
lilas, marfim, verde, noite, salmao, laranj = (dupla(*c) for c in (_LI, _MF, _VD, _NT, _SA, _LJ)); LI, LIE, MF, MFE, VD, VDE, NT, NTE, SA, SAE, RO, BOCA, GOELA, LING = map(c1, (*_LI, *_MF, *_VD, *_NT, *_SA, 'fbe4e2', 'a83c54', '5c1a34', 'f08a98'))
R = Regua(.0021, 1060, 496); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Vertim', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1120, 335), p(0, 1040, 335), p(0, 956, 262), p(44, 982, 325), p(46, 976, 405), p(48, 962, 470), p(44, 1132, 330), p(46, 1134, 405), p(48, 1144, 470))
m.osso('queixo', 'cabeca', p(0, 900, 160)); m.osso('cauda1', 'quadril', p(0, 1152, 334)); m.osso('cauda2', 'cauda1', p(0, 1220, 314)); m.osso('fita1', 'cauda2', p(0, 1263, 286))
# ---- corpo e pescoco numa pele so
C_ = [(1174, 335, 1174, 335, 0), (1168, 312, 1164, 360, 30), (1146, 296, 1140, 392, 56), (1108, 276, 1102, 415, 72), (1064, 265, 1062, 422, 78), (1016, 262, 1016, 420, 77), (990, 262, 968, 402, 68), (994, 258, 940, 362, 57), (997, 252, 929, 316, 46), (990, 238, 921, 280, 39), (979, 228, 918, 248, 35), (987, 211, 917, 216, 35), (976, 190, 918, 192, 30), (968, 168, 922, 168, 27)]
CORD = ((197, .16), (252, .34), (308, .50))
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(LI); t.cor(LIE, (t.n[..., 1] < -.6)); pc = (Y < 300) & (X < 1000); n = pc & (X > np.interp(Y, [170, 188, 211, 229, 253, 275, 292], [956, 962, 964, 962, 972, 980, 992])); t.cor(MF, n); t.cor(MFE, n & (X < np.interp(Y, [170, 188, 211, 229, 253, 275, 292], [959, 965, 967, 965, 975, 983, 995])))
    cb = 6 * ((Y - 340) / 80) ** 2; g = (X > 1012 - cb) & (X < 1098 - cb); t.cor(VD, g); t.cor(VDE, g & (Y > 390 - .10 * (X - 1050)))
    f = (a < 11.5) & (X < np.interp(Y, [185, 300, 360, 400, 430], [935, 945, 965, 1000, 1010])); t.cor(VD, f); t.cor(VDE, f & (Y > 335))
    pb = ~f & (Y > 306) & (X < 985) & (a < 46 - .22 * (Y - 306)); t.cor(RO, pb); t.cor(MFE, pb & (Y > 366))
    for y0, s in CORD: t.cor(NT, ~f & (X < 995) & (abs(Y - y0 + s * (X - 918)) < 3.4))
    return t.img
corpo(m, R, [(*q[:4], q[4] * K) for q in C_], (2, 3.6), (8.2, 10.2), pele, 1.6)
def cinta(o, xs, dy=1.045):
    G = []
    for X in xs:
        i = np.interp(X, [1016, 1064, 1108], [5, 4, 3]) if X > 1016 else 5 + (1016 - X) / 26; a, b = C_[int(i)], C_[min(int(i) + 1, 13)]; f = i - int(i); q = [(1 - f) * u + f * v for u, v in zip(a, b)]; F = np.array(fatia(R, (*q[:4], q[4] * K), 15)); c = V(0, (F[:, 1].max() + F[:, 1].min()) / 2, 0); G.append([tuple((v - c) * V(dy, dy, 1) + c) for v in F])
    chapa(m, o, G, 4 * K, lambda t: (t.cor(MF), t.cor(MFE, (t.n[..., 1] < -.35)), t.img)[-1], (1, 0, 0), True, 1.3)
cinta('tronco', (1024, 1014, 1002)); cinta('quadril', (1108, 1097, 1086))
def no_l(o, c, r, olha, dupl=True):      # laco de corda: duas voltas deitadas e o aperto no meio
    c, w = V(*c), uni(V(*olha)); l = uni(np.cross(V(0, 1, 0), w)); c = c + w * r * .15
    def f(t): t.cor(c1(_LJ[0])); q = (np.stack([abs(t.x) if dupl else t.x, t.y, t.z], -1) - c); t.cor(c1(_LJ[1]), (abs(q[..., 1]) < .10 * r) | (q[..., 1] < -.52 * r)); return t.img
    m.tubo(o, [(*(c + l * r * u), r * h, r * .42) for u, h in ((-1.3, .30), (-1.05, .66), (-.7, .66), (-.2, .34), (.2, .34), (.7, .66), (1.05, .66), (1.3, .30))], f, 6, (0, 1, 0), dupl, 1.6, livre=not dupl)
    m.tubo(o, [(*(c + w * r * .12 + V(0, u * r, 0)), r * .34, r * .46) for u in (-.72, .72)], laranj, 6, tuple(w), dupl, livre=not dupl)
no_l('tronco', p(82, 1014, 349), 11 * K, (1, 0, 0)); no_l('quadril', p(78, 1097, 349), 11 * K, (1, 0, 0)); no_l('cabeca', p(0, 914, 191), 11 * K, (0, 0, 1), False); no_l('tronco', p(0, 924, 303), 11 * K, (0, .2, 1), False); petala(m, p, K, 'tronco', [(0, 925, 304, 9), (0, 926, 314, 9), (0, 930, 326, 0)], verde, (0, .1, 1), False, 2, 2)
for o, c, r in (('cabeca', p(29, 958, 189), 9.5), ('cabeca', p(33, 962, 236), 10.5), ('tronco', p(41, 976, 280), 11)): elip(m, o, c, (r * K,) * 3, salmao, True, 9)
for o, P, g in (('tronco', ((54, 984, 275), (50, 956, 303), (80, 1004, 309)), (.6, .5, .6)), ('quadril', ((52, 1118, 274), (80, 1110, 307), (58, 1148, 303)), (.6, .5, -.6))):      # placas em triangulo, com quina
    T = [V(*p(*q)) for q in P]; ap = sum(T) / 3 + uni(V(*g)) * 7 * K
    for i in range(3): m.placa(o, [tuple(T[i]), tuple(T[(i + 1) % 3]), tuple(ap)], (verde, verde, (lambda t: t.cor(VDE).img))[i], None, g, True, 1.4)
# ---- cabeca com mandibula
LB = y_(156); Kr = rv.Cranio([rv.massa((0, y_(118), z_(940)), (57 * K, 45 * K, 44 * K, 53 * K, 58 * K)), rv.massa((0, y_(146), z_(908)), (45 * K, 27 * K, 30 * K, 46 * K, 52 * K), 2.3), rv.massa((36 * K, y_(139), z_(972)), (30 * K, 17 * K, 15 * K, 34 * K, 28 * K))], y_(146), LB, z_(897), ceu=9 * K, solda=7)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(MF); t.cor(RO, X < 905); t.cor(MFE, (t.n[..., 1] < -.55) | (Y > 153) & (X > 940))
    cab = (Y < np.interp(X, [870, 886, 896, 912, 930, 950, 968, 985, 1000], [128, 128, 108, 92, 84, 88, 102, 122, 138])) | ((a < 21 + .12 * (X - 890)) & (X > 880) & (X < 960) & (Y < 128)); t.cor(LI, cab); t.cor(MF, (X < 930) & (Y < 92) & (abs(a - 17 - .3 * (92 - Y)) < 5 - .2 * (92 - Y)))
    t.cor(NT, (a > 22) & (((X - 923) / 23) ** 2 + ((Y - 118) / 23) ** 2 < 1)); t.cor(NT, (a > 20) & poli(X, Y, [(959, 118), (951, 139), (976, 138)]))
    t.cor(NT, (a > 25) & (abs(Y - np.interp(X, [886, 893, 897], [156, 153, 148])) < 1.5) & (X > 886) & (X < 898)); t.cor(NT, (X < 890) & ((a - 12 - .4 * (Y - 140)) ** 2 / 9 + (Y - 140) ** 2 / 14 < 1)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 885)); return t.img
i0 = len(m.pecas); Kr.molda(m, molde, cara, [z_(X) for X in (994, 990, 980, 966, 950, 934, 918, 904, 893, 884, 877, 871, 867)], 2.8); m.pecas[-1]['P'][0] = p(0, 999, 128); m.pecas[-1]['espelho'] = True
def queixo(t): t.cor(RO); t.cor(MFE, t.n[..., 1] < -.6); d = (t.u < .297) & (t.z < Kr.zl - 2 * K); t.cor(BOCA, d); t.cor(GOELA, d & (R.X(t.z) > 886)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (900, 893, 886, 879, 873, 868)], 1.7, fundo=8 * K)
m.tubo('queixo', [(*p(0, 896, 163), 18 * K, 2 * K), (*p(0, 886, 162), 20 * K, 2.6 * K), (*p(0, 878, 162), 13 * K, 2.4 * K), (*p(0, 874, 163), 0, 0)], lambda t: t.cor(LING).img, 9, (0, 1, 0), livre=True, tampa=False)
# ---- pernas em coluna e unhas
def per(t):
    Y = R.Y(t.y); t.cor(LI); t.cor(LIE, volta(t, 200) > .45); b = (Y > 411) & (Y < 431); t.cor(MF, b); t.cor(MFE, b & (volta(t, 200) > .5)); g = volta(t, 50); t.cor(NT, abs(Y - 356 + 13 * np.clip(g, 0, 1)) < np.where(g > -.2, 2.6, 0)); return t.img
for o, dx, xs in ((('braco', 'antebraco', 'mao'), 0, (984, 981, 977, 975, 973, 972, 967, 963, 961)), (('coxa', 'canela', 'pe'), 1, (1128, 1131, 1133, 1134, 1136, 1137, 1138, 1140, 1141))):
    perna(m, R, o, [(a * K, X, Y, u * K, v * K) for X, (a, Y, u, v) in zip(xs, ((36, 296, 24, 24), (44, 328, 30, 31), (46, 366, 27, 28), (46, 402, 26, 26.5), (46, 414, 29.5, 30), (46, 430, 29, 30), (47, 452, 29.5, 31), (48, 476, 33, 35), (49, 493, 34, 36)))] + [(49 * K, xs[-1], 496, 0, 0)], (404, 462), per, 1.5, 13)
    for g, r in ((-46, 12.5), (0, 14.5), (46, 12.5)): s, c = np.sin(np.radians(g + 6)), np.cos(np.radians(g + 6)); elip(m, o[2], p(49 + 27 * s, xs[-1] - 28 * c, 495 - r * .82), (r * .98 * K, r * .82 * K, r * .95 * K), marfim, True, 9)
# ---- cauda de aneis e rabiola
Q = suave(np.array([(0, 1146, 335, 37), (0, 1172, 337, 26), (0, 1200, 329, 21.5), (0, 1228, 306, 17), (0, 1258, 285, 12.5), (0, 1286, 273, 8), (0, 1308, 268, 0)], float), 2)
def cau(t):
    X = R.X(t.z); t.cor(LI); t.cor(LIE, t.n[..., 1] < -.4)
    for x0, w in ((1168, 7), (1200, 6), (1229, 5.5)): u = X - .35 * (R.Y(t.y) - 325); t.cor(MF, abs(u - x0) < w); t.cor(SA, abs(u - x0 - w - 1.6) < 1.8)
    return t.img
for o, a, b in (('cauda1', 0, 6), ('cauda2', 6, 12)): m.tubo(o, [(*p(*q[:3]), max(q[3], 0) * K, max(q[3], 0) * K) for q in Q[a:b + 1]], cau, 11, (1, 0, 0), livre=True, dens=1.5, tampa=False)
m.tubo('cauda2', [(*p(0, 1256, 286.5), 13 * K, 13 * K), (*p(0, 1258, 285), 15.5 * K, 15.5 * K), (*p(0, 1266, 281), 14.5 * K, 14.5 * K), (*p(0, 1268, 280), 11 * K, 11 * K)], laranj, 9, (1, 0, 0), livre=True, tampa=False)
for s, A, E_, B, D_ in ((1, (1258, 317), (1239, 341), (1254, 367), (1271, 342)), (-1, (1282, 315), (1270, 341), (1289, 364), (1302, 336))):
    q = lambda P, e=0: p(5 * s + e + 9 * s * (P[1] - 316) / 50, *P); fio(m, 'fita1', [p(6 * s, 1263, 294), q(A)], 2.4 * K, laranj, False); md = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    for lado in (1, -1):
        for u, v, c in ((A, E_, verde), (E_, B, verde), (B, D_, marfim), (D_, A, marfim)): m.placa('fita1', [q(u), q(v), q(md, 4.5 * lado)], c, None, (lado, 0, 0), False, 1.4, livre=True)
# ---- movimento: estica o pescoco para o alto e desce de cabeca
def cabecada(Z, pn, P):
    arma = {**P((.02, 0, .04, 0), None, (.04, 0, .06, 0)), 'pos': (0, 0, -.10 * pn.L), 'baixa': .10, 'quadril': (-8, 0, 0), 'tronco': (-5, 0, 0), 'cabeca': (-24, 0, 0), 'cauda1': (-8, 0, 0)}; alto = {**P((.03, .30, .16, 6), (.03, .30, .16, 6), (.05, 0, .10, 0)), 'baixa': .04, 'quadril': (-17, 0, 0), 'tronco': (-5, 0, 0), 'cabeca': (-26, 0, 0), 'cauda1': (6, 0, 0)}
    bate = {**P((.06, 0, .30, 0), (.06, 0, .30, 0), (0, 0, -.08, 0)), 'leva': .08, 'baixa': .20, 'quadril': (6, 0, 0), 'tronco': (6, 0, 0), 'cabeca': (30, 0, 0), 'cauda1': (-10, 0, 0)}
    return cena((0, Z), (.20, arma), (.36, alto), (.42, {**alto, 'cabeca': (-30, 0, 0)}), (.52, bate, 'bate'), (.68, {**bate, 'baixa': .15, 'cabeca': (22, 0, 0)}), (1, Z))
anima_quadrupede(m, 17, nuca=.7, rabo=6, queda='barriga', marcha='passo', mexe={'fita1': (8, 0, 5), 'cauda1': (2, 6, 0), 'cauda2': (3, 8, 0)}, cenas=dict(ataque=cabecada), tempos=dict(ataque=1.5))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OC, NO = rv.pousa(m, cara, 37 * K, y_(118), 9 * K); print('olho', OC, NO); NO = uni(NO * V(1, .5, 1))
MED = rv.medidas('vertim', OC, NO, .29, dict(y=round(LB - .004, 4), z=round(float(Kr.ponta()), 4), l=round(26 * K, 4), fim=round(z_(897), 4), k=.16, teto=round(LB + 12 * K, 4), pintada=0), iris=[[176, 246, 190], [92, 208, 140], [30, 120, 92]], longe=4.4)
CARAS = rv.caras(dict(abre=1.95, bravo=.25, pupila=1., sorriso=0), assustado=dict(boca=.4, sorriso=0), feliz=dict(sorriso=0, boca=.6), animado=dict(sorriso=0), bravo=dict(sorriso=0), triste=dict(sorriso=0), desconfiado=dict(sorriso=0), piscadinha=dict(sorriso=0, boca=.4), dormindo=dict(sorriso=0), ferido=dict(sorriso=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
