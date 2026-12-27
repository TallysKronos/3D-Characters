"""1028 Canhastro, adulto: dragao alienigena branco de armadura azul, com dois bracos-canhao enormes e dois propulsores nas costas que o levam ao espaco. Nome e numero provisorios.
O volume mora em canhastro_corpo.py; cores, olho e canhao da familia em astro_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from astro_vivo import *
import canhastro_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); J = [(72, 168, 10), (106, 207, -9), (200, 322, 93)]
m = Mascote('Canhastro', (1024, 1024), 20000, min_tri=300)
bipede(m, p(0, 264, 12), p(0, 226, 24), p(0, 128, 24), *(p(*q) for q in J), p(42, 278, 4), p(78, 334, 4), p(103, 426, -14))
for n_, pai, c, d in (('cauda1', 'quadril', (0, 280, -28), 0), ('cauda2', 'cauda1', (0, 340, -98), 0), ('cauda3', 'cauda2', (0, 370, -170), 0), ('prop', 'tronco', (52, 138, -16), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'tronco' if nome == 'pescoco' and Y > 128 else 'cabeca'
    if parte == 'peito': return 'tronco'
    if nome == 'perna': return 'coxa' if Y < 330 else 'canela' if Y < 405 else 'pe'
    return 'pe' if nome == 'pe' else 'tronco' if Y < 232 else 'quadril'
def cara_(t):
    a, Y, z = P_(A, t); b = abs(a); pele_a(t, 9); f = z > 30; risco_p(t, A, PL['cabeca'], [(18.5, 86), (20, 92), (17, 101)], 1.9); t.cor(PT_, f & poli(b, Y, [(7.5, 89), (13, 80), (26, 75.5), (24.5, 84.5), (19, 90.5), (11, 91.5)])); d = Y - I(z, (46, 58, 74, 92), (90, 95.5, 98, 97)); t.cor(PT_, (abs(d) < .8) & (z > 50)); t.cor(PT_, (np.hypot((b - 4) / 1.3, (Y - 90) / .9) < 1) & (z > 86)); return t.img
def corpo_(t): a, Y, z = P_(A, t); pele_a(t, 9); cinta_a(t, a, Y, z, 298, 67, .53, .45, 22, 8.); return t.img
def peito_(t):
    a, Y, z = P_(A, t); b = abs(a); azul_l(t); g = (z > 20) & poli(b, Y, [(-1, 142), (12, 146), (22, 168), (24, 186), (12, 208), (-1, 224)]); t.cor(AZC, g); t.cor(AZ, g & (t.n[..., 1] < -.72)); t.cor(AZB, g & (b < 2.2) & (Y > 184) & (Y < 214))
    c = (z < -6) & (b < np.interp(Y, (140, 170, 222), (30, 26, 2))); t.cor(AZC, c & (b > np.interp(Y, (140, 170, 222), (30, 26, 2)) - 1.8)); return t.img
def marca(t, x, y): t.cor(PT_, (np.hypot((x + .38) / .30, (y - .10) / .34) < 1) | (np.hypot((x + .10) / .40, (y - .42) / .30) < 1) & ~(np.hypot((x - .02) / .34, (y - .22) / .24) < 1))
def furos(t):
    a, Y, z = P_(A, t); t.cor(AZC); t.cor(AZ, t.n[..., 1] < -.20); w = np.degrees(np.arctan2(z - 10, -(Y - 169))); k = (w / 40) % 1 - .5; t.cor(PT_, (np.hypot(k * 40 * np.pi / 180 * 32 / 4.2, (abs(a) - 72) / 4.6) < 1)); t.cor(AZS, abs(a) > 80); return t.img
FO = dict(chifre=u1('cabeca', branca_, .9), gola=u1('tronco', azul_l, .8), orbe=u1('tronco', lente_(A, (40, 168), 23, ((-.15, -.52, .30, .24), (-.56, .06, .13, .16)), marca), 1.4), medalha=u1('tronco', branca_, 1.), vidro=u1('tronco', limao_, 1.), ombro=u1('tronco', furos, 1.2), junta=u1('braco', azul_l, .8), braco=(('braco', 'antebraco'), (.70,), azul_l, .8), cano=u1('antebraco', cano_a(A, *mc.CAN[:2], (.13, .80), .006), 1.), boca=u1('mao', boca_a(A, *mc.CAN), 1.5), tubo=(('braco', 'antebraco'), (.62,), limao_, .9), canop=u1('prop', cano_a(A, *mc.PRO[:2], (.36,), .012), 1.), bocap=u1('prop', boca_a(A, *mc.PRO, ((.66, .06), (.45, .05))), 1.4), dedo=u1('pe', branca_, .8), cauda=(('cauda1', 'cauda2', 'cauda3'), (.34, .64), branca_, .8))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara_, 2.4), corpo=(corpo_, .9), peito=(peito_, .9)), FO)
cs, fs = repouso(m); ar = lambda *q: dois(m, *q); PR_ = lambda x=0, y=0, z=0: par_('prop', x, y, z)
def golpe(Z, pn):                                                          # crava os pes, ergue os dois canhoes, dispara junto e o coice o arrasta para tras
    arma = {**ar((.88, -.30, -.34), (.62, -.40, .66)), **pes((.06, 0, .08, 0), (.08, 0, -.18, 8)), 'baixa': .16, 'leva': -.03, 'tronco': (-9, 0, 0), 'cabeca': (8, 0, 0), **PR_(0, 0, 10), **rabo(m, -6)}
    bate = {**ar((.62, -.10, .76), (.04, .03, 1.)), **pes((.10, 0, .26, 0), (.12, 0, -.28, 14)), 'baixa': .26, 'leva': .06, 'tronco': (12, 0, 0), 'cabeca': (-12, 0, 0), **PR_(-8, 0, -6), **rabo(m, 8)}
    coice = {**bate, **ar((.72, .10, .66), (.12, .30, .94)), 'leva': -.02, 'tronco': (-10, 0, 0), 'cabeca': (4, 0, 0), 'baixa': .20, **PR_(10, 0, 8), **rabo(m, -8)}
    return cena((0, Z), (.24, arma), (.36, {**arma, 'baixa': .24, 'tronco': (-12, 0, 0)}), (.47, bate, 'bate'), (.54, {**bate, 'baixa': .28}), (.60, coice, 'bate'), (.72, {**bate, 'leva': .02, 'tronco': (4, 0, 0), 'baixa': .20}), (.88, {**Z, 'baixa': .08, 'leva': .01}), (1, Z))
anima_bipede(m, (cs, fs), queda='joelho', passo=18, pesado=.6, mexe={**rabo_vivo(m), 'prop': (1.5, 0, 1.5)}, cenas=dict(ataque=golpe), tempos=dict(espera=3., andar=1.15, ataque=1.5))
# natural: liga os propulsores, vira os canhoes para tras e paira deitado no ar, como no quadro do espaco; pousa com peso. reacao (barulho): finca os pes e fecha os canhoes na frente do corpo
voo = lambda s: {'salto': .62 + .03 * s, 'quadril': (46, 0, 2 * s), 'tronco': (10, 0, 0), 'cabeca': (-46, 0, -2 * s), **ar((.80, -.58, -.20), (.34, -.93, .05)), **par('coxa', 14, 0, 2), **par('canela', 6), **par('pe', 44), **PR_(6, 0, 4), **rabo(m, -10, 3 * s)}
baixo = {**dobra(24), 'tronco': (14, 0, 0), 'cabeca': (-8, 0, 0), **ar((.84, -.44, -.34), (.55, -.76, .20)), **PR_(-8, 0, 8), **rabo(m, -6)}
gesto(m, 'natural', 120, (14, {**baixo, **dobra(14)}), (26, baixo), (34, {**baixo, **dobra(28)}), (52, voo(1)), (62, voo(-1)), (72, voo(1)), (82, {**voo(0), 'salto': .56, 'quadril': (30, 0, 0), 'cabeca': (-30, 0, 0)}), (95, {**dobra(28), 'tronco': (14, 0, 0), 'cabeca': (-2, 0, 0), **ar((.86, -.40, .10), (.70, -.52, .45)), **rabo(m, 6)}, 'cai'), (108, {**dobra(8), 'tronco': (3, 0, 0)}))
fecha = {**ar((.62, -.34, .70), (-.50, .16, .85)), **dobra(18), 'tronco': (8, 0, 0), 'cabeca': (2, 0, 0), **PR_(0, 0, -8), **rabo(m, -6, 6)}
gesto(m, 'reacao', 60, (5, {'cabeca': (-8, 8, 0), 'tronco': (-4, 0, 0), **PR_(0, 0, 10)}, 'bate'), (16, {**fecha, **dobra(22)}), (27, fecha), (34, {**fecha, 'cabeca': (4, 10, 0)}), (41, {**fecha, 'cabeca': (4, -8, 0)}), (51, {'tronco': (2, 0, 0), **dobra(6)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_v(m, A, PL, 'canhastro', 17, 84, 7.2, 4.6, 28, z1=130)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_v(.45), folga=2))
