"""Volume do Rebite (998), medido em dex/pranchas/998_3d.png: a = X - 384, Y da frente, chao 458; perfil 1,06 maior: Y = 37 + (Yp - 537) / 1,06 e z = (390 - Xp) / 1,06."""
from ferro import *
A = Argila(.0026, 458)
# cabeca de mascara, bico comprido e crista de cinco pontas
bico_(A, 'cabeca', [(0, 170, 34, 18, 18), (0, 178, 66, 36, 28), (0, 198, 108, 46, 25), (0, 220, 146, 27, 16), (0, 252, 186, 12, 9), (0, 306, 236, .5, .5)], 3); gomo(A, 'nuca', (0, 160, 48), (0, 200, 40), 30, 26, False, 12)
espinho(A, 'crista', [(0, 188, 92, 9, 8), (0, 154, 66, 14, 15), (0, 108, 38, 10, 11), (0, 56, 12, .5, .5)], False); espinho(A, 'crista', [(20, 190, 74, 8, 9), (28, 158, 50, 10, 13), (34, 128, 28, 8, 9), (37, 92, 0, .5, .5)]); espinho(A, 'crista', [(30, 206, 84, 8, 9), (42, 184, 54, 9, 11), (51, 146, 12, .5, .5)])
# corpo em gomos
gomo(A, 'pescoco', (0, 188, 44), (0, 226, 20), 18, 22, False, 10); gomo(A, 'peito', (0, 206, 10), (0, 262, -10), 44, 36, False, 14, r2=.86); espinho(A, 'placa', [(16, 212, 40, 14, 8), (22, 238, 38, 17, 9), (12, 268, 30, .5, .5)]); gomo(A, 'cintura', (0, 256, -10), (0, 296, -18), 27, 29, False, 12); torno(A, 'bacia', (0, 278, -18), [(0, 12), (6, 28), (18, 39), (34, 38), (52, 24), (66, 9), (72, .3)], BX, 14)
# pernas: coxa grossa, joelho e tornozelo de esfera, pua
gomo(A, 'coxa', (34, 306, -14), (80, 334, 62), 37, 20, n=11); bola_(A, 'joelho', (82, 336, 72), 17); gomo(A, 'canela', (80, 342, 70), (54, 392, 42), 15, 11, n=8); bola_(A, 'tornoz', (52, 394, 40), 13.5); torno(A, 'pua', (51, 396, 41), [(0, 6), (6, 12), (22, 9), (62, .3)], V(35, 458, 57) - V(51, 396, 41), 8, True)
# braco curto, dobradica e leque
O = V(100, 204, -10); gomo(A, 'braco', (36, 246, -4), O + V(-18, 14, 2), 20, 14)
N = uni(np.cross(V(209, 50, -84) - O, V(279, 125, -139) - O) * 1.); N = N if N[2] < 0 else -N; torno(A, 'dobra', O - N * 0, [(-19, .3), (-18, 12), (-16, 13), (-15, 26), (-9, 33), (9, 33), (15, 26), (16, 13), (18, 12), (19, .3)], N, 16, True)
R = [[O, (92, 118, -14), (101, 37, -25)], [O, (156, 126, -48), (209, 50, -84)], [O, (190, 164, -74), (279, 125, -139)], [O, (202, 196, -84), (294, 225, -153)]]
pano(A, 'pano1', R[0], R[1], .10, (.82, .42, .075, .12)); pano(A, 'pano2', R[1], R[2], .10); pano(A, 'pano3', R[2], R[3], .08, (.78, .56, .10, .17))
A.em('beira'); C = curva([R[0][2], (156, 27, -52), R[1][2], (252, 80, -113), R[2][2], (296, 175, -153), R[3][2]], 3); A.tubo([tuple(q) for q in C], [6.5] * 5, 6, True, 0)
for i, L in enumerate(R): A.em('vara' if i in (1, 2) else 'aro_v'); A.tubo([tuple(q) for q in curva(L, 3)], [7.5, 6.5, 6.5], 6, True, 0); bola_(A, 'pino', L[2], 14, True, 9)
TRI = {}
if __name__ == '__main__': foto(A, TRI, 998, 1.2)
