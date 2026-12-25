"""128 Lunim: bebe-pipa de cara de lobo, arco de bambu, membranas nos lados e trancado com flamula de pegada."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from lupunhal import *

m = Mascote('Lunim', (1024, 1024), 3600, min_tri=300)
m.osso('corpo', None, (0, .690, 0)); m.osso('arco', 'corpo', (0, .720, -.030)); m.osso('orelha', 'corpo', (.135, .790, .030), True); m.osso('asa', 'corpo', (.300, .705, -.010), True)
# pipa facetada: frente em quilha ate o focinho, costas em piramide rasa
def cara_(t):
    a, y = abs(t.x), t.y; f = t.n[..., 2] > -.12; t.cor(AZUL, luz=t.luz * .6 + .24)
    t.cor(GRAF, f & poli(a, y, [(-.01, .735), (.10, .770), (.225, .705), (.300, .700), (.020, .440), (-.01, .440)]), luz=t.luz * .6 + .26); t.cor(CREM, f & poli(a, y, [(.150, .742), (.235, .752), (.325, .708), (.205, .690), (.165, .665), (.172, .700)]), luz=t.luz * .4 + .50)
    t.cor(CREM, f & poli(a, y, [(-.01, .600), (.030, .640), (.022, .690), (.062, .735), (.085, .800), (.150, .768), (.118, .840), (.080, .838), (.046, .800), (.020, .775), (.0, .765), (-.01, .765)]), luz=t.luz * .4 + .50); t.cor(CREM, f & poli(a, y, [(-.01, .625), (.030, .612), (.055, .600), (.150, .622), (.100, .575), (.072, .545), (.010, .440), (-.01, .440)]), luz=t.luz * .4 + .50 - .12 * (a > .035) * (y < .58))
    olho_pele(t, a, y, t.z, (.092, .672, .100), (.34, .05, .94), .040, .036, IRIS, f, bravo=.32, palpebra=.95, cilio=.8, tam=.86, pupila=.26, alta=2.2, fino=.004, dx=.0); return t.img
R = [[(0, .930, -.005)] * 5, [(0, .840, .050), (.052, .838, .046), (.110, .835, .018), (.066, .835, -.050), (0, .835, -.060)], [(0, .760, .086), (.080, .758, .080), (.225, .748, .024), (.130, .745, -.080), (0, .745, -.096)], [(0, .700, .110), (.090, .698, .098), (.325, .705, -.010), (.140, .690, -.092), (0, .690, -.112)], [(0, .645, .138), (.075, .645, .098), (.240, .640, .010), (.120, .635, -.080), (0, .635, -.098)], [(0, .590, .112), (.060, .585, .078), (.155, .570, .020), (.080, .565, -.054), (0, .565, -.066)], [(0, .440, .010)] * 5]
molde(m, 'corpo', R, cara_, 2.6)
m.tubo('corpo', [(0, .652, .124, .026, .012), (0, .632, .160, .024, .014), (0, .606, .138, .003, .003)], lambda t: t.cor(CREM, luz=t.luz * .5 + .42 - .16 * (t.y < .628)).img, 6, livre=True)
def ore(t): t.cor(GRAF, luz=t.luz * .6 + .26); t.cor(CREM, (t.u < .34) & (t.v > .05) & (t.v < .86), luz=.80 - .22 * (t.u > .2)); return t.img
m.tubo('orelha', [(.128, .775, .024, .060, .034), (.140, .825, .026, .040, .024), (.150, .895, .022, 0, 0)], ore, 6, (.3, 0, 1), True, 1.6)
# arco de bambu, no do alto, nos dos lados, membranas
A = [(.345 * np.sin(g), .700 + .285 * np.cos(g), -.020) for g in np.radians(np.linspace(-90, 90, 9))]; bambu(m, 'arco', A, .0185, 1., False)
for i in (2, 6): no(m, 'arco', A[i], .0245, bb, np.array(A[i + 1]) - np.array(A[i - 1]))
no(m, 'arco', (-.014, .985, -.020), .034, vd, (1, 0, 0), n=8); no(m, 'arco', (.018, .985, -.020), .034, vd, (1, 0, 0), n=8); no(m, 'arco', (.338, .708, -.015), .034, vd, (.15, 1, 0), True, 8)
pano2(m, 'asa', [[(.318, .708, -.016), (.330, .706, -.012), (.344, .706, -.014)], [(.268, .655, .012), (.325, .650, .030), (.372, .668, -.004)], [(.215, .580, .020), (.306, .628, .040), (.392, .632, -.008)]], .012, orla(TEAL, TEAL, .0), gomos_pano(TEAL, 1), (.2, 0, 1), True, 1.2)
# rabiola
no(m, 'corpo', (0, .425, .0), .040, vd, (0, 1, 0), n=8); u = rabo(m, [(0, .400, 0), (0, .340, -.004), (0, .275, 0), (0, .215, 0)], .036, (0, 1, 2), 'corpo'); no(m, u, (0, .205, 0), .032, bb, (0, 1, 0), n=8)
flamula(m, u, (0, .190, 0), (0, -.010, .010), .088, GRAF, CREM, (0, 0, 1), .014, CREM, -.30)
rab = lambda a, z=0: {'cauda1': (a, 0, z), 'cauda2': (a * 1.2, 0, z), 'cauda3': (a * 1.4, 0, z)}
def corta(Z):                                                              # recolhe a rabiola junto do queixo, mergulha e estala a flamula para a frente
    g = lambda x, y, z, s, k, asa=0, w=0: {'corpo': (x, y, w), 'pos': (0, 0, z), 'salto': s, **rab(k), **par('asa', 0, asa, asa), **par('orelha', -k * .25)}
    return cena((0, Z), (.18, g(10, 0, -.06, .13, -34, 14)), (.32, g(18, -14, -.16, .19, -46, 26)), (.43, g(-34, 8, .22, .20, -34, -26), 'bate'), (.52, g(-40, 10, .26, .19, -20, -22)), (.68, g(-10, 4, .16, .17, 26, 8)), (.84, g(6, 0, .05, .12, 8, 0)), (1, Z))
def nada(Z):
    def f(t): u = lambda d=0., k=1: 2 * np.pi * (k * t + d); return {'corpo': (13 + 4 * np.sin(u(0, 2)), 5 * np.sin(u()), 9 * np.sin(u())), 'salto': .11 + .022 * np.cos(u(.1, 2)), 'cauda1': (12 + 6 * np.sin(u(-.12, 2)), 0, 9 * np.sin(u(-.12))), 'cauda2': (10 + 8 * np.sin(u(-.22, 2)), 0, 12 * np.sin(u(-.22))), 'cauda3': (8 + 10 * np.sin(u(-.32, 2)), 0, 14 * np.sin(u(-.32))), **par('asa', 0, 10 * np.sin(u(-.1, 2)), 12 * np.sin(u(-.1, 2))), **par('orelha', -4 + 4 * np.sin(u(.1, 2)))}
    return f
anima_voa(m, .09, 9, ritmo=2, golpe='mergulho', queda='costas', cenas=dict(ataque=corta, andar=nada), tempos=dict(ataque=1.4, andar=1.3), mexe={'orelha': (4, 0, 0)}, deita={'corpo': (-80, 18, 0), 'cauda1': (0, 0, 10), 'cauda2': (0, 0, 14), 'cauda3': (0, 0, 14), 'asa_E': (0, 0, -6), 'asa_D': (0, 0, 6)})
if __name__ == '__main__': salva(m, __file__)
