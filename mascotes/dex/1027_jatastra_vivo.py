"""1027 Jatastra, jovem: dragoa branca e agil, de armadura azul, foguete nas costas, aletas e dois bracos-canhao ligados por mangueiras. Nome e numero provisorios.
O volume mora em jatastra_corpo.py; cores, olho e canhao da familia em astro_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from astro_vivo import *
import jatastra_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); J = [(60, 190, 14), (92, 221, -3), (148, 294, 64)]
m = Mascote('Jatastra', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 272, 10), p(0, 238, 24), p(0, 152, 40), *(p(*q) for q in J), p(36, 280, 6), p(65, 336, 10), p(88, 424, -8))
for n_, pai, c, d in (('cauda1', 'quadril', (0, 284, -28), 0), ('cauda2', 'cauda1', (0, 326, -96), 0), ('cauda3', 'cauda2', (0, 338, -170), 0), ('foguete', 'tronco', (0, 140, -20), 0), ('asa', 'tronco', (36, 160, -14), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    if parte == 'peito': return 'tronco'
    if nome == 'perna': return 'coxa' if Y < 332 else 'canela' if Y < 405 else 'pe'
    return 'pe' if nome == 'pe' else 'cabeca' if nome == 'pescoco' and Y < 150 else 'tronco' if Y < 246 else 'quadril'
def cara_(t):
    a, Y, z = P_(A, t); b = abs(a); pele_a(t, 9); f = z > 50; risco_p(t, A, PL['cabeca'], [(26, 116), (29, 125), (26, 137)], 3.8); risco_p(t, A, PL['cabeca'], [(0, 142), (7, 141.5), (13, 138.5), (18, 133)], 1.0, PT_); t.cor(PT_, f & poli(b, Y, [(11, 121), (15, 111), (36, 100), (34.5, 112), (29, 122), (18, 125)])); t.cor(ALE, (np.hypot((b - 5) / 1.6, (Y - 125) / 1.) < 1) & (z > 112)); return t.img
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); pele_a(t, 9); s = t.eh('cintura') & (Y < 268) & ((b > 17 + .10 * abs(Y - 238)) | (z < 8)); s |= t.eh('pescoco') & (z < 22) & (Y > 136); t.cor(AZ, s); t.cor(AZS, s & (t.n[..., 1] < -.30)); cinta_a(t, a, Y, z, 306, 56, .56, .45, 25, 7.); return t.img
def peito_(t): a, Y, z = P_(A, t); b = abs(a); azul_l(t); g = (z > 22) & (b < (187 - Y) * .80) & (t.n[..., 1] > -.6); t.cor(AL, g); t.cor(ALE, g & (Y < 166)); return t.img
FO = dict(chifre=u1('cabeca', branca_, .9), orbe=u1('tronco', lente_(A, (28.5, 199), 20.5, ((-.05, -.52, .26, .22),)), 1.2), ombro=u1('tronco', azul_l, .9), junta=u1('braco', azul_l, .8), braco=(('braco', 'antebraco'), (.72,), branca_, .8), cano=u1('antebraco', cano_a(A, *mc.CAN[:2], (.80,), .010), 1.), boca=u1('mao', boca_a(A, *mc.CAN, ((.68, .075),)), 1.4), tubo=(('braco', 'antebraco'), (.62,), limao_, 1.), foguete=u1('foguete', azul_, 1.), canof=u1('foguete', cano_a(A, *mc.CANF[:2], (.70,), .03), .9), bocaf=u1('foguete', boca_a(A, *mc.CANF, ((.68, .085),)), 1.3), asa=u1('asa', azul_l, .8), dedo=u1('pe', branca_, .8), cauda=(('cauda1', 'cauda2', 'cauda3'), (.34, .64), branca_, .8))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara_, 2.2), corpo=(corpo_, 1.), peito=(peito_, 1.)), FO)
cs, fs = repouso(m); ar = lambda *q: dois(m, *q); um = lambda l, c, f: aponta(m, l, c, f); AS = lambda x=0, y=0, z=0: par_('asa', x, y, z)
def golpe(Z, pn):                                                          # avanca com o foguete e dispara um canhao de cada vez, girando o tronco
    arma = {**ar((.72, -.50, -.55), (.48, -.45, .62)), **pes((.02, 0, .06, 0), (.05, 0, -.22, 8)), 'baixa': .24, 'leva': -.05, 'tronco': (10, 0, 0), 'cabeca': (-6, 0, 0), **AS(0, 14, 8), **rabo(m, -6, 6)}
    t1 = {**um('E', (.34, .02, .92), (.02, .02, 1.)), **um('D', (.80, -.42, -.40), (.55, -.35, .55)), **pes((.05, 0, .30, 0), (.07, 0, -.30, 18)), 'baixa': .22, 'leva': .11, 'quadril': (0, -8, 0), 'tronco': (10, -24, 0), 'cabeca': (-8, 30, 0), **AS(0, -8, -6), **rabo(m, 8, -8)}
    t2 = {**t1, **um('D', (.34, .02, .92), (.02, .02, 1.)), **um('E', (.80, -.34, -.30), (.60, -.25, .60)), 'quadril': (0, 8, 0), 'tronco': (10, 24, 0), 'cabeca': (-8, -30, 0), 'leva': .13, **rabo(m, 8, 8)}
    return cena((0, Z), (.20, arma), (.30, {**arma, 'baixa': .30}), (.39, t1, 'bate'), (.46, {**t1, **um('E', (.44, .20, .84), (.10, .42, .90)), 'tronco': (0, -14, 0), 'leva': .09}, 'bate'), (.58, t2, 'bate'), (.65, {**t2, **um('D', (.44, .20, .84), (.10, .42, .90)), 'tronco': (0, 14, 0), 'leva': .10}, 'bate'), (.86, {**Z, 'baixa': .10, 'leva': .03, **pes((.02, .05, .10, 0), (0, 0, -.06, 0))}), (1, Z))
anima_bipede(m, (cs, fs), queda='joelho', passo=25, mexe={**rabo_vivo(m), 'asa': (0, 2.5, 2), 'foguete': (1, 0, 0)}, cenas=dict(ataque=golpe), tempos=dict(espera=2.5, andar=.85, ataque=1.35))
# natural: agacha, liga o foguete, paira um instante e pousa macio. reacao (barulho): vira a cabeca e aponta um canhao para o lado
paira = lambda s: {'salto': .30 + .02 * s, 'quadril': (10, 0, 2 * s), 'tronco': (4, 0, 0), 'cabeca': (-14, 0, -2 * s), **ar((.80, -.52, -.36), (.42, -.86, -.12)), **par('coxa', 4, 0, 3), **par('canela', 18), **par('pe', 30), **AS(0, -10, 10), **rabo(m, 10, 4 * s)}
baixo = {**dobra(27), 'tronco': (12, 0, 0), 'cabeca': (-8, 0, 0), **ar((.74, -.56, -.50), (.45, -.80, .20)), **AS(0, 14, -4), **rabo(m, -6)}
gesto(m, 'natural', 96, (14, {**baixo, **dobra(16)}), (24, baixo), (30, {**baixo, **dobra(31)}), (42, paira(1)), (50, paira(-1)), (58, paira(1)), (66, {**paira(0), 'salto': .26}), (77, {**dobra(24), 'tronco': (10, 0, 0), 'cabeca': (-4, 0, 0), **ar((.80, -.45, .10), (.62, -.50, .50))}, 'cai'), (87, {**dobra(6), 'tronco': (2, 0, 0)}))
alvo = {**um('E', (.90, .02, .34), (.80, .06, .58)), 'quadril': (0, 8, 0), 'tronco': (2, 20, 0), 'cabeca': (0, 34, 4), **dobra(14), **AS(0, 10, 8), **rabo(m, -4, -10)}
gesto(m, 'reacao', 48, (4, {'cabeca': (-6, 24, 0), **dobra(8)}, 'bate'), (14, {**alvo, 'cabeca': (0, 38, 0)}), (22, alvo), (27, {**alvo, 'cabeca': (4, 30, -5)}), (32, {**alvo, 'cabeca': (2, 36, 3)}), (40, {'tronco': (0, 6, 0), 'cabeca': (0, 10, 0), **dobra(4)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_v(m, A, PL, 'jatastra', 23, 114.5, 10.5, 7., 30, z1=170)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_v(.35), folga=2))
