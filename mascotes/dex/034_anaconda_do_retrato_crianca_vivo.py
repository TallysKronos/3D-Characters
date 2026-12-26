"""034 Anaconda do retrato crianca, refeita do zero pela ficha: pescoco em S que nasce atras da roda, corpo inteirico, coleira e nos de corda, losangos creme e a pipa na fita que sobe da ponta do rabo; olho dourado de fenda e boca so em traco.
Medidas lidas na ficha com regua (1 ponto = .00307). Do 034 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from voo import *
from vivo import *
import serpente as sp
K = .00307
m = Mascote('Anaconda do retrato crianca', (1024, 1024), 9000, min_tri=300)
m.osso('tronco', None, (0, .10, 0)); m.osso('pescoco1', 'tronco', (0, .130, -.265)); m.osso('pescoco2', 'pescoco1', (0, .450, -.250)); m.osso('cabeca', 'pescoco2', (0, .690, .010)); OV = []
cara = sp.lente(m, [(135, 0, 0, 0), (136.5, 16, 18, -15), (140, 27, 30, -27), (146, 36, 40, -37), (154, 43, 48, -47), (163, 47.5, 53, -55), (173, 50, 58, -61), (180, 47, 61, -56), (187, 42, 62, -47), (194, 36, 60, -36), (201, 29, 55, -24), (208, 20, 48, -10), (213, 9, 39, 8), (215, 0, 26, 26)], K, (135, .935), 0, .040, 173,
    [(0, 186), (12, 181), (22, 176), (31, 173.5), (50, 173)], (.088, .092, .098, .74), (.095, .757, .040, .022), (.716, .024, .010), OV)
G = lambda g, y, r, k=1.: (.262 * k * np.sin(np.radians(g)), y, .315 * k * np.cos(np.radians(g)), r)
rolo = [G(142, .235, .020, 1.04), G(128, .195, .040, 1.02), G(108, .150, .058), G(82, .112, .070), G(52, .090, .077), G(22, .084, .080), G(-10, .084, .082), G(-42, .085, .084), G(-75, .088, .085), G(-108, .095, .086), G(-138, .115, .087)]
sobe = [(-.085, .165, -.312, .087), (-.012, .245, -.345, .087), (0, .340, -.330, .084), (0, .435, -.288, .079), (0, .520, -.215, .071), (0, .590, -.125, .062), (0, .655, -.058, .055), (0, .720, -.022, .056), (0, .790, .010, .062)]; P = rolo + sobe
c = sp.Corpo(m, ['tronco', 'pescoco1', 'pescoco2', 'cabeca'], [(-.03, .225, -.34), (0, .450, -.280), (0, .715, -.022)], P, [(-p[0], .10, -p[2]) for p in rolo] + [(.25, .15, 1), (.03, .1, 1), (0, -.1, 1), (0, -.6, 1), (0, -.8, 1), (0, -.7, 1), (0, -.4, 1), (0, -.2, 1), (0, -.1, 1)], .045)
s = lambda *q: c.perto(q); frente = s(*G(0, .084, 0)[:3]); nuca = s(0, .625, -.09); base = s(-.085, .165, -.312)
c.pele(sp.pele_ovais([(s(*G(88, .12, 0)[:3]), 122, .078, .042), (s(*G(-72, .088, 0)[:3]), 122, .092, .050), (s(*G(-128, .1, 0)[:3]), 124, .080, .048), (s(0, .335, -.33), 122, .085, .050), (s(0, .500, -.235), 122, .078, .042)], [(frente - .150, 116, .100, .034), (frente + .150, 116, .100, .034)], garganta=(s(0, .54, -.19), 9)), 13, 1.4)
cima = 82 if c.ponto(frente, 82)[0][0, 1] > .08 else -82; topo = s(0, .76, 0); bb = [s(*G(g, .1, 0)[:3]) for g in (104, 62, -58, -104)] + [s(0, .30, -.34), s(0, .46, -.27)]
c.vareta(s(*G(128, .195, 0)[:3]), topo, cima, .0125, sp.ouro, bb, 5); c.vareta(base, topo, -cima, .0125, sp.ouro, bb[-2:], 5)
# ---- coleira e nos
q, n = c.ponto(nuca, 0); i = np.abs(c.s - nuca).argmin(); sp.argola(m, 'pescoco2', c.X[i], uni(c.T[i] + V(0, 1.2, 0)), (.066, .074), .017, sp.vinho, 14, 6, (0, 0, 1)); sp.no_corda(m, 'pescoco2', q[0] + n[0] * .012, .048, (0, .1, 1), sp.vinho)
q, n = c.ponto(frente, 100 * np.sign(cima)); sp.no_corda(m, 'tronco', q[0] + n[0] * .010, .052, n[0], sp.vinho); no = V(*rolo[0][:3]); sp.no_corda(m, 'tronco', no, .044, (.5, .2, -.8), sp.vinho)
# ---- fita e pipa
f = suave([(*no, .012), (.225, .315, -.235, .022), (.315, .385, -.215, .025), (.352, .470, -.195, .025), (.312, .550, -.180, .024), (.330, .630, -.170, .017)], 3); u = rabiola(m, 'fita', 'tronco', [tuple(x) for x in f], sp.vinho, (0, 5, 10), 6, .28)
sp.losango(m, u, (.338, .762, -.170), .086, .146, .014, '24452f', 'feefc8', .069, .117)
for y in (.632, .892): sp.losango(m, u, (.338, y, -.170), .023, .032, .018, 'fcc440', 'fcc440', .01, .01)
anima_rasteja(m, mexe={'fita1': (3, 0, 4), 'fita2': (3, 0, 5)}, extra=dict(queda=lambda f: {'fita1': (0, 0, -62 * min(1, f / .6) ** 2), 'fita2': (0, 0, -16 * min(1, f / .6) ** 2), 'fita3': (0, 0, -12 * min(1, f / .6) ** 2)}))
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 26, .035, .022; OC, NO = rv.pousa(m, cara, .063, .786, .018); OV[:] = [OC, NO, *eixos(NO, GIRO), A, B]
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'fcc440', 'feefc8', '08100b', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('anaconda_crianca', OC, NO, KO, iris=[[255, 212, 72], [250, 192, 48], [206, 142, 30]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8); pinta = sp.palpebra(m, pinta, cara)
CARAS = rv.caras(dict(abre=1.75, bravo=.4, pupila=.58, boca=0, sorriso=0), animado=dict(pupila=.9), bravo=dict(bravo=1.), assustado=dict(pupila=.45), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c_ in CARAS.values(): c_['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
