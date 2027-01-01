"""1092 Portacao, crianca: cao em arco de quatro patas; da para passar por baixo dele. Receptivo. Nome da ficha e numero provisorio.
O volume mora em portacao_corpo.py; cores em portao_vivo.py; movimento em portal.py (passo de cao e dorso que ergue)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from portao_vivo import *
import portacao_corpo as mc
A = mc.A; A_[0] = A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Portacao', (1024, 1024), 22000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 150, 0), 0), ('peito', 'quadril', (0, 160, 96), 0), ('bacia', 'quadril', (0, 160, -100), 0), ('cabeca', 'peito', (0, 222, 152), 0), ('queixo', 'cabeca', (0, 194, 190), 0), ('orelha', 'cabeca', (56, 138, 157), 1), ('orelhb', 'orelha', (86, 204, 144), 1), ('braco', 'peito', (44, 244, 132), 1), ('antebraco', 'braco', (53, 302, 126), 1), ('mao', 'antebraco', (56, 354, 138), 1), ('coxa', 'bacia', (82, 244, -130), 1), ('canela', 'coxa', (102, 302, -126), 1), ('pe', 'canela', (114, 354, -142), 1), ('rabo', 'bacia', (0, 260, -164), 0), ('rabo2', 'rabo', (0, 234, -210), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); q = abs(z); s = t.n @ SD > .46; cab = (z > 118) & (np.hypot(b / 68, (Y - 176) / 68) < 1) & (z > 150 - .5 * (176 - Y)) | (z > 172) & (Y < 238); duo(t, t.v > -9, CC, s)
    lin = np.interp(z, (-180, -122), (194, 221)); duo(t, (z < -90) & (Y > lin), TC, s); fl = (z < -100) & (Y > lin) & (Y < np.interp(z, (-180, -158, -122), (194, 258, 221))); duo(t, fl, WC, s)
    f = (Y > np.interp(np.where(z > 88, b * .9, q), (0, 25, 62, 118), (122, 108, 98, 104))) & ((q < 119) | (z > 60)) & (Y < 226); duo(t, f, WC, s); duo(t, tunel(z, Y, 82, 80, 232, 26), FC, Y < 186 + .003 * a * a)
    duo(t, (los(z, Y, (0, 68), 21, 31) < 1) & (b > 22), WC, b < 0); duo(t, (los(a, Y, (0, 68), 19, 31) < 1) & (q > 22), WC, b < 0)
    p_ = (z > 126) & (Y > 214) & ~cab; duo(t, p_, CC, s | (Y < 246)); duo(t, p_ & (Y < 326 - 1.05 * b) & (Y > 296 - 1.55 * b), WC, s)
    duo(t, cab, CC, (Y > 226) | (t.n[..., 1] < -.8)); duo(t, cab & (Y < 176 - .10 * (z - 150)) & (b > 32 + .004 * (Y - 150) ** 2), TC, s); duo(t, cab & (z < 166) & (Y < 190), TC, s)
    t.cor(TT, cab & (z > 190) & (abs(np.hypot((b - 25) / 1.3, Y - 134) - 7) < .8) & (Y < 130)); boca_p(t, b, Y, cab & (z > 186), mc.BO, 4., None, (2.2, .6)); t.cor(TT, cab & (z > 190) & (b > 25) & (b < 33) & (abs(Y - 188 + .35 * (b - 25)) < 1.1)); return t.img
def pata_t(c, fr):
    def f(t):
        a, Y, z = P_(A, t); s = t.n @ SD > .50; duo(t, t.v > -1, CC, s | (Y > 372)); w = Y < (300 - .5 * (z - 130) if fr else 320 - .010 * (z - c[1]) ** 2 * .5); duo(t, w & ((z < 152) if fr else (z < 0)), TC, s); duo(t, (z < 108) if fr else (z > -112), FC, s); dedos_c(t, a, Y, z, c, 44 if fr else 40, 346, 374); return t.img
    return f
def rabo_t(t): duo(t, t.v > -1, TC, t.n @ SD > .4); duo(t, t.v > .70 - .1 * np.cos(2 * np.pi * t.u * 3), CC, t.n @ SD > .4); return t.img
FO = {'lingua': u1('queixo', liso(LX, LXE, -.35), 1.), 'nariz': u1('cabeca', nariz_t, 1.6), 'orelha': (('orelha', 'orelhb'), (.45,), tom(MC, .52), 1.1), 'moeda': u1('orelhb', moeda_t, 1.2), 'patab': (('braco', 'antebraco', 'mao'), (.34, .66), pata_t((56, 170), True), 1.3), 'patat': (('coxa', 'canela', 'pe'), (.34, .66), pata_t((115, -128), False), 1.3), 'rabo': (('rabo', 'rabo2'), (.55,), rabo_t, 1.), 'bola': u1('quadril', bola_t(RB2), 1.2), 'bolp': u1('peito', bola_t(RB2), 1.2), 'bolt': u1('bacia', bola_t(RB2), 1.2)}
PL = A.monta(m, mc.TRI, lambda *q: 'quadril', dict(corpo=(corpo_t, 1.9)), FO); s_ = suave_; lb_ = labio(192, 226, 27, 184, 10.)
i_ = [k for k, q in enumerate(A.F) if q[0] == 'moeda'][1]
def pele(a, Y, z): f, g = pilar(z, 20, 92); c = s_((z - 128 + .25 * (180 - Y)) / 26) * s_((246 - Y) / 18); q = lb_(a, Y, z); r = 1 - c; return [f * r, g * r, c * (1 - q), c * q]
pesap(m, A, PL, 'corpo', ('quadril', 'peito', 'bacia', 'cabeca', 'queixo'), pele)
M = Portal(m, est=0., leve=('orelh', 'rabo', 'cabeca', 'queixo'), molas={'orelhb': (2.2, .24, 16), 'rabo2': (2.6, .24, 18)}); no = M.no; L = M.L; AC = M.arco
def olha_(t): f = lambda a, b: float(s_((t - a) / b)); u = f(.18, .07) - f(.44, .08); v = f(.58, .07) - f(.84, .08); return M.soma(CB(-2 * u, 15 * u - 13 * v, 5 * u - 5 * v), OR(5 * u + 5 * v))
esp = lambda t: M.soma({**no, **PO(.012 * L * S(t, 1, .1), -.03 * L + .016 * L * S(t, 2), 0)}, AC(.8 * S(t, 2, -.05)), CB(-1.6 * S(t, 2, -.14)), OR(2.5 * S(t, 2, -.2)), abana(t, 6, 14 * (.6 + .4 * S(t, 1))), BC(1.4 * S(t, 2, -.1)), olha_(t)); Z = esp(0)
def andar(t): return M.soma({**no, **M.marcha(t, .74, .22, .66, 3, 14, 14)}, M.peso(t, .030 * L, .040 * L, 2., 1.2, .66), M.dobra(t, 4.), PO(0, -.055 * L), CB(-2 + 3.2 * S(t, 2, .12), -4 * S(t, 1, .03), 1.5 * S(t, 1, .1)), OR(5 + 6 * S(t, 2, -.10)), RB(-6), abana(t, 2, 14), BC(1.5 * S(t, 2)))
arma = M.soma({**no, **PO(0, -.16 * L, -.20 * L)}, Q(-4), AC(-3), CB(-5), OR(-3, None, -6), RB(-8), BC(-12)); vai = M.soma({**no, **PO(0, -.02 * L, .30 * L)}, Q(5), AC(5), CB(12), OR(20, None, 16), RB(14), PE('bE', .04, 0, .42), PE('bD', .04, 0, .36), BC(6))
ataque = cena((0, Z), (.30, arma), (.41, M.soma(arma, PO(0, -.03 * L, -.03 * L), PE('bE', 0, .14, .14))), (.53, vai, 'bate'), (.63, M.soma(vai, PO(0, -.03 * L, .02 * L), CB(5), OR(-8), AC(-2))), (.78, M.soma({**no, **PO(0, -.06 * L, .12 * L)}, CB(-3), PE('bE', .03, .14, .22), PE('bD', .03, 0, .28), OR(4))), (.89, M.soma({**no, **PO(0, -.04 * L, .03 * L)}, PE('bD', .02, .12, .10))), (1, Z))
d_, q_ = tombo(M, desce=.44); dano, queda = d_(Z), q_(Z)
def vitoria(t): h = abs(S(t, 1)); g = (1 - h) ** 2; e = S(t, 1); return M.soma({**no, 'salto': .22 * L * h, **PO(0, -.12 * L * g, 0), **P4(.02 * h, 0, 0, 16 * h)}, Q(-6 * h * e, 0, 4 * e), AC(4 * h - 3 * g), CB(-7 * h + 6 * g, 0, 7 * e), OR(20 * h - 5 * g), abana(t, 4, 24), BC(3 * h))
M.faz(dict(espera=3.4, andar=.95, ataque=1.15, dano=1., vitoria=1.2, queda=1.9), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: abaixa a frente para cumprimentar, com o vao livre, e balanca a cauda. reacao (alguem atravessando): firma as patas e ergue o arco ate a passagem ficar livre
re = M.soma({**PO(0, -.20 * L, -.14 * L)}, Q(15), {'peito': (4, 0, 0), 'bacia': (-9, 0, 0)}, {'@bE': (.12, 0, .44, 0, 1), '@bD': (.12, 0, .44, 0, 1)}, CB(-16, 0, 6), OR(8, None, 6), RB(-16), BC(3))
def rabo_f(t): k = float(s_((t - .34) / .12) * s_((.88 - t) / .14)); return abana(t, 9, 20 * k)
M.gesto('natural', 84, (9, M.soma({**PO(0, .03 * L, 0)}, CB(-4), OR(4))), (17, M.soma({**PO(0, -.03 * L, -.05 * L)}, CB(3), PE('bE', .05, .14, .20), OR(-2))), (26, M.soma({**PO(0, -.12 * L, -.09 * L)}, Q(8), PE('bE', .12, 0, .44), PE('bD', .06, .14, .22), CB(-6))), (38, re), (47, M.soma(re, CB(2, 5, 3))), (53, M.soma(re, CB(2, -4, -9))), (66, M.soma({**PO(0, -.10 * L, -.05 * L)}, Q(7), PE('bE', .06, .13, .20), PE('bD', .12, 0, .40), CB(-5))), (75, M.soma({**PO(0, -.03 * L, 0)}, PE('bD', .05, .12, .14), CB(1))), mais=rabo_f)
er = M.soma({**PO(0, .085 * L, 0)}, AC(5), {'@E': (.06, 0, -.03, 0, 1), '@D': (.06, 0, -.03, 0, 1), '@bE': (.05, 0, .03, 0, 1), '@bD': (.05, 0, .03, 0, 1)}, CB(6, -26, -7), OR(8, 14), RB(-14))
M.gesto('reacao', 42, (4, M.soma(CB(-4, -14, 0), OR(12)), 'bate'), (11, M.soma({**PO(0, -.07 * L, 0)}, AC(-3), CB(3, -22, -4), PE('bE', .05, .06, .03), PE('D', .06, .06, -.03))), (19, er), (28, M.soma(er, CB(0, 6, 2), OR(-3))), (36, M.soma({**PO(0, .01 * L, 0)}, AC(1), CB(1, -6, -1), PE('bE', .02, .05, .01), PE('D', .02, .05, -.01))))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_b(m, A, PL, 'portacao', 30, 152, 14, 18, 2, parte='corpo', iris=AMJ, volta='fbe6c3', z1=270)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p4(0., 1.2, 1.2, .9), folga=2))
