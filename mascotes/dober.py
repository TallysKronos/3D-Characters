"""Dober: jovem, dobermann esguio de papel com rede de cordao no peito e uma pata preta."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa, uni
from dobra import *

m = Mascote('Dober', (512, 512), 1700, dz=.08)
quadrupede(m, (0, .92, -.10), (0, .93, .18), (0, 1.27, .56), (.12, .88, .44), (.140, .58, .465), (.143, .11, .475), (.105, .86, -.15), (.140, .43, -.315), (.143, .10, -.34))
m.osso('orelha', 'cabeca', (.07, 1.43, .60), True)
def cabeca(t):
    a = abs(t.x); t.cor(NEGRO); f = t.z > .62; t.cor(PRATA, (a < .022) & (t.y > 1.40) & f, luz=.6); t.cor(PAPEL, f & (t.y < 1.318 - .25 * np.clip(.74 - t.z, 0, 1)), luz=t.luz * .5 + .42); t.cor(NEGRO, (abs(t.y - 1.252) < .0035) & (t.z > .72), luz=.1)
    x, y, g = t.plano((.066, 1.366, .708), (.62, .15, .77)); t.cor(LARANJA, g & (((abs(y - .036 - .25 * x) < .009) & (abs(x) < .042)) | ((abs(y + .030 - .55 * x) < .009) & (x > -.03) & (x < .055))), luz=.62); olho(t, (.066, 1.366, .708), (.62, .15, .77), .029, .018, AMBAR, bravo=.45, giro=.15); return t.img
def corpo(t):
    t.cor(NEGRO); peito = (t.z > .50 + .5 * np.clip(abs(t.x) - .08, 0, 1)); t.cor(PRATA, (t.n[..., 1] < -.45), luz=t.luz * .5 + .45); risco(t, [((.12, .79, .24), (.12, .90, -.02))], .013, LARANJA)
    t.cor(PAPEL, peito, luz=t.luz * .55 + .38); return t.img
def pescoco(t): t.cor(NEGRO); t.cor(PRATA, (t.u < .20) & (t.y > 1.06)); t.cor(PAPEL, (t.u < .34) & (t.y < 1.12 - .3 * t.u), luz=t.luz * .55 + .38); t.cor(PRATA, (abs(t.y - 1.20) / .16 + (1 - t.u) / .30 < 1), luz=t.luz * .5 + .4); return t.img
def braco(t): t.cor(NEGRO); losango(t, (.830, .455), .200, .072, PAPEL); return t.img
def frente_E(t): t.cor(PAPEL, luz=t.luz * .6 + .34); t.cor(NEGRO, (t.u > .55) & (t.y > .30 + .5 * (1 - t.u))); return t.img
def frente_D(t): t.cor(NEGRO); t.cor(PAPEL, (t.u < .56) & (t.y > .11 + .1 * t.u), luz=t.luz * .6 + .34); return t.img   # u: 0 fora, 1 dentro
def coxa(t): t.cor(NEGRO); losango(t, (.840, -.175), .165, .080, PAPEL); losango(t, (.575, -.245), .150, .070, LARANJA); return t.img
def canela(t): t.cor(NEGRO); t.cor(PAPEL, t.y < .37 - .13 * dentes(t, 2), luz=t.luz * .6 + .34); return t.img
m.tubo('cabeca', [(0, 1.272, .900, .030, .027), (0, 1.276, .830, .054, .045), (0, 1.300, .745, .068, .062), (0, 1.345, .700, .090, .086), (0, 1.368, .620, .108, .106), (0, 1.360, .540, .098, .098), (0, 1.340, .470, .050, .060)], cabeca, 10, (0, 1, 0), dens=1.9)
m.tubo('cabeca', [(0, 1.292, .872, .026, .014), (0, 1.288, .905, .025, .020), (0, 1.280, .922, .012, .011)], liso(NEGRO, -.15), 6, (0, 1, 0))
bochecha(m, [(.098, 1.345, .665, .018), (.112, 1.235, .670, .036), (.100, 1.085, .690, 0)]); m.cone('cabeca', (.095, 1.365, .585), (.158, 1.325, .555), .032, liso(NEGRO), 4, True, tampa=False)
orelha(m, 'orelha_D', [(-.122, 1.385, .640), (-.170, 1.495, .630), (-.085, 1.755, .625), (-.058, 1.500, .655)], (-.008, 1.465, .620), (-.080, 1.500, .520), ((-.118, 1.40, .64), (-.085, 1.755, .625)), .010, quais=(0, 1))
orelha(m, 'orelha_E', [(.122, 1.385, .640), (.158, 1.495, .630), (.130, 1.560, .628), (.085, 1.720, .625), (.058, 1.500, .655)], (.008, 1.465, .620), (.080, 1.500, .520), ((.118, 1.40, .64), (.085, 1.720, .625)), .010, [(.085, 1.720, .632), (.132, 1.555, .645), (.198, 1.585, .610)], (0,))
m.tubo('tronco', [(0, 1.350, .565, .078, .088), (0, 1.220, .550, .086, .100), (0, 1.080, .515, .110, .128), (0, .930, .490, .130, .150)], pescoco, 8, tampa=False)
m.tubo('quadril', [(0, .860, -.260, .075, .090), (0, .870, -.180, .125, .130), (0, .900, -.010, .112, .108), (0, .895, .080, .114, .112)], corpo, 8, (0, 1, 0)); m.tubo('tronco', [(0, .896, .030, .112, .110), (0, .870, .180, .124, .140), (0, .860, .380, .148, .205), (0, .850, .530, .135, .198), (0, .860, .640, .085, .140), (0, .860, .690, .030, .060)], corpo, 8, (0, 1, 0), dens=1.4)
rede(m, 'tronco', [((.120, 1.020), (.004, .900)), ((.004, .900), (.100, .800)), ((.100, .800), (.004, .690))], .0085); flor(m, 'tronco', (0, .900, .692), .030, petalas=5); flor(m, 'tronco', (0, .672, .565), .025, (0, -.4, 1)); flor(m, 'tronco', (.100, .800, .628), .024, (.6, 0, .8), True); flor(m, 'tronco', (.135, 1.030, .535), .028, (.6, .2, .7), True); flor(m, 'tronco', (0, 1.092, .385), .034, (0, 1, -.3))
cordao(m, 'tronco', [(.135, 1.030, .520), (.108, 1.075, .445), (0, 1.092, .385)], .009, True); cordao(m, 'tronco', [(0, 1.092, .385), (0, 1.030, .220), (0, 1.015, .060)], .010); cordao(m, 'quadril', [(0, 1.018, .080), (0, 1.012, -.080)], .010); flor(m, 'quadril', (0, 1.012, -.085), .032, (0, 1, -.2))
m.tubo('braco', [(.095, 1.010, .435, .050, .085), (.143, .850, .450, .060, .100), (.140, .660, .462, .050, .070), (.140, .545, .466, .043, .054)], braco, 8, par=True, tampa=False)
for l, s, f in (('E', 1, frente_E), ('D', -1, frente_D)): m.tubo('antebraco_' + l, [(.140 * s, .625, .464, .049, .063), (.140 * s, .360, .474, .038, .045), (.143 * s, .070, .478, .038, .046)], f, 8, (s, .01, 0), tampa=False, livre=True); patinha(m, 'mao', .143, .435, .625, .060, .096, PAPEL if l == 'E' else NEGRO, NEGRO if l == 'E' else None, l)
m.tubo('coxa', [(.085, .960, -.125, .058, .105), (.130, .810, -.160, .072, .124), (.140, .610, -.225, .054, .086), (.140, .420, -.312, .037, .050)], coxa, 8, par=True, tampa=False); m.tubo('canela', [(.140, .475, -.300, .040, .056), (.142, .310, -.332, .033, .040), (.143, .060, -.340, .035, .042)], canela, 8, par=True, tampa=False)
patinha(m, 'pe', .143, -.385, -.200, .058, .092, PAPEL, NEGRO)
for i, p in enumerate(((0, 1.01, -.09), (0, 1.10, -.39), (0, 1.09, -.62))): m.osso(f'cauda{i + 1}', 'quadril' if i == 0 else f'cauda{i}', p)
cordao(m, 'cauda1', [(.014, 1.015, -.085), (.014, 1.025, -.240), (.008, 1.100, -.385)], .010); cordao(m, 'cauda1', [(-.014, 1.005, -.085), (-.014, .985, -.220), (-.008, 1.090, -.385)], .010); flor(m, 'cauda2', (0, 1.100, -.390), .038, (.5, .3, -.8), petalas=5)
tira(m, 'cauda2', 'cauda3', (0, 1.105, -.40), (.105, 1.165, -.610), (.225, 1.060, -.850), .056, (-.55, .84, 0)); tira(m, 'cauda2', 'cauda3', (0, 1.095, -.40), (-.105, .985, -.610), (-.235, .770, -.845), .064, (.55, .84, 0))
anima_quadrupede(m, 24, deitado={'braco_E': (4, 0, -14), 'coxa_E': (-14, 0, -8), 'coxa_D': (18, 0, 6), 'braco_D': (-30, 0, 6)}, mexe={'orelha': (4, 0, 0)}, tempos={'andar': .9})

if __name__ == '__main__': sys.exit(0 if m.salva(os.path.splitext(os.path.abspath(__file__))[0] + '.glb') else 1)
