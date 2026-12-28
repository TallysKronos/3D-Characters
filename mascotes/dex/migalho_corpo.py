"""Volume do Migalho (1041), medido em dex/pranchas/1041_3d.png: a = X - 405, Y da frente, chao 458; perfil Y = Yp - 508 e z = 395 - Xp. Duas metades de pele: a de +a tem a mordida."""
from pao import *
A = Argila(.0014, 458); g = A.g; 
BO = [(292, 36), (302, 36), (312, 35), (322, 33), (332, 30), (342, 26), (351, 20), (358, 12)]
for P in ('corpo', 'outro'):
    e = P == 'corpo'
    g(P, 'pao', [(0, 32, -4, 7, 7), (0, 54, -4, 38, 36), (0, 80, -4, 78, 74), (0, 106, -4, 116, 110), (0, 133, -4, 150, 146), (0, 160, -4, 176, 172), (0, 200, -4, 202, 198), (0, 260, -4, 218, 218), (0, 310, -4, 221, 224), (0, 370, -4, 214, 217), (0, 430, -4, 200, 207), (0, 452, -4, 184, 192)], 6, 2, ponta=.12)
    bolha(g, P, 'cara', (0, 288, 92), 150, 116, 124, 30); g(P, 'focinho', [(0, 278, 180, 42, 26), (0, 276, 226, 26, 18)], 16, **UPF); g(P, 'queixo', [(0, 374, 184, 34, 12), (0, 368, 220, 18, 10)], 12, **UPF); bolha(g, P, 'bochecha', (116, 306, 132), 62, 46, 66, 26)
    boca_d(g, P, BO, 330, 176)
    # mordida: tres dentadas que descem do pico para tras
    bolha(g, P, 'morde', (0, 34, -62), 42, 44, 44, 2, cava=True); bolha(g, P, 'morde', (0, 66, -124), 50, 56, 56, 2, cava=True)
    if e: [g(P, 'morde', [(a, Y, 78, r, r), (a, Y, -60, r, r)], 2, cava=True, **UPF) for a, Y, r in ((51, 22, 42), (104, 74, 58), (160, 116, 38))] + [bolha(g, P, 'morde', c, r, r, r, 2, cava=True) for c, r in (((100, 76, -104), 78), ((60, 112, -158), 46), ((140, 124, -120), 40))]
lingua(A, 'lingua', [(0, 358, 172, 27, 13), (0, 341, 190, 29, 17), (0, 343, 214, 24, 15), (0, 351, 229, 15, 11), (0, 358, 235, .5, .5)], 12, 2)
ovo(A, 'pata', (136, 410, 128), 58, 50, 66, 16, 9, True); ovo(A, 'coxinha', (118, 392, 84), 22, 22, 22, 6, 4, True); ovo(A, 'patat', (178, 431, -140), 40, 28, 42, 12, 7, True)
TRI = dict(corpo=5200); torta(A, 'corpo', 'outro', 5200, .0088)
if __name__ == '__main__': foto(A, TRI, 1041, .66)
