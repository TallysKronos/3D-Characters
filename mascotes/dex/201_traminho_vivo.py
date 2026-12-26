"""201 Traminho, bebe da familia do Tramino: pipinha de pano dobrada, capuz creme em duas abas e franja, flor de ouro, antena com etiqueta e duas nadadeiras; o sorriso e pintado, sem cavidade.
Medidas lidas na ficha com regua, ja no eixo do rosto (a ficha esta inclinada 14 graus: a inclinacao entra na animacao)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from general_vivo import *
from dragao_pipa import *
from voo import *
from canino_vivo import *
AZ, AZE = map(c1, ('4c4884', '33305e')); azul = dupla('4c4884', '33305e')
R = Regua(.0021, 860, 446); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Traminho', (1024, 1024), 9000, min_tri=300)
m.osso('cabeca', None, p(0, 860, 300)); m.osso('asa', 'cabeca', p(138, 850, 362), True); m.osso('fita1', 'cabeca', p(110, 985, 192)); m.osso('fita2', 'fita1', p(276, 1000, 158))
# ---- corpo: pipa de quatro pontas estufada; cada linha = (Y, tras, frente, meia largura)
LN = np.array([(122, 846, 838, 3), (140, 880, 826, 26), (160, 930, 816, 58), (182, 985, 806, 104), (203, 1000, 796, 168), (222, 1002, 786, 238), (240, 994, 774, 234), (262, 984, 762, 216), (290, 968, 748, 192), (318, 950, 742, 170), (345, 932, 746, 148), (372, 914, 760, 122), (398, 896, 782, 92), (422, 876, 812, 54), (442, 850, 842, 4)], float); E_ = 1.22
def sup(a, Y, f=0.):
    b, x, l = (np.interp(Y, LN[:, 0], LN[:, i]) for i in (1, 2, 3)); s = min(1, abs(a) / l) ** (2 / E_); return ((b + x) / 2 - (b - x) / 2 * (1 - s) ** (E_ / 2)) - f
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 868; t.cor(AZ); t.cor(AZE, X > 960 - .62 * (Y - 232)); t.cor(CR, ~f & (Y < 206 + .10 * a)); t.cor(AZE, f & (Y > 410 - .12 * a) & (a > 24))
    t.cor(CR, f & poli(a, Y, [(-1, 352), (46, 350), (42, 376), (22, 402), (-1, 410)])); t.cor(CO, f & (((a / 78) ** 2.4 + (abs(Y - 339) / 35) ** 2.4 < 1) | ((a / 40) ** 2 + ((Y - 318) / 30) ** 2 < 1)))
    s = 331 + 7 * np.sin(np.pi * np.clip(a / 21, 0, 1)); b = f & (a < 17) & (Y > s) & (Y < 354 - (a / 17) ** 2 * 18); t.cor(COE, b); t.cor(TINTA, f & (a < 21) & (abs(Y - s) < 2.1)); t.cor(TINTA, f & (a < 17.5) & (abs(Y - 354 + (a / 17) ** 2 * 18) < 2.0)); return t.img
g_ = np.linspace(0, np.pi, 19); D = np.vstack([LN[:1]] + [np.linspace(a, b, 3)[1:] for a, b in zip(LN, LN[1:])])
molde(m, 'cabeca', [[p(l * np.sin(g) ** E_ if 0 < g < 3.14 else 0, (b + x) / 2 - (b - x) / 2 * np.sign(np.cos(g)) * abs(np.cos(g)) ** E_, Y) for g in g_] for Y, b, x, l in D], cara, 2.8); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- capuz: aba direita dela, franja e aba esquerda por cima
crista = lambda a: np.interp(abs(a), [0, 26, 58, 104, 168, 238], [122, 138, 158, 180, 201, 220])
def aba(baixo, As, f, k=5, osso='cabeca', cor=None):
    G = []
    for r in np.linspace(0, 1, k):
        l = []
        for a in As: T, B = crista(a) - 5, np.interp(a, *zip(*sorted(baixo))); Y = T + (max(B, T + 4) - T) * r; l.append(p(a * (1 + .02 * (1 - r)), sup(a, max(Y, crista(a)), f if r > 0 else -4), Y))
        G.append(l)
    chapa(m, osso, G, 5 * K, cor or (lambda t: (t.cor(CR), t.cor(CRE, t.r > .93), t.img)[-1]), (0, .3, 1), False, 1.8)
aba([(-248, 228), (-190, 256), (-130, 268), (-90, 256), (-49, 232), (-14, 182), (0, 170)], np.linspace(-246, -2, 13), 11)
chapa(m, 'cabeca', [[p(a, sup(a, Y, 6), Y) for a, Y in l] for l in ([(-46, 222), (-12, 214), (28, 222)], [(-40, 244), (-9, 246), (24, 242)], [(-14, 280), (1, 284), (13, 278)], [(2, 294), (4, 296), (6, 294)])], 5 * K, lambda t: (t.cor(CR), t.cor(CRE, t.r < .34), t.img)[-1], (0, .2, 1), False, 2.)
aba([(-16, 178), (0, 206), (32, 238), (76, 258), (120, 256), (170, 240), (248, 226)], np.linspace(-15, 246, 14), 17)
q = (124, 232); cf = V(*p(q[0], sup(*q, 24), q[1])); nf = uni(V(.35, .1, 1)); uf = uni(np.cross(V(0, 1, 0), nf)); vf = np.cross(nf, uf)
for g, L in ((165, 34), (52, 34), (275, 38)): g = np.radians(g); d, l = uf * np.cos(g) + vf * np.sin(g), vf * np.cos(g) - uf * np.sin(g); friso(m, 'cabeca', [cf + (d * L * (.5 + .5 * np.cos(h)) + l * 10.5 * np.sin(h) * (1.15 + .35 * np.cos(h))) * K for h in np.arange(10) * np.pi / 5], 3.6 * K, ouro, False, 6, True)
elip(m, 'cabeca', tuple(cf + nf * 2 * K), (9 * K,) * 3, ouro, False, 9)
# ---- nadadeiras e antena
m.tubo('asa', [(*p(a, X, Y), r * K, r * .55 * K) for a, X, Y, r in ((126, 850, 352, 9), (150, 846, 364, 19), (180, 842, 376, 23), (208, 840, 384, 18), (226, 839, 388, 8), (231, 839, 389, 0))], creme, 10, (0, 1, 0), True, 1.6, tampa=False)
P = suave(np.array([p(104, 985, 200), p(134, 996, 150), p(180, 1004, 110), (p(232, 1004, 100)), p(270, 1000, 126), p(278, 1000, 166)]), 3); friso(m, 'fita1', P[:13], 8 * K, ouro, False, 8); friso(m, 'fita2', P[12:], 8 * K, ouro, False, 8); aro(m, 'cabeca', p(100, 984, 206), 17 * K, 17 * K, 6 * K, ouro, 10, (.5, .8, -.4))
etiqueta(m, 'fita2', p(278, 1000, 160), p(290, 1000, 252), 31 * K, 6 * K, (0, 0, 1), 'bico', AZ)
torto = lambda f: {'cabeca': (0, 0, 14)}
anima_voa(m, .10, 20, golpe='giro', extra={k: torto for k in ('espera', 'andar', 'vitoria')})
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 20, 41 * K, 30 * K; OC, NO = rv.pousa(m, cara, 76 * K, R.p(0, 0, 299)[1], .03)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'f8b428', '4c4884', '140e1e', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('traminho', OC, NO, KO, iris=[[255, 212, 84], [248, 178, 38], [208, 124, 18]], longe=4.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 10, .008)
CARAS = rv.caras(dict(abre=1.9, bravo=0, pupila=.6, boca=0, sorriso=0), bravo=dict(bravo=1.), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # sorriso pintado
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
