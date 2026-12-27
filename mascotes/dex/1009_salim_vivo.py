"""1009 Salim, bebe: bolinha azul-marinho de olhos apertados embaixo de uma casca de sal facetada, com cristais, um tubo de bocal amarelo e dois pezinhos de nadadeira. Envergonhado. Sem boca. Numero provisorio.
O volume mora em salim_corpo.py; cores, olho e gestos da familia em mare_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from mare_vivo import *
import salim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Salim', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 470, 30), 0), ('cabeca', 'quadril', (0, 410, 36), 0), ('casco', 'cabeca', (0, 330, 0), 0), ('tub', 'casco', (0, 214, 12), 0), ('coxaf', 'quadril', (84, 440, 124), 1), ('pef', 'coxaf', (190, 470, 131), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
G = next(g for t, g, *_ in A.F if t == 'casca'); VV = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).max(1))]; VV = VV / VV[-1]
FR = ([(101, 235), (126, 268), (100, 306)], [(36, 238), (54, 244), (44, 250)], [(180, 300), (170, 322)], [(70, 270), (56, 262)]); CO = ([(57, 250), (80, 300), (127, 340), (152, 325)],)
def casca_(t):
    a, Y, z = P_(A, t); a = abs(a); s = t.v > VV[2]; t.cor(SA); t.cor(SAE, s | (t.v < VV[1] * .8))
    for L in (FR if 1 else ()): t.cor(LAR, (z > 20) & ~s & (linha_(a, Y, L) < 3.2))
    for L in CO: t.cor(LAR, (z < -60) & ~s & (linha_(a, Y, L) < 3.2))
    t.cor(LAR, (z < -60) & ~s & (Y > 266) & (Y < 290) & (a < 17 * (290 - Y) / 24)); return t.img
FO = dict(corpo=u1('cabeca', liso(MR, MRE, -.42), 1.4), casca=u1('casco', casca_, 1.3), cristal=u1('casco', cristal_, .9), cristalb=u1('casco', cristal_, .9), pe=(('coxaf', 'pef'), (.6,), liso(AZ_, AZS, -.28, CRL, .975), 1.1), tubo=u1('tub', tubo_t(8), 1.1), bocal=u1('tub', bocal_t, 1.), fundo=u1('tub', fundo_, .3))
A.monta(m, mc.TRI, None, {}, FO); M = Maquina(m, {'f_E': ('coxaf_E', [], 'pef_E', []), 'f_D': ('coxaf_D', [], 'pef_D', [])}); no = M.no
KA = lambda y, x=0, z=0, k=0.: {'@~casco': (0, y, k, 0, 1), 'casco': (x, 0, z)}; TU = lambda y, x=0, z=0: {'@~tub': (0, y, 0, 0, 1), 'tub': (x, 0, z)}; PE = lambda x=0, y=0, z=0, g=0: {'@f_E': (x, y, z, g, 1), '@f_D': (-x, y, z, g, 1)}
esp = lambda t: {**no, 'cabeca': (1. * S(t, 1, -.1), 1.2 * S(t, 1, .3), .7 * S(t, 1, .1)), **KA(-.002 + .0025 * S(t)), **TU(.002 * S(t, 1, -.1), 1.2 * S(t, 1, -.15), 1.2 * S(t, 1, .1))}; Z = esp(0)
def andar(t): h, g = max(0., S(t)), max(0., -S(t)); return {**PE(0, .035 * h, .03 * S(t, 1, .1) + .0, 10 * h), 'salto': .045 * h, 'quadril': (8 * S(t, 1, .1), 0, 4 * S(t, 1, .25)), 'cabeca': (-4 * h + 3 * g, 0, 0), **KA(.014 * h - .016 * g, -3 * h), **TU(.006 * h - .004 * g, -7 * S(t, 1, -.12))}      # pulinhos de quem nao quer ser visto
enche = {**no, 'pos': (0, 0, -.03), 'quadril': (-9, 0, 0), 'cabeca': (-5, 0, 0), **KA(.016), **TU(.030, -10)}; cospe = {**PE(.01, 0, .02), 'pos': (0, .004, .05), 'quadril': (20, 0, 0), 'cabeca': (14, 0, 0), **KA(-.022, 8, 0, .01), **TU(-.020, 34)}      # curva-se e aponta o bocal para o alvo
ataque = cena((0, Z), (.26, enche), (.38, {**enche, **KA(.020), **TU(.036, -13)}), (.57, cospe), (.67, {**cospe, 'quadril': (14, 0, 0), **TU(-.008, 26)}), (.83, {**no, 'quadril': (-4, 0, 0), **KA(.008), **TU(.006, -6)}), (1, Z))
susto = {**PE(0, .02, -.03), 'pos': (0, .012, -.07), 'quadril': (-15, 9, 7), 'cabeca': (-5, -6, 0), **KA(-.030), **TU(-.010, -14, 6)}
dano = cena((0, Z), (.15, susto, 'bate'), (.40, {**no, 'pos': (0, 0, -.05), 'quadril': (7, -5, -6), **KA(-.034), **TU(-.020, 10, -5)}), (.65, {**no, 'pos': (0, 0, -.02), 'quadril': (-2, 0, 2), **KA(-.020), **TU(0, -4)}), (1, Z))
def vitoria(t): h, g = max(0., S(t, 2)), max(0., -S(t, 2)); return {**PE(0, .05 * h, 0, 14 * h), 'salto': .085 * h, 'quadril': (-6 * h, 0, 9 * S(t)), 'cabeca': (0, 10 * S(t, 1, .1), 0), **KA(.020 * h - .022 * g), **TU(.026 * h - .012 * g, -6 * h, 7 * S(t, 1, -.1))}
fim = {**PE(.03, 0, .02), 'pos': (0, 0, 0), 'quadril': (5, 0, 13), 'cabeca': (7, 0, 5), **KA(-.036, 6, 4), **TU(-.026, 14, 13)}
queda = cena((0, Z), (.12, susto, 'bate'), (.32, {**no, 'quadril': (-4, 0, -12), **KA(.010), **TU(.004, 0, -12)}), (.54, {**fim, 'quadril': (7, 0, 17)}, 'cai'), (.64, {**fim, 'quadril': (4, 0, 10), **TU(-.018, 6, 6)}, 'bate'), (.75, fim), (1, fim))
M.faz(dict(espera=2.4, andar=.7, ataque=1.1, dano=.8, vitoria=1.2, queda=1.7), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda)
# natural: enche o bocal, segura um espirro e se encolhe quando a gota escapa. reacao (respingo): fecha os olhos e usa uma nadadeira como viseira
cheio = {'cabeca': (-8, 0, 0), 'quadril': (-5, 0, 0), **KA(.012), **TU(.026, -8)}
M.gesto('natural', 72, (7, {'cabeca': (5, 0, 0), **KA(-.012), **TU(-.008, 4)}), (14, {'cabeca': (-2, 0, 0), **KA(.006), **TU(.010, -3)}), (28, {**cheio, **KA(.009), **TU(.020, -5)}), (40, cheio), (43, {**cheio, 'cabeca': (-9, 0, 3), **TU(.028, -10, 4)}), (46, {**cheio, 'cabeca': (-9, 0, -3), **TU(.028, -10, -4)}), (53, {**PE(.02), 'cabeca': (12, 0, 0), 'quadril': (6, 0, 0), **KA(-.036, 5), **TU(-.030, 18)}), (61, {**PE(.01), 'cabeca': (6, 0, 0), **KA(-.028), **TU(-.014, -4)}), (67, {**KA(.004), **TU(.004, 2)}))
vis = {'@f_E': (-.045, .250, .090, -34, 1), 'quadril': (-3, 0, -4), 'cabeca': (5, -9, -3), **KA(-.010), **TU(0, -6, -4)}
M.gesto('reacao', 36, (4, {'cabeca': (-5, 9, 3), **KA(-.012), **TU(0, 6)}, 'bate'), (9, {**vis, '@f_E': (.0, .15, .09, -8, 1)}), (16, vis), (23, {**vis, 'cabeca': (7, -5, -2)}), (30, {'@f_E': (0, .05, .04, 6, 1), 'cabeca': (1, 0, 0)}))
rv.separa_forro(m); rv.margem(m); AP = lambda t, u, v: t.cor(CIA, linha_(u * 40, v * 46, [(27, 27), (-27, 0), (27, -27)]) < 5.2)
pinta, MED = olho_m(m, A, {}, 'salim', 58, 376, 40, 46, 0, volta='203156', oval=True, parte='corpo', longe=4.6, aperta=(1., 1.), pinta_=AP)
CA_ = caras_c(-.1, 1.0, -.6, 1.05, .3); FE = SO
for n_ in ('neutro', 'feliz', 'bravo', 'dormindo', 'ferido', 'desconfiado'): CA_[n_].update(FE, bravo=0, baixo=0)
CA_['piscadinha'].update(abre=1.05, arco=6.); CA_['triste'].update(abre=1.05, baixo=0, bravo=-.45); CA_['animado'].update(abre=1.12); CA_['assustado'].update(abre=1.15)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CA_, folga=2))
