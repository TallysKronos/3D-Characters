"""Volume do Gotim (1013), medido em dex/pranchas/1013_3d.png ampliada para 1600: a = X - 411, Y da frente, chao 450; z = 455 - X do perfil (Y - 543)."""
from goma import *
A = Argila(.00118, 450); g = A.g
bolha(g, 'corpo', 'corpo', (0, 290, 0), 236, 196, 236, 20); bolha(g, 'corpo', 'alto', (0, 196, -6), 186, 158, 188, 70)
g('corpo', 'boca', [(0, 333, 330, 80, 53), (0, 334, 150, 76, 50)], 5, cava=True, ponta=.6, frente=(0, 1, 0))
lingua(A, 'lingua', [(0, 338, 150, 44, 22), (0, 336, 186, 54, 28), (0, 352, 226, 55, 30), (0, 384, 262, 58, 30), (0, 408, 304, 76, 31), (0, 416, 346, 92, 30), (0, 418, 380, 78, 26), (0, 421, 396, 44, 15), (0, 422, 401, .5, .5)], 16)
A.k.update(corpo=.0095); TRI = dict(corpo=2300)
if __name__ == '__main__': foto(A, TRI, 1013, .66)
