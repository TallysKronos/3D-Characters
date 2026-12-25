"""047 Azulim com rosto vivo: passarinho-pipa de olho grande e escuro, bico curto que abre e 10 caras. O corpo vem de 047_azulim.py sem o olho e o bico antigos; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
refina.liga('047_azulim', sem=('olho', 'cor'))
from lowpoly import Mascote, V, rampa, uni
rv.avesso(Mascote)
Mascote.tubo = lambda s, osso, aneis, pinta, *a, **k: (refina.tubo0 if pinta is cara else refina.tubo)(s, osso, aneis, pinta, *a, **k)      # a pipa continua de quinas, dentro das varetas
from voo import *
from feras import *
c1 = lambda h: rampa(h); AZ, AZE, CR, CRE, TEAL, OURO, OUROE, BOCA, LING = map(c1, ('1c6cf0', '1450c4', 'fdebd3', 'e8cdae', '4cc4ac', 'fcb82c', 'd88c1c', '9c2c34', 'f08c80'))
def cara(t):
    a, y = abs(t.x), t.y; fr = t.u < .5; t.cor(AZ); t.cor(AZE, ~fr & (y < .65)); t.cor(CR, fr & (y < .655 + .95 * a) & (y > .432 + .62 * a)); t.cor(CRE, fr & (y < .655 + .95 * a) & (y > .432 + .62 * a) & (y < .470 + .62 * a) & (t.x > 0)); t.cor(AZE, fr & (y <= .432 + .62 * a) & (a < .004)); t.cor(TEAL, fr & (y < .400) & (a > .03)); return t.img
FORA = ("m.tubo('cabeca', [(0, .606",); src = open(AQUI + '/047_azulim.py', encoding='utf8').read().split('\n'); assert sum(l.startswith(FORA) for l in src) == 1
corpo = '\n'.join(l for l in src if not l.startswith(FORA)); assert corpo.count("pipa(m, 'cabeca'") == 1
base = types.ModuleType('azulim_corpo'); base.__file__ = AQUI + '/047_azulim.py'; base.CARA = cara; exec(compile(corpo.replace("pipa(m, 'cabeca'", "cara = CARA; pipa(m, 'cabeca'"), base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 6000; m.atlas = (1024, 1024)
m.tubo('cabeca', [(0, .600, .076, .044, .018), (0, .602, .100, .038, .018), (0, .600, .128, .024, .014), (0, .590, .156, .008, .006), (0, .586, .162, 0, 0)], lambda t: (t.cor(OURO), t.cor(OUROE, t.y < .594), t.cor(BOCA, (t.u > .72) & (t.z < .150)), t.img)[-1], 12, (0, 1, 0))
rv.margem(m); m.osso('queixo', 'cabeca', (0, .590, .070))
m.tubo('queixo', [(0, .583, .078, .038, .013), (0, .582, .102, .032, .013), (0, .581, .128, .019, .010), (0, .582, .150, 0, 0)], lambda t: (t.cor(OUROE), t.cor(LING, t.u < .30), t.img)[-1], 12, (0, 1, 0))
OL, NO = V(.088, .628, .080), uni(V(.30, .02, .95)); MED = rv.medidas('azulim', OL, NO, .44, iris=[[150, 84, 44], [84, 42, 22], [34, 16, 12]], longe=4.4); MED['olho'][2] = [round(1.12 * x, 5) for x in MED['olho'][2]]; MED['olho'][3] = [round(x, 5) for x in MED['olho'][3]]
CARAS = rv.caras(dict(abre=2.0, bravo=0, boca=1, pupila=1.15), feliz=dict(boca=.8), triste=dict(boca=.1), desconfiado=dict(boca=.05), dormindo=dict(boca=0))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cara, MED, CARAS, tudo=True) else 1)
