"""Volume do Tampim (989), medido em dex/pranchas/989_3d.png: a = X - 390, Y da frente, beira do sino em 418; z = 380 - X do perfil (Y - 510)."""
from campanula import *
A = Argila(.00185, 418)
torno(A, 'cupula', (0, 0, 0), [(178, 30), (180, 52), (190, 78), (208, 98), (236, 114), (270, 123), (305, 128), (350, 131)], n=26)
aro_(A, 'aro', (0, 378, 0), 78, 151, n=28, dentro=.86, q=.10, r1=155)
forro(A, 'forro', (0, 0, 0), [(414, 134), (404, 128), (340, 110), (290, 60), (280, .4)], n=20)
torno(A, 'gola', (0, 0, 0), [(158, .4), (159, 34), (166, 48), (178, 56), (190, 57), (194, 48)], n=18)
argola(A, 'argola', (0, 137, 0), 27, 11, n=14, m=8)
# olho grande: um tambor curto que encosta a iris na cupula
ZO = lambda a, Y: np.sqrt(np.maximum(I(Y, [178, 190, 208, 236, 270, 305, 350], [30, 78, 98, 114, 123, 128, 131]) ** 2 - a * a, 0)) + 13 * np.maximum(1 - (a / 64) ** 2 - ((Y - 279) / 55) ** 2, 0)                                    # o olho acompanha a curva da cupula
corda(A, 'orla', [(64 * np.sin(x), 279 - 54 * np.cos(x), ZO(64 * np.sin(x), 279 - 54 * np.cos(x)) + .5) for x in np.linspace(0, 2 * np.pi, 25)[:-1]], 3.2, False, 5, 1, True)
# haste listrada que sai de tras do ombro e termina na tampa
H = [(66, 214, -34), (86, 202, -46), (112, 188, -62), (142, 168, -84), (156, 138, -104), (150, 104, -116), (128, 78, -122), (112, 56, -124)]; mangueira(A, 'haste', H, [17, 17], 9)
torno(A, 'chapeu', (112, 0, -124), [(12, .4), (13, 12), (20, 19), (26, 22), (28, 48), (36, 62), (50, 66), (64, 62), (68, 54), (62, 34), (58, .4)], n=18)
disco(A, 'presilha', (17, 158, 0), (0, -1, 0), [(-4, 9), (6, 8), (9, 5), (10, .3)], 8)                # presilhas da argola: a unica peca em par
TRI = {}
if __name__ == '__main__': foto(A, TRI, 989, .80)
