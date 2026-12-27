"""Volume do Bolsim (1017), medido em dex/pranchas/1017_3d.png ampliada para 1600: a = X - 392, Y da frente, chao 532; z = 385 - X do perfil (Y - 603). O laco sai na diagonal (+a, atras): bate com a frente e o perfil."""
from truque import *
A = Argila(.00092, 532); g = A.g
bolha(g, 'cabeca', 'cranio', (0, 252, 24), 131, 112, 116, 8); tronco(A, 'topete', [(0, 190, -40, 38, 50), (0, 140, -48, 41, 47), (0, 100, -36, 35, 37), (0, 66, -18, 24, 25), (0, 46, -8, 13, 14), (0, 38, -4, .8, .8)], 12, False, 3, (0, 0, 1))
orelha(A, 'orelha', (34, 142, 26), (128, 232, 6), (170, 70, 46), .5, .20, (.30, 0, 1), 7, .15)
torno(A, 'saco', (-4, 0, -2), [(312, 146), (330, 164), (365, 191), (400, 205), (432, 209), (465, 204), (495, 187), (518, 160), (530, 130), (532, 110), (532, .3)], BX, 28, False, .94)
def topo(z): return float(I(-z, (-180, -100, 0, 55, 105, 145, 175), (268, 258, 238, 208, 164, 134, 126)))
def aro(g_):
    s, c = SEN(g_), COS(g_); y = topo(175 * c * .98); q = lambda r, Y: V(-4 + r * s, Y, -2 + r * c * .98); return [q(.3, 380), q(128, 380), q(139, y + 40), q(146, y + 8), q(155, y - 1), q(166, y + 2), q(176, y + 16), q(179, y + 38), q(174, y + 62), q(166, y + 74), q(158, y + 84), q(156, max(y + 92, 338))]
A.em('borda'); A.grade(np.array([aro(x) for x in np.linspace(0, 360, 41)]).transpose(1, 0, 2), False)
N = (180, 290, -92); D = uni(V(1, 0, -.95)); O = (.69, 0, .72); q = lambda s, Y: tuple(V(N[0], Y, N[2]) + D * s)
petala(A, 'laco', q(4, 286), q(106, 226), 50, 15, O, cai=9); petala(A, 'laco', q(4, 300), q(100, 404), 50, 14, O, cai=5); ovo(A, 'lacon', N, 19, 29, 21, 12, 8)
A.k.update(cabeca=.0038); TRI = dict(cabeca=1700)
if __name__ == '__main__': foto(A, TRI, 1017, .56)
