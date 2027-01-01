"""1064 Viraquilha, crianca: barquinho virado, de quilha para cima, com remos nos ombros e uma vela de losango na quilha. Audaz: mergulha primeiro e pensa depois. Nome e numero provisorios.
O volume mora em viraquilha_corpo.py; cores em vela_vivo.py; movimento em nado.py (remo com dois ossos; a pontinha da cauda so equilibra)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from vela_vivo import *
import viraquilha_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Viraquilha', (1024, 1024), 15000, min_tri=300); PT = mc.PE[1]
for n_, pai, c, d in (('quadril', None, (0, 415, 10), 0), ('cabeca', 'quadril', (0, 415, 30), 0), ('rabo', 'quadril', (0, 412, -60), 0), ('mastro', 'quadril', (0, 312, 6), 0), ('remo', 'quadril', (76, 408, 36), 1), ('pa', 'remo', (128, 455, 0), 1), ('borlaa', 'mastro', tuple(PT), 1), ('borlab', 'mastro', tuple(PT), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
CZ, CZE, CZF = c1('b4b5c6'), c1('85879c'), c1('dcdbe8')
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); n = t.n[..., 1]; t.cor(CZ); t.cor(CZE, (Y > np.interp(z, (-170, -120, -65, -25, 75, 120), (403, 418, 438, 455, 474, 492))) | t.eh('espinho') & (n < -.1)); f = poli_l(z, Y, [(20, 320), (38, 352), (44, 385), (52, 420), (64, 450), (88, 474), (124, 486), (190, 484), (190, 320)], 8); t.cor(CZF, f & ~t.eh('espinho')); t.cor(BRC, f & (n > .93) & (z > 60) & (b < 0))
    t.cor(TI, (b < 1.5) & (z > 0) & (Y < 402) & (Y > 330)); t.cor(TI, (z > 100) & (Y > 480.5 - .012 * b * b) & (Y < 484 - .02 * b * b) & (b < 7)); return t.img
FO = {'ombro': u1('quadril', liso(BRC, c1('c9cadb'), -.25), 1.), 'anel': u1('remo', liso(c1('e09a30'), c1('a86a24'), -.2, OR, .95), 1.), 'remo': (('remo', 'pa'), (.42,), remo_v(True), 1.), 'esfera': u1('mastro', ouro_v, 1.1), 'panoa': u1('mastro', pano_v(A, 'a', [(0, 102, 1.2)], 24), 1.1), **{k: u1('mastro', ouro_v, .9) for k in ('mastroa', 'vergaa', 'bolaa')}, 'borlaa': u1('borlaa', borla_v, .9), 'borlab': u1('borlab', borla_v, .9)}
PL = A.monta(m, mc.TRI, lambda *q: 'quadril', dict(corpo=(corpo_t, 1.5)), FO)
pesap(m, A, PL, 'corpo', ('quadril', 'cabeca', 'rabo'), lambda a, Y, z: [suave_((z - 20) / 70), suave_((-45 - z) / 70) * suave_((abs(a) < 200) * 1.) * suave_((Y - 372) / 30)])
M = Nado(m, .13, L=.60, remos={'r': ('remo', 'pa', p(*mc.R1))}, molas={'mastro': (2.4, .34, 11), 'borlaa': (1.7, .20, 40), 'borlab': (1.55, .20, 40)}, segue=.5); no = M.no; F0 = M.alto
CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}; MA = lambda x=0, y=0, z=0: {'mastro': (x, y, z)}; RB = lambda x=0, y=0, z=0: {'rabo': (x, y, z)}
esp = lambda t: M.soma({**no, 'salto': F0 * (1 + .13 * S(t, 1, -.08)), **Q(2 * S(t, 1, .1), 0, 2.2 * S(t, 1, .22)), **CB(-2 * S(t, 1, 0), 2.5 * S(t, 1, .3), 0), **RB(3 * S(t, 1, -.06), 4 * S(t, 1, .1), 0), **MA(-1.2 * S(t, 1, 0), 0, -1.6 * S(t, 1, .12))}, M.boia('r_E', t, 8, 6, 14), M.boia('r_D', t + .07, 8, 6, 14)); Z = esp(0)
def andar(t):                                                              # remada dos dois lados; a quilha segura o rumo, a proa sobe no empurrao e o mastro fica de pe
    a = 2 * np.pi * t; r = 7 - 6 * np.sin(a - .5); return M.soma({**no, 'salto': F0 * (1.05 + .14 * np.sin(a - .5)), 'pos': (0, 0, .040 * np.sin(a - 1.1)), **Q(r, 0, 2.4 * np.sin(a + 1.)), **CB(-.55 * r + 2 * np.sin(a - 1.)), **RB(-5 * np.sin(a - .9), 5 * np.sin(a + .6)), **MA(-.6 * r)}, M.rema('r_E', t, 40, 17, meio=2, sobe=4), M.rema('r_D', t - .03, 40, 17, meio=2, sobe=4))
arma = {**no, 'salto': F0 * 1.7, 'pos': (0, 0, -.11), **Q(-17), **CB(5), **RB(-8), **MA(8), **M.par('r', 40, 26, 60)}; vai = {**no, 'salto': F0 * .9, 'pos': (0, 0, .25), **Q(24), **CB(-6), **RB(10), **MA(-10), **M.par('r', -44, 2, 0)}
ataque = cena((0, Z), (.28, arma), (.38, {**arma, 'pos': (0, 0, -.125), **Q(-19), **M.par('r', 44, 30, 20)}), (.53, vai, 'bate'), (.65, {**vai, 'pos': (0, 0, .21), **Q(12), **RB(-6), **MA(-4), **M.par('r', -46, 10, 50)}), (.84, {**no, 'salto': F0 * .95, 'pos': (0, 0, .04), **Q(-5), **RB(3), **M.par('r', 8, 12, 50)}), (1, Z))
bate = {**no, 'salto': F0 * 1.35, 'pos': (0, 0, -.13), **Q(-19, 8, 9), **CB(-7, 6, 0), **RB(-10, -8), **M.vai('r_E', 24, 40, 20), **M.vai('r_D', 32, 26, 10)}
dano = cena((0, Z), (.18, bate, 'bate'), (.42, {**no, 'salto': F0 * .75, 'pos': (0, 0, -.09), **Q(9, -5, -7), **CB(6, 0, -3), **RB(7, 5), **M.par('r', -12, 2, 30)}), (.68, {**no, 'salto': F0 * 1.06, 'pos': (0, 0, -.03), **Q(-3, 0, 3), **M.par('r', 6, 8, 10)}), (1, Z))
def vitoria(t): h = np.sin(np.pi * t) ** 2; w = t - np.sin(2 * np.pi * t) / (2 * np.pi); return M.soma({**esp(t), 'salto': F0 * (1.05 + 1.7 * h)}, Q(-9 * h, 360 * w, -13 * h), RB(-8 * h, -14 * h), CB(-4 * h, 9 * h), MA(3 * h, 0, 5 * h), M.par('r', 4 * h, 34 * h, 0), M.par('r', 0, 12 * h * S(t, 4), 0))
fim = {**no, 'salto': -.4, '@segue': (.9, 0, 0, 0, 1), **Q(6, 0, 17), **CB(6, 5, 3), **RB(-6, 4), **MA(6, 0, 10), **M.vai('r_E', -14, 4, 60), **M.vai('r_D', 10, 2, 60)}
queda = cena((0, Z), (.12, {**bate, **Q(-12, 0, 7)}, 'bate'), (.32, {**no, 'salto': F0 * 1.25, '@segue': (.8, 0, 0, 0, 1), **Q(3, 3, -7), **M.par('r', 0, 28, 20)}), (.53, {**fim, 'salto': 0., **Q(7, 0, 20)}, 'cai'), (.63, {**fim, 'salto': .03, **Q(5, 0, 11), **MA(4, 0, 2)}, 'bate'), (.74, fim, 'cai'), (1, fim))
M.faz(dict(espera=2.6, andar=.92, ataque=1.15, dano=.9, vitoria=1.5, queda=1.8), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: mergulha o focinho com a vela de pe (o mastro desfaz a inclinacao) e volta com um meneio da cauda. reacao (o vento vira): acerta o mastro primeiro e compensa com o remo do outro lado
merg = {**Q(34), **CB(9), **RB(12), **MA(-34), 'pos': (0, -.05, .05), 'salto': 0., **M.par('r', -30, 22, 10)}
M.gesto('natural', 84, (8, {**Q(-6), **CB(-5), **MA(5), **M.par('r', 16, 14, 40)}), (17, {**Q(-9), **CB(-3, 5), **MA(8), **M.par('r', 34, 18, 60)}), (28, {**merg, **Q(24), **MA(-25), **M.par('r', -14, 12, 0)}), (47, merg), (53, {**merg, **Q(36), **CB(11, 5), **MA(-35), **RB(15, 8)}), (61, {**Q(8, 0, 6), **RB(-6, 20), **MA(-9), **CB(-4, -6), **M.par('r', 20, 16, 70)}), (68, {**Q(-5, 0, -5), **RB(4, -17), **MA(4, 0, 3), **CB(-4, 4), **M.par('r', -26, 4, 0)}), (76, {**Q(-1, 0, 2), **RB(0, 7), **M.par('r', 6, 8, 40)}))
vira_ = {**MA(3, 0, -22), **Q(0, 6, 9), **CB(-3, 9, -5), **RB(0, -9), **M.vai('r_D', -20, -4, 0), **M.vai('r_E', 14, 22, 30)}
M.gesto('reacao', 42, (4, {**MA(0, 0, 11), **Q(0, 0, 4)}, 'bate'), (11, {**MA(3, 0, -20), **Q(0, 2, 6), **CB(-4, 8, -3)}), (19, vira_), (25, {**vira_, **MA(2, 0, -18), **Q(0, 4, 5), **M.vai('r_D', -30, -2, 0)}), (34, {**MA(0, 0, 4), **Q(0, 0, -3), **M.par('r', 10, 10, 50)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_z(m, A, PL, 'viraquilha', 41, 450, 22, 27, -6, parte='corpo', osso='cabeca', volta='dcdbe8', solta=(1.1, .5, 1.), fecha=0, longe=4.6)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p4(.1, 1.7, 1.15, 0.), folga=2))
