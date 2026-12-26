"""191 Seraf Seda, adulta: guardia esguia de mascara de aranha com olhos vermelhos, aureola de bambu em estrela, cabelo longo, placa creme com ampulheta, saiote de pontas, grevas, botas de salto, dois pares de asas de pipa e tranca vermelha; boca so em traco, sem cavidade.
Medidas lidas na ficha com regua (perfil para a direita; frente com centro em X=337)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from alado_vivo import *
from chas_vivo import tronco_, cranio
from dragao_pipa import rente_
from canino_vivo import ReguaD
from guerreiro_vivo import dedos
from corpos import *
from general_vivo import borda, gola
from guerreiro_vivo import dedos
from potro import mecha
from lynx import saia_segue
_NG, _CR, _VM, _OU, _PR, _PE, _CB = ('423846', '2a222e'), ('fbeedd', 'd9c6b4'), ('d8203c', '8c1230'), ('e4a432', 'a46c1a'), ('d8d6de', 'a49eac'), ('f4c8ac', 'cc9078'), ('2e2732', '1c1620')
negro, creme, verm, ouro, prata, cab = (dupla(*c) for c in (_NG, _CR, _VM, _OU, _PR, _CB)); NG, NGE, CR, CRE, VM, VME, OU, OUE, PR, PRE, PE, PEE, CB, CBE, TINTA = map(c1, (*_NG, *_CR, *_VM, *_OU, *_PR, *_PE, *_CB, '120c16'))
R = ReguaD(.0014, 905, 819); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Seraf Seda', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 905, 400), p(0, 905, 335), p(0, 903, 195), p(60, 893, 238), p(94, 878, 335), p(130, 908, 430), p(38, 905, 410), p(72, 905, 575), p(98, 895, 748))
m.osso('asa1', 'tronco', p(58, 860, 222), True); m.osso('asa2', 'quadril', p(34, 868, 362), True); m.osso('saia', 'quadril', p(40, 905, 362), True); m.osso('aba', 'quadril', p(0, 936, 362)); m.osso('cabelo', 'cabeca', p(0, 862, 140)); m.osso('aureola', 'cabeca', p(0, 875, 100))
# ---- corpo
TR = [(472, 905, 905, 0), (455, 876, 930, 24), (425, 868, 941, 44), (395, 866, 946, 46), (365, 874, 946, 39), (335, 884, 940, 31), (310, 884, 946, 33), (285, 878, 957, 43), (262, 876, 961, 50), (245, 877, 952, 51), (228, 880, 938, 45), (213, 886, 926, 24), (203, 892, 919, 15.5), (180, 892, 917, 14)]; fr = rente_(TR, 1)
def corpo_(t):
    Y, a, X = R.Y(t.y), abs(t.x) / K, R.X(t.z); t.cor(NG); t.cor(NGE, (t.n[..., 1] < -.3) | (a > 25) & (Y > 300) | (X < 890)); f = X > 905; t.cor(PR, f & (abs(a - 1) < 2) & ((Y < 222) | (Y > 330) & (Y < 352))); t.cor(PR, (Y > 203) & (Y < 208)); return t.img
tronco_(m, R, TR, (400, 345), corpo_, 1.8)
def placa(t):
    a, Y = abs(t.x) / K, R.Y(t.y); t.cor(CR); t.cor(CRE, Y > 298 - .5 * a); h = abs(Y - 268); t.cor(VM, (h < 16) & (a < 3 + .46 * h)); t.cor(NG, t.beira < 1.4 * K); return t.img
W = lambda Y: np.interp(Y, [228, 266, 330], [2, 31, 1.]); chapa(m, 'tronco', [[p(a * W(Y), fr(a * W(Y), Y, 6), Y) for a in np.linspace(-1, 1, 9)] for Y in np.linspace(229, 329, 9)], 3 * K, placa, (0, 0, 1), False, 2.6)
hs = lambda P, r, c, o='tronco', par=True: friso(m, o, [V(*q) for q in P], r * K, c, par, 6)
hs([p(2, fr(2, 224, 8), 224), p(17, fr(17, 240, 8), 240), p(32, fr(32, 256, 8), 256), p(41, fr(41, 270, 7), 270), p(48, 916, 292)], 3, ouro); no(m, 'tronco', p(32, fr(32, 256, 9), 256), 6.5 * K, verm, (.7, -.7, 0), True, 8); no(m, 'tronco', p(0, fr(0, 224, 9), 224), 7 * K, verm, (1, 0, 0), False, 8)
hs([p(50, 912, 296), p(36, fr(36, 306, 5), 306), p(18, fr(18, 320, 5), 320), p(0, fr(0, 336, 5), 336)], 3.4, prata); hs([p(0, fr(0, Y, 4), Y) for Y in (334, 346, 358)], 2.4, prata, par=False)
gola(m, p, K, 905, 1, [(205, 17, 16, 0), (215, 19, 19, 3), (224, 27, 25, 8)], borda(*_NG, *_PR, .16), esp=3)
# ---- ombreiras em tres laminas, bracos, bracadeira de teia
for L, c in (([(44, 893, 222, 17), (74, 893, 228, 25), (104, 890, 256, 0)], folha_(*_PR)), ([(56, 893, 236, 17), (82, 891, 250, 23), (101, 886, 280, 0)], folha_(*_NG, *_PR, .18)), ([(60, 893, 252, 14), (79, 890, 268, 19), (90, 885, 298, 0)], folha_(*_PR))): petala(m, p, K, 'braco', L, c, (.6, 1, 0), True, 4, 7, 1.6)
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((48, 893, 232, 14, 17), (64, 893, 247, 15, 17), (80, 888, 285, 13, 14.5), (92, 880, 322, 11.5, 13), (99, 880, 345, 12, 13), (113, 892, 385, 11.5, 12.5), (126, 904, 420, 8.5, 9.5), (131, 910, 436, 8, 9))], (336, 430), negro, 1.6, 12)
def teia(t):
    t.cor(CR); t.cor(CRE, t.c > .62); u = abs(((t.c * 6) % 1) - .5); t.cor(NG, u > .46); t.cor(NG, abs(((t.r * 3 + .35 * (u * 2) ** 2) % 1) - .5) < .045); t.cor(PR, (t.r < .07) | (t.r > .94)); t.cor(NGE, t.c > .995); return t.img
cano(m, p, K, 'antebraco', (94, 879, 334), (130, 908, 430), ((.06, 20, 14), (.34, 18, 2), (.90, 12, 0)), (-172, 172), 3.4, teia, 13, 2.2); aneis(m, 'braco', [p(88, 883, 311), p(91, 881, 320), p(94, 880, 329)], 1, 16.5 * K, verm); aneis(m, 'antebraco', [p(125, 903, 417), p(128, 906, 425), p(131, 909, 433)], 1, 12.5 * K, verm); dedos(m, p(133, 912, 441), K, .92, 1, negro, negro, None, True)
# ---- cinto e saiote de pontas
CI = lambda d, k=1.: [p(0, 951 * k + 905 * (1 - k), 364 + d), p(18, 946, 356 + d), p(36, 928, 351 + d), p(43, 905, 350 + d), p(36, 878, 351 + d), p(18, 866, 353 + d), p(0, 863, 354 + d)]
hs(CI(0), 5.4, verm, 'quadril'); no(m, 'quadril', p(0, 953, 366), 8 * K, verm, (0, 1, 0), False, 8)
sa = folha_(*_NG, *_CR, .17); sb = folha_(*_NG, *_PR, .17)
petala(m, p, K, 'aba', [(0, 940, 362, 15), (0, 958, 412, 25), (0, 962, 466, 0)], sa, (0, .1, 1), False, 4, 7, 2.)
for L, o in (([(30, 930, 358, 18), (56, 948, 410, 27), (76, 956, 466, 0)], (.5, .1, 1)), ([(42, 904, 356, 20), (78, 908, 414, 30), (100, 904, 468, 0)], (1, .1, 0)), ([(32, 878, 356, 20), (58, 860, 414, 30), (78, 850, 466, 0)], (.6, .1, -1))): petala(m, p, K, 'saia', L, sa, o, True, 4, 7, 2.)
petala(m, p, K, 'quadril', [(12, 866, 356, 16), (20, 850, 406, 25), (24, 846, 452, 0)], sb, (.1, .1, -1), True, 4, 7, 1.6)
# ---- pernas, joelheira, greva e bota de salto
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((33, 905, 420, 28, 34), (43, 906, 462, 28, 32), (52, 906, 505, 23, 28), (61, 906, 548, 18, 22), (70, 905, 580, 16, 19), (79, 900, 625, 18, 22), (86, 897, 670, 15.5, 18), (93, 896, 715, 11.5, 13.5), (98, 896, 748, 10.5, 12.5), (99, 896, 768, 11, 13))], (578, 750), lambda t: (t.cor(NG), t.cor(NGE, volta(t, 235) > .45), t.img)[-1], 1.6, 13)
def grv(t): a = abs(t.c - .5); t.cor(NG); t.cor(NGE, t.c > .66); t.cor(PR, (t.r < .05) | (t.r > .955) | (abs(a - .02 - .55 * np.clip(.42 - t.r, 0, 1)) < .018)); t.cor(CR, a / .055 + abs(t.r - .20) / .085 < 1); t.cor(NGE, t.c > .995); return t.img
meia(m, p, K, 'canela', [(71, 905, 590, 22, 20), (77, 901, 618, 25, 4), (84, 898, 655, 23, 0), (92, 896, 706, 16, 0), (98, 896, 742, 15, -8)], (-172, 172), 3.6, grv, 15, 2.)
petala(m, p, K, 'canela', [(60, 930, 522, 1), (64, 934, 552, 17), (70, 930, 590, 0)], folha_(*_NG, *_PR, .2), (.2, .1, 1), True, 4, 8, 2.)
X_ = lambda x: 878 + (818 - x) * .775
def sap(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(NG); t.cor(NGE, t.n[..., 1] < .05); t.cor(PR, (abs(X - 938 - .3 * (Y - 795)) < 3) | (Y > 813)); return t.img
m.tubo('pe', [(*p(103, X_(X), 819 - (950 - Y) * .92), w * K * .92, h * K * .92) for X, Y, w, h in ((818, 896, 6, 8), (808, 894, 13, 16), (790, 898, 17, 23), (768, 912, 18, 24), (742, 927, 21, 19), (716, 938, 21, 12), (700, 944, 13, 6), (692, 947, 4, 3))], sap, 12, (0, 1, 0), True, 2.); m.tubo('pe', [(*p(103, 887, 775), 11 * K, 12 * K), (*p(103, 889, 819), 8.5 * K, 9 * K)], negro, 8, (0, 0, 1), True)
# ---- cabeca: rosto humano embaixo, mascara de aranha em cima
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CB); pele = (X > 903) & (Y > np.interp(a, [0, 8, 20, 32, 42], [156, 152, 153, 160, 166])); t.cor(PE, pele); t.cor(PEE, pele & ((t.n[..., 1] < -.62) | (Y < np.interp(a, [0, 8, 20, 32, 42], [156, 152, 153, 160, 166]) + 3)))
    ma = ~pele & (Y < 164) & (X > 868); t.cor(NG, ma); t.cor(NGE, ma & (Y > 141) & (a < 45)); t.cor(CR, ma & (X > 890) & (abs(Y - (126 - .95 * a)) < 3.6 * np.clip(1.15 - a / 27, 0, 1)) & (a < 27))
    for cx, cy, g in ((917, 117, -.35), (913, 133, -.10)):
        u, v = X - cx, Y - cy; v = v - g * u; e = (a > 27) & ((u / 9.5) ** 2 + (v / 4.4) ** 2 < 1); t.cor(TINTA, e); t.cor(VM, (a > 27) & ((u / 7.6) ** 2 + (v / 2.9) ** 2 < 1))
    q = (X > 925); t.cor(c1('c8606c'), q & (abs(Y - 172 + .02 * a * a) < 1.5) & (a < 6.5)); t.cor(c1('8c3040'), q & (abs(Y - 171.6 + .03 * a * a) < .5) & (a < 7)); t.cor(PEE, q & (abs(Y - 176) < .5) & (a < 3)); return t.img
cranio(m, R, [(94, 902, 902, 0), (97, 878, 922, 22), (106, 866, 936, 34), (120, 862, 945, 41), (135, 863, 949, 43.5), (148, 866, 948, 42), (158, 872, 944, 37), (168, 882, 943, 30), (177, 896, 942, 22), (184, 910, 940, 12), (188, 926, 933, 0)], cara, 4.2)
m.tubo('cabeca', [(*p(0, 942, 150), 2 * K, 2 * K), (*p(0, 948, 160), 2.6 * K, 2.6 * K), (*p(0, 942, 164), 0, 0)], lambda t: (t.cor(PE), t.cor(PEE, t.n[..., 1] < -.2), t.img)[-1], 6, (0, 0, 1), livre=True)
petala(m, p, K, 'cabeca', [(42, 906, 146, 5), (43, 915, 168, 6), (34, 926, 190, 0)], folha_(*_CR), (.9, 0, .4), True, 3, 3, 2.)
for q, f in (([(0, 880, 112, 14), (0, 858, 180, 21), (0, 844, 246, 19), (0, 846, 336, 0)], 2.4), ([(28, 880, 120, 20), (46, 860, 188, 26), (50, 850, 246, 24), (38, 844, 326, 0)], .6), ([(36, 892, 138, 13), (58, 882, 188, 17), (70, 874, 236, 14), (66, 866, 296, 0)], .7), ([(40, 902, 144, 8), (50, 906, 180, 11), (57, 910, 214, 9), (50, 922, 258, 0)], .6)): mecha(m, 'cabelo', R, [(a * K, X, Y, r) for a, X, Y, r in q], cab, f, q[1][0] > 0, 9)
# ---- aureola de bambu em estrela
hc, u_, v_ = V(*p(0, 860, 80)), V(1, 0, 0), uni(V(0, .66, .75)); A = lambda g, k=1.: hc + (u_ * 72 * np.sin(np.radians(g)) + v_ * 40 * np.cos(np.radians(g))) * K * k
friso(m, 'aureola', [A(g) for g in range(0, 360, 20)], 3 * K, ouro, False, 6, True)
for g in (0, 144, 288, 72, 216): friso(m, 'aureola', [A(g), A(g + 144)], 1.9 * K, ouro, False, 5)
for g, c, r in ((0, verm, 6.5), (72, verm, 6.5), (288, verm, 6.5), (144, ouro, 5), (216, ouro, 5), (36, ouro, 4.2), (324, ouro, 4.2)): d = u_ * np.cos(np.radians(g)) * 72 - v_ * np.sin(np.radians(g)) * 40; no(m, 'aureola', tuple(A(g)), r * K, c, tuple(uni(d)), False, 8)
for g in (144, 216, 80, 280): e = A(g); friso(m, 'aureola', [e, V(*p(np.sign(e[0]) * (22 if g in (144, 216) else 34), 878, 106))], 2 * K, ouro, False, 5)
# ---- dois pares de asas de pipa
def memb(t): t.cor(CR); t.cor(CRE, t.c < .14); t.cor(VM, abs((t.c * 3) % 1 - .5) > .455); b = t.r > 1 - .05 - .16 * t.c ** 2; t.cor(VM, b | (t.c > .975)); t.cor(VME, b & (t.r > .97)); return t.img
for o, L, T, l in (('asa1', [(58, 860, 222), (135, 790, 133), (197, 812, 35), (272, 792, 97), (312, 772, 186), (327, 757, 286)], (0, 1, 2, 3), (38, 0, -98)), ('asa2', [(34, 868, 362), (119, 838, 363), (195, 817, 346), (242, 785, 408), (240, 776, 500), (229, 770, 592)], (0, 1, 2, 3), (32, 0, -83))):
    B = [L[2], misto(L[2], L[3], .5), L[3], misto(L[3], L[4], .5) + (5, 0, 0), np.array(L[4], float), misto(L[4], L[5], .5) + (3, 0, 0), L[5]]; leque_(m, p, K, o, L[1], B, l, memb, (0, 0, 1), 2.6, 6, 1.5)
    haste(m, p, K, o, L[:2], 5.2, negro, T[:2], 8, verm); haste(m, p, K, o, L[1:3], 4.8, negro, (1,), 8, verm); haste(m, p, K, o, L[2:4], 4.4, negro, (1,), 7, verm); haste(m, p, K, o, [L[3], B[3], L[4], B[5], L[5]], (3.8, .4), negro)
# ---- rabiola em tranca
rabo_(m, [p(0, 858, 372), p(0, 838, 438), p(0, 812, 505), p(0, 792, 560), p(0, 782, 612)], 6.5 * K, verm, 2); no(m, 'cauda1', p(0, 858, 370), 12 * K, verm, (0, .3, 1), False, 9); no(m, 'cauda2', p(0, 781, 616), 9 * K, verm, (0, 1, 0), False, 9)
for d, c in ((-1, negro), (1, creme)): m.tubo('cauda2', [(*p(3 * d, 780, 620), 0, 0), (*p(17 * d, 777, 668), 14 * K, 4 * K), (*p(19 * d, 774, 742), 0, 0)], c, 4, (0, 0, 1), livre=True, tampa=False)
anima_bipede(m, ((.36, -.92, .08), (.30, -.88, .38)), 'garra', 'joelho', passo=25, mexe={'asa1': (3, 6, 4), 'asa2': (3, 6, 4), 'cabelo': (3, 0, 2), 'aureola': (2, 0, 1.5), 'aba': (3, 0, 0)}, extra=dict(vitoria=lambda f: {'asa1_E': (0, 0, 9), 'asa1_D': (0, 0, -9)}, queda=lambda f: {k + l: (0, s * -22 * min(1, f / .5), s * -16 * min(1, f / .5)) for k in ('asa1_', 'asa2_') for l, s in (('E', 1), ('D', -1))}))
saia_segue(m, ['aba'], ['saia'])
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 24, 12.5 * K, 6 * K; OC, NO = rv.pousa(m, cara, 20 * K, R.p(0, 0, 137)[1], .008); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'f02c3c', '423846', '120c16', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('seraf_seda', OC, NO, KO, iris=[[255, 92, 84], [232, 32, 52], [176, 14, 40]], longe=4.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 8, .0045)
CARAS = rv.caras(dict(abre=1.45, bravo=.6, pupila=.12, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(abre=1.6), dormindo=dict(arco=.2))
for c in CARAS.values(): c.update(boca=0, pupila=.12)      # boca so em traco; olho todo vermelho
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
