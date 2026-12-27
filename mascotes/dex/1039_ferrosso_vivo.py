"""1039 Ferrosso, jovem: minerador de juntas soltas, seguras pelo ima de ouro da testa; arrasta o minerio da parede com ele. Trabalhador. Nome e numero provisorios.
O volume mora em ferrosso_corpo.py; cores, olho e movimento da familia em rocha_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from rocha_vivo import *
import ferrosso_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Ferrosso', (1024, 1024), 20000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 150, -70), 0), ('cabeca', 'quadril', (0, 140, -40), 0), ('fork', 'cabeca', (0, 120, 160), 0), ('lombo', 'quadril', (0, 110, -92), 0), ('coxaa', 'quadril', (112, 196, -72), 1), ('aa1', 'coxaa', (156, 226, -6), 1), ('aa2', 'aa1', (183, 296, 88), 1), ('pea', 'aa2', (189, 380, 150), 1), ('coxab', 'lombo', (70, 160, -190), 1), ('bb1', 'coxab', (84, 244, -184), 1), ('bb2', 'bb1', (92, 320, -205), 1), ('peb', 'bb2', (106, 410, -292), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
FO = dict(ima=u1('fork', barra_((OR_, ORC, ORE, ORE, ORE, ORE, ORE, ORC), ()), 1.1), anela=u1('coxaa', menta_, .7), anelb=u1('aa1', menta_, .8), aneld=u1('lombo', menta_, .8), anele=u1('coxab', menta_, .7), anelf=u1('coxab', menta_, .7), anelg=u1('bb1', menta_, .7)); A.monta(m, mc.TRI, None, {}, FO)
pedras(m, A, dict(corpo='cabeca', ombro='coxaa', bracoa='aa1', golaa='aa2', golab='aa2', punho='pea', dedo='pea', lombo='lombo', escudo='lombo', coxa='coxab', canela='bb1', casco='bb2', tornoz='bb2', pe='peb'), dict(corpo=lambda i: NOITE if i < 2 else PEDRA), fio=1.2)
M = Rocha(m, ['a_E', 'a_D', 'b_E', 'b_D'], {'a_E': 0, 'b_D': .10, 'a_D': .5, 'b_E': .60}, .42, lambda t, f: {'lombo': (1.4 * f * S(t, 1, -.12), 1.6 * f * S(t, 1, -.05), 0), 'fork': (.8 * f * S(t, 1, -.1), 0, .5 * f * S(t, 1, .1))}); M.estica('a', ('aa1', 'aa2'), [.25, .62]); M.estica('b', ('bb1', 'bb2'), [.33, .66])
CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}; LB = lambda x=0, y=0: {'lombo': (x, y, 0)}
def golpe(Z):                                                              # ergue o punho direito e crava na frente, com o corpo atras
    arma = {**M.no, 'pos': (-.06, .02, -.22), **M.pe('a_D', -.05, .62, -.10, -24), **Q(-7, -13, -4), **CB(-6, 8), **FK(-4), **LB(-5, 6)}; bate = {**M.no, 'pos': (.02, -.14, .26), **M.pe('a_D', .14, 0, .62, 0), **Q(8, 12, 3), **CB(4, -8), **FK(6), **LB(6, -6)}
    return cena((0, Z), (.12, {**M.no, 'pos': (-.05, -.04, -.10), **M.pe('a_D', 0, .06, 0), **Q(-2, -5)}), (.34, arma), (.44, {**arma, **M.pe('a_D', -.05, .66, -.14, -27)}), (.56, bate, 'bate'), (.66, {**bate, 'pos': (.02, -.17, .22), **CB(7, -8)}), (.80, {**M.no, 'pos': (0, -.02, .10), **M.pe('a_D', .06, .16, .28, -8), **Q(1, 3)}), (.92, {**M.no, **M.pe('a_D', 0, 0, .02), 'pos': (0, -.06, .02)}), (1, Z))
M.clipes(dict(espera=3.0, andar=1.25, ataque=1.5, dano=.95, vitoria=1.7, queda=2.2), golpe, .62, vit=lambda t, h, g: {**CB(-8 * h), **FK(-4 * h), **LB(-6 * h)}, fim={**CB(9, 6, 2), 'quadril': (3, 0, 4), **FK(5), **LB(-6)}, dor={**FK(-6, 0, 5), **LB(9)})
# natural: aponta o ima para o chao, finca os punhos e puxa o minerio em tres trancos. reacao (vibracao na rocha): congela, ergue a testa e fareja com o ima
puxa = lambda z, x: {**M.pe('a_E', 0, 0, .14), **M.pe('a_D', 0, 0, .10), 'pos': (0, -.13, z), **Q(6), **CB(x), **FK(5), **LB(-5)}
M.gesto('natural', 108, (10, {**M.pe('a_E', 0, .14, .10, -8), **Q(-1, 3), **CB(-3)}), (18, {**M.pe('a_E', 0, 0, .14), 'pos': (0, -.04, .02)}, 'cai'), (27, {**M.pe('a_E', 0, 0, .14), **M.pe('a_D', 0, .13, .07, -8), **Q(0, -3)}), (34, {**M.pe('a_E', 0, 0, .14), **M.pe('a_D', 0, 0, .10), 'pos': (0, -.06, .06), **CB(4)}, 'cai'), (45, puxa(.12, 12)), (53, puxa(-.02, 7), 'bate'), (60, puxa(.06, 11)), (68, puxa(-.10, 5), 'bate'), (76, puxa(-.03, 9)), (86, {**puxa(-.20, -9), 'pos': (0, -.03, -.20), **LB(4)}, 'bate'), (99, {**M.pe('a_E', 0, .05, .03), 'pos': (0, .01, -.03), **CB(-2)}))
fareja = lambda y, z=0.: {'pos': (0, .07, -.04), **Q(-5, y * .3), **CB(-10, y), **FK(-3, 0, z), **LB(-4)}
M.gesto('reacao', 60, (5, {'pos': (0, -.09, 0), **CB(4), **FK(4)}, 'bate'), (15, fareja(0)), (24, fareja(12, 3)), (30, fareja(12, -3)), (39, fareja(-12, 3)), (45, fareja(-12, -3)), (53, {'pos': (0, -.02, 0), **CB(1, -3)}))
n = uni(V(*mc.ON)); z = lambda a, Y: mc.OP[2] - ((a - mc.OP[0]) * n[0] + (Y - mc.OP[1]) * n[1]) / n[2]; rv.separa_forro(m); rv.margem(m); pinta, MED = olho_r(m, A, 'ferrosso', 'cabeca', (62, 196, z(62, 196)), n, 32, 28, 8, foco=(-.15, 0), zoom=1.4, pup=(.24, .44), sobe=.005)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_r(.95, 2.2, .42), folga=2))
