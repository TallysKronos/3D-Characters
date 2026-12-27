"""Volume do Orbitim (1025), medido em dex/pranchas/1025_3d.png: a = X - 385, Y da frente, chao 437; z = (343 - X do perfil) x .965. A bola flutua no desenho: no repouso ela encosta no chao e sobe na animacao."""
from astro import *
A = Argila(.00150, 437); g = A.g
bolha(g, 'cabeca', 'cranio', (0, 156, -8), 106, 88, 108, 10); bolha(g, 'cabeca', 'queixo', (0, 196, 4), 92, 50, 88, 26); bolha(g, 'cabeca', 'focinho', (0, 190, 66), 44, 32, 36, 30)
espinhos(A, 'cabeca', [((82, 160, -22), (154, 148, -78), 35), ((78, 201, -20), (150, 208, -70), 33)], 14)
g('cabeca', 'boca', [(0, 197, 150, 8.5, 17), (0, 197, 84, 7.5, 15)], 1.6, cava=True, ponta=.6, frente=(0, 1, 0))
tronco(A, 'orelha', [(52, 104, -34, 17, 15), (58, 78, -58, 26, 21), (65, 54, -82, 31, 24), (69, 37, -99, 26, 21), (71, 26, -109, 13, 11), (71.5, 23, -112, .5, .5)], 14, True, 3, (0, 0, 1))
ovo(A, 'bola', (0, 337, 0), 100, 100, 98, 30, 17)
aro = [(0, 258, 0)]; torno(A, 'colar', (0, 258, 0), [(-17, 66), (-17, 76), (-11, 84), (0, 87), (11, 84), (17, 76), (17, 66)], BX, 28)
ovo(A, 'pata', (75, 283, 46), 27, 25, 28, 14, 8, True)
RABO = [(0, 302, -50, 20), (8, 306, -72, 24), (34, 318, -98, 22), (74, 308, -124, 20.5), (116, 286, -148, 20.5), (152, 282, -166, 20.5), (176, 304, -176, 20.5), (180, 336, -174, 20), (170, 360, -164, 19)]
A.em('rabo'); C = curva(RABO, 3); A.tubo([tuple(q[:3]) for q in C], [q[3] for q in C], 12, False, 0); CAN = ((170, 358, -165), (124, 402, -112), 29); canhao_(A, 'r', *CAN, r0=.78, n=16, par=False, aba=.72)
A.k.update(cabeca=.0048); TRI = dict(cabeca=2800)
if __name__ == '__main__': foto(A, TRI, 1025, .78)
