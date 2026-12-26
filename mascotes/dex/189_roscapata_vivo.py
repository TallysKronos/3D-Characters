"""189 Roscapata, crianca Rugikor: filhote de fera laranja de manchas em anel, orelhas redondas, chifre vermelho no focinho, gola vermelha em pontas, patas escuras de dedos claros e cauda em duas folhas. A arte tem a boca aberta com presas, por isso esta tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda, frente com centro em X=350)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from general_vivo import *
from corpos import *
from voo import *
from canino_vivo import *
_LA, _MA, _VM, _CR = ('f59c30', 'c6701c'), ('4c3a3a', '322426'), ('d23c40', '98262e'), ('fde8c8', 'dcc09c'); laranja, marrom, verm, creme = (dupla(*c) for c in (_LA, _MA, _VM, _CR)); LA, LAE, MA, MAE, VM, VME, CR, CRE, TINTA, BOCA, GOELA, LING = map(c1, (*_LA, *_MA, *_VM, *_CR, '1a1012', 'a42c3c', '541622', 'f07c88'))
R = Regua(.0014, 1010, 602); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Roscapata', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1185, 330), p(0, 1010, 330), p(0, 905, 285), p(95, 925, 380), p(116, 905, 470), p(118, 888, 560), p(95, 1195, 370), p(118, 1230, 470), p(122, 1245, 560)); m.osso('orelha', 'cabeca', p(88, 890, 165), True); m.osso('cauda1', 'quadril', p(0, 1225, 288))
an = lambda X, Y, cx, cy, a, b, e=3.: abs((X - cx) / a) ** e + abs((Y - cy) / b) ** e
def manchas(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; l = a > 40
    for cx, cy, A, B, q in ((1085, 305, 64, 60, .58), (1198, 378, 48, 54, .50)): u, v = X - cx, Y - cy; u, v = u * .94 + v * .34, v * .94 - u * .34; t.cor(MA, l & (an(u, v, 0, 0, A, B) < 1)); t.cor(LA, l & (an(u, v, 0, 0, A * q, B * q, 1.15) < 1))
    for cx, r in ((985, 27), (1062, 25), (1140, 27), (1212, 22)): t.cor(MA, (t.n[..., 1] > .1) & (((X - cx) / r) ** 2 + ((a - 14) / 48) ** 2 < 1))
def pele(t): Y = R.Y(t.y); t.cor(LA); t.cor(LAE, t.n[..., 1] < -.25); manchas(t); t.cor(MA, Y > 432 + 9 * np.sin(R.X(t.z) / 17)); t.cor(MAE, (Y > 445) & (t.n[..., 1] < -.75)); return t.img
corpo(m, R, [(1264, 355, 1264, 355, 0), (1246, 305, 1258, 425, .115), (1205, 258, 1220, 458, .175), (1140, 224, 1140, 465, .205), (1060, 208, 1062, 470, .212), (985, 208, 985, 472, .205), (930, 200, 905, 465, .185), (885, 190, 850, 440, .150), (850, 185, 815, 405, .120)], (2, 3.5), (6, 7.6), pele, 2.2)
# ---- cabeca com mandibula
E, L = .500, .458; Kr = rv.Cranio([rv.massa((0, .580, .245), (.170, .136, .150, .150, .150)), rv.massa((.074, .515, .275), (.096, .092, .096, .110, .115)), rv.massa((0, E, .345), (.106, .066, .108, .168, .16), 2.8)], E, L, .345, ceu=.030, solda=4)
OV, KO = [], .43
def cara(t):
    X, Y, a, z = R.X(t.z), R.Y(t.y), abs(t.x) / K, t.z; f = z > .16; t.cor(LA); t.cor(LAE, (Y > 284 - .10 * (X - 760)) | (z < .13)); t.cor(MA, f & (a < 42 * (152 - Y) / 52) & (Y < 152)); t.cor(MA, f & (((a - 62) / 15) ** 2 + ((Y - 124 + .3 * (a - 62)) / 6.5) ** 2 < 1))
    t.cor(MA, f & poli(a, Y, [(-1, 196), (22, 200), (40, 222), (72, 232), (96, 262), (90, 330), (60, 380), (-1, 380)])); t.cor(TINTA, f & (X < 700) & (((a - 30) / 7) ** 2 + ((Y - 226 + .5 * (a - 30)) / 4) ** 2 < 1)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .385)); olho_solto(t, OV, KO, '2cbcb4', '1a1012'); return t.img
Kr.molda(m, molde, cara, [.096, .112, .140, .175, .210, .245, .280, .312, .338, .352, .375, .400, .425, .448, .465, .480], 2.6); m.pecas[-1]['P'][0] = (0, .580, .094); m.pecas[-1]['espelho'] = True
m.osso('queixo', 'cabeca', (0, .452, .300))
def queixo(t): t.cor(MA); t.cor(MAE, t.n[..., 1] < -.6); d = (t.u < .297) & (t.z < Kr.zl - .008); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .385)); return t.img
Kr.mandibula(m, molde, queixo, [.330, .360, .390, .420, .445, .465, .480], 1.7, fundo=.022)
m.tubo('queixo', [(0, .438, .350, .040, .008), (0, .444, .385, .044, .011), (0, .446, .425, .038, .010), (0, .444, .455, .022, .007), (0, .442, .468, 0, 0)], lambda t: t.cor(LING).img, 10, (0, 1, 0)); dente = lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 0] < -.4), t.img)[-1]
m.tubo('cabeca', [(.052, .474, .452, .014, .014), (.053, .452, .458, .012, .012), (.052, .428, .458, 0, 0)], dente, 8, par=True, tampa=False); m.tubo('queixo', [(.040, .440, .452, .010, .010), (.040, .458, .456, .008, .008), (.040, .474, .456, 0, 0)], dente, 7, par=True, tampa=False)
Hn = suave(np.array([(*p(0, X, Y), r * K) for X, Y, r in ((704, 216, 26), (676, 222, 29), (648, 208, 28), (628, 178, 21), (644, 134, 0))]), 2); m.tubo('cabeca', [(*q[:3], max(q[3], 0), max(q[3], 0)) for q in Hn], verm, 10, (1, 0, 0), livre=True, tampa=False, tang=list(uni(np.gradient(Hn[:, :3], axis=0))), corte=[uni(np.cross(g, V(1, 0, 0))) for g in uni(np.gradient(Hn[:, :3], axis=0))], dens=1.5)
for q in ([(104, 850, 205, 24), (146, 884, 214, 23), (182, 935, 208, 0)], [(104, 842, 246, 25), (142, 882, 258, 22), (170, 940, 262, 0)]): mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], laranja, .5, True, 8, 1.2, 2)
c, f = V(*p(106, 898, 106)), uni(V(.42, .05, .9))
def ore(t): d = np.stack([abs(t.x), t.y, t.z], -1) - c; r = np.linalg.norm(d - (d @ f)[..., None] * f, axis=-1) / K; t.cor(MA); t.cor(MAE, t.n @ f < -.5); i = (r < 62) & (d @ f > -6 * K); t.cor(LA, i); t.cor(LAE, i & (r > 44) & (d[..., 1] > -10 * K)); return t.img
m.tubo('orelha', [(*(c + f * h * K), r * K, r * K) for h, r in ((-44, 0), (-40, 34), (-26, 60), (-4, 77), (12, 78), (18, 70), (12, 60), (2, 40), (-2, 0))], ore, 18, (0, 1, 0), True, 1.8, tampa=False)
# ---- gola vermelha em pontas
bs = [(-6, 768, 338), (26, 770, 340), (52, 780, 342), (74, 798, 342), (94, 822, 336), (112, 846, 320), (124, 870, 295), (128, 894, 262), (126, 908, 232)]; pt = [(-6, 778, 470), (36, 788, 410), (74, 802, 444), (96, 828, 396), (134, 862, 428), (138, 884, 368), (192, 946, 338), (150, 926, 292), (174, 962, 262)]
me = [tuple(np.array(a) * .5 + np.array(b) * .5 + (10, -10, 0)) for a, b in zip(bs, pt)]; chapa(m, 'tronco', [[p(*q) for q in l] for l in (bs, me, pt)], .016, lambda t: (t.cor(VM), t.cor(VME, t.r < .26), t.img)[-1], (.7, -.1, .7), True, 1.8)
# ---- pernas e dedos
def per(t): Y = R.Y(t.y); t.cor(LA); t.cor(LAE, t.n[..., 1] < -.4); manchas(t); t.cor(MA, Y > 446 + 14 * np.sin(R.X(t.z) / 15)); t.cor(MAE, (Y > 446) & (volta(t, 200) > .45)); return t.img
per0 = lambda t: (t.cor(LA), t.cor(MA, R.Y(t.y) > 440 + 14 * np.sin(R.X(t.z) / 15)), t.cor(MAE, (R.Y(t.y) > 446) & (volta(t, 200) > .45)), t.img)[-1]
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((84, 938, 330, 48, 64), (104, 928, 390, 64, 78), (114, 908, 450, 66, 72), (118, 892, 510, 68, 70), (120, 886, 560, 74, 76), (120, 886, 592, 74, 76), (120, 886, 601, 66, 68))], (468, 548), per0, 2., 14)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((92, 1186, 320, 56, 74), (112, 1200, 385, 74, 90), (118, 1226, 450, 70, 74), (122, 1244, 510, 68, 68), (124, 1244, 560, 74, 74), (124, 1244, 592, 74, 74), (124, 1244, 601, 66, 66))], (468, 548), per, 2., 14)
for o, a, X in (('mao', 120, 822), ('pe', 124, 1182)):
    for d, r, x in ((-47, 25, 8), (0, 29, 0), (47, 25, 8)): elip(m, o, p(a + d, X + x, 571), (r * K, 30 * K, 28 * K), creme, True, 11)
# ---- cauda em duas folhas
fol = lambda t: (t.cor(VM), t.cor(VME, t.c > .5), t.img)[-1]; w_ = (1, 0, .8)
for L_ in ([(0, 1226, 280, 7), (-4, 1212, 226, 34), (-6, 1226, 160, 44), (-4, 1252, 118, 28), (0, 1278, 88, 0)], [(0, 1230, 286, 7), (6, 1268, 252, 32), (10, 1318, 232, 42), (8, 1362, 204, 26), (4, 1398, 178, 0)]): lamina(m, 'cauda1', [(*q[:3], q[3] * K) for q in suave(np.array([(*p(a, X, Y), r) for a, X, Y, r in L_], float), 2)], .014, fol, w_, .016, False, 1.8)
elip(m, 'cauda1', p(0, 1226, 284), (15 * K,) * 3, marrom, False, 8)
anima_quadrupede(m, bote='mordida', mexe={'orelha': (3, 0, 4)})
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 62 * K, R.p(0, 0, 180)[1], .024); OV[1] = uni(OV[1] * V(1, .6, 1)); MED = rv.medidas('roscapata', OV[0], OV[1], KO, dict(y=L + .003, z=Kr.ponta(), l=.085, fim=.350, k=.24, teto=.500, pintada=0), iris=[[140, 240, 228], [44, 190, 182], [14, 110, 112]], longe=4.4); MED['olho'] = plano(OV, 16)
CARAS = rv.caras(dict(abre=1.55, bravo=1.35, pupila=.55, sorriso=.6, boca=.85), bravo=dict(bravo=1.8, boca=1.))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
