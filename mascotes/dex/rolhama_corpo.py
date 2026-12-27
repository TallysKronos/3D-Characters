"""Volume da Rolhama (992), medido em dex/pranchas/992_3d.png: a = X - 405, Y da frente, chao 487; z = 405 - X do perfil (Y - 512)."""
from campanula import *
A = Argila(.0061, 487); PR = .90
torno(A, 'cupula', (0, 0, 0), [(118, 96), (128, 106), (142, 118), (160, 128), (178, 134), (200, 137)], n=30, r2=PR)
torno(A, 'tampo', (0, 0, 0), [(90, .4), (91, 56), (96, 74), (104, 92), (112, 106), (122, 110), (129, 106), (130, 92)], n=28, r2=PR)
aro_(A, 'aro', (0, 202, 0), 34, 140, n=32, r2=PR, dentro=.86, q=.09, r1=143, reb=18, rr=5., fase=.5); torno(A, 'fundo', (0, 0, 0), [(214, 138), (222, 128), (242, 100), (250, 60), (252, .4)], n=24, r2=PR)
chapa(A, 'trinco', (0, 160, 121), 72, 80, 16, 26, w1=78)
# capuz da frente e o grande sino inclinado
EB = uni(V(0, .94, .34)); CB = V(0, 222, 98); aro_(A, 'capuz', CB + EB * -2, 40, 74, EB, 24, False, 1., .8, .12, r1=80, reb=10, rr=4.5, fase=.5); torno(A, 'fundo', CB, [(-24, 60), (-20, 72), (10, 76), (20, 70)], EB, 20)
torno(A, 'sinob', CB, [(2, 34), (8, 44), (24, 50), (28, 50)], EB, 20); torno(A, 'sinoc', CB, [(28, 48), (60, 57), (92, 71), (104, 78)], EB, 24); aro_(A, 'sinob', CB + EB * 114, 28, 82, EB, 26, False, 1., .86, .14, r1=92); forro(A, 'forro', CB, [(126, 80), (118, 74), (80, 56), (40, 34), (38, .4)], EB, 20)
# pescoco e a cabeca em gota, com o olho virado para a frente
mangueira(A, 'haste', [(4, 100, 22), (8, 74, 32), (20, 46, 52), (48, 26, 84), (84, 26, 116), (116, 42, 146)], [20, 19, 18, 18], 10); CO = V(160, 63, 196)
tronco(A, 'cranio', [(104, 34, 134, 19, 18), (120, 43, 150, 25, 23), (140, 54, 172, 35, 32), (158, 62, 194, 42, 39), (164, 64, 206, 41, 38), (166, 64, 218, 36, 34), (167, 64, 227, 26, 24), (168, 64, 233, 13, 12), (168, 64, 235, .4, .4)], 18); ZO = lambda a, Y: 203 + 35.5 * np.sqrt(np.maximum(1 - ((a - 167) / 45) ** 2 - ((Y - 64) / 42) ** 2, .05)) + 8 * np.maximum(1 - ((a - 167) / 32) ** 2 - ((Y - 64) / 24) ** 2, 0)
corda(A, 'palpebra', [(CO[0] + 7 + 34 * np.sin(x), CO[1] + 1 - 26 * np.cos(x), ZO(CO[0] + 7 + 34 * np.sin(x), CO[1] + 1 - 26 * np.cos(x)) + 1) for x in np.linspace(0, 2 * np.pi, 19)[:-1]], 6.5, False, 6, 1, True)
pinga(A, 'gota', [(182, 97, 208, 54), (156, 97, 204, 32), (200, 88, 206, 20), (140, 86, 186, 16)], 6.5)
# lacos listrados: o grande no alto (-a) e um de cada lado, que alimenta a perna de tras
mangueira(A, 'laco', [(-44, 104, -56), (-60, 70, -82), (-88, 42, -116), (-128, 42, -156), (-160, 74, -186), (-160, 116, -186), (-132, 152, -150), (-104, 176, -104)], [17, 17], 10); mangueira(A, 'laco2', [(112, 200, -78), (140, 168, -124), (176, 154, -172), (210, 172, -214), (218, 212, -226), (202, 248, -204), (174, 268, -160)], [13.5, 13.5], 9, True)
# argolas, alavanca e pino no tampo
for c, g in (((92, 104, 26), 60), ((42, 86, 62), 20), ((46, 88, -58), -20)): argola(A, 'argola', c, 12.5, 5.2, g, True, 10, 6)
mangueira(A, 'pino', [(-34, 96, -26), (-35, 70, -27), (-36, 48, -28)], [4.6, 4.6], 6); torno(A, 'bola', (-34, 0, -26), [(74, 6), (78, 12), (90, 15), (98, 15)], n=10)
def esfera(tag, c, R, n, m, par): w = np.linspace(0, 2 * np.pi, n + 1); A.em(tag); A.grade(np.array([np.stack([c[0] + R * np.sin(p) * np.sin(w), c[1] - R * np.cos(p) * np.ones(n + 1), c[2] + R * np.sin(p) * np.cos(w)], 1) for p in np.linspace(.02, np.pi - .02, m)]), par)
esfera('bola', (-37, 38, -28), 16.5, 12, 8, False); esfera('ancora', (138, 262, -94), 62, 20, 12, True)
# pernas de pistao: colunas na frente, abertas atras
F = [('coxa', 'tubo', -.10, .55, 27, 27, 0), ('coxa', 'colar', .02, .15, 34, 33, 0), ('coxa', 'colar', .20, .39, 36, 39, 8), ('canela', 'tubo', .30, .74, 27, 27, 0), ('canela', 'colar', .51, .70, 42, 45, 8), ('pe', 'tubo', .62, 1.08, 38, 60, 0)]
B = [('coxa', 'colar', .00, .24, 35, 38, 7), ('canela', 'tubo', .10, .66, 27, 27, 0), ('canela', 'colar', .38, .60, 41, 45, 8), ('pe', 'tubo', .54, 1.08, 38, 60, 0)]
PF, PT = ((110, 226, 30), (140, 452, 31)), ((160, 262, -132), (205, 452, -176)); pistao(A, 'f', *PF, F, n=14); pistao(A, 't', *PT, B, n=14); base_(A, 'sapataf', (141, 31), 450, 487, 64, 73, n=20, rr=5.5); base_(A, 'sapatat', (206, -177), 450, 487, 64, 73, n=20, rr=5.5)
TRI = {}
if __name__ == '__main__': foto(A, TRI, 992, 2.95)
