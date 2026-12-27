"""995 Velarim, jovem: cervo de cera vigilante, queixo erguido, lanterna no alto da cabeca com fitas douradas, juba de mechas, asas de membrana que pingam e cauda que se enrola no chao. Sem boca aberta. Numero provisorio.
O volume mora em velarim_corpo.py; cores, olho e gestos da familia em cera_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from cera_vivo import *
import velarim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Velarim', (1024, 1024), 15000, min_tri=300)
patas_(m, quadril=p(0, 300, -56), tronco=p(0, 300, 10), pescoco=p(0, 250, 86), cabeca=p(0, 142, 52), braco=p(38, 306, 88), antebraco=p(30, 408, 82), mao=p(28, 470, 95), coxa=p(42, 306, -48), canela=p(72, 394, -91), pe=p(78, 470, -86))
for n_, pai, c, d in (('fitaa1', 'cabeca', (4, 38, 60), 1), ('fitaa2', 'fitaa1', (72, 26, -44), 1), ('fitab1', 'cabeca', (6, 44, 60), 1), ('fitab2', 'fitab1', (88, 80, -8), 1), ('asa', 'tronco', (44, 280, 20), 1), ('punho', 'asa', (66, 162, -14), 1), ('asap', 'punho', (140, 170, -150), 1), ('cauda1', 'quadril', (0, 292, -84), 0), ('cauda2', 'cauda1', (0, 356, -256), 0), ('cauda3', 'cauda2', (0, 470, -290), 0), ('pinga', 'tronco', (26, 366, 134), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    if nome[:5] == 'perna': return perna_(nome, Y, (404, 466), (384, 466))
    if nome == 'pescoco': return 'cabeca' if Y < 140 else 'pescoco' if Y < 250 else 'tronco'
    return 'tronco' if z > -30 else 'quadril'
def cara(t):
    a, Y, z = t.x / K, A.chao - t.y / K, t.z / K; t.cor(CE); t.cor(CEE, (t.n[..., 1] < -.40) | (t.oc > .66)); t.cor(TR, (np.hypot((a - 5) / 3, (Y - 105) / 2.5) < 1) & (z > 150)); t.cor(TR, (abs(Y - 118 - (150 - z) * .05) < 1.1) & (z > 122) & (z < 164)); return t.img
def corpo(t): Y = A.chao - t.y / K; L = t.eh('pernaf') | t.eh('pernat'); t.cor(CE); t.cor(CEE, (t.n[..., 1] < -.35) | (t.oc > .50)); t.cor(CEE, L & (t.n[..., 0] < -.45)); return t.img
W = ('punho', 'asap')
FO = dict(chifre=u1('cabeca', mecha_c, .9), face=u1('cabeca', mecha_c, .9), juba=u1('pescoco', mecha_c, .9), peito=u1('tronco', mecha_c, .9), flanco=(('quadril',), (), mecha_c, .9), boletob=u1('braco', mecha_c, .7), boletof=u1('antebraco', mecha_c, .7), boletot=u1('canela', mecha_c, .7), casco=u1('mao', casca_, .7), cascot=u1('pe', casca_, .7), cauda=(('cauda1', 'cauda2', 'cauda3'), (.40, .72), cauda_, 1.), caudam=u1('cauda1', mecha_c, .8), caudat=u1('cauda2', mecha_c, .8), caudac=u1('cauda3', cauda_, .8), pinga=u1('pinga', goteja, .8), pingac=u1('cauda2', goteja, .8), pingaa=u1('asap', goteja, .8), asa=(W, (.5,), membrana_, 1.1), asa_v=(W, (.5,), nerv_, .6), braco=(('tronco', 'asa', 'punho'), (.06, .30), cera_(-.4), .8), fitaa=(('fitaa1', 'fitaa2'), (.5,), fitao_, .9), fitab=(('fitab1', 'fitab2'), (.5,), fitao_, .9), metalg=u1('cabeca', duo(OR, ORE), .8), metala=u1('cabeca', metal_, 1.1), vidroa=u1('cabeca', vidro_(7), 1.4))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara, 2.2), corpo=(corpo, .8)), FO)
AS = lambda E, P=(0, 0, 0), T=(0, 0, 0), D=None: {**(lados('asa', E) if D is None else {'asa_E': E, 'asa_D': (D[0], -D[1], -D[2])}), **lados('punho', P), **lados('asap', T)}; N_ = lambda x, y=0, z=0: {'pescoco': (x, y, z)}; CD = lambda a, b=0, c=0: {'cauda1': (a, 0, 0), 'cauda2': (b, 0, 0), 'cauda3': (c, 0, 0)}
def rajada(Z, pn, P):                                                      # ergue as asas, empina e varre o ar para a frente
    sobe = {**P((0, .34, .30, 26), (0, .20, .18, 20), (.05, 0, .04, 0)), 'pos': (0, 0, -.10 * pn.L), 'baixa': .06, 'quadril': (-13, 0, 0), 'tronco': (-6, 0, 0), **N_(-6), 'cabeca': (14, 0, 0), **AS((0, 10, 34), (0, 12, 22), (0, 6, 14)), **CD(10, -8)}
    bate_ = {**P((.08, 0, .20, 0), (.08, 0, .12, 0), (0, 0, -.14, 10)), 'pos': (0, 0, .12 * pn.L), 'baixa': .20, 'leva': .04, 'quadril': (5, 0, 0), 'tronco': (4, 0, 0), **N_(14), 'cabeca': (4, 0, 0), **AS((0, -44, -4), (0, -40, -12), (0, -20, -8)), **CD(-4, 6)}
    return cena((0, Z), (.24, sobe), (.36, {**sobe, 'quadril': (-15, 0, 0), **AS((0, 14, 40), (0, 14, 26), (0, 8, 18))}), (.52, bate_), (.62, {**bate_, 'baixa': .16, **AS((0, -36, -8), (0, -30, -14), (0, -14, -8))}), (.82, {**Z, 'baixa': .10, **AS((0, 6, 6), (0, 4, 4))}), (1, Z))
Q = Quatro(m, 18, {'pescoco': (1.2, 0, 0), 'asa': (0, 2, 3), 'asap': (0, 2, 3), 'cauda2': (0, 2, 0), 'pinga': (4, 0, 3)}, dict(espera=3., andar=1.1, ataque=1.4, vitoria=1.7), nuca=.4, queda='barriga', marcha='passo', cenas=dict(ataque=rajada), deitado={**par('braco', -84, 0, 10), **par('antebraco', 158), **par('mao', -40), **par('coxa', -56, 0, 14), **par('canela', 128), **par('pe', -30), 'cabeca': (-2, 8, 6), 'pescoco': (30, 6, 4)}, extra=dict(queda=lambda t: {k: tuple(x * float(np.interp(t, (.25, .52, 1), (0, 1, 1))) for x in v) for k, v in {**AS((0, 16, -16), (0, 10, 8), (0, 8, 8)), **CD(14, 52, -4)}.items()}, vitoria=lambda t: AS((0, 0, 14 + 16 * S(t, 2)), (0, 0, 8 * S(t, 2, -.1)), (0, 0, 8 * S(t, 2, -.2)))))
# natural: abre uma asa para testar a corrente, ergue a lanterna e recolhe a cauda em leque. reacao (garoa): teto com as asas sobre a cabeca
testa = {'tronco': (0, 5, 0), **N_(-4, 8), 'cabeca': (-5, 14, 0), **{'asa_E': (0, -34, 16), 'punho_E': (0, -14, 8), 'asap_E': (0, -10, 10), 'asa_D': (0, -16, 6)}}
Q.gesto('natural', 96, (9, {**N_(5), 'cabeca': (4, 0, 0), **AS((0, 5, -4))}), (19, {**testa, 'asa_E': (0, -14, 6)}), (34, testa), (42, {**testa, 'asap_E': (0, 4, -8), 'cabeca': (-3, 18, 0)}), (54, {'baixa': -.03, **N_(-13), 'cabeca': (-6, 0, 0), **AS((0, -8, 10), (0, -4, 6)), **CD(9, -16, 12)}), (60, {'baixa': -.03, **N_(-13), 'cabeca': (-7, 0, 0), **AS((0, -8, 10), (0, -4, 8)), **CD(9, -18, 14)}), (80, {**N_(3), 'cabeca': (2, 0, 0), **AS((0, 5, -3)), **CD(2, -5, 3)}))
teto = {'baixa': .16, 'tronco': (3, 0, 0), **N_(20), 'cabeca': (10, 0, 0), **AS((28, 0, 0), (112, 24, 0), (24, 12, 0))}
Q.gesto('reacao', 48, (4, {**N_(-4), 'cabeca': (-10, 8, 4)}, 'bate'), (12, {'baixa': .08, **N_(8), 'cabeca': (4, 0, 0), **AS((18, 0, 0), (66, 14, 0), (14, 6, 0))}), (22, teto), (32, {**teto, 'cabeca': (4, 10, 0)}), (41, {**N_(4), **AS((6, 0, 0), (24, 4, 0))}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_c(m, A, PL, 'cabeca', 'velarim', 21, 110, 14, 8, 6, 2, solta=(.75, .3, 1.1), longe=5.2)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_c(.7, 1.6, .2, .6, .3), folga=2))
