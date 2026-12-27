"""366 Preguica do cacau, crianca: filhote de cabeca grande e topete em labareda, mascara creme em coracao, olhos enormes, orelhas de folha, garras compridas, duas folhas verdes nas costas presas por um cordao dourado com argolas e rabiola de duas folhas creme. A arte colorida mostra a boca aberta: tem queixo.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=745)."""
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
from preguica import Peles, Casca, Rosto, cor_folha, SV
import rosto_vivo as rv
_VI, _CR, _VE, _OU, _NO = ('8e3652', '60203a'), ('fce2ba', 'dab48a'), ('acb82e', '7e8a20'), ('efc030', 'b08a1a'), ('8e4030', '602620')
vinho, creme, ouro, corda = (dupla(*c) for c in (_VI, _CR, _OU, _NO)); VI, VIE, CR, CRE, TINTA, BOCA, LING = map(c1, (*_VI, *_CR, '1c0c0e', '6a2030', 'f0808c'))
R = Regua(0.0031, 1040, 453); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Preguica do cacau crianca', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
quadrupede(m, p(0, 1110, 348), p(0, 1060, 336), p(0, 1010, 300), p(52, 1026, 312), p(68, 990, 362), p(74, 948, 404), p(60, 1112, 366), p(74, 1114, 400), p(76, 1112, 430)); m.osso('orelha', 'cabeca', p(66, 982, 232), True); m.osso('asa', 'tronco', p(26, 1066, 272), True); m.osso('cauda1', 'quadril', p(0, 1168, 348))
# ---- corpo
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VI); t.cor(VIE, t.n[..., 1] < -.55); q = (X < 1100) & (Y > 366 - .75 * (1030 - X).clip(0) ) & (a < 38); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.6)); return t.img
corpo(m, R, [(1172, 352, 1172, 352, 0), (1156, 318, 1156, 398, 46 * K), (1118, 290, 1118, 408, 62 * K), (1076, 276, 1076, 406, 64 * K), (1040, 274, 1038, 398, 57 * K), (1012, 288, 1008, 384, 46 * K), (992, 330, 992, 330, 0)], (2.2, 3.4), (90, 91), pele, 1.7)
def perna_(t): t.cor(VI); t.cor(VIE, t.n[..., 0] * np.sign(t.x) < -.5); return t.img
membro = lambda os_, L, J: perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, perna_, 1.5, 12)
def patao(osso, a, X0, X1, topo, w, base, cor, n=3):
    H = (0, 1, 0); L = X0 - X1; h = base - topo; q = lambda a, f, y: p(a, X0 - L * f, base - y); m.tubo(osso, [(*q(a, 0, h * .46), w * .68 * K, h * .44 * K), (*q(a, .26, h * .53), w * .95 * K, h * .53 * K), (*q(a, .54, h * .50), w * K, h * .50 * K), (*q(a, .76, h * .40), w * .9 * K, h * .38 * K)], cor, 14, H, True)
membro(('braco', 'antebraco', 'mao'), [(44, 1032, 296, 22, 32), (57, 1020, 326, 28, 37), (66, 998, 358, 29.5, 37), (72, 970, 386, 30, 36), (74, 952, 408, 29, 33), (74, 946, 428, 25, 29)], (352, 400))
membro(('coxa', 'canela', 'pe'), [(52, 1112, 342, 24, 36), (67, 1114, 372, 31, 40), (74, 1114, 402, 29, 35), (76, 1112, 428, 26, 30)], (396, 426))
elip(m, 'mao', p(74, 940, 420), (30 * K, 20 * K, 26 * K), vinho, True, 11); P.garras('mao', (52, 74, 96), 926, 398, 453, 11, creme, 15, .06)
H_ = (0, 1, 0); m.tubo('pe', [(*p(77, 1134, 440), 22 * K, 11 * K), (*p(77, 1116, 438), 27 * K, 14.6 * K), (*p(77, 1092, 439), 28 * K, 14 * K), (*p(77, 1072, 442), 22 * K, 10 * K)], creme, 12, H_, True)
for d in (-1, 0, 1): elip(m, 'pe', p(77 + d * 16, 1071 + 3 * abs(d), 441.5), (10.4 * K, 11 * K, 11 * K), creme, True, 8)
for o, q in (('braco', [(76, 1026, 326, 14), (86, 1034, 350, 10), (82, 1034, 374, 0)]), ('antebraco', [(84, 994, 360, 14), (92, 1000, 382, 10), (88, 1006, 404, 0)]), ('braco', [(46, 1040, 336, 14), (50, 1052, 358, 9), (50, 1050, 380, 0)])): P.mc(o, q, vinho)
for q in ([(0, 984, 318, 20), (0, 976, 336, 14), (0, 984, 358, 0)], [(16, 984, 314, 15), (21, 978, 330, 11), (20, 984, 350, 0)], [(30, 990, 310, 14), (35, 986, 324, 9), (34, 992, 342, 0)]): P.mc('tronco', q, creme)
# ---- duas folhas de cada lado e o cordao dourado
fv = cor_folha(*_VE, '8c9824', 'c4ce46')
P.folha('asa', [(56, 1044, 282, 8), (82, 1060, 308, 28), (98, 1088, 344, 27), (102, 1120, 372, 12), (102, 1140, 384, 0)], (.92, .40, -.05), fv, 3.2, 8, True); P.folha('asa', [(12, 1066, 268, 8), (38, 1090, 284, 34), (72, 1120, 318, 38), (96, 1148, 358, 20), (108, 1170, 394, 0)], (.62, .70, -.34), fv, 3.2, 8, True)
P.fio('tronco', [(62, 1022, 300), (68, 1038, 280), (54, 1054, 266), (26, 1064, 259), (0, 1067, 257)], 5.4, ouro); P.fio('tronco', [(0, 1067, 257), (0, 1104, 266), (0, 1140, 292), (0, 1166, 336)], 5.4, ouro, False)
def argola(o, c, e, r, par):
    w = uni(V(*e)); C = V(*p(*c)); u = uni(np.cross(w, V(.3, .2, 1))); v = np.cross(w, u); Q = np.array([C + (u * np.cos(g) + v * np.sin(g)) * r * K for g in np.linspace(0, 2 * np.pi, 13)]); T = np.gradient(Q, axis=0); T[0] = T[-1] = Q[1] - Q[-2]; T = uni(T); m.tubo(o, [(*q, 4.4 * K, 4.4 * K) for q in Q], ouro, 6, tuple(w), par, .8, livre=not par, tang=T, corte=[uni(np.cross(t, w)) for t in T], tampa=False)
argola('tronco', (60, 1048, 271), (.6, .5, -.6), 8.4, True); argola('tronco', (24, 1064, 259), (1, .2, -.2), 8.4, True); argola('tronco', (0, 1156, 316), (0, -.8, -.6), 8.4, False)
P.rabiola('cauda1', 1170, 346, ((1214, 286), (1244, 332)), 17, corda, _CR, 11, (7, -3))
# ---- cabeca
C = Rosto(P, [((0, 246, 986), (72, 62, 63, 66, 74), 2.15), ((0, 270, 932), (36, 18, 40, 30, 38), 2.1)], 975., 870., ([905, 960], [272, 250]), (284, 19, 17)); OV, KO = [], 176 * K
MS = [(-1, 268), (7, 266), (13, 246), (23, 226), (38, 215), (54, 217), (66, 229), (71, 250), (66, 272), (71, 288), (58, 300), (40, 311), (-1, 330)]
def cara(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 990; t.cor(VI); t.cor(VIE, X > 1034); q = f & poli(a, Y, MS); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.80)); olho_solto(t, OV, KO, '4a2418', '1c0c0e'); C.boca(t, X, Y, a, 945, TINTA, BOCA, LING); return t.img
C.pele((1060, 1054, 1042, 1026, 1008, 990, 973, 957, 943, 931, 921, 913, 907, 903, 900.6), cara, 2.6); m.osso('queixo', 'cabeca', p(0, 936, 238)); C.tampa(lambda t: t.cor(CR).img); C.presa(14.4, 13, 3.8)
elip(m, 'cabeca', p(0, 900.8, 266), (6.4 * K, 4.2 * K, 4 * K), lambda t: t.cor(TINTA).img, False, 10)
for q in ([(0, 948, 207, 15), (0, 928, 195, 13), (0, 934, 176, 0)], [(0, 936, 206, 24), (0, 946, 178, 19), (0, 974, 150, 0)], [(0, 966, 200, 32), (0, 990, 170, 25), (0, 1034, 146, 0)], [(0, 1004, 206, 36), (0, 1040, 184, 26), (0, 1080, 190, 0)], [(0, 1026, 236, 34), (0, 1060, 224, 24), (0, 1084, 242, 0)], [(0, 1034, 262, 28), (0, 1056, 264, 18), (0, 1074, 284, 0)]): P.mc('cabeca', q, vinho, .8, 8)
for q in ([(24, 954, 214, 17), (30, 948, 192, 12), (36, 962, 170, 0)], [(34, 972, 200, 20), (46, 992, 184, 15), (56, 1022, 174, 0)], [(46, 1010, 216, 20), (60, 1036, 208, 14), (68, 1062, 216, 0)], [(44, 1026, 250, 22), (56, 1050, 256, 15), (58, 1068, 276, 0)]): P.mc('cabeca', q, vinho, .7)
for q in ([(58, 972, 272, 18), (76, 976, 280, 12), (92, 984, 280, 0)], [(54, 970, 288, 17), (70, 974, 298, 11), (82, 982, 304, 0)], [(60, 1000, 284, 20), (74, 1008, 296, 13), (82, 1018, 312, 0)]): P.tufo('cabeca', q, vinho)
P.orelha('orelha', [(60, 972, 214), (80, 990, 208), (100, 1014, 220), (118, 1046, 242)], [(68, 978, 252), (86, 992, 266), (104, 1016, 262), (118, 1047, 243)], *_VE, '6a7420', 9, (.35, .2, 1), miolo=(.36, .82))
# ---- movimento
anima_quadrupede(m, 20, nuca=.4, bote='garra', queda='barriga', marcha='passo', deitado={'quadril': (4, 0, 0), **par('braco', -18, 0, 18), **par('antebraco', -8), **par('mao', -44), **par('coxa', 66, 0, 22), **par('canela', 4), **par('pe', -60), 'cabeca': (6, 12, 6)}, mexe={'orelha': (3, 0, 4), 'cauda1': (4, 7, 0), 'asa': (0, 0, 2)}, extra=dict(ataque=lambda f: par('asa', 0, -6 * np.sin(np.pi * f), 24 * np.sin(np.pi * f)), vitoria=lambda f: par('asa', 0, -4, 16 + 8 * S(f, 2)), dano=lambda f: par('orelha', 0, 0, -24 * np.sin(np.pi * f)), queda=lambda f: par('orelha', 0, 0, -26 * min(1, max(0, (f - .3) / .25)))), tempos=dict(espera=2.6, andar=1.))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 39 * K, y_(253), 10 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .5, 1))
MED = rv.medidas('preguicaCrianca', OV[0], OV[1], KO, dict(y=round(y_(284), 4), z=round(z_(899), 4), l=round(17 * K, 4), fim=round(z_(880), 4), k=.10, teto=round(y_(278), 4), pintada=0), iris=[[104, 56, 38], [60, 30, 22], [32, 14, 12]], longe=4.4); MED['olho'] = plano(OV, 16)
CARAS = rv.caras(dict(abre=1.8, bravo=1.05, pupila=1.3, boca=1., sorriso=0), feliz=dict(boca=1., sorriso=0), animado=dict(boca=1., sorriso=0, bravo=0), bravo=dict(boca=.6, bravo=1.2, sorriso=0), piscadinha=dict(boca=.7, sorriso=0), triste=dict(boca=0, bravo=0), dormindo=dict(boca=0, arco=.4), desconfiado=dict(boca=0), assustado=dict(boca=.6, pupila=.7, bravo=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
