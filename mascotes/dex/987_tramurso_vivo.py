"""987 Tramurso, jovem: urso de casaco de mechas curvado sobre o no que esta fazendo; mascara malva com crista de folhas, fitas vermelhas e dois carreteis ligados por um fio. Sem boca. Numero provisorio.
O volume mora em tramurso_corpo.py; cores, olho e gestos da familia em novelo_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from novelo_vivo import *
import tramurso_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); J = [(84, 276, 56), (108, 336, 88), (86, 372, 122)]
m = Mascote('Tramurso', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 390, -50), p(0, 350, -40), p(0, 280, 80), *(p(*q) for q in J), p(118, 392, -10), p(126, 420, 6), p(140, 440, 10))
for n_, pai, c, q in (('orelha', 'cabeca', (50, 262, 100), True), ('rabo', 'tronco', (110, 396, -100), True), ('fitaa1', 'tronco', (84, 262, 10), True), ('fitaa2', 'fitaa1', (166, 290, -160), True), ('fitac1', 'tronco', (-70, 176, 0), False), ('no', 'mao_D', (-30, 388, 164), False), ('carr', 'tronco', (-10, 190, -10), False), ('carra', 'carr', (-98, 78, 40), False), ('carrb', 'carr', (74, 84, -40), False)): m.osso(n_, pai, p(*c), q)
def osso(parte, nome, q):
    if parte == 'cabeca': return 'cabeca'
    if parte == 'braco': return 'braco' if q[1] < 350 else 'antebraco'
    return ('coxa' if q[1] < 400 else 'canela') if nome == 'coxa' else 'tronco'
AM, AR, AMO = (CR, CRE), (RX, RXE), (ML, MLE)
def cara_(t):
    a, Y, z = t.x / K, A.chao - t.y / K, t.z / K; t.cor(ML); t.cor(MLE, (t.n[..., 1] < -.35) | (t.oc > .55)); t.cor(ES, poli(a, Y, [(16, 306), (24, 290), (42, 276), (60, 268), (58, 288), (48, 306), (32, 314)]) & (z > 70)); t.cor(GAE, (np.hypot(a / 7, (Y - 318) / 4) < 1) & (z > 150)); return t.img
FO = dict(casaco1=u1('tronco', pelo_(9, lambda g: AMO if g < 10 else AM if g < 125 else AR, 3.1416), 1.), casaco2=u1('tronco', pelo_(9, lambda g: AMO if g < 10 else AR), 1.), casaco3=u1('tronco', pelo_(9, lambda g: AR, 1.6), .9), casaco4=u1('tronco', pelo_(9, lambda g: AR), .9), gola=u1('tronco', pelo_(11, lambda g: AR if g < 70 else AMO), .9), creme=u1('tronco', mecha_(*AM), .9), cauda=u1('rabo', mecha_(*AM), .9), pe=u1('pe', nuvem_(A, 'pe'), .9), punho=u1('antebraco', nuvem_(A, 'punho'), 1.), garra=u1('mao', garra_, .8), no=u1('no', rubro_, .8), nol=u1('no', rubro_, .7), crista=u1('cabeca', mecha_(ML, MLE), 1.1), orelha=u1('orelha', mecha_(ML, MLE), 1.), ombro=u1('braco', mecha_(*AMO), .9), fitaa=u1('tronco', rubro_, .8), fitab=(('fitaa1', 'fitaa2'), (.55,), rubro_, .8), fitac=u1('fitac1', rubro_, .8), ponte=(('carra', 'carr', 'carrb'), (.25, .75), duo(c1('fffaf4'), CRE), .6), **roda('carra', 'a'), **roda('carrb', 'b'))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara_, 2.), corpo=(roxa_, .5), braco=(malva_, .8)), FO)
d_ = lambda a, b: tuple(uni(V(*p(*b)) - V(*p(*a)))); REP = (d_(J[0], J[1]), d_(J[1], J[2])); seg = lambda *k: {**dois(m, *REP), **{o: v for x in k for o, v in x.items()}}; CR_ = lambda x, a=0, b=0: {'carr': (x, a, 0), 'carra': (0, 0, b), 'carrb': (0, 0, -b)}
def chicote(Z, pn):                                                        # recolhe o laco ao peito, firma as patas e chicoteia com as duas maos
    arma = seg(dois(m, (.55, -.10, .10), (-.35, .55, .75)), {**pes((.05, 0, .08, 0), (.08, 0, -.12, 6)), 'baixa': .12, 'tronco': (-13, 0, 0), 'cabeca': (12, 0, 0), 'no': (-30, 0, 0), **CR_(-20, 0, 10)})
    bate_ = seg(dois(m, (.20, -.18, .96), (-.12, -.20, .97)), {**pes((.08, 0, .22, 0), (.10, 0, -.20, 12)), 'baixa': .16, 'leva': .10, 'tronco': (11, 0, 0), 'cabeca': (-42, 0, 0), 'no': (-78, 0, 0), **CR_(26, 0, -8)})
    return cena((0, Z), (.25, arma), (.35, {**arma, 'tronco': (-16, 0, 0)}), (.44, bate_, 'bate'), (.54, {**bate_, 'no': (-52, 0, 0)}), (.66, {**bate_, 'leva': .05, 'no': (-24, 0, 0)}), (.86, {**Z, 'baixa': .08}), (1, Z))
anima_bipede(m, REP, queda='joelho', passo=20, mexe={'rabo': (3, 5, 4), 'fitaa1': (3, 0, 4), 'fitaa2': (5, 0, 6), 'fitac1': (4, 0, 5), 'orelha': (0, 0, 2), 'carr': (3, 2, 2), 'no': (3, 0, 2)}, cenas=dict(ataque=chicote), troca=dict(espera=lambda f: seg(), andar=lambda f: seg({'tronco': (3 + 2 * S(f, 2), 5 * S(f, 1, .25), -5 * S(f)), 'cabeca': (-2, -3 * S(f, 1, .25), 3 * S(f))})), extra=dict(queda=lambda t: {'carr': (float(np.interp(t, (0, .3, .55, 1), (0, -10, 30, 30))), 0, 0)}), tempos=dict(espera=2.9, andar=1.0, ataque=1.2))
# natural: prende o fio sob uma pata, puxa a alca com a outra e aperta o no com os dentes. reacao (no frouxo): inclina as orelhas, fareja o no e refaz a alca
a_ = lambda l, c, f: aponta(m, l, c, f)
gesto_ = lambda **k: k
puxa = lambda x: {'braco_E': (0, x * 1., x * 1.3), 'antebraco_E': (0, x * .8, 0), 'mao_E': (0, 0, x * .5)}
prende = {'tronco': (6, 4, 0), 'cabeca': (6, 6, -4), 'braco_D': (9, 0, 0), 'mao_D': (8, 0, 0)}
gesto(m, 'natural', 96, (19, {**prende, **puxa(3)}), (34, {**prende, **puxa(24), 'cabeca': (4, 14, -6), **CR_(0, 0, 14)}), (46, {**prende, **puxa(9)}), (55, {**prende, **puxa(6), 'tronco': (13, 0, 0), 'cabeca': (24, 0, 7), 'braco_D': (-10, 0, 0), 'no': (-6, 0, 0), **CR_(-8)}), (59, {**prende, **puxa(12), 'tronco': (12, 0, 0), 'cabeca': (12, 0, -11), 'braco_D': (-10, 0, 0), **CR_(-10, 0, 10)}, 'bate'), (63, {**prende, **puxa(6), 'tronco': (13, 0, 0), 'cabeca': (23, 0, 7), 'braco_D': (-10, 0, 0)}), (76, {'tronco': (-3, 0, 0), 'cabeca': (-6, 0, 0), **puxa(4)}))
fareja = {'tronco': (11, 0, 0), 'cabeca': (20, 0, 10), 'orelha_E': (10, 0, 16), 'orelha_D': (10, 0, -16), 'no': (10, 0, 6)}
gesto(m, 'reacao', 48, (6, {'cabeca': (-4, -8, 8), 'orelha_E': (-8, 0, -10), 'orelha_D': (-8, 0, 10), 'no': (9, 0, 0)}, 'bate'), (18, fareja), (22, {**fareja, 'cabeca': (22, 0, 10)}), (28, {**fareja, 'cabeca': (18, 3, 8), **puxa(20)}), (36, {'cabeca': (6, 0, 0), **puxa(8)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = fenda(m, A, 'cabeca', 'tramurso', 36, 293, 10, 16, -28, -10, PL=PL, solta=(.7, .4, 1.3), sobe=.006, oval=True)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_n(.35), folga=2))
