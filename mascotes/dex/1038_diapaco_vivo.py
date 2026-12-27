"""1038 Diapaco, crianca: tatu de pedra que marra com a ferradura de ouro e gosta do barulho que ela faz. Teimoso. Nome e numero provisorios.
O volume mora em diapaco_corpo.py; cores, olho e movimento da familia em rocha_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from rocha_vivo import *
import diapaco_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Diapaco', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 330, -10), 0), ('cabeca', 'quadril', (0, 330, 70), 0), ('fork', 'cabeca', (0, 280, 150), 0), ('cauda', 'quadril', (0, 292, -138), 0), ('coxaa', 'quadril', (94, 366, 78), 1), ('pea', 'coxaa', (118, 440, 92), 1), ('coxab', 'quadril', (88, 366, -92), 1), ('peb', 'coxab', (112, 440, -114), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
FO = dict(testa=u1('cabeca', viga_, 1.), fork=u1('fork', ouro_f, 1.2), forkc=u1('fork', ouro_c, 1.)); A.monta(m, mc.TRI, None, {}, FO)
pedras(m, A, dict(casco='quadril', cara='cabeca', pataa='pea', patab='peb', juntaa='coxaa', juntab='coxab', cauda='cauda'), dict(cara=NOITE))
M = Rocha(m, ['a_E', 'a_D', 'b_E', 'b_D'], {'a_E': 0, 'b_D': .10, 'a_D': .5, 'b_E': .60}, .15, lambda t, f: {'cauda': (2 * f * S(t, 1, -.15), 3 * f * S(t, 1, -.1), 0), 'fork': (.5 * f * S(t, 1, -.1), 0, .7 * f * S(t, 1, .1))}); CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; CD = lambda x=0, y=0: {'cauda': (x, y, 0)}; Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}
def golpe(Z):                                                              # recua, abaixa a ferradura e marra; o ouro fica zumbindo
    arma = {**M.no, 'pos': (0, -.035, -.17), **Q(-7), **CB(9), **FK(5), **CD(-8)}; bate = {**M.no, **M.pe('a_E', 0, 0, .10), **M.pe('a_D', 0, 0, .10), 'pos': (0, -.015, .27), **Q(8), **CB(12), **FK(6), **CD(14)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'pos': (0, -.042, -.19)}), (.51, bate, 'bate'), (.57, {**bate, 'pos': (0, -.02, .24), **FK(2, 0, 6)}), (.62, {**bate, 'pos': (0, -.02, .22), **FK(2, 0, -6)}), (.67, {**bate, 'pos': (0, -.02, .20), **Q(4), **CB(5), **FK(1, 0, 5)}), (.73, {**M.no, 'pos': (0, -.02, .15), **CB(2), **FK(0, 0, -4)}), (.80, {**M.no, 'pos': (0, -.02, .10), **FK(0, 0, 3)}), (1, Z))
M.clipes(dict(espera=2.6, andar=.85, ataque=1.25, dano=.85, vitoria=1.3, queda=1.8), golpe, .22, vit=lambda t, h, g: {**CB(-9 * h), **FK(0, 0, 4 * S(t, 3)), **CD(12 * h)}, fim={**CB(5, 0, 0), 'quadril': (2, 0, 3), **FK(4, 0, 2), **CD(-9)}, dor={**FK(-6, 0, 6), **CD(16)})
# natural: bate a pata, abaixa a ferradura e faz o ouro cantar. reacao (outro diapasao toca longe): estaca, vira a cabeca e responde
canta = lambda z: {'pos': (0, -.03, .05), **Q(3), **CB(6), **FK(3, 0, z), **CD(6)}
M.gesto('natural', 84, (8, {**M.pe('a_E', .01, .085, .03, -10), **Q(-2, 0, -2), **CB(-3, 6)}), (13, {**M.pe('a_E', .01, 0, .03), 'pos': (0, -.02, 0), **CB(3, 4)}, 'cai'), (19, {**M.pe('a_E', .01, .07, .03, -8), **Q(-2, 0, -2), **CB(-2, 4)}), (24, {**M.pe('a_E', .01, 0, .03), 'pos': (0, -.02, 0), **CB(4, 2)}, 'cai'), (34, canta(0)), (38, canta(6)), (42, canta(-6)), (46, canta(5.5)), (50, canta(-5)), (54, canta(4)), (58, canta(-3)), (62, canta(2)), (72, {'pos': (0, .015, 0), **Q(-2), **CB(-8), **CD(-6)}))
ouve = lambda z, y=-16: {'pos': (0, .02, -.03), **Q(-4, y * .35, 0), **CB(-6, y), **FK(-2, 0, z), **CD(10, 8)}
M.gesto('reacao', 48, (4, {'pos': (0, -.03, 0), **CB(4)}, 'bate'), (11, ouve(0), 'bate'), (17, ouve(0, -18)), (21, ouve(5, -18)), (25, ouve(-5, -18)), (29, ouve(4, -17)), (33, ouve(-3, -15)), (41, {**CB(2, -4), **CD(-4)}))
z, n = mc.CARA.z(44, 336); rv.separa_forro(m); rv.margem(m); pinta, MED = olho_r(m, A, 'diapaco', 'cabeca', (44, 334, mc.CARA.z(44, 334)[0]), n, 21, 25, 14, foco=(-.20, 0), zoom=1.35, pup=(.27, .50), sobe=.003)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_r(.95, 2.1, .44), folga=2))
