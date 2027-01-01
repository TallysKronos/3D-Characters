"""1080 Ecofante, crianca: elefante de orelhas de sino. Sociavel: responde a tudo com um badalar de orelha. Nome da ficha e numero provisorio.
O volume mora em ecofante_corpo.py; cores em concha_vivo.py; movimento em tromba.py e carga.py (sequencia lateral de elefante)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from concha_vivo import *
from seda import em
import ecofante_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Ecofante', (1024, 1024), 22000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 330, -20), 0), ('cabeca', 'quadril', (0, 268, 44), 0), ('queixo', 'cabeca', (0, 250, 96), 0), ('orelha', 'cabeca', (84, 176, 30), 1), ('orelhb', 'orelha', (150, 170, 6), 1), ('braco', 'quadril', (68, 324, 80), 1), ('antebraco', 'braco', (75, 370, 94), 1), ('mao', 'antebraco', (79, 422, 93), 1), ('coxa', 'quadril', (68, 324, -84), 1), ('canela', 'coxa', (75, 370, -84), 1), ('pe', 'canela', (79, 422, -88), 1), ('rabo', 'quadril', (0, 346, -152), 0), ('rabo2', 'rabo', (0, 350, -206), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
ant = 'cabeca'; JT = [0, .22, .42, .60, .80]
for i, s in enumerate(JT): m.osso(f'tr{i}', ant, p(*em(A, 'tromba', s))); ant = f'tr{i}'
def manta(t, a, Y, z, s):
    b = abs(a); f = z > 20; m_ = ~f & (Y < 306 + 16 * zig(z + 20, 90)) | f & (Y < 338 - .55 * abs(b - 30)); m_ &= Y > 262; duo(t, m_, VM2, s); d = (z > 62) & (los(b, Y, (68, 330), 42, 44) < 1); duo(t, d, CM2, s); e = (z < -70) & (los(z, Y, (-112, 318), 26, 40) < 1) & (b > 50); duo(t, e, CM2, s)
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .46; t.cor(AZ); t.cor(AZE, s); c = (Y > 368) & (b < 74); duo(t, c, CM2, s); corpo = (Y > 296) | (z < 6); manta(t, a, np.where(corpo, Y, 0), z, s); c = (z > 66) & (np.hypot(b / 84, (Y - 262) / 44) < 1) & (Y > 214); duo(t, c, CM2, Y > 296); q = 160 - 2.0 * b; k = Y < 176; duo(t, k & (Y < q + 16), VM2, s); duo(t, k & (Y < q), CM2, s); boca_p(t, b, Y, z > 84, mc.BO, 8., z < 146, (3.2, .8)); return t.img
def pata_(z0, frente):
    def f(t): a, Y, z = P_(A, t); s = t.n @ SD > .42; t.cor(AZ); t.cor(AZE, s); (manta(t, a, Y, z, s) if frente else None); dedos_(t, a, Y, z, (79, z0), 408, 449, 3, 88); return t.img
    return f
def dentro(t, m_, r, u): duo(t, m_, VM2, r > 2); t.cor(VMF, m_ & ((r < .55) | (t.n[..., 1] < -.12)))
def sino_(t): a, Y, z = P_(A, t); b = t.n @ SD > .50; r = Y > 186 + 10 * np.sin((abs(a) - 180) / 30); t.cor(CM); t.cor(CME, b); duo(t, r, VM2, b); return t.img
FO = {'lingua': u1('queixo', liso(LX, LXE, -.35), 1.), 'tromba': u1('cabeca', azul_e, 1.4), 'bocal': u1('tr4', bocal_v, 1.3), 'orelha': (('orelha', 'orelhb', 'orelha'), (.24, .74), orelha_t(A, 'orelha', dentro, .78, None, sino_), 1.6), 'bola': u1('orelhb', bola_, 1.), 'pata' + 'b': (('braco', 'antebraco', 'mao'), (.45, .84), pata_(93, True), 1.3), 'patat': (('coxa', 'canela', 'pe'), (.45, .84), pata_(-87, False), 1.3), 'rabo': (('rabo', 'rabo2'), (.62,), azul_e, 1.), 'seta': u1('rabo2', seta_v, 1.3)}
PL = A.monta(m, mc.TRI, lambda *q: 'quadril', dict(corpo=(corpo_t, 1.8)), FO); s_ = suave_; lb_ = labio(240, 282, 42, 118, 24.); veste(m, A, {'tromba': (['cabeca', 'tr0', 'tr1', 'tr2', 'tr3', 'tr4'], [0, .08, .22, .42, .60, .80])})
def pele(a, Y, z): c = s_((312 - Y + .30 * (z - 60)) / 44) * s_((z + 40) / 60); q = lb_(a, Y, z); return [c * (1 - q), c * q]
pesap(m, A, PL, 'corpo', ('quadril', 'cabeca', 'queixo'), pele)
M = Elefante(m, molas={'orelhb': (2.8, .22, 15), 'tr3': (3., .3, 12), 'tr4': (2.7, .26, 14), 'rabo2': (2.4, .22, 20)}); no = M.no; L = M.L; TR = M.curva
def olha_(t): f = lambda a, b: float(s_((t - a) / b)); u = f(.16, .08) - f(.50, .09); v = f(.58, .06) - f(.70, .10); return M.soma(CB(-3 * u, 14 * u, 4 * u), orelhas(14 * v, 5 * v), TR(-2 * u, -4 * u, 3 * u))
esp = lambda t: M.soma({**no, **PO(.010 * L * S(t, 1, .1), -.03 * L + .012 * L * S(t, 2), 0), **Q(.8 * S(t, 2, -.1), 0, 1. * S(t, 1, .1)), **CB(-1.3 * S(t, 2, -.2)), **orelhas(5 * S(t, 2, -.25)), **RB(3 * S(t, 2), 10 * S(t, 1, .2)), **BC(1.5 * S(t, 2, -.2))}, M.sopro(t, 2.4, 1, 2.5), olha_(t)); Z = esp(0)
def andar(t): return M.soma({**no, **M.marcha(t, .62, .22, .70, 2, 12, 12)}, M.peso(t, .030 * L, .040 * L, 2.4, 1.4, .70), PO(0, -.055 * L), CB(2.4 * S(t, 2, .12), 3 * S(t, 1, .2), 1.6 * S(t, 1, .1)), M.sopro(t, 5, 2, 5), orelhas(8 * S(t, 2, -.10)), RB(5 * S(t, 2), 14 * S(t, 1, .05)))
arma = {**no, **PO(0, -.10 * L, -.20 * L), **Q(-4), **CB(-12), **TR(-12, -12), **orelhas(-16), **BC(-14)}; vai = {**no, **PO(0, -.04 * L, .28 * L), **Q(5), **CB(9), **TR(15, 6), **orelhas(26), **BC(9), **PE('bE', .05, 0, .40), **PE('bD', .05, 0, .34), **RB(-16)}
ataque = cena((0, Z), (.30, arma), (.40, {**arma, **PO(0, -.12 * L, -.23 * L), **CB(-15), **PE('bE', .05, .12, .12)}), (.52, vai, 'bate'), (.62, {**vai, **PO(0, -.05 * L, .30 * L), **CB(13), **orelhas(18)}), (.76, {**no, **PO(0, -.05 * L, .13 * L), **Q(-2), **CB(-3), **TR(-3, -5), **PE('bE', .05, .14, .24), **PE('bD', .05, 0, .30), **orelhas(-8)}), (.88, {**no, **PO(0, -.04 * L, .03 * L), **PE('bD', .03, .12, .12)}), (1, Z))
d_, q_ = quatro_patas(M, TR, None); dano, queda = d_(Z), q_(Z)
def vitoria(t): h = abs(np.sin(2 * np.pi * t)); g = (1 - h) ** 2; e = S(t, 1); return M.soma({**no, 'salto': .24 * L * h, **PO(0, -.11 * L * g, 0), **P4(.02 * h, 0, 0, 16 * h)}, Q(-5 * h * abs(e), 0, 5 * e), CB(-9 * h + 5 * g, 0, 7 * e), TR(-6 * h + 5 * g, -9 * h + 7 * g), orelhas(22 * h - 12 * g), RB(-14 * h, 14 * e))
M.faz(dict(espera=3.2, andar=1.05, ataque=1.15, dano=1., vitoria=1.3, queda=1.9), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: badala uma orelha de cada vez e a tromba marca o compasso. reacao (passos conhecidos): abre as orelhas e oferece a ponta da tromba
def badala(t): k = float(s_((t - .16) / .12) * s_((.84 - t) / .16)); w = 4 * (t - .16) / .68; return M.soma(orelhas(20 * k * S(w), -20 * k * S(w)), {o: (7 * k * S(w, 2, -.07 * i), 7 * k * S(w, 1, -.07 * i), 0) for i, o in enumerate(M.tr)}, CB(3 * k * S(w, 2, .1), 0, 6 * k * S(w)), Q(0, 0, 2 * k * S(w, 1, .1)), PO(.03 * L * k * S(w), 0, 0))
M.gesto('natural', 84, (10, {**CB(5), **orelhas(-8), **PO(0, -.03 * L)}), (17, {**CB(-5), **PO(0, -.02 * L)}), (47, CB(-6)), (53, CB(-6)), (74, {**CB(2)}), mais=badala)
of = {**PO(0, -.04 * L, .10 * L), **Q(2), **CB(-3, 7, 3), **TR(5, -16, 2), **orelhas(28), **BC(5), **PE('bE', .03, 0, .24)}
M.gesto('reacao', 42, (4, {**CB(-9, 8, 0), **TR(-6, -4), **orelhas(18), **BC(-8)}, 'bate'), (10, {**of, **PE('bE', .03, .14, .14), **PO(0, -.03 * L, .05 * L), **TR(8, 4)}), (19, of), (26, {**of, **TR(6, -10, 4), **CB(-3, 7, 6)}), (34, {**CB(-1, 2, 1), **orelhas(8), **TR(1, -3), **PO(0, -.01 * L, .03 * L), **PE('bE', .02, .10, .10)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_s(m, A, PL, 'ecofante', 55, 196, 25, 27, 2, volta='8397c6', iris=((96, 74, 60), (58, 40, 40), (16, 10, 14)), grosso=.055, z1=260)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_s(1.1), folga=2))
