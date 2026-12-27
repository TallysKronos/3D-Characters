"""1034 Meliris, crianca: agua-viva de petalas com duas fitas enroladas; encosta a bolha no lago de nectar so para ver os aneis. Curiosa. Nome e numero provisorios.
O volume mora em meliris_corpo.py; cores, olho e movimento da familia em nectar_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from nectar_vivo import *
import meliris_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Meliris', (1024, 1024), 15000, min_tri=300)
m.osso('quadril', None, p(0, 330, 0)); m.osso('cabeca', 'quadril', p(0, 262, 0)); EL = corrente(m, A, 'f', 'cabeca', mc.R_, (.03, .22, .42, .60, .78))
def cupula_(t):
    a, Y, z = P_(A, t); a = abs(a); t.cor(CR); t.cor(CRE, Y > 214); t.cor(CRC, (np.hypot((a - 52) / 26, (Y - 124) / 7) < 1) & (z < 60)); w = np.degrees(np.arctan2(a, -z - 14)); e = (w / 30) % 1 - .5; y = 176 + 15 * np.sqrt(np.clip(1 - (2 * e) ** 2, 0, 1)); t.cor(CRE, (z < 0) & (Y > y - 1)); t.cor(CRF, (z < 0) & (abs(Y - y) < 1.5)); v = (np.hypot(a / 77, (np.minimum(Y, 197) - 197) / 70) < 1) & (Y < 212) & (z > 20); t.cor(PRE, v); return t.img
B_ = [(33, 319, 13), (46, 343, 7), (31, 363, 13), (118, 322, 11), (128, 342, 7), (111, 360, 14), (212, 356, 17), (302, 330, 11)]
FO = dict(pet=u1('cabeca', petala_, .8), petm=u1('cabeca', petala_, .8), petb=u1('cabeca', petala_, .6), fita=(('f1', 'f2', 'f3'), (.3, .6), fita_(.56, .80), .9), vidro=u1('quadril', vidro_(A, mc.VID, lambda g: 284 + 26 * (.5 - .5 * np.cos(np.radians(g))) + 9 * np.cos(np.radians(g * 10)), [(-47, 324, 16, 32, -4), (-40, 372, 5, 9, -30), (-31, 393, 17, 6, 42)], B_), 1.5))
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca', dict(cupula=(cupula_, 1.8)), FO); cadeia(m, 'f1', EL)
M = Flor(m, .11, {'f': 5}); F = lambda x=0, y=0, z=0, q=.25, de=0: M.c('f', x, y, z, q, de); CB = lambda x=0, y=0, z=0, h=0.: {'cabeca': (x, y, z), **D_('cabeca', 0, h, 0)}
def golpe(Z):                                                              # abre as fitas para tras e as fecha na frente num estalo
    arma = {**M.no, 'salto': .16, 'pos': (0, 0, -.13), 'quadril': (-14, 0, 0), **CB(-5), **F(6, 13, 9)}; bate = {**M.no, 'salto': .08, 'pos': (0, 0, .20), 'quadril': (19, 0, 0), **CB(6), **F(-4, -24, -5, .12)}
    return cena((0, Z), (.30, arma), (.38, {**arma, **F(6.5, 14, 10), 'pos': (0, 0, -.14)}), (.60, bate), (.71, {**bate, 'pos': (0, 0, .15), 'quadril': (9, 0, 0), **F(-2, -15, 3, -.05)}), (.85, {**M.no, 'salto': .12, 'pos': (0, 0, .03), 'quadril': (-4, 0, 0), **F(1, 4, 2)}), (1, Z))
M.clipes(dict(espera=2.8, andar=1.1, ataque=1.4, dano=.85, vitoria=1.5, queda=1.9), golpe, voa=F(3, 7, -3), dor=F(-6, -9, 9, .3), festa=lambda t, h: {**F(-3 * h, 2 * h, 10 * h, .1)}, murcha={**CB(7, 0, 9), 'quadril': (4, 0, 9), **F(2, 3, -4.5, .1)})
# natural: desce ate o lago, encosta o fundo da bolha tres vezes e olha os aneis se abrirem. reacao (barulho): as fitas saltam para cima e ela sobe de costas
toca = lambda h, f=0: {'salto': h, 'quadril': (15, 0, 0), **CB(15, f, 0), **F(-2, 4, 5, .15)}
M.gesto('natural', 96, (10, {'salto': .04, 'quadril': (-3, 0, 0), **CB(-3), **F(0, 0, 4)}), (24, toca(-.085)), (30, toca(-.045, 8), 'bate'), (40, toca(-.092, 8)), (46, toca(-.050, -8), 'bate'), (57, toca(-.092, -8)), (63, toca(-.030), 'bate'), (76, {'salto': -.02, 'quadril': (8, 0, 0), **CB(12, 0, 7), **F(0, 2, 3)}), (87, {'salto': .03, 'quadril': (-2, 0, 0), **CB(-2), **F(0, 0, -3)}))
pula = {'salto': .15, 'pos': (0, 0, -.10), 'quadril': (-13, 0, 0), **CB(-5, 0, 0, .03), **F(-5, 0, 14, .15)}
M.gesto('reacao', 48, (4, {'salto': -.03, **CB(4, 0, 0, -.02), **F(1, 0, -4)}, 'bate'), (12, pula, 'bate'), (20, {**pula, **F(-4, 0, 11, .1), **CB(-3, 12)}), (30, {**pula, 'salto': .11, **F(-3, 0, 8, .2), **CB(-2, -10)}), (40, {'salto': .02, **F(0, 0, -3)}))
OC, NO = plano_o(A, PL['cupula'], 37.5, 165, 11, 17); rv.separa_forro(m); rv.margem(m); pinta, MED = olho_p(m, 'meliris', 'cabeca', OC, uni(NO * [.9, .6, 1]), 11 * K, 17.5 * K)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p(0.), folga=2))
