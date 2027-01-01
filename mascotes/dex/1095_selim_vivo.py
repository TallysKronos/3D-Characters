"""1095 Selim, bebe: corujinha de papel que mora num pote de lacre e espia por baixo da aba do envelope. Impaciente. Nome da ficha e numero provisorio.
O volume mora em selim_corpo.py; cores em lacre_vivo.py; movimento em correio.py (sem pes: o pote anda girando em cima da beira; a cabeca ignora o giro, como coruja)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lacre_vivo import *
import selim_corpo as mc
A = mc.A; A_[0] = A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Selim', (1024, 1024), 16000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 446, 0), 0), ('cabeca', 'quadril', (0, 290, 6), 0), ('queixo', 'cabeca', (0, 226, 50), 0), ('capuz', 'cabeca', (0, 158, -88), 0), ('mao', 'quadril', (62, 268, 86), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); duo(t, t.v > -9, PP2, (t.n @ SD > .55) | (z < 30 - .5 * (Y - 190)) | (Y > 292)); boca_p(t, b, Y, z > 40, mc.BO, 2., None, (2., .6)); return t.img
def capuz_t(t):
    a, Y, z = P_(A, t); b = abs(a); f = t.n[..., 1] < -.22; duo(t, t.v > -1, PP2, f | (t.n @ SD > .62)); v = ~f & (z > -14 - .55 * (128 - Y)) & (b < np.interp(Y, (66, 78, 128, 186), (9, 15, 37, 0))); duo(t, v, LC2, t.n[..., 0] * np.sign(a) > 2); t.cor(LCB, v & (b < 6.5 * np.clip((160 - Y) / 60, 0, 1)) & (b > 1.4)); t.cor(LCF, v & (b < 1.3) & (Y > 78))
    duo(t, ~f & (z < -30) & (b < np.interp(Y, (70, 104, 142), (10, 27, 0))), LC2, t.n @ SD > 2); t.cor(CIZ, ~f & (z > 0) & (abs(Y - 124 - .0100 * (b - 55) ** 2) < 1.3) & (b > 37) & (b < 104)); return t.img
def pote_t(t):
    a, Y, z = P_(A, t); g = np.arctan2(a, z / .86); y = Y - np.interp(Y, (230, 300, 400), (24, 12, 0)) * np.cos(g); i = dentro_(t, a, z, -.05) & (y < 304); duo(t, t.v > -1, LC2, (t.n[..., 1] < -.34) | (z > 0) & (t.n @ SD > .50) | (y > 424) & (z < 0)); s = np.interp(y, (238, 262, 300, 340, 380, 410, 440, 452), (122, 112, 92, 100, 88, 96, 98, 90))
    t.cor(LCE, (np.cos(g) > 0) & (abs(a) > s - 3) & (abs(a) < s + 7) & (y > 262)); t.cor(LCB, (abs(y - 246 - 1.2 * abs(np.sin(g * 2))) < 2.6) & ((abs(a) < 62) & (abs(a) > 14) & (z > 0) | (abs(abs(g) - 1.9) < .3)) & ~i); t.cor(LCB, (abs(y - 428) < 2.4) & (abs(abs(a) - 58) < 16 - abs(y - 428) * 3) & (z > 0)); rosa_p(t, 'pote', LC2, (z > 60) & (np.hypot(a, (Y - 358) / .78) < 82), (1.14, .89)); t.cor(LCF, i); return t.img
def mao_t(t): a, Y, z = P_(A, t); papel_(t); w = abs(a) - 65; t.cor(PPE, (z > 96) & (Y > 279) & (abs(abs(w) - 9.5 + .12 * (296 - Y)) < 1.7)); return t.img
FO = {'capuz': u1('capuz', capuz_t, 2.), 'pote': u1('quadril', pote_t, 2.4), 'bico': u1('cabeca', ou_, 1.2), 'lingua': u1('queixo', liso(LX, LXE, -.35), 1.), 'braco': (('cabeca', 'mao'), (.45,), papel_, .8), 'mao': u1('mao', mao_t, 1.6)}
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca', dict(corpo=(corpo_t, 1.8)), FO); lb_ = labio(228, 257, 17, 56, 9.); pesap(m, A, PL, 'corpo', ('cabeca', 'queixo'), lambda a, Y, z: [lb_(a, Y, z)])
M = Pote(m, pernas={}, molas={'capuz': (2.9, .30, 9)}); no = M.no; s_ = suave_
ER = lambda y=0, x=0, z=0: DS('cabeca', x, y, z); AB = lambda x=0, y=0, z=0: {'capuz': (x, y, z)}; MA = lambda x=0, y=0, z=0: dpar('mao', x, y, z); ME = lambda l, x=0, y=0, z=0: {'@~mao_' + l: (x, y, z, 0, 1)}
def olha_(t):      # vira de uma vez e espera; ao virar, a cabeca tambem tomba, como a coruja faz
    f = lambda a, b: float(s_((t - a) / b)); u = f(.14, .05) - f(.46, .05); v = f(.46, .05) - f(.84, .05); return CB(0, 26 * u - 24 * v, -7 * u + 6 * v)
bate_ = lambda t: float(np.clip(np.sin(2 * np.pi * 7 * t), 0, 1)) * float(s_((t - .52) / .04) - s_((t - .80) / .04))      # patinha impaciente
esp = lambda t: M.soma({**no, **PO(0, .002 * S(t, 2), 0)}, Q(.5 * S(t, 2, -.1), 0, 1. * S(t, 1, .1)), ER(.005 * S(t, 2, -.06)), AB(-1.5 * S(t, 2, -.16)), ME('E', 0, .014 * bate_(t), 0), olha_(t)); Z = esp(0)
VB, TB = 15., 7.
def andar(t): q, y = M.barril(t, VB, TB); return M.soma({**no}, q, Q(2), CB(-2, -.82 * y, -.55 * q['quadril'][2]), ER(.008 * S(t, 2, -.18)), AB(-2 + 3 * S(t, 2, -.25)))
arma = M.soma({**no}, PO(0, 0, -.05), Q(-13), ER(-.055), CB(9), AB(5), MA(0, 0, 0)); vai = M.soma({**no}, PO(0, 0, .11), Q(21), ER(.062, 0, .03), CB(-12), AB(-13), MA(.004, .002, .004))
ataque = cena((0, Z), (.26, arma), (.38, M.soma(arma, Q(-3), ER(-.008), CB(2))), (.49, vai, 'bate'), (.59, M.soma(vai, Q(-4), ER(-.012), AB(6))), (.72, M.soma({**no}, PO(0, 0, .06), Q(-6), ER(-.01), CB(4), AB(4))), (.86, M.soma({**no}, PO(0, 0, .02), Q(3), AB(-2))), (1, Z))
bate = M.soma({**no}, PO(-.01, 0, -.06), Q(-18, 8, 7), ER(.028), CB(-10, 8, 8), AB(-14))
dano = cena((0, Z), (.17, bate, 'bate'), (.34, M.soma({**no}, PO(.008, 0, -.055), Q(8, -5, -8), ER(-.075), CB(8, 0, -5), AB(7)), 'cai'), (.58, M.soma({**no}, PO(0, 0, -.03), Q(-3, 0, 4), ER(-.068), AB(4), CB(0, 10, 0))), (.80, M.soma({**no}, PO(0, 0, -.01), ER(.010), AB(-3))), (1, Z))
def vitoria(t): h = abs(np.sin(2 * np.pi * t)); g = 1 - h; return M.soma({**no, 'salto': .12 * h ** 1.1}, Q(-4 * h + 4 * g ** 2, 0, 8 * S(t, 1)), ER(.052 * h - .022 * g ** 2), CB(-7 * h, 16 * S(t, 1, -.1), 6 * S(t, 1, -.1)), AB(6 - 18 * np.clip(h + .5 * np.sin(4 * np.pi * t - 1.9), 0, 1.2)), MA(.006 * h, .030 * h, .004 * h))
fim = M.soma({**no}, PO(.02, 0, 0), Q(4, 0, 80), ER(-.03), CB(8, 0, -16), AB(8))
queda = cena((0, Z), (.13, bate, 'bate'), (.28, M.soma({**no}, PO(.012, 0, -.04), Q(8, 0, -12), ER(-.03), AB(5))), (.40, M.soma({**no}, PO(-.01, 0, -.03), Q(-4, 0, 14), AB(-4))), (.57, M.soma(fim, Q(0, 0, 7), AB(-8)), 'cai'), (.67, M.soma(fim, Q(0, 0, -10), ER(.02), AB(4)), 'bate'), (.77, M.soma(fim, Q(0, 0, 3)), 'cai'), (.88, fim), (1, fim))
M.faz(dict(espera=2.9, andar=.64, ataque=1.1, dano=1., vitoria=1.25, queda=1.8), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: sobe na borda, espia o horizonte e escorrega de volta para o selo. reacao (papel farfalhando): abre os olhos e segura a aba com as duas patas
topo = lambda y=0, z=0: M.soma(ER(.105, 0, .022), CB(-4, y, z), Q(4), AB(-7), MA(.004, .006, 0))
M.gesto('natural', 72, (7, M.soma(ER(-.045), CB(7), AB(4))), (14, M.soma(ER(-.055), CB(9), AB(5))), (22, M.soma(topo(), ER(.012), AB(-6)), 'bate'), (28, topo(30, -8)), (35, topo(32, -9)), (41, topo(-30, 8)), (47, topo(-32, 9)), (54, M.soma(ER(.07, 0, .01), CB(-8, 0, 0), Q(-4), AB(-9), ME('E', 0, .012, 0))), (61, M.soma(ER(-.05), CB(6, 0, 6), Q(2, 0, 3), AB(8)), 'cai'), (67, M.soma(ER(.012), CB(-2), AB(-3))))
seg = M.soma(ER(-.020), CB(3), AB(9), dpar('mao', .034, .134, -.010), Q(-3))
M.gesto('reacao', 36, (4, M.soma(ER(.034), CB(-7), AB(-16), MA(.004, .016, 0)), 'bate'), (10, M.soma(ER(.006), AB(-6), dpar('mao', .044, .100, .014))), (16, seg), (24, M.soma(seg, CB(0, 9, -5), AB(1))), (29, M.soma(seg, CB(0, -6, 3), ER(.004), dpar('mao', 0, -.03, .012))), (33, M.soma(AB(-2), dpar('mao', .006, .02, .012))))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_v(m, A, PL, 'selim', 54, 206, 30, 31, 0, parte='corpo', iris=CIA, volta='fce8ca', z1=140, w=.64)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p4(-.15, 1.6, 1.15, .9), folga=2))
