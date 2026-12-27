"""1007 Sombrisco, jovem: gato de fuligem agachado, juba de mechas creme, patas listradas, ancas que viram fumaca e uma sombrinha aberta presa no dorso por uma vareta. Furtivo. Boca fechada. Numero provisorio.
O volume mora em sombrisco_corpo.py; cores, olho e gestos da familia em fumaca_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from fumaca_vivo import *
import sombrisco_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); N = [((0, 246, 236), 22), ((74, 240, 176), 26), ((172, 184, -4), 34), ((140, 122, -118), 26), ((0, 88, -146), 18)]
m = Mascote('Sombrisco', (1024, 1024), 15000, min_tri=300)
patas_(m, quadril=p(0, 330, -130), tronco=p(0, 318, 0), pescoco=p(0, 316, 92), cabeca=p(0, 340, 146), braco=p(56, 330, 72), antebraco=p(106, 410, 84), mao=p(122, 452, 232), coxa=p(66, 360, -190), canela=p(92, 416, -240), pe=p(90, 458, -196))
for n_, pai, c, d in (('unhas', 'mao', (124, 456, 288), 1), ('orelha', 'cabeca', (30, 318, 160), 1), ('vara', 'tronco', (0, 300, 62), 0), ('penacho', 'quadril', (0, 306, -110), 0), ('cauda1', 'quadril', (0, 322, -164), 0), ('cauda2', 'cauda1', (12, 184, -314), 0), ('cauda3', 'cauda2', (-150, 82, -308), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
GR = copa_ossos(m, A, mc.H, N)
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    if nome == 'pernaf': return 'braco' if Y < 400 else 'antebraco' if z < 200 else 'mao'
    if nome == 'pataf': return 'mao'
    if nome == 'pernat': return 'coxa' if Y < 390 else 'canela' if Y < 430 else 'pe'
    if nome == 'chaof': return 'pe'
    if nome == 'pescoco': return 'pescoco'
    return 'tronco' if z > -70 else 'quadril'
def cara(t):
    a, Y, z = P_(A, t); a = abs(a); c = t.eh('tc'); t.cor(FU); t.cor(FUE, (t.n[..., 1] < -.42) | (t.oc > .66)); t.cor(CC, c); t.cor(CCE, c & (t.n[..., 1] < -.30)); t.cor(CC, ~c & (z > 92) & poli(a, Y, [(8, 349), (12, 332), (17, 312), (25, 290), (38, 278), (37, 304), (32, 326), (24, 337)])); t.cor(NAR, (np.hypot(a / 6, (Y - 372) / 4) < 1) & (z > 226)); t.cor(NAR, (abs(Y - 384 + a * .16) < 1.1) & (a < 15) & (z > 205)); return t.img
CAM = [(48, 324, 78), (84, 368, 62), (106, 410, 84), (116, 434, 160), (122, 452, 236), (124, 462, 290)]
def corpo(t):
    a, Y, z = P_(A, t); a = abs(a); c, L = t.eh('tc'), t.eh('pernaf') | t.eh('pataf'); s = trecho(a, Y, z, CAM); e = t.n[..., 1] < -.30; t.cor(FU); t.cor(FUE, e | (t.oc > .60)); t.cor(CC, c); t.cor(CCE, c & e)
    for x, y in ((112, 146), (170, 200), (222, 240)): b = L & (s > x) & (s < y); t.cor(CC, b); t.cor(CCE, b & e)
    return t.img
unha_ = duo(CC, CCE, -.2, 9)
FO = dict(orelha=u1('orelha', orelha_, 1.1), unha=u1('unhas', unha_, .7), penacho=u1('penacho', rolo_, .8), cauda=(('cauda1', 'cauda2', 'cauda3'), corte(A, 'cauda', (12, 184, -314), (-150, 82, -308)), rolo_, .8), caudab=u1('cauda2', rolo_, .7), volta=u1('quadril', rolo_, .6), **copa_folhas(5))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara, 2.4), corpo=(corpo, 1.), fumo=(voltas_(A), .7)), FO)
C = Copa(m, A, mc.H, GR, (.9, .75, 1, .95, .95)); CD = lambda a, b=0, c=0, y=0, z=0: {'cauda1': (a, y, z), 'cauda2': (b, y, z), 'cauda3': (c, y * .6, z * .6)}; N_ = lambda x, y=0, z=0: {'pescoco': (x, y, z)}
def bote(Z, pn, P):                                                        # some atras da sombrinha inclinada, dispara rente ao chao e risca com as duas patas
    some = {**P((.02, 0, -.10, 0), None, (.03, 0, .05, 0)), 'pos': (0, 0, -.20 * pn.L), 'baixa': .16, 'tronco': (4, 0, 0), **N_(10), 'cabeca': (4, 0, 0), **C(10, 30), **CD(8, 10, 12)}; voa = {**P((-.02, .34, .42, 16), (-.02, .26, .30, 16), (0, 0, -.12, 12)), 'pos': (0, 0, .10 * pn.L), 'baixa': .02, 'quadril': (-6, 0, 0), 'tronco': (-6, 0, 0), **N_(-8), 'cabeca': (6, 0, 0), **C(-8, -26), **CD(-12, -10, -8)}
    risca = {**P((-.10, 0, .40, 0), (-.06, 0, .26, 0), (0, 0, -.14, 12)), 'pos': (0, 0, .26 * pn.L), 'baixa': .16, 'leva': .05, 'tronco': (6, 0, 0), **N_(6), 'cabeca': (-8, 0, 0), **C(16, 8), **CD(12, 14, 16)}
    return cena((0, Z), (.24, some), (.36, {**some, **C(14, 34)}), (.46, voa, 'bate'), (.55, risca, 'cai'), (.66, {**risca, 'baixa': .13, **C(-4, 0)}), (.84, {**Z, 'baixa': .08, **C(3, 4)}), (1, Z))
Q = Quatro(m, 13, {'pescoco': (1., 0, 0), 'vara': (1., 0, 1.), 'raio1': (0, 0, 1.2), 'raio2': (0, 0, 1.8), 'raio3': (0, 0, 1.2), 'penacho': (3, 0, 3), 'cauda1': (1.5, 0, 2), 'cauda2': (2.5, 0, 3), 'cauda3': (4, 0, 5), 'orelha': (1, 0, 1)}, dict(espera=2.8, andar=1.15, ataque=1.3), nuca=.3, queda='barriga', marcha='passo', cenas=dict(ataque=bote), deitado={**par('braco', -8, 0, 10), **par('antebraco', -8), **par('mao', 14), **par('coxa', 0, 0, 4), **par('canela', 0), **par('pe', 0), 'cabeca': (2, 16, 16), 'pescoco': (20, 6, 6)}, extra=dict(queda=lambda t: {k: tuple(x * float(np.interp(t, (.25, .55, 1), (0, 1, 1))) for x in v) if len(v) == 3 else quat((0, 0, 0)) for k, v in {**CD(34, 26, 22, 0, 16), 'penacho': (-26, 0, 0), 'vara': (14, 0, -42)}.items()}))
# natural: estica as patas a frente, achata o dorso sob a sombrinha e dobra a cauda sobre o flanco. reacao (passo proximo): recolhe as garras e vira so as orelhas
estica = {'@bE': (0, 0, .26, 0, 1), '@bD': (0, 0, .26, 0, 1), 'baixa': .20, 'pos': (0, 0, .02), 'tronco': (7, 0, 0), **N_(-6), 'cabeca': (-7, 0, 0), **C(12, -5), 'cauda1': (12, 0, 24), 'cauda2': (26, 0, 30), 'cauda3': (22, 0, 24), 'penacho': (-14, 0, 0)}
Q.gesto('natural', 96, (9, {'baixa': .02, 'tronco': (-3, 0, 0), 'cabeca': (4, 0, 0), **C(-5)}), (19, {'@bE': (0, .10, .13, 8, 1), 'baixa': .05, 'pos': (0, 0, -.04), 'cabeca': (4, 0, 0), **CD(5, 5, 6)}), (28, {'@bE': (0, 0, .26, 0, 1), '@bD': (0, .10, .13, 8, 1), 'baixa': .10, 'tronco': (3, 0, 0), **C(4), 'cauda1': (6, 0, 10), 'cauda2': (10, 0, 12)}), (42, {**estica, 'baixa': .18, 'cauda3': (14, 0, 12)}), (54, estica), (60, estica), (72, {**estica, 'baixa': .16, 'cabeca': (-12, 0, 0), 'cauda2': (20, 0, 20)}), (84, {'@bE': (0, .07, .12, 6, 1), '@bD': (0, 0, .13, 0, 1), 'baixa': .05, **C(-3), 'cauda1': (3, 0, 5)}), (90, {'@bD': (0, .06, .05, 6, 1)}))
vira_o = {'orelha_E': (0, 52, -10), 'orelha_D': (0, 34, 8), 'baixa': .03, **C(3)}
Q.gesto('reacao', 48, (4, {'orelha_E': (0, 26, -6)}, 'bate'), (12, vira_o), (22, {**vira_o, 'baixa': .05}), (32, {**vira_o, 'orelha_E': (0, 44, -4)}), (42, {'orelha_E': (0, 8, 0), 'baixa': .01}))
rec = lambda t: tuple(x * float(np.interp(t, (0, .12, .40, .72, .92, 1), (0, 0, 1, 1, 0, 0))) for x in (0, .034, -.115)); desliza_em(m, 'unhas', reacao=rec)
prumo(m, *C.gotas())
bigodes(m, A, [[(12, 376, 238), (30, 370, 248), (58, 372, 246)], [(12, 380, 238), (30, 381, 248), (54, 389, 244)]]); rv.separa_forro(m); rv.margem(m); pinta, MED = olho_g(m, A, PL, 'sombrisco', 27, 351, 17.5, 12, 24, 14)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_c(.55, 1.7, -.2, .62, .3), folga=2))
