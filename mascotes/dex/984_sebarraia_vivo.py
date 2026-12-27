"""984 Sebarraia, adulta: manta que surfa a onda de tinta; asas de capa amarela manchada que derretem em pingos, caudas liquidas, aneis de fio rosa e cabeca em ponta de lanca com olho em fenda, sem boca. Numero provisorio.
O volume mora em sebarraia_corpo.py; cores, olho e gestos da familia em manta_vivo.py. A onda do desenho e efeito do jogo e nao esta na malha."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from manta_vivo import *
import sebarraia_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); z, zt, zb = mc.z, mc.zt, mc.zb; e_ = lambda f, a, Y: (a, Y, f(a, Y))
m = Mascote('Sebarraia', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 262, -10), 0), ('cabeca', 'quadril', (0, 262, 30), 0), ('asa', 'quadril', e_(z, 34, 250), 1), ('ponta', 'asa', e_(z, 150, 130), 1), ('leme', 'quadril', e_(zb, 34, 292), 1), ('lemep', 'leme', e_(zb, 150, 332), 1), ('fitaa', 'quadril', (16, 226, 36), 1), ('fitab1', 'quadril', (24, 226, 30), 1), ('fitab2', 'asa', (200, 142, -170), 1), ('fitac', 'asa', (168, 178, -150), 1), ('fitad', 'quadril', (30, 290, 20), 1), ('fitae', 'quadril', (20, 306, 60), 1), ('fitap', 'ponta', e_(zt, 295, 136), 1), ('fitaq', 'ponta', e_(zt, 233, 246), 1), ('fitar', 'lemep', e_(zb, 253, 416), 1), ('fitas', 'lemep', e_(zb, 165, 366), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
MA = [(.36, .38, .026, .13), (.44, .60, .020, .08), (.50, .30, .030, .12), (.57, .55, .020, .09), (.64, .36, .024, .10)]
def capa_(t):
    w = 1 - abs(2 * t.u - 1); f = t.u < .5; q = I(t.v, [0, .14, .30, .50, .75, 1], [.98, .50, .10, .08, .16, .05]) + .15 * serra(t.v * 9); t.cor(RX); t.cor(RXE, ~f); t.cor(AM, (w > q) & (f | (t.v > .60)))
    for i, (v0, w0, a, b) in enumerate(MA): x = (t.v - v0 + .07 * (w - w0)) / a; y = (w - w0) / b; t.cor(RX, f & (np.hypot(x, y) < 1 + .22 * np.sin(3 * np.arctan2(y, x) + i)))
    t.cor(LL, (w < .06) & f); t.cor(AME, f & (w > .955)); return t.img
def gan_(t): w = 1 - abs(2 * t.u - 1); t.cor(RX); t.cor(RXE, t.u > .5); t.cor(AM, (w > .62) & (t.v < .8)); t.cor(LL, w < .10); return t.img
def pano_(t): w = 1 - abs(2 * t.u - 1); t.cor(RX); t.cor(RXE, w < .66 + .12 * serra(t.v * 5)); t.cor(RXN, w < .40 + .10 * serra(t.v * 5 + .3)); t.cor(LL, (w > .62) & (abs(((t.v * 6 + .16 * w) % 1) - .5) < .018)); return t.img
def cau_(t): w = 1 - abs(2 * t.u - 1); t.cor(RXC); t.cor(RX, w > .55 + .10 * serra(t.v * 6)); t.cor(RXE, (t.v < .10) | (w > .90)); t.cor(LL, w < .10); return t.img
def cab_(t): c = abs(((t.u + .5) % 1) - .5); t.cor(RX); t.cor(RXN, (c > .29) | ((c > .11) & (t.v > .40) & (t.v < .70))); t.cor(RXE, (c > .17) & (c <= .29) & ~((t.v > .40) & (t.v < .70))); t.cor(AM, c < I(t.v, [.01, .07, .20, .38, .48, .90, .99], [0, .10, .075, .060, .016, .020, .012])); return t.img
W_ = ('quadril', 'asa', 'ponta'); RXG = (RX, RXE)
FO = dict(cabeca=(('quadril', 'cabeca'), (.36,), cab_, 1.7), capa=(W_, (.06, .44), capa_, 1.5), gancho=u1('ponta', gan_, 1.1), pano=(W_, (.06, .42), pano_, 1.), cauda=(('quadril', 'leme', 'lemep'), (.08, .5), cau_, 1.1),
    **fios(A, fioa=(('quadril', 'fitaa', 'asa'), (.12, .85)), fiob=(('quadril', 'fitab1', 'fitab2'), (.05, .5)), fioc=(('asa', 'fitac', 'quadril'), (.12, .85)), fiod=(('quadril', 'fitad', 'asa'), (.1, .88)), fioe=(('quadril', 'fitae', 'leme'), (.1, .85)), **{'pinga' + k: ((o,), (), *RXG) for k, o in zip('abcdefghij', ('ponta', 'ponta', 'fitap', 'fitaq', 'ponta', 'ponta', 'leme', 'fitas', 'lemep', 'fitar'))}))
A.monta(m, mc.TRI, None, {}, FO); FF = [o[0] for o in m.ossos if o[0][:4] == 'fita']; F_ = lambda x, z=0: {o: (x * (1 if '1' in o else .7), 0, z) for o in FF}; RO = lambda x, y=0, z=0: {'quadril': (x, y, z)}; H_ = lambda x, y=0, z=0: {'cabeca': (x, y, z)}
AS = lambda E, P, D=None, Q=None: {**lados('asa', E, D), **lados('ponta', P, Q)}; LE = lambda x, y=0, z=0: {**lados('leme', (x, y, z)), **lados('lemep', (x * .7, y * .7, z * .7))}
def vagalhao(Z):                                                           # ergue as duas asas, segura a crista e desaba com elas para a frente
    sobe = {**RO(-26), 'pos': (0, 0, -.22), 'salto': .75, **H_(16), **AS((0, 14, 34), (0, 10, 22)), **LE(14, 0, 8), **F_(-12)}; cai = {**RO(34), 'pos': (0, 0, .55), 'salto': .42, **H_(-24), **AS((10, -58, -10), (0, -34, -12)), **LE(-26), **F_(30)}
    return cena((0, Z), (.26, sobe), (.38, {**sobe, 'quadril': (-30, 0, 0), 'salto': .85, **F_(-18)}), (.48, cai, 'cai'), (.60, {**cai, 'quadril': (28, 0, 0), 'pos': (0, 0, .62), **F_(18)}, 'bate'), (.80, {**RO(-8), 'pos': (0, 0, .18), 'salto': .56, **AS((0, 10, 10), (0, 6, 8)), **F_(-8)}), (1, Z))
anima_voa(m, .50, 13, 2, golpe='mergulho', queda='frente', deita={'quadril': (-36, -14, 5), 'cabeca': (5, -8, 0), **AS((0, 0, -14), (0, 0, -8)), **LE(24, 0, 8), **F_(8)}, cenas=dict(ataque=vagalhao), mexe={'quadril': (2, 0, 1), 'cabeca': (3, 2, 0), 'leme': (5, 0, 4), 'lemep': (5, 0, 5)}, tempos=dict(espera=3.2, andar=1.2, ataque=1.4, vitoria=2.0, queda=2.4))
# natural: recolhe uma onda com as duas asas, segura o arco no alto e desliza por baixo dele. reacao (filhote na agua): faz concha com a asa mais proxima
desce = {**RO(20), 'salto': -.20, 'pos': (0, 0, .06), **H_(-12), **AS((8, -26, -24), (0, -22, -14)), **LE(-14), **F_(14)}; arco = {**RO(-14), 'salto': .34, **H_(12), **AS((0, -20, 30), (0, -36, 26)), **LE(16, 0, -6), **F_(-14)}
gesto(m, 'natural', 120, (12, {**RO(-6), **AS((0, 8, 10), (0, 4, 6)), **F_(-5)}), (24, desce), (36, {**desce, **F_(20)}), (67, arco), (73, {**arco, **F_(-18)}), (92, {**RO(24), 'salto': -.14, 'pos': (0, 0, .20), **H_(-16), **AS((0, 14, 10), (0, 10, 4)), **LE(-12), **F_(18)}), (108, {**RO(-4), **F_(-6)}))
concha = {**RO(10, 18, -16), 'salto': -.16, **H_(8, 16, -6), **AS((10, -52, -26), (0, -44, -18), (0, 0, -8), (0, 0, -4)), **LE(-6), **F_(6)}
gesto(m, 'reacao', 60, (6, {**RO(-4, 10), **H_(10, 16), **F_(-5)}, 'bate'), (27, concha), (38, {**concha, 'quadril': (11, 17, -14), **F_(10)}), (50, {**RO(-2, -2, 2), **F_(-4)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho(m, A, 'cabeca', 'sebarraia', 29, 302, 46, 10.5, eixo=(-.34, .75, 1), volta='3a1470', oval=False, sobe=.012)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras(), folga=2))
