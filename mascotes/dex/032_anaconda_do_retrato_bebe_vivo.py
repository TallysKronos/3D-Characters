"""032 Anaconda do retrato bebe, refeita do zero pela ficha: cabeca em lente com coroa dourada, corpo em C grosso e inteirico, vareta de tres contas, no de corda e pipa na ponta; olho dourado de fenda e boca so em traco.
Medidas lidas na ficha com regua (1 ponto = .00228). Do 032 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from voo import *
from vivo import *
import serpente as sp
K = .00228; W = lambda x, y, z=0.: ((x - 748) * K, 1. - (y - 68) * K, z)
m = Mascote('Anaconda do retrato bebe', (1024, 1024), 8000, min_tri=300)
m.osso('tronco', None, (-.09, .50, 0)); m.osso('pescoco', 'tronco', (-.13, .68, 0)); m.osso('cabeca', 'pescoco', (0, .80, .02)); OV = []
cara = sp.lente(m, [(68, 0, -8, -8), (70, 28, 20, -36), (75, 48, 42, -54), (83, 65, 60, -68), (94, 79, 74, -80), (107, 90, 86, -90), (121, 97, 95, -97), (130, 92, 97, -88), (140, 83, 98, -76), (150, 72, 98, -62), (160, 59, 96, -46), (170, 44, 88, -26), (180, 25, 74, 5), (187, 8, 60, 38), (188, 0, 50, 50)], K, (68, 1.), 0, 0, 121,
    [(0, 148), (20, 139), (38, 131), (58, 122.5), (97, 121)], (.080, .124, .118, .74), (.078, .806, .050, .027), (.762, .019, .008), OV)
C = [(738, 160, 24), (716, 178, 30), (690, 206, 40), (670, 238, 48), (666, 270, 51), (680, 304, 52), (708, 328, 48), (740, 336, 40), (770, 331, 31), (797, 320, 22), (812, 312, 10)]; P = [(*W(x, y), r * K) for x, y, r in C]; centro = V(*W(775, 235))
c = sp.Corpo(m, ['cabeca', 'pescoco', 'tronco'], [P[0][:3], (-.13, .68, 0)], P, [centro - V(*p[:3]) for p in P], .045)
s1, s2 = c.perto(W(666, 266)), c.perto(W(706, 330)); c.pele(sp.pele_ovais([(s1 - .012, 128, .088, .050), (s2 + .035, 130, .090, .048)], garganta=(0, .13)), 14, 1.5); fim = c.perto(W(800, 320)); bb = [c.perto(W(*q)) for q in ((688, 208), (672, 283), (738, 336))]
for g in (82, -82): c.vareta(.02, fim, g, .0165, sp.ouro, bb, 6)
sp.no_corda(m, 'tronco', W(810, 308), .064, (0, 0, 1), sp.vinho)
fi = suave([(*W(817, 326), .016), (*W(822, 350), .0165), (*W(806, 376), .0165), (*W(782, 396), .0165), (*W(769, 425), .015)], 2); u = rabiola(m, 'fita', 'tronco', [tuple(q) for q in fi], sp.vinho, (0, 4), 6, .45)
sp.losango(m, u, W(775, 456), .057, .096, .014, 'feefc8', '24452f', .030, .050)
anima_voa(m, .05, golpe='giro', mexe={'pescoco': (4, 0, 5), 'cabeca': (3, 0, 0)})
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 30, .050, .029; OC, NO = rv.pousa(m, cara, .098, .829, .026); OV[:] = [OC, NO, *eixos(NO, GIRO), A, B]
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'fcc440', 'feefc8', '08100b', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('anaconda_bebe', OC, NO, KO, iris=[[255, 208, 84], [244, 186, 64], [206, 142, 34]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8); pinta = sp.palpebra(m, pinta, cara)
CARAS = rv.caras(dict(abre=1.75, bravo=.4, pupila=.58, boca=0, sorriso=0), animado=dict(pupila=.9), bravo=dict(bravo=1.), assustado=dict(pupila=.45), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c_ in CARAS.values(): c_['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
