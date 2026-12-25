"""097 Galhim com rosto vivo: cabeca de veadinho em bola com focinho fino, olhar timido, mandibula e 10 caras. O resto vem de 097_galhim.py com o acabamento de refina.py; o original nao muda."""
import os, sys, importlib
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina
refina.liga('097_galhim', sem=('olho',))
import rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import *
from medidas import lamina
base = importlib.import_module('097_galhim'); m = base.m; c1 = lambda h: rampa(h); m.pecas.pop(rv.peca(m, base.cara))
PE, PEE, PEC, CR, CRE, SOBR, NARIZ = map(c1, ('e6954a', 'bc702c', 'f4ac64', 'fde8cc', 'e6c49c', '643420', '241210')); BOCA, GOELA, LING = map(c1, ('8a3038', '4a1420', 'f08890'))
E, L = .737, .719; K = rv.Cranio([rv.massa((0, .800, .145), (.114, .105, .105, .112, .100)), rv.massa((.046, .738, .175), (.058, .046, .046, .072, .09)), rv.massa((0, E, .250), (.036, .031, .034, .078, .11))], E, L, .256, ceu=.012, solda=8)
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; f = z > .13; t.cor(PE); t.cor(PEE, (z < .10) & (y < .745)); t.cor(PEC, (z > .16) & (y > .815) & (a < .020))
    t.cor(CR, f & poli(a, y, [(-.01, .744), (.012, .746), (.017, .775), (.030, .812), (.054, .840), (.084, .832), (.104, .800), (.125, .760), (.125, .60), (-.01, .60)])); t.cor(CRE, f & (y < .708) & (z < .26)); t.cor(CR, (z > .09) & (z <= .13) & (y < .75))
    q, w = a - .056, y - .862 + .42 * (a - .056); t.cor(SOBR, f & ((q / .021) ** 2 + ((w + 5 * q * q) / .0050) ** 2 < 1)); d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .272)); return t.img
K.molda(m, molde, cabeca, [.046, .080, .105, .135, .165, .190, .215, .238, .257, .268, .280, .294], 2.4); m.pecas[-1]['P'][0] = (0, .800, .045)
m.osso('queixo', 'cabeca', (0, .717, .240))
def queixo(t): t.cor(CR); t.cor(CRE, (t.y < .710) & (t.z < .275)); d = (t.u < .297) & (t.z < K.zl - .006); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .272)); return t.img
K.mandibula(m, molde, queixo, [.238, .257, .270, .284, .298], 1.6, fundo=.009)
m.tubo('queixo', [(0, .711, .255, .020, .004), (0, .712, .275, .021, .005), (0, .712, .295, .014, .004), (0, .711, .305, 0, 0)], lambda t: t.cor(LING).img, 8, (0, 1, 0))
m.tubo('cabeca', [(0, .744, .311, .009, .006), (0, .748, .320, .0165, .011), (0, .745, .329, .012, .008), (0, .741, .330, 0, 0)], lambda t: t.cor(NARIZ).img, 8, livre=True)
# rosa das orelhas e das bandeirinhas (a paleta automatica confunde com o creme) e tufos da bochecha em ponta
ROSA, ROSAE = c1('fcb8ac'), c1('dc7c7c')
def ore(t): t.cor(PE); d = (t.u < .40) & (t.v > .16) & (t.v < .93); t.cor(ROSA, d); t.cor(ROSAE, d & (t.u > .25)); return t.img
for q in m.pecas:
    if q['pinta'] is base.ore: q['pinta'] = ore
    elif q['osso'].startswith('cabeca') and 'placa' in q: q['pinta'] = lambda t: t.cor(ROSAE).img
m.pecas = [q for q in m.pecas if q['pinta'] is not base.cr or q['osso'] != 'cabeca']
for a_, b_, w in (((.088, .752, .150), (.158, .706, .105), .024), ((.076, .728, .160), (.120, .690, .080), .022)): lamina(m, 'cabeca', [(*a_, w * .9), (*(V(*a_) * .5 + V(*b_) * .5 + V(.008, 0, .006)), w), (*b_, .002)], .010, lambda t: t.cor(CR).img, (.6, .1, .8), .008, True)
rv.separa_forro(m); OL, NO = rv.pousa(m, cabeca, .063, .784, .020)
MED = rv.medidas('galhim', OL, NO, .275, dict(y=L + .002, z=K.ponta(), l=.045, fim=.268, k=.14, teto=.735, pintada=0), iris=[[206, 122, 60], [150, 80, 36], [70, 34, 16]], longe=4.4)
CARAS = rv.caras(dict(bravo=-.25, sorriso=.1), animado=dict(sorriso=1))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS) else 1)
