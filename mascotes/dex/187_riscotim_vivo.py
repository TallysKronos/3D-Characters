"""187 Riscotim, bebe da familia do Riscaz: ratinho-pipa de papel dobrado, uma orelha em pe e outra dobrada, faixa verde na testa, dois dentes, moldura de varetas atras e duas rabiolas de ponta verde; boca so em traco, sem cavidade.
Medidas lidas na ficha com regua (perfil para a direita, frente com centro em X=323)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from general_vivo import *
from voo import *
from canino_vivo import *
_NG, _CR, _VD, _OU = ('47444f', '2e2b35'), ('fde6c8', 'dcbf9d'), ('62c24c', '3c8a34'), ('eca548', 'b06f24'); negro, creme, verde, ouro = (dupla(*c) for c in (_NG, _CR, _VD, _OU)); NG, NGE, CR, CRE, VD, VDE, TINTA = map(c1, (*_NG, *_CR, *_VD, '141118'))
R = ReguaD(.0017, 1040, 417); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Riscotim', (1024, 1024), 9000, min_tri=300)
m.osso('cabeca', None, p(0, 1040, 250)); m.osso('orelha', 'cabeca', p(90, 985, 125), True); m.osso('fita1', 'cabeca', p(0, 832, 255)); m.osso('fita2', 'cabeca', p(0, 832, 270))
# ---- cabeca de papel: cada anel tem topo, quina do lado e quilha
OV, KO = [], .66
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(NG); t.cor(NGE, (X < 925) & (Y < 262)); t.cor(VD, (a < 43 * (238 - Y) / 146) & (X > 985))
    c = Y > np.interp(X, [838, 950, 1075, 1130, 1180, 1258, 1290], [262, 214, 164, 184, 246, 270, 268]); t.cor(CR, c & (X > 860)); t.cor(CRE, (Y > np.interp(X, [838, 1110, 1290], [264, 326, 296])) & (X > 860)); t.cor(TINTA, (abs(Y - np.interp(X, [1110, 1290], [326, 296])) < 1.6) & (X > 1150)); t.cor(NG, (X > 1268) & (Y < 282)); t.cor(NG, (a > 60) & poli(X, Y, [(1048, 244), (1120, 190), (1128, 266)])); olho_solto(t, OV, KO, '4eb43c', '141118', 'fff4e2'); return t.img
def anel_(X, T, a, r, B): h, q = r - T, B - r; return [p(x * a, X, Y) for x, Y in ((0, T), (.38, T + .12 * h), (.74, T + .50 * h), (1, r), (.66, r + q / 3), (.33, r + q * 2 / 3), (0, B))]
molde(m, 'cabeca', [anel_(*q) for q in ((838, 262, 0, 262, 262), (850, 248, 70, 256, 276), (900, 196, 172, 243, 308), (945, 142, 181, 244, 342), (1000, 94, 178, 247, 386), (1042, 92, 166, 249, 416), (1095, 106, 148, 251, 386), (1150, 134, 120, 254, 354), (1200, 172, 86, 259, 326), (1240, 216, 54, 264, 305), (1272, 252, 24, 270, 293), (1284, 268, 0, 270, 274))], cara, 3.); q = m.pecas[-1]; q['solido'] = q['espelho'] = True
nariz(m, R, 1281, 268, (.017, .012, .011), TINTA, TINTA); m.tubo('cabeca', [(*p(13, 1244, Y), a * K, 7 * K) for Y, a in ((296, 14), (314, 15.5), (328, 14.5))], creme, 4, (0, 0, 1), True, giro=np.pi / 4)
# ---- orelha em pe (lado direito dela) e orelha dobrada para a frente (lado esquerdo)
def pe_(t): t.cor(NG); t.cor(VD, t.c < .5); t.cor(VDE, (t.c < .5) & (t.r < .30 + .5 * t.c)); t.cor(CR, (t.r > .42) & (abs(t.c - .56) < .55 * (t.r - .42) * .62)); t.cor(NGE, t.c > .995); return t.img
chapa(m, 'orelha_D', [[p(-a, X, Y) for a, X, Y in l] for l in ([(150, 945, 188), (100, 962, 140), (34, 1012, 92)], [(218, 868, 118), (134, 942, 100), (44, 1014, 48)], [(180, 896, 42), (118, 948, 60), (56, 1004, 14)], [(141, 925, -35), (98, 958, 22), (66, 990, -18)])], .012, pe_, (-1, 0, .3), False, 2.)
def do(t): t.cor(NG); t.cor(NGE, t.r < .22); t.cor(CR, poli(t.c, t.r, [(.55, .40), (1.01, .36), (1.01, 1.01), (.62, .99)])); t.cor(CRE, poli(t.c, t.r, [(.55, .40), (1.01, .36), (1.01, .56)])); t.cor(NGE, t.c > .995); return t.img
chapa(m, 'orelha_E', [[p(*q) for q in l] for l in ([(40, 1030, 94), (92, 1040, 110), (132, 1015, 150)], [(84, 1096, 44), (146, 1100, 62), (172, 1080, 112)], [(140, 1200, 38), (196, 1190, 72), (206, 1150, 122)], [(228, 1292, 112), (234, 1290, 122), (234, 1284, 128)])], .012, do, (.6, .8, 0), False, 2.)
# ---- moldura de varetas, amarras e rabiolas
for q in ([p(0, 836, 262), p(184, 902, 242)], [p(184, 902, 242), p(0, 1040, 421)]): friso(m, 'cabeca', q, 6.5 * K, ouro, True, 7)
def amar(o, a, b, r, c, par=False): a, b = V(*a), V(*b); d = uni(b - a); m.tubo(o, [(*(a + d * h * K), r * f * K, r * f * K) for h, f in ((-10, .8), (-6, 1), (-1, 1), (0, .82), (1, 1), (6, 1), (10, .8))], c, 9, tuple(uni(np.cross(d, V(.31, .2, .9)))), par, livre=not par)
amar('cabeca', p(92, 869, 252), p(184, 902, 242), 12, creme, True); amar('cabeca', p(94, 970, 331), p(0, 1040, 421), 12, creme, True); amar('cabeca', p(0, 828, 262), p(0, 800, 262), 25, creme); elip(m, 'cabeca', p(184, 902, 242), (9 * K,) * 3, ouro, True, 8); elip(m, 'cabeca', p(0, 1040, 420), (9 * K,) * 3, ouro, False, 8)
for o, c, P, N_, F in (('fita1', creme, [(-6, 826, 256, 12), (-22, 785, 232, 13), (-44, 735, 202, 12), (-52, 690, 206, 8), (-54, 668, 212, 0)], (-53, 680, 210), (-62, 604, 234)), ('fita2', negro, [(6, 826, 268, 12), (22, 790, 278, 13), (44, 748, 298, 12), (52, 722, 314, 8), (54, 708, 326, 0)], (53, 716, 318), (60, 660, 364))):
    mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in P], c, .55, False, 8, 1.2, 2); amar(o, p(*N_), p(*F), 12, creme); a, b = V(*p(*N_)), V(*p(*F)); d = b - a; m.tubo(o, [(*(a + d * .08), 4 * K, 4 * K), (*(a + d * .48), 10 * K, 22 * K), (*b, 0, 0)], verde, 4, (1, 0, 0), tampa=False, livre=True, dens=1.4)
anima_voa(m, .13, 20, golpe='giro', mexe={'orelha': (4, 0, 4)})
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 88 * K, R.p(0, 0, 224)[1], .035); OV[1] = uni(OV[1] * V(.72, .5, 1.25)); MED = rv.medidas('riscotim', OV[0], OV[1], KO, iris=[[150, 226, 120], [84, 186, 62], [36, 110, 34]], longe=4.4); MED['olho'] = plano(OV, 9)
CARAS = rv.caras(dict(abre=1.75, bravo=.8, boca=0, sorriso=0), bravo=dict(bravo=1.2), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
