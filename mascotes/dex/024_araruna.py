"""024 Araruna: crianca de vento, arara-pipa de asas de vareta."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from voo import *

AZ, RUB, OC, CR = rampa('081c44', '0c3070', '104090', '1c58b4'), rampa('7c1010', 'b81c14', 'e42818', 'f8503c'), rampa('b8600c', 'e48c10', 'fca81c', 'fcc850'), rampa('cc9c68', 'f0cc9c', 'fdeed0', 'fff8e8')
OURO, TINTA, CINZA = rampa('9c5408', 'd88c10', 'f8b428', 'fcdc74'), rampa('141018'), rampa('1c1c28', '3c3c4c', '606074')
BICO = rampa('b07c34', 'd8a850', 'f0cc80', 'fce8b4')
m = Mascote('Araruna', (512, 512), 2300)
m.osso('tronco', None, (0, .62, .04)); m.osso('cabeca', 'tronco', (0, .745, .05)); m.osso('crista', 'cabeca', (0, .87, .03)); m.osso('asa', 'tronco', (.085, .755, -.05), True); m.osso('perna', 'tronco', (.036, .52, .05), True)
def rosto(t):
    a = abs(t.x); t.cor(AZ, luz=t.luz * .5 + .36); t.cor(CR, (t.y < .800 + .35 * (t.z - .08)) & (t.z > .0), luz=t.luz * .3 + .62); t.cor(RUB, (t.u > .55) | (t.y > .915), luz=t.luz * .6 + .2); t.cor(RUB, (abs(t.y - .770 - .6 * (t.z - .05)) < .014) & (t.z < .115) & (t.z > .0), luz=.6)
    t.cor(CR, (a < .020) & (t.z > .08) & (t.y > .86), luz=.85); olhar(t, (.076, .836, .095), (.72, .05, .69), .031, .033, (rampa('3c1408'), rampa('a0481c')), bravo=.42, cilio=.3, tam=.60, palpebra=.50); x, y, f = t.plano((.076, .838, .095), (.80, .05, .60)); t.cor(TINTA, f & (abs(y - .040 - .55 * x) < .009) & (abs(x) < .045), luz=0.); return t.img
m.tubo('cabeca', [(0, .945, .040, .030, .040), (0, .910, .050, .072, .078), (0, .840, .060, .094, .096), (0, .780, .058, .088, .088), (0, .725, .050, .070, .072)], rosto, 8, dens=1.7)
bic = lambda t: (t.cor(BICO, luz=t.luz * .8 + .10), t.cor(TINTA, (np.hypot(t.z - .150, t.y - .862) < .007), luz=0.), t.img)[-1]; m.tubo('cabeca', [(0, .856, .110, .054, .046), (0, .850, .168, .046, .046), (0, .815, .215, .032, .034), (0, .750, .214, 0, 0)], bic, 6, (0, 1, 0), dens=1.2); m.tubo('cabeca', [(0, .800, .120, .034, .022), (0, .785, .160, .020, .014), (0, .790, .178, 0, 0)], liso(CINZA), 6, (0, 1, 0))
for a, b, r, p in (((0, .905, .09), (0, 1.0, .000), .040, 0), ((.035, .905, .07), (.050, .985, -.050), .040, 1), ((.055, .885, .04), (.098, .940, -.075), .040, 1), ((.0, .910, .02), (0, .945, -.120), .045, 0), ((.060, .855, .0), (.110, .870, -.090), .040, 1), ((.030, .860, -.02), (.050, .860, -.140), .044, 1), ((.055, .810, -.01), (.085, .775, -.095), .040, 1), ((0, .810, -.03), (0, .750, -.110), .046, 0)): m.cone('crista', a, b, r, lambda t: t.cor(RUB, luz=t.luz * .55 + .32 + .10 * (t.v > .6)).img, 4, bool(p), frente=(0, 1, 0), achata=.55, tampa=False)
def peito(t):
    t.cor(CR, luz=t.luz * .3 + .62 - .26 * (((t.y * 13 + abs(((t.x * 17) % 1) - .5) * 1.1) % 1) < .16)); d = (t.y * 9 + abs(t.x) * 5 + np.where((t.x * 26) % 1 < .5, .25, 0)) % 1; l = (t.u > .27) | ((t.y < .625) & (t.u > .10 + .9 * (t.y - .50)) & (t.y > .53)); t.cor(AZ, l & (d < .40), luz=t.luz * .5 + .3); t.cor(RUB, l & (d > .40) & (d < .68), luz=t.luz * .5 + .3); t.cor(OC, l & (d >= .68), luz=t.luz * .5 + .3); return t.img
m.tubo('tronco', [(0, .765, .045, .062, .062), (0, .710, .055, .088, .084), (0, .630, .058, .098, .092), (0, .560, .040, .074, .070), (0, .500, .020, .030, .030)], peito, 8, dens=1.3)
# pernas
m.tubo('perna', [(.036, .550, .045, .034, .036), (.037, .485, .060, .022, .022), (.038, .450, .080, .020, .020)], liso(OC, .05), 5, par=True)
for dx, dz, y in ((-.026, .066, 0), (0, .078, 0), (.026, .066, 0), (0, -.052, .01)): a = V(.038 + dx * .3, .450, .085); b = a + V(dx, -.012, dz); m.tubo('perna', [(*a, .013, .013), (*b, .013, .013)], liso(OC, .1), 4, (0, 1, 0), True); m.cone('perna', b - V(0, 0, dz * .1), b + V(dx * .3, -.040, dz * .22), .013, liso(CINZA, -.1), 4, True)
# asas de vareta
R, S1, A, B, C = (0, .690, -.045), (.095, .790, -.060), (.290, .905, -.100), (.325, .735, -.120), (.240, .610, -.110); ou = liso(OURO, .06)
def tela(t):
    g = np.degrees(np.arctan2(t.y - .79, t.x - .095)); d = np.hypot(t.x - .095, t.y - .79); t.cor(OC, luz=.62); t.cor(AZ, (g < 16) & (g > -4) | (g < -38), luz=.55); t.cor(OC, (g < -20) & (g > -38) & (d < .15), luz=.62); t.cor(CR, (abs(np.hypot(t.x - .185, t.y - .800) - .050) < .014) & (t.x > .180), luz=.85); t.cor(CR, (g < -46) & (g > -58) & (d > .06), luz=.75); t.cor(RUB, (d > .175) & (g < -14) | (g < -62), luz=.60); return t.img
tras = lambda t: (tela(t), t.sombra(1, 0), t.cor(AZ, luz=.30) if False else t, (t.img * .72).astype(np.uint8) // 8 * 8)[-1]
pano(m, 'asa', [S1, A, (.262, .815, -.105), B], tela, tras, dens=1.3); pano(m, 'asa', [S1, B, (.270, .675, -.112), C], tela, tras, dens=1.3); pano(m, 'asa', [S1, C, (.200, .620, -.10), (.175, .560, -.09), (.150, .600, -.085), (.110, .545, -.075), (.070, .640, -.055)], tela, tras, dens=1.3)
varal(m, 'asa', [S1, A], .012, ou); varal(m, 'asa', [S1, B], .010, ou); varal(m, 'asa', [S1, C], .010, ou); vareta(m, 'tronco', R, S1, .012, ou, True); bola(m, 'asa', S1, .024, ou, True); bola(m, 'tronco', R, .022, ou)
for p, r in ((A, .028), (B, .020), (C, .020)): bola(m, 'asa', p, r, ou, True, 6); a = V(*p); m.placa('asa', [a, a + V(.030, -.030, 0), a + V(.026, -.075, 0), a + V(.006, -.055, 0)], liso(RUB, .05), liso(RUB, -.1), (0, 0, 1), True)
# rabiolas compridas
def fitao(c1, c2, c3): return lambda t: (t.cor(c1, luz=t.luz * .5 + .34), t.cor(c2, t.v > .36, luz=t.luz * .5 + .34), t.cor(c3, t.v > .72, luz=t.luz * .5 + .34), t.img)[-1]
for nome, x1, x2, y2, z2, cs in (('fitaA', 0, .010, .010, -.050, (OC, AZ, CR)), ('fitaB', .030, .115, .065, -.100, (AZ, CR, RUB)), ('fitaC', -.030, -.115, .045, -.100, (AZ, CR, RUB)), ('fitaD', .050, .150, .190, -.150, (RUB, OC, AZ)), ('fitaE', -.050, -.155, .180, -.150, (RUB, OC, AZ))):
    y = lambda k: .520 + (y2 - .520) * k; rabiola(m, nome, 'tronco', [(x1 * .4, .530, .0, .014), (x1, y(.28), -.010, .022), (x1 + (x2 - x1) * .45, y(.60), z2 * .5, .032), (x1 + (x2 - x1) * .85, y(.84), z2 * .85, .030), (x2, y2, z2, 0)], fitao(*cs), (0, 2), 4, .35)
anima_voa(m, .06, 26, queda='costas', mexe={'crista': (3, 0, 0), 'perna': (6, 0, 0)}, extra=dict(andar=lambda f: par('perna', 34), ataque=lambda f: par('perna', -50 * np.sin(np.pi * min(1, f * 1.2)) ** 2)))
if __name__ == '__main__': salva(m, __file__)
