"""Torrim: toupeira bebe, linha dos Tuneis."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa
from corpos import *
ROXO, CARMIM, MAR = rampa('2a1f36', '3d2d49', '513c5c', '664c6e', '7f6488'), rampa('54202f', '7f303f', 'a34350', 'c65860', 'dc7a7a'), rampa('2f6470', '4a918f', '78bcb0', 'a2d6ca')
ROSA, CINZA, PEDRA = rampa('b55568', 'e58592', 'f4a6ac'), rampa('1e1c22', '2b292f', '38363c', '48464c'), (rampa('1c5f6c')[0:1], rampa('5cc0c4')[0:1])
def rabo(t): t.cor(MAR); t.cor(rampa('35506e'), ((t.v * 5) % 1 < .16) & (t.u < .62)); return t.img

m = Mascote('Torrim', dz=.09)
bipede(m, (0, .20, .09), (0, .26, .09), (0, .54, .09), (.18, .44, .08), (.255, .355, .08), (.31, .30, .08), (.12, .16, .09), (.13, .10, .09), (.135, .05, .07))
def cabeca(t):
    a = abs(t.x); t.cor(ROXO); capuz = (t.y > .675 + .10 * np.clip(a / .13, 0, 1) - 1.1 * np.clip(a - .16, 0, 1)) | ((t.u > .52) & (t.y > .60)); t.cor(CARMIM, capuz); t.cor(CARMIM, capuz & (t.y < .70) & (t.u > .4), luz=.35)
    t.sombra(~capuz & (t.y < .60), .2); marca_v(t, .70, .185, .115); olho(t, (.108, .708, .29), (.48, 0, .88), .040, .046, (rampa('2c2c36'), rampa('5a5a66')), bravo=.55)
    t.cor(PRETO, (abs(t.y - .592) < .005) & (a < .04) & (t.u < .3)); return t.img
def corpo(t): t.cor(ROXO); t.cor(CREME, ((t.x / .145) ** 2 + ((t.y - .27) / .155) ** 2 < 1) & (t.u < .5)); return t.img
def lenco(t): return t.sombra(abs(t.v - .45 - .2 * np.sin(t.u * 9)) < .05, .22).cor(CARMIM).img
m.tubo('cabeca', [(0, 1.0, .04, 0, 0), (0, .965, .05, .105, .115), (0, .87, .06, .185, .195), (0, .76, .07, .238, .245), (0, .67, .08, .238, .245), (0, .59, .10, .190, .205), (0, .53, .10, .11, .12)], cabeca, 10, dens=1.4)
m.cone('cabeca', (0, .650, .305), (0, .640, .385), .042, liso(ROSA, .1), 6, frente=(0, 1, 0))
m.tubo('tronco', [(0, .620, .07, .175, .175), (0, .565, .085, .228, .222), (0, .475, .105, .215, .220), (0, .415, .125, .13, .16)], lenco, 10)
m.tubo('tronco', [(0, .50, .09, .15, .15), (0, .39, .09, .195, .190), (0, .25, .09, .222, .205), (0, .20, .09, .215, .195)], corpo, 10, tampa=False)
m.tubo('quadril', [(0, .26, .09, .220, .203), (0, .16, .09, .205, .185), (0, .08, .09, .11, .11)], corpo, 10)
m.tubo('braco', [(.155, .485, .08, .035, .045), (.20, .43, .08, .058, .062), (.262, .345, .08, .056, .060)], liso(ROXO), 6, par=True, tampa=False)
m.tubo('antebraco', [(.235, .38, .08, .052, .056), (.31, .295, .08, .046, .052)], liso(ROXO), 6, par=True, tampa=False)
m.tubo('mao', [(.29, .32, .08, .046, .052), (.335, .265, .085, .036, .042)], liso(ROXO), 6, par=True)
garras(m, 'mao', [((.325, .275, .085 + z), (.350, .215, .095 + z * 1.2)) for z in (-.032, 0, .032)], .021)
m.tubo('coxa', [(.115, .20, .09, .085, .10), (.13, .10, .09, .072, .085)], liso(ROXO), 6, par=True, tampa=False)
m.tubo('canela', [(.13, .13, .09, .068, .08), (.135, .04, .08, .066, .08)], liso(ROXO), 6, par=True, tampa=False)
pe(m, .135, .0, .16, .068, .075, liso(ROXO), garra=.022, comp=.05, abre=.02)
cauda(m, gira_y([(0, .25, -.08, .034), (0, .28, -.19, .036), (0, .36, -.275, .036), (0, .44, -.300, .035), (0, .53, -.255, .034), (0, .59, -.235, .032), (0, .635, -.275, .028), (0, .625, -.335, .020), (0, .57, -.365, 0)], -58, .09), rabo, (0, 2, 4), 6, achata=1)
anima_bipede(m, ((.62, -.72, .10), (.50, -.75, .35)), 'garra', 'costas', passo=24, mexe={})

if __name__ == '__main__': sys.exit(0 if m.salva(os.path.splitext(os.path.abspath(__file__))[0] + '.glb') else 1)
