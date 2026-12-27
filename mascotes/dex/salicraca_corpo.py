"""Volume da Salicraca (1012), medido em dex/pranchas/1012_3d.png: a = X - 415, Y da frente, chao 498; perfil: Y = Yp - 512 e z = 399 - Xp.
Tubos fixados na crista diagonal: um no centro, dois medios, dois baixos e quatro azuis pequenos nos vaos."""
from mare import *
A = Argila(.0070, 498); g = A.g; UP = dict(frente=(0, 1, 0))
def beira(g): g = abs((g + 180) % 360 - 180); return float(I(g, (0, 16, 34, 48, 66, 88, 108, 128, 146, 164, 180), (212, 226, 274, 262, 290, 270, 296, 276, 294, 292, 276)))
C = Concha(216, 262, -8, 134, beira)
C.cupula(A, 'casco', 36, 9); C.barra(A, 'barra', 15, 25, 84, 8, 1.07, 0, 0, .62, 24)
z1 = lambda g: .34 if g % 60 == 0 else .46; z2 = lambda g: .80 if g % 60 == 0 else .67
for i in range(6): p, q = 30 * i, 30 * (i + 1); C.risco(A, 'ouro', (p, z1(p)), (q, z1(q)), 6); C.risco(A, 'ouro', (p, z2(p)), (q, z2(q)), 6)
for p in range(0, 181, 30):
    if p % 60: C.risco(A, 'ouro', (p, .46), (p, .67), 6); C.no(A, 'no', p, .67, 14, 0, 9); C.no(A, 'ouro', p, .46, 11)
    else: C.risco(A, 'ouro', (p, .80), (p, .97), 6); C.no(A, 'no', p, .80, 13, 0, 9); C.no(A, 'ouro', p, .34, 11); C.risco(A, 'ouro', (p, .34), (p, .12), 6)
D = .70; Q = lambda a, h=0.: tuple(C.p(*C.onde(a, -8 - a * D), h)); crista_(A, C, D, 208, 54, 15, 18, -8)
T_ = lambda k, a0, Y0, a1, Y1, *r: tubo_(A, k, (a0, Y0, -8 - a0 * D), (a1, Y1, -8 - a1 * D), *r)
T_('c', 0, 150, 0, 14, 41, 51, 32, 8, False, 18, 1.12)
for k, s in (('d', 1), ('e', -1)): T_('m' + k, s * 98, 178, s * 137, 72, 33, 43, 28, 7, False, 16, 1.12); T_('b' + k, s * 166, 236, s * 219, 148, 27, 37, 24, 6, False, 14, 1.12); T_('p' + k, s * 54, 152, s * 66, 84, 14, 18, 14, 0, False, 10, 1.1, 'z'); T_('q' + k, s * 134, 202, s * 160, 142, 12, 15.5, 12, 0, False, 10, 1.1, 'z')
g('cabeca', 'cranio', [(0, 276, 150, 68, 44), (0, 270, 206, 78, 45), (0, 277, 256, 72, 40), (0, 288, 292, 46, 25), (0, 297, 320, 19, 12)], 14, 2, **UP); g('cabeca', 'queixo', [(0, 306, 200, 58, 22), (0, 306, 262, 38, 14)], 10, **UP); g('cabeca', 'testa', [(36, 246, 222, 22, 9), (54, 256, 196, 18, 11)], 8, **UP)
g('cabeca', 'pescoco', [(0, 304, 176, 76, 44), (0, 326, 140, 94, 60), (0, 336, 96, 106, 66)], 14, 2, **UP)
g('corpo', 'barriga', [(0, 326, 110, 118, 76), (0, 322, 20, 176, 80), (0, 322, -90, 180, 82), (0, 318, -190, 130, 70)], 16, 2, **UP)
for k, L, c, e, u in (('f', [(84, 326, 34, 14, 12), (112, 332, 52, 52, 48), (152, 364, 92, 63, 53), (204, 410, 156, 55, 43), (252, 456, 220, 36, 27), (284, 486, 264, 14, 9), (291, 495, 274, 3, 3)], (116, 328, 56), (.62, .50, .62), (.52, -.66, .28)), ('t', [(78, 322, -128, 14, 12), (98, 328, -142, 50, 46), (128, 360, -180, 59, 49), (164, 408, -236, 51, 39), (192, 454, -284, 33, 24), (208, 484, -314, 13, 8), (212, 493, -321, 3, 3)], (104, 324, -146), (.52, .55, -.62), (.52, -.66, -.30))):
    folha(A, 'nada' + k, L, u, 12); torno(A, 'manga' + k, c, [(-26, 34), (-20, 50), (0, 56), (16, 57), (24, 51), (22, 38)], e, 14, True, .82)
    P = curva(L, 3)[:, :3]; n = uni(V(*u))
    for i, r in ((6, 11), (8, 14), (10, 11)): bola_(A, 'conta', tuple(P[i] + n * (I(i / 3, range(7), [q[4] * 1.22 for q in L]) - 5)), r, True, 7)
A.k.update(cabeca=.0230, corpo=.0380); TRI = dict(cabeca=2000, corpo=1400)
if __name__ == '__main__': foto(A, TRI, 1012, 3.75)
