"""1008 Fuligato, adulto: gato enorme de fuligem, bracos listrados de garras grandes, juba em mechas, presas a mostra, plumas de fumaca nos dois lados e uma sombrinha aberta espetada na nuca. Dissimulado. Numero provisorio.
O volume mora em fuligato_corpo.py; cores, olho e gestos da familia em fumaca_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from fumaca_vivo import *
import fuligato_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); N = [((0, 212, 246), 34), ((94, 184, 186), 40), ((200, 136, 22), 46), ((124, 126, -74), 28), ((0, 94, -84), 40)]
m = Mascote('Fuligato', (1024, 1024), 20000, min_tri=300)
patas_(m, quadril=p(0, 360, -170), tronco=p(0, 330, -20), pescoco=p(0, 320, 80), cabeca=p(0, 334, 136), braco=p(92, 304, 48), antebraco=p(136, 382, 76), mao=p(128, 424, 200), coxa=p(84, 380, -190), canela=p(98, 424, -230), pe=p(94, 456, -190))
for n_, pai, c, d in (('queixo', 'cabeca', (0, 376, 150), 0), ('vara', 'tronco', (0, 288, 118), 0), ('pluma1', 'quadril', (150, 282, -212), 1), ('pluma2', 'pluma1', (186, 140, -312), 1), ('lobo1', 'quadril', (0, 330, -170), 0), ('lobo2', 'lobo1', (0, 176, -206), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
GR = copa_ossos(m, A, mc.H, N)
def osso(parte, nome, q):
    a, Y, z = q
    if parte in ('cabeca', 'queixo'): return parte
    if nome == 'pernaf': return 'braco' if Y < 370 else 'antebraco' if z < 180 else 'mao'
    if nome in ('pataf', 'dedo'): return 'mao'
    if nome == 'pernat': return 'coxa' if Y < 410 else 'canela' if Y < 432 else 'pe'
    if nome == 'chaof': return 'pe'
    if nome == 'pluma': return 'quadril' if Y > 270 else 'pluma1' if Y > 150 else 'pluma2'
    if nome == 'pescoco': return 'pescoco'
    return 'tronco' if z > -100 else 'quadril'
def cara(t):
    a, Y, z = P_(A, t); a = abs(a); c = t.eh('tc'); t.cor(FU); t.cor(FUE, (t.n[..., 1] < -.42) | (t.oc > .66)); t.cor(CC, c); t.cor(CCE, c & (t.n[..., 1] < -.30)); t.cor(CC, ~c & (z > 80) & poli(a, Y, [(9, 331), (13, 312), (23, 288), (40, 262), (54, 262), (50, 288), (42, 308), (28, 321)])); t.cor(BOC, (t.n[..., 1] < -.55) & (Y > 368) & (z > 158) & (a < 27)); t.cor(NAR, (np.hypot(a / 8, (Y - 353) / 5) < 1) & (z > 226)); return t.img
def queixo_(t): a, Y, z = P_(A, t); a = abs(a); t.cor(FU); t.cor(FUE, t.n[..., 1] < -.30); t.cor(BOC, (t.n[..., 1] > .40) & (z > 150)); t.cor(LIN, (t.n[..., 1] > .40) & (np.hypot(a / 11, (z - 192) / 34) < 1)); return t.img
CAM = [(82, 292, 52), (118, 338, 44), (136, 382, 76), (134, 412, 146), (128, 426, 206), (128, 442, 290)]
def corpo(t):
    a, Y, z = P_(A, t); a = abs(a); c, L = t.eh('tc'), t.eh('pernaf'); s = trecho(a, Y, z, CAM); e = t.n[..., 1] < -.30; t.cor(FU); t.cor(FUE, e | (t.oc > .60)); t.cor(CC, c); t.cor(CCE, c & e)
    for x, y in ((40, 66), (94, 122), (150, 178), (204, 226)): b = L & (s > x) & (s < y); t.cor(CC, b); t.cor(CCE, b & e)
    t.cor(FUE, (t.eh('pataf') | t.eh('dedo')) & (t.oc > .40)); return t.img
unha_ = duo(CC, CCE, -.2, 9)
FO = dict(orelha=u1('cabeca', orelha_, 1.1), dente=u1('cabeca', unha_, .6), dentq=u1('queixo', unha_, .5), unha=u1('mao', unha_, .8), castao=u1('raio4', cordao_, .7), lobo=(('lobo1', 'lobo2'), corte(A, 'lobo', (0, 176, -206)), rolo_, .8), lobinho=u1('quadril', rolo_, .7), volta=u1('quadril', rolo_, .6), **copa_folhas(5, 1.))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara, 2.4), queixo=(queixo_, 1.4), corpo=(corpo, 1.), fumo=(voltas_(A), .65)), FO)
C = Copa(m, A, mc.H, GR, (.46, .53, .95, 1, 1.08)); N_ = lambda x, y=0, z=0: {'pescoco': (x, y, z)}; PM = lambda a, b=(0, 0, 0): {**lados('pluma1', a), **lados('pluma2', b)}; LO = lambda x, z=0: {'lobo1': (x, 0, z), 'lobo2': (x * 1.4, 0, z * 1.4)}
def lanca(Z, pn, P):                                                       # fecha a sombrinha, aponta como lanca e a escancara na cara do alvo
    fecha_ = {**P((.03, 0, -.08, 0), None, (.03, 0, .03, 0)), 'pos': (0, 0, -.18 * pn.L), 'baixa': .14, 'quadril': (-3, 0, 0), 'tronco': (-5, 0, 0), **N_(-4), 'cabeca': (4, 0, 0), **C(56, -16), **PM((0, 0, -8), (0, 0, -10)), **LO(-8)}; mira = {**P((0, .20, .26, 14), (0, 0, .08, 0), (0, 0, -.06, 6)), 'pos': (0, 0, .06 * pn.L), 'baixa': .08, 'tronco': (4, 0, 0), **N_(12), 'cabeca': (-4, 0, 0), **C(62, 70), **PM((0, 0, 6), (0, 0, 10)), **LO(10)}
    abre = {**P((-.02, 0, .34, 0), (0, 0, .14, 0), (0, 0, -.10, 8)), 'pos': (0, 0, .16 * pn.L), 'baixa': .14, 'leva': .03, 'tronco': (5, 0, 0), **N_(8), 'cabeca': (-6, 0, 0), **C(-14, 62), **PM((0, 0, 20), (0, 0, 22)), **LO(16)}
    return cena((0, Z), (.24, fecha_), (.34, {**fecha_, **C(62, -20)}), (.48, mira, 'cai'), (.55, abre, 'bate'), (.68, {**abre, **C(-8, 54)}), (.86, {**Z, 'baixa': .08, **C(6, 6)}), (1, Z))
Q = Quatro(m, 11, {'pescoco': (1., 0, 0), 'vara': (.8, 0, .8), 'raio1': (0, 0, .9), 'raio2': (0, 0, 1.4), 'raio3': (0, 0, .9), 'pluma1': (1.5, 0, 2), 'pluma2': (2.5, 0, 4), 'lobo1': (1.5, 0, 2.5), 'lobo2': (2.5, 0, 4)}, dict(espera=3.6, andar=1.5, ataque=1.7, vitoria=2., queda=2.4), nuca=.3, queda='barriga', marcha='passo', cenas=dict(ataque=lanca), deitado={**par('braco', -6, 0, 10), **par('antebraco', -8), **par('mao', 12), **par('coxa', 0, 0, 4), **par('canela', 0), **par('pe', 0), 'cabeca': (2, 14, 14), 'pescoco': (18, 5, 5)}, extra=dict(queda=lambda t: {k: tuple(x * float(np.interp(t, (.25, .55, 1), (0, 1, 1))) for x in v) for k, v in {**PM((0, 0, -34), (0, 0, -40)), **LO(24, -20), 'vara': (16, 0, -36)}.items()}))
rv.fecha_boca(m)
# natural: abre a copa devagar, esconde os olhos atras da aba e reaparece do outro lado. reacao (sol forte): inclina a copa para a sombra e acomoda as patas
aba = lambda y, g=-9.: {**C(g, 40), **N_(2), 'cabeca': (4, y, 0), 'baixa': .05}
Q.gesto('natural', 120, (12, {**C(24, -3), 'cabeca': (4, -4, 0)}), (24, {**C(34, -4), 'cabeca': (6, -12, 0), **N_(2, -6), 'baixa': .04}), (44, {**C(-11, 6), 'cabeca': (0, -16, -5), **N_(-2, -10), **PM((0, 0, 6), (0, 0, 8))}), (58, {**aba(-14), **N_(3, -8)}), (67, aba(0)), (73, aba(4)), (84, {**aba(14), **N_(3, 9)}), (97, {**C(-9, 2), 'cabeca': (-3, 18, 7), **N_(-3, 12), **PM((0, 0, 5), (0, 0, 7))}), (110, {**C(2, -2), 'cabeca': (0, 5, 2), **N_(0, 3)}))
sol = {**C(-6, 6, 0, -24), 'baixa': .08, 'tronco': (2, 0, 2), 'cabeca': (8, -8, 4), **N_(4, -5)}
Q.gesto('reacao', 60, (5, {'cabeca': (6, -12, 5), **C(4, 0, 0, 4)}, 'bate'), (15, {**C(-4, 4, 0, -14), 'cabeca': (6, -9, 4), '@bE': (-.03, .09, .02, 8, 1), 'baixa': .04}), (27, {**sol, '@bE': (-.05, 0, .05, 0, 1)}), (35, {**sol, '@bE': (-.05, 0, .05, 0, 1), '@bD': (.03, .09, .02, 8, 1)}), (43, {**sol, '@bE': (-.03, 0, .03, 0, 1), '@bD': (.02, 0, .03, 0, 1), 'cabeca': (4, 0, 2)}), (52, {**C(2, 0, 0, -5), '@bE': (-.01, .05, .01, 5, 1), '@bD': (.01, 0, .01, 0, 1), 'cabeca': (1, 0, 0)}))
prumo(m, *C.gotas())
bigodes(m, A, [[(17, 366, 236), (42, 358, 252), (78, 360, 250)], [(17, 371, 236), (42, 372, 252), (74, 383, 248)]]); rv.separa_forro(m); rv.margem(m); pinta, MED = olho_g(m, A, PL, 'fuligato', 30, 337, 18, 12, 22, 12, longe=6.2, sobe=.009)
LB = float(p(0, 377, 0)[1]); MED['boca'] = dict(y=round(LB, 4), z=round(226 * K, 4), l=round(18 * K, 4), fim=round(168 * K, 4), k=.18, teto=round(LB + 4 * K, 4), pintada=0)
CA_ = caras_c(.75, 1.6, -.1, .62, .3)
for n_, b in dict(feliz=-.3, animado=.3, bravo=.5, triste=-.5, assustado=.2, desconfiado=-.5, piscadinha=-.3, dormindo=-.6, ferido=-.1).items(): CA_[n_]['boca'] = b
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CA_, folga=2))
