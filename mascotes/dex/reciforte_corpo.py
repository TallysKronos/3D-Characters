"""Volume do Reciforte dos sifoes (1011; o caranguejo 180 e outro), medido em dex/pranchas/1011_3d.png: a = X - 387, Y da frente, chao 483; perfil: Y = Yp - 512 e z = 380 - Xp."""
from mare import *
A = Argila(.0040, 483); g = A.g; UP = dict(frente=(0, 1, 0))
def beira(g): g = abs((g + 180) % 360 - 180); return float(I(g, (0, 25, 50, 90, 135, 180), (258, 276, 298, 308, 300, 296)))
C = Concha(194, 222, 0, 158, beira)
C.cupula(A, 'casco', 32, 8); C.barra(A, 'espuma', 28, 24, 100, 8, 1.04, 20, .46)
for i in range(6):                                                         # treliça: zigue-zague de nos altos e baixos
    p, q = 30 * i, 30 * (i + 1); s = lambda g: .56 if g % 60 == 0 else .68
    C.risco(A, 'ouro', (p, s(p)), (q, s(q)), 5.4)
for p in range(0, 181, 30): C.no(A, 'ouro', p, .56 if p % 60 == 0 else .68, 10.5); C.risco(A, 'ouro', (p, .56 if p % 60 == 0 else .68), (p, .98 if p % 60 or p in (0, 180) else .28), 5.4)
C.risco(A, 'ouro', (0, .56), (0, .25), 5.4)
for p, h, r in ((29, 46, 9), (151, 40, 9)): c = C.p(p, 1, 14); A.em('pinga'); A.tubo([c + V(0, 2, 0), c + V(0, h * .5, 2), c + V(0, h * .82, 2), c + V(0, h, 2)], [r * 1.5, r * .8, r, 1], 7, True, 2)
D = .70; Q = lambda a, h=0.: tuple(C.p(*C.onde(a, -a * D), h)); crista_(A, C, D, 190, 58, 17, 14)
tubo_(A, 'c', (0, 182, 0), (0, 18, 0), 41, 57, 36, 8, False, 18, 1.22)
for k, s in (('d', 1), ('e', -1)): tubo_(A, k, (s * 106, 212, -s * 106 * D), (s * 143, 112, -s * 143 * D), 31, 46, 30, 6, False, 16, 1.2)
g('cabeca', 'cranio', [(0, 322, 150, 64, 48), (0, 324, 204, 80, 55), (0, 330, 252, 75, 50), (0, 338, 284, 50, 31)], 14, 2, **UP); g('cabeca', 'bico', [(0, 350, 268, 46, 21), (0, 347, 296, 22, 12)], 10, **UP); g('cabeca', 'pescoco', [(0, 336, 150, 62, 44), (0, 346, 90, 88, 56)], 16, **UP)
g('corpo', 'barriga', [(0, 338, 130, 116, 74), (0, 340, 40, 166, 88), (0, 340, -80, 168, 88), (0, 334, -160, 120, 72)], 16, 2, **UP)
folha(A, 'nadaf', [(98, 344, 34, 14, 12), (114, 348, 42, 48, 44), (150, 368, 66, 62, 53), (190, 408, 100, 54, 42), (222, 450, 136, 34, 25), (238, 474, 156, 13, 8), (241, 481, 160, 3, 3)], (.55, -.62, .32), 12)
folha(A, 'nadat', [(94, 340, -128, 14, 12), (106, 344, -140, 46, 42), (130, 366, -172, 58, 48), (156, 408, -212, 50, 38), (174, 448, -248, 32, 23), (184, 472, -268, 12, 8), (186, 479, -272, 3, 3)], (.55, -.62, -.36), 12)
A.k.update(cabeca=.0145, corpo=.0225); TRI = dict(cabeca=1300, corpo=1400)
if __name__ == '__main__': foto(A, TRI, 1011, 2.05)
