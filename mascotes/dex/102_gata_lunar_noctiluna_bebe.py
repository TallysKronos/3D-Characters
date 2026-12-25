"""102 Noctiluna bebe: rosto de gata em losango fofo, lua na testa, orelhas de vela, rabiola de lua com pingente."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from noctiluna import *
from cenas import *
from pele import Pele

m = Mascote('NoctilunaBebe', (512, 512), 3400, min_tri=300)
m.osso('cabeca', None, (0, .62, 0)); m.osso('orelha', 'cabeca', (.150, .745, 0), True); p = Pele(m, 1700, .0105, .03); face, _ = pipa_gata(m, p)
p.faz(lambda t: face(t).img, [((0, .62, .14), .20, 2.4)]); nozinho(m, 'cabeca', (0, .386, 0), .046)
m.osso('cauda1', 'cabeca', (0, .360, 0)); P = [(0, .375, 0, .018), (-.010, .325, 0, .027), (.006, .270, 0, .035), (.052, .230, 0, .038), (.110, .236, 0, .036), (.148, .284, 0, .027), (.146, .340, 0, .016), (.116, .378, 0, 0)]; T = uni(np.gradient(np.array(P)[:, :3], axis=0)); m.tubo('cauda1', [(*q[:3], q[3], q[3] * .8) for q in P], ng, 9, livre=True, tampa=False, tang=T, corte=[np.cross(t, V(0, 0, 1)) for t in T])
m.osso('cauda2', 'cauda1', (.046, .240, 0)); [m.tubo('cauda2', [(.046 + d, .278 - .026 * i, 0, .024, .024), (.046 - d, .261 - .026 * i, 0, .031, .031), (.046 + d, .244 - .026 * i, 0, .024, .024)], mg, 8, livre=True) for i, d in enumerate((.005, -.005, .005))]; pingente(m, 'cauda2', (.046, .200, 0), .200, .062)
orel = lambda z, x=0: par('orelha', x, 0, z)
def cacada(Z):                                                             # concept: persegue a ponta da propria sombra
    g = lambda x, y, r, z, s, o, f: {'cabeca': (x, y, r), 'pos': (0, 0, z), 'salto': s, **orel(o, -o), 'cauda1': (f, 0, 0), 'cauda2': (f * .8, 0, 0)}
    return cena((0, Z), (.17, g(-14, 20, 18, -.12, .26, 12, -16)), (.28, g(-20, 26, 24, -.18, .30, 16, -22)), (.38, g(26, -20, -30, .24, .10, -16, 34), 'bate'), (.47, g(20, -14, -24, .26, .12, -10, 20)), (.57, g(24, 26, 34, .32, .10, -16, 36), 'bate'), (.66, g(16, 16, 22, .30, .12, -8, 18)), (.84, g(-8, 0, 0, .10, .22, 8, -8)), (1, Z))
def deriva(Z):
    def f(t): u = lambda d=0.: 2 * np.pi * (t + d); return {'cabeca': (13 + 3 * np.cos(2 * u()), 8 * np.sin(u()), 14 * np.sin(u())), 'pos': (.03 * np.sin(u(-.08)), 0, 0), 'salto': .15 + .030 * np.cos(2 * u()), **orel(4 * np.cos(2 * u(-.2)), -4), 'cauda1': (18, 0, 16 * np.sin(u(-.15))), 'cauda2': (8, 0, 22 * np.sin(u(-.30)))}
    return f
anima_voa(m, .14, 0, golpe='mergulho', queda='costas', cenas=dict(ataque=cacada, andar=deriva), tempos=dict(ataque=1.4, andar=1.2), mexe={'orelha': (3, 0, 3)})
if __name__ == '__main__': salva(m, __file__)
