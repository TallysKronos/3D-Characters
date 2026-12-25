"""080 Coromar: filhote de baleia que nada no ar, de elmo de ondas, vela de caracol e concha na corda."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *

from cenas import *
AZUL, BR, MAGE, LARA = rampa('111c40', '1a2c5c', '264278', '3c5c98'), rampa('b8a690', 'e4d6c2', 'fdf1e2', 'fffaf4'), rampa('4c0818', '80102c', 'ae1040', 'd03c60'), rampa('a4502c', 'dc7c50', 'f59868', 'ffc09c')
CORDA, ROXO, TINTA = rampa('a08868', 'd8c49c', 'f4e4c0', 'fff6dc'), rampa('2a1030', '481c50', '64306c'), rampa('0a0c1c'); az, br, mg, lr, cd, rx = liso(AZUL, .10), liso(BR, .08), liso(MAGE, .12), liso(LARA, .10), liso(CORDA, .10), liso(ROXO, .14)
m = Mascote('Coromar', (1024, 512), 4300); Zc = lambda x: -(x + .10)
m.osso('corpo', None, (0, .48, .08)); m.osso('cauda1', 'corpo', (0, .450, Zc(.02))); m.osso('cauda2', 'cauda1', (0, .500, Zc(.24))); m.osso('asa', 'corpo', (.235, .455, .125), True); m.osso('ponta', 'asa', (.330, .245, .010), True); m.osso('fita1', 'cauda1', (0, .600, Zc(.25))); m.osso('fita2', 'fita1', (0, .790, Zc(.42)))
def onda_(t, a, b, r, s=1):                                                # caracol de onda: crista e barriga
    d, g = np.hypot(a, b), np.arctan2(b, a * s) / (2 * np.pi); return (d < r) & (((d / r * 1.25 - g) % 1) < .55)
def pele(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(AZUL, luz=t.luz * .55 + .28); lim = np.interp(z, [-.40, -.25, -.05, .12, .30, .44, .52], [.520, .470, .455, .455, .430, .405, .440]); fx = (z < .16) & (y < lim + np.interp(z, [-.34, -.1, .16], [.05, .085, .02])); t.cor(MAGE, fx | (z < -.24), luz=t.luz * .5 + .34); t.cor(BR, (y < lim) & (z > -.38), luz=t.luz * .40 + .50)
    for k in (.06, .12, .18): t.cor(BR, (y < lim - .015) & (abs(a - k - .10 * np.clip(.15 - z, 0, .3)) < .0022) & (z > -.2) & (z < .33), luz=.28)
    # boca sorrindo
    ym = .425 + .55 * np.clip(a - .06, 0, 1) ** 1.35 - .0; b = (z > .20) & (a < .205) & (y > ym - .056 * np.clip(1 - (a / .20) ** 2, 0, 1)) & (y < ym + .016 * np.clip(1 - (a / .205) ** 2, 0, 1)); t.cor(rampa('7c1430'), b, luz=0.); t.cor(rampa('e4607c'), b & (y < ym - .024) & (a < .15), luz=0.); t.cor(TINTA, (z > .20) & (a < .215) & (abs(y - ym - .017 * np.clip(1 - (a / .205) ** 2, 0, 1)) < .0028), luz=0.)
    olhar(t, (.192, .508, .350), (.62, .10, .78), .052, .037, (rampa('0c5c50'), rampa('2cb898')), bravo=.34, cilio=.7, palpebra=.66, tam=.60, pupila=.34, alta=1.25, fino=.0035); x, y2, f = t.plano((.192, .512, .350), (.62, .10, .78)); t.cor(BR, f & poli(x, y2, [(-.050, .012), (-.040, .024), (.020, .046), (.080, .060), (.050, .038), (.0, .026)]), luz=.85); return t.img
R = [(.545, .485, 0, 0), (.525, .492, .100, .062), (.480, .497, .180, .105), (.390, .494, .238, .142), (.270, .492, .266, .164), (.120, .484, .262, .160), (-.020, .465, .222, .132), (-.120, .452, .178, .104)]
m.tubo('corpo', [(0, y, z, w, h) for z, y, w, h in R], pele, 16, (0, 1, 0), dens=1.75, tampa=False)
m.tubo('cauda1', [(0, y, z, w, h) for z, y, w, h in ((-.040, .462, .205, .122), (-.120, .451, .172, .100), (-.210, .455, .125, .076), (-.300, .478, .082, .056), (-.350, .502, .060, .046))], pele, 12, (0, 1, 0), tampa=False)
m.tubo('cauda2', [(0, y, z, w, h) for z, y, w, h in ((-.310, .484, .072, .050), (-.390, .520, .048, .036), (-.470, .532, .036, .024))], pele, 9, (0, 1, 0))
# elmo: chapa azul com ondas e debrum laranja
EL = [(.540, .492), (.505, .530), (.44, .575), (.340, .620), (.230, .650), (.120, .650)]
def el(z, a): y0 = np.interp(z, [r[0] for r in R][::-1], [r[1] for r in R][::-1]); w = np.interp(z, [r[0] for r in R][::-1], [r[2] for r in R][::-1]); h = np.interp(z, [r[0] for r in R][::-1], [r[3] for r in R][::-1]); g = np.radians(a); return ((w + .012) * np.sin(g), y0 + (h + .012) * np.cos(g), z)
def elmo(t):
    t.cor(AZUL, luz=t.luz * .5 + .30); x, z = abs(t.x), t.z; t.cor(BR, onda_(t, x - .092, z - .315, .062), luz=.82); t.cor(BR, (abs(x - .040 - .55 * (z - .36)) < .012) & (z > .34) & (z < .47), luz=.82); t.cor(BR, onda_(t, x - .175, z - .200, .036, -1), luz=.82); t.cor(AZUL, t.beira < .004, luz=.05); return t.img
C_ = [(.520, 0, 10, 20, 24), (.470, 0, 22, 44, 52), (.385, 0, 24, 48, 66), (.290, 0, 25, 50, 73), (.205, 0, 26, 52, 78), (.135, 0, 26, 52, 82)]; G = [[el(z - .035 * (k == 0) * (i == 0), a) for k, a in enumerate(g)] for i, (z, *g) in enumerate(C_)]
chapa(m, 'corpo', G, .012, elmo, (0, 1, 0), True, 1.3); friso(m, 'corpo', [el(.505, 0), el(.500, 16), el(.462, 38), el(.445, 52), el(.385, 66), el(.290, 73), el(.205, 78), el(.130, 82)], .0145, lr, True, 5); friso(m, 'corpo', [el(.128, a) for a in (0, 26, 52, 82)], .0145, lr, True, 5)
# nadadeiras compridas com punho laranja
def nad(t): t.cor(AZUL, luz=t.luz * .5 + .30); u = t.c; t.cor(BR, u > .50 + .10 * np.sin(t.r * 5), luz=t.luz * .3 + .56); t.cor(BR, (u > .5) & (abs((u - .5) * 2 - .55 - .2 * t.r) < .035), luz=.30); t.cor(BR, onda_(t, (t.c - .27) * .16, t.y - (.350 if t.y.mean() > .24 else .170), .030), luz=.84); t.cor(LARA, (abs(u - .50 - .10 * np.sin(t.r * 5)) < .055), luz=.62); return t.img
NA = lambda k: V(.255 + .175 * k, .435 - .425 * k, .115 - .245 * k)
def lin(k, w, d=.014): p = NA(k); ax = uni(V(.175, -.425, -.245)); n = V(.50, .30, .70); n = uni(n - ax * (n @ ax)); f = uni(np.cross(n, ax)); f = f if f[0] > 0 else -f; w = w * 1.2; return [p + f * w, p + f * w * .45 + n * d, p - f * w * .30 + n * d, p - f * w * .9]
chapa(m, 'asa', [lin(k, w) for k, w in ((0, .058), (.22, .082), (.50, .092))], .026, nad, (.5, .3, .7)); chapa(m, 'ponta', [lin(k, w, d) for k, w, d in ((.42, .088, .012), (.66, .078, .012), (.86, .046, .008), (1, .006, .001))], .022, nad, (.5, .3, .7)); aro(m, 'asa', NA(.06), .092, .062, .020, lr, 10, (.175, -.425, -.245), True, (1, .3, 0))
# vela: canos creme, membranas e nos
P_ = lambda *q: [(0, y, Zc(x)) for x, y in q]; ar1 = P_((-.36, .645), (-.335, .735), (-.275, .820), (-.180, .890), (-.040, .925)); gan = P_((-.040, .925), (.055, .915), (.120, .860), (.130, .800), (.112, .760)); ar2 = P_((-.040, .925), (-.100, .850), (-.125, .760), (-.095, .640)); sulco = P_((-.095, .640), (-.030, .545), (.080, .520), (.180, .550), (.250, .595))
for o, q in (('corpo', ar1), ('corpo', gan), ('corpo', ar2)): friso(m, o, q, .0185, cd, False, 6)
friso(m, 'cauda1', sulco, .015, cd, False, 5)
def mem(t): y, z = t.y, t.z; k = np.hypot(z - .02, (y - .60)) ; t.cor(AZUL, luz=.52); t.cor(BR, k < .235, luz=.72); t.cor(MAGE, k < .150, luz=.62); return t.img
v = P_((-.35, .66), (-.325, .735), (-.268, .815), (-.18, .880), (-.05, .915), (-.105, .85), (-.125, .76), (-.10, .64)); chapa(m, 'corpo', [[v[0], v[7]], [v[1], (0, .700, Zc(-.118))], [v[2], v[6]], [v[3], v[5]], [v[4], (0, .905, Zc(-.052))]], .012, mem, (1, 0, 0), False, 1.2)
v2 = P_((-.03, .915), (.05, .895), (.110, .845)); chapa(m, 'corpo', [[v2[0], (0, .885, Zc(-.045))], [v2[1], (0, .845, Zc(.02))], [v2[2], (0, .825, Zc(.085))]], .010, liso(AZUL, .16), (1, 0, 0), False)
q = P_((-.070, .620), (-.055, .690), (.0, .725), (.052, .705), (.058, .660), (.022, .645)); friso(m, 'corpo', q, .0125, cd, False, 5); chapa(m, 'corpo', [[(0, .60, Zc(-.075)), (0, .555, Zc(.0))], [(0, .690, Zc(-.050)), (0, .625, Zc(.0))], [(0, .715, Zc(.0)), (0, .665, Zc(.012))]], .012, liso(MAGE, .16), (1, 0, 0), False)
for o, x, y, r in (('corpo', -.36, .650, .024), ('corpo', -.040, .930, .027), ('corpo', -.095, .640, .023), ('cauda1', .250, .597, .025)): no_flor(m, o, (0, y, Zc(x)), r, r * .72, mg if x != -.095 else rx, (0, .3, 1), k=5)
# corda trancada e concha
def tr(t): t.cor(ROXO, luz=.40 + .40 * (((t.v * 9 + t.u) % 1) < .5)); return t.img
m.tubo('fita1', [(*p, .0125, .0125) for p in P_((.250, .600), (.285, .680), (.345, .745), (.430, .790))], tr, 5, (1, 0, 0), livre=True); m.tubo('fita2', [(*p, .0125, .0125) for p in P_((.410, .782), (.490, .808), (.560, .840))], tr, 5, (1, 0, 0), livre=True); X = V(0, .845, Zc(.565)); bola(m, 'fita2', X, .024, lr, n=6)
def concha(t): t.cor(BR, luz=.80 - .30 * (((t.c * 5) % 1) < .22)); t.cor(LARA, t.r < .14, luz=.6); return t.img
D = uni(V(0, .85, -.35)); LA = uni(V(.35, .35, .85)); cv = lambda r, a, e: X + D * r * np.cos(np.radians(a)) + LA * r * np.sin(np.radians(a)) + uni(np.cross(D, LA)) * e
chapa(m, 'fita2', [[cv(.018, a, 0) for a in (-60, -36, -12, 12, 36, 60)], [cv(.096, a, .024 * np.cos(np.radians(a))) for a in (-66, -40, -13, 13, 40, 66)], [cv(.155 - .012 * (abs(a) > 60), a, .012) for a in (-64, -39, -13, 13, 39, 64)]], .014, concha, tuple(np.cross(D, LA)), False, 1.2)
# cauda em leque
def leq(t): t.cor(MAGE, luz=t.luz * .5 + .34); t.cor(AZUL, t.c < .55, luz=t.luz * .5 + .30); t.cor(BR, abs(t.c - .52 - .12 * np.sin(t.r * 6)) < .12, luz=.8); return t.img
chapa(m, 'cauda2', [[(.012, .545, -.450), (.004, .535, -.530)], [(.100, .575, -.470), (.080, .560, -.610)], [(.215, .625, -.550), (.180, .610, -.690)], [(.310, .640, -.690), (.300, .638, -.716)]], .020, leq, (0, 1, 0))
def ondada(Z):                                                             # sem prancha: mergulha, sobe em arco e desce batendo a cauda
    g = lambda x, z, s, asa, a, b, y=0, r=0: {'corpo': (x, y, r), 'pos': (0, 0, z), 'salto': s, **par('asa', 0, 0, asa), **par('ponta', 0, 0, asa * .5), 'cauda1': (a, 0, 0), 'cauda2': (b, 0, 0), 'fita1': (a * .8, 0, 0), 'fita2': (b * .8, 0, 0)}
    return cena((0, Z), (.18, g(20, -.12, .10, 22, -16, -20)), (.28, g(26, -.16, .07, 30, -20, -26)), (.42, g(-46, .06, .42, -34, 26, 22), 'cai'), (.51, g(6, .24, .46, -10, -34, -40), 'reto'), (.59, g(30, .36, .20, 40, 18, 22), 'bate'), (.67, g(24, .36, .13, 30, 12, 8)), (.84, g(-10, .10, .20, -10, -8, -6)), (1, Z))
def nada(Z):                                                               # sem prancha: a onda corre da cabeca para a cauda
    def f(t): u = lambda d=0.: 2 * np.pi * (t + d); return {'corpo': (7 * np.sin(u()), 2 * np.sin(u(.2)), 3 * np.cos(u())), 'salto': .15 + .035 * np.cos(u(.08)), 'cauda1': (13 * np.sin(u(-.18)), 0, 0), 'cauda2': (20 * np.sin(u(-.34)), 0, 0), 'fita1': (10 + 9 * np.sin(u(-.3)), 0, 0), 'fita2': (12 * np.sin(u(-.45)), 0, 0), **par('asa', 5 * np.cos(u()), 0, 22 * np.sin(u(.05))), **par('ponta', 0, 0, 16 * np.sin(u(-.12)))}
    return f
anima_voa(m, .14, 14, ritmo=1, golpe='mergulho', queda='frente', deita={'corpo': (3, -14, 74), 'asa_E': (0, 0, 34), 'asa_D': (0, 0, 60), 'ponta_D': (0, 0, 0), 'cauda1': (-8, 0, 0), 'cauda2': (-8, 0, 0), 'fita1': (-14, 0, 0), 'fita2': (-10, 0, 0)}, cenas=dict(ataque=ondada, andar=nada), tempos=dict(ataque=1.7, andar=1.3))
if __name__ == '__main__': salva(m, __file__)
