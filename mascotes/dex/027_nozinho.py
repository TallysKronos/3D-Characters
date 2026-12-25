"""027 Nozinho: bebe-novelo de corda com lacos no lugar das orelhas."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from voo import *

COR, CEU, TINTA = rampa('c87420', 'e89434', 'fbb848', 'fcd47c', 'fdeab4'), rampa('38b4c4', '6ce0e0', '9cf4f0'), rampa('3c1c0c')
m = Mascote('Nozinho', (512, 512), 2000)
bipede(m, (0, .38, 0), (0, .46, 0), (0, .575, 0), (.285, .480, .010), (.350, .430, .020), (.395, .385, .030), (.105, .320, .0), (.112, .235, 0), (.118, .185, 0))
m.osso('orelha', 'cabeca', (.150, .800, 0), True)
corda = lambda c=0., k=4.: (lambda t: (t.cor(COR, luz=t.luz * .55 + .26 + c + .14 * ((t.v * k + t.u * .8) % 1 > .5)), t.cor(COR, (t.v * k + t.u * .8) % 1 < .07, luz=.1), t.img)[-1])
def novelo(t):
    a, x, y, z = abs(t.x), t.x, t.y - .575, t.z; t.cor(COR, luz=t.luz * .5 + .32)
    def faixa(d, w, l): t.cor(COR, abs(d) < w, luz=t.luz * .45 + l); t.cor(COR, abs(abs(d) - w) < .006, luz=.05)
    faixa(y - .55 * a - .02, .055, .30); faixa(y + .62 * a - .235, .058, .48); faixa(y - .75 * a + .235, .060, .42)
    atras = t.u > .5; w = lambda d, w, l: (t.cor(COR, atras & (abs(d) < w), luz=t.luz * .45 + l), t.cor(COR, atras & (abs(abs(d) - w) < .006), luz=.05)); w(y - .8 * a + .06, .07, .42); w(y + .8 * a - .02, .07, .30)
    f = t.z > .10; r = np.maximum((a / .182) ** 2 + ((y + .000) / .118) ** 2, 0); t.cor(COR, f & (r < 1.45), luz=t.luz * .4 + .52); t.cor(COR, f & (r < 1.10), luz=.05); t.cor(CEU, f & (r < 1), luz=.55 + .35 * (y > .02 + .3 * a) - .3 * (y < -.075)); 
    x, y, g = t.plano((.082, .572, .275), (.25, 0, .97)); t.cor(TINTA, g & ((x / .021) ** 2 + (y / .040) ** 2 < 1), luz=0.); t.cor(CEU, g & (np.hypot(x - .006, y - .018) < .008), luz=1.); t.cor(TINTA, g & (abs(x) < .030) & (abs(y - .062 - .45 * x) < .008), luz=0.); t.cor(TINTA, f & (a < .030) & (abs(t.y - .522 - 9 * a * a) < .005), luz=0.); return t.img
esf = lambda r, rz, k=9: [(0, .575 + r * np.cos(a), 0, r * np.sin(a) * 1.03, rz * np.sin(a)) for a in np.linspace(0, np.pi, k)]
m.tubo('cabeca', [(*q[:3], max(0, q[3]) if 0 < i < 8 else 0, max(0, q[4]) if 0 < i < 8 else 0) for i, q in enumerate(esf(.298, .285))], novelo, 12, dens=1.5)
def aro(m, o, c, R, r, pinta, normal, n=9):
    c, w = V(*c), uni(V(*normal)); u = uni(np.cross(V(0, 1, 0), w)); v = np.cross(w, u); th = np.linspace(0, 2 * np.pi, n + 1); D = [u * np.sin(a) + v * np.cos(a) for a in th]; m.tubo(o, [(*(c + d * R), r, r) for d in D], pinta, 6, tuple(w), True, tampa=False, corte=D, tang=[u * np.cos(a) - v * np.sin(a) for a in th], dens=1.1)
aro(m, 'orelha', (.205, .875, .0), .092, .048, corda(.04, 5), (.15, .1, 1))
m.tubo('tronco', [(0, .60, 0, .10, .10), (0, .42, 0, .16, .15)], liso(COR), 6); m.tubo('quadril', [(0, .44, 0, .15, .14), (0, .315, 0, .15, .13)], corda(-.1), 8)
m.tubo('braco', [(.255, .500, .005, .036, .036), (.320, .465, .012, .042, .042), (.355, .428, .020, .036, .036)], corda(.05, 2), 6, par=True); m.tubo('antebraco', [(.335, .448, .016, .040, .040), (.372, .410, .022, .046, .046), (.390, .388, .028, .036, .036)], corda(.10, 2), 6, par=True)
m.tubo('mao', [(.375, .428, .025, .040, .042), (.400, .385, .030, .080, .078), (.412, .330, .032, .084, .080), (.415, .275, .030, .044, .044)], corda(.08, 3), 7, par=True)
m.tubo('coxa', [(.095, .350, 0, .040, .042), (.110, .230, 0, .036, .038)], corda(0, 3), 6, par=True); m.tubo('canela', [(.108, .262, 0, .040, .044), (.114, .215, 0, .062, .062), (.117, .175, 0, .046, .048)], corda(.10, 2), 7, par=True)
fr = lambda t: (t.cor(COR, luz=t.luz * .5 + .40), t.cor(COR, abs(((t.u * 4) % 1) - .5) > .40, luz=.12), t.img)[-1]
m.tubo('pe', [(.116, .195, 0, .034, .036), (.124, .100, .008, .062, .066), (.130, .0, .015, .088, .092)], fr, 8, par=True)
def volta(t): t.cor(COR, luz=t.luz * .4 + .44); t.cor(COR, abs(t.u - .22) < .02, luz=.25); t.cor(COR, (t.u > .40) & (t.u < .56), luz=.05); return t.img
for F in ([(-.262, .500), (-.200, .610), (-.110, .688), (.010, .740), (.130, .775)], [(-.262, .640), (-.215, .520), (-.130, .455), (-.010, .420), (.120, .400), (.200, .430)]):   # duas voltas de corda por cima do rosto, como na arte
    q = [(x, y, .022 + .292 * np.sqrt(max(.02, 1 - (x / .312) ** 2 - ((y - .575) / .306) ** 2))) for x, y in F]; m.tubo('cabeca', [(*p, .046 * k, .040 * k) for p, k in zip(q, [.6] + [1] * (len(q) - 2) + [.5])], volta, 8, (0, 0, 1), livre=True)
def ret(t): t.cor(rampa('f8c898'), luz=.5); b = np.minimum.reduce(t.borda); t.cor(TINTA, (b < .010) & (((t.u * 5) % 1 < .45) ^ ((t.v * 5) % 1 < .45)), luz=0.); return t.img
m.placa('cabeca', [(-.262, .715, .110), (-.205, .748, .165), (-.190, .690, .200), (-.250, .655, .150)], ret, None, (-.7, .3, .6), livre=True, dens=1.6)
anima_bipede(m, ((.55, -.75, .10), (.35, -.85, .30)), 'soco', 'costas', passo=22, mexe={'orelha': (3, 0, 4)})
if __name__ == '__main__': salva(m, __file__)
