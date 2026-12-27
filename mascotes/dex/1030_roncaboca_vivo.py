"""1030 Roncaboca, crianca: sapinha roxa sentada, com duas bochechas de gomos do tamanho da cabeca, amarradas atras por um laco amarelo. Ri e ronca de olhos fechados. Boca pequena, pintada. Numero provisorio.
O volume mora em roncaboca_corpo.py; cores, olho e movimento da familia em fole_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from fole_vivo import *
import roncaboca_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Roncaboca', (1024, 1024), 15000, min_tri=300)
patas_(m, quadril=p(0, 372, -110), tronco=p(0, 350, -20), cabeca=p(0, 262, 10), braco=p(126, 330, 56), antebraco=p(134, 384, 90), mao=p(134, 434, 142), coxa=p(158, 356, -140), canela=p(182, 404, -158), pe=p(192, 440, -112))
m.osso('base', 'tronco', p(0, 450, -30))
for n_, pai, c in (('buf', 'cabeca', (120, 222, 70)), ('bufa', 'buf', (147, 180, 78)), ('bufb', 'buf', (147, 264, 78)), ('laco', 'buf', mc.NL)): m.osso(n_, pai, p(*c), True)
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'corpo': return 'tronco'
    if parte == 'maos': return 'pe' if z < 0 else 'mao'
    return (nome if nome in ('coxa', 'canela') else 'braco' if Y < 360 else 'antebraco')
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.42) & (Y > 300) | (Y > 372 + .02 * z)); c = (z > 0) & poli(b, Y, [(-1, 254), (0, 254), (52, 300), (101, 350), (94, 386), (66, 432), (50, 462), (-1, 462)]); t.cor(CM, c); t.cor(CME, c & (Y > 356 + .26 * b)); t.cor(CML, c & (b < 1.5)); f = z > 120
    t.cor(LIN, f & (np.hypot(b / 20.5, (Y - 170) / 35.5) < 1)); t.cor(BO, f & (np.hypot(b / 17, (Y - 170) / 32) < 1)); t.cor(LI_, f & (np.hypot(b / 17, (Y - 170) / 32) < 1) & (np.hypot(b / 13.5, (Y - 190) / 21) < 1)); junta(t, a, Y, z, (162, 385, -150), (70, 73, 71)); return t.img
def pernas_(t): t.cor(RX); t.cor(RXE, t.n[..., 1] < -.32); return t.img
FO = dict(melao=u1('buf', melao_(9), 1.1), coto=u1('buf', liso(RS_, RSE, -.3), .8), laco=u1('laco', ouro_s, .9), lacon=u1('laco', ouro_s, .8))
PL = A.monta(m, mc.TRI, osso, dict(corpo=(corpo_, 1.5), pernas=(pernas_, .9), maos=(pata_t(PT, PTE, RSL), 1.3)), FO)
pesap(m, A, PL, 'corpo', ('tronco', 'cabeca', 'quadril', 'base'), lambda a, Y, z: (lambda c, q, b: [c, (1 - c) * q * (1 - b), b])(suave_((296 - Y) / 110) * suave_((z + 90) / 150), suave_((-z + 10) / 170), suave_((Y - 360) / 80)))
pesos(m, A, 'buf', ('buf', 'bufa', 'bufb'), lambda a, Y, z: [suave_((226 - Y) / 95), suave_((Y - 218) / 95)])
CHEIA = [('buf', (.115, .0, .060), 0), ('bufa', (.02, .085, .03), .01), ('bufb', (.02, -.055, .03), .01), ('laco', (.055, .0, -.075), .02)]
LA = lambda x=0, y=0, z=0: par_('laco', x, y, z)
def golpe(Z, pn, P):                                                       # enche as duas bochechas, encolhe e dispara o ronco para a frente
    enche = {**P((.10, 0, .10, 0), None, (.08, 0, .06, 0)), 'pos': (0, 0, -.14), 'baixa': .10, 'quadril': (-3, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (-9, 0, 0), **LA(0, 0, 10)}
    ronca = {**P((.10, 0, .60, 0), (.10, 0, .60, 0), (.06, 0, -.40, 14)), 'pos': (0, 0, .13), 'baixa': .30, 'quadril': (5, 0, 0), 'tronco': (5, 0, 0), 'cabeca': (4, 0, 0), **LA(0, -40, -14)}
    treme = [(.55 + .035 * i, {**ronca, 'cabeca': (4, 0, 2.5 * (-1) ** i), **LA(0, -40 + 14 * (-1) ** i, -14 + 10 * (-1) ** i)}, 'reto') for i in range(5)]
    return cena((0, Z), (.24, enche), (.38, {**enche, 'pos': (0, 0, -.17), 'tronco': (-8, 0, 0)}), (.51, ronca, 'bate'), *treme, (.88, {**Z, 'baixa': .10, **LA(0, 6, 3)}), (1, Z))
Q = Quatro(m, 26, {'laco': (4, 5, 5)}, dict(espera=2.8, andar=.95, ataque=1.4), nuca=.35, marcha='trote', cenas=dict(ataque=golpe, queda=lambda Z, pn, P: murcha(Z, P, pn.L, .30, .95, 12, 6, **LA(0, -10, -16))))
# natural: enche uma bochecha de cada vez, segura e solta um ronco que sacode os lacos. reacao (piada): ri e solta dois sopros desiguais
cala = {'baixa': .10, 'tronco': (-4, 0, 0), 'cabeca': (-6, 0, 0)}
ronco = {'baixa': .30, 'tronco': (5, 0, 0), 'cabeca': (6, 0, 0)}
Q.gesto('natural', 84, (8, {'tronco': (2, 0, 0), 'cabeca': (4, 0, 0)}), (17, {'cabeca': (-3, 0, 9), 'tronco': (-2, 0, 3)}), (25, {'cabeca': (-4, 0, 8), 'tronco': (-2, 0, 3)}), (35, {**cala, 'cabeca': (-5, 0, -4)}), (47, {**cala, **LA(0, 0, 8)}), (53, {**cala, 'cabeca': (-8, 0, 0), **LA(0, 0, 9)}), *[(57 + 3 * i, {**ronco, 'cabeca': (6 - i * .6, 0, (3.2 - .4 * i) * (-1) ** i), **LA(0, (-26 + 3 * i) + (16 - 2 * i) * (-1) ** i, (14 - 2 * i) * (-1) ** i)}, 'reto') for i in range(6)], (78, {'cabeca': (1, 0, 0), **LA(0, 3, 2)}))
Q.gesto('reacao', 42, (4, {'cabeca': (-9, 0, 0), 'tronco': (-3, 0, 0), 'baixa': -.02}, 'bate'), (8, {'cabeca': (2, 0, 3), 'baixa': .22}), (12, {'cabeca': (-7, 0, -3), 'baixa': .02}), (15, {'cabeca': (-4, 4, 5), 'baixa': .10}), (19, {'tronco': (3, 5, 0), 'cabeca': (3, 13, 7), 'baixa': .24, 'laco_E': (0, -34, -12)}, 'bate'), (25, {'cabeca': (-4, -4, -4), 'baixa': .06}), (29, {'tronco': (2, -3, 0), 'cabeca': (2, -9, -6), 'baixa': .18, 'laco_D': (0, 22, 8)}, 'bate'), (35, {'cabeca': (-2, 2, 1), 'baixa': .03}))
infla(m, CHEIA, espera=lambda t: (.14 * S(t, 1, 0), .14 * S(t, 1, -.08) + .068), andar=lambda t: (.16 * S(t, 2), .16 * S(t, 2, .5)), vitoria=lambda t: (.45 + .45 * S(t, 2, -.25), .45 + .45 * S(t, 2, .25)), ataque=chaves((0, 0), (.24, .9), (.38, 1.25), (.51, -.55), (.70, -.35), (.88, .12), (1, 0)), dano=chaves((0, 0), (.13, -.5), (.42, .35), (.66, -.1), (1, 0)), queda=chaves((0, 0), (.10, -.4), (.30, .5), (.52, -.7), (.62, -.2, -.5), (.75, -.45), (1, -.45)),
      natural=chaves((0, 0), (.09, -.15), (.21, .95, -.1), (.31, 1.0, 0), (.43, 1.05, .95), (.56, 1.15), (.64, 1.18), (.70, -.35), (.77, -.10), (.84, -.30), (.93, .08), (1, 0)), reacao=chaves((0, 0), (.09, .5), (.19, .1), (.30, .8, .5), (.42, 1.1, .6), (.48, -.45, .7), (.60, 0, .75), (.70, .1, -.35), (.86, .05), (1, 0)))
assoalho(m); rv.separa_forro(m); rv.margem(m); pinta, MED = olho_s(m, A, PL, 'roncaboca', 101, 92, 43, 21, 0, z1=260, grosso=.052, solta=(1.15, .5, 1.), sobe=3., malha=(13, 9))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_s(1.), folga=2))
