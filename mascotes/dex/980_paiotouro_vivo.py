"""980 Paiotouro, adulto: boi-celeiro enorme. A aba do telhado desce sobre os olhos, chifres em lamina com esporao, telhado de tres andares com ziguezagues e borlas, cesto cheio de feixes de espiga e pernas de palha em camadas. Nome e numero provisorios.
O volume mora em paiotouro_corpo.py; cores da familia em palha_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from palha_vivo import *
import paiotouro_corpo as pc
A = pc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); H = (300, 342, 388)
m = Mascote('Paiotouro', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 270, -160), p(0, 250, -20), p(0, 206, 90), p(106, 250, 122), p(100, 326, 114), p(98, 416, 124), p(131, 274, -176), p(137, 342, -198), p(138, 416, -186))
for n_, pai, c in (('barba', 'cabeca', (0, 280, 210)), ('rabo', 'quadril', (0, 330, -200))): m.osso(n_, pai, p(*c))
k = -1; conta_ = False                                                      # cada borla sao duas pecas: conta e franja
for i, f in enumerate(A.F):                                                # cada borla no proprio osso, no alto dela
    if f[0] in ('borla', 'borlap', 'borlaq'):
        conta_ = not conta_; k += conta_
        if conta_: m.osso('pingo' + 'abcdefghi'[k], {'borlap': 'tronco', 'borlaq': 'braco'}.get(f[0], 'tronco'), tuple(f[1].reshape(-1, 3).mean(0)), True)
        A.F[i] = ('pg' + 'abcdefghi'[k], *f[1:])
def osso(parte, nome, q): a, Y, z = q; return 'cabeca' if parte == 'cabeca' else osso_perna(nome, Y, z, H) or ('quadril' if z < -130 else 'tronco')
FO = dict(telha3=u1('tronco', telha_((.52, .34, .050, 11), 17), 1.6), telha2=u1('tronco', telha_((.52, .34, .070, 10), 15), 1.4), telha1=u1('tronco', telha_((.52, .34, .080, 8), 11), 1.3), forro=u1('tronco', forro_, .4), aba=u1('cabeca', palha_(5, -1, bico=0), 1.), cesto=u1('tronco', feixe_, 1.5), vime=u1('tronco', our_, .6), vimea=u1('tronco', our_, .6), bola=u1('tronco', our_, .8), lacot=u1('tronco', verm_, .7), lacotn=u1('tronco', verm_, .7), chifre=u1('cabeca', lamina_, 1.), barba=(['cabeca', 'barba'], (.5,), palha_(0, .34, bicos=7), 1.), bigode=u1('cabeca', palha_(0, .02, bicos=9), 1.), juba=u1('tronco', palha_(0, .38, bicos=15), .8), peitilho=u1('tronco', palha_(0, .46, bicos=13), .8), rabo=(['quadril', 'rabo'], (.3,), mecha_, .7), **{'pg' + q: u1('pingo' + q, borla_, .6) for q in 'abcdefghi'}, **patas())
PL = A.monta(m, pc.TRI, osso, dict(cabeca=(pele_, 1.4), corpo=(miolo_, .4)), FO)
anima_quadrupede(m, 14, nuca=.25, queda='barriga', marcha='passo', mexe={'barba': (2, 0, 1.5), 'rabo': (2, 0, 3), **{'pingo' + q + s: (4, 0, 4 * e) for q in 'abcdefghi' for s, e in (('_E', 1), ('_D', -1))}}, cenas=dict(ataque=pisao), tempos=dict(espera=3.2, andar=1.4, ataque=1.6))
rv.separa_forro(m); rv.margem(m); pinta, MED = olhar(m, A, PL, 'paiotouro', 38, 237, 20, 13, .2)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras(.9, 1.1), folga=2))
