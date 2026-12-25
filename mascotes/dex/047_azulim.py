"""047 Azulim: passarinho-pipa de rabiola de nuvem."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from azulao import *

m = Mascote('Azulim', (512, 512), 1900); LING = rampa('b83c30', 'ec7464', 'fca494')
m.osso('cabeca', None, (0, .60, 0)); m.osso('asa', 'cabeca', (.215, .650, -.010), True); m.osso('crista', 'cabeca', (0, .820, 0))
def cara(t):
    a, y = abs(t.x), t.y; fr = t.u < .5; t.cor(AZ, luz=t.luz * .5 + .34 - .1 * ~fr); t.cor(CRE, fr & (y < .650 + .95 * a) & (y > .432 + .62 * a), luz=t.luz * .3 + .60); t.cor(TEAL, fr & (y < .400) & (a > .03), luz=.6); t.cor(AZ, fr & (y > .70) & (a < .035), luz=.95)
    olhar(t, (.084, .628, .078), (.34, .02, .94), .036, .048, (rampa('2c1408'), rampa('5c3014')), bravo=.05, cilio=.45, tam=.84, pupila=.36, dx=-.06); return t.img
pipa(m, 'cabeca', [(.820, 0, .0, .0), (.735, .110, .062, -.055), (.650, .213, .092, -.095), (.560, .150, .096, -.140), (.450, .068, .070, -.070), (.340, 0, .03, .03)], cara, 8, 1.6)
m.tubo('cabeca', [(0, .606, .082, .040, .018), (0, .604, .118, .026, .014), (0, .590, .158, 0, 0)], ou, 6, (0, 1, 0)); m.tubo('cabeca', [(0, .578, .082, .030, .014), (0, .560, .112, .020, .012), (0, .548, .124, 0, 0)], lambda t: (t.cor(OURO, luz=.35), t.cor(LING, t.u < .45, luz=.6), t.img)[-1], 6, (0, 1, 0))
T, L, Q = (0, .820, .0), (.213, .650, -.004), (0, .340, .030); no = lambda t: (t.cor(AZ, luz=t.luz * .6 + .34), t.cor(AZ, abs(((t.y * 40 + t.u * .8) % 1) - .5) > .40, luz=.05), t.img)[-1]
varal(m, 'cabeca', [T, L, Q], .012, ou); bola(m, 'cabeca', L, .034, no, True, 7); bola(m, 'cabeca', T, .036, no, n=7); bola(m, 'cabeca', Q, .036, no, n=7)
folha(m, 'crista', T, (.062, 1.000, -.060), .125, azul, liso(AZ, -.1), (-.2, 0, 1), .62, False); folha(m, 'crista', (.120, .735, -.010), (.345, .780, -.030), .105, papel, liso(TEAL), (0, 0, 1), .62, False)
O = (.215, .650, -.012)
def asa(t):
    r, g = np.hypot(t.x - .215, t.y - .650), np.degrees(np.arctan2(t.y - .650, t.x - .215)); k = (g / 27) % 1; t.cor(CRE, luz=.70 + .16 * (k > .5)); t.cor(AZ, (r > .186 - .040 * np.sin(k * np.pi)) & (g < -8), luz=.60); t.cor(AZ, (g > 4) & (r > .06), luz=.62); t.cor(AZ, abs(k - .02) < .035, luz=.5)
    caracol(t, t.x - .325, t.y - .632, .036); return t.img
W = lambda *q: [O] + [(.215 + r * np.cos(np.radians(g)), .650 + r * np.sin(np.radians(g)), -.012 - r * .16) for r, g in q]
for q in (((.20, 16), (.22, 6), (.215, -12), (.185, -22)), ((.185, -22), (.225, -34), (.210, -50), (.180, -53)), ((.180, -53), (.215, -64), (.200, -80), (.140, -88))): m.placa('asa', W(*q), asa, liso(AZ, -.12), par=True, dens=1.5)
pena(m, 'asa', O, (.365, .835, -.040), .105, azul, liso(AZ, -.12)); vareta(m, 'asa', (.200, .640, .0), (.275, .748, -.010), .014, ou, True)
sd = lambda t: (t.cor(AZ, luz=t.luz * .5 + .42), t.img)[-1]
for n_, s in (('fitaA', 1), ('fitaB', -1)): rabiola(m, n_, 'cabeca', [(.006 * s, .335, .02, .014), (.062 * s, .285, .02, .024), (.076 * s, .220, .01, .024), (.045 * s, .160, .0, .020), (.006 * s, .128, .0, .012)], sd, (0, 2), 5, .4)
bola(m, 'fitaA2', (0, .125, 0), .026, no, n=6); nuvem(m, 'fitaA2', (0, .062, .012), .094)
anima_voa(m, .06, 26, mexe={'crista': (4, 0, 3)})
if __name__ == '__main__': salva(m, __file__)
