"""983 Marisma, jovem: manta em V de asas em gancho, panos recortados e fios rosa que tateiam o ar; bico comprido com olho em fenda, sem boca. Numero provisorio.
O volume mora em marisma_corpo.py; cores, olho e gestos da familia em manta_vivo.py. O olho vem do desenho original: a prancha 3D o perdeu."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from manta_vivo import *
import marisma_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); Z_ = mc.z
m = Mascote('Marisma', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 290, 20), 0), ('cabeca', 'quadril', (0, 290, 40), 0), ('asa', 'quadril', (40, 270, 48), 1), ('ponta', 'asa', (142, 170, -65), 1), ('fitaa1', 'quadril', (30, 335, 55), 1), ('fitaa2', 'fitaa1', (170, 356, 156), 1), ('fitab', 'quadril', (36, 325, 60), 1), ('fitac', 'fitaa1_D', (-128, 355, 124), 0), ('fitah1', 'quadril', (0, 310, 28), 0), ('fitah2', 'fitah1', (-34, 392, -18), 0), ('fitat', 'quadril', (8, 262, 20), 1), ('fital', 'ponta_D', (-240, 222, -165), 0), ('fitap', 'ponta', (240, 236, -160), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
MA = [(.60, .20, .030, .16), (.66, .52, .016, .10), (.70, .22, .020, .12), (.55, .60, .018, .08), (.76, .60, .016, .12), (.48, .50, .018, .10)]
def braco_(corte=1.):
    def f(t):
        w = 1 - abs(2 * t.u - 1); v = t.v / corte; q = I(v, [0, .30, .42, .55, .70, .90, 1.], [.99, .97, .74, .44, .34, .42, .6]) + .16 * serra(v * 11) * (v > .3) - .05
        t.cor(RX); t.cor(RXE, t.u > .5); t.cor(AM, (w > q) & (v < 1.)); t.cor(AM, (v < .5) & (abs(w - .74) < .07)); t.cor(LL, (w < .08) & (v < .9))
        for v0, w0, a, b in MA: t.cor(RX, np.hypot((v - v0 + .06 * (w - w0)) / a, (w - w0) / b) < 1)
        t.cor(RXN, (w > .955) & (v > .28)); return t.img
    return f
def pano_(t): w = 1 - abs(2 * t.u - 1); t.cor(RXC); t.cor(RX, w < .62 + .12 * serra(t.v * 4.5)); t.cor(RXN, w < .34 + .10 * serra(t.v * 4.5 + .3)); t.cor(LL, (w > .5) & (abs(((t.v * 5 + .16 * w) % 1) - .5) < .022)); return t.img
def haste_(t): fio_(.80, RS, RSE, RS)(t); r = t.v < .30 + .05 * np.cos(4 * np.pi * t.u); t.cor(RX, r); t.cor(RXN, r & (t.n[..., 1] < -.3)); return t.img
def foc_(t): c = abs(((t.u + .5) % 1) - .5); t.cor(RX); t.cor(RXN, c > .30); t.cor(RXE, (c > .17) & (c <= .30)); t.cor(AM, (c < .030 * np.clip((t.v - .12) / .2, 0, 1)) & (t.v < .97)); return t.img
P_ = ('quadril', 'asa_%s', 'ponta_%s'); B_ = lambda s: ('cabeca', 'asa_' + s, 'ponta_' + s)
FO = dict(focinho=(('quadril', 'cabeca'), (.30,), foc_, 1.8), bracoe=(B_('E'), (.26, .52), braco_(), 1.3), bracod=(B_('D'), (.30, .60), braco_(1.16), 1.3), pano=(('quadril', 'asa', 'ponta'), (.10, .55), pano_, 1.1),
    **fios(A, fioa=(('quadril', 'fitaa1', 'fitaa2'), (.06, .5), RS, RSE, RS), fiob=(('quadril', 'fitab'), (.1,), RS, RSE, RS), fioc=(('fitaa1_D', 'fitac'), (.1,), RS, RSE, RS), haste=(('quadril', 'fitah1', 'fitah2'), (.08, .5), RXE, RXN, RS), topoe=(('quadril', 'fitat_E'), (.1,)), topod=(('quadril', 'fitat_D'), (.1,), RS, RSE, RS), laco=(('ponta_D', 'fital'), (.08,), RS, RSE, RS), lacob=(('fital',), ()), pontae=(('ponta_E', 'fitap_E'), (.12,), RS, RSE, RS), pontad=(('ponta_D', 'fitap_D'), (.12,), RS, RSE, RS), gancho=(('ponta_E',), (), RX, RXE, RS)))
FO['haste'] = (*FO['haste'][:2], haste_, 1.)
A.monta(m, mc.TRI, None, {}, FO); FF = [o[0] for o in m.ossos if o[0][:4] == 'fita']; BX = [o for o in FF if o[4] in 'abch']; F_ = lambda x, z=0, S=FF: {o: (x * (1 if '1' in o else .7), 0, z) for o in S}; RO = lambda x, y=0, z=0: {'quadril': (x, y, z)}; H_ = lambda x, y=0, z=0: {'cabeca': (x, y, z)}
AS = lambda E, D=None, p=.6, q=None: {**lados('asa', E, D), **lados('ponta', tuple(x * p for x in E), None if D is None else tuple(x * p for x in D))}
anima_voa(m, .34, 14, 2, golpe='mergulho', queda='frente', deita={'quadril': (-34, 16, 6), 'cabeca': (4, 6, 0), **AS((0, 0, -14)), **F_(6, 0, BX), 'fitah1': (78, 0, 0), 'fitah2': (10, 0, 0)}, mexe={'quadril': (2, 0, 1), 'cabeca': (2, 2, 0)}, tempos=dict(espera=2.8, andar=1.05, ataque=1.2, vitoria=1.8, queda=2.1))
# natural: tateia o ar com os fios de baixo, abre as asas em V e deixa as pontas penderem. reacao (lufada): recolhe os fios e oferece a borda ao vento
tateia = lambda s: {**RO(4, 0, 0), **H_(8, 6 * s), **{o: (-11 if o[-1] == ('E' if s > 0 else 'D') else 4, 0, 7 * s) for o in BX}}
abre = {**RO(-10), **H_(12), 'salto': .06, **lados('asa', (0, 10, -16)), **lados('ponta', (0, 6, -20)), **F_(12, 0)}
gesto(m, 'natural', 96, (9, tateia(1)), (19, tateia(-1)), (30, {**tateia(1), **AS((0, 0, -8))}), (54, abre), (60, {**abre, **lados('ponta', (0, 6, -25)), **F_(16)}), (78, {**RO(4), **AS((0, 0, -5)), **F_(-6)}), (88, {**RO(-1), **F_(3)}))
vento = {**RO(-6, 22, -24), **H_(10, -20, 10), 'salto': .05, **lados('asa', (0, -8, 12), (0, 0, -16)), **lados('ponta', (0, 0, 10), (0, 0, -14)), **{o: (34, 0, -26 if o[-1] == 'E' else 26 if o[-1] == 'D' else 0) for o in BX}}
gesto(m, 'reacao', 48, (5, {**RO(-7), **H_(-6), **AS((0, 0, 8)), **F_(14)}, 'bate'), (22, vento), (30, {**vento, 'quadril': (-5, 20, -20)}), (40, {**RO(2, -3, 4), **F_(-6)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho(m, A, 'focinho', 'marisma', 17, 322, 27, 7.5, eixo=(-.25, .75, 1), volta='3a1470', oval=False, sobe=.012)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras(), folga=2))
