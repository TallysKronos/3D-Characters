"""Boiote: jacare bebe de boia, linha do Cais."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa
from cais import *

m = Mascote('Boiote', (256, 256), 1300, dz=.13)
bipede(m, (0, .20, .13), (0, .26, .13), (0, .56, .10), (.15, .42, .11), (.24, .355, .11), (.31, .305, .11), (.12, .18, .13), (.13, .11, .13), (.14, .05, .11))
def cabeca(t):
    t.cor(AZUL); b = .600 + .06 * np.clip(.24 - t.z, 0, .08) / .08; t.cor(AZUL, (abs(t.y - b) < .006) & (t.z > .17), luz=.05); t.sombra(t.y < .59, .1)
    a, h, f = t.plano((.045, .69, .37), (.3, .5, .8)); t.cor(PRETO, f & ((a / .012) ** 2 + (h / .009) ** 2 < 1)); olho(t, (.108, .735, .180), (.55, 0, .83), .040, .056, VERDE, bravo=.45); gorro(t, .795, .085, (.665, -.06)); return t.img
def corpo(t): t.cor(AZUL); ventre(t, .132 - .5 * np.clip(.2 - t.y, 0, 1), .46, .105, .13); return t.img
m.tubo('cabeca', [(0, .655, .392, .075, .045), (0, .650, .335, .118, .072), (0, .650, .225, .148, .090), (0, .695, .140, .165, .135), (0, .705, .030, .165, .140), (0, .67, -.045, .11, .10)], cabeca, 10, (0, 1, 0), dens=1.4)
m.cone('cabeca', (.082, .612, .265), (.082, .572, .270), .015, creme, 4, True, tampa=False)
chapeu(m, (.760, .215), (1.0, .045), (.228, .880, -.075), (.665, -.075))
boia(m, 'tronco', (0, .532, .095), .178, .068, GOMOS, 15, achata=.92)
m.tubo('tronco', [(0, .53, .11, .13, .12), (0, .42, .125, .150, .140), (0, .29, .135, .180, .150), (0, .22, .135, .190, .145)], corpo, 10, tampa=False)
m.tubo('quadril', [(0, .30, .135, .180, .149), (0, .20, .135, .192, .143), (0, .11, .135, .12, .10)], corpo, 10)
emblema(m, 'tronco', (0, .365, .292), .072)
m.tubo('braco', [(.125, .455, .11, .035, .045), (.17, .415, .11, .050, .055), (.25, .350, .11, .043, .045)], liso(AZUL), 6, par=True, tampa=False)
m.tubo('antebraco', [(.225, .37, .11, .042, .044), (.315, .300, .11, .042, .046)], liso(AZUL), 6, par=True)
for z in (-.034, 0, .034): m.cone('mao', (.305, .31, .11 + z), (.348 - abs(z) * .3, .243, .115 + z * 1.4), .021, liso(AZUL, .06), 4, True, tampa=False)
m.tubo('coxa', [(.11, .22, .13, .085, .105), (.13, .11, .13, .068, .080)], liso(AZUL), 6, par=True, tampa=False)
m.tubo('canela', [(.13, .14, .13, .066, .078), (.138, .04, .11, .062, .076)], liso(AZUL), 6, par=True, tampa=False)
pe(m, .142, .03, .185, .066, .08, liso(AZUL), garra=.025, comp=.05, abre=.028)
C = gira_y([(0, .20, .05, .095), (0, .185, -.06, .088), (0, .200, -.16, .076), (0, .245, -.255, .058), (0, .315, -.325, .040), (0, .400, -.355, .022), (0, .455, -.350, 0)], -32, .05); cauda(m, C, rabo(AZUL, .3), (0, 2, 4), 8, livre=True)
g = lambda *p: tuple(gira_y([p], -32, .05)[0]); espinhos(m, [('cauda2', g(0, .29, -.23), g(0, .375, -.235)), ('cauda3', g(0, .345, -.315), g(0, .455, -.265))], .030, 1.4)
m.tubo('cauda3', [g(0, .305, -.355, .034, .034), g(0, .345, -.310, .040, .040)], liso(CORDA), 6, (1, 0, 0), livre=True); laco(m, 'cauda3', g(0, .225, -.352), .030, .011, liso(CORDA, .1), g(0, 0, -.95), 1.6)
anima_bipede(m, ((.68, -.70, .10), (.55, -.75, .30)), 'soco', 'costas', passo=24)

if __name__ == '__main__': sys.exit(0 if m.salva(os.path.splitext(os.path.abspath(__file__))[0] + '.glb') else 1)
