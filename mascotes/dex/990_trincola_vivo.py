"""990 Trincola, crianca: sino de fechadura sobre duas pernas de pistao. O buraco da chave faz de olho: ele fecha com uma tampinha dourada. Sem boca. Numero provisorio.
O volume mora em trincola_corpo.py; cores e movimento da familia em campanula_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from campanula_vivo import *
import trincola_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Trincola', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, q in (('quadril', None, (0, 262, 0), False), ('cabeca', 'quadril', (0, 226, 0), False), ('argola', 'cabeca', (0, 82, 0), False), ('coxa', 'quadril', (90, 272, 0), True), ('canela', 'coxa', (108, 330, 0), True), ('pe', 'canela', (137, 416, 0), True)): m.osso(n_, pai, p(*c), q)
FO = dict(cupula=u1('cabeca', lata_(VC, VCE, VCL), 1.2), gola=u1('cabeca', ouro_a(A, 'gola')), argola=u1('argola', ouro_a(A, 'argola')), trinco=u1('cabeca', chapa_(A, 0, 160, 20, 128, (138, 226), 5.5), 1.3), aro=u1('quadril', ouro_a(A, 'aro')), rebite=u1('quadril', duo(ORL, ORE, -.2), .5), fundo=u1('quadril', escuro_i, .5), miolo=u1('quadril', escuro_i, .3), tampa=u1('cabeca', escuro_i, .3), joelho=u1('coxa', ouro_a(A, 'joelho', -1)), canela=u1('canela', cano_r), pe=u1('pe', ouro_a(A, 'pe', -1)), rebitep=u1('pe', duo(ORL, ORE, -.2), .5))
A.monta(m, mc.TRI, None, {}, FO); M = Maquina(m, {e: ('coxa_' + e, ['canela_' + e], 'pe_' + e, [.5]) for e in 'ED'}); no = M.no; C = lambda y=0., r=(0, 0, 0), g=0.: {'cabeca': r, '@~cabeca': desliza(0, y, 0), 'argola': (g, 0, 0)}
espera = lambda t: {**no, 'pos': (.020 * S(t), .018 * S(t, 2, .1), 0), 'quadril': (0, 3 * S(t, 1, .2), 2 * S(t)), **C(.006 * S(t, 2), (2 * S(t, 2, -.1), 4 * S(t, 1, .1), 2.5 * S(t, 1, -.1)), 5 * S(t, 1, -.2))}; Z = espera(0)
andar = lambda t: {'@E': anda(M.L, t, 1.0, .55), '@D': anda(M.L, t + .5, 1.0, .55), 'pos': (-.060 * S(t, 1, -.05), .035 * S(t, 2, .05) - .02, 0), 'quadril': (3, 6 * S(t, 1, .25), 7 * S(t, 1, -.05)), **C(.012 * abs(S(t)), (4 * S(t, 2, .1), -4 * S(t, 1, .25), -5 * S(t, 1, -.12)), 16 * S(t, 2, -.1))}
baixo = {**no, 'pos': (0, -.20, -.10), 'quadril': (-12, 0, 0), **C(-.01, (-10, 0, 0), 20)}; alto = {'@E': (0, 0, .10, 8, 1), '@D': (0, 0, .10, 8, 1), 'pos': (0, .18, .12), 'quadril': (4, 0, 0), 'salto': .22, **C(.05, (-6, 0, 0), -20)}; cai = {'@E': (.03, 0, .16, 0, 1), '@D': (.03, 0, .16, 0, 1), 'pos': (0, -.20, .30), 'quadril': (24, 0, 0), 'salto': 0., **C(-.02, (8, 0, 0), -36)}
ataque = cena((0, Z), (.24, baixo), (.32, {**baixo, 'pos': (0, -.22, -.11)}), (.42, alto, 'bate'), (.50, cai, 'cai'), (.56, {**cai, **C(.10, (-16, 0, 0), 30)}, 'bate'), (.66, {**cai, 'pos': (0, -.16, .27), **C(-.01, (4, 0, 0), -14)}, 'cai'), (.84, {'@E': (0, .06, .06, 0, 1), '@D': (0, 0, .03, 0, 1), 'pos': (0, -.04, .06), **C()}), (1, Z))      # agacha nos pistoes, salta e carimba o chao
dano = cena((0, Z), (.13, {**no, '@D': (0, .10, -.12, 0, 1), 'pos': (.04, .02, -.16), 'quadril': (-16, 8, 8), **C(.09, (-16, -8, 8), 34)}, 'bate'), (.30, {**no, '@D': (0, 0, -.12, 0, 1), 'pos': (0, -.14, -.16), 'quadril': (6, 0, -5), **C(-.01, (10, 6, -6), -24)}, 'cai'), (.50, {**no, '@D': (0, 0, -.12, 0, 1), 'pos': (0, -.10, -.12), 'quadril': (2, 0, 4), **C(.02, (-4, -4, 5), 14)}), (.74, {**no, '@D': (0, .05, -.05, 0, 1), 'pos': (0, -.03, -.05), **C()}), (1, Z))
def vitoria(t):                                                            # pula nos pistoes e a cupula abre como tampa
    h, g = pula(t); return {**no, 'pos': (0, .13 * h - .17 * g, 0), 'salto': .17 * h, 'quadril': (0, 14 * S(t), 5 * S(t, 1, .25)), **C(.10 * h, (-9 * h + 5 * g, 0, 9 * S(t)), 30 * S(t, 4))}
fim = {'@E': (.06, 0, .02, 0, 1), '@D': (.02, 0, .04, 0, 1), 'pos': (.02, -.255, 0), 'quadril': (0, 0, -7), **C(0, (-5, 10, -12), 0)}
queda = cena((0, Z), (.09, {**no, 'pos': (0, .04, -.08), 'quadril': (-12, 6, 6), **C(.06, (-12, 0, 8), 30)}, 'bate'), (.24, {**no, 'pos': (.06, -.05, 0), 'quadril': (4, 0, -10), **C(0, (6, 0, -8), -20)}), (.38, {**no, 'pos': (-.05, -.10, 0), 'quadril': (4, 0, 10), **C(0, (4, 0, 8), 16)}), (.52, fim, 'cai'), (.58, {**fim, 'pos': (.02, -.22, 0), **C(.09, (-14, 8, -4), 24)}, 'bate'), (.68, {**fim, **C(0, (-3, 10, -14), -8)}, 'cai'), (.78, fim), (1, fim))
M.faz(dict(espera=2.4, andar=1.0, ataque=1.2, dano=.9, vitoria=1.4, queda=2.0), espera=espera, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda)
# natural: alterna dois testes de peso e inclina a fechadura para ouvir o eco. reacao (piso oco): encurta as duas pernas e aproxima o aro do chao
testa = lambda s, up: {('@D' if s > 0 else '@E'): (0, .10 * up, .03 * up, 0, 1), 'pos': (.10 * s, -.05, 0), 'quadril': (0, 0, -8 * s), **C(-.005, (3, 0, 5 * s), 12 * s)}
ouve = {'pos': (-.03, -.10, .03), 'quadril': (5, -4, 13), **C(.012, (8, -12, 13), -12)}
M.gesto('natural', 84, (9, testa(1, 1)), (15, {**testa(1, 0), 'pos': (.04, -.09, 0)}, 'cai'), (22, testa(-1, 1)), (28, {**testa(-1, 0), 'pos': (-.04, -.09, 0)}, 'cai'), (36, {'pos': (0, .02, 0), **C(.01, (-4, 0, 0), 10)}), (46, ouve), (50, {**ouve, 'cabeca': (8, -13, 14)}), (53, {**ouve, 'cabeca': (8, -13, 14)}), (66, {'pos': (0, .02, 0), **C(.0, (-4, 5, -3), 6)}))
curto = {'pos': (0, -.235, 0), 'quadril': (0, 0, 0), **C(0, (3, 0, 0), 0)}
M.gesto('reacao', 42, (4, {'pos': (0, .02, 0), 'quadril': (3, 0, 0), **C(.02, (9, 0, 0), 16)}, 'bate'), (12, {'pos': (0, -.13, 0), **C(.0, (6, 6, 0), 0)}), (19, curto, 'bate'), (27, {**curto, 'cabeca': (3, 14, 4)}), (35, {'pos': (0, -.05, 0), **C(.01, (-3, 0, 0), -8)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = globo(m, A, 'trincola', 0, 160, 20, 20, lambda a, Y: 163 + 14 / np.cos(.227) + (Y - 186) * .231, iris=((52, 22, 44), (28, 10, 24), (20, 8, 18)), cor='1c0a18', volta='ffca48', solta=1., longe=6., fenda_=(1, 1))
if __name__ == '__main__': sys.exit(grava_c(m, __file__, pinta, MED, caras_s(0., .4, pup=.8), folga=2))
