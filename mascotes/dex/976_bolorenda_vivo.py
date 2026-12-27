"""976 Bolorenda, adulta: senhora-fungo de chapeu azul que derrete em creme e manto de tres andares de mechas pesadas, creme rasgado sobre verde, que varre o chao; das costas nascem duas arvores-cogumelo enormes que pingam lima, e uma terceira sobe do manto, de um lado so. Numero provisorio.
O volume mora em bolorenda_corpo.py; cores da familia em bolor_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from bolor_vivo import *
import bolorenda_corpo as bc
A = bc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); aYz = lambda t: (abs(t.x) / K, A.chao - t.y / K, t.z / K)
m = Mascote('Bolorenda', (1024, 1024), 15000, min_tri=300)
for n_, pai, c in (('quadril', None, (0, 310, -10)), ('tronco', 'quadril', (0, 262, 0)), ('cabeca', 'tronco', (0, 182, 8)), ('mantocog', 'quadril', (-130, 396, 40))): m.osso(n_, pai, p(*c))
for n_, pai, c in (('braco', 'tronco', (34, 210, 0)), ('ante', 'braco', (98, 221, 16)), ('mao', 'ante', (148, 198, 34)), ('mantoman', 'ante', (106, 228, 10)), ('cogua', 'tronco', (56, 226, -36)), ('ponta', 'tronco', (70, 262, -20)), ('aba', 'tronco', (84, 330, -34)), ('barra', 'quadril', (120, 400, -60)), ('franja', 'cabeca', (28, 164, 18))): m.osso(n_, pai, p(*c), True)
# mantoman = manga larga; mantocog = o cogumelo da frente: o nome 'manto' e o que libera o carinho ali (nunca no tronco)
for i, f in enumerate(A.F):
    if f[0] in ('gola', 'cabelo') and not f[2]: A.F[i] = (f[0] + 'x', *f[1:])
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'braco': return 'mao' if a > 146 else 'ante' if a > 96 else 'braco'
    if parte == 'cabeca': return 'tronco' if nome == 'pescoco' and Y > 180 else 'cabeca'
    return 'tronco' if Y < 290 else 'quadril'
def tronco_p(t): a, Y, z = aYz(t); pele_(RX, RXE)(t); g = 232 - 1.1 * a; t.cor(RXE, Y > g); t.cor(RXC, abs(Y - g) < 1.8); t.cor(VDE, (Y > 262) | (z < -4)); return t.img
FO = dict(chapeu=u1('cabeca', chapeu_, 1.5), aba=u1('cabeca', aba_, .8), cabelo=(['cabeca', 'franja'], (.45,), rasgo(.66, 1.5, .2, PAL, PALE, ME, VDC, VD), .9), cabelox=u1('cabeca', folha_(VDC, VD, ME), .8), gola=u1('tronco', rasgo(1.2), .9), golax=u1('tronco', rasgo(1.2), .9), alto=(['tronco', 'ponta'], (.45,), rasgo(.62, 2.5, .2), 1.1), meio=(['tronco', 'aba'], (.45,), rasgo(.60, 2.8, .45), 1.1), baixo=(['quadril', 'barra'], (.45,), rasgo(.60, 3., .3), 1.1), baixoc=u1('quadril', rasgo(.62, 3., .1), 1.1), frente=u1('quadril', rasgo(.64, 2.4, .1, PAL, PALE, ME), 1.), costas=u1('tronco', rasgo(.64, 2.6, .2), 1.), raiz=u1('quadril', folha_(RX, RXE, RXC), .8), manga=(['ante', 'mantoman'], (.25,), rasgo(.40, 2., .4), .9), **cogu_fo('a', 'cogua', .85), **cogu_fo('b', 'mantocog', .85))
FO['frente'] = (['tronco', 'quadril'], (.6,), *FO['frente'][2:])
PL = A.monta(m, bc.TRI, osso, dict(cabeca=(rosto_(A, 160, 167), 2.2), corpo=(tronco_p, .8), braco=(pele_(RX, RXE), 1.5)), FO)
def dossel(Z):
    H = Z['salto']; arma = {'pos': (0, 0, -.12), 'salto': H + .04, 'tronco': (-9, 0, 0), 'cabeca': (8, 0, 0), **par('braco', -6, 0, 40), **par('ante', -10, 0, 26), **par('cogua', -12, 0, -10), 'mantocog': (-10, 0, 8), **par('barra', 8, 0, 8), **par('aba', 6, 0, 10), **par('mantoman', 10)}
    bate = {'quadril': (5, 0, 0), 'pos': (0, 0, .26), 'salto': H, 'tronco': (9, 0, 0), 'cabeca': (-15, 0, 0), **par('braco', -24, -52, -4), **par('ante', -8, -22, 0), **par('mao', 26, 0, 0), **par('cogua', 26, 0, 4), 'mantocog': (22, 0, 0), **par('barra', -12, 0, 0), **par('aba', -10, 0, 2), **par('mantoman', -22)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'salto': H + .07}), (.47, bate, 'bate'), (.60, {**bate, **par('cogua', 12, 0, 6), 'mantocog': (10, 0, 6)}), (.84, {**Z, 'pos': (0, 0, .05)}), (1, Z))
anima_voa(m, .03, 0, 1, golpe='mergulho', queda='costas', giro=1., deita={'quadril': (6, 0, 0), 'tronco': (14, 0, 8), 'cabeca': (-6, 0, 12), **par('braco', 14, 0, -48), **par('ante', 0, 0, -22), **par('cogua', 8, 0, -34), 'mantocog': (14, 0, 30), **par('aba', 6), **par('barra', 6)}, cenas=dict(ataque=dossel), mexe={'tronco': (1.5, 0, .8), 'cabeca': (1.5, 2, .8), 'braco_E': (2, 0, 3), 'braco_D': (2, 0, -3), 'ante_E': (3, 0, 4), 'ante_D': (3, 0, -4), 'mantoman_E': (4, 0, 4), 'mantoman_D': (4, 0, -4), 'cogua_E': (1.6, 0, 2.4), 'cogua_D': (1.6, 0, -2.4), 'mantocog': (2.4, 0, 3), 'ponta_E': (2, 0, 3), 'ponta_D': (2, 0, -3), 'aba_E': (2.4, 0, 3), 'aba_D': (2.4, 0, -3), 'barra_E': (3, 0, 4), 'barra_D': (3, 0, -4), 'franja_E': (3, 0, 3), 'franja_D': (3, 0, -3)}, tempos=dict(espera=3.4, andar=1.7, ataque=1.7, vitoria=2.1))
rv.separa_forro(m); rv.margem(m); pinta, MED = olhos(m, A, PL, 'cabeca', 'bolorenda', 12.5, 151, 9.6, 5., 22, 12, .0036, .45, **AMAR)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_(), folga=2))
