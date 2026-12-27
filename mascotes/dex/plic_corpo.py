"""Volume do Plic (1021), medido em dex/pranchas/1021_3d.png ampliada para 1600: a = X - 428, Y da frente, chao 540; perfil: Y = Yp - 601 e z = 450 - Xp."""
from orvalho import *
A = Argila(.00108, 540); g = A.g
bolha(g, 'corpo', 'base', (0, 436, 0), 224, 104, 222, 30); bolha(g, 'corpo', 'meio', (0, 398, 0), 230, 142, 228, 30); bolha(g, 'corpo', 'alto', (0, 328, 2), 196, 177, 194, 46)
g('corpo', 'boca', [(0, 236, 214, 55, 43), (0, 300, 128, 50, 38)], 5, cava=True, ponta=.5)
lingua(A, 'lingua', [(0, 292, 104, 30, 22), (0, 304, 140, 36, 27), (0, 290, 176, 37, 30), (0, 248, 190, 37, 32), (0, 190, 184, 36, 32), (0, 130, 176, 36, 32), (-5, 82, 180, 36, 31), (-28, 54, 208, 34, 27), (-62, 47, 242, 29, 24), (-86, 53, 268, 23, 20), (-96, 58, 278, 10, 9), (-98, 59, 280, .5, .5)], 14, 2, (0, 0, -1))
A.k.update(corpo=.0095); TRI = dict(corpo=2300)
if __name__ == '__main__': foto(A, TRI, 1021, .66)
