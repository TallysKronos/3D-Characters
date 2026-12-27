"""986 Carrelim, crianca: novelo de la roxa em duas patas; o olho ciano espia no cruzamento das voltas, e dois carreteis flutuam por cima. Sem boca. Numero provisorio.
O volume mora em carrelim_corpo.py; cores, olho e gestos da familia em novelo_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from novelo_vivo import *
import carrelim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); L1, L1E, L2, L2E = map(c1, ('a585aa', '7a5b88', '8a6a94', '624876'))
m = Mascote('Carrelim', (1024, 1024), 15000, min_tri=300)
for n_, pai, c in (('quadril', None, (0, 460, 10)), ('cabeca', 'quadril', (0, 330, 0)), ('carra', 'quadril', (-60, 230, 10)), ('carrb', 'quadril', (50, 230, -20)), ('ficha', 'cabeca', (56, 190, 70)), ('fitab1', 'cabeca', (-60, 176, 70)), ('fitac1', 'cabeca', (-110, 230, 60)), ('fitac2', 'fitac1', (-200, 330, 70))): m.osso(n_, pai, p(*c))
m.osso('pe', 'quadril', p(98, 330, 30), True)
VAO = [(-44, 334), (6, 298), (50, 282), (52, 318), (34, 352), (4, 362), (-26, 350)]
def bola_(t):                                                              # a bola por baixo: voltas de la riscadas, e a fresta escura do olho
    a, Y, z = t.x / K, A.chao - t.y / K, t.z / K; s = a * .52 + (Y - 300) * .80 + z * .30; r = a * .80 - (Y - 300) * .50 + z * .34; q = np.where(np.sin(a * .017 + z * .021 + 1.) > 0, s, r); t.cor(L2); t.cor(L2E, (t.n[..., 1] < -.42) | (abs((q / 15) % 1 - .5) > .44)); t.cor(ES, (z > 60) & poli(a, Y, VAO)); return t.img
FO = dict(bola=u1('cabeca', bola_, 1.5), faixa=u1('cabeca', faixa_(L1, L1E), 1.1), faixab=u1('cabeca', faixa_(L2, L2E), .8), faixac=u1('cabeca', faixa_(L1, L1E), 1.), creme=u1('cabeca', faixa_(CR, CRE, 1), 1.), estrela=u1('cabeca', la_, .8), pata=u1('pe', nuvem_(A, 'pata'), 1.), punho=u1('pe', nuvem_(A, 'punho'), .8), garra=u1('pe', garra_, .8), fioa=u1('ficha', rubro_, .8), fiob=u1('fitab1', rubro_, .8), fioc=(('fitac1', 'fitac2'), (.5,), rubro_, .8), **roda('carra', 'a'), **roda('carrb', 'b'))
A.monta(m, mc.TRI, None, {}, FO); C_ = lambda a, b=None: {'carra': a, 'carrb': b if b is not None else (a[0], -a[1], -a[2])}; P_ = lambda e, d: {'pe_E': (e, 0, 0), 'pe_D': (d, 0, 0)}
espera = lambda Z: lambda t: {'cabeca': (2 * S(t), 4 * S(t, 1, .2), 2.5 * S(t, 1, .1)), **C_((4 * S(t, 1, .1), 0, 5 * S(t)), (4 * S(t, 1, .4), 0, -5 * S(t, 1, .2)))}
def anda(Z):                                                               # passinho gingado: a bola tomba para o pe de apoio e os carreteis atrasam
    return lambda t: {'salto': .025 * abs(S(t)), 'quadril': (0, 6 * S(t, 1, .25), 4 * S(t)), 'cabeca': (5 + 3 * S(t, 2, .1), -5 * S(t, 1, .25), 7 * S(t)), **P_(20 * S(t, 1, .25), -20 * S(t, 1, .25)), **C_((-8 + 7 * S(t, 2, -.1), 0, 9 * S(t, 1, -.15)), (-8 + 7 * S(t, 2, -.1), 0, 9 * S(t, 1, -.2)))}
def martelo(Z):                                                            # joga os dois carreteis para tras e martela com eles a frente
    arma = {'cabeca': (-14, 0, 0), 'pos': (0, 0, -.08), **P_(4, 4), **C_((-52, 0, 0), (-52, 0, 0)), 'fitac1': (8, 0, 0)}; bate_ = {'cabeca': (15, 0, 0), 'pos': (0, 0, .16), **P_(-14, 10), **C_((78, 0, 0), (78, 0, 0)), 'fitac1': (-14, 0, 0)}
    return cena((0, Z), (.26, arma), (.36, {**arma, **C_((-58, 0, 0), (-58, 0, 0))}), (.45, bate_, 'bate'), (.52, {**bate_, **C_((66, 0, 0), (66, 0, 0))}), (.60, {**bate_, **C_((74, 0, 0), (74, 0, 0))}), (.82, {'cabeca': (-4, 0, 0), 'pos': (0, 0, .05), **C_((-10, 0, 0), (-10, 0, 0))}), (1, Z))
anima_voa(m, .0, 0, 1, golpe='mergulho', queda='frente', giro=1., deita={'quadril': (0, 0, 0), 'cabeca': (26, 6, -22), **P_(24, 24), **C_((26, 0, 104), (32, 0, -112)), 'fitac1': (0, 0, 20)}, cenas=dict(espera=espera, andar=anda, ataque=martelo), mexe={'ficha': (4, 0, 5), 'fitab1': (4, 0, 4), 'fitac1': (4, 0, 4), 'fitac2': (6, 0, 6)}, tempos=dict(espera=2.5, andar=.75, ataque=1.1, vitoria=1.3))
# natural: enrola as duas pontas ao mesmo tempo, se atrapalha e solta uma de cada vez. reacao (fio esticado): firma as patas, recua o queixo e da folga a um carretel
no_ = {'cabeca': (10, 0, 0), **C_((26, 34, -30), (30, 30, 34)), 'fitab1': (0, 0, -14)}
gesto(m, 'natural', 84, (9, {'cabeca': (4, -8, 0), **C_((14, 40, 12), (-14, 40, -12))}), (17, {'cabeca': (6, 8, 0), **C_((-16, -36, 10), (16, -36, -10))}), (28, {'cabeca': (8, -6, 0), **C_((20, 44, -8), (-8, 44, 14))}), (38, no_, 'bate'), (42, {**no_, 'cabeca': (12, 7, 5), 'carra': (28, 38, -26)}), (46, {**no_, 'cabeca': (12, -7, -5), 'carrb': (32, 34, 30)}), (50, {**no_, 'cabeca': (12, 7, 4)}), (53, no_), (62, {'cabeca': (4, -14, 0), **C_((-8, 0, 14), (30, 30, 34)), **P_(0, 5)}), (73, {'cabeca': (-3, 12, 0), **C_((0, 0, 4), (-8, 0, -14))}))
firme = {'cabeca': (-17, 0, 0), 'pos': (0, 0, -.05), **P_(-16, -16), **C_((-14, 0, 8), (40, -12, -22))}
gesto(m, 'reacao', 42, (5, {'cabeca': (6, 0, 0), **P_(-6, -6), **C_((12, 0, 0), (12, 0, 0))}, 'bate'), (15, {**firme, 'carrb': (-14, 0, -8)}), (19, firme), (27, {**firme, 'cabeca': (-14, -6, 0), 'carrb': (46, -14, -26)}), (35, {'cabeca': (3, 0, 0), **C_((3, 0, 0), (10, 0, -6))}))
rv.separa_forro(m); rv.margem(m); pinta, MED = fenda(m, A, 'bola', 'carrelim', 23, 319, 20, 27, 4, 8, um=True, sobe=.004)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_n(.65), folga=2))
