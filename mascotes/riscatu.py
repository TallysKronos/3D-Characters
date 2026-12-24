"""Riscatu: toupeira ninja jovem dos Tuneis. A prancha inventou protetores de orelha; a arte nao tem."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa
from corpos import *
ROXO, CARMIM, MAR = rampa('2a1f36', '3d2d49', '513c5c', '664c6e', '7f6488'), rampa('54202f', '7f303f', 'a34350', 'c65860', 'dc7a7a'), rampa('2f6470', '4a918f', '78bcb0', 'a2d6ca')
ROSA, CINZA, PEDRA = rampa('b55568', 'e58592', 'f4a6ac'), rampa('1e1c22', '2b292f', '38363c', '48464c'), (rampa('1c5f6c')[0:1], rampa('5cc0c4')[0:1])
def rabo(t): t.cor(MAR); t.cor(rampa('35506e'), ((t.v * 5) % 1 < .16) & (t.u < .62)); return t.img

m = Mascote('Riscatu', (256, 512), 1500, dz=.15)
bipede(m, (0, .86, .15), (0, .94, .15), (0, 1.27, .13), (.115, 1.17, .14), (.265, 1.03, .14), (.385, .925, .15), (.09, .80, .15), (.155, .45, .15), (.19, .11, .13))
m.osso('lenco1', 'tronco', (-.12, 1.24, .02)); m.osso('lenco2', 'lenco1', (-.29, 1.27, -.13))
def cabeca(t):
    a = abs(t.x); t.cor(ROXO); abre = (t.y < 1.425 + .075 * np.clip(a / .10, 0, 1) - 1.2 * np.clip(a - .125, 0, 1)) & (a < .165 - .25 * np.clip(1.36 - t.y, 0, 1)) & (t.u < .5); t.cor(CARMIM, ~abre)
    marca_v(t, 1.44, .19, .105); olho(t, (.088, 1.425, .315), (.38, .05, .92), .047, .044, PEDRA, bravo=.6, giro=.1); return t.img
def peito(t): t.cor(ROXO); marca_v(t, 1.03, .20, .115, grosso=.45); t.sombra(t.y > 1.18, .2); return t.img
def lenco(t): return t.sombra(abs(((t.v * 2.2 + .12 * np.sin(t.u * 8)) % 1) - .5) < .08, .25).cor(CARMIM).img
def calca(t): return t.sombra(abs((t.u * 3.5 + t.v) % 1 - .5) < .05, .2).cor(CINZA).img
def punho(t): t.cor(ROXO); t.cor(CARMIM, t.v > .42); t.cor(CARMIM, (t.v > .42) & (((t.v * 7 + t.u) % 1) < .2), luz=.36); return t.img
m.tubo('cabeca', [(0, 1.70, .09, 0, 0), (0, 1.665, .095, .105, .125), (0, 1.58, .105, .172, .210), (0, 1.47, .11, .196, .242), (0, 1.38, .115, .180, .232), (0, 1.30, .125, .125, .165), (0, 1.25, .13, .07, .08)], cabeca, 10, dens=1.6)
m.cone('cabeca', (0, 1.365, .325), (0, 1.325, .455), .050, liso(ROSA, .1), 6, frente=(0, 1, 0))
m.tubo('tronco', [(0, 1.305, .13, .115, .115), (0, 1.255, .13, .142, .140), (0, 1.185, .15, .135, .130), (0, 1.145, .165, .07, .08)], lenco, 8)
m.tubo('tronco', [(0, 1.23, .15, .085, .070), (0, 1.15, .155, .118, .095), (0, 1.02, .16, .090, .078), (0, .90, .15, .092, .080)], peito, 8, tampa=False, dens=1.1)
m.tubo('tronco', [(-.120, 1.275, .03, 0, 0), (-.135, 1.24, .02, .038, .038), (-.125, 1.20, .02, 0, 0)], liso(CARMIM, -.1), 6, livre=True)
pano = lambda t: t.cor(CARMIM, luz=.66 - .25 * (abs(t.v - .5) < .06)).img
for a in ([(-.13, 1.25, .02), (-.29, 1.37, -.12), (-.30, 1.27, -.15)], [(-.13, 1.23, .02), (-.30, 1.24, -.13), (-.29, 1.15, -.10)]): m.placa('lenco1', a, pano, pano, livre=True)
for a in ([(-.29, 1.37, -.12), (-.42, 1.385, -.26), (-.56, 1.30, -.42), (-.40, 1.27, -.27), (-.30, 1.27, -.15)], [(-.30, 1.24, -.13), (-.42, 1.21, -.25), (-.52, 1.08, -.36), (-.40, 1.12, -.22), (-.29, 1.15, -.10)]): m.placa('lenco2', a, pano, pano, livre=True)
m.tubo('braco', [(.085, 1.20, .14, .045, .045), (.13, 1.155, .14, .056, .055), (.265, 1.03, .14, .044, .045)], liso(ROXO), 6, par=True, tampa=False)
m.tubo('antebraco', [(.245, 1.05, .14, .043, .045), (.33, .975, .145, .054, .054), (.405, .905, .15, .056, .056)], punho, 6, par=True, dens=1.2)
m.tubo('mao', [(.385, .925, .15, .040, .042), (.450, .855, .155, .056, .050), (.480, .815, .16, .042, .040)], liso(ROXO), 6, par=True)
garras(m, 'mao', [((.455 + x, .838 - x * .3, .16 + z), (.500 + x * 1.7, .735 - x * .2 + abs(z), .175 + z * 1.6)) for x, z in ((-.030, .030), (.004, .0), (.036, -.026))], .030)
garras(m, 'mao', [((.425, .875, .19), (.440, .800, .235))], .020)
m.tubo('quadril', [(0, .945, .15, .105, .092), (0, .87, .15, .128, .118), (0, .74, .15, .135, .125), (0, .66, .15, .05, .06)], calca, 8)
m.tubo('coxa', [(.075, .86, .15, .085, .110), (.12, .68, .15, .112, .122), (.155, .50, .15, .108, .122), (.150, .42, .15, .095, .108), (.150, .385, .15, .055, .065)], calca, 8, par=True)
m.tubo('canela', [(.150, .46, .15, .056, .062), (.170, .30, .13, .056, .060), (.185, .17, .125, .040, .044), (.19, .08, .12, .046, .05)], liso(ROXO), 6, par=True, tampa=False)
pe(m, .195, .055, .24, .064, .085, liso(ROXO), garra=.030, comp=.10, abre=.045)
cauda(m, gira_y([(0, .80, .06, .036), (0, .68, .03, .042), (0, .57, -.04, .044), (0, .505, -.16, .045), (0, .54, -.275, .044), (0, .65, -.330, .042), (0, .76, -.275, .039), (0, .795, -.170, .035), (0, .735, -.085, .030), (0, .675, -.095, .024), (0, .690, -.145, 0)], 55, .06), rabo, (0, 3, 6), 6, livre=True)
anima_bipede(m, ((.45, -.75, .45), (-.05, .15, .95)), 'chute', 'frente', passo=32, mexe={'lenco1': (5, 10, 6), 'lenco2': (8, 14, 8)})

if __name__ == '__main__': sys.exit(0 if m.salva(os.path.splitext(os.path.abspath(__file__))[0] + '.glb') else 1)
