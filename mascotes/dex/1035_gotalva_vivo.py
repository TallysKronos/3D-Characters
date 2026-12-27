"""1035 Gotalva, jovem: flor suspensa que pinga nectar nas mudas do caminho, de olhos sorrindo. Serena. Nome e numero provisorios.
O volume mora em gotalva_corpo.py; cores, olho e movimento da familia em nectar_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from nectar_vivo import *
import gotalva_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Gotalva', (1024, 1024), 15000, min_tri=300)
m.osso('quadril', None, p(0, 214, -20)); m.osso('cabeca', 'quadril', p(0, 196, -20)); m.osso('gota1', 'quadril', p(0, 236, 0)); m.osso('gota2', 'gota1', p(0, 330, 0)); EL = corrente(m, A, 'f', 'cabeca', mc.R_, (.02, .20, .38, .55, .72)); EA = corrente(m, A, 'a', 'cabeca', mc.C_, (.03, .45))
def la_(t):
    a, Y, z = P_(A, t); a = abs(a); t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.30)); vinco(t, ('topo', 'miolo', 'lado', 'beico', 'trasl', 'fundol', 'queixo', 'tras'), w=2); t.cor(CRC, (np.hypot((a - 108) / 16, (Y - 168) / 9) < 1) | (np.hypot(a / 26, (Y - 170) / 11) < 1) & (z < -60)); return t.img
def franja_(t):
    x, f = np.sin(2 * np.pi * t.u), np.cos(2 * np.pi * t.u); t.cor(CR); t.cor(CRE, (t.v > .90) | (f < -.05)); t.cor(CRC, np.hypot((x - .1) / .34, (t.v - .42) / .11) < 1); t.cor(CRF, f < -.35); return t.img
FO = dict(franja=u1('cabeca', franja_, 1.), capa=u1('cabeca', petala_, .7), capam=u1('cabeca', petala_, .7), antena=(('a1', 'a2'), (.4,), antena_, .8), fita=(('f1', 'f2', 'f3'), (.3, .6), fita_(.42, .62), .9), vidro=(('gota1', 'gota2'), (.5,), vidro_(A, mc.VID, lambda g: 249 + 8 * np.cos(np.radians(g * 5)), [(-48, 272, 8, 20, -24), (-44, 300, 4, 6, -30), (-40, 385, 4, 9, -8)]), 1.7))
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca', dict(la=(la_, 1.2), rosto=(liso(PRE, PRE), 1.)), FO); cadeia(m, 'f1', EL); cadeia(m, 'a1', EA); cadeia(m, 'gota1', [(0, 'gota1'), (.42, 'gota1'), (.72, 'gota2'), (1, 'gota2')])
M = Flor(m, .16, {'f': 5, 'a': 2}); F = lambda x=0, y=0, z=0, q=.2, de=0: M.c('f', x, y, z, q, de); N = lambda x=0, z=0: M.c('a', x, 0, z, .5); CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; PG = lambda x=0, z=0, d=0.: {'gota1': (x, 0, z), 'gota2': (1.6 * x, 0, 1.6 * z), **D_('gota2', 0, -d, 0)}
def golpe(Z):                                                              # abre as fitas e gira num chicote de volta inteira
    arma = {**M.no, 'salto': .24, 'pos': (0, 0, -.16), 'quadril': (-8, -58, 0), **CB(0, -10), **F(3, -6, 7), **PG(-6)}; meio = {**M.no, 'salto': .22, 'pos': (0, 0, .08), 'quadril': (6, 120, 0), **CB(0, 12), **F(0, 7, 13, .1), **PG(0, 14)}; bate = {**M.no, 'salto': .18, 'pos': (0, 0, .24), 'quadril': (10, 300, 0), **CB(0, 14), **F(-2, 9, 12, .1), **PG(6, 16)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'quadril': (-9, -66, 0)}), (.45, {**meio, 'pos': (0, 0, -.06), 'quadril': (0, 5, 0)}, 'cai'), (.52, {**meio, 'quadril': (6, 105, 0)}, 'reto'), (.60, {**bate, 'quadril': (9, 230, 0)}, 'reto'), (.70, {**bate, 'pos': (0, 0, .22), 'quadril': (7, 335, 0)}, 'bate'), (.79, {**M.no, 'salto': .17, 'pos': (0, 0, .16), 'quadril': (2, 366, 0), **F(0, -6, 4), **PG(-3, -8)}, 'bate'), (.88, {**M.no, 'salto': .17, 'pos': (0, 0, .04), 'quadril': (0, 358, 0), **F(0, 3, -2)}), (1, Z))
M.clipes(dict(espera=3.0, andar=1.3, ataque=1.7, dano=.95, vitoria=1.7, queda=2.1), golpe, lambda t, f: PG(2 * f * S(t, 1, -.15), 2.4 * f * S(t, 1, -.05), .012 * f * max(0, S(t, 1, -.1))), voa={**F(7, 0, 0, .1), **PG(11), **N(-9)}, dor={**F(-9, 0, 9, .2), **PG(-14, 6), **N(-12, 8)}, festa=lambda t, h: {**F(0, 4 * h, 12 * h, .05), **PG(0, 0, -.03 * h), **N(-8 * h, 9 * h)}, murcha={**CB(12, 0, 6), 'quadril': (5, 0, 7), **F(1, 0, 3.5, .1), **N(14, -6), **PG(0, 0, -.12)})
# natural: segura uma gota gorda na ponta, estica e a solta sobre a flor; o corpo sobe de volta. reacao (chegada de alguem): abre as fitas em saudacao
pinga = lambda d, h: {'salto': h, 'quadril': (2, 0, 0), **CB(13), **PG(0, 0, d), **F(0, 3, 4, .1)}
M.gesto('natural', 96, (12, {'salto': .03, **CB(-4), **PG(0, 0, -.05), **F(0, 0, 3)}), (28, pinga(.03, -.05)), (44, pinga(.10, -.07)), (52, pinga(.13, -.075)), (57, {**pinga(-.07, -.01), **CB(8)}, 'bate'), (64, {**pinga(.03, .01), **CB(10)}), (74, {'salto': .02, **CB(9, 9, 4), **PG(0, 0, -.012), **F(0, 0, 2)}), (86, {**CB(1, -3), **F(0, 0, -2)}))
abre = {'salto': .06, 'quadril': (4, 0, 0), **CB(-6, 0, 0), **F(-2, 6, 13, .02), **N(-10, 8), **PG(4)}
M.gesto('reacao', 48, (5, {'salto': -.03, **CB(5), **F(1, 0, -5), **N(6)}), (16, abre), (24, {**abre, **CB(-4, 0, 7), **F(-2, 5, 10, .1)}), (33, {**abre, **CB(8, 0, 0), 'quadril': (9, 0, 0), **F(-1, 3, 7)}), (41, {**CB(0), **F(0, 0, -3), **PG(-3)}))
OC, NO = plano_o(A, PL['rosto'], 28, 168, 15, 11); rv.separa_forro(m); rv.margem(m); pinta, MED = olho_p(m, 'gotalva', 'cabeca', OC, uni(NO * [.9, .5, 1]), 16.5 * K, 13 * K, -4, cor='ffcf34', arco=True)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p(0., fecha=True), folga=2))
