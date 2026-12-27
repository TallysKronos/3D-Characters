"""Volume do Trovocal (1032), medido em dex/pranchas/1032_3d.png: a = X - 407, Y da frente, chao 487; perfil: Y = Yp - 512 e z = 400 - Xp."""
from fole import *
A = Argila(.0062, 487); g = A.g
bolha(g, 'corpo', 'dorso', (0, 334, 122), 134, 160, 112, 20); bolha(g, 'corpo', 'dorso', (0, 308, 10), 208, 190, 190, 40); bolha(g, 'corpo', 'dorso', (0, 340, -118), 240, 158, 164, 50)
bolha(g, 'corpo', 'papo', (0, 226, 160), 40, 66, 92, 24)
bolha(g, 'corpo', 'cranio', (0, 132, 96), 86, 40, 118, 24); bolha(g, 'corpo', 'cranio', (0, 142, 168), 46, 44, 80, 18); bolha(g, 'corpo', 'olho', (45, 117, 174), 40, 37, 44, 7); bolha(g, 'corpo', 'olho', (48, 120, 76), 47, 38, 76, 10)
# a boca e pintada, como na Roncaboca
C0, N0, C1, N1 = (94, 186, 152), (.72, .0, .69), (203, 160, 192), (.25, -.02, .97)
corneta(A, '', C0, N0, C1, N1, 60, 146, r2=.80); e0 = uni(V(*N0)); aro_(A, 'aro', V(*C0) - e0 * 2, 22, 78, N0, 24, True, 1., .8, .30)
LB = (64, 254, 236); laco(A, 'laco', LB, [(97, 252, 240), (31, 252, 240), (88, 284, 234), (40, 284, 234)], [14, 14, 8, 8], 5, (0, 0, 1), 9); borla_(A, 'borla', (64, 266, 236), 66, 17); cordao(A, 'cordao', [(64, 254, 232), (72, 238, 206), (84, 226, 170)], 4.5)
g('pernas', 'pernaf', [(146, 280, 78, 62, 66), (142, 344, 110, 52, 54), (128, 404, 152, 42, 42), (114, 446, 186, 40, 31)], 12, 2); bolha(g, 'maos', 'mao', (111, 462, 194), 52, 23, 36, 8)
dedos_(g, 'maos', [((111 + x * .75, 462, 200), (111 + x, 466, 232 - abs(x) * .32), 19.5) for x in (-49, -17, 17, 49)], 4)
g('pernas', 'canela', [(188, 420, -160, 62, 60), (198, 456, -112, 46, 26)], 10); bolha(g, 'pernas', 'coxa', (184, 380, -142), 86, 102, 114, 5); g('maos', 'pe', [(196, 466, -96, 50, 21), (216, 468, -44, 46, 18)], 7, **UPF); dedos_(g, 'maos', [((206 + x * .8, 466, -44), (220 + x, 468, -14 - abs(x) * .3), 18.5) for x in (-35, 0, 35)], 4)
A.k.update(corpo=.0480, pernas=.0360, maos=.0240); TRI = dict(corpo=3400, pernas=2200, maos=2600)
if __name__ == '__main__': foto(A, TRI, 1032, 3.1)
