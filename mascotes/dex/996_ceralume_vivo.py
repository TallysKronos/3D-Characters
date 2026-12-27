"""996 Ceralume, adulta: guia solene de cera, chifres em S, lanterna na testa e uma em cada asa, juba em mechas, dois panos de membrana presos numa esfera dourada e cauda em leque dourado. Sem boca aberta. Numero provisorio.
O volume mora em ceralume_corpo.py; cores, olho e gestos da familia em cera_vivo.py. O cercado de luz do desenho e efeito do jogo e nao esta na malha."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from cera_vivo import *
import ceralume_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Ceralume', (1024, 1024), 15000, min_tri=300)
patas_(m, quadril=p(0, 268, -52), tronco=p(0, 268, 4), pescoco=p(0, 238, 70), cabeca=p(0, 136, 44), braco=p(24, 278, 66), antebraco=p(16.5, 380, 72), mao=p(15, 446, 77), coxa=p(28, 276, -52), canela=p(42, 360, -91), pe=p(44, 446, -90))
for n_, pai, c, d in (('asa', 'tronco', (34, 248, 18), 1), ('punho', 'asa', (57, 126, -10), 1), ('asap', 'punho', (170, 140, -140), 1), ('lant', 'asap', (213, 196, -202), 1), ('leque', 'punho', (57, 122, -12), 1), ('cauda1', 'quadril', (0, 280, -80), 0), ('cauda2', 'cauda1', (0, 372, -180), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    if nome[:5] == 'perna': return perna_(nome, Y, (376, 440), (348, 440))
    if nome == 'pescoco': return 'cabeca' if Y < 140 else 'pescoco' if Y < 240 else 'tronco'
    return 'tronco' if z > -30 else 'quadril'
def cara(t):
    a, Y, z = t.x / K, A.chao - t.y / K, t.z / K; t.cor(CE); t.cor(CEE, (t.n[..., 1] < -.40) | (t.oc > .66)); t.cor(TR, (np.hypot((a - 3.5) / 2, (Y - 133) / 1.8) < 1) & (z > 118)); t.cor(TR, (abs(Y - 143 - (124 - z) * .02) < .9) & (z > 100) & (z < 129)); return t.img
def corpo(t): Y = A.chao - t.y / K; L = t.eh('pernaf') | t.eh('pernat'); t.cor(CE); t.cor(CEE, (t.n[..., 1] < -.35) | (t.oc > .50)); t.cor(CEE, L & (t.n[..., 0] < -.45)); return t.img
def dourada_(t): mecha_c(t); d = t.v > .34 + .08 * abs((t.u * 4) % 1 - .5); s = np.cos(2 * np.pi * t.u) < -.72; t.cor(ME, d); t.cor(MEE, d & (s | (t.v < .46))); return t.img
W = ('punho', 'asap')
FO = dict(chifre=u1('cabeca', mecha_c, .9), crista=u1('cabeca', mecha_c, 1.), face=u1('cabeca', mecha_c, .9), juba=u1('pescoco', mecha_c, .9), peito=u1('tronco', mecha_c, .9), flanco=u1('quadril', mecha_c, .9), cauda=(('quadril', 'cauda1'), (.3,), mecha_c, .9), leque=(('cauda1', 'cauda2'), (.5,), dourada_, 1.1), casco=u1('mao', duo(c1('9a6a6e'), CA, -.3), .7), cascot=u1('pe', duo(c1('9a6a6e'), CA, -.3), .7), asaa=u1('leque', membrana_, 1.), asaa_v=u1('leque', goteja, .6), asab=(W, (.45,), membrana_, 1.1), asab_v=(W, (.45,), nerv_, .6), espora=(W, (.45,), duo(OR, ORE, -.3), .7), braco=(('tronco', 'asa', 'punho'), (.08, .80), duo(CEE, SO, -.2), .7), metala=u1('cabeca', metal_, 1.1), vidroa=u1('cabeca', vidro_(7), 1.4), metalb=u1('lant', metal_, .9), vidrob=u1('lant', vidro_(5), 1.2), vidrocb=u1('lant', vidro_(5), 1.2))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara, 2.2), corpo=(corpo, .8)), FO)
AS = lambda E, P=(0, 0, 0), T=(0, 0, 0), Q=(0, 0, 0): {**lados('asa', E), **lados('punho', P), **lados('asap', T), **lados('leque', Q)}; N_ = lambda x, y=0, z=0: {'pescoco': (x, y, z)}; CD = lambda a, b=0: {'cauda1': (a, 0, 0), 'cauda2': (b, 0, 0)}; LA_ = lambda x, z=0: lados('lant', (x, 0, z))
def julgamento(Z, pn, P):                                                  # abre as asas no alto, empina devagar e crava os cascos com as lanternas lancadas para a frente
    sobe = {**P((0, .46, .26, 30), (0, .34, .20, 24), (.05, 0, .05, 0)), 'pos': (0, 0, -.10 * pn.L), 'baixa': .05, 'quadril': (-14, 0, 0), 'tronco': (-7, 0, 0), **N_(-4), 'cabeca': (15, 0, 0), **AS((0, 4, 14), (0, 6, 24), (0, 2, 12), (0, 0, 10)), **CD(10, 8), **LA_(-14)}
    crava = {**P((.05, 0, .16, 0), (.05, 0, .16, 0), (0, 0, -.12, 10)), 'pos': (0, 0, .09 * pn.L), 'baixa': .16, 'leva': .03, 'quadril': (4, 0, 0), 'tronco': (4, 0, 0), **N_(16), 'cabeca': (4, 0, 0), **AS((0, -20, -4), (0, -44, -14), (0, -26, -8), (0, 0, -6)), **CD(-8, -6), **LA_(44)}
    return cena((0, Z), (.26, sobe), (.40, {**sobe, 'quadril': (-16, 0, 0), **AS((0, 6, 16), (0, 8, 30), (0, 2, 16), (0, 0, 14))}), (.54, crava), (.64, {**crava, 'baixa': .13, **LA_(-24)}), (.72, {**crava, 'baixa': .12, **N_(10), **LA_(16)}), (.88, {**Z, 'baixa': .08, **LA_(-6)}), (1, Z))
Q = Quatro(m, 14, {'pescoco': (1.2, 0, 0), 'asa': (0, 0, 1.5), 'punho': (0, 1.5, 2.5), 'asap': (0, 1.5, 3), 'leque': (0, 0, 2), 'lant': (3, 0, 3), 'cauda1': (2, 3, 0), 'cauda2': (3, 5, 0)}, dict(espera=3.4, andar=1.35, ataque=1.7, vitoria=2., queda=2.4), nuca=.35, queda='barriga', marcha='passo', cenas=dict(ataque=julgamento), deitado={**par('braco', -84, 0, 10), **par('antebraco', 158), **par('mao', -40), **par('coxa', -56, 0, 14), **par('canela', 128), **par('pe', -30), 'cabeca': (-4, 8, 6), 'pescoco': (34, 6, 4)}, extra=dict(queda=lambda t: {k: tuple(x * float(np.interp(t, (.25, .52, 1), (0, 1, 1))) for x in v) for k, v in {**AS((0, 6, 6), (0, 14, 14), (0, 10, 10), (0, 0, -8)), **CD(38, 22)}.items()}, vitoria=lambda t: AS((0, 0, 3), (0, 0, 12 + 12 * S(t, 2)), (0, 0, 8 * S(t, 2, -.1)), (0, 0, 8 * S(t, 2, -.15)))))
# natural: levanta cada lanterna em sequencia e pousa as asas atras do dorso. reacao (viajante perdido): inclina a cabeca para o caminho, uma asa aberta como seta
ergue = lambda e, k=1.: {f'punho_{e}': (0, 0, (19 if e == 'E' else -19) * k), f'asap_{e}': (0, 0, (15 if e == 'E' else -15) * k), f'leque_{e}': (0, 0, (8 if e == 'E' else -8) * k)}; pousa = {**AS((0, 12, -4), (0, 34, -4), (0, 22, -6), (0, 6, -6)), **LA_(0)}
Q.gesto('natural', 120, (10, {**N_(4), 'cabeca': (4, 0, 0)}), (24, {**N_(-8), 'cabeca': (-6, 0, 0)}), (38, {**N_(-3, -8), 'cabeca': (0, -16, 0), **ergue('D')}), (54, {**N_(-3, 8), 'cabeca': (0, 16, 0), **ergue('E'), **ergue('D', .25)}), (67, {**N_(-7), 'cabeca': (4, 0, 0), **pousa}), (73, {**N_(-7), 'cabeca': (5, 0, 0), **pousa}), (100, {**N_(2), 'cabeca': (2, 0, 0), **AS((0, 3, 0), (0, 8, 2), (0, 5, 2))}))
seta = {'tronco': (0, 5, 0), **N_(6, 16, 0), 'cabeca': (6, 20, 7), 'asa_E': (0, -16, -2), 'punho_E': (0, -26, 0), 'asap_E': (0, -14, 8), 'lant_E': (0, 0, 8), 'asa_D': (0, -12, -4), 'punho_D': (0, -30, 4), 'asap_D': (0, -18, 4)}
Q.gesto('reacao', 60, (4, {'cabeca': (-3, -10, -4)}, 'bate'), (13, {**N_(4), 'cabeca': (8, -8, -4)}), (27, seta), (40, {**seta, 'cabeca': (9, 12, 8), 'lant_E': (0, 0, -5)}), (52, {**N_(2, 4), 'cabeca': (2, 4, 0), 'punho_E': (0, -8, 0)}))
prumo(m, 'lant')
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_c(m, A, PL, 'cabeca', 'ceralume', 15.5, 127, 11, 6.5, 16, 8, solta=(.9, .4, .9), longe=6.)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_c(.75, 1.6, .2, .6, .3), folga=2))
