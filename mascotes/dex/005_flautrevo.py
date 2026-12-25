"""005 Flautrevo: crianca de sombra, morcego flautista de orelhas tortas."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from voo import *

UVA, ROSA, CR = rampa('4c0c34', '6e1448', '8e2058', 'ac3470'), rampa('b8589a', 'dc80b8', 'f0a8d0'), rampa('d09a78', 'f0c8a4', 'fce4c4')
OURO, PETR, TINTA, NO = rampa('96600a', 'd09414', 'f0bc2c', 'fcdc64'), rampa('06303c', '0a4a56', '10646c', '1e8084'), rampa('240c1a'), rampa('c8a070', 'f0d8a8', 'fff0cc')
m = Mascote('Flautrevo', (512, 512), 1900)
m.osso('tronco', None, (0, .50, .02)); m.osso('cabeca', 'tronco', (0, .61, .02)); m.osso('orelha', 'cabeca', (.065, .75, .03), True); m.osso('asa', 'tronco', (.115, .555, 0), True); m.osso('ponta', 'asa', (.205, .515, -.045), True)
def rosto(t):
    a, y = abs(t.x), t.y; fr = t.z > .045; t.cor(UVA, luz=t.luz * .6 + .26); t.cor(ROSA, fr & poli(a, y, [(-.01, .708), (.046, .776), (.110, .770), (.110, .640), (.040, .59), (-.01, .59)]), luz=.45)
    t.cor(CR, fr & poli(a, y, [(-.01, .694), (.026, .728), (.052, .752), (.076, .738), (.088, .700), (.082, .660), (.040, .610), (-.01, .600)]), luz=t.luz * .3 + .64)
    olhar(t, (.046, .702, .140), (.36, 0, .93), .025, .033, (rampa('7a3a0c'), rampa('f0ac20')), bravo=.40, cilio=.6, branco=False, pupila=.40)
    t.cor(UVA, fr & poli(a, y, [(-.01, .650), (.002, .650), (.010, .662), (-.01, .662)]), luz=.3); t.cor(TINTA, fr & (a < .012) & (abs(y - .643 - .55 * a) < .0025), luz=0.); return t.img
molde(m, 'cabeca', [[(0, .810, .030)] * 6,
    [(0, .768, .112), (.036, .768, .102), (.070, .766, .060), (.072, .765, .02), (.045, .765, -.030), (0, .765, -.040)],
    [(0, .714, .148), (.045, .714, .138), (.092, .716, .084), (.100, .716, .03), (.060, .715, -.045), (0, .715, -.055)],
    [(0, .668, .176), (.026, .668, .158), (.088, .676, .084), (.097, .676, .03), (.060, .675, -.045), (0, .675, -.055)],
    [(0, .642, .160), (.024, .642, .146), (.060, .646, .084), (.070, .646, .03), (.045, .645, -.030), (0, .645, -.040)],
    [(0, .604, .112), (.012, .604, .106), (.028, .608, .070), (.034, .610, .03), (.020, .610, .0), (0, .610, -.010)]], rosto, 1.9)
for s, F in ((-1, [(-.050, .775), (-.095, .680), (-.165, .745), (-.196, .835), (-.186, .905), (-.140, 1.0), (-.040, .905), (-.012, .800)]), (1, [(.050, .775), (.012, .800), (.110, .876), (.190, .872), (.236, .828), (.212, .772), (.176, .800), (.180, .735), (.095, .680)])):
    o = 'orelha_E' if s > 0 else 'orelha_D'; z = lambda x, y: .055 - .10 * (y - .70) - .10 * max(0, abs(x) - .10); q = [(x, y, z(x, y)) for x, y in F]; c = (.105 * s, .775)
    def dentro(t, s=s): t.cor(UVA, luz=.55); a = abs(t.x); t.cor(CR if s > 0 else ROSA, (np.minimum.reduce(t.borda) > .022) & (t.y < .92), luz=.7); t.cor(CR, (np.minimum.reduce(t.borda) > .030) & (t.y < .80), luz=.75); return t.img
    m.placa(o, q, dentro, liso(UVA, -.22), (0, 0, 1), dens=1.2, livre=True)
    m.cone(o, (.075 * s, .705, .015), (.120 * s, .840, .010), .034, liso(UVA, -.05), 5, achata=.6, livre=True)
def corpo(t):
    a = abs(t.x); fr = t.u < .5; t.cor(UVA, luz=t.luz * .5 + .30 + .12 * (a > .05)); t.cor(CR, fr & (a < .42 * (t.y - .425)) & (a < .048), luz=.72); t.cor(ROSA, fr & (a < .30 * (t.y - .52)), luz=.75); return t.img
pipa(m, 'tronco', [(.615, .060, .085, -.02), (.575, .118, .120, -.045), (.500, .078, .130, -.040), (.410, 0, .09, .09)], corpo, 8, 1.3)
for i in range(9): a = 2 * np.pi * i / 9 + .35; bola(m, 'tronco', (.088 * np.sin(a), .618 + .010 * np.cos(a) - .012 * (np.cos(a) > .8), .042 + .088 * np.cos(a)), .022, liso(NO, .1) if i % 2 else liso(OURO), n=5)
def guizo(t): t.cor(OURO, luz=t.luz * .7 + .25); t.cor(TINTA, (t.u < .30) & (abs(t.v - .62) < .05), luz=0.); return t.img
bola(m, 'tronco', (0, .580, .150), .034, guizo, n=7)
# flautas e membranas
A, B, C, D = (.108, .568, .012), (.205, .515, -.045), (.365, .388, -.115), (.432, .190, -.160); fl = lambda t: (t.cor(OURO), t.cor(TINTA, (t.u < .4) & ((t.v * 5) % 1 < .32) & (abs(t.u - .2) < .2), luz=0.), t.img)[-1]
vareta(m, 'asa', A, B, .018, fl, True, 6); vareta(m, 'ponta', B, C, .018, fl, True, 6); bola(m, 'asa', B, .026, liso(NO), True, 5); bola(m, 'ponta', C, .026, liso(NO), True, 5)
gomo = lambda c: (lambda t: t.cor(CR if c else UVA, luz=.72 if c else .60 + .15 * (t.v > .5)).img); atras = liso(UVA, -.25)
E1, E2, E3, E4 = (.042, .392, .045), (.110, .372, .005), (.180, .262, -.030), (.292, .288, -.095)
pano(m, 'asa', [B, A, E1, E2], gomo(0), atras); pano(m, 'asa', [B, E2, (.150, .318, -.018)], gomo(1), atras); pano(m, 'asa', [B, (.150, .318, -.018), E3], gomo(0), atras)
pano(m, 'ponta', [B, E3, (.235, .285, -.065)], gomo(1), atras); pano(m, 'ponta', [B, (.235, .285, -.065), E4, C], gomo(0), atras)
def fim(t): gomo(1)(t); t.cor(UVA, t.y < .335 - .4 * (t.x - .30), luz=.6); remendo(t, t.x - .362, t.y - .290, .017, .4); return t.img
pano(m, 'ponta', [C, E4, (.375, .245, -.135), D], fim, atras, dens=1.3); m.cone('ponta', (.418, .235, -.150), (.438, .178, -.164), .017, liso(OURO), par=True); bola(m, 'tronco', (0, .412, .095), .026, liso(NO), n=5); m.cone('tronco', (.030, .405, .08), (.052, .385, .075), .018, liso(OURO), par=True)
seda = facetas(PETR, 0, 11.)
u = rabiola(m, 'cauda', 'tronco', [(0, .400, .070, .030), (.022, .330, .040, .052), (-.030, .260, -.010, .058), (-.120, .205, -.050, .056), (-.140, .145, -.050, .046), (-.095, .100, -.025, .026), (-.060, .062, .010, .036), (-.005, .055, .050, .024)], seda, (0, 3, 5), 6, .5)
bola(m, 'cauda2', (-.098, .102, -.026), .028, liso(NO), n=5); bola(m, u, (.026, .055, .075), .050, guizo, n=7)
anima_voa(m, .09, 20, mexe={'orelha': (3, 0, 3)})
if __name__ == '__main__': salva(m, __file__)
