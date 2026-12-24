"""Furatoca: toupeira crianca, quadrupede cavadora dos Tuneis."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa
from corpos import *
ROXO, CARMIM, MAR = rampa('2a1f36', '3d2d49', '513c5c', '664c6e', '7f6488'), rampa('54202f', '7f303f', 'a34350', 'c65860', 'dc7a7a'), rampa('2f6470', '4a918f', '78bcb0', 'a2d6ca')
ROSA, CINZA, PEDRA = rampa('b55568', 'e58592', 'f4a6ac'), rampa('1e1c22', '2b292f', '38363c', '48464c'), (rampa('1c5f6c')[0:1], rampa('5cc0c4')[0:1])
def rabo(t): t.cor(MAR); t.cor(rampa('35506e'), ((t.v * 5) % 1 < .16) & (t.u < .62)); return t.img

m = Mascote('Furatoca')
quadrupede(m, (0, .46, -.22), (0, .46, -.02), (0, .45, .24), (.19, .40, .18), (.205, .22, .18), (.215, .10, .19), (.18, .42, -.34), (.20, .22, -.38), (.205, .09, -.37))
def dorso(t):
    t.cor(ROXO); b = np.interp(t.z, [-.46, -.32, -.12, .02, .3], [.45, .55, .43, .375, .36]); t.cor(CARMIM, t.y > b); t.cor(CARMIM, (t.y > b) & (t.y < b + .035), luz=.36); t.cor(CREME, (t.z > .16) & (t.y < .30), luz=.6); return t.img
def cabeca(t):
    a = abs(t.x); t.cor(ROXO); frente = t.z > .30; capuz = np.where(frente, t.y > .385 + .13 * np.clip(a / .19, 0, 1) - 1.5 * np.clip(a - .235, 0, 1), t.y > .33); t.cor(CARMIM, capuz); t.cor(CARMIM, capuz & (t.y < .42) & (a > .2), luz=.35)
    marca_v(t, .415, .20, .135); olho(t, (.122, .435, .545), (.52, .05, .85), .050, .058, PEDRA, bravo=.6); return t.img
m.tubo('quadril', [(0, .47, -.48, .12, .11), (0, .49, -.40, .225, .205), (0, .50, -.22, .268, .235), (0, .50, -.04, .262, .235)], dorso, 10, (0, 1, 0), tampa=True)
m.tubo('tronco', [(0, .50, -.12, .264, .236), (0, .48, .04, .262, .222), (0, .46, .20, .255, .205), (0, .44, .32, .19, .16)], dorso, 10, (0, 1, 0), tampa=False)
m.tubo('cabeca', [(0, .335, .665, .045, .040), (0, .385, .605, .125, .098), (0, .435, .510, .215, .165), (0, .475, .380, .282, .218), (0, .475, .240, .270, .205), (0, .47, .13, .18, .15)], cabeca, 12, (0, 1, 0), dens=1.6)
m.cone('cabeca', (0, .325, .610), (0, .295, .715), .050, liso(ROSA, .1), 6, frente=(0, 1, 0))
m.tubo('braco', [(.175, .48, .18, .09, .10), (.20, .36, .18, .110, .110), (.21, .20, .18, .098, .092)], liso(ROXO), 8, par=True, tampa=False)
m.tubo('antebraco', [(.205, .25, .18, .098, .092), (.215, .10, .19, .098, .090)], liso(ROXO), 8, par=True, tampa=False)
pe(m, .218, .10, .27, .108, .125, liso(ROXO), garra=.050, comp=.17, osso='mao')
m.tubo('coxa', [(.17, .50, -.32, .11, .13), (.195, .36, -.36, .120, .130), (.205, .20, -.39, .100, .098)], liso(ROXO), 8, par=True, tampa=False)
m.tubo('canela', [(.20, .25, -.38, .100, .098), (.208, .08, -.38, .096, .092)], liso(ROXO), 8, par=True, tampa=False)
pe(m, .210, -.475, -.30, .100, .095, liso(ROXO), garra=.026, comp=.055)
cauda(m, gira_y([(0, .56, -.38, .050), (0, .66, -.48, .050), (0, .77, -.585, .050), (0, .89, -.640, .050), (0, .995, -.595, .049), (0, 1.048, -.480, .048), (0, 1.015, -.350, .046), (0, .925, -.292, .042), (0, .845, -.325, .036), (0, .820, -.395, .030), (0, .860, -.440, .022), (0, .915, -.425, 0)], -24, -.4), rabo, (0, 3, 6), 6, livre=True)
anima_quadrupede(m, 24, nuca=.1)

if __name__ == '__main__': sys.exit(0 if m.salva(os.path.splitext(os.path.abspath(__file__))[0] + '.glb') else 1)
