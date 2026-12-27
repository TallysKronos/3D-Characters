"""328 Makarim, crianca (linha Makareu): filhote de monstro marinho verde e marinho, tromba enrolada para cima com focinho vermelho, crista de nadadeiras abertas em par, orelhas-nadadeira vermelhas, duas patas palmadas de punho dourado, vareta dourada pelas costas que vira corda trancada com losango e fita, e cauda em leque vermelho com luas. A arte mostra a boca aberta com lingua: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=857)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from corpos import *
from vivo import *
from voo import anima_voa, molde, poli
from lobo_vivo import volta
from maka import Molde, risco
import rosto_vivo as rv
SV = lambda L, n=2: suave(np.array(L, float), n)
_VD, _AZ, _VM, _OU, _CR = ('86d8b0', '4f9c84'), ('2f3370', '1c2248'), ('f0605f', 'b8424a'), ('f0c486', 'bd8d5c'), ('faf1d7', 'd6bd9c')
verd, azul, verm, ouro, creme = (dupla(*c) for c in (_VD, _AZ, _VM, _OU, _CR)); VD, VDE, AZ, AZE, VM, VME, OU, OUE, CR, CRE, VI, TINTA, BOCA, GOELA, LING = map(c1, (*_VD, *_AZ, *_VM, *_OU, *_CR, 'a873e0', '14162c', '7c2434', '3c1020', 'ee6e6a'))
R = Regua(.0034, 1100, 440); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Makarim', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
m.osso('corpo', None, p(0, 1105, 370)); m.osso('cabeca', 'corpo', p(0, 1072, 322)); m.osso('asa', 'corpo', p(28, 1074, 342), True); m.osso('mao', 'asa', p(48, 1076, 372), True); m.osso('cauda1', 'corpo', p(0, 1160, 366)); m.osso('cauda2', 'cauda1', p(0, 1184, 344)); m.osso('vara', 'cauda2', p(0, 1186, 236)); m.osso('fita1', 'vara', p(0, 1200, 166)); m.osso('tromba', 'cabeca', p(0, 1010, 278))
# ---- corpo: uma pele so, do pescoco a cauda
CO = SV([(1096, 312, 1046, 318, 24), (1094, 326, 1046, 338, 26), (1098, 341, 1046, 362, 31), (1110, 349, 1056, 386, 36), (1125, 352, 1088, 403, 39), (1140, 352, 1122, 411, 37), (1154, 350, 1150, 405, 31), (1166, 345, 1172, 388, 23), (1176, 340, 1187, 364, 16), (1182, 334, 1192, 350, 11)])
def anel(q, n=17): return [p(q[4] * np.sin(g) ** .94 if 0 < g < 3.14 else 0, (q[0] + q[2]) / 2 + (q[0] - q[2]) / 2 * np.cos(g), (q[1] + q[3]) / 2 + (q[1] - q[3]) / 2 * np.cos(g)) for g in np.linspace(0, np.pi, n)]
s = np.r_[0, np.cumsum(np.hypot(*np.diff((CO[:, :2] + CO[:, 2:4]) / 2, axis=0).T))]; a_, b_ = 1 - degrau(s, 8, 40), degrau(s, 88, 130); W = np.stack([a_, 1 - a_ - b_, b_], -1); LT = [(1058, 334), (1064, 356), (1078, 374), (1100, 380), (1126, 383), (1150, 377), (1172, 360), (1184, 350)]
def pele(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(VD); t.cor(VDE, (t.n[..., 1] < -.72) | (Y > 396) & (X > 1070)); b = np.interp(X, [q[0] for q in LT], [q[1] for q in LT]); q = (X > 1061) & (Y < b); t.cor(AZ, q); t.cor(AZE, q & (Y > b - 6)); t.cor(VI, q & risco(X, Y, [(1064, 356, .4), (1080, 350, 2.4), (1100, 358, 2.8), (1124, 370, 2.4), (1152, 366, .4)])); return t.img
couro(m, ('cabeca', 'corpo', 'cauda1'), [anel(q) for q in CO], np.repeat(W[:, None], 17, 1), pele, 1.9, p(0, 1105, 375))
# ---- cabeca com mandibula e tromba
LB = y_(295.5); Kr = rv.Cranio([rv.massa((0, y_(276), z_(1068)), (51 * K, 37 * K, 46 * K, 41 * K, 36 * K)), rv.massa((0, y_(287), z_(1024)), (27 * K, 15 * K, 24 * K, 25 * K, 44 * K), 2.2)], y_(287), LB, z_(1036), ceu=3.4 * K, solda=7)
VB = lambda a: 262 + .10 * (a - 30) - 6 * np.exp(-((a - 34) / 14) ** 2)      # beira da faixa dourada por cima do olho
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VD); t.cor(VDE, (t.n[..., 1] < -.75) & (Y > 300)); f = Y < 285
    b = np.interp(X, [1034, 1044, 1056, 1070, 1086, 1106], [260, 257, 259, 265, 271, 274]); g = 6 + np.clip(X - 1036, 0, 40) * .16; az = f & (Y < b - 3.6) & (a > g + 3); au = f & (Y < b) & (a > g) & ~az; t.cor(AZ, az); t.cor(OU, au); t.cor(OUE, au & (Y > b - 1.2))
    c = np.interp(X, [1026, 1040, 1056, 1072, 1090, 1106], [296, 291, 297, 294, 284, 278]); q = (abs(Y - c + 3) < 2.7) & (X > 1026) & (a > 20); t.cor(OU, q); t.cor(OUE, q & (Y > c - 1.6)); t.cor(AZ, (X > 1078) & (Y > b) & (Y < c - 5.7)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 1024)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1103, 1098, 1088, 1076, 1064, 1052, 1044, 1036, 1029, 1022, 1015, 1008, 1003, 1000)], 3.4); m.pecas[-1]['P'][0] = p(0, 1104, 280); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1040, 297))
def queixo(t): t.cor(VD); t.cor(VDE, t.n[..., 1] < -.55); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 15 * K) & (R.X(t.z) < 1032)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1038, 1032, 1025, 1018, 1011, 1005)], 2.2, fundo=3.4 * K)
for a, X, h in ((15, 1006, 9), (20, 1014, 6)): m.tubo('cabeca', [(*p(a, X, 293), 3 * K, 3 * K), (*p(a, X, 293 + h * .5), 2.4 * K, 2.4 * K), (*p(a, X - .4, 293 + h), 0, 0)], creme, 7, par=True, tampa=False)
TB = SV([(0, 1030, 281), (0, 1012, 277), (0, 996, 266), (0, 988, 250), (0, 989, 234), (0, 997, 223)], 3); TW = np.interp(np.linspace(0, 1, len(TB)), [0, .2, .5, .8, 1], [17, 16, 14, 13, 13])
def trom(t): t.cor(VD); t.cor(VDE, (volta(t, 180) > .55)); t.cor(VDE, (abs((t.v * 6) % 1 - .5) < .05) & (volta(t, 180) > -.1)); return t.img
P_ = np.array([p(*q) for q in TB]); m.tubo('tromba', [(*q, w * K, w * K) for q, w in zip(P_, TW)], trom, 12, (0, .2, 1), livre=True, dens=1.5, tang=uni(np.gradient(P_, axis=0)))
NF = uni(V(0, .42, .9)); CF = V(*p(0, 996, 219)); UF = uni(np.cross(NF, V(1, 0, 0)));  UF = UF if UF[1] > 0 else -UF
def foc(t):
    d = np.stack([t.x, t.y, t.z], -1) - CF; u, v = abs(d[..., 0]) / K, d @ UF / K; t.cor(VM); t.cor(VME, (d @ NF < 1.5 * K) & (v < 2)); return t.img
m.tubo('tromba', [(*(CF + NF * h * K), 18 * w * K, 17.5 * w * K) for h, w in ((-9, .72), (-5, .9), (0, 1), (4, 1), (6.4, .88), (6.6, .4), (6.6, .02))], foc, 16, tuple(UF), livre=True, dens=2.4, tang=[tuple(NF)] * 7)
M.furo('tromba', CF + NF * 6.5 * K, NF, 6.6, 3.1, 7.6, lambda t: t.cor(TINTA).img, UF)
def broto(t): t.cor(CR); t.cor(CRE, (abs((t.v * 3) % 1 - .5) < .12) | (volta(t, 180) > .3)); return t.img
B0 = V(*p(27, 1058, 250)); BN = uni(V(.42, .9, -.12)); m.tubo('cabeca', [(*(B0 + BN * h * K), w * K, w * K) for h, w in ((-2, 8.6), (3, 8), (8, 6.4), (13, 4), (17, .4))], broto, 10, (0, 0, 1), True, 1.6, tang=[tuple(BN)] * 5)
# ---- crista aberta em par, nadadeira do meio e orelhas
def crista(t): t.cor(AZ); g = t.f > .90 - .05 * t.r; t.cor(OU, g | (t.r > .93) | (t.c < .035)); t.cor(VD, (t.q < 1) & (np.hypot((t.q - .56) / .30, (t.r - .52) / .26) < 1) & (np.hypot((t.q - .70) / .26, (t.r - .40) / .23) > 1)); t.cor(VD, (t.q > 1) & (np.hypot((t.q - 1.52) / .26, (t.r - .55) / .22) < 1) & (np.hypot((t.q - 1.64) / .22, (t.r - .44) / .2) > 1)); return t.img
M.leque('cabeca', [(6, 1052, 251), (18, 1070, 247), (34, 1088, 254), (42, 1098, 268)], [(8, 1086, 216), (26, 1138, 205), (58, 1150, 232), (80, 1136, 262)], crista, 3.6, por=5, olha=(.35, .2, .9), barriga=[-.10, .22, .18])
def topo_(t): t.cor(VD); t.cor(OU, (t.c > .86) | (t.c < .05) | (t.r > .95)); t.cor(VDE, (t.c > .74) & (t.c < .86)); return t.img
for s_ in (1, -1): chapa(m, 'cabeca', [[p(s_ * w * (1 - f) + s_ * .3, X0 * (1 - f) + X1 * f, Y0 * (1 - f) + Y1 * f) for (X0, Y0), (X1, Y1) in zip([(1040, 262), (1050, 252), (1062, 247), (1078, 246), (1092, 252)], [(1044, 256), (1058, 233), (1076, 217), (1100, 209), (1124, 211)])] for f, w in ((0, 7), (.5, 5), (1, .6))], 2 * K, topo_, (s_, .2, .1), False, 1.6)
def orel(t): t.cor(VM); t.cor(VME, (t.f > .86) | (t.r < .20)); return t.img
M.leque('cabeca', [(44, 1086, 276), (47, 1080, 284), (47, 1070, 291), (42, 1060, 297)], [(99, 1118, 282), (84, 1122, 311), (62, 1106, 328), (42, 1082, 338)], orel, 3.4, por=5, recorte=.24, olha=(.1, .2, 1))
# ---- bracos, punhos dourados e patas palmadas
def manga(t): t.cor(AZ); t.cor(AZE, volta(t, 200) > .5); return t.img
BR = SV([(24, 1076, 340), (34, 1076, 350), (44, 1076, 363), (50, 1075, 374)], 2); Pb = np.array([p(*q) for q in BR]); m.tubo('asa', [(*q, w * K, w * K) for q, w in zip(Pb, np.linspace(17, 14, len(Pb)))], manga, 11, (0, .3, 1), True, 1.3, tang=uni(np.gradient(Pb, axis=0)))
e_ = uni(V(*p(56, 1073, 384)) - V(*p(44, 1076, 363))); c_ = V(*p(48, 1075, 369)); m.tubo('asa', [(*(c_ + e_ * h * K), w * K, w * K) for h, w in ((-5, 15.5), (-3.4, 19), (3.4, 20), (5, 16.5))], ouro, 13, (0, .3, 1), True, 1., tang=[tuple(e_)] * 4)
def web(t): t.cor(VD); t.cor(VM, t.r > .74 + .12 * t.f); t.cor(VDE, (t.f > .9) & (t.r < .74)); return t.img
M.pata('mao', (50, 1074, 372), [(97, 1052, 409), (80, 1038, 427), (59, 1050, 437), (40, 1080, 434)], 10.6, verd, creme, web, 0., .12, 11., 9.)
# ---- vareta dourada das costas, no da cauda, corda, losango e fita
M.fio('corpo', SV([(0, 1093, 328), (0, 1099, 341), (0, 1112, 348.5), (0, 1130, 351.5), (0, 1148, 350), (0, 1164, 345), (0, 1178, 337)], 2), 5.6, ouro, False, 9)
M.fio('cauda2', SV([(0, 1183, 340), (0, 1194, 318), (0, 1198, 292), (0, 1194, 264), (0, 1186, 240)], 3), 5, ouro, False, 9); M.no('cauda2', (0, 1186, 345), (0, .55, -.8), 17, verd, False, 3, .52); M.no('cauda2', (0, 1187, 240), (0, 1, .3), 8, verd, False, 2)
M.tranca('vara', SV([(0, 1185, 236), (0, 1181, 218), (0, 1182, 200), (0, 1187, 184), (0, 1194, 172)], 4), 6., (verd, verm), 8); M.no('vara', (0, 1195, 169), (0, .9, -.4), 7.4, verd, False, 2)
def pipa(t):
    d = np.maximum(0, np.minimum(1, t.h / .42)); w = np.where(t.h < .42, t.h / .42, (1 - t.h) / .58); q = t.w * 1.; t.cor(AZ); t.cor(OU, (q > 1 - .2 / np.maximum(w, .16)) | (t.h < .12) | (t.h > .88)); u, v = (t.c - .5) * 2 * w, t.h - .47; t.cor(VD, (np.hypot(u / .52, v / .17) < 1) & (np.hypot((u + .22) / .44, (v + .05) / .14) > 1)); return t.img
M.losango('vara', (0, 1197, 164), (.66, -.74, .12), (.10, .30, -.95), 25, 72, .46, pipa, 4.4)
def fitv(t): t.cor(VM); t.cor(VME, t.c < .3); return t.img
M.fita('fita1', SV([(2, 1200, 164, 4), (18, 1216, 168, 7), (36, 1232, 178, 9), (50, 1250, 180, 9), (64, 1266, 190, 9)], 2), (.4, .5, .7), fitv); M.fita('fita1', SV([(2, 1200, 165, 4), (12, 1212, 176, 6), (22, 1224, 190, 8), (34, 1236, 200, 7)], 2), (.4, .5, .7), azul)
# ---- cauda em leque
def rabo(t):
    b = .60 + .14 * np.sin(np.pi * (t.q % 1)) ** .7; t.cor(VM); t.cor(VME, (t.f > .93) & (t.r > b)); q = (t.r < b) & (t.q > .10) & (t.q < 2.05); t.cor(AZ, q); t.cor(AZE, q & (t.r < .22)); t.cor(VD, q & (np.hypot((t.q - 1.02) / .46, (t.r - .47) / .17) < 1) & (np.hypot((t.q - 1.18) / .40, (t.r - .40) / .15) > 1)); return t.img
M.leque('cauda2', [(4, 1190, 326), (12, 1194, 338), (12, 1194, 350), (4, 1190, 360)], [(34, 1214, 222), (103, 1284, 294), (78, 1268, 364), (28, 1226, 394)], rabo, 3.8, por=6, olha=(-.55, .1, .8), barriga=[-.13, .20, .22], cava=-7)
def rab2(t): t.cor(VM); q = (t.r < .66) & (t.c > .12) & (t.c < .9); t.cor(AZ, q); t.cor(VD, q & (np.hypot((t.c - .52) / .22, (t.r - .44) / .17) < 1) & (np.hypot((t.c - .62) / .19, (t.r - .36) / .15) > 1)); return t.img
M.leque('cauda2', [(5, 1186, 322), (10, 1180, 330), (9, 1174, 338)], [(16, 1172, 238), (50, 1144, 306)], rab2, 3.4, por=7, olha=(.8, .1, -.4), barriga=[-.20], cava=-4)
# ---- movimento: nada no ar, mergulha e da de tromba
jan = lambda f, a, b: np.sin(np.pi * np.clip((f - a) / (b - a), 0, 1))
anima_voa(m, .13, bate=16., ritmo=2, golpe='mergulho', queda='costas', deita={'corpo': (30, -14, 14), 'cabeca': (-18, 14, 6), 'cauda1': (-6, 0, 0), 'cauda2': (-8, 0, 0), **par('asa', 0, 0, 20)}, mexe={'tromba': (3, 0, 2), 'vara': (3, 0, 4), 'mao': (5, 0, 5), 'cauda1': (4, 0, 0), 'cauda2': (3, 6, 0)}, extra=dict(ataque=lambda f: {'tromba': (-26 * jan(f, 0, .42) + 40 * jan(f, .4, .8), 0, 0)}, vitoria=lambda f: {'tromba': (-14 * abs(np.sin(2 * np.pi * f)), 0, 0)}))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = -4, 15.6 * K, 14 * K; OC, NO = rv.pousa(m, cara, 34 * K, y_(275), 6 * K); print('olho', OC, NO); NO = uni(NO * V(.9, .4, 1.05))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '2cb4b4', '86d8b0', '14162c', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('makarim', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(18 * K, 4), fim=round(z_(1033), 4), k=.08, teto=round(LB + 3.4 * K, 4), pintada=0), iris=[[150, 240, 226], [44, 176, 178], [14, 88, 104]], longe=4.8); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14, .005)
CARAS = rv.caras(dict(abre=1.9, bravo=.1, pupila=.8, boca=.75, sorriso=0), feliz=dict(boca=.85, arco=.9), animado=dict(boca=1.), bravo=dict(boca=.6, bravo=1.1), assustado=dict(boca=.5), piscadinha=dict(boca=.5), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
