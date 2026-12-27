"""985 Fiapo, bebe: nuvem de algodao arisca; um carretel vermelho faz as vezes do outro olho, a sobrancelha de la pesa sobre o olho ciano e o fio vermelho fica em roda no chao. Sem boca. Numero provisorio.
O volume mora em fiapo_corpo.py; cores, olho e gestos da familia em novelo_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from novelo_vivo import *
import fiapo_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Fiapo', (1024, 1024), 15000, min_tri=300)
for n_, pai, c in (('quadril', None, (0, 430, -10)), ('cabeca', 'quadril', (-58, 290, -10)), ('testa', 'cabeca', (50, 290, -20)), ('eixo', 'cabeca', mc.O_), ('aro', 'quadril', (0, 430, -10)), ('tufos', 'quadril', (30, 180, -60))): m.osso(n_, pai, p(*c))
FO = dict(costas=u1('cabeca', nuvem_(A, 'costas'), 1.2), nuvem=u1('cabeca', nuvem_(A, 'nuvem'), 1.3), olheira=u1('cabeca', escuro_, .8), focinho=u1('cabeca', nuvem_(A, 'focinho'), 1.4), testa=u1('testa', nuvem_(A, 'testa'), 1.4), topete=u1('testa', mecha_(CR, CRE), 1.), palpebra=u1('testa', la_, .8), discoa=u1('eixo', rubro_, 1.2), raioa=u1('eixo', raios_(OU, OUE), 1.2), eixoa=u1('eixo', ouro_, 1.), tufos=u1('tufos', mecha_(CR, CRE), .8), fio=u1('aro', rubro_, .7))
A.monta(m, mc.TRI, None, {}, FO); E = tuple(mc.E_)
def anda(Z): return lambda t: {'pos': (.05 * S(t), 0, 0), 'cabeca': (6 * S(t, 2, .1), 9 * S(t, 1, .2), -19 * S(t)), 'testa': (3 * S(t, 2, .3), 0, 0), 'tufos': (0, 0, 8 * S(t, 1, -.2)), 'salto': .012 * abs(S(t))}
def bote(Z):                                                               # encolhe, o carretel dispara a girar e ele se joga de testa
    arma = {'cabeca': (-20, 12, 0), 'pos': (0, 0, -.10), 'testa': (6, 0, 0), 'tufos': (-14, 0, 0)}; bate_ = {'cabeca': (30, -10, 0), 'pos': (0, 0, .22), 'salto': .05, 'testa': (-9, 0, 0), 'tufos': (20, 0, 0)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'pos': (0, 0, -.14)}), (.47, bate_, 'bate'), (.60, {**bate_, 'salto': 0, 'cabeca': (22, -6, 0)}), (.80, {'cabeca': (-6, 0, 0), 'pos': (0, 0, .05)}), (1, Z))
anima_voa(m, .0, 0, 1, golpe='mergulho', queda='frente', giro=0., deita={'quadril': (0, 0, 0), 'cabeca': (10, -10, 98), 'testa': (22, 0, 0), 'tufos': (0, 0, 40)}, cenas=dict(andar=anda, ataque=bote, espera=lambda Z: lambda t: {'cabeca': (2.5 * S(t), 4 * S(t, 1, .25), 3 * S(t, 1, .1)), 'testa': (2.5 * S(t, 1, .3), 0, 0), 'tufos': (0, 6 * S(t), 5 * S(t, 1, .2)), 'eixo': eixo_(E, 14 * S(t))}, vitoria=lambda Z: lambda t: {'cabeca': (-8 * abs(S(t)), 0, 14 * S(t)), 'salto': .16 * max(0, S(t, 2)) ** .8, 'tufos': (0, 0, 14 * S(t, 1, .2)), 'testa': (-6 * abs(S(t)), 0, 0)}), tempos=dict(espera=2.6, andar=.9, ataque=1.1, vitoria=1.3))
junta(m, 'ataque', lambda t: {'eixo': eixo_(E, 1080 * min(1, max(0, (t - .15) / .6)))}); junta(m, 'andar', lambda t: {'eixo': eixo_(E, 360 * t)}); junta(m, 'vitoria', lambda t: {'eixo': eixo_(E, 720 * t)})
# natural: rola um quarto de volta sobre o fio, espia pela fresta e desenrola de volta. reacao (passos): puxa a la sobre o olho e trava o carretel
rola = {'pos': (.02, 0, 0), 'cabeca': (4, 0, 88), 'testa': (6, 0, 0), 'eixo': eixo_(E, 90), 'tufos': (0, 0, 16)}
gesto(m, 'natural', 72, (14, {'pos': (.03, 0, 0), 'cabeca': (0, 0, -12), 'testa': (6, 0, 0), 'eixo': eixo_(E, -14)}), (38, rola), (42, {**rola, 'cabeca': (4, -10, 91), 'testa': (-9, 0, 0)}), (47, {**rola, 'cabeca': (4, -12, 91), 'testa': (-9, 0, 0)}), (62, {'pos': (.02, 0, 0), 'cabeca': (0, 0, -8), 'eixo': eixo_(E, -10), 'tufos': (0, 0, -6)}))
esconde = {'cabeca': (12, 8, 0), 'testa': (30, 0, 0), 'eixo': eixo_(E, -70), 'tufos': (12, 0, 0), 'pos': (0, 0, -.03)}
gesto(m, 'reacao', 36, (4, {'cabeca': (-6, -8, 0), 'testa': (-5, 0, 0), 'eixo': eixo_(E, 26), 'tufos': (-8, 0, 0)}, 'bate'), (14, esconde), (16, {**esconde, 'eixo': eixo_(E, -64)}), (23, {**esconde, 'cabeca': (13, 6, 2), 'eixo': eixo_(E, -64)}), (30, {'cabeca': (3, 2, 0), 'testa': (6, 0, 0), 'eixo': eixo_(E, -10)}))
firma(m, 'aro', 'quadril')
rv.separa_forro(m); rv.margem(m); pinta, MED = fenda(m, A, 'olheira', 'fiapo', 74, 281, 26, 38, 8, 14, um=True, sobe=.004)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_n(.55), folga=2))
