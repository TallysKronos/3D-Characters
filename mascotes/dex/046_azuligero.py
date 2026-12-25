"""046 Azuligero: ave-dragao comprida que voa deitada."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from azulao import *

m = Mascote('Azuligero', (512, 512), 2500); Y = .42
m.osso('tronco', None, (0, Y, 0)); m.osso('cabeca', 'tronco', (0, Y + .030, .200)); m.osso('crista', 'cabeca', (0, Y + .140, .330)); m.osso('asa', 'tronco', (.075, Y + .045, .130), True); m.osso('ponta', 'asa', (.300, Y + .100, .090), True); m.osso('perna', 'tronco', (.040, Y - .020, -.270), True)
garca(m, 'cabeca', (0, Y + .085, .370), .95); crista(m, (0, Y + .148, .345), [((0, Y + .260, .130), False), ((.060, Y + .215, .140), True), ((.095, Y + .170, .190), True)], .060)
def corpo(t): k = (t.v * 5) % 1; w = abs(k - .5) * 2; t.cor(CRE, luz=t.luz * .5 + .44 - .14 * (k > .5)); t.cor(AZ, t.u < .40 + .16 * w, luz=t.luz * .4 + .36 + .1 * (k > .5)); t.cor(TEAL, (t.u > .74 + .3 * w), luz=.55); return t.img
m.tubo('cabeca', [(0, Y + .070, .330, .040, .040), (0, Y + .045, .275, .050, .046), (0, Y + .030, .215, .046, .044), (0, Y + .022, .180, .055, .055)], corpo, 7, (0, 1, 0), tampa=False)
m.tubo('tronco', [(0, Y + .020, .215, .050, .048), (0, Y + .010, .140, .085, .080), (0, Y + .008, .050, .070, .060), (0, Y - .005, -.040, .084, .080), (0, Y, -.130, .066, .058), (0, Y - .005, -.210, .074, .068), (0, Y + .004, -.300, .050, .046), (0, Y + .012, -.370, .014, .014)], corpo, 8, (0, 1, 0), dens=1.2)
esp = [(0, Y + .078, .190), (0, Y + .100, .130), (0, Y + .066, .050), (0, Y + .084, -.040), (0, Y + .056, -.130), (0, Y + .070, -.210), (0, Y + .048, -.300), (0, Y + .014, -.375)]; varal(m, 'tronco', esp, .010, ou, False); [bola(m, 'tronco', p, .017, ou, n=5) for p in esp[2:]]; bola(m, 'tronco', esp[-1], .024, ou)
co = liso(CORAL, .1); A, B, C = (.075, Y + .045, .130), (.300, Y + .110, .090), (.760, Y + .150, -.170); M_ = (.540, Y + .150, -.010); varal(m, 'asa', [A, B], .015, ou); varal(m, 'ponta', [B, M_], .013, ou); m.cone('ponta', M_, C, .013, ou, 4, True); bola(m, 'asa', A, .028, co, True); bola(m, 'ponta', B, .025, co, True); bola(m, 'ponta', M_, .018, ou, True, 5)
def asa(t): d = t.z + .42 * (t.x - .30) - .09; t.cor(AZ, luz=.60 + .12 * ((t.x * 9) % 1 > .5)); t.cor(CRE, d < -.110 + .05 * np.sin(t.x * 13), luz=.80); t.cor(TEAL, (d < -.10) & (t.x < .30) & (t.x > .17), luz=.55); caracol(t, t.x - .520, t.z + .115, .046, CRE, .85); return t.img
tr = lambda t: (asa(t), (t.img * .74).astype(np.uint8) // 8 * 8)[-1]; up = (0, 1, .1)
E1, E2, E3, E4 = (.080, Y + .010, -.080), (.200, Y + .030, -.110), (.330, Y + .045, -.170), (.560, Y + .085, -.250); pano(m, 'asa', [A, B, E3, E2, E1], asa, tr, up); pano(m, 'ponta', [B, M_, C, E4, (.440, Y + .070, -.180), E3], asa, tr, up, dens=1.3)
no = liso(AZ, .12); J = (.052, Y - .115, -.330); K = (.055, Y - .190, -.235); m.tubo('perna', [(.038, Y - .005, -.260, .040, .050), (.050, Y - .080, -.305, .020, .024)], papel, 6, par=True, tampa=False); bola(m, 'perna', J, .020, no, True); vareta(m, 'perna', (.050, Y - .070, -.300), J, .012, ou, True); vareta(m, 'perna', J, K, .011, ou, True); bola(m, 'perna', K, .015, ou, True, 5)
for dx, dz, dy in ((-.028, .048, -.010), (0, .062, -.012), (.028, .048, -.010), (0, -.030, -.030)): a = V(*K); b = a + V(dx, dy, dz); vareta(m, 'perna', a, b, .009, ou, True); m.cone('perna', b, b + V(dx * .3, -.030, dz * .30), .010, liso(UNHA, .1), 4, True)
for n_, c, s in (('fitaA', AZ, 1), ('fitaB', TEAL, -1)):
    u = rabiola(m, n_, 'tronco', [(.006 * s, Y + .014, -.370, .014), (.045 * s, Y + .034, -.450, .024), (.080 * s, Y + .040, -.550, .026), (.075 * s, Y + .080, -.650, .020), (.100 * s, Y + .100, -.720, .010)], facetas(c, .06, 11.), (0, 2), 5, .35, (0, 1, 0)); bola(m, u, (.100 * s, Y + .100, -.722), .016, no, n=5); nuvem(m, u, (.103 * s, Y + .105, -.780), .056, (.9 * s, .45, 0))
anima_voa(m, .10, 20, ritmo=2, queda='frente', deita={'tronco': (4, -18, 12), 'cabeca': (12, 30, 8), 'asa_E': (0, 0, -14), 'asa_D': (0, 0, 14), 'ponta_E': (0, 0, -8), 'ponta_D': (0, 0, 8), 'perna_E': (-50, 0, 0), 'perna_D': (-50, 0, 0)}, mexe={'crista': (4, 0, 0), 'perna': (6, 0, 0)}, extra=dict(ataque=lambda f: par('perna', 50 * np.sin(np.pi * min(1, f * 1.2)) ** 2)))
if __name__ == '__main__': salva(m, __file__)
