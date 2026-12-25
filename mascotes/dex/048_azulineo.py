"""048 Azulineo: garca de papel de pescoco comprido e asas de vareta."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from azulao import *

m = Mascote('Azulineo', (512, 512), 2600)
bipede(m, (0, .46, -.01), (0, .50, 0), (0, .690, .010), (.078, .565, .0), (.190, .612, -.050), (.330, .440, -.120), (.048, .430, -.010), (.055, .230, -.055), (.058, .040, .010))
m.osso('crista', 'cabeca', (0, .835, .050)); garca(m, 'cabeca', (0, .752, .075), 1.12, .035)
crista(m, (0, .835, .050), [((0, .990, -.080), False), ((.075, .930, -.050), True), ((.110, .865, -.040), True)], .062)
def pesc(t): t.cor(CRE, luz=t.luz * .4 + .50 + .10 * ((t.v * 5) % 1 > .5)); t.cor(AZ, t.u > .52 + .10 * (abs(((t.v * 3) % 1) - .5)), luz=t.luz * .5 + .32); return t.img
m.tubo('cabeca', [(0, .755, .040, .040, .045), (0, .715, .020, .046, .050), (0, .680, .010, .038, .040)], pesc, 7, tampa=False); m.tubo('tronco', [(0, .705, .015, .036, .038), (0, .665, .010, .050, .055), (0, .615, .015, .044, .048), (0, .570, .010, .066, .070)], pesc, 7, tampa=False)
varal(m, 'tronco', [(0, .705, -.030), (0, .660, -.060), (0, .610, -.040), (0, .575, -.070)], .010, ou, False, .015, nopinta=liso(AZ))
def corpo(t): a = abs(t.x); t.cor(AZ, luz=t.luz * .5 + .32); v = t.y - .9 * a; fr = t.u < .5; t.cor(CRE, fr & (v > .500), luz=t.luz * .3 + .62); t.cor(CRE, fr & (v < .462) & (v > .425), luz=.85); t.cor(TEAL, fr & (v < .425), luz=.55); t.cor(rampa('c05010', 'f08038'), (t.u > .42) & (t.u < .62) & (t.y < .52), luz=.7); return t.img
m.tubo('tronco', [(0, .600, .0, .050, .055), (0, .565, .0, .082, .080), (0, .500, .0, .078, .088), (0, .465, .0, .066, .076)], corpo, 8, dens=1.3); m.tubo('quadril', [(0, .490, -.005, .072, .082), (0, .430, .0, .050, .055), (0, .375, .015, 0, 0)], corpo, 8, dens=1.2)
for a, b in (((.040, .480, .030), (.105, .405, .045)), ((.055, .485, -.040), (.118, .400, -.060)), ((.030, .480, -.065), (.050, .385, -.120))): folha(m, 'quadril', a, b, .075, papel, liso(AZ, -.1), (.6, 0, .6 if b[2] > 0 else -.6), .5)
no = liso(AZ, .12); A, B, C, D = (.078, .565, .0), (.190, .612, -.050), (.330, .440, -.120), (.385, .315, -.150); bola(m, 'tronco', A, .023, no, True)
varal(m, 'braco', [A, B], .012, ou); bola(m, 'braco', B, .030, no, True, 7); varal(m, 'antebraco', [B, (.268, .545, -.085), C], .011, ou); m.cone('mao', C, D, .012, ou, 4, True); [bola(m, o, p, .015, ou, True, 5) for o, p in (('antebraco', (.268, .545, -.085)), ('mao', C))]
def asa(t): v = t.y + .62 * (t.x - .19); t.cor(AZ, luz=.62); t.cor(CRE, v < .560 - .10 * np.sin(t.x * 9), luz=.80); t.cor(TEAL, (v < .490) & (v > .462), luz=.62); t.cor(AZ, v < .440, luz=.42); return t.img
tr = lambda t: (asa(t), (t.img * .76).astype(np.uint8) // 8 * 8)[-1]
F, G, H = (.105, .470, -.030), (.200, .432, -.080), (.300, .395, -.125); pano(m, 'braco', [A, B, G, (.150, .470, -.050), F], asa, tr); pano(m, 'antebraco', [B, C, H, (.250, .425, -.105), G], asa, tr); pano(m, 'mao', [C, D, H], asa, tr)
vr = lambda o, a, b, r: vareta(m, o, a, b, r, ou, True)
m.tubo('coxa', [(.045, .460, -.005, .036, .042), (.049, .370, -.022, .022, .024)], papel, 6, par=True, tampa=False); vr('coxa', (.049, .390, -.020), (.055, .230, -.055), .012); bola(m, 'coxa', (.055, .232, -.055), .021, no, True); vr('canela', (.055, .230, -.055), (.058, .040, .010), .011); bola(m, 'canela', (.057, .135, -.022), .014, ou, True, 5); bola(m, 'pe', (.058, .045, .010), .017, ou, True, 5); pes_ave(m, .058, .010, .011, .95)
for n_, c, q, e in (('fitaA', AZ, [(.012, .420, -.070, .014), (.040, .360, -.130, .022), (.090, .290, -.170, .022), (.160, .255, -.200, .020), (.215, .262, -.230, .012)], (.285, .225, -.250)), ('fitaB', TEAL, [(-.010, .415, -.070, .014), (.020, .310, -.150, .022), (.060, .200, -.190, .022), (.115, .140, -.220, .018), (.165, .135, -.240, .012)], (.215, .070, -.255))):
    u = rabiola(m, n_, 'quadril', q, facetas(c, .06, 11.), (0, 2), 5, .35); p = V(*q[-1][:3]); bola(m, u, p, .017, no, n=5); d = uni(V(*e) - p); l = V(-d[1], d[0], 0); m.placa(u, [p, p + d * .045 + l * .036, p + d * .100 + l * .034, p + d * .070, p + d * .100 - l * .034, p + d * .045 - l * .036], papel, papel, livre=True)
r1, r2 = V(.112, .047, -.05), V(.14, -.172, -.07); anima_bipede(m, (tuple(uni(r1)), tuple(uni(r2))), 'chute', 'costas', passo=20, mexe={'crista': (4, 0, 0)}, chute=70, extra=dict(andar=lambda f: {'fitaB1': (14, 0, 0)}, queda=lambda f: {'fitaB1': (45 * min(1, f / .3), 0, 0), 'fitaA1': (30 * min(1, f / .3), 0, 0), **par('braco', 0, 0, 42 * np.sin(np.pi * np.clip((f - .12) / .45, 0, 1)))}))
if __name__ == '__main__': salva(m, __file__)
