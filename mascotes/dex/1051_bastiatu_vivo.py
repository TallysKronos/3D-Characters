"""1051 Bastiatu, montaria: tatu escavador de casco em losangos, cordas douradas, cauda de picareta e cabine com escotilha. Numero provisorio.
O volume mora em bastiatu_corpo.py. fecha(k) desce hastes, tomba a escotilha rente ao casco e baixa o banco (k = 1: fechado). Osso 'assento' = quadril de quem monta, filho do banco."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from batuque_vivo import *
from rocha_vivo import Rocha
import bastiatu_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Bastiatu', (2048, 2048), 32000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 290, -20), 0), ('cabeca', 'quadril', (0, 296, 186), 0), ('orelha', 'cabeca', (34, 280, 214), 1), ('cauda1', 'quadril', (0, 326, -186), 0), ('cauda2', 'cauda1', (0, 292, -286), 0), ('cauda3', 'cauda2', (0, 206, -311), 0), ('pica', 'cauda3', (0, 116, -292), 0), ('haste', 'quadril', (0, 164, -90), 0), ('escotilha', 'haste', (0, 60, -90), 0), ('banco', 'quadril', (0, 250, -40), 0), ('assento', 'banco', (0, 200, -42), 0),
                      ('borlaf', 'quadril', tuple(mc.K2), 1), ('borlat', 'quadril', tuple(mc.B1), 1), ('borlac', 'quadril', tuple(mc.KT), 0), ('coxaf', 'quadril', (104, 322, 56), 1), ('pef', 'coxaf', (134, 416, 122), 1), ('coxat', 'quadril', (98, 336, -124), 1), ('pet', 'coxat', (122, 414, -168), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
RX, RXE, VR, VRE, CC, CCE, OU, OUE, OUL, PT2 = map(c1, ('4b2a49', '321b34', 'e3342b', 'ad1f24', 'fbe7cb', 'd6b392', 'f8b91d', 'c47d10', 'ffe68a', '24141f')); COR = dict(r=(RX, RXE), v=(VR, VRE), c=(CC, CCE))
def mosaico(t, u, v, tab, onde, escuro):
    """Triangulos do casco: cada casa (u, v) cortada na diagonal; tab[linha][casa] = duas letras (r roxo, v vermelho, c creme)."""
    i, j = np.floor(u).astype(int), np.floor(v).astype(int); fu, fv = u - i, v - j; d = np.where((i + j) % 2 == 0, fu > fv, fu + fv > 1)
    for l, L in enumerate(tab):
        for k, par_ in enumerate(L):
            for h in (0, 1): q = onde & (j % len(tab) == l) & (i % len(L) == k) & (d == bool(h)); a, b = COR[par_[h]]; t.cor(a, q); t.cor(b, q & escuro)
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); esc = t.n[..., 1] < -.32; g_ = np.degrees(np.arctan2(b, 288 - Y)); r = np.hypot(b / 148, (Y - 285) / 144); fr = z > 60
    mosaico(t, g_ / 30, (z + 200) / 54., [('rc', 'cv', 'rv', 'cr', 'rr', 'rr'), ('vr', 'rc', 'cr', 'vc', 'cr', 'rr'), ('cv', 'vr', 'rc', 'cr', 'rv', 'rr')], ~fr, esc); mosaico(t, g_ / 30, r * 2.2, [('rr', 'vr', 'rr', 'rv', 'vr', 'rv'), ('vr', 'rv', 'rr', 'vr', 'rv', 'vr'), ('rv', 'vr', 'rr', 'rv', 'vr', 'rr')], fr, esc); t.cor(RXE, Y > 392)
    q = ((np.abs(a) / 97) ** 2.6 + (np.abs(z + 14) / 81) ** 2.6 < 1) & (Y < 340) & ((t.n[..., 1] > .9) & (Y > 260) | (t.n[..., 0] * np.sign(a) < .15) & (abs(t.n[..., 1]) < .75) & (z < 58) & (z > -86)); t.cor(RXE, q); t.cor(PT2, q & (t.n[..., 1] > .6)); return t.img
MASC = [(-1, 236), (20, 246), (40, 266), (44, 288), (34, 306), (16, 318), (12, 334), (5, 344), (-1, 347)]
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(CC); t.cor(CCE, t.n[..., 1] < -.55); t.cor(RX, (z < 222) & ~poli(b, Y, [(30, 300), (60, 296), (60, 340), (30, 344)])); t.cor(RXE, (z < 222) & (Y > 344)); mk = poli(b, Y, MASC); t.cor(VR, mk); t.cor(VRE, mk & (b > 27) & (Y < 300)); t.cor(CC, mk & (b < 1.2 + (Y - 246) * .035) & (Y > 252)); t.cor(CCE, (Y > 352) & (z > 230)); return t.img
def cauda_(t):
    a, Y, z = P_(A, t); an = np.degrees(np.arctan2(Y - 190, -(z + 186))); b = abs(a); f = (108 - an) / 17. + b / 56.; i = np.floor(f).astype(int); esc = (t.n[..., 1] < -.35) | (t.n[..., 2] > .55)
    for k, c in enumerate('rcrcvcrcrcrcrc'): a_, b_ = COR[c]; q = i == k; t.cor(a_, q); t.cor(b_, q & esc)
    q = (an > 52) & (b > 20) & ((f - i) > .5) & (i % 2 == 0); t.cor(VR, q); t.cor(VRE, q & esc); t.cor(RX, an > 100); return t.img
def pica_(t): y = t.n[..., 1]; v = t.v; t.cor(VR); cr = (v > .40 + .10 * (y < .4)) & (v < .60); t.cor(CC, cr); t.cor(RX, y < .12); t.cor(RXE, y < -.45); t.cor(CCE, (y < .12) & (y > -.45) & (v > .46) & (v < .55)); return t.img
def pernaf_(t):
    a, Y, z = P_(A, t); t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.18) | (t.n[..., 0] * np.sign(a) < -.60)); return t.img
def cupula_(t): mosaico(t, t.u * 12, t.v * 2.4 + .2, [('vc', 'cv', 'vr', 'rv', 'vc', 'cv'), ('rv', 'vc', 'vr', 'rr', 'cr', 'vr'), ('rr', 'rv', 'vr', 'rr', 'rv', 'vr')], np.ones(t.v.shape, bool), t.v > 2); return t.img
def garra_t(t): t.cor(CC); t.cor(CCE, (t.n[..., 1] < -.25) | (t.n[..., 0] * np.sign(t.x) > .60)); t.cor(BR, (t.n @ uni(V(-.2, .8, .55)) > .955) & (t.v > .12) & (t.v < .6)); return t.img
def borla_(t): t.cor(VR); t.cor(VRE, (np.cos(2 * np.pi * t.u * 10) < -.2) & (t.v > .16) | (t.v > .86)); t.cor(OU, t.v < .10); return t.img
def orelha_(t): t.cor(RX); t.cor(RXE, (t.n[..., 2] > .55) & (t.v > .06) & (t.v < .86)); return t.img
ouro_ = lambda t: (t.cor(OU), t.cor(OUE, t.n[..., 1] < -.20), t.cor(OUL, t.n @ uni(V(-.35, .80, .48)) > .955), t.img)[-1]
couro_ = liso(RX, RXE, -.10); almo_ = liso(VR, VRE, -.15); luz_ = lambda t: (t.cor(CC), t.cor(CCE, (t.n[..., 1] < -.12) | (t.n[..., 2] < -.45)), t.img)[-1]
FO = {'beira': u1('quadril', ouro_, .8), 'cupula': u1('escotilha', cupula_, 1.1), 'forro': u1('escotilha', liso(PT2, PT2, -2), .3), 'arocup': u1('escotilha', ouro_, .8), 'haste': u1('haste', ouro_, .7), 'junta': u1('quadril', ouro_, .8), 'encosto': u1('banco', couro_, .8), 'base': u1('banco', couro_, .6), 'braco': u1('banco', couro_, .7), 'almofada': u1('banco', almo_, .8), 'barra': u1('banco', ouro_, .8), 'nariz': u1('cabeca', liso(PT2, PT2, -2), .6), 'orelha': u1('orelha', orelha_, 1.), 'tufo': u1('cabeca', luz_, .9), 'testeira': u1('cabeca', ouro_, .9),
      'colar': u1('pica', ouro_, .9), 'pica': u1('pica', pica_, 1.), 'ombreira': u1('quadril', luz_, .8), 'faixa': u1('pef', ouro_, .8), 'garra': u1('pef', garra_t, .9), 'corda': u1('quadril', ouro_, .7), 'no': u1('quadril', ouro_, .8), 'noc': u1('quadril', ouro_, .8), 'borlaf': u1('borlaf', borla_, .9), 'borlat': u1('borlat', borla_, .9), 'borlac': u1('borlac', borla_, .9), 'lua': u1('quadril', luz_, .8), 'luac': u1('quadril', luz_, .8), 'espigao': u1('quadril', luz_, .8), 'pingente': u1('quadril', luz_, .8)}
# aneis e garras de tras: mesma peca, outro osso
tr = 0
for i, (tag, G, par_, f_) in enumerate(A.F):
    if tag in ('ombreira', 'faixa', 'garra') and G[..., 2].mean() < -60: A.F[i] = (tag + 't', G, par_, f_)
FO.update({'ombreirat': u1('quadril', luz_, .8), 'faixat': u1('pet', ouro_, .8), 'garrat': u1('pet', garra_t, .8)})
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cauda': return 'cauda3' if Y < 206 else 'cauda2' if z < -275 else 'cauda1' if z < -170 else 'quadril'
    if parte in ('pernaf', 'pernat'): k = parte[-1]; return ('pe' + k) if nome == 'pe' or Y > 400 else 'coxa' + k
    return 'cabeca' if parte == 'cabeca' else 'quadril'
PL = A.monta(m, mc.TRI, osso, dict(corpo=(corpo_, .9), cabeca=(cabeca_, 1.8), cauda=(cauda_, .9), pernaf=(pernaf_, .5), pernat=(pernaf_, .5)), FO)
Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}; CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; OR = lambda x=0, z=0: lados('orelha', (x, 0, z)); CA = lambda x=0, y=0, z=0, k=1.2: {'cauda1': (x, y, z), 'cauda2': (x * k, y * k, z), 'cauda3': (x * k, y * k, z)}; PI = lambda x=0: {'pica': (x, 0, 0)}; BO = lambda x=0, z=0: {**lados('borlaf', (x, 0, z)), **lados('borlat', (x * .8, 0, z)), 'borlac': (x * .7, 0, 0)}
def fecha(k): return {'@~haste': (0, -mc.SOBE * K * k, 0, 0, 1), 'escotilha': (mc.TOMBA * k, 0, 0), '@~banco': (0, -84 * K * k, 0, 0, 1)}
def mexe(t, f): return {**CA(1.6 * f * S(t, 1, -.1), 3.2 * f * S(t, 1, -.12)), **PI(1.5 * f * S(t, 1, -.3)), **BO(4 * f * S(t, 1, -.2), 2.5 * f * S(t, 1, -.3)), **OR(2.5 * f * S(t, 1, -.2), 0), **fecha(0)}
M = Rocha(m, ['f_E', 'f_D', 't_E', 't_D'], {'f_E': 0, 't_D': .10, 'f_D': .5, 't_E': .60}, .40, mexe); pe = M.pe; par_ = lambda k, x, y, z, g=0: {**pe(k + '_E', x, y, z, g), **pe(k + '_D', -x, y, z, g)}
def golpe(Z):                                                              # fecha a cabine, ergue as garras e escava o chao com as duas, a picareta longe da escotilha
    arma = {**M.no, 'pos': (0, .16, -.22), **par_('f', .04, .62, .18, -22), **Q(-11), **CB(8), **CA(-3, 0), **PI(-6), **OR(-10), **BO(-10), **fecha(1)}; bate = {**M.no, 'pos': (0, -.11, .30), **par_('f', .02, 0, .46, 0), **Q(6), **CB(13), **CA(5, 0), **PI(6), **OR(12), **BO(14), **fecha(1), **par_('t', 0, 0, .30)}; puxa = {**bate, 'pos': (0, -.10, .10), **par_('f', .08, .03, .02, 6), **CB(6), **BO(-8), **par_('t', 0, 0, .10)}
    return cena((0, Z), (.16, {**M.no, 'pos': (0, -.08, 0), **Q(2), **CB(3), **fecha(1.)}, 'cai'), (.32, arma), (.38, {**arma, **par_('f', .04, .66, .16, -25)}), (.43, {**M.no, 'pos': (0, .04, .06), **par_('f', .03, .35, .36, -12), **par_('t', 0, .07, .13), **Q(-3), **CB(10), **CA(1, 0), **PI(0), **OR(2), **BO(2), **fecha(1)}), (.50, bate, 'bate'), (.57, puxa), (.64, {**puxa, **pe('f_E', .06, .40, .24, -16), **Q(-2, -3)}), (.71, {**bate, **par_('f', .04, .02, .34, 0)}, 'bate'), (.80, {**puxa, **BO(5)}), (.88, {**M.no, 'pos': (0, -.02, .04), **CB(-2), **BO(-3), **fecha(.85), **par_('t', 0, .04, .04)}), (1, Z))
M.clipes(dict(espera=3.6, andar=1.5, ataque=2.9, dano=1.1, vitoria=2.0, queda=2.6), golpe, .52, vit=lambda t, h, g: {'salto': .06 * h, 'pos': (0, .18 * h - .14 * g, 0), **par_('f', 0, .10 * h, .02, -6 * h), **CB(-14 * h, 0, 4 * S(t)), **CA(-6 * h, 9 * S(t)), **PI(-6 * h), **BO(16 * h, 5 * S(t)), **OR(-10 * h)}, fim={**CB(12, 6, 4), 'quadril': (2, 0, 2), 'pos': (0, -.17, .03), **CA(4, 5), **OR(16, 6), **BO(4)}, dor={**par_('t', 0, .03, -.18), **par_('f', 0, .06, -.14), **CA(-6, 8), **OR(18), **BO(-14)})
# natural: fareja o chao de um lado e de outro e mostra a cabine: fecha e abre a escotilha. reacao: baixa o corpo e a cabeca de lado, oferecendo o focinho
f_ = lambda y, h=0.: {'pos': (0, -.13 + h, .06), **Q(4), **CB(16, y, y * .2), **CA(2, -y * .5)}
M.gesto('natural', 144, (12, f_(13)), (18, {**f_(13), **CB(13, 15, 3), **OR(-8)}), (23, {**f_(13), **CB(17, 11, 3), **OR(4)}), (36, f_(-12)), (42, {**f_(-12), **CB(13, -14, -3), **OR(-8)}), (47, {**f_(-12), **CB(17, -10, -3), **OR(4)}), (62, {'pos': (0, .02, -.02), **Q(-2), **CB(-6)}), (78, {**CB(-3, 7), **fecha(1)}, 'cai'), (82, {'pos': (0, -.03, 0), **CB(0, 6), **fecha(1), **BO(4)}, 'bate'), (100, {**CB(2, -5), **fecha(1), **BO(-2)}), (122, {**CB(-4), **fecha(0)}), (134, {'pos': (0, .01, 0), **CB(-1)}))
of = {'pos': (.05, -.27, .06), **Q(5, -4, -2), **CB(6, 14, 13), **OR(16, 5), **CA(2, 8), **BO(4)}
M.gesto('reacao', 84, (10, {'pos': (0, .03, 0), **CB(-7, 5), **OR(-10)}), (26, of), (38, {**of, **CB(2, 15, 17), **CA(2, -8), 'pos': (.05, -.25, .06)}), (50, {**of, **CB(7, 13, 11), **CA(2, 8)}), (62, {**of, **CB(3, 13, 14), **CA(1, -6)}), (74, {'pos': (0, -.06, .01), **CB(-3, 3, 2)}))
rv.separa_forro(m); rv.margem(m); pinta, MED, OC, NO = olho_n(m, A, PL, 'bastiatu', 'cabeca', 27, 313, 15, 9.5, 30, foco=(-.12, .0), pup=(.30, .62), brilho=(.12, .34, .12, .22), volta='4a1626', solta=(1., .5, 1), iris=((255, 224, 60), (252, 200, 24), (238, 156, 14)))
m.encaixes = ('assento',)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p(.9, 1.9, .55, -.3), folga=2))
