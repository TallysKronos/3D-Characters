"""Volume do Mofofo (973), medido em dex/pranchas/973_argila.png: a = X - 365, Y da frente, chao 478; z = 400 - X do perfil."""
from bolor import *
A = Argila(.0016, 478); g = A.g
# chapeu de sino derretido: sobe na frente para mostrar o rosto, cai dos lados e atras
n = 56; w = np.linspace(0, 2 * np.pi, n + 1); w2 = np.linspace(0, 2 * np.pi - .003, n + 1); gr = lambda q: np.degrees(np.abs((q + np.pi) % (2 * np.pi) - np.pi))
beira = lambda q: I(gr(q), [0, 7, 28, 55, 85, 130, 180], [180, 194, 230, 296, 352, 372, 366]) + (38 * abs(np.cos(5.5 * q + .5)) ** .8 - 22) * np.minimum(gr(q) / 22, 1) + 4 * np.cos(4 * q + 1)
rr = lambda t: I(t, [0, .02, .06, .13, .25, .42, .60, .76, .90, 1], [0, .18, .31, .42, .505, .59, .71, .86, .975, 1.])
def pt(t, q, dr=0., dy=0.): r = rr(t) + dr; Y = 19 + (beira(q) - 19) * t + dy; return np.stack([r * 268 * np.sin(q), Y, 2 + r * 232 * np.cos(q)], 1)
A.em('chapeu'); A.grade(np.array([pt(t, w) for t in (.0005, .02, .06, .13, .25, .42, .60, .76, .90)] + [pt(1, w), pt(1, w, -.005, 14), pt(1, w, -.05, 22), pt(1, w, -.10, 17)]), False)
aberta(A, 'forro', [pt(1, w2, -.10, 17), pt(.9, w2, -.15, 18), pt(.7, w2, -.16, 16), pt(.45, w2, -.18, 20), pt(.2, w2, -.2, 24)], lambda q: V(-q[0], 60, -q[2]))
for d, L in ((-82, 92), (-47, 84), (84, 92), (-140, 74), (150, 80)): q = np.array([np.radians(d)]); pingo(A, pt(1, q, -.09, 18)[0], L, 24, 'gota')
g('corpo', 'corpo', [(0, 330, -10, 118, 112), (0, 410, -8, 138, 128)], 20, 2, ponta=.62)
g('rosto', 'rosto', [(0, 326, 112, 90, 84), (0, 344, 116, 92, 88)], 6, ponta=.94)
g('mao', 'mao', [(70, 428, 144, 59, 64), (72, 440, 146, 60, 64)], 3, ponta=.64); g('dedo', 'dedo', [(33, 434, 176, 31, 38), (35, 446, 176, 31, 38)], 2, ponta=.80)
C = (0, 330, -10)
lam(A, 'cabelo', [(4, 196, 150, 14, 5), (60, 224, 178, 42, 15), (112, 288, 158, 46, 17), (134, 358, 128, 34, 13), (122, 436, 116, .5, .5)], C); lam(A, 'cabelo', [(-2, 194, 156, 9, 4), (28, 218, 192, 28, 10), (66, 254, 200, 25, 9), (92, 306, 190, .5, .5)], C)
for t, Yp, k in ((72, 436, 50), (106, 426, 56), (140, 438, 58), (172, 420, 56)): s, c = np.sin(np.radians(t)), np.cos(np.radians(t)); lam(A, 'folha', [(s * 60, 226, -10 + c * 56, 16, 6), (s * 118, 290, -10 + c * 108, k, 13), (s * 146, 352, -10 + c * 134, k * .85, 12), (s * 150, Yp, -10 + c * 138, .5, .5)], C)
A.k.update(corpo=.0075, rosto=.006, mao=.0055, dedo=.0055); TRI = dict(corpo=420, rosto=420, mao=420, dedo=260)
if __name__ == '__main__': foto(A, TRI, 973, .80)
