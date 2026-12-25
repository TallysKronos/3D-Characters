"""040 Avelince, bebe: lince-pipa de asas de vareta."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from voo import *

PELO, AMX, OSSO, TINTA = rampa('a4948c', 'cfbfba', 'f2eae4', 'fffaf6'), rampa('46203a', '6a2e50', '8a4068', 'a45884'), rampa('c0a080', 'e4ccac', 'fbecdd', 'fff8ec'), rampa('1c1018')
m = Mascote('Avelince bebe', (512, 512), 1700)
m.osso('cabeca', None, (0, .62, 0)); m.osso('asa', 'cabeca', (.125, .700, -.005), True); m.osso('ponta', 'asa', (.180, .880, -.030), True)
def cara(t):
    a, y = abs(t.x), t.y; fr = t.u < .56; t.cor(PELO, luz=t.luz * .5 + .42); t.cor(PELO, fr & (poli(a, y, [(-.01, .74), (.012, .83), (.06, .76), (.03, .70)]) | poli(a, y, [(.10, .57), (.28, .59), (.15, .60)]) | poli(a, y, [(-.01, .44), (.05, .52), (.02, .53), (-.01, .50)])), luz=.42); t.cor(AMX, ~fr & (y < .60), luz=.45)
    olhar(t, (.070, .616, .078), (.36, .02, .93), .037, .030, (rampa('5c2480'), rampa('b060d8')), bravo=.22, cilio=.7, palpebra=.88, pupila=.18, alta=2.8, tam=.66)
    t.cor(AMX, (t.z > .10) & poli(a, y, [(-.01, .556), (.003, .556), (.013, .572), (-.01, .574)]), luz=.5); t.cor(TINTA, (t.z > .06) & (a < .024) & (abs(y - .546 + .008 * np.sin(np.pi * a / .024)) < .003), luz=0.); return t.img
molde(m, 'cabeca', [[(0, .820, -.005)] * 6,
    [(0, .720, .048), (.045, .720, .042), (.108, .714, .004), (.112, .714, -.010), (.050, .720, -.034), (0, .720, -.042)], [(0, .640, .084), (.060, .640, .076), (.185, .632, -.022), (.188, .630, -.036), (.080, .635, -.055), (0, .635, -.062)],
    [(0, .592, .102), (.056, .592, .084), (.278, .580, -.090), (.278, .576, -.095), (.080, .588, -.060), (0, .588, -.066)], [(0, .564, .130), (.020, .562, .114), (.170, .556, -.020), (.168, .554, -.032), (.070, .556, -.050), (0, .556, -.058)],
    [(0, .528, .108), (.026, .528, .092), (.095, .524, .012), (.095, .522, -.016), (.050, .524, -.038), (0, .524, -.044)], [(0, .438, .008)] * 6], cara, 1.6)
am = liso(AMX, .08); os_ = lambda t: (t.cor(OSSO, luz=t.luz * .5 + .42), t.img)[-1]
A, B, B2, C, D = (.125, .700, -.005), (.172, .790, .0), (.180, .880, -.030), (.140, .975, -.085), (.075, 1.055, -.170); varal(m, 'asa', [A, B, B2], .015, os_); vareta(m, 'ponta', B2, C, .014, os_, True); m.cone('ponta', C, D, .015, os_, 4, True)
bola(m, 'asa', A, .029, am, True); bola(m, 'asa', B2, .021, am, True, 5); bola(m, 'ponta', C, .023, am, True, 5)
def vela(t):
    x, y = t.x, t.y; r = np.hypot(x - .13, (y - .84) * .95); t.cor(PELO, luz=.84 - .16 * (y < .80 - .1 * x)); t.cor(AMX, (y > .845 + .35 * (x - .20) - 1.2 * np.clip(.20 - x, 0, 1)) & (x < .36), luz=.56); t.cor(AMX, (y < .735 - .22 * (x - .14)), luz=.45); return t.img
tr = lambda t: (vela(t), (t.img * .78).astype(np.uint8) // 8 * 8)[-1]
E1, E2, E3, M1 = (.420, .845, -.210), (.310, .625, -.135), (.190, .672, -.050), (.300, .755, -.140)
pano(m, 'asa', [A, B, B2, M1, E2, E3], vela, tr, dens=1.2); pano(m, 'ponta', [B2, C, (.262, .935, -.130), (.330, .905, -.170), E1, M1], vela, tr, dens=1.2)
bola(m, 'cabeca', (0, .438, .008), .028, am); u = rabiola(m, 'cauda', 'cabeca', [(0, .430, .008, .012), (0, .350, -.002, .012), (0, .270, -.030, .012), (0, .195, -.085, .012)], am, (0, 1, 2), 5, 1.); bola(m, u, (0, .185, -.092), .026, am)
for s in (1, -1): folha(m, u, (0, .185, -.095), (.055 * s, .010, -.200), .085, liso(PELO, .12), liso(PELO, -.12), (0, .5, 1), .55, False)
anima_voa(m, .06, 24)
if __name__ == '__main__': salva(m, __file__)
