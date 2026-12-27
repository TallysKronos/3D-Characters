"""Volume da Orvalatriz (1024), medido em dex/pranchas/1024_3d.png ampliada para 1600: a = X - 402, Y da frente, chao 497; perfil 1,037 maior: Y = 497 - (1043 - Yp) / 1,037 e z = (436 - Xp) / 1,037.
Oito cantos em cada telhado: so assim ha canto na beira de frente, de lado e a 45 graus. O canto da frente do telhado de baixo desce, em bico, sobre a cabeca."""
from orvalho import *
A = Argila(.0043, 497); g = A.g; UP = dict(frente=(0, 1, 0))
g('cabeca', 'cranio', [(0, 212, 108, 35, 28), (0, 213, 138, 32, 25), (0, 223, 164, 17, 14), (0, 229, 178, 7, 6)], 8, ponta=.75, **UP)
g('corpo', 'pescoco', [(0, 214, 96, 30, 24), (0, 244, 72, 28, 26), (0, 276, 44, 44, 42)], 14, 2); g('corpo', 'torso', [(0, 290, 34, 48, 44), (0, 318, 6, 56, 62), (0, 348, 4, 42, 48), (0, 378, 30, 18, 22)], 14, 2)
ang = lambda g: (g + 180) % 360 - 180; fr_ = lambda g: np.exp(-(ang(g) / 26) ** 2)
f1, b1 = telhado(A, 'telha', 46, lambda g: 123, lambda g: 87, 15, nv=5, per=5); f2, b2 = telhado(A, 'telhb', 100, lambda g: 186 + 10 * fr_(g), lambda g: 163 + 9 * fr_(g), 27, nv=7, per=5)
casca(A, 'forroa', [(99, 90, 90, -90), (110, 82, 82, -82), (120, 56, 56, -56), (126, .3, .3, -.3)], 20); casca(A, 'forrob', [(184, 132, 108, -136), (204, 130, 100, -132), (226, 104, 72, -114), (244, 58, 40, -66), (249, .3, 6, -6)], 24)
for t, b in (('frisoa', b1), ('frisob', b2)): A.em(t); A.tubo(b, [4.4, 4.4], 5, False, 0)
for i in range(8): g0 = i * 45; A.em('nerva'); A.tubo([f1(g0, s) - [0, 2, 0] for s in (0, .25, .5, .75, 1)], [3, 3], 4, False, 0); A.em('nervb'); A.tubo([f2(g0, s) - [0, 2, 0] for s in (.12, .3, .5, .75, 1)], [3.4, 3.4], 4, False, 0)
bola_(A, 'orbe', (0, 26, 0), 15.5, False, 12); torno(A, 'gola', (0, 43, 0), [(-4, 4), (-3, 10), (1, 12), (5, 9), (6, 4)], BX, 10)
for i in range(8):
    g0 = i * 45; o = V(np.sin(np.radians(g0)), 0, np.cos(np.radians(g0))); P, Q = f1(g0, 1), f2(g0, 1); bola_(A, 'canto', P - [0, 2, 0], 9.5, False, 8); pingente(A, 'gotaa', P + [0, 9, 0] + o * 3, 44, 11, False, 7); bola_(A, 'cantob', Q - [0, 2, 0], 10.5, False, 8)
    if i: pingente(A, 'gotab', Q + [0, 8, 0], 46, 11.5, False, 7); i in (2, 6, 4) and pingente(A, 'gotab', Q + [0, 48, 0], 50, 13, False, 7)
    m1, m2 = f1(g0 + 22.5, 1) * [.95, 1, .95], f2(g0 + 22.5, 1) * [.95, 1, .95]; [contas(A, 'fioa', x + [0, 6, 0], m1 + [0, 3, 0], 13, 3.6, 5) for x in (P, f1(g0 + 45, 1))]; pingente(A, 'gotaa', m1 + [0, 4, 0], 28, 7, False, 6)
    if i not in (0, 7): [contas(A, 'fiob', x + [0, 8, 0], m2 + [0, 4, 0], 20, 4.2, 6) for x in (Q, f2(g0 + 45, 1))]; pingente(A, 'gotab', m2 + [0, 4, 0], 40, 9.5, False, 6)
# cabeca: flor vermelha e petala de ouro de cada lado; gola de petalas brancas
petala(A, 'brinco', (32, 208, 104), (50, 238, 92), 11, 4, (1, 0, .5), True); laco_g(A, 'flor', (45, 212, 96), 16, (1, 0, .35), ((0, 1, .36), (72, 1, .36), (144, 1, .36), (216, 1, .36), (288, 1, .36)), True, .26)
for a, y, z, w in ((0, 300, 108, 12), (22, 296, 102, 12), (41, 284, 88, 12), (52, 268, 68, 11)): petala(A, 'gola_', (a * .28, 240, 98 - a * .25), (a, y, z), w, 4, (a * .02, -.2, 1), a > 0, .4, 7, 4)
# placas azuis: manto nas costas, folhas em volta do ventre
placa(A, 'manto', [(0, 238, 66), (0, 252, 10), (0, 270, -60), (0, 288, -122), (0, 298, -156)], 74, (0, 40), copa=.34, forma=((0, .45), (.3, .88), (.55, 1.), (.8, .62), (1., .03)))
for i, (L, w, p_) in enumerate((([(0, 292, 78), (0, 336, 82), (0, 372, 70), (0, 404, 50)], 42, False), ([(50, 292, 52), (66, 326, 50), (60, 356, 46), (46, 382, 40)], 34, True), ([(56, 292, -6), (76, 326, -16), (72, 354, -22), (60, 380, -30)], 36, True), ([(36, 292, -52), (48, 330, -76), (46, 362, -80), (38, 390, -78)], 32, True), ([(0, 290, -66), (0, 326, -90), (0, 358, -92), (0, 384, -84)], 34, False))): placa(A, f'folha{i}', L, w, (0, 4), p_)
bola_(A, 'cauda', (0, 408, 50), 6.5, False, 7); pingente(A, 'gotac', (0, 413, 50), 48, 13, False, 9); pingente(A, 'gotad', (46, 380, 40), 32, 8.5, True, 7); pingente(A, 'gotad', (60, 378, -30), 34, 8.5, True, 7); pingente(A, 'gotad', (38, 388, -78), 34, 8.5, True, 7)
tronco(A, 'lingua', [(0, 230, 168, 7, 5), (-20, 248, 200, 8, 6), (-62, 267, 236, 9, 7), (-108, 266, 270, 10, 8), (-136, 244, 286, 10, 8), (-130, 218, 282, 8, 6), (-104, 205, 262, 5, 4), (-86, 205, 248, .5, .5)], 9, False, 3)
for k, L in dict(a=((38, 312, 50), (70, 279, 150), (102, 362, 220), (118, 497, 262)), b=((46, 315, 30), (104, 280, 92), (152, 360, 140), (182, 497, 168)), c=((48, 315, -6), (145, 276, -12), (199, 360, -17), (237, 497, -20)), d=((38, 312, -42), (100, 279, -124), (148, 360, -180), (182, 497, -216))).items(): perna(A, k, *L, 7.8, 11.5, arco=9, capa=13)
A.k.update(cabeca=.0145, corpo=.026); TRI = dict(cabeca=1000, corpo=1100)
if __name__ == '__main__': foto(A, TRI, 1024, 2.3)
