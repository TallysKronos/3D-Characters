"""1002 Fechisco, crianca: caranguejo dentro de uma bolsinha roxa de fecho, com uma chave de ouro maior que ele. Vaidoso. Boca fechada. Numero provisorio.
O volume mora em fechisco_corpo.py; cores, olho e gestos da familia em cofre_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from cofre_vivo import *
import fechisco_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Fechisco', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 420, -30), 0), ('cabeca', 'quadril', (0, 380, 10), 0), ('bolsa', 'quadril', (0, 396, -50), 0), ('fecho', 'bolsa', (32, 138, 36), 1), ('mao', 'quadril', (150, 400, 80), 0), ('chave', 'mao', (92, 430, 178), 0), ('coxaf_D', 'quadril', (-66, 398, 82), 0), ('pef_D', 'coxaf_D', (-122, 440, 152), 0), ('coxac', 'quadril', (0, 402, -140), 0), ('pec', 'coxac', (0, 440, -188), 0), ('coxal', 'quadril', (126, 404, -28), 1), ('pel', 'coxal', (198, 440, -42), 1), ('coxat', 'quadril', (100, 402, -118), 1), ('pet', 'coxat', (158, 440, -158), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def bolsa_(t):
    a, Y, z = P_(A, t); fr = z > 20; t.cor(RX_); e = np.where(fr, 292 + (a / 200) ** 2 * 44, 312 + (a / 200) ** 2 * 10); t.cor(RXE, Y > e); t.cor(RXF, t.n[..., 1] < -.6)
    for x, y, u, w in ((-108, 226, 18, 13), (84, 222, 20, 13)): d = (a - x) * .94 - (Y - y) * .34 * np.sign(x); f = (Y - y) * .94 + (a - x) * .34 * np.sign(x); t.cor(RXL, fr & (np.hypot(d / u, f / w) < 1))
    d, f = (a - 66) * .8 - (Y - 206) * .6, (Y - 206) * .8 + (a - 66) * .6; t.cor(RXL, (z < -60) & (np.hypot(d / 17, f / 30) < 1)); t.cor(RXF, (abs(z + 34 + (Y - 300) * .10) < 2.2) & (Y > 190))
    L = [(-164, 306), (-150, 276), (-146, 288), (-134, 268), (-130, 282), (-112, 270), (-62, 262)]
    for (x0, y0), (x1, y1) in zip(L, L[1:]): w = V(x1 - x0, y1 - y0); s = np.clip(((a - x0) * w[0] + (Y - y0) * w[1]) / (w @ w), 0, 1); t.cor(DO, fr & (np.hypot(a - x0 - s * w[0], Y - y0 - s * w[1]) < 3.2))
    return t.img
def cara_(t): a, Y, z = P_(A, t); t.cor(VR); t.cor(VRE, (Y > 398) | (t.n[..., 1] < -.55)); return t.img
pt_ = pata_(.50, .0); CV = u1('chave', ouro__, .9)
FO = dict(buraco=u1('bolsa', buraco_, .5), bolsa=u1('bolsa', bolsa_, 1.2), barriga=u1('quadril', liso(RXE, RXF, -.2), .8), cara=u1('cabeca', boca_(A, cara_, [(0, 386), (10, 390), (24, 392)], 1.6), 1.9), arma=u1('bolsa', ouro__, .9), taloE=u1('fecho_E', ouro__, .7), taloD=u1('fecho_D', ouro__, .7), bolaE=u1('fecho_E', ouro__, .9), bolaD=u1('fecho_D', ouro__, .9), chapa=u1('bolsa', placa_(A, 3, 210, 17, 88, (186, 268), 4, (227, 50)), 2.4), braco=u1('mao', verm_, .9), mao=u1('mao', pata_(.20, .0), .9), pataf=(('coxaf_D', 'pef_D'), (.42,), pt_, 1.), patac=(('coxac', 'pec'), (.42,), pt_, .9), patal=(('coxal', 'pel'), (.42,), pt_, .9), patat=(('coxat', 'pet'), (.42,), pt_, .9), volta=CV, haste=CV, aroc=CV, dente=CV)
A.monta(m, mc.TRI, None, {}, FO)
M = Caranguejo(m, ['f_D', 'c', 'l_E', 'l_D', 't_E', 't_D'], {'f_D': 0, 'l_E': .05, 't_D': .1, 'l_D': .5, 't_E': .55, 'c': .6}, .072, lambda t, f: {'bolsa': (1. * f * S(t, 1, -.1), 0, .8 * f * S(t, 1, .1)), **lados('fecho', (0, 0, -1.2 * f * S(t, 2, -.15))), 'chave': (0, 0, .9 * f * S(t, 1, -.2)), 'mao': (.8 * f * S(t), 0, 0)})
def G_(s=(0, 0, 0), mao=(0, 0, 0), ch=(0, 0, 0), b=(0, 0, 0), fe=0., cab=(0, 0, 0)): return {'@~mao': (*s, 0, 1), 'mao': mao, 'chave': ch, 'bolsa': b, **lados('fecho', (0, 0, -fe)), 'cabeca': cab}
def golpe(Z):                                                              # ergue a chave como porrete e bate a argola na frente
    arma = {**M.no, 'pos': (0, .02, -.07), 'quadril': (-9, 14, 0), **G_((.02, .10, -.02), (-24, 0, 0), (-10, 0, -8), (-4, 0, 0))}; bate = {**M.no, '@f_D': (0, 0, .06, 0, 1), 'pos': (0, -.02, .10), 'quadril': (8, -10, 0), **G_((-.01, .10, .08), (40, 0, 0), (20, 0, 8), (5, 0, 0), 8)}
    return cena((0, Z), (.24, arma), (.33, {**arma, **G_((.02, .11, -.02), (-30, 0, 0), (-12, 0, -8), (-5, 0, 0))}), (.56, bate, 'bate'), (.65, {**bate, **G_((-.01, .11, .07), (42, 0, 0), (24, 0, 10), (3, 0, 0), 2)}), (.84, {**M.no, 'pos': (0, -.01, .02), **G_((0, .03, .02), (6, 0, 0))}), (1, Z))
M.clipes(dict(espera=2.6, andar=.8, ataque=1.15, dano=.9, vitoria=1.3, queda=1.8), golpe, .55, vit=lambda t, h, g: G_((0, .10 * h, .02), (-8 * h, 0, 0), (0, 0, 10 * S(t)), (-4 * h, 0, 0), 14 * h), fim=G_((.02, -.012, .03), (6, 0, 0), (14, 0, -20), (6, 0, 4), 4, (6, 8, 4)), dor=G_((0, .03, .02), (-8, 0, 0), (0, 0, -10), (-6, 0, 4), 14))
# natural: ensaia abrir a propria fechadura, erra o encaixe e finge que polia a chave. reacao (outra chave): esconde a sua atras do casco e espia de lado
mira = lambda e=0., z=0.: {'quadril': (-3, 0, -3), **G_((-.045 + e, .205, -.005 + z), (0, 0, 0), (0, 0, -96), (7, 0, 0), 4, (-6, 8, 0))}
lustra = lambda s: {'@f_D': (.13 + .014 * s, .085 + .024 * s, .085, 10, 1), **G_((-.035, .055, .055), (0, 0, 0), (0, 0, 10), (0, 0, 0), 0, (3, -12, 4))}
M.gesto('natural', 84, (9, {'pos': (0, -.008, 0), **G_((0, .02, .03), cab=(4, 8, 0))}), (17, {**G_((.01, .12, .08), (0, 0, 0), (0, 0, -42), (2, 0, 0), 2, (-4, 10, 0))}), (28, mira(.02, .02)), (34, mira(-.02, -.012), 'bate'), (41, mira(.012, .012)), (47, mira(-.018, -.010)), (53, mira(-.016, -.010)), (63, lustra(-1)), (67, lustra(1)), (71, lustra(-1)), (75, lustra(.6)))
some = {'pos': (-.02, -.01, 0), 'quadril': (0, 20, 0), **G_((.13, .05, -.22), (0, 0, 0), (-14, 0, -4), (0, 0, 0), 0, (0, -34, 5))}
M.gesto('reacao', 42, (4, {**G_((.03, .01, 0), cab=(-3, 10, 0))}), (11, {'quadril': (0, 9, 0), **G_((.12, .05, -.08), (0, 0, 0), (-7, 0, -3), cab=(0, -12, 0))}), (19, some), (26, {**some, 'cabeca': (2, -38, 7)}), (34, {'quadril': (0, 8, 0), **G_((.12, .05, -.08), (0, 0, 0), (-7, 0, -3), cab=(0, -10, 0))}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_a(m, A, 'fechisco', 46, 358, 42, 15, 33, longe=5.)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_a(.85, 1.7), folga=2))
