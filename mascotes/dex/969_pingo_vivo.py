"""969 Pingo, bebe: gota de chorume roxa e brilhante com mascara preta, no de corda vermelha de tres lacos no alto e dois bracos de corda com conta e borla. Flutua. Numero provisorio.
O volume mora em pingo_corpo.py; cores, olho e golpes da familia em chorume_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from chorume_vivo import *
import pingo_corpo as pc
A = pc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); RX, RXE, BRI = map(c1, ('60387e', '3a2254', 'd49cdc'))
m = Mascote('Pingo', (1024, 1024), 15000, min_tri=300)
for n_, pai, c in (('quadril', None, (0, 340, 0)), ('cabeca', 'quadril', (0, 330, 0)), ('laco1', 'cabeca', (0, 226, -4)), ('laco2', 'laco1', (0, 150, -34))): m.osso(n_, pai, p(*c))
m.osso('braco', 'laco1', p(92, 232, -2), True); m.osso('borla', 'braco', p(155, 306, -12), True)
def gota_(t):
    a, Y, z = abs(t.x) / K, A.chao - t.y / K, t.z / K; t.cor(RX); t.cor(RXE, (Y > 384 + .10 * z) | (Y > 336 - .5 * z) & (z < -20) & (a > 40)); t.cor(TI, (z > 30) & poli(a, Y, [(-1, 352), (40, 338), (79, 316), (82, 336), (72, 364), (44, 386), (18, 384), (-1, 376)])); return t.img
def brilho_(t): t.cor(BRI); return t.img
u1 = lambda o, f, d=1.: (o, (), f, d); FO = dict(corda=u1('laco1', trama(9, .035), .55), cordat=u1('laco2', trama(7, .035), .55), braco=(['laco1', 'braco', 'borla'], (.14, .86), trama(3), .6), conta=u1('borla', our, .5), borla=u1('borla', borla_, 1.), brilho=u1('cabeca', brilho_, .4))
PL = A.monta(m, pc.TRI, lambda *q: 'cabeca', dict(gota=(gota_, 2.)), FO)
def chicote(Z):
    H = Z['salto']; arma = {'quadril': (-16, 0, 0), 'pos': (0, 0, -.06), 'salto': H + .10, 'laco1': (-10, 0, 0), 'laco2': (-12, 0, 0), **par('braco', 30, 0, 46), **par('borla', 24, 0, 20)}
    bate = {'quadril': (8, 0, 0), 'pos': (0, 0, .16), 'salto': H - .02, 'laco1': (16, 0, 0), 'laco2': (18, 0, 0), **par('braco', -78, -26, 10), **par('borla', -34, 0, 0)}
    return cena((0, Z), (.24, arma), (.36, {**arma, 'salto': H + .14}), (.46, bate, 'bate'), (.56, {**bate, 'salto': H - .05, **par('borla', 20, 0, 0)}), (.70, {**bate, 'quadril': (2, 0, 0), 'salto': H + .04, **par('braco', -40, -10, 14)}), (1, Z))
anima_voa(m, .10, 0, 1, golpe='giro', queda='costas', giro=1., deita={'quadril': (-30, 0, 9), 'laco1': (-16, 0, 8), 'laco2': (-18, 0, 8), **par('braco', 20, 0, 62), **par('borla', 6, 0, 10)}, cenas=dict(ataque=chicote), mexe={'laco1': (2, 0, 2), 'laco2': (3, 0, 3), 'braco_E': (5, 0, 6), 'braco_D': (5, 0, -6), 'borla_E': (7, 0, 6), 'borla_D': (7, 0, -6)}, tempos=dict(espera=2.4, andar=1.1, ataque=1.1, vitoria=1.4))
rv.separa_forro(m); rv.margem(m); pinta, MED = olhos(m, A, PL, 'gota', 'pingo', 39, 355, 31, 17, 27, 14, .0030, .8)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_(), folga=2))
