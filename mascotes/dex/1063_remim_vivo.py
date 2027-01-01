"""1063 Remim, bebe: bolinha de casco branco com uma mancha azul de um lado so, dois remos amarelos e um losango vermelho que serve de cata-vento. Aventureiro: rema torto e adora. Nome e numero provisorios.
O volume mora em remim_corpo.py; cores em vela_vivo.py; movimento em nado.py (nadador de remo: arrasto, sem cauda)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from vela_vivo import *
import remim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Remim', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 335, 0), 0), ('cabeca', 'quadril', (0, 372, 0), 0), ('queixo', 'cabeca', (0, 316, 4), 0), ('mastro', 'cabeca', (0, 192, 0), 0), ('pedra', 'mastro', (0, 168, 0), 0), ('remo', 'cabeca', (120, 369, 24), 1), ('pa', 'remo', (190, 383, -28), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
LADO = [(71, 394), (58, 354), (23, 331), (-27, 327), (-67, 324), (-92, 306), (-108, 276), (-114, 256), (-200, 246), (-200, 440), (-127, 440), (-67, 455), (13, 450), (53, 424)]
TRAS = ((226, 270, 306, 346, 385, 419, 442), (116, 108, 100, 92, 80, 72, 70))      # a mesma mancha vista de tras: b minimo em cada altura
def bola_t(t, e):                                                          # e = lado: a carta dos dois lados chega com a > 0
    a, Y, z = P_(A, t); b = abs(a); t.cor(BR_); s = t.n[..., 1] < -.42 - .10 * t.n[..., 2]; t.cor(BRE, s); az = (e > 0) & poli_l(z, Y, LADO) & ((z > -90) | (b > np.interp(Y, *TRAS))); t.cor(c1('5279be'), az); t.cor(c1('40639f'), az & s)
    t.cor(BRC, (e < 0) & (z > 0) & (np.hypot(((40 - b) * .97 + (Y - 218) * .24) / 32, ((Y - 218) * .97 - (40 - b) * .24) / 16) < 1)); boca_p(t, b, Y, z > 84, mc.BO, 6.5, z < 112, (3.2, .7)); return t.img
C4 = dict(altoa=c1('f8494e'), altob=c1('ff7c79'), altoc=c1('ff7c79'), altod=c1('f8494e'), baixoa=c1('a01f2a'), baixob=c1('cf3138'), baixoc=c1('cf3138'), baixod=c1('a01f2a'))
FO = {'lingua': u1('queixo', lingua_v, 1.), 'esfera': u1('mastro', ouro_v, 1.4), 'remo': (('remo', 'pa'), (.5,), remo_v(), 1.), **{'pedra' + k: u1('pedra', pedra_v(c), .5) for k, c in C4.items()}}
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca', dict(bola=(lambda t: bola_t(t, 1), 1.7), bolad=(lambda t: bola_t(t, -1), 1.7)), FO)
for q in ('bola', 'bolad'): fecha_labio(m, A, PL, q, 318, 382, 34, 104, cai=30)
M = Nado(m, .10, L=.40, remos={'r': ('remo', 'pa', p(*mc.R1))}, molas={'mastro': (2.6, .30, 16), 'pedra': (2.0, .24, 22)}, segue=.55); no = M.no
CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}; MA = lambda x=0, y=0, z=0: {'mastro': (x, y, z)}; F0 = M.alto
esp = lambda t: M.soma({**no, 'salto': F0 * (1 + .16 * S(t, 1, -.08)), 'pos': (.007 * S(t, 1, .2), 0, 0), **Q(2.5 * S(t, 1, .1), 0, 3. * S(t, 1, .22)), **CB(-1.5 * S(t, 1, 0), 3 * S(t, 1, .3), 0)}, M.boia('r_E', t, 9, 8, 14), M.boia('r_D', t + .09, 9, 8, 14)); Z = esp(0)
def andar(t):                                                              # rema com os dois; o corpo avanca na puxada e escorrega na volta, e o focinho sobe com o empurrao
    a = 2 * np.pi * t; return M.soma({**no, 'salto': F0 * (1.1 + .16 * np.sin(a - .5)), 'pos': (0, 0, .030 * np.sin(a - 1.1)), **Q(9 - 7 * np.sin(a - .5), 0, 3 * np.sin(a + 1.)), **CB(-4 + 3 * np.sin(a - 1.0))}, M.rema('r_E', t, 44, 20, meio=2, sobe=2), M.rema('r_D', t - .035, 44, 20, meio=2, sobe=2))
arma = {**no, 'salto': F0 * 1.35, 'pos': (0, 0, -.075), **Q(-20), **CB(-6), **M.par('r', 42, 34, 60)}; vai = {**no, 'salto': F0 * 1.15, 'pos': (0, 0, .17), **Q(20), **CB(5), **M.par('r', -46, -14, 0)}
ataque = cena((0, Z), (.27, arma), (.38, {**arma, 'pos': (0, 0, -.088), **M.par('r', 46, 38, 30)}), (.56, vai, 'bate'), (.67, {**vai, 'pos': (0, 0, .145), **Q(10), **M.par('r', -48, -4, 40)}), (.84, {**no, 'salto': F0 * .95, 'pos': (0, 0, .03), **Q(-5), **M.par('r', 8, 14, 50)}), (1, Z))
bate = {**no, 'salto': F0 * 1.5, 'pos': (0, 0, -.085), **Q(-22, 8, 10), **CB(-6, 6, 0), **M.vai('r_E', 26, 46, 20), **M.vai('r_D', 32, 30, 10)}
dano = cena((0, Z), (.18, bate, 'bate'), (.42, {**no, 'salto': F0 * .7, 'pos': (0, 0, -.06), **Q(11, -5, -8), **CB(5, 0, -4), **M.par('r', -14, -16, 30)}), (.68, {**no, 'salto': F0 * 1.08, 'pos': (0, 0, -.02), **Q(-4, 0, 3), **M.par('r', 6, 8, 10)}), (1, Z))
def vitoria(t): h = np.sin(np.pi * t) ** 2; w = t - np.sin(2 * np.pi * t) / (2 * np.pi); return M.soma({**esp(t), 'salto': F0 * (1.05 + 1.5 * h), '@segue': (.55, 0, 0, 0, 1)}, Q(-10 * h, 360 * w, 9 * S(t, 2) * h), M.par('r', 6 * h, 40 * h, 0), M.par('r', 0, 16 * h * S(t, 4), 0))
fim = {**no, 'salto': -.3, '@segue': (1, 0, 0, 0, 1), **Q(16, 6, 20), **CB(4, 0, 4), **M.vai('r_E', -10, 2, 60), **M.vai('r_D', 12, -26, 70), **MA(8, 0, 10)}
queda = cena((0, Z), (.12, {**bate, **Q(-14, 0, 8)}, 'bate'), (.30, {**no, 'salto': F0 * 1.35, '@segue': (.8, 0, 0, 0, 1), **Q(2, 3, -8), **M.par('r', 0, 34, 20)}), (.50, {**fim, 'salto': 0., **Q(17, 5, 25)}, 'cai'), (.60, {**fim, 'salto': .022, **Q(13, 5, 14)}, 'bate'), (.71, {**fim, **Q(17, 6, 22)}, 'cai'), (.80, fim), (1, fim))
M.faz(dict(espera=2.2, andar=.75, ataque=1.0, dano=.85, vitoria=1.3, queda=1.7), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: rema torto, comeca a girar, percebe e corrige com o outro remo. reacao (correnteza): cruza os dois remos de frente para a agua e freia
rem = lambda k, t, f=1.: M.rema(k, t, 44 * f, 20 * f, meio=2)
M.gesto('natural', 72, (7, {**Q(5), **CB(5), **M.par('r', 34, 8, 60)}), (14, {**Q(8), 'pos': (0, 0, -.02), **M.vai('r_E', 48, 4, 10), **M.vai('r_D', 12, 6, 40)}), (22, {**Q(-3, -22, -9), 'pos': (0, 0, .03), **M.vai('r_E', -46, -8, 0), **M.vai('r_D', 6, 10, 50)}, 'bate'), (28, {**Q(3, -30, -4), **CB(0, -8, 0), **M.vai('r_E', 44, 22, 78), **M.vai('r_D', 4, 6, 40)}), (36, {**Q(-3, -58, -12), **CB(0, -10, 0), 'pos': (0, 0, .03), **M.vai('r_E', -46, -8, 0), **M.vai('r_D', 0, 12, 30)}, 'bate'),
    (43, {**Q(-4, -64, 3), **CB(-6, 30, 8), **M.vai('r_E', -8, 10, 50), **M.vai('r_D', 26, 18, 60)}), (48, {**Q(4, -60, 6), **CB(2, 22, 4), **M.vai('r_E', -4, 8, 60), **M.vai('r_D', 50, 6, 10)}), (57, {**Q(-4, -6, 11), **CB(0, 6, 0), 'pos': (0, 0, .025), **M.vai('r_E', 6, 10, 50), **M.vai('r_D', -48, -10, 0)}, 'bate'), (64, {**Q(1, 5, 2), **CB(-3, -3, 0), **M.par('r', 4, 14, 40)}))
cruz = {**Q(-15), **CB(8), 'pos': (0, 0, .03), **M.par('r', 104, 4, 0)}
M.gesto('reacao', 36, (4, {**Q(5), 'pos': (0, 0, -.035), **M.par('r', 30, 16, 40)}, 'bate'), (10, {**cruz, **Q(-10), 'pos': (0, 0, -.05), **M.par('r', 80, 10, 10)}), (16, cruz), (22, {**cruz, **Q(-18, 3, 2), 'pos': (0, 0, .012), **M.par('r', 101, 1, 0)}), (29, {**Q(4), **M.par('r', 26, 16, 60)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_z(m, A, PL, 'remim', 76, 280, 36, 38, 4, parte='bola', volta='e4e2ee', solta=(1., .5, 1.), fecha=2, longe=4.6)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p4(0., 1.6, 1.25, 1.1), folga=2))
