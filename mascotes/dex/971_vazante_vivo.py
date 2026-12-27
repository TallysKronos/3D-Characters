"""971 Vazante, jovem: criatura curvada de capuz com beira de corda, olhos ciano no escuro, asas de morcego com vara de ouro e borlas, X de corda nas costas, bracos compridos de canhao com dois aneis e pernas de fera com tres garras. Numero provisorio.
O volume mora em vazante_corpo.py; cores, olho e golpes da familia em chorume_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from chorume_vivo import *
import vazante_corpo as vc
A = vc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); RX, RXE, ME, MEE = map(c1, ('513170', '32204a', '94429e', '62307e'))
m = Mascote('Vazante', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 262, -46), p(0, 226, -30), p(0, 158, 26), p(72, 164, 8), p(106, 218, 42), p(126, 262, 74), p(36, 270, -42), p(51, 334, 4), p(62, 424, -40))
for a, b, c in (('asa', 'tronco', (56, 114, -8)), ('pinga', 'asa', (222, 104, -150)), ('pingb', 'asa', (161, 150, -92)), ('pingc', 'asa', (54, 36, 2)), ('fio', 'cabeca', (43, 188, 106)), ('fioq', 'tronco', (50, 208, -74))): m.osso(a, b, p(*c), True)
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'corpo': return {'ombro': 'tronco' if a < 70 else 'braco', 'braco': 'braco' if Y < 212 else 'antebraco', 'coxa': 'coxa', 'canela': 'canela', 'pe': 'pe', 'dedo': 'pe'}.get(nome) or ('quadril' if Y > 240 else 'tronco')
    return 'cabeca'
def corpo_(t):
    a, Y, z = abs(t.x) / K, A.chao - t.y / K, t.z / K; duo(RX, RXE, -.45, .62)(t); s, g = ao_longo(a, Y, z, (80, 168, 13), (138, 298, 93)); q = t.eh('braco'); faixa_(t, q, s, 80, 102, g, 9, 38); faixa_(t, q | t.eh('ombro'), s, 14, 27, g, 8, 29)
    s, g = ao_longo(a, Y, z, (34, 266, -44), (51, 332, 6)); faixa_(t, t.eh('coxa', 'tronco') & (a > 8), s, 24, 50, g, 9, 35); faixa_(t, t.eh('canela', 'pe'), Y - .30 * z, 428, 443, np.arctan2(a - 62, z + 40) / 6.283, 9, 24); return t.img
def capuz_(t): a, Y, z = abs(t.x) / K, A.chao - t.y / K, t.z / K; duo(RX, RXE, -.45, .66)(t); f = t.n[..., 1] > .2; d = abs(a - abs(z - 78) * .8); t.cor(ESE, f & (abs(z - 78) < 24) & (d < 5)); t.cor(ES, f & (abs(z - 78) < 23) & (d < 3.6)); t.cor(TI, t.eh('vao')); return t.img
u1 = lambda o, f, d=1.: (o, (), f, d); FO = dict(garra=u1('pe', garra_, .7), cano=u1('antebraco', cano_(A.reb['cano'], 10, 4.4), 1.4), cano2_=u1('mao', cano_(A.reb['cano2_'], 10, 4.4), 1.4), fundo=u1('mao', fundo_, .6), beira=u1('cabeca', trama(10), .9), volta=u1('tronco', trama(10), .8), voltab=u1('braco', trama(8), .8), xis=u1('tronco', trama(6), .8), fio=(['cabeca', 'fio'], (.4,), trama(2), .8), contap=u1('fio', our, .5), borlap=u1('fio', borla_, 1.), fioq=(['tronco', 'fioq'], (.6,), trama(2), .8), contaq=u1('fioq', our, .5), borlaq=u1('fioq', borla_, 1.), conta=u1('cabeca', our, .5), contac=u1('tronco', our, .5), contaa=u1('asa', our, .5), fioa=(['asa', 'pingc'], (.7,), verm, .6), borlaa=u1('pingc', borla_, 1.),
    asa=u1('asa', membrana(ME, MEE), .8), asa_v=u1('asa', our, .5), retalho=u1('tronco', retalho_, 1.4))
F_ = A.F; k_ = [i for i, f in enumerate(F_) if f[0] in ('contaa', 'borlaa')]                        # as duas borlas da asa tem osso proprio
for i, n_ in zip([i for i in k_ if F_[i][0] == 'contaa'][:2], ('pinga', 'pingb')): F_[i] = ('c' + n_, *F_[i][1:]); FO['c' + n_] = u1(n_, our, .5)
for i, n_ in zip([i for i in k_ if F_[i][0] == 'borlaa'][:2], ('pinga', 'pingb')): F_[i] = ('b' + n_, *F_[i][1:]); FO['b' + n_] = u1(n_, borla_, 1.)
PL = A.monta(m, vc.TRI, osso, dict(corpo=(corpo_, 1.35), capuz=(capuz_, 1.2), rosto=(duo(TI, TI), .6)), FO)
cs, fs = repouso(m)
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=24, pesado=.2, cenas=dict(ataque=disparo(m, (.60, -.62, .70), (.10, -.06, .99), {k + s: v for k, v in {'asa': ((0, 16, 26), (0, -22, -20)), 'pinga': ((0, 0, 20), (0, 0, -24)), 'pingb': ((0, 0, 20), (0, 0, -24))}.items() for s in ('_E',)} | {k + '_D': v for k, v in {'asa': ((0, -16, -26), (0, 22, 20)), 'pinga': ((0, 0, -20), (0, 0, 24)), 'pingb': ((0, 0, -20), (0, 0, 24))}.items()})), troca=dict(vitoria=lambda f: {**dois(m, (.80, .44, .35), (.55, .74, .35)), **par('asa', 0, 0, 16 * S(f, 3))}, queda=cede(m, cs, fs, (.84, -.42, .35), (.78, -.45, .45), -16)), mexe={'asa': (0, 4, 6), 'pinga': (5, 0, 6), 'pingb': (5, 0, 5), 'pingc': (5, 0, 5), 'fio': (5, 0, 3), 'fioq': (5, 0, 4)}, tempos=dict(espera=2.6, andar=.95, ataque=1.3))
rv.separa_forro(m); rv.margem(m); pinta, MED = olhos(m, A, PL, 'rosto', 'vazante', 19.5, 165, 19, 11, 26, 13)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_(), folga=2))
