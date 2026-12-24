"""Barrancor: toupeira colossal, adulto dos Tuneis."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa
from corpos import *
ROXO, CARMIM, MAR = rampa('2a1f36', '3d2d49', '513c5c', '664c6e', '7f6488'), rampa('54202f', '7f303f', 'a34350', 'c65860', 'dc7a7a'), rampa('2f6470', '4a918f', '78bcb0', 'a2d6ca')
ROSA, CINZA, PEDRA = rampa('b55568', 'e58592', 'f4a6ac'), rampa('1e1c22', '2b292f', '38363c', '48464c'), (rampa('1c5f6c')[0:1], rampa('5cc0c4')[0:1])
def rabo(t): t.cor(MAR); t.cor(rampa('35506e'), ((t.v * 5) % 1 < .16) & (t.u < .62)); return t.img

m = Mascote('Barrancor', (256, 512), 1500, dz=.22)
bipede(m, (0, 1.05, .22), (0, 1.17, .25), (0, 1.66, .34), (.40, 1.45, .28), (.60, 1.18, .30), (.80, .84, .33), (.20, .98, .21), (.29, .55, .20), (.315, .16, .18))
def cabeca(t):
    a = abs(t.x); t.cor(ROXO); abre = (t.y < 1.725 + .075 * np.clip(a / .10, 0, 1)) & (a < .165 - .5 * np.clip(1.64 - t.y, 0, 1)) & (t.u < .5); t.cor(CARMIM, ~abre); t.sombra(t.y < 1.6, .2); marca_v(t, 1.735, .155, .115)
    olho(t, (.084, 1.735, .700), (.35, 0, .94), .041, .030, (rampa('2a2a34'), rampa('5a5a66')), bravo=.5, giro=.15); t.cor(PRETO, (abs(t.y - 1.655 - .35 * a) < .006) & (a < .08) & (t.u < .4)); return t.img
def capa(t): t.sombra(abs((t.u * 4 + .3 * t.v) % 1 - .5) < .035, .2).cor(CARMIM); t.cor(CARMIM, t.v > .90, luz=.30); return t.img
def peito(t): t.cor(ROXO); marca_v(t, 1.17, .42, .31, grosso=.52); t.sombra(t.y < 1.2, .1); return t.img
def tanga(t): t.cor(ROXO); a = abs(t.x); t.cor(CINZA, (a < .03 + .30 * np.clip(t.y - .82, 0, 1)) & (t.y < 1.14)); t.cor(MAR, (t.y > 1.07) & (t.y < 1.155) & ((a > .125) | (t.u > .5))); return t.img
def manopla(t): t.cor(CARMIM); t.cor(CARMIM, abs(t.v - .62) < .025, luz=.25); t.cor(CARMIM, t.v > .93, luz=.3); return t.img
def faixa(t): t.cor(CARMIM); t.cor(CARMIM, (abs(t.v - .16) < .03) | (abs(t.v - .80) < .03), luz=.25); return t.img
m.tubo('cabeca', [(0, 2.0, .34, 0, 0), (0, 1.94, .37, .135, .175), (0, 1.82, .42, .210, .260), (0, 1.70, .455, .195, .265), (0, 1.59, .48, .120, .185), (0, 1.50, .48, 0, 0)], cabeca, 10, dens=1.6)
m.tubo('tronco', [(0, 1.86, .10, .14, .15), (0, 1.76, .13, .32, .27), (0, 1.62, .17, .54, .39), (0, 1.47, .23, .660, .455), (0, 1.40, .255, .675, .45)], capa, 12)
m.tubo('tronco', [(0, 1.66, .30, .27, .21), (0, 1.50, .33, .345, .265), (0, 1.33, .32, .275, .235), (0, 1.14, .27, .195, .160)], peito, 10, tampa=False)
m.tubo('quadril', [(0, 1.20, .26, .195, .160), (0, 1.06, .23, .215, .175), (0, .92, .21, .16, .15), (0, .82, .21, 0, 0)], tanga, 8, tampa=False)
m.tubo('braco', [(.33, 1.54, .27, .12, .13), (.44, 1.42, .28, .165, .165), (.56, 1.24, .30, .135, .135), (.63, 1.13, .30, .11, .11)], liso(ROXO), 8, par=True, tampa=False)
m.tubo('antebraco', [(.58, 1.22, .30, .135, .150), (.67, 1.07, .31, .175, .190), (.79, .86, .33, .215, .215), (.835, .77, .34, .225, .225), (.850, .72, .34, .17, .17)], manopla, 8, par=True)
osso_garra = lambda t: t.cor(CREME, luz=.42 + .5 * t.luz - .2 * (abs(t.u - .5) < .08)).img
for x, z, X, Y, Z in ((.735, .43, .775, .235, .50), (.865, .36, .915, .215, .40), (.985, .28, 1.045, .300, .28)): m.tubo('mao', [(x, .80, z, .055, .060), ((x * .65 + X * .35), .62, z * .7 + Z * .3, .070, .075), (X, Y, Z, 0, 0)], osso_garra, 4, par=True, tampa=False)
m.tubo('coxa', [(.155, 1.09, .22, .12, .15), (.225, .88, .21, .168, .190), (.28, .66, .20, .145, .160), (.30, .50, .20, .115, .125)], liso(ROXO), 8, par=True, tampa=False)
m.tubo('canela', [(.295, .50, .20, .12, .13), (.300, .465, .20, .158, .165), (.312, .30, .19, .115, .125), (.316, .19, .18, .125, .140), (.318, .14, .18, .14, .155)], faixa, 8, par=True)
pe(m, .325, .05, .37, .135, .165, liso(ROXO), garra=.042, comp=.10, abre=.075)
cauda(m, gira_y([(0, 1.09, .10, .050), (0, 1.02, -.06, .054), (0, .84, -.18, .056), (0, .67, -.29, .057), (0, .61, -.43, .057), (0, .635, -.56, .056), (0, .57, -.69, .052), (0, .42, -.71, .042), (0, .30, -.65, .034), (0, .18, -.73, 0)], -40, .10), rabo, (0, 3, 6), 6, achata=1)
anima_bipede(m, ((.60, -.78, .05), (.48, -.85, .20)), 'pesado', 'joelho', passo=20, pesado=1., mexe={})

if __name__ == '__main__': sys.exit(0 if m.salva(os.path.splitext(os.path.abspath(__file__))[0] + '.glb') else 1)
