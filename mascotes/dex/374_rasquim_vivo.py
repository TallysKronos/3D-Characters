"""374 Rasquim, crianca (linha Ressonhiena), Sombra: filhote de hiena vinho de riso aberto, uma orelha redonda e felpuda em pe e a outra preta, dobrada; capuz preto enrolado no pescoco em dois rolos, laco dourado com dois cordoes, capa rasgada de riscos laranja e ciano, patas enormes de unha creme e rabo trancado com pipa laranja queimada na ponta. A arte mostra a boca aberta: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=777). A fumaca ciano da pipa e efeito e fica para o jogo."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from vivo import *
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from voo import poli, molde, anima_voa
from preguica import Peles, Rosto, SV
from maka import risco
import rosto_vivo as rv
def carvalho(c, e, n=None):
    """Folha de carvalho: metade clara, metade escura e nervura."""
    c, e = c1(c), c1(e); n = c1(n) if n else None
    def f(t): t.cor(c); t.cor(e, t.c > .52); [t.cor(n, (abs(t.c - .5) < .022) & (t.r < .9)) for _ in (1,) if n is not None]; return t.img
    return f
_VI, _CR, _PT, _LR, _CI = ('82305c', '56203e'), ('fbe4c6', 'd6b294'), ('43364e', '2a2134'), ('f29a2c', 'b8681a'), ('22c8b4', '128a7e')
vinho, creme, preto, laran = (dupla(*c) for c in (_VI, _CR, _PT, _LR)); VI, VIE, CR, CRE, PT, PTE, LR, LRE, CI, TINTA, BOCA, GOELA, LING = map(c1, (*_VI, *_CR, *_PT, *_LR, _CI[0], '1c0e18', '7c2038', '3a0c1c', 'f08c84'))
R = Regua(0.0031, 1070, 521); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Rasquim', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
quadrupede(m, p(0, 1145, 362), p(0, 1070, 352), p(0, 1010, 270), p(48, 1008, 340), p(62, 1002, 412), p(70, 988, 478), p(40, 1150, 372), p(60, 1164, 424), p(68, 1184, 482))
m.osso('orelha', 'cabeca', p(32, 1006, 190), True); m.osso('capa', 'tronco', p(50, 985, 306), True); m.osso('laco', 'tronco', p(0, 962, 306)); m.osso('cauda1', 'quadril', p(0, 1172, 342)); m.osso('cauda2', 'cauda1', p(0, 1166, 288)); m.osso('fita1', 'cauda2', p(0, 1151, 250))
# ---- corpo: vinho, barriga creme em ponta, foice laranja na anca
FO = [(1181, 384), (1166, 350), (1144, 334), (1120, 336), (1106, 350), (1101, 370), (1106, 388), (1094, 372), (1094, 346), (1108, 325), (1132, 315), (1158, 322), (1178, 344)]
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VI); t.cor(VIE, t.n[..., 1] < -.6); q = (Y > np.interp(X, [1030, 1040, 1052, 1062, 1084, 1090, 1118, 1124], [440, 396, 408, 394, 407, 394, 384, 372])) & (X < 1124) | (X < 1010) & (a < 26); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.55)); t.cor(LR, poli(X, Y, FO) & (a > 16)); return t.img
corpo(m, R, [(1190, 368, 1190, 368, 0), (1180, 334, 1181, 408, 42 * K), (1152, 314, 1150, 424, 57 * K), (1110, 307, 1106, 426, 59 * K), (1060, 303, 1056, 436, 59 * K), (1016, 303, 1012, 430, 55 * K), (986, 318, 980, 400, 42 * K), (968, 352, 968, 352, 0)], (2.3, 3.4), (90, 91), pele, 1.6)
def per(t): t.cor(VI); t.cor(VIE, t.n[..., 0] * np.sign(t.x) < -.5); t.cor(LR, poli(R.X(t.z), R.Y(t.y), FO) & (t.n[..., 0] * np.sign(t.x) > 0)); return t.img
membro = lambda os_, L, J: perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, per, 1.4, 12)
membro(('braco', 'antebraco', 'mao'), [(42, 1008, 328, 24, 34), (55, 1007, 368, 28, 34), (61, 1003, 408, 27, 30), (67, 995, 446, 27, 28), (72, 986, 476, 30, 30), (73, 984, 492, 31, 31)], (412, 468))
membro(('coxa', 'canela', 'pe'), [(32, 1146, 346, 28, 44), (50, 1150, 380, 33, 46), (59, 1160, 414, 27, 35), (65, 1178, 446, 23, 26), (70, 1188, 476, 25, 27), (71, 1190, 492, 27, 28)], (420, 470))
def patao(o, a, X0, X1, topo, w):
    H = (0, 1, 0); L = X0 - X1; h = 521 - topo; q = lambda f, y, d=0: p(a + d, X0 - L * f, 521 - y); m.tubo(o, [(*q(0, h * .46), w * .66 * K, h * .44 * K), (*q(.24, h * .53), w * .92 * K, h * .53 * K), (*q(.54, h * .50), w * K, h * .50 * K), (*q(.74, h * .40), w * .92 * K, h * .38 * K)], vinho, 14, H, True)
    for d in (-1.5, -.5, .5, 1.5): f = .80 - .05 * (abs(d) > 1); elip(m, o, q(f, h * .43, d * w * .50), (w * .30 * K, h * .43 * K, L * .20 * K), vinho, True, 9); m.tubo(o, [(*q(f + .13, h * .52, d * w * .52), 6.4 * K, 6 * K), (*q(f + .22, h * .36, d * w * .54), 6 * K, 6 * K), (*q(f + .25, 1, d * w * .55), 0, 0)], creme, 7, (0, 1, 0), True, 1.3, tampa=False)
patao('mao', 74, 1022, 934, 470, 42); patao('pe', 71, 1222, 1146, 474, 38)
for q in ([(0, 974, 330, 18), (0, 962, 356, 13), (0, 966, 392, 0)], [(16, 978, 326, 15), (20, 968, 350, 11), (20, 972, 378, 0)]): P.mc('tronco', q, creme)
# ---- capuz enrolado: dois rolos em volta do pescoco
def rolo_(Xc, w, d, Yf, Yb, r, rf):
    g = np.linspace(0, 2 * np.pi, 25); L = np.array([p(w * np.sin(x), Xc + d * np.cos(x), Yb + (Yf - Yb) * (1 - np.cos(x)) / 2) for x in g]); T = np.gradient(L, axis=0); T[0] = T[-1] = L[1] - L[-2]; T = uni(T); f = np.linalg.svd(L - L.mean(0))[2][2]; m.tubo('tronco', [(*q, s * K, s * K) for q, s in zip(L, r + (rf - r) * (1 - np.cos(g)) / 2 + 1.4 * np.sin(6 * g))], pano_r, 10, tuple(f), livre=True, dens=1.3, tang=T, corte=[uni(np.cross(t, f - t * (f @ t))) for t in T], tampa=False)
def pano_r(t): t.cor(PT); t.cor(PTE, (t.n[..., 1] < -.25)); return t.img
rolo_(1034, 77, 54, 300, 290, 21, 13); rolo_(1026, 60, 46, 284, 262, 18, 13)
m.tubo('tronco', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1008, 246, 34, 32), (1014, 276, 44, 38), (1022, 312, 48, 40))], vinho, 12, livre=True, tampa=False)
# laco dourado e cordoes
P.bola('laco', (0, 962, 303), 14, laran, False, 11); P.bola('laco', (10, 960, 297), 10, laran); P.fio('tronco', [(8, 960, 302), (30, 964, 300), (50, 974, 296), (66, 990, 292)], 4.6, laran, True, 7)
for L in ([(6, 958, 310), (12, 950, 326), (16, 945, 344)],): P.fio('laco', L, 4.6, laran, True, 7)
m.tubo('laco', [(*p(a, X, Y), r * K, r * K) for a, X, Y, r in ((15.4, 946, 338, 7), (15.6, 945.6, 340, 9), (18, 941, 360, 9.6), (18.2, 940.6, 362, 7))], laran, 9, (0, 0, 1), True, 1.4)
# capa rasgada: da gola ate as pontas, por fora dos bracos
T_ = SV([(16, 962, 304), (34, 966, 304), (52, 974, 304), (68, 988, 304), (78, 1006, 304), (84, 1026, 304), (84, 1046, 304)], 1); B_ = np.array([(26, 934, 442), (38, 938, 416), (56, 944, 402), (74, 952, 386), (92, 964, 366), (108, 982, 380), (128, 1004, 396), (118, 1026, 372), (100, 1048, 346)], float); T_, B_ = (np.stack([np.interp(np.linspace(0, 1, 17), np.linspace(0, 1, len(q)), q[:, k]) for k in range(3)], 1) for q in (T_, B_))
def capa(t):
    Y, a = R.Y(t.y), abs(t.x) / K; t.cor(PT); t.cor(PTE, (abs(t.c - .42) < .05) & (t.r > .2) | (abs(t.c - .16) < .03) & (t.r > .15)); f = t.n[..., 2] > -.2
    for L, c in (([(32, 424, 1.5), (42, 396, 5), (54, 372, 3)], LR), ([(54, 374, 3), (62, 358, 4), (68, 344, .5)], CI), ([(118, 384, 1), (108, 364, 5), (98, 348, 3)], LR), ([(98, 350, 3), (92, 336, 4), (88, 324, .5)], CI)): t.cor(c, f & risco(a, Y, L))
    return t.img
G = [[p(*(a * (1 - r) + b * r + np.array([7, -7, 0]) * np.sin(np.pi * r))) for a, b in zip(T_, B_)] for r in (0, .2, .45, .72, 1)]; chapa(m, 'capa', G, 4 * K, capa, (.6, .1, .8), True, 2.); forro(m, 'capa', np.array(G), (.6, .1, .8), 5.4 * K, dupla('2a2134', '2a2134'), True)
# ---- rabo trancado e pipa queimada
Q = SV([(0, 1172, 346), (0, 1186, 330), (0, 1186, 310), (0, 1174, 294), (0, 1160, 280), (0, 1152, 262)], 1); Q = np.array([[np.interp(t, np.linspace(0, 1, len(Q)), Q[:, k]) for k in (1, 2)] for t in np.linspace(0, 1, 10)])
for i, (X, Y) in enumerate(Q): elip(m, 'cauda1' if i < 6 else 'cauda2', p(3.4 if i % 2 else -3.4, X, Y), (11 * K, 9.4 * K, 11 * K), preto, False, 8)
P.bola('fita1', (0, 1151, 250), 13, laran, False, 10)
def pipaq(t): t.cor(LR); X, Y = R.X(t.z), R.Y(t.y); d = np.hypot(X - 1216, Y - 246); t.cor(PT, (d < 24) & (d > 13) | (d > 40) & (d < 56) | (Y < 176) | (X < 1166) & (d > 56) | (X > 1258)); return t.img
P.folha('fita1', [(0, 1152, 243, 7), (4, 1168, 224, 22), (8, 1190, 207, 38), (10, 1208, 200, 45), (12, 1222, 199, 42), (13, 1230, 201, 27), (14, 1242, 204, 31), (15, 1252, 208, 17), (16, 1275, 216, 0)], (.92, .1, .36), pipaq, 3.6, 4, False, 2., 1)
# ---- cabeca com riso aberto
LB = y_(255); Kr = rv.Cranio([rv.massa((0, y_(214), z_(998)), (47 * K, 41 * K, 44 * K, 42 * K, 46 * K), 2.2), rv.massa((0, y_(246), z_(944)), (25 * K, 16 * K, 20 * K, 32 * K, 42 * K), 2.2)], y_(246), LB, z_(964), ceu=5 * K, solda=6); OV, KO = [], 104 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 994; t.cor(VI); t.cor(VIE, t.n[..., 1] < -.6)
    t.cor(CR, f & (poli(a, Y, [(-1, 206), (7, 198), (20, 176), (22, 166), (36, 172), (30, 186), (14, 204), (-1, 216)]))); t.cor(LR, f & poli(a, Y, [(13, 226), (17, 207), (30, 197), (48, 195), (53, 204), (47, 222), (32, 230)]))
    olho_solto(t, OV, KO, 'f0a824', '1c0e18'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 950)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1041, 1036, 1026, 1014, 1002, 991, 981, 972, 963, 954, 945, 936, 927, 919, 914)], 3.); m.pecas[-1]['P'][0] = p(0, 1043, 216); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 976, 252))
def queixo(t): t.cor(VI); t.cor(VIE, t.n[..., 1] < -.5); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 13 * K) & (R.X(t.z) < 956)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (970, 962, 952, 942, 932, 924)], 2.3, fundo=6 * K)
elip(m, 'cabeca', p(0, 914, 237), (12 * K, 8.4 * K, 8 * K), lambda t: t.cor(TINTA).img, False, 12); dente = dupla('fff6e4', 'dcc8a8')
for o, a, X, Y0, Y1, r in (('cabeca', 16, 926, 254, 270, 3.6), ('cabeca', 7, 917, 255, 262, 2.6), ('cabeca', 22, 942, 254, 264, 3), ('queixo', 14, 930, 258, 245, 3.2), ('queixo', 20, 944, 258, 248, 2.6)): m.tubo(o, [(*p(a, X, Y0), r * K, r * K), (*p(a, X + 1, Y1), 0, 0)], dente, 7, par=True, tampa=False)
for q, c in (([(36, 988, 224, 14), (50, 996, 230, 10), (64, 1004, 240, 0)], creme), ([(34, 984, 242, 14), (48, 992, 252, 10), (58, 1002, 266, 0)], creme), ([(38, 1000, 210, 14), (50, 1016, 214, 10), (58, 1036, 222, 0)], creme), ([(36, 1010, 232, 16), (48, 1026, 242, 11), (54, 1042, 258, 0)], vinho)): P.tufo('cabeca', q, c)
for q, c in (([(0, 976, 184, 11), (0, 984, 170, 10), (0, 1004, 158, 0)], creme), ([(0, 996, 180, 16), (0, 1014, 170, 13), (0, 1040, 168, 0)], vinho), ([(0, 1018, 200, 22), (0, 1040, 204, 16), (0, 1062, 220, 0)], vinho)): P.mc('cabeca', q, c, .7)
# marca ciano so embaixo do olho direito dela: peca propria, porque a pele da cabeca e espelhada
MC = []
for b, Y, w in ((19, 233, .8), (24, 235, 4.4), (29, 233, 3.6), (32, 237, 4.8), (36, 235, 3), (40, 233, .4)): c_, n_ = rv.pousa(m, cara, b * K, y_(Y), 2 * K); c_ = V(*c_) + uni(V(*n_)) * 1.2 * K; MC.append([(-c_[0], c_[1] + h * w * K, c_[2]) for h in (-1, 0, 1)])
chapa(m, 'cabeca', MC, 1.4 * K, dupla(*_CI), (-.45, 0, .9), False, 1.6)
# orelha redonda felpuda (lado direito dela) e a preta dobrada
def red(t): t.cor(CR); d = np.hypot((t.c - .5) / .33, (t.r - .50) / .34); t.cor(CRE, (d > 1) & (t.r < .2)); t.cor(VIE, d < 1); t.cor(VI, d < .84); return t.img
P.folha('orelha_D', [(-30, 1008, 206, 16), (-38, 1010, 190, 35), (-50, 1012, 168, 47), (-60, 1012, 146, 45), (-67, 1010, 130, 31), (-72, 1008, 121, 4)], (-.25, .05, 1), red, 6, -7, False, 2.)
for a, X, Y, b, Y1 in ((-98, 1012, 176, -112, 190), (-104, 1012, 156, -118, 160), (-102, 1011, 138, -112, 132), (-84, 1010, 122, -90, 110), (-62, 1010, 117, -60, 106)): P.mc('orelha_D', [(a - (b - a) * 1.1, X + 2, Y - (Y1 - Y) * 1.1, 15), (a - (b - a) * .1, X + 2, Y - (Y1 - Y) * .1, 11), (a + (b - a) * .55, X + 3, Y + (Y1 - Y) * .55, 0)], creme, .5, 6, False)
P.mc('orelha_D', [(-26, 996, 196, 11), (-38, 994, 184, 8), (-48, 996, 172, 0)], creme, .5, 6, False)
def dob(t): t.cor(PT); t.cor(PTE, t.c > .80); t.cor(LR, (t.r > .40) & (t.r < .94) & (abs(t.c - .42 - .10 * np.sin(t.r * 6)) < .12 * np.sin(np.pi * np.clip((t.r - .4) / .54, 0, 1)))); return t.img
P.folha('orelha_E', [(24, 1004, 194, 13), (30, 1002, 168, 20), (46, 1004, 149, 24), (66, 1016, 156, 26), (82, 1034, 182, 24), (91, 1050, 208, 15), (94, 1058, 226, 0)], (.62, .30, .72), dob, 6, 5, False, 2.)
# ---- movimento: corre, ergue a capa e morde rindo
anima_quadrupede(m, 24, nuca=.5, bote='mordida', queda='barriga', marcha='trote', deitado={'quadril': (3, 0, 0), **par('braco', -58, 0, 16), **par('antebraco', -8), **par('mao', -8), **par('coxa', 66, 0, 18), **par('canela', 6), **par('pe', -54), 'cabeca': (4, 10, 6)}, mexe={'orelha': (2, 0, 3), 'capa': (2, 0, 2), 'laco': (3, 0, 3), 'cauda1': (3, 6, 0), 'cauda2': (4, 7, 0), 'fita1': (5, 6, 0)}, extra=dict(ataque=lambda f: par('capa', -8 * np.sin(np.pi * f), 0, 14 * np.sin(np.pi * f)), queda=lambda f: par('capa', -50 * min(1, max(0, (f - .3) / .2)), 0, 16 * min(1, max(0, (f - .3) / .2)))), tempos=dict(espera=2.4, andar=.8))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 28 * K, y_(214), 7 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .4, 1))
MED = rv.medidas('rasquim', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(20 * K, 4), fim=round(z_(964), 4), k=.10, teto=round(LB + 5 * K, 4), pintada=0), iris=[[255, 214, 96], [242, 164, 34], [168, 88, 12]], longe=4.8); MED['olho'] = plano(OV, 18)
CARAS = rv.caras(dict(abre=1.3, bravo=.9, pupila=.7, boca=1.3, sorriso=0), feliz=dict(boca=1.4, sorriso=0), animado=dict(boca=1.5, sorriso=0, bravo=.3), bravo=dict(boca=.9, sorriso=0, bravo=1.5), assustado=dict(abre=1.7, boca=.6, bravo=0), piscadinha=dict(boca=1., sorriso=0), triste=dict(boca=0, bravo=0), dormindo=dict(boca=0, arco=.4), desconfiado=dict(boca=0), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
