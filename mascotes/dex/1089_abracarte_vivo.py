"""1089 Abracarte, jovem: dragao serpentino que flutua dentro do proprio laco e desenha coracoes com as fitas. Entusiasmado. Nome da ficha e numero provisorio.
O volume mora em abracarte_corpo.py; cores em fitas_vivo.py; movimento em abraco.py (onda que desce do pescoco a cauda, pontas por IK)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from fitas_vivo import *
import abracarte_corpo as mc
A = mc.A; A_[0] = A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Abracarte', (2048, 2048), 26000, min_tri=300)
COB = [('pesc', 'quadril', (1, 214, -6)), ('quadril', None, (-6, 250, -3)), ('c1', 'quadril', (-40, 284, 27)), ('c2', 'c1', (-60, 322, 46)), ('c3', 'c2', (-50, 362, 31)), ('c4', 'c3', (-14, 395, -5)), ('c5', 'c4', (36, 403, -50))]
for n_, pai, c in (COB[1], COB[0], *COB[2:], ('cabeca', 'pesc', (0, 206, 0)), ('queixo', 'cabeca', (0, 186, 12)), ('no', 'quadril', (0, 50, -78)), ('gamE', 'c2', (-34, 340, 20)), ('gemE', 'gamE', (-8, 350, 0)), ('gomE', 'gemE', (-20, 386, -6)), ('gamD', 'c2', (-70, 356, 40)), ('gemD', 'gamD', (-78, 384, 50)), ('gomD', 'gemD', (-72, 412, 58))): m.osso(n_, pai, p(*c))
m.osso('orelha', 'cabeca', p(24, 150, 14), True); m.osso('orelhb', 'orelha', p(58, 138, -32), True)
G1, W1 = ossos_fita(m, A, 'braco', 'bf', [0, .20, .40, .60, .78], 'quadril'); G2, W2 = ossos_fita(m, A, 'alca', 'al', [0, .28, .52, .75], 'no'); G3, W3 = ossos_fita(m, A, 'fita', 'fi', [0, .12, .25, .38, .51, .64, .76, .88], 'no'); G4, W4 = ossos_fita(m, A, 'ponta', 'po', [0, .4], 'no')
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .46; t.cor(TJ); t.cor(TJE, s | (Y > 202) & (z < 22)); c = (z > 4) & (b < np.interp(Y, (170, 176, 186, 214), (0, 30, 34, 26))) & (Y > 176 - .03 * b) & (Y < 214); c |= (z > 6) & (Y > 196) & (b < 19); duo(t, c, CJ2, (Y > 207))
    duo(t, (Y < 166) & (b < 17 * np.clip((164 - Y) / 22, 0, 1)), VJ2, z < -4); t.cor(TT, (z > 58) & (np.hypot(b - 4.5, Y - 168) < 1.1)); boca_p(t, b, Y, z > 14, mc.BO, 2., None, (2., .6)); return t.img
def cobra_t(t):
    a, Y, z = P_(A, t); n = t.n; g = n @ uni(V(.80, 0, .60)); b = n @ SD > .52; duo(t, t.v > -1, TJ2, b); duo(t, g > np.interp(t.v, (0, .12, .6, .9, 1), (.10, .22, .36, .55, .7)), CJ2, (n @ SD > .30) | (t.v > .62)); d = n @ uni(V(-.62, .55, .30)); v = np.clip(1 - abs(t.v - .27) / .085, 0, 1); duo(t, (d > 1 - .30 * v) & (v > 0), VJ2, b); return t.img
def no_t(t): a, Y, z = P_(A, t); b = t.n @ SD > .4; duo(t, t.v > -1, CJ2, b); duo(t, (a + .30 * (Y - 50) < 2) == (z > -78), VJ2, b); return t.img
P1 = lambda tag, *a, **k: pano_(A, tag, CJ2, VJ2, *a, **k)
FO = {'lingua': u1('queixo', liso(LX, LXE, -.35), 1.), 'cobra': u1('quadril', cobra_t, 1.4), 'seta': u1('c5', seta_f(CJ2, VJ2, TJ2), 1.3), 'chifre': (('orelha', 'orelhb'), (.42,), tom(TJ2, .30), 1.2), 'membra': (('orelha', 'orelhb'), (.45,), tom(CJ2, .5), 1.), 'membrb': u1('orelha', tom(CJ2, .5), 1.), 'franja': u1('cabeca', tom(TJ2, .35), 1.), 'crina': u1('cabeca', tom(TJ2, .30), .9), 'no': u1('no', no_t, 1.2),
      'braco': u1('bf0', pano_(A, 'braco', TJ2, VJ2, .90, .16, 2, None, CJ2), 1.1), 'alca': u1('al0', P1('alca', .86, .20, 2), 1.1), 'ponta': u1('po0', P1('ponta', 2., 0), .9), 'fita': u1('fi0', P1('fita', .91, .09, 2), 1.1)}
for l in 'ED': FO.update({'perna' + l: ((f'gam{l}', f'gem{l}'), (.48,), tom(TJ2, .40), 1.), 'pata' + l: u1('gom' + l, tom(TJ2, .40), 1.), **{f'dedo{l}{i}': u1('gom' + l, tom(TJ2, .55), .9) for i in range(3)}})
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca', dict(corpo=(corpo_t, 2.)), FO); s_ = suave_; lb_ = labio(184, 205, 18, 14, 8.)
Cc, kc, _, _ = A.bandas['cobra']; onde = [float(kc[np.linalg.norm(Cc - V(*c), axis=1).argmin()]) for _, _, c in COB]; veste(m, A, {'cobra': ([o for o, _, _ in COB], [0.] + onde[1:]), **W1, **W2, **W3, **W4})
pesap(m, A, PL, 'corpo', ('cabeca', 'queixo', 'pesc'), lambda a, Y, z: (lambda q, g: [q * (1 - g), g])(lb_(a, Y, z), s_((Y - 206) / 10) * s_((16 - z) / 8)))
M = Dragao(m, fitas={**G1, **G2, **G3, **G4}, piso=.13, alto=0., molas={'c5': (1.8, .26, 14), 'no': (1.6, .34, 7), 'orelhb': (2.4, .26, 12), 'bf4': (2.0, .26, 18), 'al3': (1.8, .26, 16), 'fi6': (1.6, .28, 10), 'fi7': (1.5, .26, 16), 'po1': (2., .26, 14), 'gomE': (2.2, .28, 14), 'gomD': (2.2, .28, 14)}); no = M.no
CO_ = ['pesc', 'c1', 'c2', 'c3', 'c4', 'c5']
def SP(g=0., lado=0., fim=None):
    """Curva o corpo inteiro: g > 0 enrola a cauda para a frente; lado > 0 leva a cauda para a esquerda dele."""
    f = g if fim is None else fim; return {o: (-(g + (f - g) * i / 4), 0, lado) for i, o in enumerate(CO_[1:])}
OR = lambda e=0, d=None: {'orelha_E': (e, 0, .5 * e), 'orelha_D': (e if d is None else d, 0, -.5 * (e if d is None else d))}      # positivo ergue
GA = lambda E=0, D=None, k=0: {'gamE': (E, 0, 0), 'gamD': (E if D is None else D, 0, 0), 'gemE': (k, 0, 0), 'gemD': (k, 0, 0)}
def ON(t, a=1., v=1): return {**M.ondula('fi', t, 5.5 * a, .9, v), **M.ondula('al', t, 5 * a, .6, v, .15), **M.ondula('po', t, 5 * a, .5, v, .3), **M.ondula('bf', t, 7 * a, .7, v, .5)}
BR = lambda x=0, y=0, z=0, D=None: {'@p_bf_E': (x, y, z, 0, 1), '@p_bf_D': (-x, y, z, 0, 1) if D is None else (*D, 0, 1)}
FI = lambda x=0, y=0, z=0: {'@p_fi_E': (x, y, z, 0, 1), '@p_fi_D': (-x, y, z, 0, 1)}
AL = lambda y=0, z=0, x=0: {'@p_al_E': (x, y, z, 0, 1), '@p_al_D': (-x, y, z, 0, 1)}
def boia(t, k=1.): return M.soma(PO(.02 * k * S(t, 1, .2), .06 + .06 * k * S(t, 1), 0), M.serpeia(t, CO_, 5.5 * k, .85, 3.5 * k), CB(-2.5 * k * S(t, 1, -.1), 0, -2 * k * S(t, 1, .1)), GA(6 * k * S(t, 1, -.25), 6 * k * S(t, 1, -.35), 5 * k * S(t, 1, -.4)), OR(4 * k * S(t, 1, -.2)))
esp = lambda t: M.soma({**no}, boia(t), ON(t), BC(1.4 * S(t, 2))); Z = esp(0)
def andar(t): return M.soma({**no, **PO(.015 * S(t, 1), .05 + .045 * S(t, 1, .1), 0)}, Q(24 + 3 * S(t, 1, .02)), CB(-20 - 3 * S(t, 1, -.08)), M.serpeia(t, CO_, 12., 1.0, 5.), SP(-7, 0, -3), {'no': (-14, 0, 0)}, GA(26 + 8 * S(t, 1, -.2), 26 + 8 * S(t, 1, -.35), 14), OR(-10 + 4 * S(t, 1, -.2)), ON(t, 1.7), FI(-.10, .10, -.42), AL(.02, -.16), BR(-.05, -.05, -.16), BC(2 * S(t, 1)))
arma = M.soma({**no, **PO(0, .10, -.16)}, Q(-14), CB(8), SP(10, 0, 16), OR(14), GA(-14, -8, 20), FI(.34, .24, -.30), AL(.12, -.20, .05), BR(.10, .22, -.12), BC(-10)); vai = M.soma({**no, **PO(0, .02, .34)}, Q(20), CB(-16), SP(-12, 0, -16), OR(-14), GA(24, 18, 10), FI(-.22, .30, .78), AL(-.08, .30, -.06), BR(-.10, -.06, .40), BC(6))
ataque = cena((0, Z), (.30, arma), (.41, M.soma(arma, PO(0, .02, -.04), FI(.05, .05, -.06), CB(3))), (.53, vai, 'bate'), (.63, M.soma(vai, PO(0, -.02, .03), FI(-.08, -.05, .06), SP(-3))), (.80, M.soma({**no, **PO(0, -.02, .10)}, Q(-4), CB(3), SP(5), FI(.06, .02, .12))), (1, Z))
bate = M.soma({**no, **PO(-.05, .02, -.24)}, Q(-18, 6, 8), CB(-10, 10, 8), SP(12, 5, 20), OR(18, 12), GA(-20, -10, 26), FI(.10, .16, .26), AL(.16, .10), BR(.06, .20, .16), BC(6))
dano = cena((0, Z), (.16, bate, 'bate'), (.38, M.soma({**no, **PO(.03, -.10, -.14)}, Q(10, -4, -6), CB(14, -8, -6), SP(-6, -4), OR(-14), FI(-.06, -.05, -.12), AL(-.10), BR(-.04, -.14, 0), BC(-10))), (.64, M.soma({**no, **PO(-.01, .03, -.04)}, Q(-4, 0, 2), CB(-3, 2, 0), SP(4), OR(5))), (1, Z))
def vitoria(t): h = .5 - .5 * np.cos(4 * np.pi * t); e = S(t, 1); return M.soma({**no, **PO(.05 * e, .04 + .24 * h, 0)}, Q(-8 * h, 14 * e, 9 * e), CB(-6 * h, 0, -5 * e), M.serpeia(t, CO_, 9, .9, 7., 2), SP(5 * h), OR(12 * h - 4), GA(-10 * h, -4 * h, 14 * h), ON(t, 1.4, 2), FI(.10 * h, .30 * h - .05, .05), AL(.16 * h - .05), BR(.04, .30 * h - .06, .05), BC(3 * h))
fim = M.soma({**no, **PO(0, -.60, -.02)}, Q(52, 0, 12), CB(-10, 12, 14), {'pesc': (12, 0, 0), 'c1': (14, 0, 0), 'c2': (12, 0, 0), 'c3': (-8, 0, 0), 'c4': (-16, 0, 0), 'c5': (-14, 0, 0)}, {'no': (-14, 0, -6)}, GA(20, 14, 20), OR(-26, -20), FI(.06, -.10, .20), AL(-.34, .04, .04), BR(.05, -.35, .15), BC(-12))
queda = cena((0, Z), (.12, bate, 'bate'), (.32, M.soma({**no, **PO(.02, -.02, -.12)}, Q(12, 0, -8), CB(10, 0, -8), SP(-4), OR(-6), FI(0, .10, .05))), (.48, M.soma(fim, PO(0, .32, 0), Q(-18), CB(-6), FI(.10, .30, -.05), AL(.30))), (.62, M.soma(fim, PO(0, -.03, 0), CB(8)), 'cai'), (.72, M.soma(fim, PO(0, .05, 0), CB(-6), OR(10)), 'bate'), (.84, fim, 'cai'), (1, fim))
M.faz(dict(espera=3.6, andar=1.25, ataque=1.25, dano=1.1, vitoria=1.8, queda=2.3), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: junta as pontas num coracao, confere o vao e se enrola no centro. reacao (visitante timido): abre o arco de baixo e faz uma passagem
co = M.soma({**PO(0, .10, -.02)}, M.une('fi', 1., 0, -.24, .10), AL(.05), OR(6)); ve = M.soma(co, CB(18, 0, 4), Q(5), SP(5), BR(.04, .10, .05)); en = M.soma(co, PO(.02, .10, 0), Q(-6, 0, -5), CB(6, 12, 10), {'c1': (-8, 0, 8), 'c2': (-14, 0, 14), 'c3': (-24, 0, 24), 'c4': (-32, 0, 30), 'c5': (-36, 0, 32)}, GA(-26, -20, 34), BR(-.34, -.06, .24), OR(-8))
M.gesto('natural', 96, (10, M.soma(PO(0, -.03, -.03), CB(4), FI(.14, .12, .02), AL(.06), OR(6))), (19, M.soma(PO(0, -.02, -.03), CB(-3), FI(.18, .20, .06), AL(.10), OR(9))), (32, co), (42, ve), (54, en), (60, M.soma(en, CB(3, 0, 2))), (76, M.soma(PO(0, .05, 0), SP(8), CB(-3), FI(.10, .16, .06), AL(.08))), (88, M.soma(CB(1), FI(.02, .04, 0))))
ab = M.soma(PO(-.03, .12, -.10), Q(-8, 0, -5), CB(12, -8, -8), FI(.40, .52, .02), AL(.04), SP(9, -5), GA(-14, -10, 20), OR(-6, 4), BR(.02, .02, .06, (-.10, -.22, .34)))
M.gesto('reacao', 48, (4, M.soma(CB(-4, -6, 0), OR(10)), 'bate'), (13, M.soma(ab, FI(-.10, -.10, 0))), (22, ab), (32, M.soma(ab, CB(4, 0, -3), FI(.02, .02, 0))), (41, M.soma(PO(0, .03, -.02), CB(2, -2, -1), FI(.10, .12, 0))))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_v(m, A, PL, 'abracarte', 20.5, 168, 8.6, 11, 8, parte='corpo', iris=AMF, volta='31c9b6', z1=80)
if __name__ == '__main__': r = grava(m, __file__, pinta, MED, caras_p4(.15, 1.25, 1., .9), folga=2); print('fitas: juntam a %s cm; ponta fora do alcance %.1f cm' % ({k: round(100 * v, 2) for k, v in M.junto.items()}, 100 * M.sobra)); sys.exit(r)
