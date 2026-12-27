"""1018 Fundofalso, crianca: cabrito roxo de capa xadrez, barriga em dois andares e um rabanete na unica pata livre. Travesso. Boca aberta em sorriso e franja sobre um olho. Numero provisorio.
O volume mora em fundofalso_corpo.py; cores, olho e gestos da familia em truque_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from truque_vivo import *
import fundofalso_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Fundofalso', (1024, 1024), 15000, min_tri=300)
patas_(m, quadril=p(0, 360, -96), tronco=p(0, 345, 0), cabeca=p(0, 214, 20), braco=p(84, 336, 26), antebraco=p(103, 410, 27), mao=p(113, 480, 32), coxa=p(70, 380, -108), canela=p(72, 444, -124), pe=p(73, 485, -115))
for n_, pai, c, d in (('omb', 'tronco', (-54, 264, 42), 0), ('cot', 'omb', (-104, 282, 92), 0), ('pul', 'cot', (-130, 244, 128), 0), ('rab', 'pul', (-156, 206, 158), 0), ('capa', 'tronco', (58, 236, 6), 1), ('capat', 'tronco', (0, 250, -50), 0), ('fio', 'tronco', (0, 234, 74), 0), ('fundo', 'tronco', (0, 392, 20), 0), ('orelha', 'cabeca', (66, 94, 12), 1), ('topete', 'cabeca', (18, 66, 24), 0), ('cauda1', 'quadril', (30, 350, -146), 0), ('cauda2', 'cauda1', (108, 278, -186), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    if parte == 'braco': return 'pul' if nome != 'manga' else 'omb' if a < 90 else 'cot'
    if nome in ('pernaf', 'pernat'): return perna_(nome, Y, (400, 470), (400, 470))
    return 'fundo' if nome == 'fundo' else 'quadril' if z < -70 else 'tronco'
def cara_(t):
    a, Y, z = P_(A, t); b = abs(a); pele_t(t, 9); c = (z > 18) & poli(b, Y, [(-1, 150), (12, 150), (26, 164), (50, 166), (72, 158), (90, 172), (86, 196), (66, 218), (30, 232), (-1, 236)]); cor2(t, CD, CDE, c, -.55); t.cor(GOT, (b > 60) & (np.hypot((z - 6) / 9, (Y - 168) / 16) < 1) & (z < 30)); t.cor(BCA, t.eh('boca')); t.cor(BCB, t.eh('boca') & (z < 104)); return t.img
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); pele_t(t, 9); n = t.n[..., 2] > -.15; c = n & (z > 24) & ~t.eh('pernaf') & ((np.hypot(b / 76, (Y - 332) / 65) < 1) | ((Y < 330) & (Y > 236) & (b < 20 + (Y - 236) * .62))); cor2(t, BG, BGE, c, -.42); f = (z > 0) & (np.hypot(b / 66, (Y - 414) / 38) < 1) & (Y > 392) & ~t.eh('pernaf', 'pernat'); cor2(t, BG, BGE, f, -.20); t.cor(BGE, f & (Y < 402)); s = t.eh('pernaf', 'pernat') & (Y > 462); cor2(t, CD, CDE, s); return t.img
def braco_(t): a, Y, z = P_(A, t); pele_t(t, 9); cor2(t, CD, CDE, t.eh('mao', 'polegar') | (Y < 250) & (abs(a) > 104)); return t.img
def casco_(x, z0):
    def f(t): a, Y, z = P_(A, t); t.cor(CS); t.cor(CSE, t.n[..., 1] < -.3); t.cor(PR, (abs(abs(a) - x) < 1.8) & (z > z0)); return t.img
    return f
FO = dict(lingua=u1('cabeca', linguat_, .8), franja=u1('cabeca', mecha_r, .9), topete=u1('topete', mecha_r, .8), orelha=u1('orelha', orelha_c(), 1.), casco=u1('mao', casco_(117, 40), .9), cascot=u1('pe', casco_(74, -100), .8), rab=u1('rab', liso(VM, VME, -.25, BRA, .955), 1.), rabf=u1('rab', folha_, .8), capa=u1('tronco', xadrez(5, 2.5, True, barra=.10), 1.), cordao=u1('fio', verm_, .6), conta=u1('fio', verm_, .8), cauda=(('cauda1', 'cauda2'), (.72,), roxo_, .8), laco=u1('cauda2', verm_, .9), lacon=u1('cauda2', ouro_, .7))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara_, 2.2), corpo=(corpo_, 1.), braco=(braco_, 1.)), FO)
pesos(m, A, 'tronco', ('tronco', 'capa', 'capat'), lambda a, Y, z: (lambda s, b: [s * (1 - b), s * b])(suave_((Y - 236) / 100), suave_((-z - 20) / 90)))
B = Braco(m, A, ('omb', 'cot', 'pul')); CP = lambda x=0, y=0, z=0, t=0: {**par_('capa', x, y, z), 'capat': (t, 0, 0)}; OR = lambda x=0, y=0, z=0: par_('orelha', x, y, z); CD_ = lambda a=0, b=0, z=0: {'cauda1': (a, 0, z), 'cauda2': (b, 0, z * 1.5)}
def golpe(Z, pn, P):                                                       # esconde a fruta sob a capa, salta e bate com ela na testa do rival
    arma = {**P((.04, 0, .06, 0), None, (.04, 0, .04, 0)), 'pos': (0, 0, -.20 * pn.L), 'baixa': .20, 'quadril': (6, 0, 0), 'tronco': (5, -10, 0), 'cabeca': (-6, 16, 0), **B((-104, 316, 48)), **CP(-6, 0, -4, 8), **CD_(8, 10)}
    voa = {**P((0, .28, .40, 14), (0, .22, .30, 14), (0, 0, -.18, 22)), 'pos': (0, 0, .06 * pn.L), 'baixa': .02, 'leva': .05, 'quadril': (-10, 0, 0), 'tronco': (-8, -4, 0), 'cabeca': (4, 4, 0), **B((-96, 190, 104)), **CP(8, 0, 14, -26), **CD_(-10, -12)}
    bate = {**P((.04, 0, .34, 0), (.04, 0, .26, 0), (0, 0, -.16, 14)), 'pos': (0, 0, .16 * pn.L), 'baixa': .16, 'leva': .08, 'quadril': (4, 0, 0), 'tronco': (10, 14, 0), 'cabeca': (-10, -10, 0), **B((-62, 262, 178)), **CP(-6, 0, 6, 10), **CD_(12, 14)}
    return cena((0, Z), (.24, arma), (.34, {**arma, 'baixa': .24, 'cabeca': (-9, 18, 0)}), (.46, voa), (.60, bate), (.71, {**bate, 'baixa': .13, 'leva': .06, **CP(-3, 0, 2, 5)}), (.86, {**Z, **P((0, .05, .10, 6), (0, 0, .04, 0)), 'baixa': .08, 'leva': .02}), (1, Z))
frouxo = B((-118, 330, 92)); peso = lambda f, t0, t1: float(np.interp(f, (t0, t1), (0, 1)))
ram = lambda f, t0, t1, D: {k: mistura((0, 0, 0), v, peso(f, t0, t1)) for k, v in D.items()}
Q = Quatro(m, 15, {'capa': (2.5, 0, 2.5), 'capat': (3., 0, 0), 'fio': (4, 0, 3), 'orelha': (0, 0, 3), 'topete': (3, 0, 2), 'cauda1': (2, 0, 4), 'cauda2': (3, 0, 6), 'fundo': (2, 0, 0), 'omb': (2, 2, 0), 'cot': (2, 0, 1.5)}, dict(espera=2.6, andar=.85, ataque=1.25), nuca=.6, queda='barriga', marcha='trote', cenas=dict(ataque=golpe), deitado={'cabeca': (4, 16, 10), 'orelha_E': (0, 0, -14), 'orelha_D': (0, 0, 14)}, extra=dict(dano=lambda f: ram(np.sin(np.pi * f), 0, 1, B((-150, 262, 96))), vitoria=lambda f: ram(.5 + .5 * S(f, 2), 0, 1, B((-118, 168, 104))), queda=lambda f: {**ram(f, .3, .55, frouxo), 'capat': (peso(f, .3, .55) * 14, 0, 0)}))
# natural: oferece a fruta, some com ela sob a capa e mostra a palma vazia. reacao (olhar curioso): puxa a barra da capa sobre o esconderijo e olha para o outro lado
oferece = {'baixa': .03, 'tronco': (5, 6, 0), 'cabeca': (-3, -10, 5), **B((-84, 252, 176), (0, 0, 0)), **CP(0, 0, 3), **OR(0, 0, 5)}
guarda = {'baixa': .05, 'tronco': (2, -8, 0), 'cabeca': (6, 18, -5), **B((-92, 318, 46)), 'capa_D': (0, 14, -10), **OR(0, 0, -4)}
vazia = {'baixa': .0, 'tronco': (-3, -5, 0), 'cabeca': (-6, -4, 9), **B((-186, 214, 104), (-28, -20, 20)), **CP(0, 0, 4), **OR(0, 0, 8), 'topete': (-8, 0, 0)}
Q.gesto('natural', 84, (8, {**oferece, 'tronco': (2, 3, 0), **B((-112, 250, 152))}), (17, oferece), (24, {**oferece, 'cabeca': (-3, -10, -4)}), (30, {**oferece, **B((-128, 284, 108))}), (36, guarda), (40, {**guarda, 'cabeca': (6, 20, -7)}), (47, vazia), (50, {**vazia, **B((-190, 210, 100), (-34, -26, 24))}), (54, {**vazia, 'cabeca': (-6, -8, 11)}), (61, {**vazia, 'cabeca': (0, 4, 2), **B((-140, 280, 98))}), (66, guarda), (70, guarda), (76, {'tronco': (1, -2, 0), 'cabeca': (1, 4, 0), **B((-134, 272, 108))}))
DEN = (-20, 330, 10); fru = cai_((0, 0, DEN), (35 / 84, 0, DEN), (39 / 84, 1, DEN), (66 / 84, 1, DEN), (70 / 84, 0, DEN), (1, 0, DEN))
tapa = {'baixa': .04, 'tronco': (4, -8, 0), 'cabeca': (-6, 38, 6), **B((-98, 300, 84)), 'capa_D': (-4, 26, -4), **OR(0, 0, 6), 'orelha_E': (0, 0, -8), 'cauda1': (0, 0, 8)}
Q.gesto('reacao', 42, (4, {'cabeca': (-4, -14, 0), **OR(0, 0, 7)}, 'bate'), (10, {**tapa, 'cabeca': (2, -6, 0), 'capa_D': (0, 18, 0), **B((-106, 292, 98))}), (18, tapa), (21, {**tapa, 'cabeca': (-9, 40, 9)}), (26, {**tapa, 'cabeca': (-6, 36, 4)}), (34, {'tronco': (1, -3, 0), 'cabeca': (0, 12, 0), 'capa_D': (0, 14, 0), **B((-116, 278, 106))}))
fruta(m, A, 'rab', 'tronco', 'pul', natural=fru, reacao=cai_((0, 0, DEN), (9 / 42, 0, DEN), (15 / 42, 1, DEN), (28 / 42, 1, DEN), (34 / 42, 0, DEN), (1, 0, DEN)))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_u(m, A, PL, 'fundofalso', 30, 133, 27, 31, 0, folga=(1.12, 1.16), z1=200)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_t(0., 1., 1., olha=-.45), folga=2))
