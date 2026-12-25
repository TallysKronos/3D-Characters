"""156 Pavioz com rosto vivo: morceguinho-pipa de olho vermelho em fenda, bico de osso curvo com a parte de baixo que abre e 10 caras. O corpo vem de 156_pavioz.py sem o bico e o olho antigos; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import *
from feras import *
FORA = ("m.tubo('corpo'",); src = open(AQUI + '/156_pavioz.py', encoding='utf8').read().split('\n'); assert sum(l.startswith(FORA) for l in src) == 1
base = types.ModuleType('pavioz_corpo'); base.__file__ = AQUI + '/156_pavioz.py'; exec(compile('\n'.join(l for l in src if not l.startswith(FORA)).replace('t.cor(ROXO, t.beira < .006, luz=.25)', 't.cor(ROXO, (t.beira < .006) & (t.c > .08), luz=.25)'), base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 6000
c1 = lambda h: rampa(h); RX, RXE, RXC, OS, OSE, TINTA, BOCA, GOELA = map(c1, ('4e2742', '381a32', 'c9a89c', 'fcead6', 'dcb9a0', '1a0c16', '9a2c40', '4c1020'))
GIRO, KO, OL, NO = np.radians(17), .37, V(.093, .642, .060), uni(V(.34, .18, .92))
MED = rv.medidas('pavioz', OL, NO, KO, iris=[[248, 74, 84], [222, 36, 56], [150, 14, 40]], longe=4.4); _, _, LA, AL = map(np.array, MED['olho']); LA, AL = LA * np.cos(GIRO) + AL * np.sin(GIRO), AL * np.cos(GIRO) - LA * np.sin(GIRO); MED['olho'][2:] = [[round(float(x), 5) for x in v] for v in (LA, AL)]
def cara(t):
    a, y = abs(t.x), t.y; t.cor(RX); t.cor(RXE, (t.x > 0) & (y > .690 - .1 * a) & (a < .10)); d = (np.stack([a, y, t.z], -1) - OL) / KO; u, v = d @ LA, d @ AL
    t.cor(RXC, poli(u, v, [(-.070, .105), (.020, .160), (.070, .172), (.010, .125)]))
    t.cor(TINTA, poli(u, v, [(.085, .036), (.150, .052), (.235, .084), (.190, .030), (.140, -.008), (.118, -.012)]) | poli(u, v, [(-.112, -.040), (-.150, -.052), (-.205, -.096), (-.150, -.084), (-.112, -.074)])); return t.img
base.cara = cara                                                         # a chapa da testa chama a pintura pelo nome
def bico(t): t.cor(OS); t.cor(OSE, t.u > .26); t.cor(BOCA, (t.u > .76) & (t.y < .590)); return t.img
m.tubo('corpo', [(0, .728, .056, .004, .005), (0, .670, .096, .028, .028), (0, .610, .122, .050, .044), (0, .582, .140, .036, .031), (0, .548, .158, .018, .017), (0, .512, .160, 0, 0)], bico, 8, tampa=False, dens=1.6)
m.osso('queixo', 'corpo', (0, .592, .090))
def baixo(t): t.cor(OSE); t.cor(BOCA, t.u < .26); return t.img
m.tubo('queixo', [(0, .598, .104, .034, .020), (0, .572, .114, .028, .020), (0, .548, .126, .015, .013), (0, .530, .134, 0, 0)], baixo, 8, dens=1.3)
CARAS = rv.caras(dict(abre=.66, bravo=.42, olharY=-.6, pupila=.55), animado=dict(abre=1.05, bravo=0, pupila=.7), bravo=dict(abre=.62, bravo=.9, olharY=-.9, pupila=.45), triste=dict(abre=.85, bravo=-.6), assustado=dict(abre=1.2, bravo=-.2, pupila=.4), desconfiado=dict(abre=.45, olharY=-.8, pupila=.5), piscadinha=dict(abre=.8, bravo=.2, olharY=-.5), ferido=dict(olharY=-.8))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cara, MED, CARAS, tudo=True) else 1)
