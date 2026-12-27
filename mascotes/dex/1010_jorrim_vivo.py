"""1010 Jorrim, crianca: tartaruguinha de olhar atrevido, casco azul com tiras douradas e barra fofa de sal, dois tubos como fonte e nadadeiras creme. Brincalhao. Sem boca aberta. Numero provisorio.
O volume mora em jorrim_corpo.py; cores, olho e gestos da familia em mare_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from mare_vivo import *
import jorrim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); TB = {'a': ((82, 214, -46), (82, 34, -48)), 'b': ((-82, 214, 44), (-82, 40, 46))}
m = Mascote('Jorrim', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 350, -20), 0), ('casco', 'quadril', (0, 310, 0), 0), ('pescoco', 'quadril', (0, 360, 90), 0), ('cabeca', 'pescoco', (0, 350, 150), 0), ('rabo', 'quadril', (0, 366, -170), 0), ('tuba', 'casco', TB['a'][0], 0), ('tubb', 'casco', TB['b'][0], 0), ('coxaf', 'quadril', (100, 344, 34), 1), ('pef', 'coxaf', (232, 462, 136), 1), ('coxat', 'quadril', (86, 400, -84), 1), ('pet', 'coxat', (88, 474, -84), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def osso(parte, nome, q):
    if parte == 'cabeca': return 'cabeca' if nome != 'pescoco' else 'pescoco' if q[2] > 120 else 'quadril'
    return 'coxat' if nome == 'pe' and q[1] < 440 else 'pet' if nome == 'pe' else 'rabo' if nome == 'rabo' and q[2] < -170 else 'quadril'
def cara(t): a, Y, z = P_(A, t); a = abs(a); t.cor(AZ_); t.cor(AZS, (t.n[..., 1] < -.35) | t.eh('pescoco') & (z < 150)); b = (z > 196 + a * .25) & (Y > 349 + 15 * (a / 46) ** 1.4) & (a < 50); t.cor(SA, b); t.cor(SAE, b & ((t.n[..., 1] < -.42) | (Y > 384))); return t.img
def corpo_(t): a, Y, z = P_(A, t); t.cor(AZS); t.cor(LI, t.eh('barriga') & (Y > 384)); t.cor(LIE, t.eh('barriga') & (Y > 384) & (t.n[..., 1] < -.80)); t.cor(AZ_, t.eh('rabo') & (z < -176)); t.cor(CASE, (t.oc > .62)); return t.img
FO = dict(casco=u1('casco', casco_, 1.), barra=u1('casco', espuma_, .8), ouro=u1('casco', ouro_t, .6), nada=(('coxaf', 'pef'), (.62,), nada_(), 1.1), **tubos_f('a', 'b'))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara, 1.9), corpo=(corpo_, .8)), FO); N_ = lambda x, y=0, z=0: {'pescoco': (x, y, z)}; RA = lambda x, y=0: {'rabo': (x, y, 0)}
M = Mare(m, A, ['f_E', 'f_D', 't_E', 't_D'], {'f_E': 0, 't_D': .1, 'f_D': .5, 't_E': .6}, .115, TB, lambda t, f: {'rabo': (0, 3 * f * S(t, 1, .1), 0), 'pescoco': (.8 * f * S(t, 1, .1), 0, 0)})
def golpe(Z):                                                              # abaixa o peito, aponta os dois tubos e dispara um depois do outro, com o coice de cada jato
    mira = {**M.abre(.02), 'pos': (0, -.02, -.05), 'quadril': (13, 0, 0), **N_(-10), 'cabeca': (-8, 0, 0), **M.tomba(20), **M.todos(-.03)}; q = lambda k, s: {**mira, 'pos': (0, -.012, -.09), 'quadril': (9, s * 6, s * 4), **M.tomba(28), **M.pulso(**{k: .055, ('b' if k == 'a' else 'a'): -.03})}
    return cena((0, Z), (.22, {**M.no, 'pos': (0, .015, -.02), 'quadril': (-6, 0, 0), **M.todos(.03), **M.tomba(-8)}), (.36, mira), (.46, q('b', -1), 'bate'), (.56, mira), (.66, q('a', 1), 'bate'), (.78, mira), (1, Z))
M.clipes(dict(espera=2.6, andar=.9, ataque=1.4, dano=.9, vitoria=1.3, queda=1.9), golpe, .55, vit=lambda t, h, g: {**M.pulso(a=.05 * max(0, S(t, 1)), b=.05 * max(0, -S(t, 1))), **RA(8 * h, 14 * S(t, 2))}, fim={**M.tomba(6, 9), **M.todos(-.035), **N_(3), 'cabeca': (2, 9, 6), **RA(-6)}, dor={**M.tomba(-12), **M.todos(-.03), **N_(-8)})
# natural: alterna a pressao dos dois tubos como uma fonte e acompanha as gotas com a cabeca. reacao (outra fonte): dois pulsos curtos e um longo
F = lambda k, v=.055, y=0, x=-14: {**M.pulso(**{k: v, ('b' if k == 'a' else 'a'): -.028}), 'quadril': (-2, 0, 3 if k == 'b' else -3), **N_(x * .5, y * .5), 'cabeca': (x * .6, y * .6, 0)}
M.gesto('natural', 84, (8, {**M.todos(-.03), 'pos': (0, -.02, 0), 'quadril': (3, 0, 0)}), (17, F('a', .05, 14)), (24, {**F('a', .01, 22, 8)}), (32, F('b', .05, -14)), (39, {**F('b', .01, -22, 8)}), (47, {**F('a', .062, 20, -20), '@f_D': (0, .05, .02, 10, 1)}), (53, {**F('a', .058, 26, -14), '@f_D': (0, .06, .03, 12, 1)}), (61, {**F('a', .0, 30, 14), 'pos': (.01, -.02, .01)}), (70, {**M.todos(.02), **N_(-5), 'cabeca': (-4, 0, 6)}), (77, {**M.todos(-.01)}))
u_ = lambda v, x: {**M.todos(v), **M.tomba(-x), **N_(-x * .8), 'cabeca': (-x * .5, 0, 0), 'pos': (0, v * .25, 0)}
M.gesto('reacao', 42, (4, {'cabeca': (-3, 14, 5), **N_(-3, 8)}), (7, u_(.042, 4), 'bate'), (10, u_(-.02, 0)), (13, u_(.042, 4), 'bate'), (16, u_(-.028, -2)), (19, u_(.072, 9), 'bate'), (29, u_(.066, 10)), (36, u_(-.012, -2)))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_m(m, A, PL, 'jorrim', 46, 334, 24, 21, 18, 8, longe=5., aperta=(1., .95), pup=(.22, .58))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_m(.62, 1.5, .62, .6), folga=2))
