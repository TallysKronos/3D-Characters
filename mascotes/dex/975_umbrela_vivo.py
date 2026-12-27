"""975 Umbrela, jovem: dama-fungo de chapeu azul que derrete em creme, rosto de mascara escura, manto de mechas creme rasgadas sobre verde, raizes roxas no chao, capa em duas laminas furadas e tres cogumelos-guarda-chuva soltos em volta. Numero provisorio.
O volume mora em umbrela_corpo.py; cores da familia em bolor_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from bolor_vivo import *
import umbrela_corpo as uc
A = uc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); aYz = lambda t: (abs(t.x) / K, A.chao - t.y / K, t.z / K)
m = Mascote('Umbrela', (1024, 1024), 15000, min_tri=300)
for n_, pai, c in (('quadril', None, (0, 290, -4)), ('tronco', 'quadril', (0, 240, 0)), ('cabeca', 'tronco', (0, 140, 4)), ('roda', 'quadril', (0, 250, 0)), ('cogua', 'roda', (-144, 80, 107)), ('cogub', 'roda', (163, 128, -120)), ('mantocog', 'roda', (80, 300, 104))): m.osso(n_, pai, p(*c))
for n_, pai, c in (('braco', 'tronco', (28, 178, 0)), ('ante', 'braco', (90, 206, 27)), ('mao', 'ante', (146, 192, 52)), ('mantoman', 'ante', (92, 214, 26)), ('asa', 'tronco', (62, 200, -40)), ('barra', 'quadril', (70, 340, -10)), ('raiz', 'quadril', (44, 440, 0)), ('franja', 'cabeca', (28, 124, 12))): m.osso(n_, pai, p(*c), True)
# mantoman = manga larga; mantocog = o cogumelo da frente: o nome 'manto' e o que libera o carinho ali (nunca no tronco)
for i, f in enumerate(A.F):
    if f[0] in ('verde', 'creme', 'gola', 'cabelo') and not f[2]: A.F[i] = (f[0] + 'x', *f[1:])
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'braco': return 'mao' if a > 144 else 'ante' if a > 88 else 'braco'
    if parte == 'asa': return 'asa'
    if parte == 'cabeca': return 'tronco' if nome == 'pescoco' and Y > 140 else 'cabeca'
    return 'tronco' if Y < 250 else 'quadril'
def tronco_p(t):
    a, Y, z = aYz(t); pele_(RX, RXE)(t); g = 196 - 1.1 * a; t.cor(RXE, Y > g); t.cor(NV, (Y > g) & (abs(a - 12) > 7) & (a > 12)); t.cor(RXC, (abs(Y - g) < 1.8) | ((z > 0) & (abs(Y - 246 + .9 * a) < 1.8))); t.cor(RX, (Y > 250 - .9 * a) & (a < 24) & (z > 0)); t.cor(VDE, (Y > 250) & ((a >= 24) | (z <= 0))); return t.img
def asa_(t): a, Y, z = aYz(t); s = a + (z * -.6); t.cor(VD); t.cor(VDE, (t.oc > .45) | (Y > 418)); d = np.interp(Y, [200, 262, 322, 380, 446], [120, 262, 318, 336, 330]); b = np.interp(Y, [190, 250, 330, 400, 440], [46, 26, 12, 4, 0]); t.cor(CR, s > d - b + 7 * serra(Y / 400, 9)); t.cor(CR, Y < 212 + 24 * serra(a / 200, 6)); return t.img
FO = dict(chapeu=u1('cabeca', chapeu_, 1.7), aba=u1('cabeca', aba_, .9), cabelo=(['cabeca', 'franja'], (.45,), rasgo(.66, 1.5, .2, PAL, PALE, ME, VDC, VD), 1.), cabelox=u1('cabeca', folha_(VDC, VD, ME), .9), gola=u1('tronco', rasgo(1.2), 1.), golax=u1('tronco', rasgo(1.2), 1.), raiz=(['quadril', 'raiz'], (.5,), folha_(RX, RXE, RXC), .9), verde=(['quadril', 'barra'], (.35,), folha_(VD, VDE, VDC), .9), verdex=u1('quadril', folha_(VD, VDE, VDC), .9), creme=(['tronco', 'barra'], (.45,), rasgo(.66, 2.5, .3), 1.2), cremex=u1('tronco', rasgo(.66, 2.5, .3), 1.2), saia=u1('quadril', rasgo(.62, 2.5, .1, PAL, PALE, ME), 1.2), manga=(['ante', 'mantoman'], (.25,), rasgo(.58, 2., .4), 1.), **cogu_fo('a', 'cogua', .9, pe='roda'), **cogu_fo('b', 'cogub', .9, pe='roda'), **cogu_fo('c', 'mantocog', .9, pe='roda'))
PL = A.monta(m, uc.TRI, osso, dict(cabeca=(rosto_(A, 118, 127.5), 2.4), corpo=(tronco_p, 1.3), braco=(pele_(RX, RXE), 1.7), asa=(asa_, 1.2)), FO)
def chuva(Z):
    H = Z['salto']; arma = {'quadril': (-6, 0, 0), 'pos': (0, 0, -.10), 'salto': H + .06, 'tronco': (-9, 0, 0), 'cabeca': (8, 0, 0), **par('braco', -10, 0, 34), **par('ante', -14, 0, 20), **par('asa', 0, 16, 18), 'roda': (0, -26, 0), 'cogua': (-14, 0, 0), 'cogub': (-14, 0, 0), 'mantocog': (-14, 0, 0), **par('barra', 8, 0, 6)}
    bate = {'quadril': (8, 0, 0), 'pos': (0, 0, .20), 'salto': H, 'tronco': (9, 0, 0), 'cabeca': (-15, 0, 0), **par('braco', -26, -46, -6), **par('ante', -10, -24, 0), **par('mao', 26, 0, 0), **par('asa', 0, -20, -10), 'roda': (0, 30, 0), 'cogua': (24, 0, 0), 'cogub': (24, 0, 0), 'mantocog': (18, 0, 0), **par('barra', -14, 0, 0), **par('mantoman', -20)}
    return cena((0, Z), (.25, arma), (.37, {**arma, 'salto': H + .09}), (.47, bate, 'bate'), (.62, {**bate, 'cogua': (8, 0, 10), 'cogub': (8, 0, -10), 'mantocog': (6, 0, 8)}), (.84, {**Z, 'pos': (0, 0, .04)}), (1, Z))
anima_voa(m, .04, 0, 1, golpe='mergulho', queda='costas', giro=1., deita={'quadril': (6, 0, 12), 'tronco': (12, 0, 12), 'cabeca': (-8, 0, 14), **par('braco', 10, 0, -44), **par('ante', 0, 0, -20), **par('asa', 14, 0, -16), 'cogua': (10, 0, 46), 'cogub': (0, 0, -46), 'mantocog': (10, 0, -40)}, cenas=dict(ataque=chuva), mexe={'tronco': (1.5, 0, 1), 'cabeca': (2, 2, 1), 'braco_E': (2, 0, 4), 'braco_D': (2, 0, -4), 'ante_E': (3, 0, 4), 'ante_D': (3, 0, -4), 'mantoman_E': (5, 0, 4), 'mantoman_D': (5, 0, -4), 'asa_E': (2, 4, 4), 'asa_D': (2, -4, -4), 'barra_E': (3, 0, 4), 'barra_D': (3, 0, -4), 'raiz_E': (2, 0, 2), 'raiz_D': (2, 0, -2), 'franja_E': (3, 0, 4), 'franja_D': (3, 0, -4), 'roda': (0, 6, 0), 'cogua': (4, 0, 5), 'cogub': (4, 0, 5), 'mantocog': (4, 0, 5)}, tempos=dict(espera=3., andar=1.4, ataque=1.5, vitoria=1.9))
rv.separa_forro(m); rv.margem(m); pinta, MED = olhos(m, A, PL, 'cabeca', 'umbrela', 13.5, 107, 10, 5.4, 24, 12, .0030, .45, **AMAR)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_(), folga=2))
