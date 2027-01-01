"""1076 Fiapoente, crianca: fita com duas cabecas; a de capuz vigia e a outra dorme no chao. Dividido: um quer ir e o outro so quer cama. Nome da ficha e numero provisorio.
O volume mora em fiapoente_corpo.py; cores em seda_vivo.py; movimento em fita.py (dois apoios: a barriga e o queixo que dorme; um segura enquanto o outro e levado)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from seda_vivo import *
from seda import em
import fiapoente_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Fiapoente', (1024, 1024), 20000, min_tri=300); B = 'corpo_'
JT = [.50, .36, .27, .17]; JF = [.60, .72, .84, .93]; S0 = .52             # lugar das juntas na fita: T sobe para a acordada, F desce para a que dorme
m.osso('quadril', None, p(*em(A, B, S0))); ant = 'quadril'
for i, s in enumerate(JT): m.osso(f'tr{i}', ant, p(*em(A, B, s))); ant = f'tr{i}'
m.osso('cabeca', ant, p(0, 112, -88)); ant = 'quadril'
for i, s in enumerate(JF): m.osso(f'fr{i}', ant, p(*em(A, B, s))); ant = f'fr{i}'
m.osso('cabeca2', ant, p(-110, 400, 186)); m.osso('aba', 'cabeca', p(74, 72, -80), True); m.osso('fitaa', 'tr3', p(0, 192, -104)); m.osso('fitab', 'cabeca2', p(-186, 392, 190)); m.osso('fitac', 'cabeca2', p(-34, 392, 190))
def cranio_t(t): a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .46; t.cor(FC); t.cor(FCE, s); q = Y < 74 - .9 * (b - 12) + .35 * (z - 20); t.cor(FT, (Y < 88 - .75 * b - .10 * (z - 20)) & (z < 52)); t.cor(FV, (Y > 118 + .22 * z) & (z < 26)); t.cor(FVE, (Y > 118 + .22 * z) & (z < 26) & s); t.cor(TT, (np.hypot(b - 7, Y - 92) < 1.6) & (z > 60)); return t.img
def sono_t(t):
    a, Y, z = P_(A, t); a = -abs(a); d = abs(a + 110); s = t.n @ SD > .50; t.cor(FC); t.cor(FCE, s | (Y > 452)); v = (Y < 366 - .62 * d + .32 * (260 - z)) & (Y < 410) & (d < 60 + .3 * (240 - z)); v &= Y < 392; t.cor(FT, v); t.cor(FTE, v & (d > .62 * (300 - z))); t.cor(FVE, z < 156); t.cor(COB, (np.hypot((d - 56) / 13, (Y - 432) / 7) < 1) & (z > 240))
    for e in (1, -1): dorme(t, a, Y, z, (-110 + e * 38, 415, 300), (.42 * e, .05, .9), 21, .24, .10, 0)
    sorriso(t, a, Y, z, (-110, 440, 320), (0, 0, 1), 11); return t.img
creme = lambda s, x: (s > .19 + .10 * x) & (s < .60 + .07 * x) & (x > -.72 + 1.6 * np.clip(.30 - s, 0, 1))
def aba_t(t): s = t.n @ SD > .45; t.cor(FT); t.cor(FTE, s | (t.n[..., 2] < -.2)); q = (np.sin(2 * np.pi * t.u) > -.1) & (abs(t.x) / K < 62 + 6 * np.sin(np.pi * t.v)) & (t.n[..., 2] > .05); t.cor(FC, q); t.cor(FCE, q & s); return t.img
FO = {B: (('quadril',), (), banda_t(A, B, creme, [(.40, .1, 34, .46, False)]), 2.0), 'capuz': u1('cabeca', fita_, 1.2), 'abaa': u1('aba', aba_t, 1.2), 'abab': u1('cabeca', creme_, 1.), **lacos_s('tr3', 'la', solto='fitaa'), **lacos_s('cabeca2', 'lb', solto='fitab'), **lacos_s('cabeca2', 'lc', solto='fitac')}
PL = A.monta(m, mc.TRI, lambda parte, *q: 'cabeca2' if parte == 'sono' else 'cabeca', dict(corpo=(cranio_t, 1.8), sono=(sono_t, 1.8)), FO)
veste(m, A, {B: (['tr3', 'tr2', 'tr1', 'tr0', 'quadril', 'fr0', 'fr1', 'fr2', 'fr3'], [0, .17, .27, .36, .50, .60, .72, .84, .93])})
M = Fita(m, leve=('fita',), cadeias={'T': ([f'tr{i}' for i in range(4)], 'cabeca', [1, .9, .7, .35, .1]), 'F': ([f'fr{i}' for i in range(4)], 'cabeca2', [1, .6, .3, .1, 0])}, cabecas={'cabeca': .9, 'cabeca2': 1.}, molas={'aba': (2.8, .28, 14), 'fitaa': (2.2, .2, 26), 'fitab': (2.4, .2, 24), 'fitac': (2.4, .2, 24)}); no = M.no
def A1(x=0, y=0, z=0): return {**J('T', 4, x, y, z), **J('T', 3, .6 * x, .6 * y, .6 * z), **J('T', 2, .25 * x, .28 * y, .25 * z), **J('T', 1)}      # leva a cabeca acordada; a curva acompanha
def B1(x=0, y=0, z=0, h=0.): return {**J('F', 4, x, y, z), **J('F', 3, .9 * x, .9 * y + .5 * h, .9 * z), **J('F', 2, .6 * x, .5 * y + h, .6 * z), **J('F', 1, .25 * x, .2 * y + .5 * h, .25 * z)}      # leva a que dorme; h = altura da corcova
def olha_(t): f = lambda a, b: float(s_((t - a) / b)); u = f(.12, .08) - f(.48, .08); v = f(.50, .08) - f(.86, .08); return M.soma(CB(-4 * u, 26 * u - 24 * v, 5 * u - 4 * v), A1(.018 * u - .018 * v, .008 * u, 0))
s_ = suave_; esp = lambda t: M.soma({**no, **A1(.004 * S(t, 1), .007 * S(t, 1, -.05), 0), **B1(0, .0025 * S(t, 1, -.2), 0, .008 * S(t, 1, -.15)), **C2(1.8 * S(t, 1, -.2), 0, 1. * S(t, 1))}, olha_(t)); Z = esp(0)
def andar(t):                                                              # barriga e queixo revezam o chao; a corcova sobe quando os dois se aproximam
    y1, z1 = pisada(t, .20, .030, .60); y2, z2 = pisada(t + .5, .20, .036, .60); g = (z1 - z2) / .2; return M.soma({**no, **PO(.012 * S(t, 1, .2), y1, z1), **B1(0, y2, z2, .050 * g)}, A1(.022 * S(t, 1, .1), .010 * S(t, 2, .1), .018 * S(t, 1, .1)), CB(2 * S(t, 2), 3 * S(t, 1, .2), 0), C2(-9 * np.clip(y2 / .036, 0, 1), 0, 2.5 * S(t, 1)))
arma = {**no, **A1(.02, -.03, -.13), **CB(-9), **B1(0, 0, 0, .01), **PO(0, 0, -.01)}; vai = {**no, **estica(M, 'T', -.03, -.13, .35, (0, -.03, -.09)), **CB(9), **PO(0, 0, .03), **B1(0, 0, 0, -.02)}
ataque = cena((0, Z), (.32, arma), (.43, {**arma, **A1(.02, -.04, -.15), **CB(-12)}), (.54, vai, 'bate'), (.62, {**vai, **estica(M, 'T', -.03, -.14, .36, (0, -.03, -.09)), **CB(12)}), (.78, {**no, **A1(0, -.02, .03), **CB(-4), **C2(-3), **B1(0, .004, 0, .012)}), (1, Z))
bate = {**no, **A1(-.05, -.01, -.12), **CB(-16, 14, 12), **PO(-.01, 0, -.02), **B1(0, .010, -.01, .03), **C2(-6, 5, 3)}
dano = cena((0, Z), (.16, bate, 'bate'), (.38, {**no, **A1(.05, -.07, -.03), **CB(14, -9, -9), **B1(0, 0, 0, -.012), **C2(3, -2, 0)}), (.62, {**no, **A1(-.018, .004, -.02), **CB(-4, 4, 4), **B1(0, 0, 0, .01)}), (.82, {**no, **A1(.006, -.004, 0), **CB(1.5)}), (1, Z))
def vitoria(t): e = S(t, 1); h = abs(e); return M.soma({**no, **A1(.075 * e, .055 * h - .03 * (1 - h) ** 2, .02 * h)}, B1(0, .012 * h ** 2, 0, .045 * h), CB(-9 * h, 10 * e, 13 * e), C2(-4 * h, 0, 5 * e))
fim = {**no, **A1(.10, -.500, .21), '@T3': (.16, -.30, .03, 0, 1), '@T2': (.10, -.12, .02, 0, 1), **CB(7, 16, 20), **B1(0, 0, 0, -.055), **C2(2, 0, -2)}
queda = cena((0, Z), (.12, bate, 'bate'), (.30, {**no, **A1(.06, -.06, .02), **CB(12, 0, -12), **B1(0, 0, 0, .01)}), (.44, {**no, **A1(-.04, -.05, .03), **CB(5, 0, 12), **B1(0, 0, 0, .0)}), (.62, {**fim, **CB(16, 16, 22)}, 'cai'), (.70, {**fim, **A1(.10, -.475, .20), '@T3': (.16, -.28, .03, 0, 1), '@T2': (.10, -.11, .02, 0, 1), **CB(2, 16, 17)}, 'bate'), (.80, fim, 'cai'), (1, fim))
M.faz(dict(espera=3.2, andar=1.1, ataque=1.2, dano=1., vitoria=1.4, queda=2.), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: tenta espiar longe, sente a outra dormir e afrouxa a fita. reacao (ruido subito): a acordada vira para a fonte, a outra se encolhe
longe = {**A1(.01, .075, .06), **CB(-9, 10, 0), **B1(0, .014, -.006, .04), **C2(-7, 0, 4)}
M.gesto('natural', 84, (9, {**A1(0, -.03, -.02), **CB(6)}), (17, {**A1(0, -.035, -.02), **CB(4, 8)}), (28, longe), (36, {**longe, **CB(-9, -14, 0)}), (42, {**A1(-.03, .02, .05), **CB(12, -30, -8), **B1(0, .006, 0, .02), **C2(-2, 0, 6)}), (47, {**A1(-.05, -.05, .07), **CB(24, -36, -12), **B1(0, 0, 0, -.01), **C2(2, 0, 3)}), (53, {**A1(-.05, -.05, .07), **CB(24, -36, -12), **B1(0, 0, 0, -.01), **C2(2, 0, 3)}), (68, {**A1(-.015, -.045, .01), **CB(8, -14, -4), **B1(0, 0, 0, -.022)}))
alerta = {**A1(.045, .035, -.04), **CB(-7, 44, 6), **B1(.006, .002, -.022, .026), **C2(9, -8, -7)}
M.gesto('reacao', 42, (4, {**A1(.02, .025, -.03), **CB(-10, 26, 0), **B1(0, .010, -.01, .02), **C2(-5)}, 'bate'), (11, alerta), (19, {**alerta, **CB(-7, 48, 8), **C2(10, -8, -9)}), (24, {**alerta, **C2(10, -8, -5)}), (33, {**A1(.012, .01, 0), **CB(-2, 16, 2), **C2(3, -2, 0)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_u(m, A, PL, 'fiapoente', (33, 89, 30), (.50, .10, .86), 25, 20, 20, iris=BRASA, volta='fdebc8', w=.46, fecha=10)
print('fita: falta', round(M.solto, 4))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p4(.6, 1.35, 1., 0.), folga=2))
