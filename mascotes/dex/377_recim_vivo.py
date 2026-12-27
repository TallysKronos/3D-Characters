"""377 Recim, bebe: casquinha de guarda-chuva verde com beira de ouro em ziguezague, olhos rosa em hastes que saem de argolas, barriga creme com boca sorrindo (pintada), duas garras de gancho, quatro pezinhos, no dourado e cauda trancada com bandeira de raio.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=758)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from vivo import *
from canino_vivo import olho_solto, plano, mecha
from voo import poli, molde
from preguica import Peles
from recifer import *
import rosto_vivo as rv
CL, CLE, FU, FUE, OU, OUE, CR, CRE, CA, CAE = map(c1, (*CLARO, *FUNDO, *OURO, *CREME, *CARV)); BOCA, LING = c1('5a1c28'), c1('f08a8c')
R = Regua(0.0021, 1065, 484); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Recim', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
quadrupede(m, p(0, 1110, 430), p(0, 1060, 430), p(0, 955, 382), p(48, 1036, 444), p(49, 1036, 459), p(50, 1036, 474), p(54, 1118, 444), p(55, 1122, 459), p(56, 1126, 474))
for o, pai, q, l in (('garra1', 'tronco', (74, 1000, 424), True), ('garra2', 'garra1', (82, 992, 440), True), ('haste', 'cabeca', (31, 950, 382), True), ('cauda1', 'tronco', (0, 1056, 288), False), ('cauda2', 'cauda1', (0, 1098, 256), False), ('cauda3', 'cauda2', (0, 1122, 204), False)): m.osso(o, pai, p(*q), l)
# ---- barriga: verde escura, com o rosto creme na frente e a boca pintada
def bar(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(FU); t.cor(FUE, t.n[..., 1] < -.6); f = (X < 1030) & (a < 58 - .95 * np.clip(Y - 432, 0, 40)); t.cor(CR, f); t.cor(CRE, f & (t.n[..., 1] < -.72)); b = (X < 1010) & poli(a, Y, [(-1, 417), (8, 417), (24, 413), (20, 425), (12, 435), (-1, 441)]); t.cor(BOCA, b); t.cor(LING, b & (Y > 428 + .012 * a * a) & (a < 14)); t.cor(c1('1a1014'), (X < 1010) & (a < 25) & (abs(Y - 417 + .0070 * a * a) < 1.1)); return t.img
m.tubo('tronco', [(*p(0, (f + b) / 2, Y), a * K, (b - f) / 2 * K) for Y, a, f, b in ((392, 122, 958, 1178), (406, 126, 950, 1186), (420, 124, 947, 1186), (434, 110, 953, 1170), (446, 90, 968, 1146), (456, 64, 992, 1118), (462, 34, 1024, 1090), (464, 0, 1057, 1057))], bar, 26, (0, 0, 1), livre=True, dens=2.6, tampa=False)
# ---- casco com a onda pintada
C = Casco(P, 1065, 147, 131, 139, [(293, 0), (295, .16), (302, .36), (318, .57), (340, .735), (362, .85), (384, .93), (404, .98), (422, 1.0), (440, 1.01)])
ON_ = SV([(990, 381), (1014, 366), (1030, 346), (1050, 334), (1072, 331), (1092, 340), (1102, 354), (1099, 368), (1088, 377), (1074, 377), (1064, 369), (1074, 370), (1079, 362), (1073, 355), (1056, 354), (1036, 363), (1014, 377)], 1)
def onda(t, X, Y, h): t.cor(CR, poli(X + 16, Y, [tuple(q) for q in ON_]) & (h > 20)); t.cor(CLE, (h < 40) & (abs(abs(t.x) / K - 26 + .55 * (Y - 306)) < 1.6 * np.clip((334 - Y) / 24, 0, 1)) & (Y > 312) & (Y < 334))
C.aba('tronco', [(0, 404), (23, 430), (42, 408), (66, 432), (92, 414), (122, 426), (146, 408), (162, 424), (180, 410)], 293.5, 0, 16, ('7cb79b', '4b8a76'), None, 1, onda, 2.6, riscos=False)
arco = [V(*C.pt(h, Y, 3)) for Y, h in ((296, 97), (302, 97), (314, 98), (332, 100), (354, 103), (378, 107), (400, 110), (416, 112))]; L = [q * V(-1, 1, 1) for q in arco[::-1]] + [V(*p(0, 1062, 288))] + arco; corda(P, 'tronco', L, 7.6, ouro); corda(P, 'tronco', [q + V(0, 4.4 * K, 0) + uni(q * V(1, 0, 0)) * 1.6 * K for q in L], 5, creme)
# ---- no de quatro gomos
for a, X, Y, r, g in ((12.5, 1036, 296, 14, 0), (15, 1056, 285, 16, 0)): P.m.tubo('tronco', [(*p(a, X + u, Y + v), r * w * K, r * w * K) for u, v, w in ((-11, 15, .62), (-9, 4, .95), (0, -4, 1.), (12, -2, .9), (18, 8, .5))], ouro, 10, (1, 0, 0), True)
# ---- olhos em haste
def anel_(q, r, e): g = np.linspace(0, 2 * np.pi, 15)[:-1]; n = uni(V(.10, .55, 1)); u = uni(np.cross(V(0, 1, 0), n)); v = np.cross(n, u); friso(m, 'cabeca', [V(*p(*q)) + (u * np.cos(x) * r + v * np.sin(x) * r * .72) * K for x in g], e * K, ouro, True, 8, True)
anel_((32, 943, 382), 15.5, 4.6); rosa = dupla('f9b8c0', 'dc8a9a', -.72)
m.tubo('haste', [(*p(a, X, Y), r * K, d * K) for a, X, Y, r, d in ((31, 954, 388, 11, 11), (32, 947, 376, 11, 11), (34.5, 944.5, 364, 13, 12.5), (37, 946, 353, 17, 14), (38, 946, 342, 17.5, 14), (38.4, 944, 332, 13.5, 11.5), (38.5, 944, 326, 0, 0))], rosa, 14, (0, 0, 1), True, 1.6, tampa=False)
# ---- garras de gancho e pezinhos
P.fio('garra1', [(72, 1006, 420), (78, 998, 430), (83, 992, 440)], 11, carvao, True, 9); amarra(P, 'garra1', p(80, 994, 434), V(*p(84, 988, 444)) - V(*p(72, 1006, 420)), 17, True)
def gar(t): Y = R.Y(t.y); a = abs(t.x) / K; t.cor(CA); f = (t.n[..., 2] > -.15) & (Y > 450 + .5 * (a - 84)); t.cor(CR, f); t.cor(CRE, f & (t.n[..., 1] < -.6)); return t.img
m.tubo('garra2', [(*p(a, X, Y), r * K, r * K) for a, X, Y, r in ((83, 991, 438, 13), (86, 986, 447, 18.5), (87, 984, 457, 19), (86, 981, 466, 14), (83, 979, 474, 7), (79, 978, 481, 0))], gar, 12, (0, 0, 1), True, 2., tampa=False)
for os_, a, X in ((('braco', 'antebraco', 'mao'), 49, 1036), (('coxa', 'canela', 'pe'), 55, 1122)):
    for o, L in zip(os_, ([(a - 2, X, 440, 15), (a - 1, X, 458, 15)], [(a - 1, X, 454, 15), (a, X, 470, 15.5)], [(a, X, 466, 15), (a + 1, X - 1, 476, 16.5), (a + 2, X - 1, 484, 17)])): m.tubo(o, [(*p(b, x, Y), r * K, r * .95 * K) for b, x, Y, r in L], creme, 12, (0, 0, 1), True, 1.4)
# ---- cauda e bandeira
Q = SV([(0, 1058, 286), (0, 1078, 278), (0, 1098, 262), (0, 1110, 240), (0, 1118, 220), (0, 1122, 206)], 2); n = len(Q) // 2; q_ = [p(*q) for q in Q]; tranca(P, (('cauda1', q_[:n + 1]), ('cauda2', q_[n:])), 12.5); amarra(P, 'cauda3', p(0, 1123, 203), V(*p(0, 1126, 190)) - V(*p(0, 1120, 212)), 15)
bz = lambda L: [(.80 * (X - 1126), X, Y) for X, Y in L]; bandeira(P, 'cauda3', bz([(1116, 194), (1125, 176), (1117, 150), (1149, 143), (1150, 128), (1184, 122), (1218, 124)]), bz([(1138, 197), (1150, 187), (1165, 181), (1180, 179), (1197, 179), (1199, 160), (1206, 143)]), 5)
# ---- movimento: anda de lado a lado nos pezinhos e salta para beliscar
ga = lambda f: float(np.sin(np.pi * min(1, max(0, (f - .15) / .55)))); cai = lambda f: min(1, max(0, (f - .34) / .16))
anima_quadrupede(m, 16, nuca=.25, bote='mordida', queda='lado', marcha='passo', mexe={'haste': (3, 0, 4), 'garra1': (3, 0, 4), 'garra2': (4, 0, 4), 'cauda1': (4, 4, 0), 'cauda2': (5, 5, 0), 'cauda3': (6, 6, 0)}, extra=dict(ataque=lambda f: par('garra1', -46 * ga(f), 0, 14 * ga(f)), vitoria=lambda f: par('garra1', -40 * ga(f), 0, 20 * ga(f))), tempos=dict(espera=2.2, andar=.8))
segura_rosto(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 0, 8.6 * K, 13.4 * K; OC, NO = V(*p(38, 931.4, 346)), uni(V(.08, .03, 1))
pinta, KO, OLHO = amendoa(m, 'haste', OC, NO, A, B, GIRO, 'f23a72', 'f9b8c0', '1a0c14', (-.022, .0015, .0028, .0042, .0050), oval=True)
MED = rv.medidas('recim', OC, NO, KO, iris=[[255, 120, 160], [242, 48, 108], [150, 16, 62]], longe=3.2); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 0, .003, oval=True)
CARAS = rv.caras(dict(abre=2.1, bravo=0, pupila=.9, boca=0, sorriso=0), bravo=dict(abre=1.6, bravo=.9), assustado=dict(abre=2.4, pupila=.6), triste=dict(abre=1.7, bravo=-.6), dormindo=dict(arco=.3))
for q in CARAS.values(): q['boca'] = 0      # boca pintada, sem mandibula
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
