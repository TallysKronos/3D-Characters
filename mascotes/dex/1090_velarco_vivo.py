"""1090 Velarco, adulto: guardiao de dois escudos de lua que abre as fitas em volta de quem protege. Nome da ficha e numero provisorio.
O volume mora em velarco_corpo.py; cores em fitas_vivo.py; movimento em abraco.py (pes por IK, fitas com onda, pontas que se juntam)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from fitas_vivo import *
from batuque_vivo import olho_n, caras_n
import velarco_corpo as mc
A = mc.A; A_[0] = A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Velarco', (2048, 2048), 34000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 206, -3), 0), ('tronco', 'quadril', (0, 188, -1), 0), ('cabeca', 'tronco', (0, 114, -1), 0), ('laco', 'tronco', (0, 58, -52), 0), ('braco', 'tronco', (32, 147, -4), 1), ('antebraco', 'braco', (67, 186, 6), 1), ('mao', 'antebraco', (108, 179, 54), 1), ('coxa', 'quadril', (14, 216, -4), 1), ('canela', 'coxa', (29, 292, 6), 1), ('pe', 'canela', (43, 384, 1), 1), ('saiaf', 'quadril', (10, 202, 12), 1), ('saial', 'quadril', (16, 204, 1), 1), ('saiat', 'quadril', (12, 204, -12), 1), ('ombro', 'tronco', (18, 134, 0), 1),
                      ('cauda0', 'quadril', (0, 214, -14), 0), ('cauda1', 'cauda0', (-2, 268, -30), 0), ('cauda2', 'cauda1', (12, 332, -42), 0), ('cauda3', 'cauda2', (56, 358, -78), 0), ('cauda4', 'cauda3', (100, 345, -112), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
G1, W1 = ossos_fita(m, A, 'alta', 'al', [0, .22, .44, .66, .83], 'laco'); G2, W2 = ossos_fita(m, A, 'baixa', 'ba', [0, .14, .30, .46, .62, .80], 'laco'); G3, W3 = ossos_fita(m, A, 'lacop', 'lp', [0, .4, .7], 'laco')
def torso_t(t): a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .45; duo(t, t.v > -9, TV2, s); w = zig(Y - .55 * b, 19); duo(t, (Y > 158) & (Y < 205) & (w < .34) & (b > 5), CV2, s); return t.img
def cab_t(t): a, Y, z = P_(A, t); duo(t, t.v > -9, TV2, (t.n @ SD > .5) | (Y > 109)); return t.img
def crista_t(t):
    """Escudo da testa: gema vermelha em W sobre verde, resto creme."""
    a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .48; duo(t, t.v > -1, CV2, s); f = t.n[..., 2] > .1
    duo(t, f & (Y < 104.5 - 2.35 * b) & (Y > np.interp(b, (0, 5, 13), (63, 76, 69))), TV2, a < -99); t.cor(TVL, f & (Y < 104.5 - 2.35 * b) & (Y > np.interp(b, (0, 5, 13), (63, 76, 69))) & (a > 0))
    r = f & (Y < 100.5 - 2.6 * b) & (Y > np.interp(b, (0, 5, 10), (67, 80, 74))); duo(t, r, VV2, a < -b * .4 - 99); t.cor(c1('ff6f86'), r & (b < 1.6) & (Y > 76)); return t.img
def espiral(C, V, n=4, larg=.42, de=0., ate=1.): 
    def f(t): b = t.n @ SD > .45; duo(t, t.v > -1, C, b); duo(t, (((t.v * n + 1.0 * abs(((t.u * 2) % 1) - .5)) % 1) < larg) & (t.v > de) & (t.v < ate), V, b); return t.img
    return f
def lua_t(t):
    b = t.n @ SD > .5; duo(t, t.v > -1, CV2, b)
    for v0 in (.47, .74): x = np.arcsin(np.clip(abs(np.sin(2 * np.pi * t.u)), 0, 1)) / (np.pi / 2); d = (1 - t.v - v0) / .075; m_ = (d < 1 - 1.5 * x) & (d > .15 - 1.6 * x) & (x < .78); duo(t, m_, VV2, b)
    return t.img
def alca_t(t): b = t.n @ SD > .35; duo(t, t.v > -1, TV2, b); t.cor(TVL, abs(np.cos(2 * np.pi * t.u)) > .93); return t.img
def gema_v(t): x = t.n[..., 0] * np.sign(t.x + 1e-6); t.cor(VV); t.cor(VVE, (t.v > .5) ^ (x > .2)); t.cor(c1('ff8d9d'), (t.v < .40) & (x < .0)); return t.img
def ve_(t): q = abs(np.sin(2 * np.pi * t.u)); b = t.n @ SD > .5; duo(t, t.v > -1, VV2, b); duo(t, t.v < .60 * (1 - q / .85), CV2, b); return t.img
P1 = lambda tag, *a, **k: pano_(A, tag, CV2, VV2, *a, avesso=TV2, **k)
CR, TE_ = tom(CV2, .48), tom(TV2, .45); FO = {'crista': u1('cabeca', crista_t, 2.4), 'chifre': u1('cabeca', CR, 1.2), 'chifrb': u1('cabeca', CR, 1.2), 'maspa': u1('cabeca', CR, 1.1), 'ombro': u1('ombro', CR, 1.1), 'peito': u1('tronco', CR, 1.2), 'peitv': u1('tronco', ve_, 1.4), 'costa': u1('tronco', CR, .8), 'broche': u1('quadril', ouro2_, 1.2), 'gemab': u1('quadril', gema_v, 1.4),
      'braco': (('braco', 'antebraco'), (.42,), espiral(TV2, CV2, 5, .40, .08, .92), 1.1), 'lamina0': u1('braco', CR, 1.), 'lamina1': u1('antebraco', CR, 1.), 'lamina2': u1('antebraco', CR, 1.), 'pulso': u1('mao', CR, 1.), 'punho': u1('mao', TE_, 1.), 'dedo': u1('mao', TE_, .9), 'lua': u1('mao', lua_t, 1.2), 'alca': u1('mao', alca_t, .9), 'alcb': u1('mao', alca_t, .9),
      'coxa': (('coxa', 'canela'), (.92,), espiral(TV2, CV2, 3, .30, .25, .9), 1.), 'canela': (('canela', 'pe'), (.95,), espiral(TV2, CV2, 3, .30, .3, .85), 1.), 'pe': u1('pe', tom(CV2, .30), 1.1), 'garra': u1('pe', CR, 1.), 'esporao': u1('pe', CR, .8), 'coxap': u1('coxa', CR, 1.1), 'coxav': u1('coxa', ve_, 1.2), 'canelp': u1('canela', CR, 1.1), 'canelv': u1('canela', ve_, 1.2), 'tornoz': u1('canela', CR, .9), 'tornop': u1('pe', CR, 1.),
      'saiaf': u1('saiaf', CR, 1.), 'saial': u1('saial', CR, 1.), 'saiat': u1('saiat', CR, .9), 'saiac': u1('quadril', CR, 1.), 'saiam': u1('quadril', CR, 1.), 'fundo0': u1('saial', TE_, .7), 'fundo1': u1('saiat', TE_, .7), 'cauda': u1('cauda0', TE_, 1.), 'seta': u1('cauda4', seta_f(CV2, VV2, TV2), 1.2),
      'no': u1('laco', tom(VV2), 1.), 'noa': u1('laco', tom(VV2, .3), 1.), 'lacoa': u1('laco', tom(VV2, .35), 1.1), 'lacop': u1('lp0', tom(VV2, .45), 1.), 'alta': u1('al0', P1('alta', .90, .20, 2), 1.), 'baixa': u1('ba0', P1('baixa', .86, .20, 2, faixa=(TV2, .55)), 1.)}
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca' if q[0] == 'cab' else 'tronco', dict(corpo=(torso_t, 1.2), cab=(cab_t, 2.)), FO); s_ = suave_
pesap(m, A, PL, 'corpo', ('tronco', 'quadril', 'cabeca'), lambda a, Y, z: [s_((Y - 184) / 16), s_((122 - Y) / 9)])
Cc, kc, _, _ = A.bandas['cauda']; onde = [float(kc[np.linalg.norm(Cc - V(*c), axis=1).argmin()]) for c in ((0, 214, -14), (-2, 268, -30), (12, 332, -42), (56, 358, -78), (100, 345, -112))]; veste(m, A, {'cauda': ([f'cauda{i}' for i in range(5)], [0.] + onde[1:]), **W1, **W2, **W3})
LV = ('laco', 'al', 'ba', 'lp', 'cauda', 'saia', 'mao')
M = Guardiao(m, fitas={**G1, **G2, **G3}, piso=.24, sem_peso=('laco', 'al', 'ba', 'lp', 'cauda'), est=.15, leve=LV, molas={'laco': (1.7, .36, 5), 'saiaf': (1.9, .28, 14), 'saial': (1.7, .27, 16), 'saiat': (1.6, .27, 16), 'cauda3': (1.8, .26, 14), 'cauda4': (1.6, .24, 18), 'al4': (1.6, .26, 14), 'ba4': (1.5, .28, 9), 'ba5': (1.4, .26, 14), 'lp2': (1.9, .26, 16)}); no = M.no; L = M.L
TO = lambda x=0, y=0, z=0: {'tronco': (x, y, z)}
def BR(E=(0, 0, 0), D=None, cE=0, cD=None, mE=(0, 0, 0), mD=None):
    """(gira x, frente, ergue) de cada braco, em espelho; c = cotovelo para a frente; m = mao com o escudo."""
    D = E if D is None else D; cD = cE if cD is None else cD; mD = mE if mD is None else mD; return {'braco_E': (E[0], -E[1], E[2]), 'braco_D': (D[0], D[1], -D[2]), 'antebraco_E': (0, -cE, 0), 'antebraco_D': (0, cD, 0), 'mao_E': (mE[0], -mE[1], mE[2]), 'mao_D': (mD[0], mD[1], -mD[2])}
def SA(f=0, l=0, t=0): return {'saiaf_E': (-f, 0, .4 * f), 'saiaf_D': (-f, 0, -.4 * f), 'saial_E': (0, 0, l), 'saial_D': (0, 0, -l), 'saiat_E': (t, 0, .5 * t), 'saiat_D': (t, 0, -.5 * t)}
def CD(x=0, y=0): return {f'cauda{i}': (x * k, y * k, 0) for i, k in enumerate((.6, .8, 1., 1., .8))}
def ON(t, a=1., v=1): return {**M.ondula('ba', t, 3.6 * a, .8, v), **M.ondula('al', t, 4.6 * a, .6, v, .18), **M.ondula('lp', t, 4 * a, .5, v, .3)}
BA = lambda x=0, y=0, z=0: {'@p_ba_E': (x, y, z, 0, 1), '@p_ba_D': (-x, y, z, 0, 1)}
AL = lambda x=0, y=0, z=0: {'@p_al_E': (x, y, z, 0, 1), '@p_al_D': (-x, y, z, 0, 1)}
esp = lambda t: M.soma({**no, **PO(.010 * L * S(t, 1, .1), -.022 * L + .009 * L * S(t, 2), 0)}, TO(1. * S(t, 2, -.06), 1.8 * S(t, 1, .05), 0), CB(-1. * S(t, 2, -.12), 4 * S(t, 1, .12), 0), {'ombro_E': (0, 0, 2.5 * S(t, 2, -.08)), 'ombro_D': (0, 0, -2.5 * S(t, 2, -.08))}, BR((0, 2 * S(t, 1, .1), 2.2 * S(t, 2, -.1)), None, 2 * S(t, 2, -.16), None, (0, 0, 2 * S(t, 2, -.2))), CD(1.5 * S(t, 2, -.1), 5 * S(t, 1, -.05)), ON(t), SA(1.5 * S(t, 2, -.2), 1.5 * S(t, 2, -.25), 1.5 * S(t, 2, -.3))); Z = esp(0)
C_, AP = .86, .62
def andar(t):
    b = np.sin(2 * np.pi * (t - AP / 2)); c = M.corpo(t, .034 * L, .030 * L, 2.4, 7, AP); return M.soma({**no, **M.passo(t, C_, .24, AP, 8, 26, 22, 0.), **c}, PO(0, -.050 * L), TO(4 + S(t, 2, .1), -11 * b, 1.8 * np.cos(2 * np.pi * (t - AP / 2))), CB(-3 + 1.2 * S(t, 2, .2), 6 * b, 0), BR((0, 6 - 15 * b, -5), (0, 6 + 15 * b, -5), 8 - 5 * b, 8 + 5 * b), CD(-4 + 3 * S(t, 2), 9 * S(t, 1, -.05)), ON(t, 1.5), BA(-.05, .10, -.40), AL(0, .04, -.16), SA(5 + 5 * S(t, 2, -.1), 3 + 2 * S(t, 2, -.15), 7 + 4 * S(t, 2, -.2)))
# ataque: recolhe os escudos, avanca e fecha as duas luas na frente; as fitas chegam depois
arma = M.soma({**no, **PO(0, -.13 * L, -.12 * L)}, TO(-6, 0, 0), CB(5), PE('E', .05, 0, .04), PE('D', .05, 0, -.16), BR((0, -46, 18), None, -6, None, (0, -14, 0)), SA(4, 6, 2), CD(6), BA(.18, .20, -.24), AL(.05, .10, -.15))
vai = M.soma({**no, **PO(0, -.20 * L, .26 * L)}, Q(3), TO(11, 0, 0), CB(-9), PE('E', .05, 0, .56), PE('D', .05, 0, -.26, 14), BR((-6, 58, -8), None, 22, None, (0, 24, 0)), SA(10, 10, 16), CD(16), BA(-.30, .46, .30), AL(-.12, .22, .10))
ataque = cena((0, Z), (.28, arma), (.40, M.soma(arma, PO(0, -.03 * L, .02 * L), PE('E', 0, .12, .24, -6), BR((0, -8, 4)))), (.52, vai, 'bate'), (.66, M.soma(vai, TO(2), BR((0, 5, -2), None, 3), BA(-.08, -.06, .20), SA(-4, -2, -5))), (.82, M.soma({**no, **PO(0, -.07 * L, .08 * L)}, TO(2), CB(-2), PE('E', .02, .10, .24, 6), PE('D', .02, 0, -.08), BR((0, 10, 4), None, 6), BA(.05, .05, 0))), (1, Z))
bate = M.soma({**no, **PO(.02 * L, -.08 * L, -.14 * L)}, Q(-4, -6, -4), TO(-12, -8, -6), CB(-13, -10, -8), PE('D', .04, 0, .02), PE('E', .06, .16, -.10, 4), BR((0, -14, 24), (0, 6, 14), 6, 10), SA(12, 8, 4), CD(12, 6), BA(.10, .22, .24), AL(.04, .12, .12))
dano = cena((0, Z), (.17, bate, 'bate'), (.40, M.soma({**no, **PO(-.01 * L, -.15 * L, -.10 * L)}, TO(11, 5, 4), CB(11, 6, 5), PE('D', .04, 0, .02), PE('E', .06, 0, -.28), BR((0, 34, -8), (0, 28, -6), 18, 14), SA(-3, 2, 6), CD(-8, -4), BA(-.05, -.05, -.10))), (.66, M.soma({**no, **PO(0, -.06 * L, -.03 * L)}, CB(-2), PE('D', .02, 0, 0), PE('E', .03, .12, -.12, 12), BR((0, 10, 0), None, 6))), (.86, M.soma({**no, **PO(0, -.03 * L, 0)}, BR((0, 3, 0)))), (1, Z))
def vitoria(t):
    h = s_(S(t, 1, 0) * .5 + .5); g = 1 - h; return M.soma({**no, **PO(0, -.13 * L * g + .0 * h, 0)}, PE('E', .06 * g, 0, .04 * g), PE('D', .06 * g, 0, -.04 * g), TO(-7 * h + 6 * g, 0, 0), CB(-9 * h + 7 * g), BR((-14 * h, 10 * h + 26 * g, 44 * h - 14 * g), None, 8 * h + 12 * g, None, (0, 0, 14 * h)), CD(6 * h - 5 * g, 8 * S(t, 1, .2)), ON(t, 1.2), BA(.24 * h - .06 * g, .55 * h - .04 * g, .10 * h), AL(.06 * h, .20 * h - .10 * g, 0), SA(6 * h - 2 * g, 8 * h, 6 * h))
fim = M.soma({**no, **PO(0, -.55 * L, -.06 * L)}, Q(4, 0, -2), TO(20, -4, -3), CB(24, -8, -6), PE('D', .06, 0, .30), PE('E', .10, .02, -.40, 48), BR((0, 26, 0), (0, 20, 2), 20, 16, (0, 0, 14)), SA(34, 26, 44), {'cauda0': (30, 0, 0), 'cauda1': (24, 0, 0), 'cauda2': (6, 0, 0), 'cauda3': (0, 0, 0)}, BA(.12, -.30, -.30), AL(.04, -.45, -.10))
queda = cena((0, Z), (.12, bate, 'bate'), (.30, M.soma({**no, **PO(-.01 * L, -.13 * L, -.07 * L)}, TO(8, 3, 4), CB(10, 0, 5), PE('D', .04, 0, .02), PE('E', .08, 0, -.22), BR((0, 18, -8), None, 12), SA(8, 6, 12), CD(6))), (.44, M.soma(fim, PO(0, .22 * L, 0), TO(-10), CB(-16), PE('D', 0, .08, -.12), PE('E', 0, 0, .12, -14), BA(0, .25, 0), AL(0, .30, 0))), (.60, M.soma(fim, PO(0, -.03 * L, 0), TO(5), CB(7)), 'cai'), (.70, M.soma(fim, PO(0, .03 * L, 0), TO(-4), CB(-6)), 'bate'), (.82, fim, 'cai'), (1, fim))
M.faz(dict(espera=4.0, andar=1.15, ataque=1.35, dano=1.15, vitoria=1.8, queda=2.4), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: abre as fitas num grande circulo, sustenta o abrigo e recolhe as pontas em pares. reacao (companheiro em fuga): afasta os arcos da frente e guarda as laterais
ab = M.soma({**PO(0, -.05 * L, 0)}, PE('E', .10, 0, .04), PE('D', .10, 0, -.02), TO(-5), CB(4), BR((0, -18, 26), None, 0, None, (0, -8, 6)), BA(.70, .90, .30), AL(.15, .24, .05), SA(5, 8, 5), CD(4, 8)); gu = M.soma({**PO(0, -.07 * L, 0)}, PE('E', .10, 0, .04), PE('D', .10, 0, -.02), TO(4), CB(9), BR((0, -8, 16), None, 6, None, (0, 0, 6)), M.une('ba', 1., 0, .55, 1.75), AL(.10, .10, .20), SA(3, 6, 4), CD(2, 4))
M.gesto('natural', 120, (12, M.soma({**PO(0, -.05 * L, 0)}, TO(6), CB(7), BR((0, 26, -8), None, 14), BA(-.10, .06, .05), PE('E', .05, .07, .02), SA(-2))), (24, M.soma({**PO(0, -.06 * L, 0)}, PE('E', .10, 0, .04), PE('D', .05, .07, -.01), TO(5), CB(6), BR((0, 24, -4), None, 14), BA(0, .12, .05))), (42, ab), (60, gu), (67, gu), (73, M.soma(gu, CB(2, 0, 0))), (90, M.soma(ab, BA(-.35, -.45, -.10), BR((0, 14, -12)), CB(-4))), (102, M.soma({**PO(0, -.03 * L, 0)}, PE('E', .05, .06, .02), PE('D', .10, 0, -.02), TO(3), CB(4), BR((0, 16, -4), None, 10), BA(.02, .08, 0))), (111, M.soma({**PO(0, -.015 * L, 0)}, PE('D', .05, .06, -.01), BR((0, 5, 0), None, 3), CB(1))))
fu = M.soma({**PO(0, -.09 * L, -.04 * L)}, PE('E', .14, 0, .10), PE('D', .10, 0, -.10), TO(3, 10, 0), CB(4, 12, 4), BR((0, -34, 12), (0, -40, 10), 0, 0, (0, -22, 0)), BA(.62, .55, .10), AL(.20, .16, 0), SA(4, 9, 6), CD(6, 10))
M.gesto('reacao', 60, (4, {**CB(-3, 14, 0)}, 'bate'), (14, M.soma({**PO(0, -.05 * L, -.02 * L)}, PE('E', .08, .10, .06), CB(0, 12, 2), TO(0, 6, 0), BR((0, -12, 6)), BA(.25, .22, 0))), (27, fu), (40, M.soma(fu, CB(3, -6, -2), TO(0, -4, 0))), (51, M.soma({**PO(0, -.03 * L, 0)}, PE('E', .06, .08, .04), PE('D', .04, 0, -.04), CB(1, 3, 1), BR((0, -6, 2)), BA(.12, .12, 0))))
rv.separa_forro(m); rv.margem(m); pinta, MED, OC_, NO_ = olho_n(m, A, PL, 'velarco', 'cab', 11.2, 96.6, 5.8, 3.7, 36, foco=(-.05, 0), pup=(.20, .72), volta='0b6a66', osso='cabeca')
if __name__ == '__main__': r = grava(m, __file__, pinta, MED, caras_n(.35, 1.5, .55, 0., -.3), folga=2); print('fitas: juntam a %s cm; ponta fora do alcance %.1f cm' % ({k: round(100 * v, 2) for k, v in M.junto.items()}, 100 * M.sobra)); sys.exit(r)
