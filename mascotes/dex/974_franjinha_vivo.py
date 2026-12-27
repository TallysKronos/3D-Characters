"""974 Franjinha, crianca: espirito que flutua com um casco de cogumelo aberto em gomos atras da cabeca, gola e saia de petalas creme, cauda roxa em S e dois cogumelos-guarda-chuva que a rodeiam. Numero provisorio.
O volume mora em franjinha_corpo.py; cores da familia em bolor_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from bolor_vivo import *
import franjinha_corpo as fc
A = fc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Franjinha', (1024, 1024), 15000, min_tri=300)
for n_, pai, c in (('quadril', None, (0, 330, -4)), ('cabeca', 'quadril', (0, 296, -4)), ('casco', 'cabeca', (0, 270, -50)), ('cauda1', 'quadril', (0, 380, 0)), ('cauda2', 'cauda1', (-6, 462, -4)), ('roda', 'quadril', (0, 250, 0)), ('cogua', 'roda', (-79, 66, -12)), ('cogub', 'roda', (-207, 300, 104))): m.osso(n_, pai, p(*c))
m.osso('petala', 'quadril', p(40, 310, 0), True); m.osso('folha', 'quadril', p(38, 335, -4), True)
for i, f in enumerate(A.F):                                                # as folhas do eixo vao com o corpo
    if f[0] in ('petala', 'folha', 'gola') and not f[2]: A.F[i] = (f[0] + 'c', *f[1:])
MF = [(.03, .30, .030, .10), (.12, .42, .022, .07), (.20, .30, .026, .07), (.30, .50, .030, .08), (.45, .36, .024, .07), (.56, .52, .030, .08), (.70, .34, .026, .08), (.80, .48, .026, .07), (.92, .36, .028, .08), (.96, .56, .020, .06), (.08, .72, .030, .06), (.38, .70, .030, .06), (.64, .76, .034, .06), (.86, .72, .030, .05)]
lobo = lambda u: abs(np.cos(4.5 * 2 * np.pi * u)) ** .7
def casco_(t): copa_([], 2.)(t); t.cor(CRE, (lobo(t.u) < .30) & (t.v > .12) & (t.v < .86)); manchas(t, MF); return t.img
def dentro_(t):
    u = t.u if True else 0; b = .12 + .13 * (1 - lobo(u)) + .06 * np.clip(np.cos(2 * np.pi * u), 0, 1); t.cor(VDC); t.cor(VD, (lobo(u) < .42) | (t.v > .72)); t.cor(CRE, t.v < b + .025); t.cor(CR, t.v < b); return t.img
def cauda_(t): x = np.sin(2 * np.pi * (t.u + .10 + .25 * t.v)); t.cor(NV); t.cor(RXE, abs(x - .1) < .62); t.cor(RX, abs(x - .1) < .40); return t.img
r_ = rasgo(1.2); FO = dict(casco=u1('casco', casco_, 1.4), dentro=u1('casco', dentro_, 1.5), gola=u1('cabeca', r_, 1.), golac=u1('cabeca', r_, 1.), petala=(['quadril', 'petala'], (.30,), r_, 1.), petalac=u1('quadril', r_, 1.), folha=(['quadril', 'folha'], (.30,), folha_(ME, VD), .9), folhac=u1('quadril', folha_(ME, VD), .9), cauda=(['quadril', 'cauda1', 'cauda2'], (.30, .68), cauda_, 1.1), **cogu_fo('a', 'cogua', .9, pe='roda'), **cogu_fo('b', 'cogub', .9, pe='roda'))
PL = A.monta(m, fc.TRI, lambda parte, nome, q: 'cabeca' if nome == 'cabeca' or q[1] < 300 else 'quadril', dict(cabeca=(pele_(NV, NVE), 1.8)), FO)
def gira(Z):
    H = Z['salto']; arma = {'quadril': (-14, 0, 0), 'pos': (0, 0, -.08), 'salto': H + .10, 'casco': (-8, 0, 0), 'roda': (0, -50, 0), 'cogua': (-10, 0, 0), 'cogub': (-10, 0, 0), **par('petala', -8, 0, 14), 'cauda1': (-14, 0, 0)}
    bate = {'quadril': (8, 0, 0), 'cabeca': (-6, 0, 0), 'pos': (0, 0, .16), 'salto': H + .02, 'casco': (2, 0, 0), 'roda': (0, 180, 0), 'cogua': (18, 0, 0), 'cogub': (18, 0, 0), **par('petala', 10, 0, -6), 'cauda1': (22, 0, 0), 'cauda2': (18, 0, 0)}
    return cena((0, Z), (.24, arma), (.34, {**arma, 'salto': H + .13}), (.48, bate, 'bate'), (.64, {**bate, 'roda': (0, 300, 0), 'salto': H + .05}), (.86, {**Z, 'roda': (0, 352, 0)}), (1, {**Z, 'roda': (0, 360, 0)}))
anima_voa(m, .14, 0, 1, golpe='giro', queda='costas', giro=1., deita={'quadril': (-46, 0, 18), 'cabeca': (14, 0, 8), 'casco': (-6, 0, 0), 'cauda1': (34, 0, 10), 'cauda2': (24, 0, 0), 'cogua': (0, 0, 30), 'cogub': (0, 0, 34)}, cenas=dict(ataque=gira), mexe={'casco': (2, 0, 2), 'petala_E': (3, 0, 5), 'petala_D': (3, 0, -5), 'folha_E': (4, 0, 6), 'folha_D': (4, 0, -6), 'cauda1': (4, 0, 5), 'cauda2': (6, 0, 9), 'roda': (0, 9, 0), 'cogua': (4, 0, 5), 'cogub': (5, 0, 6)}, tempos=dict(espera=2.8, andar=1.2, ataque=1.4, vitoria=1.7))
rv.separa_forro(m); rv.margem(m); pinta, MED = olhos(m, A, PL, 'cabeca', 'franjinha', 23, 252, 14.5, 9, 24, 12, .0030, .5, oval=True, **AMAR)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_(), folga=2))
