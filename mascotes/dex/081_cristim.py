"""081 Cristim: galo redondo e bravo, de crista em leque, corpo de pipa amarrada e estilingue na asa."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *

from cenas import *
LAR, VERM, ROXO, CREM = rampa('983c0c', 'c85814', 'ee7022', 'fc944c'), rampa('780c10', 'a81820', 'dc2828', 'f45850'), rampa('38101e', '4c1c2c', '64283c', '804054'), rampa('b88a5c', 'e0b888', 'fde4bc', 'fff4e0')
OURO, TEAL, TINTA = rampa('9c6010', 'd08c1c', 'f0b230', 'fcd878'), rampa('14544c', '1c7468', '28988a', '58bcac'), rampa('1a080c'); vm, rx, cr, ou = liso(VERM, .10), liso(ROXO, .12), liso(CREM, .08), liso(OURO, .10)
m = Mascote('Cristim', (512, 512), 4200)
bipede(m, (0, .28, 0), (0, .42, 0), (0, .50, 0), (.280, .555, .030), (.325, .490, .120), (.275, .440, .255), (.150, .185, .02), (.152, .130, .02), (.154, .062, .02))
m.osso('crista', 'cabeca', (0, .790, .02)); m.osso('rabo', 'quadril', (0, .430, -.275)); m.osso('fita', 'quadril', (.012, .400, -.300), True); m.osso('funda', 'mao_E', (.185, .425, .365))
OV = [(.815, 0), (.800, .080), (.755, .165), (.690, .225), (.610, .268), (.520, .312), (.420, .342), (.320, .345), (.230, .300), (.165, .220), (.125, .110), (.115, 0)]; raio = lambda y: np.interp(y, [a for a, _ in OV][::-1], [b for _, b in OV][::-1])
ovo = lambda ys, k=1.: [(0, y, 0, raio(y) * k, raio(y) * .88 * k) for y in ys]
def sup(g, y, e=0.): r = raio(y); return ((r + e) * np.sin(np.radians(g)), y, (r * .88 + e) * np.cos(np.radians(g)))
def cara(t): t.cor(LAR, luz=t.luz * .5 + .32); olhar(t, (.092, .690, .185), (.40, .20, .90), .052, .046, (rampa('5c2408'), rampa('9c4c14')), bravo=.42, cilio=.35, palpebra=.52, tam=.66, pupila=.40, dx=-.24, fino=.005); return t.img
def corpo(t): a = abs(t.x); t.cor(ROXO, luz=t.luz * .55 + .26); c = (t.z > 0) & (a < np.interp(t.y, [.17, .20, .40, .52, .60, .63], [.17, .20, .275, .225, .115, .08])); t.cor(CREM, c, luz=t.luz * .4 + .46); t.cor(CREM, c & (t.y < .215), luz=.42); return t.img
m.tubo('cabeca', ovo([.815, .800, .755, .690, .612]) + [(0, .570, 0, .235, .205)], cara, 16, dens=1.9); m.tubo('tronco', ovo([.625, .520, .420, .320, .270], 1.006), corpo, 16, dens=1.1); m.tubo('quadril', ovo([.330, .230, .165, .125, .115], 1.0), corpo, 14)
friso(m, 'tronco', [V(*sup(np.interp(k, [0, 1], [38, -38]), .565 - .36 * k, .003)) for k in np.linspace(0, 1, 6)], .0035, liso(CREM, -.30), False, 3)
# bico, barbela, crista de tres laminas
m.tubo('cabeca', [(0, .665, .200, .042, .040), (0, .668, .250, .024, .024), (0, .650, .290, 0, 0)], ou, 4, (0, 1, 0), giro=np.pi / 4 * 0, tampa=False); m.tubo('cabeca', [(0, .640, .205, .030, .018), (0, .634, .245, .012, .010), (0, .638, .262, 0, 0)], liso(OURO, -.2), 5, (0, 1, 0), tampa=False)
m.tubo('cabeca', [(.012, .632, .222, .008, .008), (.020, .604, .242, .019, .016), (.021, .584, .246, .016, .013), (.021, .572, .245, 0, 0)], vm, 6, par=True, tampa=False)
def cri(L, o=(1, 0, 0)): chapa(m, 'crista', L, .042, lambda t: (t.cor(VERM, luz=.66 - .14 * (t.c > .5) * (t.r < .55)), t.cor(VERM, t.beira < .005, luz=.05), t.img)[-1], o, False)
cri([[(0, .775, .070), (.006, .800, .030), (0, .795, -.015)], [(-.005, .905, .135), (.010, .925, .035), (-.005, .895, -.060)], [(-.012, .960, .150), (.004, 1.0, .030), (-.012, .955, -.110)]]); cri([[(-.010, .790, .000), (-.006, .790, -.035), (-.010, .770, -.065)], [(-.075, .900, -.050), (-.065, .860, -.105), (-.075, .810, -.140)], [(-.130, .950, -.100), (-.115, .895, -.180), (-.130, .825, -.205)]]); cri([[(.010, .770, -.060), (.012, .750, -.080), (.010, .730, -.105)], [(.070, .830, -.120), (.078, .780, -.155), (.070, .720, -.165)], [(.120, .865, -.170), (.130, .790, -.215), (.120, .700, -.215)]])
# amarracao dourada
nos = dict(a=(74, .598), b=(140, .600), c=(118, .350), d=(48, .185)); L_ = lambda g0, y0, g1, y1, n=4: [sup(g0 + (g1 - g0) * k, y0 + (y1 - y0) * k, .008) for k in np.linspace(0, 1, n)]
friso(m, 'tronco', [sup(g, .612, .010) for g in (0, 26, 50, 74, 107, 140, 180)], .0085, ou, True, 4); friso(m, 'tronco', L_(*nos['a'], *nos['c'], 5), .0085, ou, True, 4); friso(m, 'tronco', L_(*nos['b'], *nos['c']), .0085, ou, True, 4); friso(m, 'quadril', L_(*nos['c'], *nos['d'], 5), .0085, ou, True, 4); friso(m, 'quadril', L_(*nos['d'], 0, .172, 3), .0085, ou, True, 4); friso(m, 'quadril', L_(*nos['c'], 180, .430, 4), .0085, ou, True, 4)
for k, (g, y) in nos.items(): no_flor(m, 'tronco' if k in 'ab' else 'quadril', sup(g, y, .010), .014, .0125, ou, (np.sin(np.radians(g)), 0, np.cos(np.radians(g))), True, 4)
no_flor(m, 'quadril', (0, .430, -.300), .022, .018, vm, (0, 0, -1), k=5)
# asas creme de penas em gomos
def pena_(o, a, b, r): a, b = V(*a), V(*b); m.tubo(o, [(*a, .022, r * .8), (*(a + (b - a) * .45), .032, r), (*(a + (b - a) * .85), .026, r * .78), (*b, 0, 0)], lambda t: (t.cor(CREM, luz=t.luz * .45 + .42), t.cor(CREM, t.u > .60, luz=.30), t.img)[-1], 8, (0, 1, 0), True, 1.1, tampa=False)
m.tubo('braco', [(.245, .570, .010, .030, .036), (.292, .545, .035, .040, .056), (.325, .490, .110, .038, .070), (.315, .460, .160, .026, .055)], cr, 8, (0, 1, 0), True)
pena_('antebraco', (.312, .530, .080), (.180, .515, .335), .050); pena_('antebraco', (.320, .470, .085), (.165, .435, .360), .052); pena_('mao', (.325, .410, .110), (.205, .355, .335), .046); pena_('mao', (.300, .440, .220), (.150, .475, .372), .040)
# estilingue na asa esquerda
B = V(.185, .425, .365); f1, f2 = (B + V(s * .058, .105, .02) for s in (1, -1)); vareta(m, 'funda', B - V(0, .075, 0), B + V(0, .030, .004), .0125, ou, n=5)
for f in (f1, f2): vareta(m, 'funda', B + V(0, .020, .004), f, .0120, ou, n=5); m.tubo('funda', [(*(f - V(0, .016, .003)), .0165, .0165), (*(f + V(0, .010, .002)), .0165, .0165)], vm, 5, livre=True); vareta(m, 'funda', f, B + V(0, .100, -.012), .0045, vm, n=3)
losango(m, 'funda', B + V(0, .102, -.012), .024, .024, CREM); no_flor(m, 'funda', B + V(0, .020, .012), .012, .010, vm, k=4)
# penas da cauda e etiquetas
def plu(pts, w, x): lamina(m, 'rabo', [(x * k, y, z, w * q) for (z, y), k, q in zip(pts, (.2, .6, 1, 1.1), (.35, .95, 1, .1))], .014, lambda t: (t.cor(TEAL, luz=t.luz * .4 + .36), t.cor(OURO, abs(t.c - .5) < .05, luz=.55), t.img)[-1], (0, .6, -1), .010, False)
plu(((-.285, .440), (-.350, .600), (-.450, .665), (-.560, .600)), .052, -.02); plu(((-.285, .440), (-.360, .560), (-.480, .590), (-.590, .500)), .048, .09); plu(((-.285, .430), (-.370, .500), (-.480, .490), (-.560, .390)), .046, -.11)
vareta(m, 'fita', (.012, .415, -.300), (.045, .265, -.365), .0055, vm, True, 3); chapa(m, 'fita', [[(.030, .270, -.352), (.048, .272, -.366), (.066, .270, -.380)], [(.030, .215, -.362), (.050, .215, -.378), (.070, .215, -.392)], [(.032, .160, -.370), (.052, .185, -.386), (.072, .160, -.400)]], .008, lambda t: (t.cor(CREM, luz=.75), t.cor(VERM, (t.r > .55) & (t.y < .205 + .5 * abs(t.c - .5) * .1), luz=.6), t.img)[-1], (.6, 0, -1))
# pernas e garras
m.tubo('coxa', [(.150, .215, .02, .052, .054), (.152, .125, .02, .034, .036)], ou, 7, par=True); m.tubo('canela', [(.152, .150, .02, .030, .032), (.154, .045, .02, .028, .032)], lambda t: (t.cor(OURO, luz=t.luz * .4 + .30 + .2 * (((t.v * 4) % 1) > .3)), t.img)[-1], 7, par=True, tampa=False); bola(m, 'pe', (.154, .042, .015), .036, ou, True, 6)
dedos(m, 'pe', [((.156, .036, .020), (.156, .008, .140)), ((.168, .034, .015), (.222, .008, .105)), ((.142, .034, .015), (.090, .008, .105)), ((.154, .034, .005), (.154, .008, -.065))], .021, ou, .68)
ASA = ((.045, -.065, .090), (-.050, -.050, .135)); mostra = lambda f: mira(m, {}, 'E', (.95, -.05, .30), (.90, .30, .35), 'funda', (0, 1, 0), (.10, 1, .05))
cr_ = lambda a: {'crista': (a, 0, 0), 'rabo': (-a * .8, 0, 0)}
def estilingue(Z, pn):                                                     # sem prancha: puxa o elastico, segura a mira, solta e leva o tranco
    Z = {**Z, **mostra(0)}; E, D = (.30, -.02, .95), (.05, .10, 1); a = lambda corpo, cE, fE, cD, fD: mira(m, mira(m, corpo, 'E', cE, fE), 'D', cD, fD)
    pega = a({**pes((.04, 0, .10, 0), (.04, 0, -.10, 0)), 'baixa': .25, 'quadril': (3, 10, 0), **cr_(-6)}, E, D, (.35, -.10, .92), (-.70, .10, .70))
    puxa = a({**pes((.06, 0, .30, 0), (.06, 0, -.30, 0)), 'baixa': .45, 'leva': -.03, 'quadril': (-6, -26, 0), **cr_(-14)}, (.55, .05, .83), (.30, .10, .95), (.95, .10, -.20), (-.10, .10, .99))
    solta_ = a({**pes((.06, 0, .30, 0), (.06, 0, -.34, 14)), 'baixa': .20, 'leva': .05, 'quadril': (9, 6, 0), **cr_(22)}, E, (.0, .05, 1), (.95, .20, -.30), (.85, .40, -.35))
    tranco = {**solta_, 'baixa': .30, 'leva': -.02, 'quadril': (-9, 2, 0), **cr_(-16)}
    return cena((0, Z), (.17, pega), (.36, puxa), (.48, {**puxa, 'baixa': .50, 'quadril': (-8, -29, 0)}), (.53, solta_, 'bate'), (.62, tranco), (.76, {**tranco, 'quadril': (0, 0, 0), 'baixa': .15, **cr_(6)}), (1, Z))
def marchinha(Z, pn):                                                      # sem prancha: peito estufado, cabeca de galo que avanca a cada passo
    Z = {**Z, **mostra(0)}
    def f(t):
        s = np.sin(2 * np.pi * t); return {**Z, **pn.rola(pes(passada(t, 1.35, .75, .58, 18), passada(t + .5, 1.35, .75, .58, 18))), 'baixa': .12 + .10 * np.cos(4 * np.pi * t), 'pos': (.012 * s, 0, 0), 'quadril': (-3 + 4 * np.cos(4 * np.pi * (t - .1)), -8 * np.cos(2 * np.pi * t), 6 * s), **cr_(8 * np.cos(4 * np.pi * (t - .2))), **par('fita', 8 * np.cos(4 * np.pi * (t - .25)))}
    return f
anima_bipede(m, ASA, 'chute', 'costas', passo=20, cenas=dict(ataque=estilingue, andar=marchinha), tempos=dict(ataque=1.6, andar=.8), troca=dict(espera=mostra), extra=dict(queda=lambda f: {'rabo': (75 * min(1, f / .3), 0, 0)}))
if __name__ == '__main__': salva(m, __file__)
