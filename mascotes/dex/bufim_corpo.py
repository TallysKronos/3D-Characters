"""Volume do Bufim (1029), medido em dex/pranchas/1029_3d.png: a = X - 384, Y da frente, chao 439; perfil: Y = Yp - 512 e z = 390 - Xp."""
from fole import *
A = Argila(.00140, 439); g = A.g
bolha(g, 'corpo', 'corpo', (0, 286, 4), 238, 220, 240, 4); bolha(g, 'corpo', 'corpo', (0, 328, -2), 270, 150, 266, 40)
bolha(g, 'pata', 'pata', (164, 382, 190), 69, 50, 62, 3)
for x, z in ((-43, 222), (2, 234), (46, 216)): bolha(g, 'pata', 'dedo', (165 + x, 402, z), 25, 34, 30, 3)
A.k.update(corpo=.0120, pata=.0062); TRI = dict(corpo=2200, pata=1300)
if __name__ == '__main__': foto(A, TRI, 1029, .62)
