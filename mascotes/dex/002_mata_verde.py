"""002 Mata Verde: crianca de natureza, pipa-morcego de folhas."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from voo import *

VD, CR, BAMBU, TINTA = rampa('0a3a16', '14601e', '2f8a1e', '6cb824', 'a8d838'), rampa('e0b87c', 'f6dca4', 'ffefc8'), rampa('9c5c14', 'dc9838', 'f8c464'), rampa('1c0f10')
m = Mascote('Mata Verde', (512, 512), 1700)
m.osso('cabeca', None, (0, .60, 0)); m.osso('asa', 'cabeca', (.190, .660, 0), True); m.osso('broto', 'cabeca', (0, .79, 0))
def rosto(t):
    a = abs(t.x); fr = t.u < .5; t.cor(VD, luz=.46 + .20 * (t.y > .5 + 1.1 * a) + .14 * (a > .11) * (t.y > .66) - .2 * ~fr)
    t.cor(CR, fr & (t.y < .620 + .55 * a) & (a < .42 * (t.y - .33)) & (a < .132), luz=.62 + .3 * (t.y > .50))
    x, y, f = t.plano((.055, .605, .10), (.2, 0, 1)); t.cor(TINTA, f & (abs(x) < .013) & (abs(y - .004) < .024), luz=0.); t.cor(TINTA, f & (x > -.026) & (x < .022) & (abs(y - .034 - .50 * x) < .009), luz=0.)
    t.cor(TINTA, fr & (a < .022) & (abs(t.y - .560 - 14 * a * a) < .005), luz=0.); return t.img
pipa(m, 'cabeca', [(.80, 0, .01, .01), (.73, .095, .055, -.020), (.66, .190, .085, -.025), (.56, .128, .100, -.025), (.46, .062, .050, -.020), (.370, 0, 0, 0)], rosto, 8, 1.6)
L, T, B, P = (.190, .662, .020), (0, .800, .012), (0, .368, .006), (.345, .605, -.045); pau = liso(BAMBU, .12); no = liso(VD, .15)
varal(m, 'cabeca', [T, L, B], .012, pau); vareta(m, 'cabeca', (0, .79, -.015), (0, .38, -.015), .012, pau); vareta(m, 'asa', L, P, .012, pau, True)
bola(m, 'cabeca', L, .024, no, True); bola(m, 'cabeca', T, .028, no, n=5); bola(m, 'cabeca', B, .028, no, n=5)
asa = facetas(VD, .02, 8.); costas = lambda t: t.cor(VD, luz=.30 + .12 * (t.x > .27)).img
def asa_r(t): asa(t); remendo(t, t.x - .318, t.y - .553, .022, .5); return t.img
B1, B2, B3, B4 = (.430, .530, -.095), (.335, .505, -.060), (.200, .438, -.030), (.105, .450, .0)
for pts, p in (([L, P, B1, B2], None), ([L, B2, (.280, .498, -.045), B3], None), ([L, B3, B4], None)):
    q = [V(*a) for a in pts]
    m.placa('asa', q, asa_r if pts[1] is P else asa, costas, (0, .05, 1), True, 1.2)
nerv = lambda t: t.cor(VD, luz=.60 + .30 * (t.p[..., 0] * .3 + t.v * .0 > .0) * (np.floor(t.u * 2) == 0) - .12 * (t.v > .6)).img
def broto(a, b, w, livre):
    a, b = V(*a), V(*b); d = b - a; l = uni(np.cross(d, V(0, 0, 1))); c = a + d * .50
    m.tubo('broto', [(*a, .016, .012), (*(a + d * .28), w * .40, .024), (*c, w * .5, .026), (*b, 0, 0)], nerv, 4, (0, 0, 1), par=not livre, livre=livre, tampa=False)
broto((0, .775, -.01), (0, .995, -.03), .155, True); broto((.045, .765, -.02), (.198, .878, -.080), .105, False)
for x, y, w, g in ((.090, .700, .030, .7), (.085, .478, .028, -.3)):                     # remendos sobre a vareta, so de um lado
    f = lambda t, x=x, y=y, w=w: (t.cor(CR, luz=.62), t.cor(TINTA, (np.minimum.reduce(t.borda) < .007) & ((t.u * 6 % 1 < .4) | (t.v * 6 % 1 < .4)), luz=.0), t.img)[-1]
    c, s = np.cos(g) * w, np.sin(g) * w; z = .064 if y > .6 else .040; k = -.35 if y > .6 else -.30
    m.placa('cabeca', [(x + a * c - b * s, y + a * s + b * c, z + (a * c - b * s) * k) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], f, f, livre=True, dens=1.6)
u = rabiola(m, 'cauda', 'cabeca', [(0, .350, .0, .024), (.024, .300, .0, .026), (-.030, .250, .02, .026), (-.082, .215, .045, .024), (-.078, .185, .050, .018)], facetas(VD, 0, 12.), (0, 2)); bola(m, u, (-.078, .182, .050), .026, no, n=5)
a, b = V(-.078, .175, .050), V(-.022, .020, .020); m.tubo(u, [(*a, .014, .014), (-.082, .105, .042, .056, .034), (*b, 0, 0)], nerv, 4, livre=True, tampa=False)
anima_voa(m, .08, 18, golpe='giro', mexe={'broto': (4, 0, 3)})
if __name__ == '__main__': salva(m, __file__)
