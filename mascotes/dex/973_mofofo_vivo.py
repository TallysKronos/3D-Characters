"""973 Mofofo, bebe: bichinho de mofo encolhido debaixo de um chapeu de cogumelo que derrete e pinga; franja verde, rosto escuro de olhos amarelos e duas patas fofas. Numero provisorio.
O volume mora em mofofo_corpo.py; cores da familia em bolor_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from bolor_vivo import *
import mofofo_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); FR, FRE, FRC = map(c1, ('86bb52', '4f8c42', 'b4d878'))
m = Mascote('Mofofo', (1024, 1024), 15000, min_tri=300)
for n_, pai, c in (('quadril', None, (0, 440, 0)), ('cabeca', 'quadril', (0, 380, 40)), ('chapeu', 'cabeca', (0, 260, 0))): m.osso(n_, pai, p(*c))
m.osso('mao', 'quadril', p(66, 440, 130), True); G_ = [i for i, f in enumerate(A.F) if f[0] == 'gota']
for j, i in enumerate(G_): n_ = 'pingo' + 'abcde'[j]; c = A.F[i][1][1].mean(0); m.osso(n_, 'chapeu', tuple(c)); A.F[i] = ('g' + 'abcde'[j], *A.F[i][1:])
MM = [(.0, .20, .05, .05), (.075, .50, .034, .13), (.17, .28, .045, .06), (.20, .62, .030, .08), (.28, .50, .018, .04), (.33, .34, .045, .10), (.40, .68, .030, .06), (.50, .46, .050, .13), (.60, .30, .040, .06), (.64, .66, .026, .07), (.74, .46, .036, .08), (.80, .70, .024, .05), (.87, .30, .040, .06), (.905, .56, .026, .07)]
def fr_(t): x, c = np.sin(2 * np.pi * t.u), np.cos(2 * np.pi * t.u); t.cor(FR); t.cor(FRE, (x < -.5) | (c < -.1)); t.cor(FRC, (c > 0) & (abs(x - .35) < .16 * np.sin(np.pi * np.clip(t.v / .8, 0, 1)))); return t.img
FO = dict(chapeu=u1('chapeu', copa_(MM, .88), 2.), forro=u1('chapeu', aba_, .8), cabelo=u1('cabeca', fr_, 1.1), folha=u1('quadril', folha_(VDC, VD), .8), **{'g' + k: u1('pingo' + k, gota_, .8) for k in 'abcde'})
PL = A.monta(m, mc.TRI, lambda parte, nome, q: dict(corpo='quadril', rosto='cabeca', mao='mao', dedo='mao')[parte], dict(corpo=(pele_(VD, VDE), .7), rosto=(pele_(NV, NVE), 1.6), mao=(pele_(ME, MEE), .9), dedo=(pele_(ME, MEE), .9)), FO)
P_ = lambda x, z=0: {'pingo' + k: (x, 0, z) for k in 'abcde'}
def anda(Z):                                                               # pulinhos: agacha, salta, assenta
    def f(t): h = max(0, np.sin(2 * np.pi * (t - .22))) ** .8; g = max(0, -np.sin(2 * np.pi * (t - .22))) ** 2; return {'salto': .11 * h, 'quadril': (9 * h - 5 * g, 0, 0), 'cabeca': (-6 * h + 7 * g, 0, 0), 'chapeu': (-9 * h + 7 * g, 0, 0), **par('mao', -22 * h + 6 * g), **P_(14 * h - 12 * g)}
    return f
def sacode(Z):
    arma = {'quadril': (-9, 0, 0), 'cabeca': (-6, 0, 0), 'chapeu': (-17, 0, 0), **par('mao', -8), **P_(-14)}; bate = {'quadril': (9, 0, 0), 'pos': (0, 0, .12), 'salto': .05, 'cabeca': (-3, 0, 0), 'chapeu': (3, 0, 0), **par('mao', -20), **P_(38)}
    return cena((0, Z), (.24, arma), (.36, {**arma, 'chapeu': (-20, 0, 0)}), (.45, bate, 'bate'), (.56, {**bate, 'salto': 0, 'chapeu': (6, 12, 6), **P_(10, 20)}), (.68, {**bate, 'salto': 0, 'chapeu': (3, -12, -6), 'pos': (0, 0, .06), **P_(-8, -20)}), (1, Z))
anima_voa(m, .0, 0, 1, golpe='mergulho', queda='frente', giro=1., deita={'quadril': (0, 0, 26), 'cabeca': (12, 0, 8), 'chapeu': (10, 0, 10), **P_(0, -26), 'mao_E': (-10, 0, 14), 'mao_D': (-10, 0, 6)}, cenas=dict(andar=anda, ataque=sacode), extra={}, mexe={'quadril': (1, 0, 1), 'cabeca': (2, 0, 1), 'chapeu': (3, 0, 2), 'mao_E': (2, 0, 0), 'mao_D': (2, 0, 0), **{'pingo' + k: (5, 0, 5) for k in 'abcde'}}, tempos=dict(espera=2.6, andar=.7, ataque=1.1, vitoria=1.3))
rv.separa_forro(m); rv.margem(m); pinta, MED = olhos(m, A, PL, 'rosto', 'mofofo', 37, 345, 27, 23, 30, 12, .0030, .5, z1=240, oval=True, **AMAR)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_(), folga=2))
