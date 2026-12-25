"""062 Brumim: cabeca de dragao de nevoa, de membranas vazadas e rabiola em fita."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *

NEVE, CINZA, AZUL, CEU = rampa('b0a8a4', 'd4ccc8', 'f9ede4', 'fffcf8'), rampa('22262e', '343842', '444750', '5c606c'), rampa('2b4769', '3c5c8c', '5272a2', '7494c4'), rampa('839fc9', 'a8bcdc', 'ced5e4', 'e8eef8')
TINTA = rampa('10121a'); nv, az, ce = liso(NEVE, .10), liso(AZUL, .10), liso(CEU, .08)
m = Mascote('Brumim', (512, 512), 2600)
m.osso('cabeca', None, (0, .58, .06)); m.osso('asa', 'cabeca', (.120, .650, .03), True); m.osso('ponta', 'asa', (.250, .760, -.150), True)
# ---- cabeca em cunha: testa de osso, orbitas escuras, bico
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(NEVE, luz=t.luz * .45 + .46); tr = np.interp(y, [.40, .46, .53, .60, .66, .70], [.030, .020, .034, .052, .070, .110]); O = (a > tr) & (y < .695 - .55 * np.clip(.10 - z, 0, 1)) & (y > .435) & (z > .0); t.cor(TINTA, (abs(a - tr) < .003) & (y > .44) & (y < .69) & (z > .0), luz=0.); t.cor(CINZA, O, luz=t.luz * .5 + .30)
    t.cor(NEVE, y < .415, luz=.42); t.cor(TINTA, (z > .24) & poli(a, y, [(.012, .470), (.022, .482), (.024, .462), (.014, .452)]), luz=0.)
    olhar(t, (.093, .560, .235), (.72, .06, .69), .036, .034, (rampa('143c7c'), rampa('2c7cc8')), bravo=.30, cilio=.9, palpebra=.86, pupila=.26, alta=1.9, tam=.74, fino=.0035); return t.img
molde(m, 'cabeca', [[(0, .815, .070)] * 6, [(0, .750, .195), (.065, .750, .175), (.128, .740, .080), (.122, .735, -.015), (.060, .735, -.065), (0, .735, -.075)], [(0, .650, .290), (.062, .650, .262), (.168, .655, .125), (.158, .645, .005), (.080, .645, -.055), (0, .645, -.065)], [(0, .560, .318), (.045, .560, .292), (.142, .565, .150), (.130, .570, .050), (.060, .575, -.015), (0, .575, -.025)],
    [(0, .480, .322), (.030, .480, .302), (.072, .490, .195), (.062, .500, .120), (.030, .510, .080), (0, .510, .075)], [(0, .430, .305), (.020, .430, .290), (.036, .440, .225), (.030, .448, .185), (.015, .455, .165), (0, .455, .160)], [(0, .368, .262)] * 6], cara, 2.)
def ch(t): t.cor(NEVE, luz=t.luz * .4 + .48); t.cor(AZUL, t.u > .60, luz=.55); t.cor(CEU, (t.u > .54) & (t.u < .60), luz=.6); return t.img
m.tubo('cabeca', [(.080, .715, .140, .040, .046), (.112, .805, .160, .034, .042), (.125, .885, .145, .024, .032), (.115, .950, .110, .012, .016), (.095, 1.0, .070, 0, 0)], ch, 7, par=True, dens=1.3, tampa=False)
m.tubo('cabeca', [(0, .750, .110, .046, .060), (0, .815, .085, .036, .046), (0, .870, .045, .020, .026), (0, .925, -.010, 0, 0)], ch, 6, dens=1.3, tampa=False); m.tubo('cabeca', [(.050, .745, .120, .022, .030), (.062, .790, .095, .014, .020), (.068, .825, .060, 0, 0)], ch, 5, par=True, tampa=False); m.tubo('cabeca', [(.140, .690, .060, .022, .036), (.172, .735, .010, .017, .026), (.180, .795, -.045, 0, 0)], ch, 5, par=True, tampa=False)
# ---- membranas: braco de cima, coluna em C, braco da face, pano de baixo
def pele(k, esc=None):
    def f(t): t.cor(NEVE, luz=k); (esc(t) if esc else None); return t.img
    return f
def cima(t): t.cor(AZUL, t.z < -.16 - .3 * (t.y - .93), luz=.60 - .22 * (t.y < .90)); t.cor(AZUL, (t.z > -.10) & (t.x > .165 + .2 * (t.y - .8)), luz=.45)
def col(t): t.cor(CEU, luz=.42 + .3 * (t.y < .70)); t.cor(AZUL, (t.y > .80) | (t.z < -.30 + .6 * (.55 - t.y)), luz=.48)
def face(t): t.cor(AZUL, t.y > .625 + .25 * (t.x - .2), luz=.55); t.cor(CEU, t.y < .575, luz=.62)
def baixo(t): t.cor(CEU, luz=.66 + .2 * (t.x > .15)); t.cor(AZUL, (t.z > -.075) & (t.y > .42), luz=.62)
F = [(.070, .740, .130), (.115, .865, .040), (.165, .955, -.100), (.190, .985, -.250), (.165, .950, -.390), (.110, .865, -.510)]; D = [(.135, .670, .050), (.165, .770, -.030), (.205, .860, -.110), (.225, .895, -.215), (.200, .905, -.350), (.110, .865, -.510)]; E = [(.225, .900, -.290), (.268, .810, -.215), (.300, .690, -.190), (.302, .575, -.260), (.262, .475, -.430)]; G = [(.212, .880, -.150), (.250, .805, -.125), (.278, .710, -.100), (.275, .590, -.090), (.262, .475, -.430)]
g3 = lambda a, b: (a[:4], b[:4], a[2:], b[2:]); a, b, c, d = g3(D, F); lua(m, 'asa', a, b, pele(.80, cima), pele(.42, cima), (1, .2, 0)); lua(m, 'ponta', c, d, pele(.80, cima), pele(.42, cima), (1, .2, 0)); lua(m, 'ponta', G, E, pele(.8, col), pele(.5, col), (1, 0, .1))
friso(m, 'asa', F[:4], .010, nv, True, 4); friso(m, 'ponta', F[2:], .009, az, True, 4, ponta=False)
lua(m, 'asa', [(.140, .545, .070), (.195, .590, .010), (.240, .600, -.040), G[3]], [(.150, .690, .040), (.205, .670, -.010), (.245, .680, -.055), G[2]], pele(.8, face), pele(.5, face), (1, 0, .2))
R = (0, .345, .010); lua(m, 'asa', [G[3], (.215, .480, -.040), (.120, .400, .000), R], [E[4], (.190, .400, -.270), (.095, .355, -.120), (0, .325, -.020)], pele(.8, baixo), pele(.5, baixo), (1, -.4, .2))
# ---- rabiola de fita em S
def fit(t): t.cor(CEU, luz=.62 + .2 * (t.u > .5)); t.cor(AZUL, (t.u > .30) & (t.u < .52), luz=.66); return t.img
rabiola(m, 'cauda', 'cabeca', [(0, .372, -.020, .024), (-.050, .335, .015, .030), (-.085, .290, .055, .034), (-.050, .240, .040, .034), (.015, .212, -.020, .032), (.062, .170, -.080, .030), (.045, .125, -.105, .026), (.005, .085, -.070, .020), (-.012, .045, -.040, .013), (0, .0, -.040, .002)], fit, (0, 2, 4, 6), 6, .30)
def rasante(Z):                                                            # as seis poses de dex/pranchas/062_ataque.png
    g = lambda x, z, s, asa, ponta, a, b, ax=0: {'cabeca': (x, 0, 0), 'pos': (0, 0, z), 'salto': .08 * s, **par('asa', ax, 0, asa), **par('ponta', 0, 0, ponta), **{f'cauda{i + 1}': ((a, b, b, b)[i], 0, 0) for i in range(4)}}
    return cena((0, Z), (.18, g(-24, -.12, 3.0, 26, 18, -10, -6)), (.29, g(-30, -.17, 3.4, 32, 22, -14, -8)), (.41, g(40, .10, 3.2, 14, -24, 50, 22, 10), 'cai'), (.51, g(26, .38, .6, -4, -6, 52, 14), 'bate'), (.60, g(14, .44, .7, 6, 6, 44, 6)), (.74, g(-18, .24, 2.2, 22, 14, -26, -30)), (.88, g(-4, .06, 1.4, 4, 4, 4, 2)), (1, Z))
def plana(Z):                                                              # dex/pranchas/062_andar.png: plana em onda, a cauda ondula atras
    def f(t): u = lambda d=0.: 2 * np.pi * (t + d); return {'cabeca': (7 + 6 * np.cos(u(.22)), 4 * np.sin(u()), 4 * np.sin(u(.1))), 'salto': .08 + .055 * (1 + np.sin(u())), **par('asa', 0, 0, 12 * np.cos(u(.05))), **par('ponta', 0, 0, 14 * np.cos(u(-.10))), **{f'cauda{i + 1}': (11 + 12 * np.cos(u(-.14 * i - .05)), 0, 9 * np.sin(u(-.14 * i))) for i in range(4)}}
    return f
anima_voa(m, .08, 14, ritmo=2, queda='frente', cenas=dict(ataque=rasante, andar=plana), tempos=dict(ataque=1.5, andar=1.5))
if __name__ == '__main__': salva(m, __file__)
