"""1079 Sussurim, bebe: elefantinho sentado de tromba erguida que chama baixinho e espera resposta. Comunicativo. Nome da ficha e numero provisorio; nao e o morcego 196.
O volume mora em sussurim_corpo.py; cores em concha_vivo.py; movimento em tromba.py (anda sentado: as maos seguram enquanto o bumbum pula, depois trocam)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from concha_vivo import *
from seda import em
import sussurim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Sussurim', (1024, 1024), 16000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 424, -44), 0), ('peito', 'quadril', (0, 372, -40), 0), ('cabeca', 'peito', (0, 296, -34), 0), ('queixo', 'cabeca', (0, 232, 50), 0), ('orelha', 'cabeca', (96, 178, -6), 1), ('orelhb', 'orelha', (150, 168, -68), 1), ('braco', 'peito', (66, 322, 4), 1), ('mao', 'braco', (54, 414, 44), 1), ('rabo', 'quadril', (0, 402, -140), 0), ('rabo2', 'rabo', (0, 352, -196), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
ant = 'cabeca'; JT = [0, .30, .55, .78]
for i, s in enumerate(JT): m.osso(f'tr{i}', ant, p(*em(A, 'tromba', s))); ant = f'tr{i}'
def manta(t, a, Y, z, s): b = abs(a); m_ = (Y < 316 - 10 * (z < -60)) & (Y > 270) | (z > -10) & (Y < 364 - .95 * b) & (Y > 270); duo(t, m_, VM2, s); d = (los(b, Y, (66, 338), 33, 31) < 1) & (z > -40); duo(t, d, CM2, s); return m_ | d
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .46; t.cor(AZ); t.cor(AZE, s); manta(t, a, Y, z, s & (Y > 290)); c = (z > 40) & (np.hypot(b / 82, (Y - 252) / 42) < 1) & (Y > 206); duo(t, c, CM2, Y > 283); q = 152 - .58 * b; duo(t, Y < q, VM2, s); duo(t, Y < q - 8, CM2, s); boca_p(t, b, Y, z > 40, mc.BO, 1., z < 112, (3.2, .8)); return t.img
def pata_t(t): a, Y, z = P_(A, t); s = t.n @ SD > .42; t.cor(AZ); t.cor(AZE, s); manta(t, a, Y, z, s); dedos_(t, a, Y, z, (53, 46), 396, 436, 2, 66); return t.img
def dentro(t, m_, r, u): duo(t, m_, VM2, r > 2); sombra_o(t, m_ & (r < .74), r, u, .58, .44)
FO = {'lingua': u1('queixo', liso(LX, LXE, -.35), 1.), 'tromba': u1('cabeca', azul_e, 1.4), 'bocal': u1('tr3', bocal_v, 1.3), 'orelha': (('orelha', 'orelhb', 'orelha'), (.30, .70), orelha_t(A, 'orelha', dentro, .74), 1.5), 'bola': u1('orelhb', bola_, 1.), 'pata': (('braco', 'mao'), (.62,), pata_t, 1.4), 'rabo': (('rabo', 'rabo2'), (.62,), azul_e, 1.), 'seta': u1('rabo2', seta_v, 1.3)}
PL = A.monta(m, mc.TRI, lambda *q: 'quadril', dict(corpo=(corpo_t, 1.8)), FO); s_ = suave_; lb_ = labio(214, 264, 18, 66, 22.); veste(m, A, {'tromba': (['cabeca', 'tr0', 'tr1', 'tr2', 'tr3'], [0, .10, .30, .55, .78])})
def pele(a, Y, z): c = s_((318 - Y) / 40); q = lb_(a, Y, z); u = s_((404 - Y) / 60) * (1 - c); return [u, c * (1 - q), c * q]
pesap(m, A, PL, 'corpo', ('quadril', 'peito', 'cabeca', 'queixo'), pele)
M = Elefante(m, pernas={'bE': ('braco_E', [], 'mao_E', []), 'bD': ('braco_D', [], 'mao_D', [])}, molas={'orelhb': (3.2, .26, 14), 'tr2': (3.4, .3, 12), 'tr3': (3., .26, 14), 'rabo2': (2.8, .24, 18)}); no = M.no; TR = M.curva
PT = lambda x=0, y=0, z=0: {'peito': (x, y, z)}; MA = lambda y=0, z=0, y2=None, z2=None: {'@bE': (0, y, z, 0, 1), '@bD': (0, y if y2 is None else y2, z if z2 is None else z2, 0, 1)}
def escuta(t): f = lambda a, b: float(s_((t - a) / b)); u = f(.18, .07) - f(.46, .08); v = f(.54, .07) - f(.84, .08); return M.soma(CB(0, 11 * u - 11 * v, 5 * u - 5 * v), orelhas(12 * u - 4 * v, 12 * v - 4 * u))
esp = lambda t: M.soma({**no, **PO(0, .0025 * S(t, 1, -.1), 0), **PT(-1.2 * S(t, 1), 0, 0), **CB(-1.4 * S(t, 1, -.12), 0, 0), **BC(2 * S(t, 1)), **RB(4 * S(t, 1, -.2), 9 * S(t, 2, .1)), **orelhas(3 * S(t, 1, -.2))}, M.sopro(t, 2.2, 1, 1.5), escuta(t)); Z = esp(0)
def andar(t):
    y1, z1 = pisada(t, .052, .030, .58); y2, z2 = pisada(t + .47, .052, .024, .60); y3, z3 = pisada(t + .53, .052, .024, .60); g = (z1 - (z2 + z3) / 2) / .052; h = y1 / .030; return {**no, **PO(0, y1, z1), **MA(y2, z2 + .012, y3, z3 + .012), **PT(4 * g - 4 * h, 0, 0), **CB(-3 * g + 5 * h, 2 * S(t, 1), 3 * S(t, 1, .2)), **M.sopro(t, 5, 1, 0), **orelhas(9 * S(t, 1, -.18) - 3), **RB(-14 * h, 0), **BC(-4)}
arma = {**no, **PO(0, .002, -.030), **PT(-9), **CB(-12), **TR(-9, -10), **orelhas(-20), **BC(-14), **RB(12)}; vai = {**no, **PO(0, .030, .075), **PT(13), **CB(4), **TR(17, 9), **orelhas(30), **BC(12), **RB(-20), **MA(0, .02)}
ataque = cena((0, Z), (.32, arma), (.42, {**arma, **PO(0, .001, -.036), **CB(-15), **orelhas(-24)}), (.53, vai, 'bate'), (.64, {**vai, **PO(0, 0, .080), **PT(9), **CB(8), **orelhas(20)}, 'cai'), (.80, {**no, **PO(0, .010, .03), **PT(-3), **CB(-3), **TR(-4, -5), **orelhas(-6)}), (1, Z))
bate = {**no, **PO(-.006, .016, -.045), **PT(-10, 5, 6), **CB(-13, 9, 8), **TR(-8, -6, 8), **orelhas(26, 20), **BC(8), **MA(.012, -.02), **RB(-16)}
dano = cena((0, Z), (.16, bate, 'bate'), (.38, {**no, **PO(0, 0, -.050), **PT(8, -3, -4), **CB(11, -7, -6), **TR(12, 12, -6), **orelhas(-18), **BC(-10), **MA(0, -.03)}, 'cai'), (.62, {**no, **PO(0, .006, -.02), **PT(-2, 0, 2), **CB(-3, 3, 2), **orelhas(5), **MA(.008, -.012)}), (.82, {**no, **PT(1), **CB(1)}), (1, Z))
def vitoria(t): h = abs(S(t, 1)); g = (1 - h) ** 2; e = S(t, 1); return M.soma({**no, 'salto': .075 * h, **MA(.05 * h, .03 * h), **PT(-6 * h + 6 * g, 0, 4 * e), **CB(-6 * h + 5 * g, 0, 7 * e), **orelhas(24 * h - 12 * g), **BC(4 * h), **RB(-10 * h, 14 * S(t, 2))}, TR(-6 * h + 5 * g, -9 * h + 6 * g))
fim = {**no, **PT(17, 0, 7), **CB(18, 8, 13), **TR(30, 26, 4), **orelhas(-22, -16, tomba=-8), **BC(-16), **MA(0, .035), **RB(16)}
queda = cena((0, Z), (.12, bate, 'bate'), (.30, {**no, **PO(0, 0, -.02), **PT(6, 0, -6), **CB(8, 0, -8), **TR(6, 8), **orelhas(-10)}), (.45, {**no, **PT(4, 0, 6), **CB(-4, 0, 8), **TR(-4, -4), **orelhas(8), **MA(0, .015)}), (.62, {**fim, **PT(20, 0, 8), **CB(23, 6, 12), **orelhas(-30, -24)}, 'cai'), (.71, {**fim, **PT(14, 0, 6), **CB(12, 8, 11), **TR(22, 18, 4)}, 'bate'), (.82, fim, 'cai'), (1, fim))
M.faz(dict(espera=3.2, andar=.95, ataque=1.15, dano=1., vitoria=1.2, queda=1.9), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: ergue a trombinha, chama baixinho e espera de orelhas abertas. reacao (resposta distante): vira uma orelha de cada vez e inclina a cabeca
M.gesto('natural', 72, (8, {**PT(4), **CB(7), **TR(12, 12), **orelhas(-12), **BC(-12)}), (14, {**PT(5), **CB(9), **TR(14, 14), **orelhas(-14), **BC(-14)}), (22, {**PT(-7), **CB(-11), **TR(-9, -13), **orelhas(8), **BC(8)}), (27, {**PT(-6), **CB(-9), **TR(-7, -9), **orelhas(8), **BC(1)}), (32, {**PT(-8), **CB(-12), **TR(-10, -15), **orelhas(12), **BC(8)}), (40, {**PT(-3), **CB(-4, 0, 7), **TR(-5, -6), **orelhas(34), **BC(-15)}), (46, {**PT(-3), **CB(-4, 0, 8), **TR(-5, -6), **orelhas(35), **BC(-15)}), (60, {**PT(-1), **CB(0, 0, 3), **orelhas(12), **BC(-5)}))
M.gesto('reacao', 36, (4, {**PT(-2), **CB(-4, 10, 0), **orelhas(26, -4), **BC(-10)}, 'bate'), (9, {**CB(-3, 15, 5), **orelhas(34, -8), **TR(4, 8, 4), **BC(-14)}), (16, {**PT(2), **CB(2, 16, 14), **orelhas(10, 36), **TR(6, 12, 5), **BC(-14)}), (22, {**PT(2), **CB(2, 15, 13), **orelhas(16, 34), **TR(6, 12, 5), **BC(-12)}), (30, {**CB(0, 5, 4), **orelhas(6, 12), **BC(-4)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_s(m, A, PL, 'sussurim', 66, 192, 33, 32, 3, volta='8397c6', iris=((96, 74, 60), (58, 40, 40), (16, 10, 14)), grosso=.05, z1=200)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_s(1.1), folga=2))
