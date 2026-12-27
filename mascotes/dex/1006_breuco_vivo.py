"""1006 Breuco, crianca: gatinho de fuligem deitado em nuvens, com cordao vermelho de laco, sombrinha fechada nas costas e uma coluna de fumaca que sobe em S. Sonolento. Sem boca. Numero provisorio.
O volume mora em breuco_corpo.py; cores, olho e gestos da familia em fumaca_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from fumaca_vivo import *
import breuco_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Breuco', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 430, -40), 0), ('cabeca', 'quadril', (0, 420, 60), 0), ('orelha', 'cabeca', (56, 352, 98), 1), ('guarda', 'quadril', mc.S, 0), ('fita', 'guarda', (152, 208, -180), 0), ('pluma1', 'quadril', (0, 420, -196), 0), ('pluma2', 'pluma1', (-116, 224, -84), 0), ('pluma3', 'pluma2', (0, 112, -100), 0), ('rabo1', 'quadril', (-120, 480, -150), 0), ('rabo2', 'rabo1', (-226, 468, -212), 0), ('coxaf', 'quadril', (112, 404, 10), 1), ('pef', 'coxaf', (114, 486, 90), 1), ('coxat', 'quadril', (112, 404, -120), 1), ('pet', 'coxat', (116, 486, -140), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def osso(parte, nome, q): return {'patafa': 'pef', 'ombro': 'coxaf', 'patata': 'pet', 'meiob': 'coxat'}.get(nome, 'quadril')
def corpo_(t):
    a, Y, z = P_(A, t); t.cor(FU); t.cor(FUE, (t.n[..., 1] < -.28) | (t.oc > .60)); g = np.degrees(np.arctan2(a, np.maximum(z + 60, 1))); d = t.eh('domo') & (z > -30) & (Y < 372)
    t.cor(CC, d & (abs((g + 8) % 34 - 17) < 6.5 * np.clip((Y - 285) / 70, 0, 1))); t.cor(FUE, d & (abs((g + 25) % 34 - 17) < .9)); return t.img
def dobra_(t): q = (t.u * 9) % 1; c = abs(((t.u * 9 + .5) // 1) % 3 - 1) < .5; t.cor(FU); t.cor(FUE, abs(q - .5) < .13); t.cor(CC, c & (t.v > .42 + .5 * abs((t.u * 9 + .5) % 1 - .5)) & (abs(q - .5) > .13)); t.cor(FUF, t.v > .80); return t.img
PLU = corte(A, 'pluma', (-122, 236, -94), (6, 112, -104))
FO = dict(cara=u1('cabeca', face_, 1.4), franja=u1('cabeca', franja_, 1.1), orelha=u1('orelha', orelha_, 1.), cordao=u1('quadril', cordao_, .8), dobra=u1('guarda', dobra_, 1.), cabo=u1('guarda', ouro_f, .8), aroc=u1('guarda', ouro_f, .8), fita=u1('fita', cordao_, .6), conta=u1('fita', cordao_, .6), borla=u1('fita', cordao_, .8), pluma=(('pluma1', 'pluma2', 'pluma3'), PLU, rolo_, .9), rabo=(('rabo1', 'rabo2'), corte(A, 'rabo', (-226, 468, -212)), rolo_, .8))
A.monta(m, mc.TRI, osso, dict(corpo=(corpo_, 1.)), FO)
G0 = V(204, 143, -262); alvo = lambda a, y, z: vira(uni(G0), uni(V(a, y, z)))   # aponta a sombrinha fechada para uma direcao
P3 = lambda x, z, k=1.: {'pluma1': (x * .5, 0, z * .5), 'pluma2': (x, 0, z), 'pluma3': (x * 1.4 * k, 0, z * 1.4 * k)}
M = Caranguejo(m, ['f_E', 'f_D', 't_E', 't_D'], {'f_E': 0, 't_D': .1, 'f_D': .5, 't_E': .6}, .075, lambda t, f: {'pluma1': (0, 0, 1.4 * f * S(t)), 'pluma2': (1.5 * f * S(t, 1, -.1), 0, 2.5 * f * S(t, 1, -.12)), 'pluma3': (2 * f * S(t, 1, -.2), 0, 4 * f * S(t, 1, -.24)), 'fita': (4 * f * S(t, 1, -.15), 0, 4 * f * S(t, 1, -.1)), 'guarda': (.6 * f * S(t, 1, -.05), 0, .5 * f * S(t)), 'rabo1': (0, 2 * f * S(t, 1, .1), 0), 'rabo2': (3 * f * S(t, 1, -.1), 0, 5 * f * S(t, 1, -.05)), **lados('orelha', (1.2 * f * S(t, 1, .1), 0, 0))}, )
def golpe(Z):                                                              # incha, pula mole e cai de barriga, como quem desaba na cama
    enche = {**M.no, 'pos': (0, .02, -.05), 'quadril': (-9, 0, 0), 'cabeca': (-8, 0, 0), 'guarda': (-6, 0, 0), **P3(-6, 0)}; ar = {**M.abre(.02, .02, .10), 'pos': (0, .04, .10), 'salto': .24, 'quadril': (8, 0, 0), 'cabeca': (6, 0, 0), 'guarda': (10, 0, 0), **P3(14, 4), 'fita': (24, 0, 0)}
    bum = {**M.abre(.07, 0, .10), 'pos': (0, -.034, .13), 'quadril': (3, 0, 0), 'cabeca': (12, 0, 0), 'guarda': (-10, 0, 0), **P3(-12, -5), 'fita': (-22, 0, 0), **lados('orelha', (16, 0, -10))}
    return cena((0, Z), (.24, enche), (.32, {**enche, 'pos': (0, -.035, -.06)}), (.45, ar, 'cai'), (.55, bum, 'bate'), (.68, {**bum, 'pos': (0, -.035, .11), **P3(6, 3), 'fita': (10, 0, 0)}), (.85, {**M.no, 'pos': (0, -.01, .03), **P3(-3, -2)}), (1, Z))
M.clipes(dict(espera=3.2, andar=1.1, ataque=1.4, dano=1., vitoria=1.5, queda=2.), golpe, .40, vit=lambda t, h, g: {'guarda': (-8 * h, 0, 5 * S(t)), **P3(-6 * h, 9 * S(t, 1, -.1)), 'fita': (12 * S(t, 2, -.1), 0, 10 * S(t))}, fim={**P3(16, -24), 'guarda': (-4, 0, -10), 'cabeca': (12, 6, 8), **lados('orelha', (20, 0, -12))}, dor={**P3(-14, 10), 'guarda': (-10, 0, 8)})
# natural: amassa a fuligem com as patas alternadas, apoia o queixo e cochila. reacao (pingo de chuva): sacode a orelha atingida e puxa a sombrinha para a testa
def massa(e): d = 'D' if e == 'E' else 'E'; s = 1 if e == 'E' else -1; return {'@f_' + e: (-s * .010, .095, .035, 8, 1), '@f_' + d: (0, 0, 0, 0, 1), 'pos': (-s * .018, -.012, .012), 'quadril': (3, 0, s * 3), 'cabeca': (4, s * 5, -s * 4), **P3(0, -s * 4)}
sono = {'pos': (0, -.022, .02), 'quadril': (2, 0, 0), 'cabeca': (16, 0, 6), '@~cabeca': (0, -.022, .024, 0, 1), '@f_E': (-.022, 0, .03, 0, 1), '@f_D': (.022, 0, .03, 0, 1), **lados('orelha', (14, 0, -10)), 'guarda': (-3, 0, 0), **P3(5, 6)}
M.gesto('natural', 84, (6, {'cabeca': (-5, 0, 0)}), (12, massa('E')), (17, {'pos': (0, -.018, .012), 'cabeca': (4, 0, 0)}), (23, massa('D')), (28, {'pos': (0, -.018, .012), 'cabeca': (5, 0, 0)}), (34, massa('E')), (39, {'pos': (0, -.022, .014), 'cabeca': (7, 0, 0)}), (47, sono), (53, sono), (62, {**sono, 'cabeca': (18, 0, 7)}), (69, {'pos': (0, -.006, 0), 'cabeca': (-6, 0, 0), **P3(-3, -3)}, 'bate'))
OR_ = lambda z, x=0: {'orelha_E': (x, 0, z)}; puxa = {'guarda': alvo(26, 78, 215), 'fita': (-24, 0, 0), '@f_E': (-.02, .10, .05, 8, 1), 'pos': (-.01, -.02, 0), 'quadril': (0, 0, 3), 'cabeca': (8, 0, 3), **OR_(-8, 10), **P3(-5, 4)}
M.gesto('reacao', 42, (3, {**OR_(-26, 10), 'cabeca': (4, -6, 5)}, 'bate'), (6, {**OR_(20), 'cabeca': (2, -6, 5)}), (9, {**OR_(-18), 'cabeca': (2, -4, 4), 'guarda': alvo(230, 200, -120)}), (19, puxa), (25, {**puxa, 'cabeca': (9, 4, 3), 'fita': (6, 0, 0)}), (37, {'guarda': alvo(212, 165, -225), 'fita': (12, 0, 0), 'cabeca': (1, 0, 0)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_l(m, A, 'cara', 'breuco', 25, 440, 27, 12, 62, longe=4.6)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_f(.1, 1.35), folga=2))
