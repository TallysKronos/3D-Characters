"""094 Farpim: bebe cachorro-pipa, uma orelha em pe e outra dobrada, raio branco na testa e barbante vermelho."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *

from cenas import *
CINZA, BR, TEAL, VERM = rampa('28292e', '3c3e44', '505258', '6c6e74'), rampa('a8a2a0', 'd0cac6', 'f6f3f0', 'ffffff'), rampa('14504c', '248078', '44a094'), rampa('8c2418', 'c4402c', 'e4604c')
OURO, TINTA = rampa('a06c28', 'd4a04c', 'ecc474'), rampa('121014'); ci, br, vm, ou = liso(CINZA, .10), liso(BR, .08), liso(VERM, .12), liso(OURO, .12)
m = Mascote('Farpim', (512, 512), 2300)
m.osso('cabeca', None, (0, .50, .0)); m.osso('orelha', 'cabeca', (.225, .755, .0), True); m.osso('orelhaf', 'orelha_E', (.265, .850, .0))
Y = [.868, .845, .775, .680, .590, .500, .415, .325, .235, .175, .150]; W = [0, .085, .185, .270, .355, .438, .365, .262, .145, .050, .030]; ZF = [.0, .065, .135, .185, .215, .232, .225, .190, .125, .050, .030]; ZB = [0, -.075, -.135, -.185, -.225, -.250, -.230, -.175, -.110, -.045, -.030]; ZL = [0, -.01, -.02, -.035, -.055, -.075, -.060, -.035, -.015, 0, 0]
KX, KZ = (0, .30, .58, .84, 1, .62, 0), (1, .97, .80, .42, 0, .74, 1)
def anel(y): w, f, b, l = (np.interp(y, Y[::-1], q[::-1]) for q in (W, ZF, ZB, ZL)); return [(w * a, y, l + (f - l) * k if i < 5 else l + (b - l) * k) for i, (a, k) in enumerate(zip(KX, KZ))]
def sz(x, y): q = anel(y); return float(np.interp(abs(x), [p[0] for p in q[:5]], [p[2] for p in q[:5]]))
MASC = [(-.01, .575), (.050, .560), (.070, .500), (.125, .458), (.205, .432), (.176, .490), (.205, .522), (.265, .545), (.335, .540), (.440, .500), (.50, .60), (.40, .95), (-.01, .95)]
def cara(t):
    a = abs(t.x); fr = t.z > -.07; t.cor(BR, luz=t.luz * .36 + .54); t.cor(CINZA, (t.u < .72) & poli(a, t.y, MASC), luz=t.luz * .5 + .32); t.cor(CINZA, (t.u > .60) & (t.y > .485 + .0 * a), luz=t.luz * .5 + .30); t.cor(BR, (t.u < .5) & poli(a, t.y, [(.250, .200), (.235, .330), (.330, .420), (.42, .47), (.42, .2)]), luz=.42)
    olhar(t, (.112, .568, .205), (.26, .06, .96), .046, .060, (rampa('5c3008'), rampa('f0ac2c')), bravo=-.10, cilio=0., tam=.74, pupila=.44, dx=-.10, alta=1.1, fino=.004); t.cor(TINTA, (t.u < .3) & (a < .030) & (abs(t.y - (.452 - .013 * np.sin(np.clip(a / .030, 0, 1) * np.pi))) < .0036) | ((t.u < .3) & (a < .003) & (abs(t.y - .468) < .016)), luz=0.); return t.img
molde(m, 'cabeca', [anel(y) for y in Y], cara, 2.2); m.tubo('cabeca', [(0, .505, .222, .034, .022), (0, .504, .246, .026, .016), (0, .502, .256, 0, 0)], liso(rampa('17151a', '3a363c'), -.1), 8, (0, 1, 0), tampa=False)
# raio branco: tira que segue o rosto
RA = [(.862, -.006, .070), (.845, -.010, .072), (.775, -.060, .066), (.700, -.120, .052), (.690, -.070, .070), (.660, -.064, .084), (.645, -.060, .046), (.590, -.046, .030), (.555, -.036, .034)]; chapa(m, 'cabeca', [[(l + (r - l) * k, y, sz(l + (r - l) * k, y) + .013) for k in (0, .5, 1)] for y, l, r in RA], .014, lambda t: (t.cor(BR, luz=.90), t.img)[-1], (0, 0, 1), False)
# orelhas
def ore(t): t.cor(CINZA, luz=t.luz * .5 + .32); t.cor(TEAL, (t.u < .36) & (t.v > .16) & (t.v < .92), luz=.55 - .30 * (t.u > .24)); return t.img
m.tubo('orelha_D', [(-.215, .740, -.005, .120, .040), (-.250, .830, -.005, .080, .030), (-.272, .930, -.008, .038, .018), (-.282, 1.0, -.010, 0, 0)], ore, 8, (-.15, 0, 1), livre=True, dens=1.3)
m.tubo('orelha_E', [(.200, .740, -.005, .110, .040), (.200, .820, -.005, .088, .032), (.215, .872, -.008, .060, .022)], ore, 8, (.15, 0, 1), livre=True, dens=1.2)
chapa(m, 'orelhaf', [[(.165, .872, .022), (.205, .900, .0), (.245, .892, -.028)], [(.235, .860, .048), (.285, .872, .030), (.335, .848, -.006)], [(.270, .775, .062), (.325, .765, .046), (.385, .765, .012)], [(.305, .700, .056), (.340, .680, .044), (.372, .700, .020)]], .020, lambda t: (t.cor(CINZA, luz=t.luz * .45 + .34), t.cor(CINZA, t.beira < .005, luz=.05), t.img)[-1], (.5, .2, 1), False)
# varetas, no e barbante com bandeirola
friso(m, 'cabeca', [(.030, .165, .004), (.150, .235, .008), (.275, .330, -.018)], .0095, ou, True, 4)
m.tubo('cabeca', [(0, .185, 0, .040, .036), (0, .165, 0, .046, .042), (0, .148, 0, .040, .036), (0, .130, 0, .046, .042), (0, .110, 0, .030, .028)], vm, 8)
u = rabiola(m, 'cauda', 'cabeca', [(0, .125, 0, .013), (.012, .060, -.01, .013), (.070, .018, -.02, .013), (.140, .030, -.03, .013), (.205, .090, -.04, .013), (.260, .165, -.05, .013), (.330, .195, -.06, .012)], vm, (0, 2, 4), 5, 1.)
X = V(.335, .195, -.06); bola(m, u, X, .020, vm, n=6); e1, e2 = uni(V(.80, -.52, -.12)), uni(V(-.50, -.80, 0)); chapa(m, u, [[X + e1 * a - e2 * .034 * k + e2 * .022 for k in (1, 0, -1)] for a, k in ((0, .7),)] + [[X + e1 * a + e2 * (.018 + w * q) for q in (-1, 0, 1)] for a, w in ((.07, .044), )] + [[X + e1 * .150 - e2 * .034, X + e1 * .108 + e2 * .016, X + e1 * .150 + e2 * .070]], .012, lambda t: (t.cor(BR, luz=.72), t.cor(TEAL, t.r > .58, luz=.55), t.img)[-1], (0, 0, 1), False)
orel = lambda a, z=0, f=0: {**par('orelha', a, 0, z), 'orelhaf': (0, 0, f)}
def rasante(Z):                                                            # sem prancha: gira como pipa no vento e despenca de testa
    fitas = [o[0] for o in m.ossos if o[0][:4] == 'fita' or o[0][:5] == 'cauda']; F = lambda a, b=0: {o: (a * (1 if o[-1] == '1' else .7), 0, b) for o in fitas}
    g = lambda x, r, z, s, a, f: {'cabeca': (x, 0, r), 'pos': (0, 0, z), 'salto': s, **orel(a), **F(f)}
    return cena((0, Z), (.17, g(-20, -14, -.14, .26, 10, -14)), (.27, g(-28, -22, -.20, .30, 14, -20)), (.33, g(-6, 90, -.12, .40, -4, 4), 'cai'), (.39, g(20, 215, .06, .40, -14, 20), 'reto'), (.46, g(48, 360, .34, .10, -26, 40), 'bate'), (.55, g(42, 368, .36, .09, -14, 26)), (.72, g(-14, 354, .10, .24, 12, -10)), (1, {**Z, 'cabeca': (Z['cabeca'][0], Z['cabeca'][1], Z['cabeca'][2] + 360)}))
def deriva(Z):                                                             # sem prancha: balanca no vento, a rabiola serpenteia atras
    fitas = [o[0] for o in m.ossos if o[0][:4] == 'fita' or o[0][:5] == 'cauda']
    def f(t): u = lambda d=0.: 2 * np.pi * (t + d); return {'cabeca': (15 + 4 * np.cos(2 * u()), 6 * np.sin(u()), 13 * np.sin(u())), 'pos': (.03 * np.sin(u(-.08)), 0, 0), 'salto': .17 + .035 * np.cos(2 * u()), **orel(-6 + 5 * np.cos(2 * u(-.2)), 0, 9 * np.cos(2 * u(-.25))), **{o: (18 + 6 * np.cos(2 * u(-.15 * i)), 0, 16 * np.sin(u(-.14 * (i + 1)))) for i, o in enumerate(fitas)}}
    return f
anima_voa(m, .16, 0, golpe='mergulho', queda='frente', cenas=dict(ataque=rasante, andar=deriva), tempos=dict(ataque=1.4, andar=1.1), mexe={'orelha': (3, 0, 3), 'orelhaf': (4, 0, 6)})
if __name__ == '__main__': salva(m, __file__)
