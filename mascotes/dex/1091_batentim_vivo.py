"""1091 Batentim, bebe: filhote de cao deitado como batente de porta, com argola na testa. Esperancoso. Nome da ficha e numero provisorio.
O volume mora em batentim_corpo.py; cores em portao_vivo.py; movimento em portal.py e carga.py (engatinha com a barriga baixa)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from portao_vivo import *
import batentim_corpo as mc
A = mc.A; A_[0] = A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Batentim', (1024, 1024), 17000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 300, -30), 0), ('cabeca', 'quadril', (0, 278, 80), 0), ('queixo', 'cabeca', (0, 262, 140), 0), ('orelha', 'cabeca', (92, 158, 84), 1), ('orelhb', 'orelha', (148, 252, 74), 1), ('argola', 'quadril', (0, 104, 86), 0), ('braco', 'quadril', (72, 268, 96), 1), ('antebraco', 'braco', (84, 318, 92), 1), ('mao', 'antebraco', (91, 356, 128), 1), ('coxa', 'quadril', (104, 268, -84), 1), ('canela', 'coxa', (120, 316, -66), 1), ('pe', 'canela', (131, 356, -96), 1), ('rabo', 'quadril', (0, 320, -160), 0), ('rabo2', 'rabo', (0, 280, -228), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .46; cab = np.hypot(b / 116, (Y - 245) / 110) < 1; cab &= z > 58 - .1 * abs(Y - 245)
    topo, baixo = np.interp(z, (-170, -60, 40, 105), (205, 172, 142, 128)), np.interp(z, (-170, -125, 0, 60, 115), (262, 276, 216, 186, 156)); duo(t, t.v > -9, TC, s); duo(t, ~cab & (Y < baixo), WC, s); duo(t, ~cab & (Y < topo), CC, s)
    duo(t, cab, CC, (Y > 318 + .0012 * b * b) | (t.n[..., 1] < -.75)); duo(t, cab & (Y < 262 - .10 * (z - 60)) & (b > 58 + .0016 * (Y - 200) ** 2 + 30 * (Y < 172) * 0), TC, s & (b > 98)); duo(t, cab & (Y < 176) & (b > 14) & (b < 60) & (Y > 146 + .006 * (b - 36) ** 2), TC, b < 0)
    t.cor(TT, cab & (z > 120) & (abs(np.hypot((b - 48) / 1.25, Y - 186) - 14) < 1.3) & (Y < 178)); boca_p(t, b, Y, (z > 120) & cab, mc.BO, 7., None, (3., .8)); t.cor(TT, cab & (z > 120) & (b > 38) & (b < 50) & (abs(Y - 256 + .35 * (b - 38)) < 1.6)); return t.img
def pata_t(c): 
    def f(t): a, Y, z = P_(A, t); duo(t, t.v > -1, CC, (t.n @ SD > .55) | (Y > 383)); dedos_c(t, a, Y, z, c, 50, 350, 386); return t.img
    return f
FO = {'lingua': u1('queixo', liso(LX, LXE, -.35), 1.), 'nariz': u1('cabeca', nariz_t, 1.6), 'orelha': (('orelha', 'orelhb'), (.45,), tom(MC, .52), 1.1), 'patab': (('braco', 'antebraco', 'mao'), (.10, .34), pata_t((92, 158)), 1.3), 'patat': (('coxa', 'canela', 'pe'), (.10, .34), pata_t((132, -78)), 1.3), 'rabo': (('rabo', 'rabo2'), (.55,), tom(TC, .40), 1.), 'bola': u1('quadril', bola_t(RB2), 1.2), 'bolb': u1('cabeca', bola_t(RB2), 1.2), 'tira': u1('quadril', tom(RB2, .5), 1.2), 'elo': u1('argola', tom(RB2, .4), 1.2), 'argola': u1('argola', tom(OU_, .35), 1.4)}
PL = A.monta(m, mc.TRI, lambda *q: 'quadril', dict(corpo=(corpo_t, 1.8)), FO); s_ = suave_; lb_ = labio(262, 318, 42, 128, 16.)
def pele(a, Y, z): c = s_((z - 56) / 40) * s_((116 - abs(a)) / 16 + .5) * s_((356 - Y) / 30); q = lb_(a, Y, z); return [c * (1 - q), c * q]
pesap(m, A, PL, 'corpo', ('quadril', 'cabeca', 'queixo'), pele)
M = Portal(m, est=0., piso=.004, roca=('orelh', 'rabo'), leve=('orelh', 'argola', 'queixo', 'rabo'), molas={'orelhb': (2.4, .24, 14), 'argola': (2.6, .16, 26), 'rabo2': (2.8, .24, 18)}); no = M.no; L = M.L; AR = lambda g=0, l=0: {'argola': (g, 0, l)}
esp = lambda t: M.soma({**no, **PO(0, -.02 * L + .030 * L * S(t, 2), 0)}, Q(.7 * S(t, 2, -.05)), CB(-1.8 * S(t, 2, -.14), 5 * S(t, 1, .1), 2.5 * S(t, 1, .02)), OR(2.5 * S(t, 2, -.2)), abana(t, 6, 13 * (.55 + .45 * S(t, 1, -.2))), BC(1.5 * S(t, 2, -.1))); Z = esp(0)
def andar(t): return M.soma({**no, **M.marcha(t, .95, .34, .66, 2, 10, 10)}, M.peso(t, .06 * L, .05 * L, 3., 1.6, .66), Q(0, 3.5 * S(t, 1, .05), 0), PO(0, .13 * L), CB(-2 + 2.6 * S(t, 2, .1), -4 * S(t, 1, .0), 2.2 * S(t, 1, .1)), OR(4 + 5 * S(t, 2, -.1)), abana(t, 3, 16), BC(1.5 * S(t, 2)))
arma = M.soma({**no, **PO(0, -.10 * L, -.42 * L)}, Q(-4), CB(10), OR(-6, None, -8), abana(0, 1, 0), BC(-14)); vai = M.soma({**no, **PO(0, .06 * L, .62 * L)}, Q(6), CB(-9), OR(22, None, 14), AR(-26), PE('bE', .05, 0, .60), PE('bD', .05, 0, .52), RB(-14), BC(7))
ataque = cena((0, Z), (.30, arma), (.41, M.soma(arma, PO(0, -.03 * L, -.06 * L), PE('bE', 0, .20, .20))), (.53, vai, 'bate'), (.64, M.soma(vai, PO(0, -.05 * L, .03 * L), CB(5), OR(-8), AR(14))), (.79, M.soma({**no, **PO(0, -.02 * L, .28 * L)}, CB(-3), PE('bE', .03, .20, .30), PE('bD', .03, 0, .40))), (.90, M.soma({**no, **PO(0, 0, .06 * L)}, PE('bD', .02, .16, .16))), (1, Z))
d_, q_ = tombo(M, desce=.14); dano, queda = d_(Z), q_(Z)
def vitoria(t): h = abs(S(t, 1)); g = (1 - h) ** 2; e = S(t, 1); return M.soma({**no, 'salto': .34 * L * h, **PO(0, -.08 * L * g, 0), **P4(.02 * h, 0, 0, 14 * h)}, Q(-5 * h, 0, 6 * e), CB(-6 * h + 5 * g, 0, 7 * e), OR(18 * h - 6 * g, None, 4 * h), AR(-14 * h + 8 * g), abana(t, 4, 24), BC(3 * h))
M.faz(dict(espera=3.4, andar=.92, ataque=1.1, dano=1., vitoria=1.2, queda=1.8), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: finge dormir com a cabeca no chao, levanta as patas ate o focinho e espia entre elas. reacao (chave girando): ergue as orelhas e puxa o queixo para tras
dorme = M.soma({**PO(0, -.10 * L, 0)}, CB(13, 0, 5), OR(-3, None, 5), BC(-26)); es = M.soma({**PO(0, .02 * L, -.10 * L)}, CB(7, 0, -5), OR(9, 16, 4), {'@bE': (-.30, .62, .62, 0, 1), '@bD': (-.30, .62, .62, 0, 1)}, BC(-12)); ab = M.soma(es, {'@bE': (.26, 0, 0, 0, 1), '@bD': (.26, 0, 0, 0, 1)}, CB(-6, 0, 8), OR(8, 2))
M.gesto('natural', 72, (8, M.soma(dorme, CB(-5))), (14, dorme), (24, M.soma(dorme, CB(1))), (33, es), (40, ab), (46, M.soma(ab, CB(-1, 3, 1))), (56, M.soma({**PO(0, 0, 0)}, CB(-4), OR(6), {'@bE': (.05, .30, .30, 0, 1), '@bD': (.05, .16, .20, 0, 1)})), (64, M.soma(CB(1), OR(-2))))
M.gesto('reacao', 36, (4, M.soma(CB(-4, 6, 0), OR(16, None, 6)), 'bate'), (10, M.soma({**PO(0, .03 * L, -.18 * L)}, CB(-9, 10, 6), OR(32, None, 10), BC(-20))), (16, M.soma({**PO(0, .04 * L, -.24 * L)}, CB(-10, 12, 8), OR(36, None, 12), BC(-24))), (24, M.soma({**PO(0, .03 * L, -.20 * L)}, CB(-8, 12, 9), OR(31, 34, 10), BC(-18))), (31, M.soma(CB(1, 4, 2), OR(6), BC(-4))))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_b(m, A, PL, 'batentim', 58, 214, 29, 34, 0, parte='corpo', iris=AMC, volta='fbe6c3', z1=280)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p4(0., 1.2, 1.2, .9), folga=2))
