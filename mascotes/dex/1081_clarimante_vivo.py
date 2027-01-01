"""1081 Clarimante, jovem: elefante de tromba em S, orelhas de fole e dois diapasoes pendurados nas argolas. Entusiasmado: chama alto e escuta a volta. Nome da ficha e numero provisorio.
O volume mora em clarimante_corpo.py; cores em concha_vivo.py; movimento em tromba.py e carga.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from concha_vivo import *
from seda import em
import clarimante_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Clarimante', (2048, 1024), 26000, min_tri=300); OE = lambda s: tuple(V(*mc.OC) + mc.la * s)
for n_, pai, c, d in (('quadril', None, (0, 262, -20), 0), ('cabeca', 'quadril', (0, 214, 56), 0), ('orelha', 'cabeca', OE(4), 1), ('orelhb', 'orelha', OE(86), 1), ('garfo', 'cabeca', mc.ARG, 1), ('braco', 'quadril', (58, 246, 80), 1), ('antebraco', 'braco', (68, 306, 94), 1), ('mao', 'antebraco', (75, 368, 92), 1), ('coxa', 'quadril', (58, 246, -80), 1), ('canela', 'coxa', (68, 306, -84), 1), ('pe', 'canela', (75, 368, -86), 1), ('manta', 'quadril', (62, 214, -92), 1), ('rabo', 'quadril', (0, 228, -140), 0), ('rabo2', 'rabo', (0, 296, -168), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
ant = 'cabeca'; JT = [.03, .22, .38, .54, .70, .85]
for i, s in enumerate(JT): m.osso(f'tr{i}', ant, p(*em(A, 'tromba', s))); ant = f'tr{i}'
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .46; t.cor(AZ); t.cor(AZE, s | (Y > 306)); dorso = z < 24; q = 236 - .0040 * (z + 60) ** 2 + 20 * zig(z + 20, 84) - 14; c = dorso & (Y < q) & (Y > 170); duo(t, c, CM2, s); duo(t, c & (Y < q - 26), VM2, s); peito = (z > 40) & (Y > 232) & (Y < 296 - .9 * abs(b - 52)); duo(t, peito, CM2, s); k = (Y < 150) & (z < 118); f = 112 - .30 * b + .16 * (z - 80); duo(t, k & (Y < f + 9), VM2, s); duo(t, k & (Y < f), CM2, s); x = b - 28; t.cor(TT, (z > 112) & (abs(Y - 198 + .012 * (b - 14) ** 2) < 1.5) & (b > 14) & (b < 48)); return t.img
def pata_(z0, frente):
    def f(t):
        a, Y, z = P_(A, t); s = t.n @ SD > .42; t.cor(AZ); t.cor(AZE, s)
        if frente: x = (abs(a) - 72); w = z > z0 - 10; duo(t, w & (abs(Y - 306 - .62 * abs(x)) < 7) & (abs(x) < 44), CM2, s); duo(t, w & (los(x, Y, (0, 334), 27, 30) < 1), VM2, s); b = abs(a); duo(t, (Y < 268 - .5 * abs(z - z0)) & (Y > 200), CM2, s)
        dedos_(t, a, Y, z, (75, z0), 364, 398, 4, 88); return t.img
    return f
def leque_t(t): fr = t.v < A.rim['orelha']; r = np.where(fr, t.v / A.rim['orelha'], (1 - t.v) / (1 - A.rim['orelha'])); petalas(t, t.v > -1, r, t.u); t.cor(CME, abs(r - .95) < .007); return t.img
def placa_v(c0, c1_, borda=.26):
    def f(t): q = abs(np.sin(2 * np.pi * t.u)); s = t.n @ SD > .46; duo(t, t.v > -1, c0, s); duo(t, (t.v < .72) & (q < 1 - borda), c1_, s); return t.img
    return f
FO = {'tromba': u1('cabeca', azul_e, 1.4), 'bocal': u1('tr5', bocal_v, 1.3), 'orelha': (('orelha', 'orelhb', 'orelha'), (.24, .76), leque_t, 1.7), 'bolaa': u1('orelhb', bola_, 1.), 'bolab': u1('orelhb', bola_, 1.), 'argola': u1('garfo', ouro2_, 1.2), 'garfo': u1('garfo', marfim_, 1.2), 'patab': (('braco', 'antebraco', 'mao'), (.45, .84), pata_(92, True), 1.4), 'patat': (('coxa', 'canela', 'pe'), (.45, .84), pata_(-86, False), 1.3), 'rabo': (('rabo', 'rabo2'), (.62,), azul_e, 1.), 'seta': u1('rabo2', seta_v, 1.3), 'manta': u1('manta', placa_v(CM2, VM2), 1.2), 'gola': u1('quadril', placa_v(CM2, VM2), 1.3)}
PL = A.monta(m, mc.TRI, lambda *q: 'quadril', dict(corpo=(corpo_t, 1.7)), FO); s_ = suave_; veste(m, A, {'tromba': (['cabeca'] + [f'tr{i}' for i in range(6)], [0, .05, .22, .38, .54, .70, .85])})
def pele(a, Y, z): c = s_((232 - Y + .45 * (z - 70)) / 44) * s_((z + 20) / 60); return [1 - c, c]
pesap(m, A, PL, 'corpo', ('quadril', 'cabeca'), pele)
M = Elefante(m, molas={'orelhb': (2.5, .22, 13), 'garfo': (1.7, .14, 26), 'tr4': (3., .32, 11), 'tr5': (2.6, .28, 13), 'rabo2': (2.1, .22, 20), 'manta': (2.4, .3, 12)}); no = M.no; L = M.L; TR = M.curva
def olha_(t): f = lambda a, b: float(s_((t - a) / b)); u = f(.18, .08) - f(.44, .08); v = f(.54, .08) - f(.82, .09); return M.soma(CB(0, 12 * u - 10 * v, 3 * u - 3 * v), orelhas(4 * u + 9 * v, 9 * u + 4 * v), TR(-2 * u - 2 * v, -3 * u - 3 * v, 2 * u - 2 * v))
esp = lambda t: M.soma({**no, **PO(.010 * L * S(t, 1, .1), -.03 * L + .010 * L * S(t, 2), 0), **Q(.8 * S(t, 2, -.1), 0, .9 * S(t, 1, .1)), **CB(-1.2 * S(t, 2, -.2)), **orelhas(4.5 * S(t, 2, -.25)), **RB(3 * S(t, 2), 9 * S(t, 1, .2))}, M.sopro(t, 2.2, 1, 2.2, .08), olha_(t)); Z = esp(0)
def andar(t): return M.soma({**no, **M.marcha(t, .60, .20, .71, 2, 12, 12)}, M.peso(t, .028 * L, .038 * L, 2.2, 1.3, .71), PO(0, -.060 * L), CB(2.2 * S(t, 2, .12), 2.6 * S(t, 1, .2), 1.5 * S(t, 1, .1)), M.sopro(t, 3.4, 2, 4, .07), orelhas(7 * S(t, 2, -.10)), RB(4 * S(t, 2), 13 * S(t, 1, .05)))
arma = {**no, **PO(0, -.09 * L, -.20 * L), **Q(-5), **CB(-10), **TR(-9, -9), **orelhas(-18)}; vai = {**no, **PO(0, -.05 * L, .28 * L), **Q(6), **CB(10), **TR(17, 9), **orelhas(26), **PE('bE', .05, 0, .40), **PE('bD', .05, 0, .34), **RB(-16)}
ataque = cena((0, Z), (.30, arma), (.40, {**arma, **PO(0, -.11 * L, -.23 * L), **CB(-13), **TR(-11, -11), **PE('bE', .05, .12, .12)}), (.52, vai, 'bate'), (.62, {**vai, **PO(0, -.055 * L, .30 * L), **CB(13), **TR(14, 14), **orelhas(18)}), (.76, {**no, **PO(0, -.05 * L, .13 * L), **Q(-2), **CB(-3), **TR(-2, -4), **PE('bE', .05, .14, .24), **PE('bD', .05, 0, .30), **orelhas(-8)}), (.88, {**no, **PO(0, -.04 * L, .03 * L), **PE('bD', .03, .12, .12)}), (1, Z))
d_, q_ = quatro_patas(M, TR, None); dano, queda = d_(Z), q_(Z)
def vitoria(t): h = abs(np.sin(2 * np.pi * t)); g = (1 - h) ** 2; e = S(t, 1); return M.soma({**no, 'salto': .20 * L * h, **PO(0, -.11 * L * g, 0), **P4(.02 * h, 0, 0, 14 * h)}, Q(-5 * h * abs(e), 0, 4 * e), CB(-9 * h + 5 * g, 0, 6 * e), TR(-4 * h + 4 * g, -7 * h + 6 * g), orelhas(20 * h - 12 * g), RB(-14 * h, 14 * e))
M.faz(dict(espera=3.4, andar=1.10, ataque=1.2, dano=1.05, vitoria=1.4, queda=2.), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: fecha os foles, abre os dois soprando um chamado longo, e fica quieto para ouvir a volta. reacao (chamado fraco): concha de um lado e tromba baixa
def sopra(t): k = float(s_((t - .24) / .06) * s_((.52 - t) / .08)); return {o: (3.2 * k * np.sin(2 * np.pi * (9 * t - .10 * i)), 0, 0) for i, o in enumerate(M.tr)}
M.gesto('natural', 96, (10, {**PO(0, -.06 * L, -.08 * L), **Q(-2), **CB(8), **TR(9, 9), **orelhas(-20)}), (19, {**PO(0, -.08 * L, -.12 * L), **Q(-3), **CB(9), **TR(11, 10), **orelhas(-26)}), (27, {**PO(0, -.01 * L, .06 * L), **Q(-3), **CB(-13), **TR(-9, -7), **orelhas(26)}), (46, {**PO(0, -.02 * L, .08 * L), **Q(-3), **CB(-14), **TR(-9, -8), **orelhas(29)}), (54, {**PO(0, -.04 * L, .05 * L), **CB(-1, 9, 4), **TR(3, 5), **orelhas(34)}), (62, {**PO(0, -.04 * L, .05 * L), **CB(-1, 11, 5), **TR(3, 5), **orelhas(35)}), (78, {**CB(0, -4, -1), **orelhas(16, 22), **TR(1, 2)}), mais=sopra)
ou = {**PO(.02 * L, -.09 * L, .10 * L), **Q(3, 0, 1), **CB(9, 15, 9), **TR(22, 15, 3), **orelhas(40, -10), **PE('bE', .03, 0, .24)}
M.gesto('reacao', 48, (4, {**CB(-6, 10, 0), **orelhas(20, 4), **TR(-3, -4)}, 'bate'), (12, {**ou, **PE('bE', .03, .14, .14), **PO(0, -.04 * L, .05 * L), **CB(2, 13, 5), **TR(10, 8, 2)}), (22, ou), (30, {**ou, **CB(9, 17, 11), **TR(22, 17, 4)}), (40, {**CB(2, 4, 2), **orelhas(10, 0), **TR(5, 4), **PO(0, -.02 * L, .03 * L), **PE('bE', .02, .10, .10)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_s(m, A, PL, 'clarimante', 45, 146, 19, 14, 2, volta='8397c6', iris=((96, 74, 60), (58, 40, 40), (16, 10, 14)), grosso=.05, z1=200)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_s(1.15), folga=2))
