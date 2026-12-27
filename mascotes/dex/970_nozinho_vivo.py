"""970 Nozinho (o da familia do Pingo; o 027 e outro mon), crianca: gnomo de capuz pontudo com cordas cruzadas, rosto escuro de olhos ciano, laco no peito, remendos e bracos que terminam em canhao de ouro. Numero provisorio.
O volume mora em nozinho2_corpo.py; cores, olho e golpes da familia em chorume_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from chorume_vivo import *
import nozinho2_corpo as nc
A = nc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); RX, RXE = map(c1, ('553468', '35204a'))
m = Mascote('Nozinho', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 378, 0), p(0, 344, 0), p(0, 250, 0), p(72, 272, -2), p(94, 294, 8), p(116, 320, 22), p(60, 396, 0), p(63, 426, 0), p(64, 448, 0))
for n_, pai, c in (('ponta1', 'cabeca', (-46, 78, -52)), ('ponta2', 'ponta1', (-128, 62, -132)), ('borlat', 'ponta2', (-174, 112, -174)), ('laco', 'tronco', (10, 296, 108))): m.osso(n_, pai, p(*c))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'corpo': return {'coxa': 'coxa' if Y < 425 else 'canela', 'pe': 'pe', 'braco': 'braco' if a < 90 else 'antebraco'}.get(nome) or ('quadril' if Y > 350 else 'tronco')
    if parte == 'ponta': return 'cabeca' if a < 30 else 'ponta1' if a < 120 else 'ponta2'
    return 'cabeca'
def corpo_(t):
    a, Y, z = abs(t.x) / K, A.chao - t.y / K, t.z / K; duo(RX, RXE, -.45, .6)(t); s, g = ao_longo(a, Y, z, (70, 266, -4), (118, 322, 22)); q = t.eh('braco'); remenda(t, q & (t.n[..., 1] > -.1), s - 32, (g + .02) * 250, 8, 30, 6, 6); t.cor(RXE, t.eh('pe') & (Y > 466)); return t.img
def capuz_(t): a, Y, z = abs(t.x) / K, A.chao - t.y / K, t.z / K; duo(RX, RXE, -.55, .90)(t); t.cor(TI, t.eh('vao')); return t.img
def ponta_(t):
    a, Y, z = abs(t.x) / K, A.chao - t.y / K, t.z / K; duo(RX, RXE, -.4, .7)(t); w = a - 62 - .25 * (Y - 40); f = (Y < 84) & (t.n[..., 1] > -.35); t.cor(ES, f & (abs(w) < 4.6)); q = (Y - 14) / 17 % 1; t.cor(ESE, f & (abs(w) > 3.6) & (abs(w) < 4.6)); t.cor(ES, f & (abs(w) < 13) & (abs(q - .5) < .13)); return t.img
def estopa_(t): x = abs(2 * t.u - 1); t.cor(ES); t.cor(ESE, (x > .92) | (t.v > .86) & (abs((t.u * 5 % 1) - .5) < .10) | (t.v > .97)); return t.img
def tira_(t): verm(t); t.cor(VME, (abs(np.sin(2 * np.pi * t.u)) < .10) & (t.v > .3)); return t.img
u1 = lambda o, f, d=1.: (o, (), f, d); FO = dict(cano=u1('mao', cano_(A.reb['cano'], 8, 5., True), 1.5), fundo=u1('mao', fundo_, .6), contat=u1('borlat', our, .5), borlat=u1('borlat', borla_, 1.), colar=u1('cabeca', trama(14), .8), faixa=u1('cabeca', trama(16), .8), anel=u1('cabeca', our, .5), no=u1('laco', verm, .6), alca=u1('laco', trama(3, .03), .6), tirav=u1('laco', tira_, .8), estopa=u1('laco', estopa_, 1.4), retalho=u1('quadril', retalho_, 1.3), retalhi=u1('tronco', retalho_, 1.3))
PL = A.monta(m, nc.TRI, osso, dict(corpo=(corpo_, 1.3), capuz=(capuz_, 1.1), rosto=(duo(TI, TI), .6), ponta=(ponta_, 1.5)), FO)
cs, fs = repouso(m)
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=24, pesado=.1, cenas=dict(ataque=disparo(m, (.66, -.85, .60), (.14, -.06, .98), {'ponta1': ((-10, 0, 0), (16, 0, 0)), 'borlat': ((-20, 0, 0), (26, 0, 0))}, .8)), troca=dict(vitoria=lambda f: {**dois(m, (.80, .50, .25), (.55, .80, .20)), 'ponta1': (8 * S(f, 2), 0, 0), 'borlat': (14 * S(f, 2, .1), 0, 10 * S(f, 2))}, queda=com(cede(m, cs, fs, (.86, -.45, .20), (.80, -.45, .40), -10), laco=(-52, 0, 0))), mexe={'ponta1': (2, 0, 2), 'ponta2': (3, 0, 3), 'borlat': (6, 0, 6), 'laco': (2, 0, 1)}, tempos=dict(espera=2.3, andar=.8, ataque=1.2))
rv.separa_forro(m); rv.margem(m); pinta, MED = olhos(m, A, PL, 'rosto', 'nozinho', 35, 214, 25, 15, 26, 13)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_(), folga=2))
