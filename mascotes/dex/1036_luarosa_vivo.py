"""1036 Luarosa, adulta: guardia que carrega um jardim da lua dentro do nectar e abre fitas e chapeu para quem foge da chuva. Maternal. Nome e numero provisorios.
O volume mora em luarosa_corpo.py; cores, olho e movimento da familia em nectar_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from nectar_vivo import *
import luarosa_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Luarosa', (1024, 1024), 20000, min_tri=300)
m.osso('quadril', None, p(0, 330, 0)); m.osso('cabeca', 'quadril', p(0, 208, -8)); m.osso('chapeu', 'cabeca', p(0, 158, -30)); m.osso('pingo', 'quadril', p(0, 430, 14))
TT_ = [q[:3] for q in ((16, 424, 14), (44, 442, 14), (84, 459, 4), (128, 463, -14), (166, 450, -28), (193, 418, -36), (203, 374, -36), (195, 330, -26), (174, 298, -12), (152, 283, -2), (138, 278, 3))]
EL = corrente(m, A, 'f', 'chapeu', mc.R_, (.10, .26, .42, .58, .74), 'chapeu', 'quadril'); ET = corrente(m, A, 't', 'quadril', TT_, (.02, .28, .52, .74)); EA = corrente(m, A, 'a', 'cabeca', mc.C_, (.03, .45))
def pala_(t): a, Y, z = P_(A, t); w = np.degrees(np.arctan2(abs(a), z - mc.HZ)); d = abs((w / 11) % 1 - .5); t.cor(VD); t.cor(VDE, (d > .44) | (Y > 170) & (d > .2)); return t.img
def lua_(t):
    a, Y, z = P_(A, t); t.cor(LU); t.cor(c1('ecc968'), (t.v > .96) | (t.v < .04) | (np.hypot(a + 4, Y - 297) > 54.5))
    for x, y, r in ((-46, 318, 5), (-34, 330, 8.5), (-14, 341, 4), (6, 340, 7.5), (28, 337, 6), (42, 322, 4.5), (-52, 300, 3.5), (-24, 320, 3), (18, 326, 3)): d = np.hypot((a - x) / r, (Y - y) / (r * .85)); t.cor(LUE, d < 1); t.cor(c1('c98a48'), (d < 1) & (np.hypot((a - x) / r + .28, (Y - y) / (r * .85) + .28) > .92))
    return t.img
def jardim_(t): a, Y, z = P_(A, t); q = np.sin(a * .55) * 2.2 + np.sin(a * .23 + 1) * 3; t.cor(c1('5fae72')); t.cor(c1('8fd08a'), Y < 302 + q); t.cor(c1('3d8a5c'), Y > 311 + q); return t.img
def flor_(t): t.cor(c1('ff9ac8')); t.cor(c1('e0588f'), (abs((t.u * 5) % 1 - .5) > .44) & (t.v < .6)); t.cor(c1('fff0a0'), t.v > .68); return t.img
def coracao_(t): t.cor(CR); t.cor(CRE, (t.v > .55) | (t.n[..., 1] < -.5)); return t.img
FO = dict(pet=u1('chapeu', petala_, .8), petm=u1('chapeu', petala_, .8), petl=u1('chapeu', petala_, .8), cuia=u1('chapeu', pala_, .9), haste=u1('chapeu', ouro_, .5), hastel=u1('chapeu', ouro_, .5), bola=u1('chapeu', ouro_, .9), bolal=u1('chapeu', ouro_, .9), franja=u1('cabeca', petala_, .8), gola=u1('cabeca', petala_, .7), golam=u1('cabeca', petala_, .7), barba=u1('cabeca', nuvem_, .8), barbam=u1('cabeca', nuvem_, .8), antena=(('a1', 'a2'), (.4,), fita_(.02, .40), .8), nuvem=u1('quadril', nuvem_, .7), coracao=u1('quadril', coracao_, .8), fundo=u1('quadril', liso(CRE, CRF, -.6), .5), pingo=u1('pingo', liso(VI, VIE, -.5, BCO, .95), 1.),
    tent=(('t1', 't2', 't3'), (.3, .6), tent_, .8), fita=(('chapeu', 'f1', 'f2'), (.3, .6), fita_(.86, 1.), .8), lua=u1('quadril', lua_, 2.2), jardim=u1('quadril', jardim_, 2.), tronco=u1('quadril', liso(TRN, c1('6b4024'), -.2), .8), copa=u1('quadril', liso(c1('8fdcb4'), c1('56aa86'), -.15, c1('d4f7e2'), .93), .9), flor=u1('quadril', flor_, 1.3), vidro=u1('quadril', vidro_(A, mc.VID, lambda g: 232 + 6 * np.cos(np.radians(g * 6)), [(-58, 262, 8, 24, -26), (-62, 314, 5, 13, -8), (56, 330, 5, 15, 8)], (), .8), 1.3))
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca', dict(rosto=(lambda t: (t.cor(PRE), t.cor(CRE, P_(A, t)[2] < -14), t.img)[-1], 1.)), FO); cadeia(m, 'chapeu', EL); cadeia(m, 't1', ET); cadeia(m, 'a1', EA)
nm = [o[0] for o in m.ossos]
for q in m.pecas:                                                          # cadeia() pega tudo que nasce no chapeu: so a fita fica com os ossos dela
    if q.get('osso') == 'chapeu' and 'carta' in q and q['pinta'] is not FO['fita'][2]: q['J'] = np.full_like(q['J'], nm.index('chapeu')); q['W'] = np.zeros_like(q['W']); q['W'][..., 0] = 1
M = Flor(m, .24, {'f': 5, 't': 4, 'a': 2}); F = lambda x=0, y=0, z=0, q=.0, de=0: M.c('f', x, y, z, q, de); TE = lambda x=0, y=0, z=0, q=.15: M.c('t', x, y, z, q); N = lambda x=0, z=0: M.c('a', x, 0, z, .5); CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; CH = lambda x=0, y=0, z=0: {'chapeu': (x, y, z)}
def golpe(Z):                                                              # recolhe fitas e tentaculos, abaixa o chapeu e abre tudo de uma vez
    arma = {**M.no, 'salto': .20, 'pos': (0, 0, -.28), 'quadril': (-10, 0, 0), **CB(9), **CH(8), **F(0, 0, -4), **TE(-4, -10, -7)}; bate = {**M.no, 'salto': .34, 'pos': (0, 0, .42), 'quadril': (15, 0, 0), **CB(-12), **CH(-12), **F(-3, -3, 6), **TE(-8, -14, 12)}
    return cena((0, Z), (.30, arma), (.43, {**arma, 'salto': .17, **CB(11), **F(0, 0, -5)}), (.56, bate, 'bate'), (.67, {**bate, 'pos': (0, 0, .34), 'quadril': (7, 0, 0), **F(-1, -1, 3), **TE(-4, -8, 6)}), (.85, {**M.no, 'salto': .23, 'pos': (0, 0, .08), 'quadril': (-3, 0, 0), **CH(3), **TE(2, 2, -3)}), (1, Z))
M.clipes(dict(espera=3.6, andar=1.6, ataque=1.7, dano=1.05, vitoria=2.1, queda=2.5), golpe, lambda t, f: {**CH(1.2 * f * S(t, 1, -.15), 0, 1. * f * S(t, 1, 0)), 'pingo': (2 * f * S(t, 1, -.2), 0, 2.5 * f * S(t, 1, -.1)), **D_('pingo', 0, -.012 * f * max(0, S(t, 1, -.3)), 0)}, voa={**F(2, 0, 0), **TE(6, 0, 0), **N(-6), 'pingo': (10, 0, 0)}, dor={**F(-3, 0, 3), **TE(-7, 0, 8), **N(-10, 6), **CH(-6), 'pingo': (-12, 0, 0)}, festa=lambda t, h: {**F(0, 0, 4 * h), **TE(0, 0, 9 * h), **N(-6 * h, 8 * h), **CH(-4 * h)}, murcha={**CB(9, 0, 5), **CH(8, 0, 4), 'quadril': (4, 0, 5), **F(0, 0, -1.5), **TE(0, 0, 2), **N(10, -5)}, gira=360, inclina=9)
# natural: fecha fitas e tentaculos em volta de quem se abriga, balanca de leve como quem nina e abre de novo. reacao (chuva): inclina o chapeu para cobrir quem esta na frente
colo = {'salto': -.07, 'quadril': (6, 0, 0), **CB(11), **CH(5), **F(-3, -7, -3), **TE(-6, -19, -5, .1), **N(4, -4)}
M.gesto('natural', 120, (14, {'salto': .04, **CB(-4), **CH(-3), **F(0, 0, 3), **TE(0, 0, 6)}), (36, colo), (50, {**colo, 'quadril': (6, 0, 4), **CB(12, 0, 4)}), (64, {**colo, 'quadril': (6, 0, -4), **CB(12, 0, -4)}), (78, {**colo, 'quadril': (6, 0, 3), **CB(12, 0, 3)}), (98, {'salto': .05, **CB(-3), **CH(-2), **F(0, 0, 3.5), **TE(0, 3, 7)}), (110, {**CB(1), **TE(0, 0, -2)}))
cobre = {'salto': .05, 'pos': (0, 0, .12), 'quadril': (9, 0, 0), **CB(8), **CH(12), **F(-3, -3, 2), **TE(-5, -10, 5)}
M.gesto('reacao', 60, (6, {**CB(-6, 8), **CH(-4)}), (20, cobre), (30, {**cobre, **CB(9, 0, 3)}), (42, {**cobre, **CB(7, 0, -3)}), (52, {**CB(-1), **CH(-2), **TE(1, 0, -2)}))
OC, NO = plano_o(A, PL['rosto'], 18.5, 180, 9, 7); rv.separa_forro(m); rv.margem(m); pinta, MED = olho_p(m, 'luarosa', 'cabeca', OC, uni(NO * [.9, .5, 1]), 10.5 * K, 8.5 * K, -4, cor='ffcf34', arco=True, sobe=.004)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p(0., fecha=True), folga=2))
