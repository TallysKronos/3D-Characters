"""1060 Nivara (numero provisorio), Armadura Soulform: gata preta de coroa lunar, com asa de garras na direita anatomica e rabo de rosa e fitas na esquerda.
O volume mora em nivara_corpo.py. A boca e so traco, como na ficha."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from moldura_vivo import *
import nivara_corpo as mc
from nivara_corpo import uv_
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Nivara', (2048, 2048), 34000, min_tri=300)
JE, JD = (mc.OE, mc.CE, mc.ME), (mc.OD, mc.CD, mc.MD)
for n_, pai, c in (('quadril', None, (0, 222, 4)), ('tronco', 'quadril', (0, 192, 7)), ('cabeca', 'tronco', (0, 122, 3)), ('penduro', 'cabeca', (0, 6, -20)), ('pelo', 'tronco', (0, 130, -14)), ('abaF', 'quadril', (0, 212, 24)), ('abaT', 'quadril', (0, 220, -26)), ('asa1', 'tronco', (-34, 150, -26)), ('asa2', 'asa1', (-134, 190, -56)), ('pulso', 'asa1', (-76, 118, -34)), ('fio1', 'asa2', (-207, 352, -70)), ('fio2', 'asa1', (-168, 288, -72)), ('r1', 'quadril', (12, 196, -16)), ('r2', 'r1', (82, 206, -102)), ('r3', 'r2', (152, 166, -175)), ('r4', 'r3', (162, 70, -184))): m.osso(n_, pai, p(*c))
junta_b(m, A, 'tronco', JE, JD)
for n_, pai, c in (('orelha', 'cabeca', (18, 94, 2)), ('abaP', 'quadril', (18, 208, 18)), ('lado', 'quadril', (28, 212, 10)), ('fio3', 'lado', (81, 366, 22)), ('manto', 'tronco', (18, 146, -26)), ('garras', 'mao', (104, 246, 56)), ('coxa', 'quadril', (18, 240, 4)), ('canela', 'coxa', (21, 326, 6)), ('pe', 'canela', (18, 438, 11))): m.osso(n_, pai, p(*c), True)
PR, PRE, PRL, PL_, PLE, PLL, MG, MGE, MGL, CR_, CRE, OU, OUE, OUL, BR, BRE, RS, RSE, RSL, VD, VDE = map(c1, ('3e1636', '260c22', '64285a', '5e1c4e', '43133a', '7e2c68', 'b0146a', '7c0f50', 'e0308c', 'fef0d6', 'dcb79a', 'ffc90e', 'e08a0c', 'fff08a', 'fdf9ff', 'dcc0e6', 'd8156c', '960c48', 'ff5fa0', '2fe05a', '0e8a34'))
ouro_ = par3(OU, OUE, OUL, .93, -.14); creme_ = par3(CR_, CRE, CR_, .99, -.25); rosa_ = lambda t: (t.cor(RS), t.cor(RSE, (t.v > .66) | (t.v < .06)), t.cor(RSL, (t.v > .20) & (t.v < .36) & (t.n @ uni(V(-.5, 0, .8)) > .80)), t.img)[-1]; preto_ = par3(PR, PRE, PRL, .95, -.25); mag_ = par3(MG, MGE, MGL, .95, -.25); garra_ = par3(OU, OUE, OUL, .84, -.05)
C_, B_, F_, G_, V_ = (MG, MGE), (CR_, CRE), (PL_, PLE), (OU, OUE), (PL_, PLE)
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(PR); t.cor(PRE, t.n[..., 1] < -.35); M = (Y > 164) & (Y < 208) & (z > 4) & (b < 9 - .1 * abs(Y - 186)); t.cor(MG, M); t.cor(MGE, M & (b > 7 - .1 * abs(Y - 186))); t.cor(PRL, (Y > 244) & (t.n @ uni(V(-.5, .2, .8)) > .94)); return t.img
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(PR); t.cor(PRE, (t.n[..., 1] < -.45) & (Y > 112)); f = z > 6; r1 = np.hypot(a, (Y - 94.6)); r2 = np.hypot(a / 4.6, (Y - 92.4) / 4.4); t.cor(BR, f & (r1 < 6.2) & (r2 > 1))
    t.cor(PRL, f & (t.n @ uni(V(0, .75, .6)) > .97) & (r1 > 7)); t.cor(c1('c98ab4'), (z > 22) & (b < 2.4) & (Y > 111.5) & (Y < 114 - .4 * b)); t.cor(c1('a86a96'), (z > 14) & (abs(Y - 118 - .9 * np.sin(np.clip(b / 6, 0, 1) * np.pi)) < .45) & (b < 6)); t.cor(PRE, poli(b, Y, [(4.4, 109.5), (9, 102), (16.5, 98.5), (17.5, 101.5), (12, 110)]) & f); return t.img
def orelha_(t): t.cor(PR); q = t.n[..., 2] > .30; a = P_(A, t)[0]; t.cor(CR_, q); t.cor(PRE, q & (t.n @ uni(V(-.55, .05, .84)) > .70) & (t.v < .82)); return t.img
def braco_(t): preto_(t); return t.img
def olho_asa(t, u, v, u0, v0, ru, rv_, g=0., anel=.46, cor=CR_, dentro=V_[0], passo=.12):
    c, s = np.cos(np.radians(g)), np.sin(np.radians(g)); x, y = u - u0, v - v0; X, Y = (x * c + y * s) / ru, (y * c - x * s) / rv_; r = np.hypot(X, Y); r2 = np.hypot(X + passo, Y + passo * .8); t.cor(cor, r < 1); t.cor(dentro, r2 < 1 - anel); return r
def pano_(tag, bi, bo, bb, eyes, lam_=1., lua_=False, faixa=.62):
    """bi, bo, bb = moldura de dentro, de fora e da bainha em partes; ouro na bainha e na beira de fora, creme por dentro da moldura; campo ameixa em cima e magenta embaixo."""
    def f(t):
        u, v, fr = uv_(A, tag, t); t.cor(PL_); t.cor(PLL, (v < .30) & (abs(u - .5) < .10)); lim = faixa - .22 * np.sin(np.pi * u); t.cor(MG, v > lim); t.cor(MGE, v > 1.12 - .30 * u)
        for e in eyes: olho_asa(t, u, v, *e, anel=.20 if lua_ else .46, dentro=(MG if e[1] > lim.mean() else PL_), passo=.42 if lua_ else .12)
        w = bb * (1 + .5 * abs(2 * u - 1)); t.cor(CR_, (u < bi * 1.7) | (u > 1 - bo * 1.7) | (v > 1 - w * 1.9)); t.cor(OU, (u < bi * .75) | (u > 1 - bo * .75) | (v > 1 - w)); t.cor(OUE, (v > 1 - w * .35) | (u < bi * .2) | (u > 1 - bo * .2)); return t.img
    return f
def anel_l(Yc, hw, hh):
    def f(t, x, d, dentro): r = abs(x) / hw + abs(P_(A, t)[1] - Yc) / hh; t.cor(CR_, dentro & (r < 1)); t.cor(CRE, dentro & (r < 1) & (x > 0)); return t
    return f
def risco(t, x, d, dentro): t.cor(CR_, dentro & (abs(x - 1.) < 1.5 - .05 * abs(d - 44)) & (d > 26) & (d < 66)); t.cor(PL_, dentro & (d < 22)); return t
def rabo_(t):
    a, Y, z = P_(A, t); t.cor(CR_); q = 2 * np.pi * t.u; t.cor(CRE, t.n[..., 1] < -.45); t.cor(OU, t.n[..., 1] < -.62); t.cor(MG, (t.n[..., 1] < -.80)); t.cor(PL_, t.v < .10)
    for v0, r0 in ((.24, .070), (.42, .066), (.59, .056)):
        for lado in (uni(V(.35, .30, .88)), uni(V(-.35, .20, -.88))): e = t.n @ lado; e = np.arccos(np.clip(e / np.maximum(e.max(1, keepdims=True), .3), -1, 1)); r = np.hypot((t.v - v0) / r0, e / .72); t.cor(PL_, r < 1); t.cor(CR_, r < .50)
    return t.img
def pluma_(t): t.cor(PL_); t.cor(PLE, t.n[..., 1] < -.05); t.cor(PLL, (t.n[..., 1] > .70) & (t.v < .85)); return t.img
def pelo_(t): t.cor(BR); t.cor(BRE, t.n[..., 1] < -.18 + .16 * np.sin(6.5 * t.v + .6)); return t.img
def coroa_(t): ouro_(t); t.cor(OUL, (abs(t.n @ uni(V(0, .2, 1.)) - .80) < .07) & (t.v > .12) & (t.v < .8)); return t.img
def pulso_(t): preto_(t); return t.img
OUR = lambda o, d=.9: u1(o, ouro_, d); gm = lambda o, tag, k=(RS, RSE, RSL): u1(o, joia_(A, tag, *k), 1.3)
FO = {'orelha': u1('orelha', orelha_, 1.3), 'bigode': u1('cabeca', lambda t: t.cor(BR).img, .6), 'coroa': u1('cabeca', coroa_, 1.1), 'coroa2': u1('cabeca', coroa_, 1.), 'rosac': u1('cabeca', rosa_, 1.1), 'penduro': OUR('penduro', 1.), 'pendurog': gm('penduro', 'pendurog', (OU, OUE, OUL)), 'pelob': u1('pelo', lambda t: (t.cor(BRE), t.cor(BR, t.n[..., 1] > .3), t.img)[-1], .8), 'pelo': u1('pelo', pelo_, 1.), 'rosap': u1('tronco', rosa_, 1.2),
      'peito': u1('tronco', placa_(A, 'peito', B_, G_, F_, 3.), 1.3), 'gemap': gm('tronco', 'gemap'), 'ventre': u1('tronco', ouro_, 1.), 'ombreira': u1('tronco', placa_(A, 'ombreira', B_, G_, F_, 3.4), 1.1), 'braco': (('tronco', 'braco', 'antebraco'), (.12, .46), braco_, 1.), 'cotov': u1('antebraco', creme_, 1.), 'arogold': OUR('antebraco', 1.), 'antebr': u1('antebraco', mag_, 1.), 'farpa': u1('antebraco', placa_(A, 'farpa', B_, G_, G_, 2.6), 1.), 'mao': u1('mao', preto_, 1.), 'garra': u1('garras', garra_, 1.1),
      'fecho': u1('quadril', placa_(A, 'fecho', C_, G_, F_, 4.6), 1.3), 'gemaf': gm('quadril', 'gemaf', (c1('f04cb0'), c1('b0146a'), c1('ffc2ee'))), 'farpac': u1('quadril', placa_(A, 'farpac', B_, G_, F_, 2.4), 1.), 'cinto': OUR('quadril'), 'saiaF': (('quadril', 'abaF'), (.10,), placa_(A, 'saiaF', C_, G_, F_, 4.6, None, anel_l(268, 9, 24)), 1.5), 'saia1': (('quadril', 'abaP'), (.10,), placa_(A, 'saia1', C_, G_, F_, 4.4, None, risco), 1.3), 'saia2': (('quadril', 'abaP'), (.10,), placa_(A, 'saia2', F_, B_, F_, 4.), 1.2),
      'lado': (('quadril', 'lado'), (.08,), pano_('lado', .10, .07, .075, [(.50, .60, .24, .115, -10)], 1., True, .46), 1.5), 'forro0': (('quadril', 'lado'), (.10,), placa_(A, 'forro0', F_, G_, F_, 2.), .9), 'forro1': (('quadril', 'coxa'), (.10,), mag_, .8), 'forro2': (('quadril', 'abaT'), (.10,), lambda t: (t.cor(MGE), t.cor(PL_, t.v < .5), t.img)[-1], .8), 'joelho': u1('coxa', joia_(A, 'joelho', CR_, CRE, c1('fffaf0'), .10, .80), 1.1),
      'costas0': u1('tronco', placa_(A, 'costas0', B_, G_, F_, 4.4), 1.1), 'costas1': u1('quadril', placa_(A, 'costas1', C_, G_, F_, 4.6), 1.1), 'saiaC': (('quadril', 'abaT'), (.10,), placa_(A, 'saiaC', C_, G_, F_, 4.6, None, anel_l(292, 9, 26)), 1.3), 'saia3': (('quadril', 'abaT'), (.10,), placa_(A, 'saia3', C_, G_, F_, 4.4), 1.1), 'saia4': (('quadril', 'abaT'), (.10,), placa_(A, 'saia4', F_, B_, F_, 4.2), 1.),
      'manto': (('tronco', 'manto'), (.06,), pano_('manto', .09, .055, .055, [(.52, .54, .22, .095, 0)], 1., False, .74), 1.6), 'asa': (('asa1', 'asa2'), (.5,), pano_('asa', .07, .05, .055, [(.52, .46, .24, .13, -14)], 1., False, .60), 1.8), 'asas': (('asa1', 'asa2'), (.5,), placa_(A, 'asas', V_, G_, F_, 5., None, lambda t, x, d, dn: (olho_asa(t, x, d, 0., 52., 9., 17., 0, .50), t.cor(MG, dn & (d > 96)))), 1.4), 'asaf': (('asa1', 'asa2'), (.6,), placa_(A, 'asaf', (MGE, PLE), (MGE, PLE), F_, 2.), .9), 'aro': u1('asa1', ouro_, 1.), 'barra': (('asa1', 'asa2'), (.4,), ouro_, 1.), 'pulso': (('asa1', 'pulso'), (.14,), pulso_, 1.), 'garraa': u1('pulso', garra_, 1.1),
      'rabo': (('r1', 'r2', 'r3'), (.30, .58), rabo_, 1.4), 'rosar': u1('r4', rosa_, 1.1), 'pluma': u1('r4', pluma_, 1.), **{f'tira{i}': u1('r4', placa_(A, f'tira{i}', C, B, F, 1.8), 1.) for i, (C, B, F) in enumerate(((B_, B_, C_), (B_, B_, (CR_, CRE)), (F_, F_, C_), (F_, C_, F_), (C_, C_, C_)))}, 'greva': (('canela', 'pe'), (.999,), None, 1.)}
def greva_(t): c = np.sin(2 * np.pi * t.u); t.cor(OU); t.cor(OUE, t.n @ uni(V(.5, -.1, -.5)) > .35); t.cor(OUL, (t.n @ uni(V(-.45, .15, .85)) > .93)); t.cor(CR_, (t.v < .30) & (t.v > .16)); return t.img
def tira0_(t): placa_(A, 'tira0', B_, B_, C_, 1.8)(t); t.cor(RS, (t.u * 12 < 3.2)); return t.img
FO['tira0'] = u1('r4', tira0_, 1.); FO['greva'] = u1('canela', greva_, 1.1); mp = 0
for i, (tag, G, par_, f_) in enumerate(A.F):                              # a segunda greva e a ponta do pe
    if tag == 'greva': mp += 1; A.F[i] = ('greva' if mp == 1 else 'ponta', G, par_, f_)
FO['ponta'] = u1('pe', greva_, 1.1)
for f in (1, 2, 3):
    FO[f'fio{f}'] = u1(f'fio{f}', ouro_, 1.); FO[f'fio{f}g'] = gm(f'fio{f}', f'fio{f}g', (OU, OUE, OUL))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    return ('coxa' if Y < 328 else 'canela') if nome == 'perna' and a > 6 and Y > 244 else 'tronco' if Y < 200 else 'quadril'
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cabeca_, 2.8), corpo=(corpo_, 1.)), FO)
T = Torto(m, A, JE, JD); RB = lambda x=0, y=0, z=0: {'r1': (x * .4, y * .5, z), 'r2': (x * .7, y, z), 'r3': (x, y * 1.2, z), 'r4': (x * 1.3, y * 1.4, z * 1.4)}
SA = lambda x=0, z=0: {'abaF': (x, 0, 0), 'abaT': (-x * .8, 0, 0), **lados('abaP', (x * .8, 0, z * .4)), **lados('lado', (x * .3, 0, z)), **lados('manto', (-x * .5, 0, z * .7))}
AS = lambda x=0, y=0, z=0: {'asa1': (x, y, z), 'asa2': (x * 1.2, y * 1.4, z * 1.2)}; PU = lambda x=0, z=0: {'pulso': (x, 0, z)}; PE = lambda x=0, z=0: {'penduro': (x, 0, z), 'fio1': (x, 0, z), 'fio2': (x, 0, z), **lados('fio3', (x, 0, 0), (x, 0, 0))}; GA = lambda x=0: lados('garras', (x, 0, 0)); OR = lambda x=0, z=0: lados('orelha', (x, 0, z)); PO = lambda x=0, z=0: {'pelo': (x, 0, z)}
def golpe(Z, pn):                                                          # recolhe a asa, gira e rasga com as duas garras; a mao da asa desce junto por cima
    arma = {**Z, **T.r(((.80, .30, .10), (.42, .86, -.10)), ((.86, .30, -.20), (.60, .78, -.10))), **pes((.05, 0, .10, 0), (.06, 0, -.12, 0)), 'baixa': .07, 'leva': -.07, 'quadril': (0, -12, 0), 'tronco': (-6, -20, 0), 'cabeca': (4, 28, 0), **AS(-6, 14, -12), **PU(-14, -10), **GA(-12), **RB(-5, 10, 4), **SA(5, 4), **PE(6, -4), **OR(8), **PO(-3)}
    bate = {**Z, **T.r(((.30, -.42, .86), (-.46, -.30, .84)), ((.30, -.42, .86), (-.46, -.40, .80))), **pes((.05, 0, -.16, 10), (.05, 0, .28, 0)), 'baixa': .15, 'leva': .16, 'quadril': (4, 12, 0), 'tronco': (15, 22, 0), 'cabeca': (-12, -26, 0), **AS(12, -20, 8), **PU(26, 12), **GA(16), **RB(8, -14, -5), **SA(-10, 6), **PE(-16, 8), **OR(-10), **PO(5)}
    return cena((0, Z), (.26, arma), (.35, {**arma, 'baixa': .10, 'tronco': (-7, -23, 0), **GA(-16)}), (.56, bate), (.64, {**bate, 'tronco': (17, 24, 0), **RB(-4, -8), **SA(6, 2), **AS(8, -16, 4), **PE(9, -4)}, 'bate'), (.75, {**bate, 'baixa': .12, **RB(2, -4), **SA(-3, 1), **PE(-6, 3)}), (.88, {**Z, 'baixa': .04, **pes((.01, .05, -.06, 0), (.01, 0, .05, 0)), **RB(0, 2), **AS(-1, 2)}), (1, Z))
def festa(f, h, g): return {**T.r(((.80, .10 + .5 * h, .25), (.55, .82, .20)), ((.80, .10 + .5 * h, .25), (.55, .82, .20))), **AS(-4 * h, 6 * h, -10 * h + 4 * g), **PU(6 * S(f, 2), -6 * h), **RB(-6 * h + 5 * g, 8 * S(f, 1), 6 * h), **SA(9 * h - 7 * g, 6 * h), **PE(-14 * h + 12 * g, 5 * S(f, 2)), **OR(-6 * h), **PO(-4 * h + 4 * g)}
T.anima(golpe, {'pelo': (.8, 0, .8), 'penduro': (3, 0, 5), 'abaF': (2.2, 0, 0), 'abaT': (2.2, 0, 0), 'abaP': (2, 0, 1), 'lado': (1.5, 0, 2.), 'manto': (1.6, 0, 1.6), 'asa1': (1, 2, 1.6), 'asa2': (1.4, 3, 2.2), 'pulso': (3, 0, 2), 'fio1': (4, 0, 3), 'fio2': (4, 0, 3), 'fio3': (4, 0, 0), 'r1': (1, 1.6, 0), 'r2': (1.4, 2.6, 0), 'r3': (2, 3.6, 0), 'r4': (3, 4, 2), 'garras': (3, 0, 0), 'orelha': (2, 0, 1)}, dict(espera=3.0, andar=1.12, ataque=1.45, vitoria=1.7), (((.82, .24, -.28), (.55, .80, .10)), ((.82, .24, -.28), (.55, .80, .10))), (((.60, -.66, .40), (.36, -.62, .62)), ((.60, -.66, .40), (.36, -.62, .62))), festa, 24, 0.)
# natural: lambe a pata, como gata, e abre a asa e a coroa para a lua. reacao: inclina a cabeca e junta as garras no peito
la_ = lambda e: {**T.r(((.52, -.52, .66), (-.62, .74 + .05 * e, .36)), None), 'baixa': .03, 'tronco': (4, -4, 0), 'cabeca': (12 + 4 * e, 14, 8), **RB(2, 6 * e), **OR(4 * e), **PE(2 * e, 3 * e)}
lu = {**T.r(((.88, .10, .20), (.72, .60, .20)), ((.88, .10, .20), (.72, .60, .20))), 'baixa': -.01, 'tronco': (-7, 0, 0), 'cabeca': (-16, 0, 0), **AS(-6, 8, -14), **PU(-12, -8), **RB(-6, 4, 8), **SA(-4, 9), **PE(-4), **OR(-6), **GA(-10), **PO(-3)}
gesto_b(m, 'natural', 126, (16, la_(0)), (25, la_(1)), (34, la_(-.6)), (43, la_(1)), (52, la_(0)), (66, {'baixa': .06, 'tronco': (8, 0, 0), 'cabeca': (12, 0, 0), **AS(5, -8, 6), **SA(3)}), (82, lu), (92, {**lu, **AS(-4, 6, -11), **PE(4, 4), **RB(-3, -4, 6)}), (102, {**lu, **AS(-7, 9, -15), **PE(-3, -4), **RB(-6, 4, 8)}), (116, {'baixa': .02, 'tronco': (1, 0, 0), 'cabeca': (2, 0, 0), **AS(1, -2, 2), **RB(1)}))
mo = {**T.r(((.50, -.62, .60), (-.60, .56, .58)), ((.50, -.62, .60), (-.60, .56, .58))), 'baixa': .04, 'quadril': (0, 4, 0), 'tronco': (3, 5, 0), 'cabeca': (6, 4, 12), **RB(2, -8, 3), **PE(-4, 5), **GA(10), **OR(-6), **AS(2, -5, 4)}
gesto_b(m, 'reacao', 86, (10, {'baixa': -.01, 'tronco': (-4, 0, 0), 'cabeca': (-7, 0, 0), **OR(-10), **AS(-3, 4, -5)}), (24, mo), (36, {**mo, 'cabeca': (5, 5, 15), **RB(-2, 7, 4)}), (50, {**mo, 'cabeca': (9, -2, 9), **RB(2, -6, 3), **PE(4, -4)}), (62, {**mo, 'cabeca': (6, 4, 12), **GA(6)}), (75, {'baixa': .01, 'tronco': (-1, 2, 0), 'cabeca': (-2, -2, 0), **PE(2)}))
for n_, t_, Q in m.anims:                                                 # caida, panos, pingentes e asa sobem para nao empurrar o corpo do chao
    if n_ == 'dano':                                                       # o corpo arqueia para tras: a asa abre para o pingente nao riscar o chao
        from corpos import quat, qmul
        for f, P in zip(np.linspace(0, 1, len(Q)), Q):
            for o_, g_ in (('asa1', -9), ('fio1', -16)): v = P.get(o_, (0, 0, 0)); P[o_] = qmul(tuple(v) if len(v) == 4 else quat(v), quat((0, 0, g_ * S(np.clip(f, 0, 1), .5))))
    if n_ == 'queda':
        from corpos import quat, qmul
        for f, P in zip(np.linspace(0, 1, len(Q)), Q):
            w = suave_((f - .08) / .30)
            for o_, g_ in (('abaF', (-48, 0, 0)), ('abaT', (46, 0, 0)), ('abaP_E', (-34, 0, 14)), ('abaP_D', (-34, 0, -14)), ('lado_E', (0, 0, 46)), ('lado_D', (0, 0, -46)), ('manto_E', (34, 0, 20)), ('manto_D', (34, 0, -20)), ('asa1', (10, 0, -26)), ('asa2', (0, 0, -22)), ('fio1', (0, 0, -50)), ('fio2', (0, 0, -50)), ('fio3_E', (0, 0, 40)), ('fio3_D', (0, 0, -40)), ('r1', (12, 0, 0))): v = P.get(o_, (0, 0, 0)); P[o_] = qmul(tuple(v) if len(v) == 4 else quat(v), quat(tuple(x * w for x in g_)))
CA = caras_p(.55, 2., .8, -.3); CA['dormindo'].update(abre=0., arco=.3, baixo=0); CA['piscadinha'].update(pisca=1., arco=.6)
rv.separa_forro(m); rv.margem(m); pinta, MED, OC, NO = olho_n(m, A, PL, 'nivara', 'cabeca', 10.2, 105.2, 6.2, 3.7, 26, foco=(-.04, .0), pup=(.13, .70), volta='1c0818', cor='2fe05a', brilho=(.3, .34, .14, .22), solta=(.9, .4, 1), iris=((130, 255, 140), (47, 224, 90), (14, 150, 60)))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CA, folga=2))
