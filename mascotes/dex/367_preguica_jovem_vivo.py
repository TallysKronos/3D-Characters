"""367 Preguica do cacau, jovem: preguica quase de pe, bracos ate o chao com tres garras longas, juba creme, orelhas de folha caidas, casca de cacau aberta em duas metades nas costas (verde na direita, amarela na esquerda) que abrem como capuz no ataque e na vitoria, e rabiola de duas folhas creme no no de corda. A arte mostra a boca aberta: tem queixo.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=716)."""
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
_VI, _CR, _VE, _AM, _NO = ('863a44', '582632'), ('fce4be', 'dcb68c'), ('949e2c', '687020'), ('e6a428', 'b0761a'), ('8c4032', '5e2822')
vinho, creme, corda = (dupla(*c) for c in (_VI, _CR, _NO)); VI, VIE, CR, CRE, TINTA, BOCA, LING = map(c1, (*_VI, *_CR, '1c0c0e', '6a2030', 'f0808c'))
R = Regua(0.0042, 1010, 476); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Preguica do cacau jovem', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
quadrupede(m, p(0, 1050, 332), p(0, 1010, 280), p(0, 978, 206), p(58, 986, 244), p(96, 956, 318), p(109, 926, 396), p(36, 1052, 344), p(47, 1040, 400), p(48, 1049, 442)); m.osso('orelha', 'cabeca', p(30, 956, 134), True); m.osso('asa', 'tronco', p(8, 1050, 176), True); m.osso('cauda1', 'quadril', p(0, 1118, 306))
# ---- corpo quase em pe: fatias do quadril para o pescoco (costas, frente)
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VI); t.cor(VIE, (t.n[..., 1] < -.6)); q = (t.n[..., 2] > .1) & (a < np.interp(Y, [230, 290, 330, 372], [24, 20, 26, 12])); t.cor(CR, q); t.cor(CRE, q & (Y > 352)); return t.img
corpo(m, R, [(1050, 392, 1050, 392, 0), (1094, 366, 1010, 374, 44 * K), (1100, 328, 996, 336, 54 * K), (1082, 284, 984, 300, 56 * K), (1056, 242, 972, 268, 56 * K), (1028, 212, 960, 240, 48 * K), (1002, 192, 958, 212, 33 * K), (978, 184, 978, 184, 0)], (2.2, 3.6), (90, 91), pele, 1.5)
def perna_(t): t.cor(VI); t.cor(VIE, t.n[..., 0] * np.sign(t.x) < -.5); return t.img
membro = lambda os_, L, J: perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, perna_, 1.5, 12)
def patao(osso, a, X0, X1, topo, w, base, cor, n=3):
    H = (0, 1, 0); L = X0 - X1; h = base - topo; q = lambda a, f, y: p(a, X0 - L * f, base - y); m.tubo(osso, [(*q(a, 0, h * .46), w * .68 * K, h * .44 * K), (*q(a, .26, h * .53), w * .95 * K, h * .53 * K), (*q(a, .54, h * .50), w * K, h * .50 * K), (*q(a, .76, h * .40), w * .9 * K, h * .38 * K)], cor, 14, H, True)
membro(('braco', 'antebraco', 'mao'), [(46, 994, 228, 24, 28), (68, 986, 256, 31, 34), (86, 970, 294, 34, 37), (100, 948, 338, 37, 39), (107, 932, 374, 35, 37), (109, 925, 402, 28, 30), (109, 923, 418, 21, 23)], (320, 396))
membro(('coxa', 'canela', 'pe'), [(28, 1056, 322, 26, 40), (41, 1050, 356, 35, 50), (46, 1042, 388, 33, 45), (47, 1040, 414, 28, 35), (48, 1048, 440, 27, 30), (48, 1050, 458, 27, 28)], (400, 442))
elip(m, 'mao', p(109, 920, 412), (26 * K, 17 * K, 24 * K), creme, True, 11); P.garras('mao', (92, 109, 126), 914, 398, 476, 10, creme, 16, .10)
patao('pe', 48, 1078, 988, 444, 28, 476, creme)
for d in (-1, 0, 1): elip(m, 'pe', p(48 + d * 17, 1000 + 3 * abs(d), 462.5), (11 * K, 13.4 * K, 20 * K), creme, True, 8)
for o, q in (('braco', [(100, 976, 292, 16), (114, 974, 318, 11), (118, 980, 344, 0)]), ('braco', [(78, 1000, 290, 15), (84, 1014, 316, 10), (80, 1010, 344, 0)]), ('antebraco', [(122, 948, 336, 16), (136, 946, 362, 11), (136, 950, 388, 0)]), ('antebraco', [(98, 968, 350, 16), (100, 982, 376, 11), (98, 974, 402, 0)]), ('antebraco', [(118, 936, 366, 14), (130, 936, 388, 9), (128, 940, 410, 0)]), ('antebraco', [(80, 942, 346, 14), (72, 944, 370, 9), (74, 946, 396, 0)]), ('coxa', [(64, 1064, 352, 17), (74, 1072, 378, 11), (68, 1078, 404, 0)]), ('coxa', [(40, 1086, 340, 16), (46, 1096, 362, 10), (44, 1092, 386, 0)]), ('canela', [(66, 1054, 410, 12), (76, 1056, 430, 8), (74, 1060, 448, 0)])): P.mc(o, q, vinho)
for q in ([(0, 950, 224, 24), (0, 942, 252, 17), (0, 954, 286, 0)], [(18, 952, 220, 18), (24, 946, 242, 13), (24, 954, 264, 0)], [(32, 960, 216, 16), (40, 956, 234, 11), (42, 964, 252, 0)], [(10, 948, 236, 16), (13, 942, 256, 11), (12, 952, 276, 0)]): P.mc('tronco', q, creme)
# ---- casca em duas metades de cores diferentes
CA = Casca(P, [(978, 120), (1010, 119), (1054, 142), (1094, 178), (1122, 226), (1132, 278), (1124, 304)], [(58, 964, 214), (98, 984, 236), (126, 1016, 264), (133, 1054, 286), (112, 1090, 302), (62, 1114, 309), (6, 1126, 308)]); U = np.linspace(0, 1, 15); TH = [0, 13, 26, 39, 51, 62, 72, 81, 90]
for s, o, (c, e), li, fu in ((1, 'asa_E', _AM, 'c4861e', '8a5a18'), (-1, 'asa_D', _VE, '7a8424', '4e561a')):
    def pano(t, c=c1(c), e=c1(e), li=c1(li)): t.cor(c); t.cor(e, (t.r > .80) | (t.c > .86)); [t.cor(li, abs(t.r - q - .05 * np.sin(t.c * 3)) < .012) for q in (.24, .46, .66)]; return t.img
    G = [[V(*CA.ponto(u, g)) * V(s, 1, 1) for u in U] for g in TH]; H = chapa(m, o, G, 4 * K, pano, (0, 1, 0), False, 1.5); forro(m, o, H, (0, 1, 0), 5.6 * K, dupla(fu, fu), False)
    P.fio(o, [V(*CA.ponto(u, 91, 1)) * V(s, 1, 1) for u in U], 6.4, dupla(c, e), False, 8, None); P.fio(o, [V(*CA.ponto(u, 4, 3)) * V(s, 1, 1) for u in U], 5.2, dupla(c, e), False, 7, None)
P.rabiola('cauda1', 1130, 312, ((1206, 270), (1172, 392)), 24, corda, _CR, 13, (8, 2))
# ---- cabeca
C = Rosto(P, [((0, 172, 952), (49, 44, 42, 38, 44), 2.15), ((0, 188, 929), (24, 13, 27, 22, 30), 2.1)], 945., 885., ([908, 940], [188, 176]), (193, 15.5, 17)); OV, KO = [], 112 * K
MS = [(-1, 180), (6, 178), (10, 164), (18, 152), (30, 148), (41, 156), (46, 172), (41, 188), (47, 198), (38, 210), (28, 216), (-1, 240)]
def cara(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 956; t.cor(VI); t.cor(VIE, X > 978); q = f & poli(a, Y, MS); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.80)); olho_solto(t, OV, KO, '4a2418', '1c0c0e'); C.boca(t, X, Y, a, 935, TINTA, BOCA, LING); return t.img
C.pele((996, 992, 984, 974, 963, 953, 944, 936, 928, 921, 916, 912, 909, 907.2, 905.6), cara, 3.); m.osso('queixo', 'cabeca', p(0, 932, 160)); C.tampa(lambda t: t.cor(CR).img); C.presa(11.4, 11, 3.2)
elip(m, 'cabeca', p(0, 907, 180), (6 * K, 4 * K, 3.8 * K), lambda t: t.cor(TINTA).img, False, 10)
for q in ([(0, 942, 142, 11), (0, 930, 124, 8), (0, 934, 106, 0)], [(8, 944, 140, 10), (13, 936, 122, 7), (20, 944, 108, 0)], [(0, 942, 134, 14), (0, 954, 116, 11), (0, 980, 102, 0)], [(0, 966, 142, 18), (0, 986, 130, 13), (0, 1008, 134, 0)]): P.mc('cabeca', q, vinho, .6)
for q, f in (([(38, 946, 178, 13), (50, 950, 182, 9), (61, 958, 180, 0)], vinho), ([(36, 944, 190, 13), (48, 948, 198, 9), (57, 956, 202, 0)], vinho), ([(26, 938, 202, 12), (38, 944, 210, 8), (47, 952, 216, 0)], creme), ([(38, 962, 194, 16), (50, 970, 206, 11), (56, 978, 220, 0)], vinho)): P.tufo('cabeca', q, f)
P.orelha('orelha', [(16, 944, 130), (40, 950, 113), (66, 962, 115), (88, 978, 136), (104, 994, 164)], [(42, 954, 158), (54, 962, 172), (70, 972, 178), (88, 984, 174), (104, 995, 165)], *_VE, '5a6220', 8, (.2, .3, 1), miolo=(.40, .86))
P.orelha('orelha', [(50, 966, 148), (70, 980, 160), (84, 994, 188), (84, 1008, 232)], [(48, 976, 184), (58, 988, 204), (70, 1000, 222), (84, 1009, 233)], *_VE, '5a6220', 4, (.8, .1, .5), miolo=(.5, .9))
# ---- movimento: abre o capuz e rasga com as garras
ab = lambda k: par('asa', -6 * k, -14 * k, 34 * k)
anima_quadrupede(m, 15, nuca=.35, bote='garra', queda='barriga', marcha='passo', deitado={'quadril': (58, 0, 0), **par('braco', -106, 0, 14), **par('antebraco', -6), **par('mao', -10), **par('coxa', 18, 0, 16), **par('canela', 4), **par('pe', -62), 'tronco': (4, 0, 0), 'cabeca': (-46, 8, 4)}, mexe={'orelha': (3, 0, 3), 'cauda1': (4, 7, 0), 'asa': (0, 0, 1.4)}, extra=dict(ataque=lambda f: ab(float(np.interp(f, [0, .24, .42, .6, 1], [0, .7, 1.4, .8, 0]))), vitoria=lambda f: ab(1.1 + .4 * S(f, 2))), tempos=dict(espera=2.8, andar=1.2, ataque=1.25))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 25 * K, y_(170), 7 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .5, 1))
MED = rv.medidas('preguicaJovem', OV[0], OV[1], KO, dict(y=round(y_(193), 4), z=round(z_(906), 4), l=round(15.5 * K, 4), fim=round(z_(888), 4), k=.10, teto=round(y_(187), 4), pintada=0), iris=[[112, 60, 38], [66, 34, 24], [34, 16, 12]], longe=5.); MED['olho'] = plano(OV, 6)
CARAS = rv.caras(dict(abre=1.8, bravo=.1, pupila=1.2, boca=1., sorriso=0), feliz=dict(boca=1., sorriso=0), animado=dict(boca=1., sorriso=0), bravo=dict(boca=.6, bravo=1.2, sorriso=0), piscadinha=dict(boca=.7, sorriso=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.4), desconfiado=dict(boca=0), assustado=dict(boca=.6, pupila=.6))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
