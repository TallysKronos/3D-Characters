"""979 Celetouro, jovem: boi de palha serio que carrega um celeiro nas costas: telhado de tres andares com ziguezague, cesto de vime cheio de graos e borlas vermelhas. Nome e numero provisorios.
O volume mora em celetouro_corpo.py; cores da familia em palha_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from palha_vivo import *
import celetouro_corpo as cc
A = cc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); H = (284, 338, 389)
m = Mascote('Celetouro', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 250, -150), p(0, 230, -20), p(0, 200, 84), p(76, 256, 88), p(81, 340, 80), p(82, 414, 88), p(77, 256, -160), p(80, 340, -178), p(80, 414, -168))
for n_, pai, c in (('barba', 'cabeca', (0, 226, 168)), ('fitinha', 'tronco', (4, 32, -66)), ('rabo', 'quadril', (0, 222, -200)), ('pingoc', 'tronco', (0, 224, -244))): m.osso(n_, pai, p(*c))
m.osso('pingo', 'tronco', p(150, 232, -124), True); m.osso('pingod', 'tronco', p(60, 144, -170), True)
def osso(parte, nome, q): a, Y, z = q; return 'cabeca' if parte == 'cabeca' else osso_perna(nome, Y, z, H) or ('quadril' if z < -120 else 'tronco')
B = lambda o, k: {k: u1(o, borla_, .7), k + 'o': u1(o, our_, .6)}
FO = dict(telha3=u1('tronco', telha_((.55, .30, .050, 9), 13), 1.7), telha2=u1('tronco', telha_(None, 13), 1.2), telha1=u1('tronco', telha_(None, 11), 1.1), forro=u1('tronco', forro_, .4), cesto=u1('tronco', monte_, 1.3), vime=u1('tronco', our_, .6), vimea=u1('tronco', our_, .6), bola=u1('tronco', our_, .8), bolan=u1('tronco', our_, .6), fitab=u1('fitinha', verm_, .7), nariz=u1('cabeca', duo(CA, CAE), .7), chifre=u1('cabeca', chifre_, .9), franja=u1('cabeca', mecha_, .9), barba=(['cabeca', 'barba'], (.5,), palha_(0, .02, bicos=9), .9), juba=u1('tronco', palha_(0, .55, bicos=13), .8), peitilho=u1('tronco', palha_(0, .55, bicos=9), .8), rabo=(['quadril', 'rabo'], (.3,), mecha_, .8), lacof=u1('braco', verm_, .7), lacofn=u1('braco', verm_, .7), lacot=u1('coxa', verm_, .7), lacotn=u1('coxa', verm_, .7), **B('pingo', 'borla'), **B('pingoc', 'borlac'), **B('pingod', 'borlad'), **patas())
PL = A.monta(m, cc.TRI, osso, dict(cabeca=(pele_, 1.5), corpo=(miolo_, .5)), FO)
anima_quadrupede(m, 17, nuca=.35, queda='barriga', marcha='passo', mexe={'barba': (2, 0, 1.5), 'rabo': (3, 0, 5), 'fitinha': (5, 0, 7), 'pingo_E': (5, 0, 5), 'pingo_D': (5, 0, -5), 'pingoc': (5, 0, 5), 'pingod_E': (5, 0, 4), 'pingod_D': (5, 0, -4)}, cenas=dict(ataque=chifrada(1.)), tempos=dict(espera=2.8, andar=1.1, ataque=1.35))
rv.separa_forro(m); rv.margem(m); pinta, MED = olhar(m, A, PL, 'celetouro', 37, 191, 16, 15, .3)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras(.8, 1.1), folga=2))
