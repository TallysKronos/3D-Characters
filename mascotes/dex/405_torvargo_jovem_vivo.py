"""405 Torvargo jovem, Sombra: javali guerreiro de pe, roxo-escuro, crista e juba em pontas, sobrancelha-orelha lilas, presas creme enormes, peito creme em tres placas de bico, ombreiras com chama vermelha, um bracelete vermelho so no braco direito, garras creme e rabo trancado de bandeirola. A arte mostra o rugido de boca aberta: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=762; a cabeca segue as alturas do perfil)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni, vira
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from potro import casco
from voo import poli, molde, anima_voa
from preguica import Peles, SV
import rosto_vivo as rv
from tiras import *
from chas_vivo import tronco_
from dragao_pipa import rente_
_RX, _LI, _VM, _CR = ('504654', '30242b'), ('998896', '6e5f70'), ('f66962', 'a8433f'), ('f8e9d6', 'c2b09c')
roxo, lilas, verm, creme = (dupla(*c) for c in (_RX, _LI, _VM, _CR)); RX, RXE, LI, LIE, VM, VME, CR, CRE, TINTA, BOCA, GOELA, LING = map(c1, (*_RX, *_LI, *_VM, *_CR, '17121a', '7a2430', '34121a', 'ee7c84'))
R = Regua(.0043, 1045, 470); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Torvargo jovem', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
bipede(m, p(0, 1045, 336), p(0, 1045, 300), p(0, 1024, 206), p(74, 1072, 222), p(120, 1078, 288), p(146, 1060, 332), p(40, 1040, 344), p(69, 1034, 402), p(80, 1054, 442))
m.osso('queixo', 'cabeca', p(0, 982, 200)); m.osso('crista', 'cabeca', p(0, 1040, 170)); m.osso('cauda1', 'quadril', p(0, 1092, 326)); m.osso('cauda2', 'cauda1', p(0, 1172, 222))
mc = lambda o, L, cor, h=.6, par=True, n=7, v=2: P.mc(o, L, cor, h, n, par, v)
def cano_(o, L, cor, n=9, par=True, dens=1., f=(0, 0, 1), tampa=True):
    PT = np.array([p(*q[:3]) for q in L]); T = uni(np.gradient(PT, axis=0)); m.tubo(o, [(*q, w[3] * K, w[4] * K) for q, w in zip(PT, L)], cor, n, f, par, dens, livre=not par, tang=[tuple(t) for t in T], corte=[uni(np.cross(t, V(*f) - t * (V(*f) @ t))) for t in T], tampa=tampa)
# ---- tronco em V e placas creme do peito
TR = [(384, 1052, 1012, 0), (368, 1068, 1003, 20), (346, 1086, 997, 44), (322, 1092, 1000, 44), (300, 1090, 1005, 40), (280, 1096, 1002, 50), (258, 1104, 994, 64), (236, 1106, 991, 73), (214, 1096, 998, 62), (200, 1082, 1006, 42), (188, 1068, 1012, 26)]; fr = rente_(TR, -1)
tronco_(m, R, TR, (334, 300), lambda t: (t.cor(RX), t.cor(RXE, t.n[..., 1] < -.35), t.img)[-1], 1.8)
def pei(t): t.cor(CR); t.cor(CRE, (t.r > .60) | (abs(t.c - .5) > .42)); return t.img
for o, L, h in (('quadril', [(300, 24), (322, 37), (346, 27), (366, 12), (383, 1)], 4), ('tronco', [(254, 57), (276, 46), (296, 27), (317, 1.5)], 5), ('tronco', [(208, 40), (232, 60), (250, 56), (268, 32), (287, 1.5)], 8)): chapa(m, o, [[p(c * w, fr(c * w, Y - 5 * abs(c), h * (1 - .45 * abs(c) ** 3)), Y - 5 * abs(c)) for c in (-1, -.75, -.5, -.25, 0, .25, .5, .75, 1)] for Y, w in L], 3.4 * K, pei, (0, 0, 1), False, 2.)
# ---- bracos, ombreiras de chama e bracelete do lado direito
def br(t): t.cor(RX); t.cor(RXE, t.n[..., 0] * np.sign(t.x) < -.45); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((74, 1072, 218, 26, 31), (92, 1076, 242, 25, 29), (107, 1080, 266, 22.6, 25), (121, 1079, 288, 25, 26.6), (134, 1071, 309, 24, 25.6), (145, 1061, 330, 18, 20), (150, 1056, 344, 18, 20))], (284, 330), br, 1.6, 12)
FL = [(1082, 201), (1066, 200), (1054, 209), (1051, 223), (1059, 235), (1076, 239), (1092, 238), (1101, 246), (1106, 258), (1101, 239), (1088, 228), (1073, 225), (1067, 217), (1070, 208)]
def omb(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(RX); t.cor(RXE, t.r > .86); f = poli(X, Y, FL) & (t.n[..., 0] * np.sign(t.x) > .1); t.cor(VM, f); t.cor(VME, f & (Y > 234)); return t.img
placa3(m, p, K, 'braco', [(38, 1032, 204), (48, 1054, 192), (50, 1082, 192), (42, 1106, 204)], [(66, 1024, 214), (92, 1050, 203), (96, 1084, 206), (76, 1114, 222)], [(74, 1030, 244), (116, 1052, 240), (128, 1086, 244), (98, 1112, 264)], 4, omb, (.8, .5, 0), 9, (0, .3, .62, .86, 1), 2.4)
def bra(t): t.cor(VM); t.cor(VME, t.n[..., 1] < -.25); return t.img
cano_('antebraco_D', [(-124, 1077, 293, 22, 23), (-125, 1076, 294, 32, 33), (-141, 1065, 324, 29, 30), (-142, 1064, 325, 19, 20)], bra, 12, False, 1.5)
elip(m, 'mao', p(153, 1052, 353), (22 * K, 18 * K, 23 * K), roxo, True, 10)
for (a, X, Y), (b, X1, Y1) in (((133, 1040, 356), (121, 1032, 391)), ((146, 1028, 364), (141, 1017, 406)), ((163, 1030, 364), (163, 1020, 406)), ((174, 1048, 360), (180, 1043, 395))):
    A, B = np.array((a, X, Y), float), np.array((b, X1, Y1), float); g = lambda f, k=0: tuple(A + (B - A) * f + np.array(((a - 153) * .30, -5, 0)) * k); elip(m, 'mao', p(*g(.06, .4)), (11 * K, 11 * K, 11 * K), roxo, True, 7); mc('mao', [(*g(.12, .5), 9), (*g(.42, 1), 9), (*g(.72, .7), 6), (*g(1), 0)], creme, .95, True, 7)
# ---- pernas de dois dedos
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((26, 1044, 310, 14, 26), (36, 1041, 334, 27, 36), (51, 1031, 360, 32, 36), (63, 1027, 386, 27, 31), (70, 1036, 406, 20, 24), (74, 1050, 424, 18, 20), (80, 1055, 442, 21, 22), (85, 1050, 458, 27, 28), (85, 1048, 470, 27, 28))], (402, 438), br, 1.6, 12)
for d in (-15, 15): m.tubo('pe', [(*p(85 + d * f, X, Y), u * K, v * K) for f, X, Y, u, v in ((.8, 1032, 440, 6, 5), (.9, 1025, 447, 12, 12), (1, 1015, 457, 15.4, 19), (1.05, 1008, 466, 16.4, 25), (1.05, 1008, 470, 16, 24))], creme, 10, par=True, dens=1.4)
# ---- cabeca com mandibula
LB = y_(202.5); EX = y_(193); Kr = rv.Cranio([rv.massa((0, y_(172), z_(990)), (37 * K, 35 * K, 32 * K, 36 * K, 38 * K), 2.3), rv.massa((0, EX, z_(957)), (21 * K, 14 * K, 15 * K, 21 * K, 36 * K), 2.7)], EX, LB, z_(976), ceu=3 * K, solda=7); OV, KO = [], 70 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 985; t.cor(RX); t.cor(RXE, t.n[..., 1] < -.6); q = f & (Y > 199.5) & (X > 944); t.cor(CR, q); d = X < 942; t.cor(TINTA, d & (np.hypot((a - 8.4 - .3 * (Y - 191)) / 2.5, (Y - 191) / 4.) < 1)); t.cor(LI, f & (Y < 165 - .75 * a) & (a > 3) & (a < 24)); olho_solto(t, OV, KO, '3cc896', '17121a', 'dff2e4'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 962)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1024, 1018, 1008, 996, 985, 975, 966, 958, 951, 945, 940.6, 938)], 3.6); m.pecas[-1]['P'][0] = p(0, 1026, 174); m.pecas[-1]['espelho'] = True
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); d = (t.u < .292) & (t.z < Kr.zl - 2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 10 * K) & (R.X(t.z) < 964)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (978, 971, 962, 953, 946, 940.4)], 2.2, fundo=6 * K); dente = dupla('fffaf0', 'd8c4a4')
def lado_(X): f = Kr.fatia(z_(X)); return f[np.argmin(abs(f[:, 1] - LB) + 9 * (f[:, 0] < .001)), 0] / K
for o, X, y0, y1, r in (('cabeca', 946, 200, 207.6, 2.6), ('cabeca', 958, 200, 205, 2.2), ('queixo', 951, 206, 196, 2.8)): a = lado_(X) - r * 1.4; m.tubo(o, [(*p(a, X, y0), r * K, r * K), (*p(a, X, (y0 + y1) / 2), r * .8 * K, r * .8 * K), (*p(a, X + .4, y1), 0, 0)], dente, 6, par=True, tampa=False)
mc('cabeca', [(6, 949, 164, 6), (17, 956, 153, 9), (34, 978, 140, 12), (51, 1008, 126, 10), (62, 1040, 109, 0)], lilas, .6)      # sobrancelha que vira orelha
mc('cabeca', [(38, 996, 148, 13), (54, 1016, 134, 10), (64, 1034, 116, 0)], roxo, .6); mc('cabeca', [(22, 975, 140, 9), (28, 984, 124, 6), (30, 992, 110, 0)], roxo, .6)
mc('cabeca', [(18, 957, 196, 6), (33, 962, 202, 9), (51, 980, 199, 10), (61, 997, 188, 7), (61, 1002, 170, 0)], creme, .95, True, 9, 3)
# ---- crista da testa e juba em pontas
mc('cabeca', [(0, 958, 152, 9), (0, 984, 133, 17), (0, 1014, 118, 20), (0, 1048, 103, 13), (0, 1086, 84, 0)], roxo, .9, False, 8)
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((144, 1022, 16, 14), (160, 1026, 38, 28), (184, 1038, 50, 38), (208, 1050, 50, 38), (226, 1056, 34, 26))], roxo, 14, livre=True, dens=1.3)
for q in ([(0, 1036, 146, 22), (0, 1076, 126, 15), (0, 1124, 118, 0)], [(0, 1046, 164, 27), (0, 1090, 152, 19), (0, 1138, 171, 0)], [(0, 1056, 188, 28), (0, 1096, 190, 19), (0, 1134, 220, 0)], [(0, 1070, 208, 24), (0, 1100, 224, 15), (0, 1119, 262, 0)]): mc('crista', q, roxo, .8, False)
for q in ([(20, 1036, 156, 20), (34, 1070, 146, 14), (40, 1104, 142, 0)], [(32, 1048, 184, 22), (46, 1082, 184, 15), (48, 1112, 202, 0)]): mc('crista', q, roxo, .6)
for q in ([(30, 992, 166, 15), (60, 1018, 152, 13), (86, 1048, 148, 0)], [(32, 998, 184, 16), (64, 1026, 174, 14), (95, 1062, 170, 0)], [(34, 1004, 198, 15), (62, 1026, 198, 12), (82, 1050, 206, 0)], [(28, 992, 204, 12), (46, 1000, 216, 9), (58, 1010, 232, 0)], [(22, 988, 208, 11), (32, 988, 224, 9), (34, 992, 246, 0)]): mc('cabeca', q, lilas, .55)
# ---- rabo trancado com bandeirola
BR = SV([(0, 1084, 322), (0, 1108, 332), (0, 1136, 329), (0, 1160, 312), (0, 1169, 282), (0, 1168, 250), (0, 1172, 226)], 3); M.tranca('cauda1', BR, 9, (roxo, dupla('6a5e70', '473f4a')), 11); M.no('cauda2', (0, 1176, 218), uni(V(0, .9, -.4)), 11, roxo, False, 3)
def ban(t): t.cor(VM); t.cor(VME, t.c > .72); return t.img
ch = lambda A, B, d=0: [tuple(np.array(A) * (1 - c) + np.array(B) * c + np.array((0, -d, 0)) * (1 - abs(2 * c - 1))) for c in (0, .25, .5, .75, 1)]
chapa(m, 'cauda2', [[p(*q) for q in l] for l in (ch((-4, 1176, 209), (5, 1189, 218)), ch((-10, 1193, 183), (10, 1212, 214)), ch((-16, 1216, 166), (18, 1230, 213), 1), ch((-24, 1248, 156), (26, 1249, 216), 26))], 4 * K, ban, (.7, .3, .5), False, 2.4)
# ---- movimento
anima_bipede(m, repouso(m), 'garra', 'joelho', passo=24, pesado=.3, mexe={'crista': (1.5, 0, 1.5), 'cauda1': (2, 6, 0), 'cauda2': (4, 9, 0)}, tempos=dict(espera=2.7, andar=1.05, ataque=1.25))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 21 * K, y_(170), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.75, .3, 1))
MED = rv.medidas('torvargojovem', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(14 * K, 4), fim=round(z_(962), 4), k=.14, teto=round(LB + 3 * K, 4), pintada=0), iris=[[140, 238, 196], [60, 200, 150], [24, 114, 84]], longe=6.); MED['olho'] = plano(OV, 18)
CARAS = rv.caras(dict(abre=1.4, bravo=1.2, pupila=.7, boca=0, sorriso=0), feliz=dict(boca=.5), animado=dict(boca=.9, bravo=.3), bravo=dict(boca=1.2, bravo=1.5), assustado=dict(abre=1.8, boca=.5, bravo=0), dormindo=dict(arco=.3), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
