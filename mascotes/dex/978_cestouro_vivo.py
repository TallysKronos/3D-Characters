"""978 Cestouro, crianca: bezerro de palha de boca aberta, com a franja tapando um olho, manta de palha em cuia com ziguezague e, no lugar da barriga, um cesto de vime vazio. Nome e numero provisorios. A boca e escavada e fica sempre aberta, como na arte.
O volume mora em cestouro_corpo.py; cores da familia em palha_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from palha_vivo import *
import cestouro_corpo as cc
A = cc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); H = (236, 330, 372)
m = Mascote('Cestouro', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 220, -150), p(0, 200, -20), p(0, 184, 96), p(86, 244, 90), p(100, 332, 88), p(101, 398, 96), p(88, 244, -186), p(100, 332, -206), p(100, 398, -198))
for n_, pai, c in (('franja', 'cabeca', (0, 80, 150)), ('barba', 'cabeca', (0, 226, 176)), ('rabo', 'quadril', (0, 186, -206)), ('laco', 'tronco', (0, 166, -222))): m.osso(n_, pai, p(*c))
def osso(parte, nome, q): a, Y, z = q; return 'cabeca' if parte == 'cabeca' else osso_perna(nome, Y, z, H) or ('quadril' if z < -110 else 'tronco')
def cara_(t):
    a, Y, z = abs(t.x) / K, A.chao - t.y / K, t.z / K; pele_(t); b = t.eh('boca') | (np.hypot(a / 37, (Y - 202) / 41) < 1) & (z > 150); t.cor(BO, b); t.cor(LG, b & (np.hypot(a / 30, (Y - 238) / 25) < 1)); return t.img
FO = dict(manta=u1('tronco', telha_((.60, .30, .045, 7), 14, .93), 1.7), forro=u1('tronco', forro_, .4), vime=u1('tronco', our_, .6), chifre=u1('cabeca', chifre_, .8), franja=(['cabeca', 'franja'], (.5,), mecha_, .9), barba=(['cabeca', 'barba'], (.5,), palha_(0, .02, bicos=11), .9), juba=u1('tronco', palha_(0, .42, bicos=13), .8), rabo=(['quadril', 'rabo'], (.3,), mecha_, .8), lacof=u1('braco', verm_, .7), lacofn=u1('braco', verm_, .7), lacot=u1('coxa', verm_, .7), lacotn=u1('coxa', verm_, .7), lacor=u1('laco', verm_, .8), lacorn=u1('laco', verm_, .8), **patas())
PL = A.monta(m, cc.TRI, osso, dict(cabeca=(cara_, 1.7), corpo=(miolo_, .5)), FO)
anima_quadrupede(m, 20, nuca=.4, queda='barriga', marcha='trote', mexe={'franja': (2, 0, 2), 'barba': (2.5, 0, 2), 'rabo': (5, 0, 8), 'laco': (4, 0, 4)}, cenas=dict(ataque=chifrada(1.)), tempos=dict(espera=2.4, andar=.8, ataque=1.2))
rv.separa_forro(m); rv.margem(m); pinta, MED = olhar(m, A, PL, 'cestouro', 60, 164, 25, 27, .8, um=True)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras(.0, 1.1), folga=2))
