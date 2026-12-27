"""972 Nodechorume, adulto: brutamontes de capuz com penacho de cordas que cai como palmeira e segura membranas de morcego, bracos de canhao com tres aneis de ouro, cinto de corda, tanga de estopa rasgada, remendos e borlas pelos ombros e costas. Numero provisorio.
O volume mora em nodechorume_corpo.py; cores, olho e golpes da familia em chorume_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from chorume_vivo import *
import nodechorume_corpo as oc
A = oc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); RX, RXE, ME, MEE = map(c1, ('47305f', '2b1d42', '9a325e', '682046'))
m = Mascote('Nodechorume', (1024, 1024), 20000, min_tri=300)
bipede(m, p(0, 314, -16), p(0, 282, -12), p(0, 176, 18), p(98, 194, -14), p(146, 238, 14), p(172, 294, 66), p(56, 326, -20), p(100, 382, -8), p(115, 442, -26))
for a, b, c in (('penacho', 'cabeca', (0, 96, 46)), ('tanga', 'quadril', (0, 304, 74)), ('rabo0_', 'tronco', (0, 110, -40))): m.osso(a, b, p(*c))
for a, b, c in (('fronda', 'penacho', (10, 92, 42)), ('borlaf', 'fronda', (218, 130, -152)), ('fio', 'cabeca', (49, 194, 84)), ('manto', 'braco', (180, 176, 4)), ('mantob', 'braco', (240, 272, -36)), ('rabo', 'tronco', (56, 170, -98))): m.osso(a, b, p(*c), True)
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'corpo': return {'ombro': 'tronco' if a < 90 else 'braco', 'braco': 'braco' if Y < 228 else 'antebraco', 'coxa': 'coxa', 'canela': 'canela', 'pe': 'pe', 'dedo': 'pe'}.get(nome) or ('quadril' if Y > 290 else 'tronco')
    return 'cabeca'
def corpo_(t):
    a, Y, z = abs(t.x) / K, A.chao - t.y / K, t.z / K; duo(RX, RXE, -.48, .60)(t); f = t.n[..., 2] > .05; remenda(t, t.eh('tronco') & f, a, Y - 230, 29, 27, 10, 2.4); c = t.eh('coxa'); remenda(t, c & f, a - 88 - .1 * (Y - 350), Y - 350, 24, 21, 9, 3); remenda(t, c & (t.n[..., 2] < -.05), a - 92, Y - 350, 27, 24, 9, 3)
    s, g = ao_longo(a, Y, z, (112, 202, -12), (164, 268, 44)); remenda(t, t.eh('braco', 'ombro') & (t.n[..., 1] > 0) & (a > 96), s - 22, (g + .06) * 260, 11, 34, 9, 4); remenda(t, t.eh('canela') & (t.n[..., 2] < .5) & (t.n[..., 0] * np.sign(t.x) > .1), z + 34, Y - 420, 15, 14, 7, 2.4)
    t.cor(RXE, t.eh('tronco') & (abs(Y - 268 + a * a * .0016) < 1.3) & (t.n[..., 2] > .2) & (a < 74)); t.cor(RXE, t.eh('tronco', 'coxa') & (a < 1.6) & (Y > 318) & (t.n[..., 2] < 0)); return t.img
def capuz_(t): duo(RX, RXE, -.45, .66)(t); a, Y, z = abs(t.x) / K, A.chao - t.y / K, t.z / K; t.cor(TI, t.eh('vao') | (np.hypot(a / 47, (Y - 148) / 41) < 1) & (z > 26)); return t.img
def tanga_(t): x, y = (t.u - .5) * 58, t.v * 104; t.cor(ES); t.cor(ESE, abs(x) > 27); t.cor(RX, (t.v > .90) | (abs(y - 50) < 15) & (abs(abs(x) - abs(y - 50) * .75) < 1.9)); return t.img
u1 = lambda o, f, d=1.: (o, (), f, d); c_ = lambda n_: cano_(A.reb[n_], 12, 4.8); FO = dict(garra=u1('pe', garra_, .6), cano=u1('antebraco', c_('cano'), 1.1), cano2_=u1('antebraco', c_('cano2_'), 1.1), cano3_=u1('mao', c_('cano3_'), 1.1), fundo=u1('mao', fundo_, .5), beira=u1('cabeca', trama(10), .8), no=u1('penacho', verm, .5), cacho=u1('penacho', trama(5), .7), fronda=u1('fronda', trama(9), .7), contaf=u1('borlaf', our, .45), borlaf=u1('borlaf', borla_, .9), asa=u1('fronda', membrana(ME, MEE), .7), asa_v=u1('fronda', verm, .5), laco=u1('penacho', trama(7), .7), volta=u1('tronco', trama(11), .7), voltab=u1('braco', trama(10), .7), fio=(['cabeca', 'fio'], (.4,), trama(2), .7), contap=u1('fio', our, .45), borlap=u1('fio', borla_, .9), manto=(['tronco', 'braco', 'manto'], (.25, .85), trama(5), .7), contam=u1('manto', our, .45), borlam=u1('manto', borla_, .9), rabo=(['tronco', 'rabo'], (.55,), trama(4), .7), contar=u1('rabo', our, .45), borlar=u1('rabo', borla_, .9), cinto=u1('quadril', trama(18), .7), nob=u1('quadril', verm, .5), ponta=u1('quadril', trama(3), .7), tanga=u1('tanga', tanga_, 1.3))
q_ = [i for i, f in enumerate(A.F) if f[0] in ('manto', 'contam', 'borlam')][3:]                    # a segunda corda do ombro tem osso proprio
for i in q_: n_ = A.F[i][0]; A.F[i] = (n_ + 'b', *A.F[i][1:]); FO[n_ + 'b'] = (['tronco', 'braco', 'mantob'], (.25, .85), trama(6), .7) if n_ == 'manto' else (n_ and 'mantob', *FO[n_][1:])
for i, f in enumerate(A.F):
    if f[0] in ('rabo', 'contar', 'borlar') and not f[2]: A.F[i] = (f[0] + 'c', *f[1:]); FO[f[0] + 'c'] = (['tronco', 'rabo0_'] if f[0] == 'rabo' else 'rabo0_', *FO[f[0]][1:])
PL = A.monta(m, oc.TRI, osso, dict(corpo=(corpo_, 1.1), capuz=(capuz_, 1.1), rosto=(duo(TI, TI), .6)), FO)
cs, fs = repouso(m); mais = {'penacho': ((-10, 0, 0), (16, 0, 0)), 'tanga': ((8, 0, 0), (-14, 0, 0))}
for s_, e_ in (('_E', 1), ('_D', -1)): mais |= {'fronda' + s_: ((0, 0, 12 * e_), (0, 0, -14 * e_)), 'borlaf' + s_: ((0, 0, 14 * e_), (0, 0, -20 * e_)), 'fio' + s_: ((8, 0, 0), (-18, 0, 0))}
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=18, pesado=.8, cenas=dict(ataque=disparo(m, (.62, -.62, .72), (.08, -.06, 1.), mais, 1.1)), troca=dict(vitoria=lambda f: {**dois(m, (.86, .30, .30), (.62, .70, .30)), 'penacho': (8 * S(f, 2), 0, 0), **par('fronda', 0, 0, 10 * S(f, 2, .1))}, queda=cede(m, cs, fs, (.86, -.42, .25), (.78, -.50, .38), -14)), mexe={'penacho': (2, 0, 1), 'fronda': (2, 0, 4), 'borlaf': (5, 0, 6), 'fio': (5, 0, 3), 'manto': (4, 0, 4), 'mantob': (4, 0, 4), 'rabo': (4, 0, 4), 'rabo0_': (4, 0, 3), 'tanga': (4, 0, 2)}, tempos=dict(espera=3., andar=1.25, ataque=1.6))
rv.separa_forro(m); rv.margem(m); pinta, MED = olhos(m, A, PL, 'rosto', 'nodechorume', 20, 149, 18, 10.6, 25, 13)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_(), folga=2))
