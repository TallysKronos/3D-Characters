"""097 Galhim: filhote de veado timido, de capa vinho com pintas, galhos com bandeirinha e leque na cauda."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *

from cenas import *
PELO, CREM, VINHO, MUSGO = rampa('8c4c1c', 'bc702c', 'e6954a', 'f8b878'), rampa('b89470', 'e2c49c', 'fde8cc', 'fff6e8'), rampa('4c121c', '6c1c26', '8c2a32', 'a84048'), rampa('1c2a20', '2c4030', '40583c', '587450')
ROSA, GALHO, LARA, TINTA = rampa('a84c50', 'dc7c78', 'fcb0a4', 'ffd4c8'), rampa('3c1c10', '643420', '885036'), rampa('9c4c1c', 'd47c3c', 'f0a060'), rampa('180c0c'); pe_, cr, vi, mu, lr, gl = liso(PELO, .10), liso(CREM, .08), liso(VINHO, .12), liso(MUSGO, .12), liso(LARA, .10), liso(GALHO, .14)
m = Mascote('Galhim', (1024, 512), 4400)
quadrupede(m, (0, .42, -.10), (0, .43, .08), (0, .690, .150), (.072, .350, .150), (.070, .215, .150), (.070, .062, .155), (.098, .360, -.120), (.106, .200, -.180), (.104, .062, -.170)); m.osso('orelha', 'cabeca', (.095, .810, .120), True); m.osso('leque', 'quadril', (0, .580, -.270)); m.osso('fita', 'leque', (0, .490, -.375))
# ---- corpo redondo sob a capa
CP = [(-.275, .455, .050, .055), (-.250, .452, .125, .110), (-.170, .450, .172, .160), (-.050, .445, .190, .172), (.070, .440, .194, .176), (.170, .440, .172, .160), (.245, .440, .115, .115), (.285, .435, .045, .050)]; at = lambda z, i: np.interp(z, [c[0] for c in CP], [c[i] for c in CP])
def sp(z, g, e=0.): g = np.radians(g); return ((at(z, 2) + e) * np.sin(g), at(z, 1) + (at(z, 3) + e) * np.cos(g), z)
def corpo(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(VINHO, luz=t.luz * .5 + .32); f1 = z > .285 - .80 * abs(y - .585) * (y < .585) - 9 * (y > .585) * 0; frente_ = (y < .580) & (a < .010 + .62 * (.580 - y)) & (z > .10); b = y < .335 + .16 * np.clip(-z - .02, 0, .3) + .25 * np.clip(z - .06, 0, .02) * 0; t.cor(CREM, b | frente_, luz=t.luz * .4 + .46); t.cor(CREM, frente_ & (a < .003), luz=.2)
    return t.img
m.tubo('quadril', [(0, y, z, w, h) for z, y, w, h in CP[:5]], corpo, 14, (0, 1, 0), dens=1.1); m.tubo('tronco', [(0, y, z, w * k, h * k) for (z, y, w, h), k in zip([(-.090, .446, .185, .168)] + CP[4:], (.97, 1, 1, 1, 1))], corpo, 14, (0, 1, 0), dens=1.3)
# capa dianteira e traseira em relevo, com debrum e pintas
def capa(pin):
    def f(t):
        t.cor(VINHO, luz=t.luz * .45 + .36); t.cor(LARA, (t.beira < .013) & (t.r > .55), luz=.62)
        for y, z in pin: t.cor(CREM, np.hypot(t.y - y, t.z - z) < .0185, luz=.8)
        return t.img
    return f
cp = lambda z, g, e=.012: sp(z, g, e)
FR = [[cp(.050, 0), cp(.100, 12), cp(.165, 22), cp(.225, 34), cp(.262, 40)], [cp(-.030, 24), cp(.050, 40), cp(.130, 52), cp(.200, 62), cp(.245, 66)], [cp(-.055, 58), cp(.015, 74), cp(.090, 86), cp(.165, 92), cp(.222, 88)], [cp(-.040, 92), cp(-.005, 106), cp(.050, 116), cp(.115, 122), cp(.170, 114)]]
chapa(m, 'tronco', FR, .013, capa([(.485, .115), (.435, .070), (.385, .025)]), (1, .4, .2), True, 1.3); friso(m, 'tronco', [cp(.268, 40, .024), cp(.256, 53, .026), cp(.250, 66, .024), cp(.238, 77, .024), cp(.227, 88, .024), cp(.200, 101, .024), cp(.172, 114, .022)], .0105, lr, True, 4)
TR = [[cp(-.020, 0), cp(-.100, 0), cp(-.190, 0), cp(-.262, 0, .02)], [cp(-.010, 40), cp(-.100, 42), cp(-.190, 44), cp(-.262, 46)], [cp(-.005, 80), cp(-.100, 80), cp(-.190, 80), cp(-.262, 84)], [cp(.000, 116), cp(-.100, 112), cp(-.190, 106), cp(-.258, 104)]]
chapa(m, 'quadril', TR, .012, capa([(.395, -.080), (.415, -.135), (.445, -.190)]), (1, .5, 0), True, 1.2)
SO = [[cp(-.060, 0, .030), cp(-.140, 0, .034), cp(-.220, 0, .034), cp(-.275, 0, .05)], [cp(-.070, 30, .026), cp(-.150, 34, .030), cp(-.225, 38, .030), cp(-.285, 44, .035)], [cp(-.120, 62, .022), cp(-.165, 52, .026), cp(-.230, 62, .024), cp(-.290, 70, .03)]]; chapa(m, 'quadril', SO, .012, lambda t: (t.cor(VINHO, luz=t.luz * .4 + .34 + .10 * (((t.c * 3) % 1) < .5)), t.cor(VINHO, t.beira < .005, luz=.02), t.img)[-1], (.4, 1, 0), True)
# ---- pescoco, gola e no
m.tubo('tronco', [(0, .790, .115, .046, .050), (0, .720, .132, .052, .058), (0, .650, .142, .058, .062), (0, .575, .140, .082, .092)], lambda t: (t.cor(PELO, luz=t.luz * .5 + .30), t.cor(CREM, t.u < .34, luz=t.luz * .4 + .46), t.img)[-1], 10, tampa=False)
friso(m, 'tronco', [(0, .620, .060), (.060, .612, .085), (.078, .596, .150), (.050, .580, .215), (0, .568, .245)], .0135, lr, True, 5); no_flor(m, 'tronco', (0, .560, .262), .022, .019, vi, (0, .2, 1), k=6)
# ---- cabeca
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(PELO, luz=t.luz * .5 + .34); t.cor(CREM, (z > .10) & (y < .745 + .12 * np.clip(.24 - z, 0, .1) - .1 * np.clip(a - .08, 0, 1)), luz=t.luz * .4 + .48); t.cor(CREM, (z > .12) & (np.hypot((a - .070) / .052, (y - .782) / .062) < 1), luz=t.luz * .4 + .48)
    olhar(t, (.073, .776, .225), (.60, .06, .80), .036, .047, (rampa('4c240c'), rampa('a45c2c')), bravo=-.14, cilio=.75, tam=.76, pupila=.40, alta=1.2, fino=.004); t.cor(GALHO, (z > .16) & (abs(y - .848 + .35 * (a - .045)) < .0045) & (a > .034) & (a < .074), luz=.2); t.cor(TINTA, (z > .312) & (y > .736), luz=0.); t.cor(TINTA, (z > .27) & (a < .010) & (abs(y - .713) < .0035), luz=0.); return t.img
molde(m, 'cabeca', [[(0, .750, .038)] * 6, [(0, .790, .050), (.045, .785, .050), (.066, .755, .052), (.060, .722, .055), (.035, .705, .060), (0, .702, .06)], [(0, .885, .095), (.066, .872, .095), (.106, .795, .095), (.098, .735, .100), (.050, .698, .105), (0, .694, .11)], [(0, .905, .160), (.066, .890, .158), (.112, .795, .150), (.102, .732, .155), (.050, .696, .165), (0, .692, .17)], [(0, .875, .215), (.054, .862, .212), (.094, .785, .196), (.088, .730, .200), (.046, .698, .212), (0, .694, .215)],
    [(0, .810, .255), (.030, .803, .252), (.056, .760, .242), (.054, .725, .243), (.032, .700, .250), (0, .697, .252)], [(0, .765, .300), (.017, .762, .299), (.030, .738, .293), (.029, .720, .291), (.017, .704, .290), (0, .702, .29)], [(0, .752, .322), (.010, .750, .321), (.015, .740, .319), (.013, .730, .316), (.007, .722, .313), (0, .720, .312)], [(0, .740, .327)] * 6], cara, 2.2)
for a, b, r in (((.085, .745, .120), (.142, .700, .080), .026), ((.070, .720, .130), (.112, .672, .095), .024)): a, b = V(*a), V(*b); mecha(m, 'cabeca', a, (a + b) / 2, b, r, cr, True, .45, 4)
for x, y, z, X, Y, Z_, p in ((0, .892, .170, 0, .945, .215, False), (.028, .888, .150, .052, .938, .165, True), (0, .895, .110, 0, .930, .050, False)): mecha(m, 'cabeca', (x, y, z), ((x + X) / 2, (y + Y) / 2, (z + Z_) / 2), (X, Y, Z_), .024, pe_, p, .6, 4)
# orelhas enormes
def ore(t): t.cor(PELO, luz=t.luz * .45 + .32); d = (t.u < .40) & (t.v > .16) & (t.v < .93); t.cor(ROSA, d, luz=.72 - .26 * (t.u > .26)); t.cor(ROSA, d & (abs(t.u - .12) < .02), luz=.25); return t.img
m.tubo('orelha', [(.080, .805, .120, .034, .018), (.130, .828, .115, .058, .026), (.195, .848, .100, .070, .026), (.260, .880, .080, .042, .016), (.302, .908, .062, 0, 0)], ore, 9, (.30, 0, 1), True, 1.4)
# galhos com bandeirinha
g0, g1, g2, g3 = V(.040, .880, .130), V(.066, .945, .120), V(.052, 1.0, .115), V(.140, .985, .110)
friso(m, 'cabeca', [g0, g1, g2], .0125, gl, True, 5); friso(m, 'cabeca', [g1, g3], .0105, gl, True, 5); [bola(m, 'cabeca', p, .0170, gl, True, 6) for p in (g2, g3)]; m.placa('cabeca', [g1 + V(.004, .012, 0), g2, g3], liso(ROSA, .12), liso(ROSA, .0), (0, 0, 1), True)
# ---- pernas musgo de casco
def perna(t): t.cor(MUSGO, luz=t.luz * .5 + .30); return t.img
m.tubo('braco', [(.070, .400, .150, .042, .048), (.072, .300, .150, .034, .038), (.070, .210, .150, .024, .028)], perna, 7, par=True, tampa=False); m.tubo('antebraco', [(.070, .245, .150, .026, .030), (.070, .140, .152, .019, .021), (.070, .055, .156, .023, .026)], perna, 7, par=True, tampa=False)
m.tubo('coxa', [(.092, .420, -.115, .050, .070), (.102, .310, -.130, .042, .054), (.106, .195, -.182, .025, .029)], lambda t: (perna(t), t.cor(CREM, t.y > .315, luz=t.luz * .4 + .42), t.img)[-1], 7, par=True, tampa=False); m.tubo('canela', [(.106, .235, -.168, .027, .034), (.106, .140, -.180, .019, .021), (.104, .055, -.170, .023, .026)], perna, 7, par=True, tampa=False)
for o, x, z in (('mao', .070, .165), ('pe', .104, -.160)):
    for s in (1, -1): m.tubo(o, [(x + s * .013, .062, z - .010, .014, .020), (x + s * .015, .028, z + .004, .018, .030), (x + s * .015, .0, z + .012, .018, .036)], liso(rampa('241814', '40302c', '64504c'), .14), 6, par=True)
# ---- leque e folhas da cauda
bola(m, 'leque', (0, .585, -.285), .022, vi, n=6); O = V(0, .585, -.295); fan = lambda r, g: O + V(0, np.cos(np.radians(g)), -np.sin(np.radians(g))) * r
def lq(t): t.cor(CREM, luz=.66 + .16 * (((t.c * 4) % 1) < .5)); t.cor(VINHO, (t.r > .86) | (t.c < .05) | (t.c > .95), luz=.5); return t.img
chapa(m, 'leque', [[fan(.012, g) for g in np.linspace(5, 135, 5)], [fan(.080, g) + V(.010 * (-1) ** i, 0, 0) for i, g in enumerate(np.linspace(5, 135, 5))], [fan(.150, g) for g in np.linspace(5, 135, 5)]], .010, lq, (1, 0, 0), False, 1.2)
vareta(m, 'fita', (0, .505, -.370), (0, .455, -.392), .0065, vi); no_flor(m, 'fita', (0, .445, -.395), .013, .011, vi, (1, 0, 0), k=5)
for s, c, y, z in ((1, VINHO, .270, -.400), (-1, CREM, .350, -.480)): a, b = V(0, .440, -.395), V(.012 * s, y, z); lamina(m, 'fita', [(*a, .006), (*(a + (b - a) * .35), .026), (*(a + (b - a) * .7), .026), (*b, .002)], .008, liso(c, .10), (1, 0, 0), .006, False)
def marrada(Z, pn, P):                                                     # sem prancha: recua com medo, criar coragem, galope curto e cabecada de galhos
    orel = lambda a, z=0: par('orelha', a, 0, z); pele = lambda a: {'leque': (a, 0, 0), 'fita': (a * .8, 0, 0)}
    medo = {**P((0, 0, .22, 0), (0, 0, .32, 0), (.04, 0, .10, 0)), 'pos': (0, 0, -.22 * pn.L), 'baixa': .14, 'quadril': (-4, 0, 0), 'tronco': (-3, 0, 0), 'cabeca': (-12, 10, 6), **orel(0, -22), **pele(-12)}
    mira_ = {**P((.04, 0, .20, 0), (.04, .34, .16, 24), (.05, 0, .10, 0)), 'pos': (0, 0, -.26 * pn.L), 'baixa': .16, 'quadril': (4, 0, 0), 'tronco': (9, 0, 0), 'cabeca': (40, 0, 0), **orel(0, -30), **pele(8)}
    pula_ = {'leva': .10, 'salto': .10 * pn.H, 'quadril': (-8, 0, 0), 'tronco': (-4, 0, 0), 'cabeca': (26, 0, 0), 'braco_D': (-50, 0, 0), 'braco_E': (-40, 0, 0), **par('antebraco', 28), **par('mao', 10), **par('coxa', 40), **par('canela', 6), **par('pe', 24), **orel(0, -34), **pele(20)}
    bate = {**P((.05, 0, .34, 0), (.05, 0, .16, 0), (.05, 0, -.28, 22), (.05, 0, -.40, 26)), 'baixa': .30, 'leva': .19, 'quadril': (10, 0, 0), 'tronco': (16, 0, 0), 'cabeca': (56, 0, 0), **orel(0, -24), **pele(26)}
    ergue = {**P((.03, 0, .20, 0), (.03, 0, .08, 0), (.03, 0, -.12, 6)), 'baixa': .08, 'leva': .13, 'quadril': (-2, 0, 0), 'tronco': (-4, 0, 0), 'cabeca': (-22, 0, 0), **orel(0, 10), **pele(-10)}
    return cena((0, Z), (.16, medo), (.29, mira_), (.36, {**mira_, 'baixa': .22}), (.45, pula_, 'bate'), (.54, bate, 'cai'), (.61, {**bate, 'cabeca': (50, 0, 0), 'baixa': .26}), (.74, ergue, 'bate'), (.88, {**P((0, .08, .06, 6), (0, 0, .04, 0)), 'baixa': .08, 'leva': .05}), (1, Z))
passinho = marcha4(.86, (.62, .34), .56, 0, 26, 60, 0, (0, .5, .5, 0), (.05, .04), (-1, -1), (3, 4), (2, 3), (-2, 5), lambda u: {**par('orelha', 0, 0, -6 + 6 * np.cos(2 * u(-.18))), 'leque': (4 * np.cos(2 * u(-.1)), 8 * np.sin(u()), 0), 'fita': (6 * np.cos(2 * u(-.2)), 0, 5 * np.sin(u(-.15)))})      # sem prancha: patas altas, como na arte
anima_quadrupede(m, 24, nuca=.7, cenas=dict(ataque=marrada, andar=passinho), tempos=dict(ataque=1.6, andar=.85), mexe={'orelha': (0, 4, 4), 'leque': (4, 5, 0), 'fita': (5, 0, 3)})
if __name__ == '__main__': salva(m, __file__)
