"""202 Tramino, crianca: dragaozinho em pe de mascara creme e roxa, orelhas em lamina, nos de ouro na tempora e na cintura, meia-asa nas costas, garras creme e cauda com duas fitas de etiqueta; sorriso em traco com duas presinhas, sem cavidade.
Medidas lidas na ficha com regua (perfil para a direita, frente com centro em X=378)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from general_vivo import *
from dragao_pipa import *
from corpos import *
from voo import *
from canino_vivo import *
from feras import no
from guerreiro_vivo import dedos
R = ReguaD(.0013, 1000, 770); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Tramino', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1000, 520), p(0, 995, 430), p(0, 992, 318), p(66, 985, 362), p(138, 990, 424), p(192, 995, 476), p(78, 1002, 520), p(80, 974, 656), p(100, 974, 716))
m.osso('capa', 'tronco', p(42, 950, 345), True); m.osso('cauda1', 'quadril', p(0, 930, 560)); m.osso('cauda2', 'cauda1', p(0, 800, 566)); m.osso('fita1', 'cauda2', p(8, 688, 548)); m.osso('fita2', 'cauda2', p(-8, 688, 548))
# ---- corpo
TR = [(626, 1000, 1000, 0), (612, 960, 1040, 34), (580, 930, 1075, 64), (530, 920, 1088, 82), (480, 928, 1090, 84), (430, 940, 1080, 78), (385, 948, 1062, 68), (350, 952, 1042, 50), (325, 958, 1030, 36), (290, 962, 1028, 33)]; fr = rente_(TR, 1)
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X > 1000; t.cor(RX); t.cor(RXE, (Y < 336) | ~f & (Y > 520)); c = f & (a < np.interp(Y, [335, 370, 420, 500, 560, 624], [34, 56, 68, 70, 56, 34])) & (Y > 392 - 1.05 * a); t.cor(CR, c); t.cor(CRE, c & (Y > 572 + .2 * a)); return t.img
tronco_(m, R, TR, (500, 420), corpo_, 1.8)
# ---- cabeca e orelhas em lamina: a mesma pintura corre pelas duas
def mapa(t, orelha=False):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RX); t.cor(RXE, (Y > 268 - .30 * (X - 900)) & (X < 1010) | (t.n[..., 1] < -.75))
    t.cor(CO, poli(X, Y, [(1006, 255), (1060, 254), (1100, 250), (1118, 240), (1140, 236), (1140, 330), (1046, 330), (1022, 296)])); t.cor(COE, poli(X, Y, [(1014, 276), (1040, 292), (1060, 330), (1040, 330), (1022, 296)]))
    t.cor(CR, poli(X, Y, [(790, 60), (846, 84), (858, 134), (888, 180), (934, 214), (1012, 254), (930, 240), (838, 222), (790, 222)])); t.cor(CRE, poli(X, Y, [(790, 196), (838, 196), (930, 232), (1012, 254), (930, 240), (838, 222), (790, 222)]))
    if not orelha:
        t.cor(CR, (X > 940) & (a < np.interp(Y, [100, 133, 168, 200, 246], [56, 56, 53, 36, 0])) & (Y < 246)); t.cor(TINTA, (X > 1000) & (a < 1.1) & (Y > 130) & (Y < 246))
        s = np.interp(a, [0, 14, 34, 50, 60], [280, 281, 280, 272, 260]); q = (X > 1035) & (a < 62); t.cor(CR, q & (Y > s)); t.cor(CRE, q & (Y > 298)); t.cor(TINTA, q & (abs(Y - s) < 1.7) & (a < 58)); t.cor(TINTA, q & (Y > s) & (Y < 294) & (abs(a - 40) < 1.6 + 7.2 * (294 - Y) / 16)); t.cor(CR, q & (Y > s + 1.6) & (Y < 290) & (abs(a - 40) < 5.6 * (290 - Y) / 14))
        t.cor(TINTA, (X > 1090) & (((a - 9 - .3 * (Y - 258)) / 4) ** 2 + ((Y - 258) / 2.6) ** 2 < 1))
    return t.img
cara = lambda t: mapa(t)
cranio(m, R, [(103, 990, 1000, 0), (108, 962, 1024, 34), (120, 944, 1050, 60), (145, 926, 1080, 84), (175, 914, 1103, 104), (205, 908, 1118, 114), (235, 908, 1127, 112), (258, 920, 1124, 102), (280, 940, 1104, 84), (298, 962, 1080, 58), (308, 985, 1052, 24), (311, 1015, 1015, 0)], cara, 3.4)
m.tubo('cabeca', [(*p(a, X, Y), u * K, v * K) for a, X, Y, u, v in np.vstack([suave(np.array([(76, 940, 288, 14, 28), (86, 922, 262, 38, 54), (95, 908, 226, 52, 76), (96, 904, 188, 53, 76), (98, 892, 150, 49, 62), (105, 873, 122, 32, 39), (112, 852, 100, 10, 12), (114, 844, 90, 0, 0)], float), 2)]).clip(0)], lambda t: mapa(t, True), 14, (0, 0, 1), True, 2.4, tampa=False)
crista_(m, p, K, [(1064, 150, 26, 12), (1034, 122, 42, 18), (1002, 106, 38, 15), (978, 96, 20, 10), (958, 80, 0, 0)])
ore = lambda X, Y, f=2: (np.interp(Y, [90, 100, 122, 152, 188, 226], [114, 112, 105, 98, 96, 95]) + np.interp(Y, [90, 100, 122, 152, 188, 226], [0, 10, 32, 49, 53, 52]) * np.sqrt(max(0, 1 - ((X - np.interp(Y, [90, 100, 122, 152, 188, 226], [844, 852, 873, 892, 904, 908])) / np.interp(Y, [90, 100, 122, 152, 188, 226], [1, 12, 39, 62, 76, 76])) ** 2)) + f, X, Y)
bola_ = p(*ore(944, 184, 6)); no(m, 'cabeca', bola_, 15 * K, ouro, (.7, .2, .7), True, 9); friso(m, 'cabeca', [p(*ore(*q)) for q in ((940, 176), (916, 160), (888, 142), (872, 120), (860, 106))], 4 * K, ouro, True, 6, ponta=True); friso(m, 'cabeca', [p(*ore(*q)) for q in ((942, 190), (922, 204), (898, 218))], 4 * K, ouro, True, 6, ponta=True)
# ---- bracos
def bra(t): Y = R.Y(t.y); t.cor(CO); t.cor(COE, volta(t, 235) > .55); e = Y > 424 - 12 * volta(t, 60); t.cor(RX, e); t.cor(RXE, e & (volta(t, 235) > .45)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((44, 985, 346, 20, 30), (68, 985, 364, 32, 37), (102, 988, 392, 31, 34), (136, 990, 422, 28, 31), (164, 992, 448, 30, 33), (184, 995, 470, 25, 28), (194, 996, 484, 21, 23))], (424, 476), bra, 1.8, 12)
dedos(m, p(196, 996, 480), K, 1.22, 1, creme, creme, None, True, 3)
lam = lambda t: (t.cor(RX), t.cor(OU, abs(t.c - .5) > .24), t.cor(OUE, t.r < .12), t.img)[-1]
lamina(m, 'antebraco', [(*p(a, X, Y), w * K) for a, X, Y, w in ((176, 974, 470, 12), (190, 952, 446, 17), (196, 934, 416, 13), (194, 924, 384, .5))], 6 * K, lam, (1, .2, 0), 4 * K, True, 1.8)
# ---- meia-asa nas costas
T_, B_ = [(36, 956, 326), (78, 922, 311), (120, 890, 313), (157, 864, 337)], [(42, 948, 398), (74, 930, 404), (108, 910, 410), (122, 890, 370)]
chapa(m, 'capa', [[p(*(np.array(a) * (1 - r) + np.array(b) * r)) for a, b in zip(T_, B_)] for r in (0, .3, .65, 1)], 6 * K, lambda t: (t.cor(RX), t.cor(RXE, t.r > .62), t.cor(CR, (t.r < .22 + .10 * t.c) | (t.c > .84) & (t.r < .5)), t.img)[-1], (.6, 0, -1), True, 1.6)
# ---- pernas e pes
def per(t): Y = R.Y(t.y); w = volta(t, 60); t.cor(RX); t.cor(RXE, volta(t, 215) > .5); c = (Y < 540 + 118 * np.clip(w, 0, 1)) & (w > -.25); t.cor(CO, c); t.cor(COE, c & (Y > 514 + 118 * np.clip(w, 0, 1))); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((66, 1000, 478, 36, 54), (82, 1003, 520, 58, 72), (90, 1005, 570, 63, 76), (86, 994, 616, 53, 64), (79, 972, 655, 38, 48), (86, 968, 688, 33, 40), (98, 974, 716, 36, 42), (104, 978, 736, 40, 44))], (650, 712), per, 1.8, 14)
pe_armado(m, p, K, 118, 938, 1110, 706, 770, 62, roxo, creme)
# ---- nos e cordao da cintura
no(m, 'quadril', p(88, 1034, 470), 15 * K, ouro, (.6, .3, .7), True, 9); friso(m, 'quadril', [p(a, fr(a, Y, 5), Y) for a, Y in ((82, 480), (72, 510), (60, 545), (46, 580))], 4.4 * K, ouro, True, 6, ponta=True); friso(m, 'quadril', [p(90, 1026, 468), p(88, 990, 478), p(74, 950, 492), p(44, 924, 506)], 4.4 * K, ouro, True, 6, ponta=True)
# ---- cauda, barbatana e fitas
Pc = suave(np.array([(*p(0, X, Y), u * K, v * K) for X, Y, u, v in ((965, 556, 70, 62), (915, 570, 66, 60), (860, 582, 54, 54), (805, 574, 42, 45), (755, 556, 29, 32), (715, 546, 19, 20), (690, 545, 13, 13))]), 2); Tc = uni(np.gradient(Pc[:, :3], axis=0)); cau = cauda_cor(R, Pc)
for i, (a, b) in enumerate(((0, 6), (6, 12))): m.tubo(f'cauda{i + 1}', [tuple(q) for q in Pc[a:b + 1]], cau, 12, (0, 1, 0), livre=True, tampa=False, tang=list(Tc[a:b + 1]), dens=1.5)
m.tubo('cauda2', [(*p(0, X, Y), u * K, v * K) for X, Y, u, v in ((764, 552, 13, 28), (784, 522, 11, 34), (806, 490, 8, 26), (828, 464, 0, 0))], roxo, 8, (0, 0, 1), tampa=False, livre=True, dens=1.4)
no(m, 'cauda2', p(0, 690, 545), 19 * K, ouro, (0, .1, 1), False, 10); friso(m, 'cauda2', [p(0, X, Y) for X, Y in ((700, 530), (738, 516), (776, 510), (800, 514))], 5 * K, ouro, False, 6, ponta=True)
for i, s in ((1, 1), (2, -1)): fita_(m, f'fita{i}', [p(7 * s, 688, 552), p(17 * s, 676 + 6 * i, 580), p(24 * s, 668 + 10 * i, 612)], 5 * K, 26 * K, 104 * K, 5 * K, (.45 * s, 0, -1), (.10 * s, -1, .02))
anima_bipede(m, ((.62, -.74, .16), (.46, -.74, .48)), 'garra', 'frente', mexe={'capa': (3, 4, 3), 'fita1': (6, 0, 4), 'fita2': (6, 0, -4)}, extra=dict(queda=lambda f: {'fita1': (-60 * min(1, f / .5), 0, 0), 'fita2': (-60 * min(1, f / .5), 0, 0)}))
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 24, 32 * K, 15.5 * K; OC, NO = rv.pousa(m, cara, 51 * K, R.p(0, 0, 226)[1], .018); NO = uni(NO * V(1, .55, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'f8b020', '403070', '140e1e', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('tramino', OC, NO, KO, iris=[[255, 214, 84], [246, 172, 30], [204, 118, 14]], longe=4.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 12, .006)
CARAS = rv.caras(dict(abre=1.6, bravo=.5, pupila=.5, boca=0, sorriso=0), bravo=dict(bravo=1.3), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # sorriso em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
