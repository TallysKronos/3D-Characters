"""977 Fardinho, bebe: um fardo de palha com quatro casquinhos; a franja tapa um olho, faixa vermelha em V e um rabinho de palha amarrado com laco. Nome e numero provisorios.
O volume mora em fardinho_corpo.py; cores da familia em palha_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from palha_vivo import *
import fardinho_corpo as fc
A = fc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Fardinho', (1024, 1024), 15000, min_tri=300)
for n_, pai, c in (('quadril', None, (0, 400, 0)), ('cabeca', 'quadril', (0, 330, 0)), ('tufo', 'cabeca', (126, 112, -66)), ('saia', 'quadril', (0, 330, 0))): m.osso(n_, pai, p(*c))
m.osso('mao', 'quadril', p(92, 380, 104), True); m.osso('pe', 'quadril', p(92, 380, -84), True)
def cuia_(t):
    g = 1 - abs(2 * t.u - 1); y = .56 - .27 * np.minimum(g / .5, 1); t.cor(CR); t.cor(CRE, (serra(t.u * 5 + .5) < .03) & (t.v > .62) | (t.n[..., 1] < -.6)); t.cor(VE, abs(t.v - y) < .048); return t.img
FO = dict(cuia=u1('cabeca', cuia_, 1.6), meio=u1('saia', palha_(0, .34, bicos=6), .9), baixo=u1('quadril', palha_(0, .40, bicos=6), .8), barba=u1('cabeca', palha_(0, .10, bicos=9), 1.), casco=u1('mao', casco_, .9), cascot=u1('pe', casco_, .9), laco=u1('tufo', verm_, .9), lacon=u1('tufo', verm_, .9), tufo=u1('tufo', mecha_, .9))
PL = A.monta(m, fc.TRI, lambda parte, nome, q: 'cabeca', dict(cabeca=(pele_, 1.)), FO)
def rola_(Z):                                                             # encolhe, salta e bate de cabeca com o fardo todo
    arma = {'quadril': (-10, 0, 0), 'pos': (0, 0, -.10), 'cabeca': (-8, 0, 0), 'tufo': (-14, 0, 0), 'saia': (3, 0, 0)}; bate = {'quadril': (12, 0, 0), 'pos': (0, 0, .20), 'salto': .06, 'cabeca': (6, 0, 0), 'tufo': (30, 0, 0), 'saia': (-5, 0, 0), **par('mao', -24), **par('pe', 26)}
    return cena((0, Z), (.24, arma), (.36, {**arma, 'quadril': (-13, 0, 0)}), (.47, bate, 'bate'), (.58, {**bate, 'salto': 0, 'quadril': (5, 8, 5), 'tufo': (-10, 0, 14)}), (.70, {'quadril': (2, -8, -5), 'pos': (0, 0, .08), 'tufo': (8, 0, -12)}), (1, Z))
def anda(Z):
    def f(t): a = np.sin(2 * np.pi * t); h = abs(a) ** .8; return {'salto': .035 * h, 'quadril': (3 * np.cos(4 * np.pi * t), 5 * a, 5 * a), 'cabeca': (2 * h, 0, -3 * a), 'tufo': (10 * np.cos(4 * np.pi * t), 0, -12 * a), 'saia': (0, -3 * a, -3 * a), 'mao_E': (-26 * a, 0, 0), 'mao_D': (26 * a, 0, 0), 'pe_E': (26 * a, 0, 0), 'pe_D': (-26 * a, 0, 0)}
    return f
anima_voa(m, .0, 0, 1, golpe='mergulho', queda='frente', giro=1., deita={'quadril': (0, 0, 30), 'cabeca': (6, 0, 8), 'tufo': (12, 0, 34), 'mao_E': (-20, 0, 0), 'pe_E': (18, 0, 0), 'mao_D': (-10, 0, 0), 'pe_D': (10, 0, 0)}, cenas=dict(andar=anda, ataque=rola_), mexe={'cabeca': (1.6, 0, 1.4), 'tufo': (5, 0, 7), 'saia': (0, 2, 1.5)}, tempos=dict(espera=2.4, andar=.8, ataque=1.1, vitoria=1.2))
rv.separa_forro(m); rv.margem(m); pinta, MED = olhar(m, A, PL, 'fardinho', 49, 278, 34, 42, .9, um=True)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras(.0, 1.15), folga=2))
