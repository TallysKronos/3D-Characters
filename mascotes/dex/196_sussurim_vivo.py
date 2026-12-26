"""196 Sussurim, bebe da familia do Flautrevo: morceguinho-pipa em escudo, rosto creme em coracao, lua na testa, uma orelha em ponta e outra enrolada, asas de vareta e rabiola com guizo; a boquinha em "o" e pintada, sem cavidade.
Medidas lidas na ficha com regua (perfil para a esquerda, frente com centro em X=440)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from general_vivo import *
from voo import *
from canino_vivo import *
from chas_vivo import cranio
_MG, _CR, _OU, _TE = ('b8207a', '801454'), ('fdf0da', 'e4cdb0'), ('fcb41c', 'c47c0c'), ('2487a6', '165f7a'); magenta, creme, ouro, teal = (dupla(*c) for c in (_MG, _CR, _OU, _TE)); MG, MGE, CR, CRE, OU, OUE, RS, BO, TINTA = map(c1, (*_MG, *_CR, *_OU, 'f04c96', 'fa7c96', '1c0c18'))
R = Regua(.0015, 960, 524); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Sussurim', (1024, 1024), 9000, min_tri=300)
m.osso('cabeca', None, p(0, 960, 220)); m.osso('orelha', 'cabeca', p(110, 965, 100), True); m.osso('asa', 'cabeca', p(196, 1066, 195), True); m.osso('cauda1', 'cabeca', p(0, 985, 372)); m.osso('cauda2', 'cauda1', p(-52, 962, 430))
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1000; t.cor(MG); t.cor(MGE, (t.n[..., 1] < -.42) & ~f | (X > 1000) & (Y > 172 - .62 * np.minimum(a, 110) + 1.2 * np.maximum(0, a - 110)))
    t.cor(CR, f & poli(a, Y, [(-1, 176), (52, 128), (92, 107), (130, 128), (180, 200), (142, 268), (70, 332), (-1, 374)])); t.cor(CRE, f & (abs(a) < 2.2 * np.clip((Y - 330) / 30, 0, 1)) & (Y < 366))
    t.cor(RS, f & (a ** 2 + (Y - 96) ** 2 < 29 ** 2) & (a ** 2 + (Y - 82) ** 2 > 27 ** 2)); o = (a / 13) ** 2 + ((Y - 285) / 21) ** 2; t.cor(TINTA, f & (o < 1)); t.cor(BO, f & ((a / 8.5) ** 2 + ((Y - 291) / 11) ** 2 < 1)); return t.img
cranio(m, R, [(50, 962, 944, 0), (57, 995, 912, 56), (72, 1022, 893, 98), (100, 1052, 871, 142), (150, 1078, 848, 178), (200, 1084, 838, 199), (250, 1070, 843, 176), (300, 1042, 863, 138), (350, 1003, 897, 78), (380, 970, 926, 28), (394, 950, 944, 0)], cara, 3.)
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((842, 217, 17, 6), (828, 223, 14, 8), (826, 230, 7, 7), (836, 240, 0, 0))], lambda t: (t.cor(MG), t.cor(MGE, t.n[..., 1] < .1), t.img)[-1], 8, (0, 0, 1), livre=True)
# ---- orelha em ponta (lado direito dela) e orelha enrolada (lado esquerdo)
def ponta_(t): t.cor(MG); t.cor(CR, poli(t.c, t.r, [(.08, .20), (.52, .34), (.62, .72), (.50, .95), (.10, .55)])); t.cor(CRE, poli(t.c, t.r, [(.08, .20), (.52, .34), (.12, .46)])); t.cor(MGE, (t.c > .995) & (t.n[..., 2] < 0)); return t.img
chapa(m, 'orelha_D', [[p(-a, X, Y) for a, X, Y in l] for l in ([(172, 1000, 165), (112, 966, 112), (36, 978, 62)], [(220, 985, 95), (134, 922, 62), (50, 962, 14)], [(190, 950, 12), (142, 914, -4), (98, 940, -28)], [(160, 913, -72), (157, 911, -74), (152, 913, -71)])], .014, ponta_, (-.2, 0, 1), False, 2.2)
Pe = suave(np.array([(*p(a, 1000 + (a - 95) * .9, Y), r * K) for a, Y, r in ((86, 108, 52), (92, 48, 47), (114, 8, 40), (152, -2, 31), (188, 22, 25), (196, 60, 20), (172, 84, 16), (148, 70, 12), (150, 50, 8), (164, 50, 0))]), 2); Te = uni(np.gradient(Pe[:, :3], axis=0)); ne = uni(V(.72, 0, .69)); ne = uni(np.cross(V(1, 0, -.9), V(0, 1, 0))); ne = ne if ne[2] > 0 else -ne
def enr(t): t.cor(MG); f = t.n @ ne; t.cor(MGE, f < -.3); t.cor(CR, (f > .4) & (t.v > .08) & (t.v < .60) & (np.linalg.norm(t.p - V(*p(156, 1055, 54)), axis=-1) < 52 * K)); return t.img
m.tubo('orelha_E', [(*q[:3], q[3], q[3] * .55) for q in Pe], enr, 10, tuple(ne), livre=True, tampa=False, tang=list(Te), corte=[uni(np.cross(t, ne)) for t in Te], dens=1.8)
# ---- asas de vareta
A, B = (192, 1066, 188), (340, 1145, 270); L = lambda f: tuple(np.array(A) * (1 - f) + np.array(B) * f); bx = ((140, 1028, 292), (176, 1042, 346), (214, 1064, 316), (264, 1092, 310), (332, 1124, 342)); tp = [L(f) for f in (0, .22, .45, .70, .98)]
def mem(t): t.cor(CR); t.cor(MG, t.c < .16 + .16 * t.r); t.cor(MG, t.c > 1.02 - .10 * t.r); return t.img
for s, d in ((1, 0), (-1, 9)): chapa(m, 'asa', [[p(*(np.array(a) * (1 - r) + np.array(b) * r + (0, d + 8 * np.sin(np.pi * r), 0))) for a, b in zip(tp, bx)] for r in (0, .33, .67, 1)], 2 * K, mem if s > 0 else (lambda t: (t.cor(MG), t.cor(MGE, t.c > .3), t.img)[-1]), (0, 0, s), True, 1.8)
friso(m, 'asa', [p(*A), p(*L(.5)), p(*B)], 9 * K, ouro, True, 8); elip(m, 'asa', p(*A), (13 * K,) * 3, ouro, True, 9); elip(m, 'asa', p(*B), (11 * K,) * 3, ouro, True, 9)
# ---- rabiola com guizo
Pc = suave(np.array([(*p(a, X, Y), r * K) for a, X, Y, r in ((0, 988, 356, 17), (-4, 994, 392, 17), (-22, 984, 420, 18), (-58, 956, 432, 18), (-98, 924, 434, 17), (-128, 906, 452, 15), (-124, 912, 476, 12))]), 2); Tc = uni(np.gradient(Pc[:, :3], axis=0))
for i, (a, b) in enumerate(((0, 6), (6, 12))): m.tubo(f'cauda{i + 1}', [(*q[:3], q[3], q[3]) for q in Pc[a:b + 1]], teal, 10, (.2, .3, .93), livre=True, tampa=False, tang=list(Tc[a:b + 1]))
aro(m, 'cabeca', p(0, 1006, 354), 34 * K, 34 * K, 9 * K, magenta, 12, (0, .75, -.66))
def gui(t): Y = R.Y(t.y); t.cor(OU); t.cor(OUE, t.n[..., 1] < -.3); g = t.p - V(*p(-112, 925, 496)); t.cor(TINTA, (abs(g[..., 0]) < 2.6 * K) & (Y > 498) & (g[..., 2] > 0)); t.cor(TINTA, (np.hypot(g[..., 0], g[..., 1] + 2 * K) < 5.5 * K) & (g[..., 2] > 0)); return t.img
elip(m, 'cauda2', p(-112, 925, 496), (28 * K,) * 3, gui, False, 13)
anima_voa(m, .06, 24, mexe={'orelha': (3, 0, 4)})
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 0, 33 * K, 45 * K; OC, NO = rv.pousa(m, cara, 84 * K, R.p(0, 0, 196)[1], .03)
from vivo import eixos; GIRO = min(range(-30, 31), key=lambda g: abs(eixos(NO, g)[1][0]))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'fca41c', 'fdf0da', '1c0c18', (-.022, .0015, .0028, .0042, .0050), True)
MED = rv.medidas('sussurim', OC, NO, KO, iris=[[255, 214, 92], [250, 164, 28], [208, 104, 14]], longe=4.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, GIRO, .008, True)
CARAS = rv.caras(dict(abre=2.2, bravo=0, pupila=.8, boca=0, sorriso=0), bravo=dict(bravo=1.), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # boca pintada
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
