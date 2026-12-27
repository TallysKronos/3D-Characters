"""982 Listral, crianca: pipa facetada com faixa amarela em arco, dois bracos em foice e fios rosa que pingam. Rosto escuro de olhos brancos, sem boca. Numero provisorio.
O volume mora em listral_corpo.py; cores, olho e gestos da familia em manta_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from manta_vivo import *
import listral_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); NV, NVE, NVC = map(c1, ('38187c', '26105a', '4e24a0'))
m = Mascote('Listral', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('cabeca', None, (0, 150, 0), 0), ('asa', 'cabeca', (74, 138, -34), 1), ('ponta', 'asa', (190, 146, -48), 1), ('fitam1', 'cabeca', (0, 206, 30), 0), ('fitam2', 'fitam1', (0, 330, 90), 0), ('fital1', 'cabeca', (46, 180, 4), 1), ('fital2', 'fital1', (100, 298, 50), 1), ('fitab', 'fital1', (90, 286, 42), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def ay(t): return t.x / K, A.chao - t.y / K, t.z / K
def frente_(t):
    a, Y, z = ay(t); a = abs(a); alto = I(a, [0, 22, 48, 80, 122, 165], [160, 128, 104, 90, 88, 97]); t.cor(RX); t.cor(RXC, (a < 60) & (Y < alto - 22 - a * .5) & (t.v > .62)); t.cor(AM, Y > alto); t.cor(RX, (Y > alto + 44 + a * .02) & (a < 130)); t.cor(LL, (t.v > .982) | (t.u < .012)); return t.img
def costas_(t): t.cor(RXE); t.cor(RX, t.u < .5); t.cor(AM, abs(t.u - .42 - .26 * np.clip(2 * t.v - 1, 0, 1)) < .11); t.cor(LL, t.u < .012); return t.img
def rosto_(t): a, Y, z = ay(t); t.cor(NV); t.cor(NVC, t.v < .42); t.cor(LL, t.u < .018); return t.img
def barriga_(t): t.cor(NV); t.cor(NVE, t.u > .42); return t.img
def asa_(t): t.cor(RXE); t.cor(RX, t.n[..., 1] > -.35); t.cor(RXC, t.n[..., 1] > .30); t.cor(LL, (t.v > .45) & (t.n[..., 0] > .55) & (t.n[..., 2] > .1)); return t.img
FO = dict(frente=u1('cabeca', frente_, 1.4), costas=u1('cabeca', costas_, 1.), rosto=u1('cabeca', rosto_, 1.4), barriga=u1('cabeca', barriga_, .7), asa=(('cabeca', 'asa', 'ponta'), (.10, .55), asa_, 1.1), **fios(A, meio=(('cabeca', 'fitam1', 'fitam2'), (.06, .5)), lado=(('cabeca', 'fital1', 'fital2'), (.06, .5)), broto=(('fital1', 'fitab'), (.2,))))
A.monta(m, mc.TRI, None, {}, FO); F_ = lambda x, z=0: {o[0]: (x * (1 if o[0][5:6] == '1' else .7), 0, z) for o in m.ossos if o[0][:4] == 'fita'}; RO = lambda x, y, z: {'cabeca': (x, y, z)}
anima_voa(m, .16, 15, 2, golpe='giro', queda='costas', deita={'cabeca': (-26, 22, 7), **F_(-48), **par('asa', 0, 0, 34), **par('ponta', 0, 0, 22)}, mexe={'cabeca': (2, 0, 2)}, tempos=dict(espera=2.4, andar=.95, ataque=1.15, vitoria=1.5))
# natural: dobra uma foice como laco, troca de lado e desliza. reacao (outro planador): copia a inclinacao do vizinho com um pequeno atraso
laco = lambda e: {**RO(0, 10 * e, -16 * e), **(lados('asa', (0, 0, 38), (0, 0, -8)) if e > 0 else {'asa_E': (0, 0, -8), 'asa_D': (0, 0, -38)}), **(lados('ponta', (0, 0, 128), (0, 0, 0)) if e > 0 else {'ponta_E': (0, 0, 0), 'ponta_D': (0, 0, -128)})}
gesto(m, 'natural', 84, (8, {**RO(-5, 0, 0), **F_(-6)}), (17, laco(1)), (25, {**laco(1), **F_(0, 8)}), (38, laco(-1)), (47, {**laco(-1), **F_(0, -10)}), (53, {**laco(-1), **F_(0, -12)}), (68, {**RO(16, 0, 10), 'pos': (0, 0, .08), 'salto': .05, **lados('asa', (0, 0, 14)), **F_(16, -6)}), (78, {**RO(-3, 0, -3), **F_(-5)}))
imita = {**RO(0, -8, 26), 'salto': .04, **lados('asa', (0, 0, 24), (0, 0, -14)), **lados('ponta', (0, 0, 14), (0, 0, -8))}
gesto(m, 'reacao', 42, (5, {**RO(-6, 14, 0), **F_(-4)}, 'bate'), (10, {**RO(-4, 12, -5), **F_(-4, 4)}), (19, {**imita, **F_(0, -16)}), (26, {**imita, **F_(0, -26)}), (35, {**RO(2, 0, -5), **F_(2, 8)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho(m, A, 'rosto', 'listral', 25, 213, 13, 24, giro=-14, fecha=0, volta='38187c')
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras(.3), folga=2))
