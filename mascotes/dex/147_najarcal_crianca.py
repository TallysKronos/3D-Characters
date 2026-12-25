"""147 Najarcal crianca: serpente creme de bocarra aberta, peito grafite e capuz de duas velas armadas em bambu; cauda de corda com lua."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from feras import *
from noctiluna import crescente
from cenas import *

CREM, TEAL, GRAF, BAMB, TINTA = rampa('a8866c', 'd6b494', 'f8dfc2', 'fff2de'), rampa('083a44', '0c5460', '14808a', '38aab0'), rampa('29262e', '403c44', '5c5860', '7e7a82'), rampa('9c6228', 'cc8c44', 'f2bc74', 'fedca0'), rampa('100c14'); IRIS = (rampa('0a4660'), rampa('20a4d0')); cr, te, bb = liso(CREM, .10), liso(TEAL, .10), liso(BAMB, .10)
m = Mascote('Najarcal crianca', (1024, 1024), 6000)
for o, pai, q, d in (('tronco', None, (0, .10, .0), 0), ('pescoco1', 'tronco', (0, .230, .175), 0), ('pescoco2', 'pescoco1', (0, .480, .115), 0), ('cabeca', 'pescoco2', (0, .770, .000), 0), ('queixo', 'cabeca', (0, .745, .040), 0), ('asa', 'pescoco2', (.080, .540, .045), 1)): m.osso(o, pai, q, bool(d))
rolo = []
for g in range(84, -331, -23): k = (84 - g) / 414; w = np.clip((k - .50) / .42, 0, 1); w = w * w * (3 - 2 * w); s = np.radians(g); rolo.append(((.302 - .165 * w) * np.sin(s), np.interp(k, [0, .12, .5, 1], [.150, .092, .096, .150]), -.005 + (.262 - .125 * w) * np.cos(s), np.interp(k, [0, .12, .35, 1], [.034, .060, .078, .088])))
def esc(t): t.cor(CREM, luz=t.luz * .55 + .40); return t.img
cobra(m, [('tronco', 0, len(rolo) - 1)], rolo, [(-q[0], .10, -q[2]) for q in rolo], esc, 12, 1.1)
p = Pele(m, 2400, .0100, .025); H = (0, 1, 0)
p.gomo('pescoco', [(.040, .150, .105, .092, .090), (.010, .210, .175, .092, .088), (0, .310, .195, .090, .084), (0, .410, .155, .088, .078), (0, .510, .100, .086, .072), (0, .610, .050, .080, .068), (0, .710, .008, .074, .064), (0, .795, -.012, .068, .054)], [('tronco', 0), ('pescoco1', 1), ('pescoco2', 4), ('cabeca', 6)], .02, par=False)
p.gomo('cabeca', [(0, .815, -.040, .070, .046), (0, .838, .030, .092, .046), (0, .838, .110, .084, .040), (0, .820, .180, .060, .029), (0, .804, .225, .038, .021), (0, .800, .242, .026, .015)], 'cabeca', .025, frente=H, quad=2.5); p.gomo('cenho', [(.022, .852, .185, .011), (.056, .868, .140, .015), (.082, .868, .070, .012)], 'cabeca', .010); p.gomo('orbita', [(.046, .838, .184, .012), (.074, .846, .132, .012)], 'cabeca', .008, cava=True)
p.gomo('queixo', [(0, .742, .040, .062, .036), (0, .705, .085, .054, .024), (0, .672, .125, .040, .017), (0, .658, .148, .026, .012)], 'queixo', .02, frente=H)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; lz = t.luz; t.cor(CREM, luz=lz * .64 + .28); c = t.eh('cabeca', 'cenho', 'orbita'); q = t.eh('queixo'); n = t.eh('pescoco')
    t.cor(GRAF, n & (t.n[..., 2] > .0) & (a < np.interp(y, [.30, .40, .52, .66, .80], [0, .016, .046, .064, .070])), luz=lz * .7 + .10); t.cor(CREM, n & (t.n[..., 2] < .1) & (abs(((y * 13 + a * 4) % 1) - .5) < .05) & (y > .35), luz=lz * .4 + .12)
    t.cor(GRAF, q & (t.n[..., 1] > -.05), luz=lz * .4 + .22); t.cor(GRAF, q & (t.n[..., 1] > .2) & (a < .026) & (z > .07), luz=.62); t.cor(GRAF, c & (t.n[..., 1] < -.45) & (a < .070) & (z < .212), luz=.12)
    t.cor(TINTA, c & poli(a, y, [(.026, .832), (.050, .852), (.090, .866), (.092, .842), (.056, .826)]) & (z > .08), luz=.2); olho_pele(t, a, y, z, (.0590, .843, .163), (.62, .12, .78), .0260, .0190, IRIS, c, bravo=.40, palpebra=.62, cilio=.5, tam=.78, pupila=.24, alta=1.8, fino=.003)
    t.cor(TINTA, c & (((a - .014) / .005) ** 2 + ((y - .812) / .005) ** 2 < 1) & (z > .22), luz=.1); return t.img
p.faz(couro, [((0, .81, .13), .14, 2.8)])
for a, b, w in (((.030, .796, .222), (.032, .722, .226), .0110), ((.054, .800, .165), (.056, .758, .172), .0080)): m.tubo('cabeca', [(*a, w, w), (*(V(*a) * .5 + V(*b) * .5 + V(0, 0, .006)), w * .85, w * .85), (*b, 0, 0)], cr, 6, par=True, tampa=False)
m.tubo('queixo', [(.026, .668, .140, .008, .008), (.027, .704, .148, 0, 0)], cr, 5, par=True, tampa=False)
def placa_(o, a, b, w, olha=(.8, .4, .2)): a, b = V(*a), V(*b); lamina(m, o, [(*a, w * .8), (*(a * .5 + b * .5 + V(.014 * (b[0] > 0), .008, 0)), w), (*b, .0015)], .016, liso(CREM, .06), olha, w * .35, b[0] > 0)
for o, a, b, w in (('cabeca', (.068, .850, .020), (.150, .826, -.110), .036), ('cabeca', (.034, .876, .010), (.066, .884, -.140), .034), ('cabeca', (.062, .812, -.010), (.132, .764, -.090), .036), ('cabeca', (.0, .880, .0), (.0, .872, -.155), .034), ('pescoco2', (.066, .770, .020), (.112, .690, -.040), .040), ('pescoco2', (.070, .690, .040), (.106, .600, .0), .040), ('pescoco2', (.074, .600, .080), (.098, .480, .070), .040)): placa_(o, a, b, w)
for y0, z0, w in ((.760, -.070, .070), (.660, -.025, .066), (.560, .020, .060)): lamina(m, 'pescoco2', [(0, y0 + .03, z0 + .004, w), (0, y0 - .02, z0 - .004, w * .9), (0, y0 - .12, z0 + .032, .002)], .014, cr, (0, .2, -1), .012, False)
# capuz: pano creme de barra petroleo entre a cana e a ponta de fora
C = [V(.088, .520, .062), V(.130, .660, -.004), V(.158, .752, -.048), V(.198, .868, -.102), V(.176, .992, -.132)]; O = [V(.150, .590, .0), V(.225, .690, -.085), V(.340, .738, -.190), V(.486, .702, -.285), V(.345, .905, -.225)]
G = [C, [(a * .6 + b * .4) + V(0, .004, -.022 * f) for a, b, f in zip(C, O, (.2, .7, 1, 1, .5))], [(a * .28 + b * .72) + V(0, .006, -.016 * f) for a, b, f in zip(C, O, (.2, .7, 1, 1, .5))], O]
def vela(lado):
    def f(t): t.cor(CREM, luz=t.luz * .4 + (.46 if lado else .30) - .14 * (abs(((t.c * 4) % 1) - .5) < .22)); t.cor(TEAL, (t.r > .10) & (t.beira < .021), luz=t.luz * .5 + .30); return t.img
    return f
pano2(m, 'asa', G, .012, vela(1), vela(0), (.3, -.2, 1), True, 1.2); cana(m, 'asa', C, .0175, bb, 1.45, True); bola(m, 'asa', C[-1], .0200, bb, True, 7)
# corda e lua
T = [V(*q) for q in ((.300, .165, .025), (.336, .250, .010), (.306, .350, .010), (.272, .430, .010), (.318, .496, .010), (.381, .500, .010))]; m.osso('cauda1', 'tronco', T[0]); m.osso('cauda2', 'cauda1', T[3]); tranca(m, 'cauda1', T[:4], .021, te, .042); tranca(m, 'cauda2', T[3:], .020, te, .042); no(m, 'cauda1', T[0], .038, te, T[1] - T[0], n=8); no(m, 'cauda2', T[5], .034, te, (1, 0, 0), n=8); crescente(m, 'cauda2', (.402, .408, .010), .084, .042, cr, (0, 1, 0), (1, 0, 0), 205, False, 9, .40)
P = lambda a, b, c, q=0, z=0, y=0, **k: {'pescoco1': a, 'pescoco2': b, 'cabeca': c, 'queixo': (q, 0, 0), **par('asa', 0, y, z), **k}; rab = lambda a, z=0: {'cauda1': (a, 0, z), 'cauda2': (a * 1.2, 0, z)}
def susto(Z):                                                              # fecha as velas e encolhe, abre tudo de uma vez e crava a mordida
    fecha_ = P((-20, 0, 0), (-16, 0, 0), (34, 0, 0), -34, -34, 26, pos=(0, 0, -.04), **rab(10)); fundo = P((-28, 0, 0), (-22, 0, 0), (44, 0, 0), -40, -20, 30, pos=(0, 0, -.07), **rab(18))
    abre = P((-6, 0, 0), (0, 0, 0), (-8, 0, 0), 20, 24, -14, pos=(0, 0, .02), **rab(-8)); bote = P((40, 0, 0), (32, 0, 0), (-58, 0, 0), 26, 18, -10, pos=(0, 0, .16), **rab(-26)); morde = P((46, 0, 0), (32, 0, 0), (-46, 0, 0), -34, 4, 10, pos=(0, 0, .18), **rab(-14))
    return cena((0, Z), (.16, fecha_), (.27, fundo), (.36, abre, 'bate'), (.42, abre), (.50, bote, 'cai'), (.56, morde, 'bate'), (.66, {**morde, 'cabeca': (-40, 8, 6)}), (.84, P((-6, 0, 4), (-8, 0, 0), (12, 0, 0), 4, 6, 0, **rab(8))), (1, Z))
def cede(Z):
    leva = P((-24, 8, 8), (-18, 6, 6), (-10, -10, 8), 14, 26, -16, pos=(0, 0, -.05), **rab(-14)); tonta = P((8, 0, -14), (10, 0, -10), (20, 0, -8), -10, -18, 10, **rab(8, 8)); outra = P((14, 0, 10), (16, 0, 8), (22, 0, 8), 0, -22, 14, **rab(4, -8)); fim = P((84, 10, 8), (34, 8, 4), (-62, 8, 12), -30, 6, -14, **rab(26, 20))
    return cena((0, Z), (.09, leva, 'bate'), (.25, tonta), (.40, outra), (.58, fim, 'cai'), (.65, {**fim, 'pescoco1': (72, 10, 8), 'cabeca': (-56, 8, 12)}, 'bate'), (.74, fim, 'cai'), (1, fim))
def desliza(Z):
    def f(t): u = lambda d=0., k=1: 2 * np.pi * (k * t + d); return P((9 + 4 * np.cos(u(0, 2)), 0, 12 * np.sin(u())), (-3 + 3 * np.cos(u(-.1, 2)), 0, -16 * np.sin(u(-.10))), (-6 + 4 * np.cos(u(-.2, 2)), 7 * np.sin(u(-.18)), 7 * np.sin(u(-.24))), -6 + 5 * np.cos(u(0, 2)), 5 * np.cos(u(-.15, 2)), 4 * np.sin(u(-.2, 2)), tronco=(0, 11 * np.sin(u(.22)), 0), pos=(.035 * np.sin(u()), 0, .02 * np.cos(u(0, 2))), **rab(6 * np.cos(u(-.1, 2)), 14 * np.sin(u(-.15))))
    return f
anima_rasteja(m, mexe={'cauda1': (3, 0, 5), 'cauda2': (4, 0, 7), 'asa': (0, 3, 4), 'queixo': (4, 0, 0)}, cenas=dict(ataque=susto, andar=desliza, queda=cede), tempos=dict(ataque=1.5, andar=1.1))
if __name__ == '__main__': salva(m, __file__)
