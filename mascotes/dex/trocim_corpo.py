"""Volume do Trocim (1001), medido em dex/pranchas/1001_3d.png: a = X - 435, Y da frente, chao 475; perfil: Y = Yp - 513, z = 420 - Xp."""
from cofre import *
A = Argila(.0011, 475); NM = uni(V(-.36, -.86, .30)); CM = V(-36, 166, 14)
# moeda de borda serrilhada, com rebaixo na face de cima
torno(A, 'moeda', tuple(CM), [(-58, .3), (-56, 252), (-51, 266), (-45, 270), (-9, 270), (-2, 266), (0, 260), (0, 234), (-4, 228), (-5, .3)], tuple(NM), 36)
# corpo: concha redonda atras, cara baixa na frente
ovo(A, 'concha', (0, 326, -62), 198, 124, 160, 20, 10); ovo(A, 'cara', (0, 352, 88), 104, 86, 108, 18, 10)
ovo(A, 'braco', (150, 378, 46), 72, 70, 74, 14, 8, True); pata(A, 'garra', [(150, 356, 88, 14), (149, 376, 112, 42), (145, 405, 137, 45), (141, 440, 157, 28), (137, 475, 168, .5)])
pata(A, 'pe', [(150, 372, -96, 18), (163, 396, -114, 46), (166, 425, -128, 46), (160, 452, -138, 28), (156, 468, -140, 4)])
TRI = {}
if __name__ == '__main__': foto(A, TRI, 1001, .55)
