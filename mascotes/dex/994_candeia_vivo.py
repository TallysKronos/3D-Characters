"""994 Candeia, crianca: cervinha de cera prestativa; a testa sobe numa haste curva que leva a lanterna diante do rosto, petalas de cera no peito e gotas que escorrem. Sem boca aberta. Numero provisorio.
O volume mora em candeia_corpo.py; cores, olho e gestos da familia em cera_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from cera_vivo import *
import candeia_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Candeia', (1024, 1024), 15000, min_tri=300)
patas_(m, quadril=p(0, 330, -84), tronco=p(0, 330, -20), cabeca=p(0, 280, 26), braco=p(22, 356, 38), antebraco=p(20, 424, 41), mao=p(19, 488, 43), coxa=p(38, 350, -86), canela=p(47, 430, -121), pe=p(47, 488, -125))
for n_, pai, c, d in (('haste1', 'cabeca', (0, 150, -10), 0), ('haste2', 'haste1', (0, 66, -25), 0), ('haste3', 'haste2', (0, 28, 50), 0), ('lant', 'haste3', (0, 92, 156), 0), ('orelha', 'cabeca', (46, 180, -4), 1), ('orelhap', 'orelha', (104, 206, -34), 1), ('cauda1', 'quadril', (0, 312, -80), 0), ('cauda2', 'cauda1', (0, 306, -150), 0), ('pinga', 'tronco', (93, 392, 14), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def osso(parte, nome, q):
    a, Y, z = q
    if nome == 'haste': return 'cabeca' if Y > 140 else 'haste1' if Y > 70 and z < 0 else 'haste2' if z < 50 else 'haste3'
    if parte == 'cabeca': return 'cabeca'
    if nome[:5] == 'perna': return perna_(nome, Y, (424, 484), (424, 484))
    return ('cabeca' if Y < 270 else 'tronco') if nome == 'pescoco' else 'tronco' if z > -50 else 'quadril'
def cara(t):
    a, Y, z = t.x / K, A.chao - t.y / K, t.z / K; h = t.eh('haste'); t.cor(CE); t.cor(CEE, (t.n[..., 1] < -.50) | (t.oc > .62)); t.cor(CEE, h & (Y < 150) & (z < 60) & (t.n[..., 2] > .55)); t.cor(TR, ~h & (np.hypot(a / 5, (Y - 226) / 3) < 1) & (z > 90)); arco_(t, a, Y, 262, 8, 1.3, ~h & (z > 50), .62); return t.img
def corpo(t): Y = A.chao - t.y / K; tr = t.eh('pernat'); t.cor(CE); t.cor(CEE, (t.n[..., 1] < -.35) | (t.oc > .55) | (t.eh('pescoco') & (Y < 306))); t.cor(CEE, (t.eh('pernaf') | tr) & (t.n[..., 0] < -.45)); t.cor(CA, (t.eh('pernaf') | tr) & (Y > 480)); return t.img
FO = dict(orelha=(('orelha', 'orelhap'), (.42,), folha_c, 1.1), gola=u1('tronco', mecha_c, 1.), saia=u1('tronco', mecha_c, 1.), pinga=u1('pinga', cera_(-.6), .8), cauda=(('cauda1', 'cauda2'), (.5,), mecha_c, .9), pingac=u1('cauda2', cera_(-.6), .8), casco=u1('mao', casca_, .8), cascot=u1('pe', casca_, .8), metalg=u1('lant', duo(OR, ORE), .8), metala=u1('lant', metal_, 1.2), vidroa=u1('lant', vidro_(6), 1.6))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara, 1.7), corpo=(corpo, .9)), FO)
H_ = lambda a, b=0, c=0, l=0, y=0: {'haste1': (a, y, 0), 'haste2': (b, 0, 0), 'haste3': (c, 0, 0), 'lant': (l, 0, 0)}
def malho(Z, pn, P):                                                       # recua, joga a haste para tras e desce a lanterna como um malho
    arma = {**P((.05, 0, .08, 0), None, (.05, 0, .05, 0)), 'pos': (0, 0, -.16 * pn.L), 'baixa': .16, 'quadril': (-3, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (-22, 0, 0), **H_(-16, -14, -8, 34)}
    desce = {**P((.06, 0, .30, 0), (.06, 0, .22, 0), (0, 0, -.18, 14)), 'pos': (0, 0, .10 * pn.L), 'baixa': .20, 'leva': .05, 'quadril': (4, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (6, 0, 0), **H_(28, 22, 10, -30)}
    return cena((0, Z), (.26, arma), (.36, {**arma, 'cabeca': (-25, 0, 0), **H_(-20, -16, -8, 26)}), (.49, desce), (.58, {**desce, **H_(22, 14, 6, 22)}), (.66, {**desce, 'cabeca': (2, 0, 0), **H_(14, 8, 4, -14)}), (.84, {**Z, 'baixa': .08, **H_(-5, -4, 0, 8)}), (1, Z))
Q = Quatro(m, 22, {'haste1': (1.5, 0, 1), 'haste2': (1.5, 0, 0), 'lant': (5, 0, 4), 'cauda1': (3, 6, 0), 'cauda2': (4, 7, 0), 'pinga': (5, 0, 4)}, dict(espera=2.6, andar=.85, ataque=1.2), nuca=.5, queda='barriga', marcha='trote', cenas=dict(ataque=malho), extra=dict(queda=lambda t: {k: tuple(x * float(np.interp(t, (.3, .55, 1), (0, 1, 1))) for x in v) for k, v in {'haste1': (18, 0, 26), 'haste2': (14, 0, 0), 'cabeca': (-6, 0, 0)}.items()}))
# natural: baixa a luz ate perto do chao, segue o balanco com os olhos e endireita o pescoco. reacao (passos no escuro): oferece a lanterna e segura o balanco
baixo = {'baixa': .30, 'tronco': (12, 0, 0), 'cabeca': (24, 0, 0), **H_(30, 22, 10, 0)}
Q.gesto('natural', 84, (7, {'cabeca': (-6, 0, 0), **H_(-5, -3, 0, 6)}), (17, {'baixa': .10, 'cabeca': (8, 0, 0), **H_(8, 6, 2, -8)}), (34, baixo), (47, {**baixo, 'cabeca': (24, 9, 0), 'lant': (0, 0, 22)}), (53, {**baixo, 'cabeca': (24, -3, 0), 'lant': (0, 0, -8)}), (60, {**baixo, 'cabeca': (22, -8, 0), 'lant': (0, 0, -18)}), (73, {'baixa': .02, 'tronco': (-2, 0, 0), 'cabeca': (-7, 0, 0), **H_(-5, -3, 0, 8)}))
da = {'@bD': (0, .20, .24, 14, 1), 'baixa': .10, 'pos': (0, 0, .03), 'tronco': (3, 0, 0), 'cabeca': (4, 12, 4), **H_(20, 14, 6, 0)}
Q.gesto('reacao', 42, (4, {'cabeca': (-8, 14, 0), **H_(-6, -4, 0, 10), **lados('orelha', (0, 0, 16))}, 'bate'), (10, {'cabeca': (-3, 14, 0), **H_(4, 3, 0, -10), **lados('orelha', (0, 0, 12))}), (19, da), (28, {**da, 'cabeca': (4, 12, 6), 'lant': (3, 0, 0)}), (36, {'cabeca': (0, 4, 0), **H_(4, 3, 0, -4)}))
prumo(m, 'lant')
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_c(m, A, PL, 'cabeca', 'candeia', 39, 222, 17, 16, -10, -6, solta=(.7, .5, 1.3), longe=4.8)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_c(.25, 1.75, 0, .7), folga=2))
