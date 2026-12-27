"""1019 Duplucio, jovem: bode magro de capa xadrez aberta nas maos, com uma segunda barriga que sorri. Fanfarrao. Boca aberta em sorriso e franja sobre um olho. Numero provisorio.
O volume mora em duplucio_corpo.py; cores, olho e pesos da familia em truque_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from truque_vivo import *
import duplucio_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); J = [(44, 214, -14), (100, 226, -9), (146, 218, -5)]
m = Mascote('Duplucio', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 378, -10), p(0, 335, -10), p(0, 180, -14), *(p(*q) for q in J), p(58, 384, -10), p(76, 438, -16), p(106, 502, 4))
for n_, pai, c, d in (('capaq', 'mao', (206, 330, -80), 1), ('capam', 'tronco', (0, 250, -54), 0), ('aba', 'tronco', (54, 292, 22), 1), ('barriga', 'tronco', (0, 344, 0), 0), ('labio', 'barriga', (0, 356, 60), 0), ('orelha', 'cabeca', (48, 92, -8), 1), ('topete', 'cabeca', (4, 62, -4), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    if parte == 'braco': return 'mao' if nome != 'manga' else 'braco' if a < 90 else 'antebraco'
    if nome == 'perna': return 'coxa' if Y < 420 else 'canela' if Y < 485 else 'pe'
    return 'pe' if nome == 'casco' else 'barriga' if nome == 'barriga' else 'quadril' if Y > 340 else 'tronco'
def cara_(t):
    a, Y, z = P_(A, t); b = abs(a); pele_t(t, 9); c = (z > 8) & poli(b, Y, [(-1, 122), (8, 121), (18, 130), (36, 134), (48, 130), (62, 140), (58, 160), (40, 174), (16, 182), (-1, 184)]) & (t.n[..., 2] > -.2); cor2(t, CD, CDE, c, -.55); t.cor(PR, (np.hypot(b / 5, (Y - 120) / 3) < 1) & (z > 60)); t.cor(GOT, (b > 46) & (np.hypot((z + 6) / 7, (Y - 134) / 13) < 1)); t.cor(BCA, t.eh('boca')); t.cor(BCB, t.eh('boca') & (z < 52)); return t.img
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); pele_t(t, 9); n = (t.n[..., 2] > -.15) & (z > 8) & ~t.eh('perna'); cor2(t, BG, BGE, n & (np.hypot(b / 60, (Y - 250) / 52) < 1), -.45); cor2(t, BG, BGE, n & (Y < 250) & (Y > 200) & (b < 20 + (Y - 200) * .8), -9); cor2(t, BG, BGE, n & (Y > 296) & (np.hypot(b / 66, (Y - 344) / 54) < 1), -.50)
    s = t.eh('perna', 'casco') & (Y > 486 + .25 * (b - 100)); cor2(t, CD, CDE, s); return t.img
def braco_(t): a, Y, z = P_(A, t); pele_t(t, 9); cor2(t, CD, CDE, t.eh('mao', 'dedo') & (abs(a) > 142)); return t.img
unha_ = lambda t: (t.cor(CS), t.cor(CSE, t.n[..., 1] < -.2), t.img)[-1]
FO = dict(lingua=u1('cabeca', linguat_, .8), franja=u1('cabeca', mecha_r, .9), topete=u1('topete', mecha_r, .8), orelha=u1('orelha', orelha_c(), 1.), unha=u1('pe', unha_, .7), riso=u1('barriga', riso_(9), 4.), capa=u1('capam', xadrez(6, 4, fase=(.5, 0)), .9), guizo=u1('capaq', ouro_, .8), gola=u1('tronco', xadrez(5, 2, fase=(.5, 0)), .9), aba=u1('aba', xadrez(2, 2.5, True), .9), cordao=u1('tronco', verm_, .6), conta=u1('tronco', verm_, .8), guizop=u1('aba', ouro_, .8))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara_, 2.2), corpo=(corpo_, 1.), braco=(braco_, 1.)), FO)
ab = lambda a, Y: suave_((Y - 226) / 130)
pesos(m, A, 'capam', ('tronco', 'braco', 'antebraco', 'mao', 'capaq', 'capam'), lambda a, Y, z: (lambda d, x, q, c: [(1 - c) * (1 - q) * np.clip(1 - abs(x - 1), 0, 1), (1 - c) * (1 - q) * np.clip(1 - abs(x - 2), 0, 1), (1 - c) * (1 - q) * np.clip(x - 2, 0, 1), (1 - c) * q, c])(ab(a, Y), np.interp(a, (20, 74, 122, 160), (0, 1, 2, 3)), suave_((a - 120) / 100) * ab(a, Y), suave_((70 - a) / 60) * ab(a, Y)))
pesos(m, A, 'barriga', ('barriga', 'labio'), lambda a, Y, z: [np.where(Y > np.interp(abs(a), (0, 24, 42, 51), (348.5, 343.5, 328.5, 312)), 1, 0) * suave_((48 - abs(a)) / 28)])
d_ = lambda a, b: tuple(uni(V(*p(*b)) - V(*p(*a)))); REP = (d_(J[0], J[1]), d_(J[1], J[2])); seg = lambda D={}: {**dois(m, *REP), **D}; CQ = lambda x=0, y=0, z=0, t=0: {**par_('capaq', x, y, z), 'capam': (t, 0, 0)}; AB = lambda x=0, z=0: par_('aba', x, 0, z); OR = lambda x=0, y=0, z=0: par_('orelha', x, y, z)
FECHA, ABRE = ((.46, -.34, .82), (-.88, .02, .48)), ((.95, .22, .10), (.95, .30, .05))
def golpe(Z, pn):                                                          # fecha a capa, da um passo e escancara os panos com uma barrigada
    arma = {**dois(m, *FECHA), **pes((.02, 0, .04, 0), (.04, 0, -.12, 4)), 'baixa': .16, 'leva': -.03, 'quadril': (0, -10, 0), 'tronco': (12, -8, 0), 'cabeca': (6, 14, 0), **CQ(0, -30, -8), **AB(0, -8)}
    bate = {**dois(m, (.95, .16, -.18), (.96, .22, -.10)), **pes((.06, 0, .30, 0), (.06, 0, -.24, 16)), 'baixa': .16, 'leva': .10, 'quadril': (-8, 0, 0), 'tronco': (-14, 0, 0), 'cabeca': (12, 0, 0), **CQ(-8, 0, 12, -20), **AB(-14, 12)}
    return cena((0, Z), (.24, arma), (.36, {**arma, 'baixa': .20, 'tronco': (15, -10, 0)}), (.47, {**arma, **dois(m, (.86, -.05, .48), (.40, .15, .88)), **pes((.05, .10, .20, -8), (.05, 0, -.18, 10)), 'leva': .04, 'baixa': .10, 'tronco': (0, -4, 0)}), (.57, bate), (.68, {**bate, 'baixa': .18, 'tronco': (-11, 0, 0), **CQ(5, 0, 6, 8)}), (.86, {**Z, 'baixa': .08, 'leva': .03, **pes((.02, .05, .10, 0), (0, 0, -.06, 0))}), (1, Z))
anima_bipede(m, REP, queda='joelho', passo=20, mexe={'capaq': (3, 2, 3), 'capam': (4, 0, 0), 'aba': (3, 0, 4), 'orelha': (0, 0, 3), 'topete': (3, 0, 3)}, cenas=dict(ataque=golpe), troca=dict(andar=lambda f: {**dois(m, (REP[0][0], REP[0][1] + .05 * S(f, 2), REP[0][2]), (REP[1][0], REP[1][1] + .10 * S(f, 2, -.1), REP[1][2])), **{'braco_' + l: aponta(m, l, (REP[0][0], REP[0][1], REP[0][2] - .22 * s * S(f, 1, .25)), REP[1])['braco_' + l] for l, s in (('E', 1), ('D', -1))}}, vitoria=lambda f: dois(m, (.88, .30 + .14 * S(f, 2, -.1), .12), (.80, .52 + .20 * S(f, 2, -.2), .10))), extra=dict(queda=lambda f: CQ(0, 0, 0, float(np.interp(f, (.3, .5), (0, 16))))), tempos=dict(espera=2.6, andar=.95, ataque=1.25))
# natural: fecha e abre a capa para mostrar a bolsa vazia, contrai o ventre e deixa o segundo fundo sorrir. reacao (barulho na bolsa): aperta a aba contra o corpo e disfarca, assobiando para o alto
G_ = lambda D: D if 'braco_E' in D else D; ar = lambda c, f: {k: v for k, v in dois(m, c, f).items()}
fechada = {**ar(*FECHA), 'tronco': (8, 0, 0), 'cabeca': (4, 0, 0), **CQ(0, -30, -6), **AB(0, -6)}; aberta = {**ar(*ABRE), 'tronco': (-9, 0, 0), 'cabeca': (4, 0, 5), **CQ(-4, 0, 10, -10), **AB(-8, 12), **OR(0, 0, 6)}
gesto(m, 'natural', 96, (9, {**ar((.88, -.18, .36), (.30, -.05, .94)), 'tronco': (3, 0, 0)}), (19, fechada), (27, {**fechada, 'cabeca': (4, 12, 4)}), (33, {**fechada, 'cabeca': (4, -10, -4)}), (43, {**aberta, **ar((.92, .06, .30), (.72, .22, .60))}), (52, aberta), (57, {**aberta, 'tronco': (-11, 0, 0), 'cabeca': (14, 0, 4)}), (62, {**aberta, 'cabeca': (12, 0, -5)}), (74, {**aberta, 'tronco': (-6, 0, 0), 'cabeca': (4, 0, -3), **CQ(3, 0, 4, 4)}), (86, {'tronco': (1, 0, 0), **CQ(2, 0, -3)}))
aperta = {**ar((.70, -.62, .16), (-.45, -.20, .86)), 'tronco': (-3, 6, 0), 'cabeca': (-16, 24, 8), **CQ(0, 0, 18, 4), 'aba_E': (0, 0, -16), 'aba_D': (0, 0, 16), **OR(0, 0, 5)}
gesto(m, 'reacao', 48, (4, {'tronco': (4, 0, 0), 'cabeca': (12, 0, 0), **OR(0, 0, 8)}, 'bate'), (12, {**aperta, **ar((.80, -.52, .20), (.10, -.30, .95)), 'cabeca': (4, 6, 0)}), (21, aperta), (26, {**aperta, 'cabeca': (-19, 24, -4)}), (31, {**aperta, 'cabeca': (-15, 22, 9)}), (40, {**ar((.88, -.40, .10), (.50, -.15, .80)), 'cabeca': (-2, 6, 0), 'tronco': (0, 2, 0)}))
R0 = (0, 0, 0); ri = lambda k: (0, -.055 * k, -.004 * k); solta_(m, 'labio', ataque=keys((0, R0), (.40, R0), (.56, ri(1.)), (.70, ri(.7)), (.84, R0), (1, R0)), vitoria=lambda f: V(*ri(.35)) * (.5 - .5 * S(f, 2, .25)) * np.sin(np.pi * f) ** .5, natural=keys((0, R0), (.46, R0), (.52, ri(-.10)), (.60, ri(.85)), (.72, ri(.75)), (.84, R0), (1, R0)), reacao=keys((0, R0), (.05, R0), (.12, ri(.4)), (.24, R0), (1, R0)))
solta_(m, 'barriga', natural=keys((0, R0), (.42, R0), (.52, (0, .012, -.045)), (.60, (0, -.006, .020)), (.72, (0, 0, .012)), (.86, R0), (1, R0)), reacao=keys((0, R0), (.03, R0), (.09, (0, 0, .022)), (.20, (0, 0, -.015)), (.75, (0, 0, -.010)), (.92, R0), (1, R0)))
ergue(m, ('capaq_E', 'capaq_D')); rv.separa_forro(m); rv.margem(m); pinta, MED = olho_u(m, A, PL, 'duplucio', 20, 112, 19, 20, 8, folga=(1.14, 1.20), z1=160, dx=.0)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_t(.25, 1., 1., olha=-.55), folga=2))
