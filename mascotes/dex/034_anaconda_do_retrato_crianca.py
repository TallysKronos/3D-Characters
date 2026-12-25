"""034 Anaconda do retrato, crianca: serpente enrolada que solta uma pipa."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from anaconda import *

m = Mascote('Anaconda do retrato crianca', (512, 512), 2200)
m.osso('tronco', None, (0, .10, 0)); m.osso('pescoco1', 'tronco', (0, .130, -.265)); m.osso('pescoco2', 'pescoco1', (0, .450, -.250)); m.osso('cabeca', 'pescoco2', (0, .690, .010))
G = lambda g, R, y, r: (R * np.sin(np.radians(g)), y, R * np.cos(np.radians(g)), r)
rolo = [G(-160, .345, .045, .024), G(-135, .325, .055, .044), G(-105, .300, .068, .060), G(-72, .280, .078, .072), G(-36, .262, .086, .081), G(0, .252, .090, .086), G(36, .250, .090, .087), G(72, .250, .090, .087), G(108, .255, .092, .086), G(144, .262, .110, .085)]
sobe = [(0, .185, -.310, .083), (0, .300, -.345, .080), (0, .410, -.320, .076), (0, .505, -.235, .070), (0, .580, -.130, .062), (0, .650, -.040, .054), (0, .715, .010, .046)]; pts = rolo + sobe
cobra(m, [('tronco', 0, 10), ('pescoco1', 10, 13), ('pescoco2', 13, 16)], pts, [(-p[0], .12, -p[2]) for p in rolo] + [(0, .1, 1), (0, .1, 1), (0, -.4, 1), (0, -.8, 1), (0, -.8, 1), (0, -.6, 1), (0, -.3, 1)], pele((.13, .25, .47, .60, .73, .87), 13, .042), 10, 1.2)
cabeca(m); aumenta(m, 'cabeca', .92, (0, .800, .02), (0, .755, .045))
no_flor(m, 'pescoco2', (0, .632, .022), .030, .024, v, (0, .3, 1)); no_flor(m, 'tronco', (0, .110, .340), .036, .028, v, (0, .2, 1)); no_flor(m, 'tronco', G(-163, .350, .050, 0)[:3], .028, .024, v, (0, .3, -1))
cl = lambda t: (t.cor(CR, luz=.78), t.img)[-1]
for s in (1, -1): m.placa('tronco', [(.045 * s, .110, .342), (.115 * s, .145, .330), (.195 * s, .110, .272), (.115 * s, .070, .328)], cl, cl, (0, 0, 1), livre=True)
u = rabiola(m, 'fita', 'tronco', [(-.115, .060, -.345, .016), (-.220, .160, -.370, .024), (-.320, .270, -.330, .026), (-.345, .400, -.270, .026), (-.300, .510, -.230, .024), (-.330, .610, -.210, .014)], v, (0, 2, 4), 5, .4)
losango(m, u, (-.330, .765, -.210), .085, .145, VERDE, CR, borda=.016); ouro = liso(OURO, .1)
for y in (.615, .915): m.tubo(u, [(-.330, y + .030, -.210, 0, 0), (-.330, y, -.210, .022, .014), (-.330, y - .030, -.210, 0, 0)], ouro, 4, livre=True)
anima_rasteja(m, mexe={'fita1': (3, 0, 4), 'fita2': (3, 0, 5)}, extra=dict(queda=lambda f: {'fita1': (0, 0, 62 * min(1, f / .6) ** 2), 'fita2': (0, 0, 16 * min(1, f / .6) ** 2), 'fita3': (0, 0, 12 * min(1, f / .6) ** 2)}))
if __name__ == '__main__': salva(m, __file__)
