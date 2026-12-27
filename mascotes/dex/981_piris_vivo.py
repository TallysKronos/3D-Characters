"""981 Piris, bebe: gota de tinta viva; faixa amarela cruza a testa e sobe pela cauda, que se enrola e segura outra gota. Rosto escuro de dois olhos brancos, sem boca. Numero provisorio.
O volume mora em piris_corpo.py; cores, olho e gestos da familia em manta_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from manta_vivo import *
from argila import curva
import piris_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); R1, R1E, NV = map(c1, ('a03af0', '6a22b4', '341a70'))
m = Mascote('Piris', (1024, 1024), 15000, min_tri=300)
for n_, pai, c in (('quadril', None, (0, 470, 0)), ('cabeca', 'quadril', (0, 430, -20)), ('fita1', 'cabeca', (90, 262, -165)), ('fita2', 'fita1', (166, 176, -272)), ('fita3', 'fita2', (180, 96, -302))): m.osso(n_, pai, p(*c))
ROSTO = [tuple(q) for q in curva([(-168, 392), (-90, 346), (0, 320), (80, 300), (150, 282), (170, 330), (166, 372), (134, 420), (76, 446), (0, 455), (-80, 447), (-138, 424), (-168, 392)], 4)[:, :2]]
def tinta(t):
    a, Y, z = t.x / K, A.chao - t.y / K, t.z / K; sobe = I(a, [-168, -90, 0, 80, 150, 190], [392, 346, 320, 300, 282, 268]); larg = I(a, [-160, -110, -20, 80, 190], [0, 18, 46, 50, 46]); fr = z > 40
    t.cor(R1); t.cor(R1E, t.n[..., 1] < -.30); t.cor(LL, (z > 70) & (Y > 392) & poli(a * .95, 384 + (Y - 384) * (1 - .14 * np.clip((z - 60) / 50, 0, 1)), ROSTO))
    for x0, z0, rx, rz in ((-86, 70, 40, 26), (-34, 96, 14, 10), (-70, -30, 46, 20), (-64, -108, 44, 15)): t.cor(LL, (t.n[..., 1] > .05) & (np.hypot((a - x0) / rx, (z - z0) / rz) < 1))
    w = np.clip((110 - z) / 190, 0, 1); w = w * w * (3 - 2 * w); Yc = I(z, [-300, -250, -200, -130, -40, 60], [140, 192, 223, 242, 254, 262]); h = I(z, [-304, -270, -200, -100, 60], [0, 9, 19, 24, 24]); alto = (sobe - larg) * (1 - w) + (Yc - h) * w; baixo = (sobe + 4) * (1 - w) + (Yc + h) * w
    t.cor(AM, (Y > alto) & (Y < baixo) & ((z > 60) | (a > 20) & (t.n[..., 0] > -.2))); t.cor(NV, (z > 54 + ((Y - 380) / 70) ** 2 * 44) & poli(a, Y, ROSTO)); return t.img
def gota_(t): t.cor(R1); t.cor(R1E, (t.n[..., 1] < -.30)); t.cor(LL, (t.n[..., 1] > .45) & (t.v > .5) & (t.v < .86) & (t.n[..., 2] > -.2)); return t.img
FO = dict(corpo=(('cabeca', 'fita1', 'fita2'), (.56, .74), tinta, 1.5), gota=u1('fita3', gota_, 1.2))
A.monta(m, mc.TRI, None, {}, FO); F_ = lambda a, b, c, *z: dict(fita1=a, fita2=b, fita3=c)
def anda(Z):                                                               # pulinhos: a cauda fica para tras e chicoteia na descida
    def f(t): h = max(0, np.sin(2 * np.pi * (t - .22))) ** .8; g = max(0, -np.sin(2 * np.pi * (t - .22))) ** 2; q = np.sin(2 * np.pi * (t - .42)); return {'salto': .12 * h, 'quadril': (8 * h - 5 * g, 0, 0), 'cabeca': (-7 * h + 8 * g, 0, 0), **F_((-14 * h + 8 * g, 0, 0), (-12 * q, 0, 4 * q), (-16 * q, 0, 6 * q))}
    return f
def gotada(Z):                                                             # enrola a cauda para tras e da uma chicotada de gota por cima
    arma = {'quadril': (-12, 14, 0), 'cabeca': (-6, 0, 0), **F_((-22, 0, -8), (-20, 0, 0), (-24, 0, 0))}; bate_ = {'quadril': (12, -8, 0), 'pos': (0, 0, .10), 'salto': .06, 'cabeca': (5, 0, 0), **F_((34, 0, 14), (30, 0, 10), (42, 0, 0))}
    return cena((0, Z), (.26, arma), (.36, {**arma, 'quadril': (-14, 18, 0)}), (.45, bate_, 'bate'), (.58, {**bate_, 'salto': 0, **F_((26, 0, 10), (18, 0, 6), (14, 0, 0))}), (.74, {'quadril': (-3, 4, 0), 'pos': (0, 0, .04), **F_((-8, 0, 0), (-10, 0, 0), (-12, 0, 0))}), (1, Z))
anima_voa(m, .0, 0, 1, golpe='mergulho', queda='frente', giro=1., deita={'quadril': (0, 0, 62), 'cabeca': (8, 0, 6), **F_((10, 0, 24), (0, 0, 14), (0, 0, -10))}, cenas=dict(andar=anda, ataque=gotada), mexe={'quadril': (1, 0, 1), 'cabeca': (3, 0, 2), 'fita1': (4, 0, 4), 'fita2': (5, 0, 5), 'fita3': (7, 0, 6)}, tempos=dict(espera=2.6, andar=.7, ataque=1.1, vitoria=1.3))
# natural: deita o corpo para espiar o reflexo, encosta o cacho no piso e recolhe. reacao (ondulacao): achata a base e ergue a gota como um ponto de interrogacao
toca = {'quadril': (8, -14, -48), 'cabeca': (2, 4, 0), **F_((10, 0, -97), (0, 0, -24), (0, 0, 30))}
gesto(m, 'natural', 72, (14, {'quadril': (-4, 0, 8), 'cabeca': (-5, 0, 4), **F_((0, 0, 10), (0, 0, 8), (0, 0, 10))}), (30, {**toca, 'fita1': (10, 0, -56)}), (40, toca), (46, {**toca, 'cabeca': (4, 8, 0)}), (54, {'quadril': (0, 0, -12), 'cabeca': (4, 4, 0), **F_((0, 0, 12), (0, 0, 14), (0, 0, 18))}), (64, {'quadril': (0, 0, 3), **F_((0, 0, -3), (0, 0, -5), (0, 0, -8))}))
ergue = {'quadril': (-7, 0, 5), 'cabeca': (-9, 0, 4), **F_((23, 0, 16), (-6, 0, 10), (-36, 0, -6))}
gesto(m, 'reacao', 36, (4, {'cabeca': (8, 0, 0), 'quadril': (3, 0, 0), **F_((-10, 0, -6), (-10, 0, -6), (-8, 0, 0))}, 'bate'), (16, ergue), (22, {**ergue, 'fita3': (-42, 0, -10)}), (30, {'cabeca': (2, 0, 0), **F_((-3, 0, -3), (-5, 0, -4), (4, 0, 5))}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho(m, A, 'corpo', 'piris', 57, 389, 20, 38, solta=(.8, .6, 1.2), sobe=.007)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras(.1), folga=2))
