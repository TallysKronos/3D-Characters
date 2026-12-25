"""058 Brasim: espirito de brasa sem membros, de capuz de membrana, orelhas redondas e no na cauda."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *

VERM, ESC, LAR, CREM = rampa('701418', '9c2629', 'ca3539', 'e05a56'), rampa('201614', '342622', '453330', '5e4742'), rampa('b06418', 'e08a28', 'fcab42', 'ffd080'), rampa('b08c60', 'dcbc90', 'fadfb9', 'fff4dc')
AGUA, BOCA, LING, TINTA = rampa('2c9488', '53c3b6', '90e8dc'), rampa('5a0e14', '8c1c20'), rampa('c04450', 'ea6870', 'f89498'), rampa('140a0a'); vm, cr = liso(VERM, .08), liso(CREM, .10)
m = Mascote('Brasim', (512, 512), 2600)
m.osso('cabeca', None, (0, .60, 0)); m.osso('crista', 'cabeca', (0, .80, -.03)); m.osso('orelha', 'cabeca', (.165, .690, -.05), True); m.osso('aba', 'cabeca', (.145, .560, -.03), True)
# ---- rosto que ri
def cara(t):
    a, y, f = abs(t.x), t.y, t.z > .08; t.cor(ESC, luz=t.luz * .55 + .22)
    ol = lambda k: (((a - .100) / (.052 + k)) ** 2 + ((y - .634) / (.043 + k)) ** 2 < 1) & (((a - .100) / (.050 - k)) ** 2 + ((y - .612) / (.036 - k * .8)) ** 2 > 1) & (y > .624 - k); t.cor(TINTA, f & ol(.006), luz=0.); t.cor(AGUA, f & ol(0), luz=.45 + .3 * (y > .655))
    top = .596 - .014 * np.cos(np.clip(a / .085, 0, 1) * 2 * np.pi) * (a < .085); w = .078 * np.sqrt(np.clip(1 - ((.600 - y) / .112) ** 2, 0, 1)); M = f & (y < top) & (y > .490) & (a < w)
    t.cor(TINTA, f & (y < top + .007) & (y > .482) & (a < w + .008), luz=0.); t.cor(TINTA, f & (abs(y - .604 - .7 * np.clip(a - .076, 0, 1)) < .006) & (a > .070) & (a < .094), luz=0.); t.cor(BOCA, M, luz=.7); t.cor(LING, M & ((a / .058) ** 2 + ((y - .500) / .046) ** 2 < 1), luz=.45 + .3 * (y > .52)); return t.img
m.tubo('cabeca', [(0, .765, .060, .060, .060), (0, .735, .070, .130, .120), (0, .670, .080, .188, .158), (0, .600, .082, .200, .172), (0, .535, .080, .168, .152), (0, .480, .075, .095, .100), (0, .455, .070, .030, .040)], cara, 16, dens=1.9)
# ---- capuz: concha por tras do rosto, com a borda saltada
def capuz(t): t.cor(VERM, luz=t.luz * .5 + .30); t.cor(VERM, t.y < .47, luz=t.luz * .4 + .22); return t.img
L = [(0, .800, .045), (.110, .775, .040), (.190, .700, .030), (.212, .610, .035), (.190, .520, .060), (.110, .455, .105), (0, .425, .130)]
molde(m, 'cabeca', [[(0, .640, -.205)] * 7, [(0, .770, -.150), (.090, .745, -.155), (.150, .690, -.160), (.170, .610, -.165), (.150, .530, -.160), (.090, .470, -.150), (0, .440, -.140)], [(0, .830, -.050), (.120, .800, -.055), (.200, .710, -.060), (.222, .610, -.060), (.200, .510, -.050), (.115, .435, -.030), (0, .400, -.010)], L, [tuple(V(*p) * V(.90, 1, 1) - V(0, (p[1] - .61) * .08, .035)) for p in L]], capuz, 1.2)
friso(m, 'cabeca', [L[i] for i in (0, 1, 2, 3, 4, 5, 6)], .011, liso(VERM, .16), True, 5)
def funil(t): t.cor(VERM, luz=t.luz * .5 + .30); t.cor(TINTA, (abs(t.x) < .024 * (1.1 - .6 * t.v) + .005) & (t.u < .5), luz=0.); t.cor(CREM, (abs(t.x) < .024 * (1.1 - .6 * t.v)) & (t.u < .5), luz=t.luz * .4 + .46); return t.img
m.tubo('cabeca', [(0, .500, .000, .170, .165), (0, .430, .020, .125, .130), (0, .360, .025, .074, .080), (0, .300, .015, .036, .040), (0, .262, .010, .020, .022)], funil, 10, dens=1.4)
# abas laterais e de tras: membranas em ponta, com avesso escuro
def aba(t): t.cor(VERM, luz=.56 + .16 * (t.y > .50)); return t.img
av = lambda t: (t.cor(VERM, luz=.22), t.img)[-1]
for q in ([(.190, .640, -.010), (.275, .575, -.015), (.348, .440, -.020), (.225, .455, .020), (.125, .385, .050), (.110, .500, .090)], [(.190, .640, -.010), (.275, .575, -.015), (.348, .440, -.020), (.225, .450, -.050), (.120, .385, -.060), (.130, .520, -.110)]): m.placa('aba', q, aba, av, (.4, .3, 1 if q[4][2] > 0 else -1), True, 1.)
for s in (1, -1): m.placa('cabeca', [(0, .600, -.195), (0, .530, -.250), (0, .455, -.300), (.060 * s, .450, -.180), (.110 * s, .430, -.090), (.130 * s, .540, -.140)], aba, av, (s, .2, -.7), livre=True)
# ---- crista em lua com faixa creme
def cris(t): t.cor(VERM, luz=t.luz * .5 + .30); t.cor(VERM, t.u > .62, luz=.26); k = np.where(t.v < .5, .046, .092 * (1 - t.v)); t.cor(TINTA, t.u < k * 1.9 + .02, luz=0.); t.cor(CREM, t.u < k * 1.7, luz=t.luz * .4 + .46); return t.img
m.tubo('crista', [(0, .740, -.040, .180, .130), (.010, .835, -.050, .166, .120), (.045, .900, -.085, .134, .098), (.105, .945, -.150, .098, .072), (.185, .955, -.230, .064, .050), (.265, .935, -.300, .034, .028), (.350, .885, -.360, 0, 0)], cris, 10, (-.35, .30, 1), dens=1.5, livre=True)
def ore(t): t.cor(ESC, luz=t.luz * .5 + .25); x, y, f = t.plano((.245, .705, -.05), (.45, 0, .9)); r = np.hypot(x, y); t.cor(LAR, f & (r < .098), luz=.70 - .24 * (r > .080) + .1 * (y > .03)); return t.img
W = uni(V(.45, 0, .9)); C = V(.240, .705, -.055); m.tubo('orelha', [(*(C + W * d), r, r) for d, r in ((.062, .050), (.045, .094), (.0, .118), (-.045, .094), (-.066, 0))], ore, 12, (0, 1, 0), True, 1.5)
# ---- no e cauda de folha
m.osso('cauda1', 'cabeca', (0, .270, .010)); m.osso('cauda2', 'cauda1', (0, .205, .010)); bola(m, 'cauda1', (0, .240, .010), .046, cr, n=8)
m.tubo('cauda2', [(0, .212, .010, .016, .014), (0, .160, .012, .058, .036), (0, .105, .010, .064, .036), (0, .050, .002, .034, .020), (0, .0, -.012, 0, 0)], lambda t: (t.cor(VERM, luz=.58 - .20 * (t.x > .012 + .02 * np.sin(t.y * 40)) * (t.z > 0) + .1 * (t.v < .2)), t.img)[-1], 8, tampa=False)
def cabecada(Z):                                                           # as seis poses de dex/pranchas/058_ataque.png
    g = lambda x, z, s, a, b, cr=0, ab=0, r=0: {'cabeca': (x, 0, r), 'pos': (0, 0, z), 'salto': .07 * s, 'cauda1': (a, 0, 0), 'cauda2': (b, 0, 0), 'crista': (cr, 0, 0), **par('aba', 0, 0, ab), **par('orelha', 0, 0, ab * .4)}
    return cena((0, Z), (.20, g(-30, -.16, 1.8, -24, -26, 8, -10, 8)), (.31, g(-36, -.21, 1.6, -30, -30, 10, -14, 10)), (.40, g(24, .12, 2.6, 52, 30, 22, 14), 'cai'), (.47, g(-10, .40, 2.8, 30, 24, -16, 20), 'bate'), (.56, g(-14, .42, 2.8, 14, 12, -20, 24)), (.70, g(64, .26, 3.4, -58, -40, 10, -8)), (.86, g(-8, .06, 1.6, 14, 10)), (1, Z))
def boia(Z):                                                               # dex/pranchas/058_andar.png: sobe e desce em arcos, a rabiola atrasa
    def f(t): u = lambda d=0.: 2 * np.pi * (t + d); return {'cabeca': (9 - 9 * np.cos(u(.05)), 5 * np.sin(u()), 6 * np.sin(u(.1))), 'salto': .07 + .085 * (1 - np.cos(u())) , 'cauda1': (22 + 20 * np.cos(u(-.12)), 0, 6 * np.sin(u(-.1))), 'cauda2': (16 + 22 * np.cos(u(-.24)), 0, 9 * np.sin(u(-.2))), 'crista': (5 * np.cos(u(-.1)), 0, 0), **par('aba', 0, 0, 9 * np.sin(u(-.05)))}
    return f
anima_voa(m, .07, cenas=dict(ataque=cabecada, andar=boia), tempos=dict(ataque=1.3, andar=1.2), mexe={'crista': (3, 0, 2), 'aba': (0, 0, 4)})
if __name__ == '__main__': salva(m, __file__)
