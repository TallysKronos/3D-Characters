"""163 Plumico: bebe coruja-pipa em losango ameixa, mascara de coracao, olhos roxos fechados de raiva e duas penas listradas."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from feras import *
from cenas import *

AMX, CREM, MAG, TINTA = rampa('2c1826', '442234', '642e50', '8a4a70'), rampa('b49484', 'dcc0ac', 'fcead8', 'fff8ee'), rampa('5c2450', '7e3468', 'a04c8c', 'c478b0'), rampa('140810'); IRIS = (rampa('6c2060'), rampa('b454ac')); am, mg = liso(AMX, .10), liso(MAG, .12)
m = Mascote('Plumico', (1024, 1024), 4000, min_tri=300); m.osso('corpo', None, (0, .580, 0)); m.osso('asa', 'corpo', (.190, .610, 0), True)
p = Pele(m, 1500, .0130, .04); H = (0, 1, 0)
p.gomo('corpo', [(0, 1.0, 0, .008, .008), (0, .900, -.004, .092, .058), (0, .780, -.006, .198, .130), (0, .690, -.006, .262, .178), (0, .610, -.006, .285, .205), (0, .520, -.004, .248, .184), (0, .400, .0, .160, .118), (0, .290, .006, .080, .060), (0, .185, .010, .006, .006)], 'corpo', quad=1.75, ponta=.4); p.gomo('asa', [(.190, .612, -.010, .185, .110), (.290, .612, -.018, .104, .062), (.395, .612, -.028, .006, .006)], 'asa', .05, frente=H, quad=1.6, ponta=.4)
p.gomo('cenho', [(.030, .625, .195, .018), (.100, .680, .160, .022), (.180, .725, .100, .016)], 'corpo', .035); p.gomo('orbita', [(.060, .580, .215, .026), (.125, .610, .180, .030)], 'corpo', .035, cava=True)
masc = [(-.01, .655), (.028, .735), (.056, .785), (.070, .742), (.092, .806), (.122, .752), (.138, .800), (.170, .772), (.184, .738), (.206, .752), (.250, .706), (.226, .650), (.230, .600), (.214, .530), (.176, .478), (.110, .440), (.050, .402), (.014, .368), (-.01, .355)]
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(AMX, luz=t.luz + .04); f = z > -.02; t.cor(AMX, (a < .006) & ((y > .66) | (z < 0)), luz=.15); t.cor(AMX, f & (y < .47) & (a < .30 * (.47 - y) + .012), luz=t.luz + .22)
    t.cor(CREM, f & (t.n[..., 2] > -.15) & poli(a, y, masc), luz=t.luz * .4 + .50); t.cor(TINTA, f & poli(a, y, [(.010, .512), (.060, .560), (.120, .620), (.190, .668), (.166, .600), (.158, .560), (.120, .520), (.060, .518)]), luz=.1)
    olho_pele(t, a, y, z, (.0940, .580, .192), (.42, .05, .91), .0580, .0520, IRIS, f, bravo=.62, palpebra=.44, cilio=.5, tam=.88, pupila=.34, alta=1.25, fino=.0060); return t.img
p.faz(couro, [((0, .60, .17), .17, 2.6)])
m.tubo('corpo', [(0, .560, .196, .012, .010), (0, .520, .222, .034, .024), (0, .478, .238, .028, .024), (0, .432, .236, 0, 0)], lambda t: (t.cor(AMX, luz=t.luz * .6 + .30), t.cor(TINTA, (abs(t.y - .492 - .5 * abs(t.x)) < .0035), luz=.05), t.img)[-1], 6, tampa=False, dens=1.4)
pen = lambda t: (t.cor(MAG, luz=t.luz * .5 + .34), t.cor(CREM, abs(((t.r * 1.5 + abs(t.c - .5) * .8) % 1) - .5) < .20, luz=t.luz * .4 + .50), t.img)[-1]
for nome, s in (('fita', 1), ('cauda', -1)):
    B = V(.150 * s, .372, .0); m.osso(nome + '1', 'corpo', B); m.osso(nome + '2', nome + '1', (.180 * s, .200, .0)); bola(m, nome + '1', B, .030, mg, False, 8)
    lamina(m, nome + '1', [(.150 * s, .350, .0, .012), (.154 * s, .285, .004, .026), (.180 * s, .200, .0, .040)], .012, pen, (0, 0, 1), .010, False); lamina(m, nome + '2', [(.177 * s, .210, .0, .039), (.216 * s, .125, -.004, .044), (.254 * s, .050, -.004, .026), (.268 * s, .0, .0, .002)], .012, pen, (0, 0, 1), .010, False)
fi = lambda x, z=0: {'fita1': (x, 0, z), 'fita2': (x * .7, 0, z), 'cauda1': (x, 0, -z), 'cauda2': (x * .7, 0, -z)}
def silencio(Z):                                                           # encara parado, vira de perfil, some para o lado e corta com as penas
    g = lambda rx, ry, rz, x, z, s, asa, f, fz=0: {'corpo': (rx, ry, rz), 'pos': (x, 0, z), 'salto': s, **par('asa', 0, -asa * .5, asa), **fi(f, fz)}
    return cena((0, Z), (.14, g(8, 0, 0, 0, -.03, .15, -8, 6)), (.24, g(8, 0, 0, 0, -.04, .15, -10, 4)), (.36, g(-10, -64, 14, -.12, -.10, .24, 20, 14, 14)), (.47, g(16, 30, -24, .06, .20, .17, -26, -30, 26), 'cai'), (.54, g(10, 110, -30, .10, .24, .17, -30, -36, 44), 'bate'), (.64, g(0, 180, -10, .06, .18, .19, 8, 10, 20)), (.78, g(-6, 300, 6, .0, .06, .18, 10, 6, -10)), (1, {**Z, 'corpo': (Z['corpo'][0], 359.9, 0) if 'corpo' in Z else (0, 359.9, 0)}))
def plana(Z):
    def f(t): u = lambda d=0., k=1: 2 * np.pi * (k * t + d); return {'corpo': (15 + 2 * np.sin(u(0, 2)), 7 * np.sin(u()), 12 * np.sin(u())), 'pos': (.030 * np.sin(u(.25)), 0, 0), 'salto': .14 + .018 * np.cos(u(.1, 2)), **par('asa', 0, 0, 9 * np.sin(u(-.05, 2))), 'fita1': (-20, 0, 10 * np.sin(u(-.12))), 'fita2': (-14, 0, 14 * np.sin(u(-.24))), 'cauda1': (-20, 0, 10 * np.sin(u(-.12))), 'cauda2': (-14, 0, 14 * np.sin(u(-.24)))}
    return f
anima_voa(m, .12, 9, ritmo=1, golpe='giro', queda='costas', cenas=dict(ataque=silencio, andar=plana), tempos=dict(ataque=1.5, andar=1.5))
if __name__ == '__main__': salva(m, __file__)
