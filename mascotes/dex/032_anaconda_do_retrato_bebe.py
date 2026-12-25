"""032 Anaconda do retrato, bebe: cobrinha em C que flutua, com rabiola de losango."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from anaconda import *

m = Mascote('Anaconda do retrato bebe', (512, 512), 1900)
m.osso('tronco', None, (-.09, .50, 0)); m.osso('pescoco', 'tronco', (-.13, .68, 0)); m.osso('cabeca', 'pescoco', (0, .80, .02))
cabeca(m)
C = V(.045, .615, 0); pts = [(0, .800, .0, .045), (-.060, .755, .0, .066), (-.130, .695, .0, .092), (-.172, .610, .0, .110), (-.168, .515, .0, .114), (-.115, .432, .0, .108), (-.030, .392, .0, .096), (.055, .398, .0, .078), (.120, .428, .0, .056), (.165, .455, .0, .036)]
cobra(m, [('pescoco', 0, 2), ('tronco', 2, 9)], pts, [C - V(*p[:3]) for p in pts], pele((.36, .70), 5.2), 10, 1.3)
no_flor(m, 'tronco', (.175, .455, .030), .034, .028, v, (.2, 0, 1)); no_flor(m, 'tronco', (.175, .455, -.030), .030, .026, v, (.2, 0, -1))
u = rabiola(m, 'fita', 'tronco', [(.180, .430, 0, .020), (.190, .365, 0, .022), (.145, .300, 0, .022), (.108, .250, 0, .020), (.100, .205, 0, .014)], v, (0, 2), 5, .5); losango(m, u, (.100, .115, .004), .056, .095, CR, VERDE, borda=.020)
anima_voa(m, .05, golpe='giro', mexe={'pescoco': (4, 0, 5), 'cabeca': (3, 0, 0)})
if __name__ == '__main__': salva(m, __file__)
