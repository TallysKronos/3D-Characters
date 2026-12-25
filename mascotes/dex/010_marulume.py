"""010 Marulume: crianca de agua, golfinho-pipa com fita vermelha."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from voo import *

AZ, CEU, CR = rampa('0a3088', '0c4cb8', '0a66e0', '1c84f8'), rampa('1890e0', '40b8f8', '90dcfc'), rampa('d8bc94', 'f4e0b8', 'fff4dc')
OURO, VERM, TINTA = rampa('a86808', 'e0a018', 'fcc838', 'ffe480'), rampa('701418', 'a82020', 'd43428', 'ec5840'), rampa('101430')
m = Mascote('Marulume', (512, 512), 1900)
m.osso('tronco', None, (0, .55, .03)); m.osso('cabeca', 'tronco', (0, .665, .02)); m.osso('crista', 'cabeca', (0, .87, .0)); m.osso('laco', 'cabeca', (0, .77, -.095)); m.osso('asa', 'tronco', (.085, .648, .01), True)
def rosto(t):
    a, y = abs(t.x), t.y; fr = t.z > .0; t.cor(AZ, luz=t.luz * .55 + .34 - .12 * (t.u > .6)); t.cor(CEU, fr & poli(a, y, [(.034, .742), (.044, .800), (.072, .832), (.118, .822), (.135, .770), (.100, .790)]), luz=.45); t.cor(CEU, (t.z > .15) & (a > .016) & (y > .722) & (y < .748), luz=.45)
    t.cor(CR, fr & poli(a, y, [(-.01, .720), (.024, .720), (.048, .742), (.056, .792), (.090, .806), (.120, .782), (.128, .735), (.100, .640), (-.01, .640)]), luz=t.luz * .3 + .66)
    olhar(t, (.078, .768, .128), (.50, .03, .86), .032, .040, (rampa('083850'), rampa('1c8cac')), bravo=.16, cilio=.7)
    t.cor(TINTA, (t.z > .08) & (a < .058) & (abs(y - .7035 - 3.2 * np.clip(a - .012, 0, 1) ** 2) < .003), luz=0.); t.cor(TINTA, (t.z > .19) & (np.hypot(a - .009, (y - .738) * 1.3) < .0045), luz=0.); return t.img
molde(m, 'cabeca', [
    [(0, .888, .065), (.024, .888, .058), (.044, .888, .030), (.044, .888, .0), (.020, .888, -.030), (0, .888, -.035)],
    [(0, .846, .130), (.050, .846, .118), (.102, .846, .070), (.110, .846, .010), (.060, .846, -.070), (0, .846, -.085)],
    [(0, .790, .158), (.056, .790, .146), (.126, .788, .088), (.142, .786, .015), (.085, .785, -.085), (0, .785, -.105)],
    [(0, .750, .190), (.036, .748, .168), (.124, .750, .094), (.142, .750, .015), (.085, .750, -.085), (0, .750, -.105)],
    [(0, .728, .232), (.022, .726, .212), (.110, .722, .100), (.134, .720, .015), (.080, .720, -.080), (0, .720, -.100)],
    [(0, .706, .220), (.024, .704, .200), (.100, .700, .096), (.124, .700, .015), (.070, .700, -.070), (0, .700, -.090)],
    [(0, .674, .135), (.034, .674, .122), (.070, .676, .070), (.080, .676, .015), (.050, .676, -.040), (0, .676, -.060)],
    [(0, .652, .060), (.016, .652, .055), (.030, .652, .035), (.030, .652, .010), (.016, .652, -.020), (0, .652, -.025)]], rosto, 1.8)
folha(m, 'cabeca', (.125, .715, .0), (.170, .728, -.03), .06, liso(AZ, .1), meio=.5)
def crista(t): t.cor(AZ, luz=t.luz * .5 + .34); t.cor(CEU, (t.v < .75) & (t.u < .45), luz=.45); return t.img
m.tubo('crista', [(0, .855, .010, .088, .100), (-.004, .930, -.020, .080, .075), (-.030, .972, -.075, .062, .045), (-.085, .985, -.140, .040, .026), (-.150, .945, -.210, 0, 0)], crista, 6, (0, 0, 1), livre=True, tampa=False)
# tiara e laco
th = np.linspace(0, 2 * np.pi, 13); m.tubo('cabeca', [(.128 * np.sin(a), .848 + .022 * np.cos(a), .014 + .118 * np.cos(a), .012, .012) for a in th], liso(OURO, .1), 4, (0, 1, 0), tampa=False, livre=True)
def gema(t): t.cor(OURO, luz=.7); t.cor(CEU, np.minimum.reduce(t.borda) > .011, luz=.4 + .4 * (t.y > .870)); return t.img
m.placa('cabeca', [(0, .908, .128), (.034, .872, .138), (0, .832, .156), (-.034, .872, .138)], gema, None, livre=True, dens=1.7); bola(m, 'cabeca', (.122, .835, -.020), .026, liso(OURO), True, 5)
verm = facetas(VERM, .02, 13.)
pano(m, 'laco', [(0, .770, -.112), (.060, .812, -.150), (.150, .815, -.130), (.142, .715, -.120), (.060, .728, -.140)], verm, liso(VERM, -.15), (0, 0, -1)); pano(m, 'laco', [(0, .765, -.110), (.050, .715, -.130), (.122, .612, -.110), (.070, .608, -.115), (.012, .705, -.120)], verm, liso(VERM, -.15), (0, 0, -1)); bola(m, 'laco', (0, .768, -.120), .028, liso(OURO), n=6)
def corpo(t):
    a = abs(t.x); fr = t.u < .5; t.cor(AZ, luz=t.luz * .5 + .32 + .10 * (a > .06)); t.cor(CR, fr & (a < .30 * (t.y - .455)), luz=.72); d = np.hypot(a - .020, t.y - .575); t.cor(CEU, fr & (abs(d - .018 - .006 * np.arctan2(t.y - .575, a - .02)) < .005), luz=.6); t.cor(CEU, fr & (a > .055) & (t.y > .57) & (a < .070), luz=.5); return t.img
pipa(m, 'tronco', [(.672, .050, .075, -.02), (.640, .105, .100, -.030), (.560, .072, .110, -.025), (.455, 0, .06, .06)], corpo, 8, 1.4)
O, G, K, W, Q = (.055, .655, .085), (.262, .590, .010), (.385, .376, -.070), (.342, .500, -.035), (.128, .432, .080); ou = liso(OURO, .08)
vareta(m, 'asa', O, G, .012, ou, True); vareta(m, 'asa', (.095, .642, .070), Q, .012, ou, True)
def asa(t):
    t.cor(AZ, luz=.52 + .18 * (t.y > .30 + .9 * (t.x - .10))); t.cor(CEU, (t.y < .485 - .32 * (t.x - .13) + .012 * np.sin(t.x * 60)) & (t.x < .335), luz=.5); d = np.hypot(t.x - .205, t.y - .495); g = np.arctan2(t.y - .495, t.x - .205); t.cor(CR, (abs(d - .024 - .006 * g) < .0085) | ((abs(t.y - .455 + .32 * (t.x - .13)) < .010) & (t.x < .32)), luz=.75); return t.img
pano(m, 'asa', [(.095, .642, .066), G, W, K, Q], asa, liso(AZ, -.12), dens=1.5)
for p, r in ((O, .024), (G, .020), (Q, .024)): bola(m, 'asa', p, r, ou, True, 5)
bola(m, 'tronco', (0, .650, .108), .026, ou, n=6); bola(m, 'tronco', (0, .452, .055), .030, ou, n=6); folha(m, 'tronco', (.015, .645, .105), (.040, .585, .118), .045, verm, meio=.6, par=False)
u = rabiola(m, 'cauda', 'tronco', [(0, .440, .045, .030), (.020, .385, .0, .040), (.050, .320, -.075, .038), (.022, .262, -.065, .032), (-.040, .212, -.030, .020)], facetas(AZ, .04, 11.), (0, 2), 6, .7); bola(m, u, (-.043, .200, -.028), .026, ou, n=6)
def nada(t): t.cor(AZ, luz=.60); t.cor(CEU, np.minimum.reduce(t.borda) > .016, luz=.5); t.cor(CR, (abs(np.hypot(t.x + .043, t.y - .115) - .048) < .007) & (np.minimum.reduce(t.borda) > .012), luz=.75); return t.img
c = V(-.043, .200, -.028)
for s in (1, -1): b = V(-.043 + .108 * s, .058, .0); m.placa(u, [c, c + V(.070 * s, -.022, 0), c + V(.112 * s, -.075, .018), b, c + V(.045 * s, -.085, .010)], nada, liso(AZ, -.1), livre=True, dens=1.3)
anima_voa(m, .06, 18, mexe={'crista': (3, 0, 2), 'laco': (4, 0, 0)})
if __name__ == '__main__': salva(m, __file__)
