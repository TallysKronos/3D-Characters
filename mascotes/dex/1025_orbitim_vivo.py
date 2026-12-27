"""1025 Orbitim, bebe: bolha verde flutuante de cabeca branca, gola azul e um rabo-mangueira que termina em canhao. Nome e numero provisorios.
O volume mora em orbitim_corpo.py; cores, olho e canhao da familia em astro_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from astro_vivo import *
import orbitim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Orbitim', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 337, 0), 0), ('cabeca', 'quadril', (0, 250, 0), 0), ('orelha', 'cabeca', (54, 98, -44), 1), ('pata', 'quadril', (66, 280, 30), 1), ('rab1', 'quadril', (20, 314, -88), 0), ('rab2', 'rab1', (90, 297, -136), 0), ('rab3', 'rab2', (166, 290, -172), 0), ('rab4', 'rab3', (170, 358, -165), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
def cara_(t):
    a, Y, z = P_(A, t); b = abs(a); pele_a(t, 9); t.cor(ALE, (Y > 226 + .0009 * b * b) & (t.n[..., 1] < -.2)); f = z > 0
    risco_p(t, A, PL['cabeca'], [(66, 184), (74, 204), (73, 222), (62, 243)], 5.2); risco_p(t, A, PL['cabeca'], [(39, 99), (44, 95.5), (50, 94.5), (56, 96), (61, 100)], 1.8, PT_)
    t.cor(PT_, f & (Y < 176) & (np.hypot((b - 63) / 32, (Y - 153) / 37.5) < 1)); t.cor(PT_, f & poli(b, Y, [(84, 134), (92, 148), (108, 153), (98, 160), (88, 168)])); t.cor(PT_, f & (np.hypot(b / 10.8, (Y - 197) / 19.5) < 1)); q = t.eh('boca') | (f & (np.hypot(b / 8.8, (Y - 197) / 17.4) < 1)); t.cor(RO1, q); t.cor(RO2, q & (Y > 192 + .04 * b * b)); return t.img
def bola_v(t):
    a, Y, z = P_(A, t); t.cor(LM); t.cor(LME, (Y > 392 - .0045 * (a + 14) ** 2 - .12 * z) & (Y > 330)); t.cor(LME, Y < 280)
    for x, y, w, h, g in ((-38, 316, 25, 17, 46), (-22, 353, 7.5, 7.5, 0)): c, s = np.cos(np.radians(g)), np.sin(np.radians(g)); u, v = (a - x), (Y - y); t.cor(BCO, (z > 0) & (np.hypot((u * c - v * s) / w, (u * s + v * c) / h) < 1))
    s = (z < -28) & (np.hypot(a / 60, (Y - 296) / 52) < 1); t.cor(AL, s); t.cor(ALE, s & (t.n[..., 1] < -.15)); return t.img
FO = dict(orelha=u1('orelha', branca_, .9), bola=u1('quadril', bola_v, 1.1), colar=u1('quadril', azul_l, .9), pata=u1('pata', branca_, .9), rabo=u1('rab1', branca_, .9), canor=u1('rab4', cano_a(A, *mc.CAN[:2], (.72,), .02), .9), bocar=u1('rab4', boca_a(A, *mc.CAN, ((.66, .075),)), 1.4))
PL = A.monta(m, mc.TRI, lambda parte, nome, q: 'cabeca' if parte == 'cabeca' else 'quadril', dict(cabeca=(cara_, 1.8)), FO)
cadeia(m, 'rab1', [(0, 'rab1'), (.16, 'rab1'), (.40, 'rab2'), (.70, 'rab3'), (.97, 'rab4'), (1, 'rab4')])
M = Maquina(m, {}); no = M.no; F0 = .10
RB = lambda a=0, b=0, c=0, d=0, y=0, z=0: {'rab1': (a, y * .5, z * .5), 'rab2': (b, y, z), 'rab3': (c, y, z), 'rab4': (d, y, z)}; OR = lambda x=0, z=0: par_('orelha', x, 0, z); PA = lambda x=0, y=0, z=0: par_('pata', x, y, z); CB = lambda x=0, y=0, z=0, h=0.: {'cabeca': (x, y, z), **D_('cabeca', 0, h, 0)}
esp = lambda t: {**no, 'salto': F0 + .022 * S(t), 'quadril': (2 * S(t, 1, .2), 0, 2.5 * S(t, 1, .1)), **CB(-2 * S(t, 1, .1), 4 * S(t, 1, .3), 2 * S(t, 1, .2)), **OR(3 * S(t, 1, -.1), 2 * S(t, 1, -.1)), **PA(4 * S(t, 2, .1)), **RB(2 * S(t, 1, -.05), 3 * S(t, 1, -.12), 4 * S(t, 1, -.2), 4 * S(t, 1, -.28), 3 * S(t, 1, -.1))}; Z = esp(0)
andar = lambda t: {**esp(t), 'salto': F0 + .05 * S(t, 1, .1), 'quadril': (13 + 4 * S(t), 0, 6 * S(t, 1, .2)), **CB(-9 - 3 * S(t, 1, -.1), 0, -4 * S(t, 1, .2)), **OR(-12 + 6 * S(t, 1, -.15), 0), **RB(8 * S(t, 1, -.1), 10 * S(t, 1, -.2), 10 * S(t, 1, -.3), 8 * S(t, 1, -.4))}
# golpe: passa o rabo por baixo do corpo, aponta para a frente e o coice joga a bolha para tras
arma = {'salto': .15, 'pos': (0, 0, -.05), 'quadril': (-12, 8, 0), **CB(4, -6), **OR(-14), **RB(-10, -16, -14, -10, -10), **PA(-20)}
AL_ = lambda q=0, y=0: {'rab1': (15 + q * .4, -15, 12), 'rab2': (-65 + q, 19, -45), 'rab3': (2 + q * .5, -23, 53), 'rab4': (30, -55 + y, 71)}      # canhao ao lado do corpo, reto para a frente
mira = {'salto': .20, 'pos': (0, 0, .03), 'quadril': (4, -6, 0), **CB(2, 2, 4), **OR(8), **AL_(), **PA(-34)}
coice = {'salto': .23, 'pos': (0, 0, -.11), 'quadril': (-15, -9, 4), **CB(9, 5, 0), **OR(-14, 6), **AL_(8, 6), **PA(20)}
ataque = cena((0, Z), (.20, arma), (.40, mira), (.50, {**mira, 'salto': .185, **CB(5, 2, 6)}), (.62, coice), (.76, {**mira, 'salto': .16, 'pos': (0, 0, -.06), 'quadril': (8, -4, -4), **CB(-4)}), (1, Z))
susto = {'salto': .17, 'pos': (0, 0, -.09), 'quadril': (-24, 10, 12), **CB(-10, -8), **OR(-26, 10), **PA(-40), **RB(-8, -12, -14, -14)}
dano = cena((0, Z), (.15, susto, 'bate'), (.42, {'salto': .05, 'pos': (0, 0, -.07), 'quadril': (12, -8, -10), **CB(12), **OR(12), **RB(8, 12, 12, 12)}), (.70, {'salto': .12, 'pos': (0, 0, -.02), 'quadril': (-4, 0, 4), **CB(-4)}), (1, Z))
def vitoria(t): w = t * t * (3 - 2 * t); k = np.sin(np.pi * t); return {**Z, 'salto': F0 + .16 * k, 'quadril': (-6 * k, 360 * w, 6 * S(t, 2)), **CB(-8 * k), **OR(8 * S(t, 3), 10 * k), **PA(-50 * k), **RB(-6 * k, -8 * k, -10 * k + 6 * S(t, 2), 8 * S(t, 2, -.1), -10 * k)}
fim = {'salto': 0., 'quadril': (12, 0, 24), **CB(14, 6, 10, -.012), **OR(26, -14), **PA(18), **RB(4, 2, 0, -4)}
queda = cena((0, Z), (.10, susto, 'bate'), (.30, {'salto': .12, 'quadril': (-8, -10, -14), **CB(8), **RB(6, 8, 8, 8)}), (.48, {**fim, **CB(20, 6, 14, -.020)}, 'cai'), (.58, {**fim, 'salto': .030, 'quadril': (4, 0, 14), **CB(4, 4, 4)}, 'bate'), (.70, fim, 'cai'), (1, fim))
M.faz(dict(espera=2.6, andar=.9, ataque=1.2, dano=.85, vitoria=1.4, queda=1.7), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda)
# natural: traz o canhao do rabo para perto do rosto, espia dentro e o sopro o faz quicar. reacao (barulho): encolhe, sobe e vira o canhao para tras
espia = {'quadril': (4, -4, 0), **CB(14, 30, 6), **OR(-6, 6), **PA(-24), **AL_(-6, 14)}
M.gesto('natural', 78, (10, {**CB(4, -10), **RB(4, 6, 8, 8, 10)}), (26, espia), (35, {**espia, **CB(18, 32, -6)}), (43, {**espia, **CB(18, 30, 10)}), (51, {'salto': .06, 'quadril': (-10, 6, -4), **CB(-8, 12, 0), **OR(-16, 8), **AL_(8, 0), **PA(10)}), (63, {'salto': -.02, 'quadril': (8, 2, 3), **CB(6), **OR(8), **RB(-4, -4, -6, -8)}), (71, {'salto': .015, 'quadril': (-2, 0, -2), **CB(-3, 0, -5)}))
M.gesto('reacao', 36, (4, {'salto': -.03, **CB(8, 0, 0, -.010), **OR(18, -8), **PA(-30)}, 'bate'), (12, {'salto': .10, 'quadril': (-10, -12, 0), **CB(-8, 24, 0, .006), **OR(-20, 8), **RB(-6, -10, -14, -20, -14), **PA(-44)}), (19, {'salto': .11, 'quadril': (-8, -14, 0), **CB(-6, 28, 5), **OR(-14, 6), **RB(-6, -12, -16, -24, -16), **PA(-40)}), (28, {'salto': .03, **CB(0, 8), **RB(0, -2, -4, -6)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_w(m, A, PL, 'orbitim', 62, 157, 25, 32, 4, z1=200, folga=(1.10, 1.08)); cheia(MED, .74, .90)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_g(0., 1.55, 1.25), folga=2))
