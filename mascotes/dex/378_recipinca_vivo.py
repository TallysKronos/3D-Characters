"""378 Recipinca, crianca: caranguejo de casco de guarda-chuva com beira de ouro em degraus, rosto creme em ponta com boca sorrindo (pintada) e olhos rosa em hastes, seis patas de casco creme, garra em folha de um lado e pinca do outro, no da sorte, barbatana de vareta em cima e cauda trancada com bandeira de raio.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=810)."""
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
R = Regua(0.0033, 1100, 460); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Recipinca', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
FR, ME, TR = [(54, 1080, 388), (56, 1077, 412), (54, 1070, 436)], [(72, 1122, 388), (84, 1128, 410), (86, 1130, 436)], [(80, 1160, 386), (100, 1180, 408), (108, 1188, 436)]
quadrupede(m, p(0, 1140, 380), p(0, 1100, 380), p(0, 1020, 386), *[p(*q) for q in FR], *[p(*q) for q in TR])
for o, pai, q, l in (('meia', 'quadril', ME[0], True), ('meia2', 'meia', ME[1], True), ('meia3', 'meia2', ME[2], True), ('haste', 'cabeca', (18, 994, 380), True), ('folha', 'tronco', (0, 1060, 262), False), ('leque1', 'tronco', (-74, 1042, 388), False), ('leque2', 'leque1', (-97, 1012, 412), False), ('pinca1', 'tronco', (74, 1042, 388), False), ('pinca2', 'pinca1', (72, 1012, 412), False),
    ('cauda1', 'quadril', (0, 1176, 312), False), ('cauda2', 'cauda1', (0, 1212, 294), False), ('cauda3', 'cauda2', (0, 1227, 258), False)): m.osso(o, pai, p(*q), l)
# ---- barriga e casco
def bar(t): Y = R.Y(t.y); t.cor(CA); t.cor(CAE, (Y < 380)); t.cor(CR, Y > 409); return t.img
m.tubo('tronco', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((344, 1100, 112, 100), (362, 1100, 112, 102), (380, 1102, 98, 90), (398, 1104, 74, 70), (411, 1106, 44, 44), (417, 1106, 0, 0))], bar, 24, (0, 0, 1), livre=True, dens=1.8, tampa=False)
C = Casco(P, 1100, 131, 112, 117, [(273, 0), (275.5, .16), (282, .33), (293, .50), (308, .66), (326, .81), (344, .92), (361, 1.0), (386, 1.07)])
C.aba('tronco', [(0, 371), (22, 385), (50, 372), (51, 355), (72, 357), (90, 363), (110, 369), (134, 354), (142, 354), (143, 367), (158, 373), (180, 356)], 273.5, 0, 13, CLARO, None, 3, None, 2.4, bico=9)
# ---- rosto creme em ponta, com a boca pintada
elip(m, 'cabeca', p(0, 1024, 390), (34 * K, 20 * K, 34 * K), carvao, False, 16)
def ros(t):
    Y, a = R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (Y > 404 - .1 * a) & (t.n[..., 1] < -.45) | (t.n[..., 2] < -.3)); f = t.n[..., 2] > 0; b = f & poli(a, Y, [(-1, 394), (6, 393), (13, 390), (12, 398), (7, 405), (-1, 408)]); t.cor(c1('1a1014'), b); t.cor(BOCA, b & (Y > 396)); t.cor(LING, b & (Y > 399 + .02 * a * a) & (a < 9)); return t.img
G = [[p(w * s, x + 34 * (w / 37) * s * s, Y) for s in np.linspace(-1, 1, 11)] for Y, w, x in ((373, 14, 996), (378, 24, 985), (384, 31, 980), (391, 37, 978), (398, 29, 980), (405, 20, 986), (413, 10, 995), (421, 1, 1006))]; chapa(m, 'cabeca', G, 6 * K, ros, (0, 0, 1), False, 3.4)
m.tubo('haste', [(*p(a, X, Y), r * K, d * K) for a, X, Y, r, d in ((17, 995, 384, 5.4, 5.4), (20, 986, 374, 5.4, 5.4), (24, 978, 364, 7, 6.4), (28, 975, 356, 12, 8), (30.5, 976, 347, 14, 9), (32, 975, 338, 12, 8), (33, 973, 331, 6, 5.4), (33, 973, 329, 0, 0))], dupla(*CREME, -.8), 14, (0, 0, 1), True, 1.6, tampa=False)
# ---- corda, amarras e no
YL = (276, 284, 296, 310, 326, 344, 360); lado = [V(*C.pt(94, Y, 5)) for Y in YL]; topo_ = V(*p(0, 1066, 268)); corda(P, 'tronco', [q * V(-1, 1, 1) for q in lado[::-1]] + [topo_] + lado, 5.6, creme); amarra(P, 'tronco', lado[3], lado[4] - lado[2], 9.6, True)
tras = [topo_] + [V(*C.pt(180, Y, 5)) for Y in (278, 286, 296, 308, 318)]; corda(P, 'tronco', tras, 5.6, creme); amarra(P, 'tronco', tras[3], tras[4] - tras[2], 9.4)
corda(P, 'tronco', [topo_] + [V(*C.pt(0, Y, 6)) for Y in (278, 284)], 5.6, ouro); amarra(P, 'tronco', topo_, (1, 0, 0), 12); no_sorte(P, 'tronco', lambda a, Y, e: C.frente(a, Y, e), 296, 1.15)
# ---- barbatana de cima: duas folhas em cumeeira
for sg in (1, -1):
    H = barbatana(P, 'folha', [(0, 1060, 264), (0, 1080, 230), (0, 1122, 190), (0, 1190, 168)], [(3 * sg, 1108, 278), (13 * sg, 1134, 257), (17 * sg, 1155, 238), (0, 1190, 168)], 5.8, (sg, .2, 0), False)
amarra(P, 'folha', H[4], H[5] - H[3], 11)
# ---- patas
for os_, J in ((('braco', 'antebraco', 'mao'), FR), (('meia', 'meia2', 'meia3'), ME), (('coxa', 'canela', 'pe'), TR)): pata(P, os_, J, 11, 20, 26, 460, False)
# ---- garra em folha (direita dela) e pinca (esquerda)
P.fio('leque1', [(-70, 1046, 384), (-86, 1032, 392), (-97, 1014, 410)], 11, carvao, False, 10); amarra(P, 'leque1', p(-80, 1038, 388), V(*p(-90, 1028, 396)) - V(*p(-70, 1046, 384)), 13)
def lq(t): t.cor(CR); t.cor(CL, (t.c > .16) & (t.r < .74 - .42 * t.c)); t.cor(OU, (t.c < .15) & (t.r < .80) | (t.r < .04)); return t.img
LQ = [(-98, 1010, 412, 9), (-103, 1003, 422, 18), (-108, 998, 434, 21), (-112, 994, 447, 17), (-116, 990, 463, 0)]
for sg in (1, -1): P.folha('leque2', LQ, (0, .1, sg), lq if sg > 0 else dupla(*CARV), 5, 9, False, 2.2, 3)
P.bola('leque2', (-98, 1002, 411), 9, ouro, False, 11)
P.fio('pinca1', [(70, 1046, 384), (78, 1030, 392), (73, 1014, 408)], 11, carvao, False, 10); amarra(P, 'pinca1', p(75, 1036, 388), V(*p(78, 1030, 392)) - V(*p(70, 1046, 384)), 13)
garra(P, 'pinca2', [(72, 1014, 408, 10), (80, 1008, 420, 16), (81, 1002, 434, 15), (73, 996, 448, 9), (58, 990, 457, 0)], 1, .8); P.mc('pinca2', [(68, 1006, 416, 11), (58, 1000, 426, 10), (52, 995, 437, 6.5), (53, 990, 449, 0)], creme, .8, 10, False); P.bola('pinca2', (70, 1000, 412), 7.4, ouro, False, 11)
# ---- cauda e bandeira
Q = SV([(0, 1176, 312), (0, 1194, 310), (0, 1211, 299), (0, 1222, 282), (0, 1227, 264)], 2); n = len(Q) // 2; q_ = [p(*q) for q in Q]; tranca(P, (('cauda1', q_[:n + 1]), ('cauda2', q_[n:])), 10); amarra(P, 'cauda1', q_[0], V(*q_[2]) - V(*q_[0]), 12); amarra(P, 'cauda3', p(0, 1227, 257), (0, 1, -.1), 11.5)
bz = lambda L: [(.30 * (X - 1228), X, Y) for X, Y in L]; bandeira(P, 'cauda3', bz([(1221, 250), (1216, 228), (1231, 221), (1230, 208), (1246, 203), (1249, 188), (1292, 181)]), bz([(1235, 250), (1244, 236), (1258, 229), (1271, 226), (1272, 212), (1284, 208), (1286, 200)]), 4, (.95, 0, .3))
# ---- movimento: seis patas; recua e belisca com a pinca
def belisca(Z, pn, P_):
    ab = lambda a, b=(0, 0, 0): {'pinca1': a, 'pinca2': b}; lq_ = lambda a: {'leque1': a}
    arma = {**P_((.05, 0, .06, 0), None, (.05, 0, .06, 0)), 'baixa': .20, 'leva': -.05, 'quadril': (-4, 10, 0), 'tronco': (-3, 10, 3), 'cabeca': (2, -8, 0), **ab((-20, 30, 26), (0, 0, 22)), **lq_((0, 0, -14)), 'folha': (-8, 0, 0)}; trava = {**arma, 'baixa': .28, 'leva': -.07, **ab((-24, 38, 34), (0, 0, 30))}
    belo = {**P_((.06, 0, .24, 0), None, (.05, 0, -.12, 0)), 'baixa': .16, 'leva': .13, 'quadril': (3, -12, 0), 'tronco': (3, -12, -2), 'cabeca': (-3, 9, 0), **ab((-52, -20, 0), (-12, 0, -12)), **lq_((0, 0, -20)), 'folha': (12, 0, 0)}; passa = {**belo, 'baixa': .20, **ab((-58, -28, -2), (-16, 0, -18))}
    return cena((0, Z), (.18, arma), (.32, trava), (.43, belo, 'cai'), (.50, passa, 'bate'), (.62, passa), (.84, {**P_((.02, .05, .08, 0), None, (0, 0, .04, 0)), 'baixa': .08, 'leva': .03}), (1, Z))
passo_ = marcha4(.42, (.18, .18), .60, 0, 0, 5, .0, (.0, .5, .0, .5), (.08, .03), (0, 0), (4, 4), (4, 4), (0, 2), lambda u: {'folha': (3 * np.cos(2 * u(-.12)), 0, 3 * np.sin(u(-.1))), 'leque1': (0, 0, -5 + 5 * np.cos(2 * u(-.1))), 'pinca1': (0, 0, 5 - 5 * np.cos(2 * u(-.1))), 'cauda1': (4 * np.cos(2 * u(-.2)), 7 * np.sin(u(-.15)), 0)}); cai = lambda f: min(1, max(0, (f - .34) / .16))
anima_quadrupede(m, 14, nuca=.3, queda='barriga', deitado=arria(), cenas=dict(ataque=belisca, andar=passo_), tempos=dict(ataque=1.35, andar=.8, espera=2.4), mexe={'haste': (3, 0, 4), 'folha': (2, 0, 2), 'leque1': (0, 0, 4), 'leque2': (0, 0, 4), 'pinca1': (0, 0, 4), 'pinca2': (0, 0, 5), 'cauda1': (3, 5, 0), 'cauda2': (4, 6, 0), 'cauda3': (5, 7, 0)}, extra=dict(queda=lambda f: {'leque1': (-16 * cai(f), 0, -16 * cai(f)), 'leque2': (-46 * cai(f), 0, 0), 'pinca1': (-16 * cai(f), 0, 12 * cai(f)), 'pinca2': (-46 * cai(f), 0, 0)}))
segura_rosto(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = -8, 7.4 * K, 12.6 * K; OC, NO = V(*p(30.5, 966.6, 347)), uni(V(.08, .03, 1))
pinta, KO, OLHO = amendoa(m, 'haste', OC, NO, A, B, GIRO, 'ee3c78', CREME[0], '8c1440', (-.022, .0015, .0028, .0042, .0050), oval=True)
MED = rv.medidas('recipinca', OC, NO, KO, iris=[[255, 128, 168], [238, 56, 116], [168, 24, 74]], longe=4.2); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 0, .003, oval=True)
CARAS = rv.caras(dict(abre=2.1, bravo=.1, pupila=.55, boca=0, sorriso=0), bravo=dict(abre=1.6, bravo=1.2), assustado=dict(abre=2.4, pupila=.35), triste=dict(abre=1.7, bravo=-.6), dormindo=dict(arco=.3), animado=dict(pupila=.65))
for q in CARAS.values(): q['boca'] = 0      # boca pintada, sem mandibula
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
