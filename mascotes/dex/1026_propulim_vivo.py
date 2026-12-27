"""1026 Propulim, crianca: dragaozinho branco de chifres curvos, macacao azul e manoplas que disparam pela palma. Atrevido, de boca aberta. Nome e numero provisorios.
O volume mora em propulim_corpo.py; cores, olho e canhao da familia em astro_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from astro_vivo import *
import propulim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); J = [(50, 202, -8), (84, 229, -12), (124, 274, 1)]
m = Mascote('Propulim', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 284, 4), p(0, 256, 8), p(0, 172, 2), *(p(*q) for q in J), p(42, 290, 6), p(68, 346, 4), p(91, 426, -15))
for n_, pai, c, d in (('cauda1', 'quadril', (0, 312, -26), 0), ('cauda2', 'cauda1', (2, 372, -76), 0), ('cauda3', 'cauda2', (12, 390, -142), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    if nome == 'perna': return 'coxa' if Y < 342 else 'canela' if Y < 410 else 'pe'
    return 'pe' if nome == 'pe' else 'cabeca' if nome == 'pescoco' and Y < 170 else 'tronco' if Y < 262 else 'quadril'
def cara_(t):
    a, Y, z = P_(A, t); b = abs(a); pele_a(t, 9); f = z > 6; risco_p(t, A, PL['cabeca'], [(43, 126), (48, 139), (46, 152), (38, 165)], 3.4); traco(t, b, Y, [(7, 88), (13, 100), (22, 108)], .9, f & (z > 20), ALE)
    t.cor(ALE, (np.hypot((b - 7) / 2.2, (Y - 131) / 1.4) < 1) & (z > 60)); t.cor(PT_, f & poli(b, Y, [(9, 131), (17, 117), (38, 108), (64, 97), (59, 113), (50, 126), (36, 133), (20, 134)])); g = z > 28; t.cor(PT_, g & poli(b, Y, [(-1, 149.5), (18, 149), (34, 141.5), (31, 153), (23, 166), (11, 174), (-1, 175)])); q = t.eh('boca') | (g & poli(b, Y, [(-1, 151.5), (18, 151), (30, 146), (28, 153), (21, 164), (10, 171.5), (-1, 172.5)])); t.cor(RO1, q); t.cor(RO2, q & (Y > 163 + .010 * b * b)); return t.img
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); pele_a(t, 9); s = t.eh('tronco', 'pescoco', 'baixo') & (Y > 176) & (Y < np.where(z > 4, 288 - .95 * b, 266)); t.cor(AZ, s); t.cor(AZS, s & (t.n[..., 1] < -.30)); t.cor(AZC, s & (t.n @ L_AZ > .93)); cinta_a(t, a, Y, z, 322, 57, .5, 0, 0, 7.5); return t.img
def pad_(t):
    a, Y, z = P_(A, t); azul_l(t)
    for x, y, zz, r in ((60, 188, 13, 5.4), (46, 191, 16, 4.4), (66, 192, -12, 5), (66, 192, -30, 4.4), (50, 190, -32, 4.4)): t.cor(PT_, np.linalg.norm(np.stack([abs(a) - x, Y - y, z - zz], -1), axis=-1) < r)
    return t.img
FO = dict(chifre=u1('cabeca', branca_, .9), lingua=u1('cabeca', liso(RO2, c1('c85a68'), -.4), .8), dente=u1('cabeca', branca_, .6), gola=u1('tronco', azul_l, .8), orbe=u1('tronco', lente_(A, (0, 219), 27, ((-.25, -.50, .28, .24),), um=True), 1.2), ombreira=u1('braco', pad_, 1.2), braco=(('braco', 'antebraco'), (.72,), branca_, .8), manopla=u1('antebraco', cano_a(A, *mc.MAO, (.755,), .02), .9), punho=u1('mao', boca_a(A, mc.MAO[0], mc.MAO[1], 21, ((.50, .085),)), 1.3), unha=u1('mao', branca_, .7), dedo=u1('pe', branca_, .8), cauda=(('cauda1', 'cauda2', 'cauda3'), (.36, .66), branca_, .8))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara_, 2.), corpo=(corpo_, 1.)), FO)
cs, fs = repouso(m); ar = lambda *q: dois(m, *q); um = lambda l, c, f: aponta(m, l, c, f)
def golpe(Z, pn):                                                          # junta as palmas atras, salta para a frente e dispara as duas juntas
    arma = {**ar((.70, -.55, -.60), (.55, -.20, .55)), **pes((.02, 0, .04, 0), (.05, 0, -.16, 6)), 'baixa': .24, 'leva': -.05, 'quadril': (0, -14, 0), 'tronco': (-10, -16, 0), 'cabeca': (8, 26, 0), **rabo(m, -6, 8)}
    bate = {**ar((.18, .06, .98), (-.22, .10, .97)), **pes((.05, 0, .30, 0), (.07, 0, -.26, 16)), 'baixa': .24, 'leva': .13, 'quadril': (4, 0, 0), 'tronco': (12, 0, 0), 'cabeca': (-14, 0, 0), **rabo(m, 10, -6)}
    coice = {**bate, **ar((.34, .22, .90), (-.10, .50, .86)), 'leva': .06, 'tronco': (-9, 0, 0), 'cabeca': (4, 0, 0), 'baixa': .18, **rabo(m, -8, 6)}
    return cena((0, Z), (.24, arma), (.36, {**arma, 'baixa': .30}), (.45, {**bate, **pes((.05, .14, .18, -8), (.05, .05, -.10, 14)), 'baixa': .06, 'leva': .07}, 'cai'), (.52, bate, 'bate'), (.59, coice, 'bate'), (.70, {**bate, 'leva': .08, 'tronco': (5, 0, 0)}), (.87, {**Z, 'baixa': .10, 'leva': .03}), (1, Z))
anima_bipede(m, (cs, fs), queda='costas', passo=24, mexe=rabo_vivo(m), cenas=dict(ataque=golpe), tempos=dict(espera=2.3, andar=.75, ataque=1.2))
# natural: levanta a manopla, espia dentro dela, sacode e tenta de novo. reacao (barulho): pula em guarda com uma palma apontada
ve = {**um('E', (.45, -.30, .84), (-.62, .62, .48)), 'tronco': (4, -6, 0), 'cabeca': (12, 14, 8), **rabo(m, 2, 6)}; balanca = lambda s: {**um('E', (.60, -.10, .80), (-.10 + .30 * s, .80, .58)), 'tronco': (0, -4, 3 * s), 'cabeca': (4, 14, -5 * s), **rabo(m, 0, 8 * s)}
gesto(m, 'natural', 84, (12, {**ve, 'cabeca': (4, 6, 0)}), (22, ve), (31, {**ve, 'cabeca': (15, 18, -6)}), (38, balanca(1)), (43, balanca(-1)), (48, balanca(1)), (53, balanca(-1)), (61, {**ve, 'cabeca': (14, 16, 6)}), (66, {**um('E', (.70, .30, .60), (.30, .85, .40)), 'tronco': (-10, 4, 0), 'cabeca': (-12, 0, -4), **dobra(12), **rabo(m, -8, -4)}, 'bate'), (75, {'tronco': (3, 0, 0), 'cabeca': (4, 0, 3), **dobra(5)}))
guarda = {**um('E', (.40, .02, .92), (.05, .06, 1.)), **um('D', (.80, -.45, -.30), (.62, -.30, .72)), 'quadril': (0, -16, 0), 'tronco': (6, -12, 0), 'cabeca': (-4, 26, 0), **dobra(20), **rabo(m, -6, 10)}
gesto(m, 'reacao', 42, (4, {**dobra(16), 'tronco': (6, 0, 0), 'cabeca': (6, 0, 0)}, 'bate'), (9, {**guarda, **dobra(4), 'salto': .10}), (15, guarda, 'cai'), (19, guarda), (24, {**guarda, 'cabeca': (-6, 32, 4)}), (32, {'tronco': (2, -4, 0), 'cabeca': (0, 8, 0), **dobra(8)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_v(m, A, PL, 'propulim', 35.5, 119, 19, 11, 27, z1=140)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_v(.35), folga=2))
