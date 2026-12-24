"""Remisco: jacare crianca, quadrupede com vela na cauda, linha do Cais."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa
from cais import *

m = Mascote('Remisco', (256, 512), 1500)
quadrupede(m, (0, .43, -.14), (0, .43, .06), (0, .58, .36), (.155, .38, .27), (.165, .20, .29), (.17, .09, .30), (.155, .38, -.19), (.175, .20, -.23), (.18, .09, -.23))
def cabeca(t):
    t.cor(ANIL); l = .600 + .42 * np.clip(.74 - t.z, 0, 1); m_ = (t.y < l) & (t.z > .40); t.cor(CEU, m_); t.cor(BOCA, m_ & (t.y > l - .055 * np.clip((t.z - .50) / .12, 0, 1)) & (t.z < .73) & (t.z > .50) & (abs(t.x) > .05)); t.cor(ANIL, (abs(t.y - l) < .006) & (t.z > .46), luz=.05)
    a, h, f = t.plano((.050, .725, .80), (.35, .55, .75)); t.cor(PRETO, f & ((a / .015) ** 2 + (h / .010) ** 2 < 1)); olho(t, (.112, .772, .545), (.52, .12, .85), .046, .052, VERDE, bravo=.6); gorro(t, .835, .43, (.745, .24)); return t.img
def corpo(t): t.cor(ANIL); b = (t.n[..., 1] < -.35) | (t.y < .31); t.cor(MENTA, b, luz=t.luz + .38); t.cor(MENTA, b & ((t.z * 8) % 1 < .1), luz=.1); return t.img
def perna(t): t.cor(ANIL); t.cor(AZUL, (t.u < .52) & (t.y < .33), luz=t.luz + .06); return t.img
m.tubo('cabeca', [(0, .672, .835, .068, .048), (0, .668, .765, .115, .080), (0, .660, .660, .135, .088), (0, .692, .555, .172, .130), (0, .722, .440, .192, .160), (0, .710, .325, .172, .145), (0, .68, .25, .10, .10)], cabeca, 10, (0, 1, 0), dens=1.4)
m.cone('cabeca', (.088, .636, .735), (.090, .580, .742), .017, creme, 4, True, tampa=False); m.cone('cabeca', (.118, .664, .600), (.120, .612, .606), .015, creme, 4, True, tampa=False)
chapeu(m, (.800, .600), (1.075, .385), (.268, .945, .200), (.740, .215), .042)
m.tubo('tronco', [(0, .46, .28, .12, .12), (0, .56, .36, .125, .115), (0, .66, .42, .11, .11)], liso(MENTA, .1), 8, tampa=False)
boia(m, 'tronco', (0, .535, .315), .205, .085, GOMOS, 42)
m.tubo('quadril', [(0, .43, -.285, .11, .11), (0, .43, -.215, .195, .158), (0, .42, -.06, .215, .175), (0, .42, .03, .212, .175)], corpo, 10, (0, 1, 0))
m.tubo('tronco', [(0, .42, -.03, .212, .174), (0, .42, .12, .210, .172), (0, .43, .27, .195, .168), (0, .44, .38, .13, .13)], corpo, 10, (0, 1, 0), tampa=False)
m.tubo('braco', [(.13, .43, .27, .070, .085), (.155, .33, .28, .083, .088), (.165, .18, .29, .070, .070)], perna, 8, par=True, tampa=False)
m.tubo('antebraco', [(.163, .22, .29, .071, .071), (.170, .07, .305, .072, .072)], perna, 8, par=True, tampa=False)
pe(m, .172, .24, .385, .078, .095, liso(AZUL, .06), garra=.028, comp=.06, osso='mao')
m.tubo('coxa', [(.12, .46, -.17, .09, .12), (.165, .33, -.20, .098, .122), (.178, .18, -.23, .072, .076)], perna, 8, par=True, tampa=False)
m.tubo('canela', [(.175, .22, -.225, .073, .077), (.182, .07, -.235, .072, .072)], perna, 8, par=True, tampa=False)
pe(m, .184, -.30, -.145, .078, .095, liso(AZUL, .06), garra=.028, comp=.055)
cauda(m, [(0, .43, -.20, .145), (0, .415, -.32, .122), (0, .440, -.45, .102), (0, .520, -.555, .086), (0, .640, -.600, .070), (0, .755, -.580, .050), (0, .830, -.535, .020)], rabo(ANIL, 1.), (0, 2, 4), 8)
vela(m, 'cauda3', [(0, .785, -.520), (0, 1.105, -.275), (0, 1.145, -.435), (0, 1.070, -.625), (0, .905, -.830)], (0, 4), (0, 1.0, -.630), .105, lado=1, larg=.036)
f = lambda t: (t.cor(AREIA, luz=.62), borda(t, CORAL, .022, (2,)), t.img)[2]; m.placa('cauda3', [(0, .80, -.50), (.13, 1.045, -.50), (0, 1.145, -.44)], f, f, par=True)
m.tubo('cauda3', [(0, .765, -.585, .056, .056), (0, .805, -.545, .050, .050)], liso(CORDA, .1), 6, (1, 0, 0)); laco(m, 'cauda3', (.03, .715, -.445), .034, .012, liso(CORDA, .1), (.3, 0, .95), 1.5)
anima_quadrupede(m, 24, bote='mordida')

if __name__ == '__main__': sys.exit(0 if m.salva(os.path.splitext(os.path.abspath(__file__))[0] + '.glb') else 1)
