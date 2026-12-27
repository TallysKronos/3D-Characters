"""Volume da Roncaboca (1030), medido em dex/pranchas/1030_3d.png: a = X - 401, Y da frente, chao 460; perfil: Y = Yp - 512 e z = 395 - Xp."""
from fole import *
A = Argila(.0024, 460); g = A.g
bolha(g, 'corpo', 'dorso', (0, 302, -46), 236, 192, 192, 14)
bolha(g, 'corpo', 'cabeca', (0, 192, 84), 110, 118, 146, 26); bolha(g, 'corpo', 'cabeca', (0, 326, 50), 136, 136, 156, 30)
bolha(g, 'corpo', 'olho', (82, 108, 56), 72, 71, 74, 12); bolha(g, 'corpo', 'olho', (80, 118, -8), 66, 62, 70, 16)
# a boca e pintada: um oval pequeno de fundo escuro, com a lingua embaixo

melao(A, 'melao', (147, 222, 78), (112, 121, 128), (.80, .10, -.60)); tronco(A, 'coto', [(214, 216, -6, 17, 17), (244, 212, -34, 18, 18), (262, 211, -46, 13, 13), (271, 211, -52, .5, .5)], 9, True, 2)
NL = (249, 246, -12); laco(A, 'laco', NL, [(309, 232, -82), (288, 330, -46)], [27, 25], 7, (.62, -.1, .55), 13)
g('pernas', 'pernaf', [(128, 318, 56, 50, 52), (134, 372, 84, 44, 44), (136, 410, 116, 38, 34), (134, 430, 142, 34, 22)], 9, 2); bolha(g, 'maos', 'mao', (133, 438, 158), 44, 21, 36, 6)
dedos_(g, 'maos', [((133 + x * .7, 438, 162), (133 + x, 441, 192 - abs(x) * .35), 18.5) for x in (-31, 0, 31)], 3.5)
g('pernas', 'canela', [(176, 408, -152, 42, 40), (190, 436, -120, 32, 20)], 8); bolha(g, 'pernas', 'coxa', (162, 385, -150), 70, 73, 71, 4); g('maos', 'pe', [(188, 442, -110, 36, 20), (204, 444, -70, 37, 17)], 5, **UPF); dedos_(g, 'maos', [((198 + x * .8, 444, -66), (210 + x * 1.1, 445, -40 - abs(x) * .3), 15.5) for x in (-26, 0, 26)], 3.5)
A.k.update(corpo=.0200, pernas=.0130, maos=.0100); TRI = dict(corpo=2400, pernas=1300, maos=2000)
if __name__ == '__main__': foto(A, TRI, 1030, 1.10)
