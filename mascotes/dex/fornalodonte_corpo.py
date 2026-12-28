"""Volume do Fornalodonte (1044), medido em dex/pranchas/1044_3d.png: a = X - 384, Y da frente, chao 480; perfil Y = Yp - 514 e z = 400 - Xp; costas a = X - 1132."""
from pao import *
A = Argila(.0062, 480); g = A.g; D = Domo((0, 270, -58), (208, 224, 204), 2.3)
bolha(g, 'corpo', 'dorso', (0, 236, -58), 204, 184, 200, 10); bolha(g, 'corpo', 'ventre', (0, 312, 66), 106, 96, 118, 22); bolha(g, 'corpo', 'ventre', (0, 326, -60), 130, 92, 150, 20); g('corpo', 'pescoco', [(0, 214, 90, 84, 72), (0, 204, 178, 56, 48)], 18)
bolha(g, 'cabeca', 'cranio', (0, 196, 204), 54, 42, 50, 8); bolha(g, 'cabeca', 'cara', (0, 214, 216), 63, 38, 44, 10); g('cabeca', 'focinho', [(0, 208, 240, 38, 17), (0, 212, 274, 20, 12), (0, 219, 302, 10, 7)], 10, **UPF); g('cabeca', 'queixo', [(0, 251, 216, 33, 12), (0, 250, 254, 19, 9), (0, 248, 270, 13, 7)], 8, **UPF)
BO = [(229, 23), (234, 22), (239, 18), (244, 12)]; boca_d(g, 'cabeca', BO, 340, 214, 5)
lingua(A, 'lingua', [(0, 246, 208, 14, 6), (0, 240, 226, 15, 8), (0, 241, 250, 11, 7), (0, 244, 264, 7, 4), (0, 246, 268, .5, .5)], 10, 2); garra_(A, 'dente', [(16, 223, 262, 4.4, 3.4), (16, 228, 263, 3.6, 2.8), (16, 235, 262, .4, .4)], (0, 0, 1), True, 5, 1)
g('braco', 'ombro', [(118, 216, 30, 62, 68), (156, 246, 48, 62, 66), (190, 296, 80, 60, 62), (190, 350, 118, 58, 58), (184, 396, 146, 56, 50), (180, 430, 162, 58, 44)], 12, 2); bolha(g, 'braco', 'mao', (180, 432, 168), 66, 46, 54, 8)
g('perna', 'coxa', [(120, 316, -158, 78, 90), (152, 366, -166, 72, 80), (160, 418, -166, 52, 56), (162, 462, -160, 56, 62)], 14, 2, ponta=.4)
# garras: tres laminas de miolo por mao, que saem de cima e tocam o chao
for i, (a, b) in enumerate(((224, 240), (178, 180), (130, 116))): garra_(A, 'garra', [(a, 398, 190 - abs(i - 1) * 8, 20, 15), (a + (b - a) * .3, 400, 214 - abs(i - 1) * 8, 29, 21), (a + (b - a) * .7, 430, 240 - abs(i - 1) * 8, 25, 18), (b, 462, 254 - abs(i - 1) * 8, 13, 10), (b, 480, 258 - abs(i - 1) * 8, .5, .5)], (0, -1, .5), True, 8, 3)
for a in (130, 163, 196): garra_(A, 'unha', [(a, 458, -118, 18, 20), (a, 458, -98, 18, 20), (a, 466, -82, 11, 12), (a, 474, -76, .5, .5)], (0, -1, 0), True, 7, 2)
# braceletes: casca grossa em volta do antebraco, com quina no meio
BE = uni(V(-.04, .86, .50)); BC = V(188, 338, 112); w = np.linspace(0, 2 * np.pi, 17); bx = uni(np.cross(BE, (0, 0, 1.))); bx = bx if bx[0] > 0 else -bx; by = np.cross(BE, bx); by = by if by[2] > 0 else -by
br = lambda h, r: BC + BE * h + bx * (np.sin(w) * r)[:, None] + by * (np.cos(w) * r * .98)[:, None] - BE * (np.cos(w) * 14 - 8 * abs(np.sin(w)))[:, None] * (0 if h < 0 else -1.0)
A.em('bracel'); A.grade(np.array([br(-44, 56), br(-46, 72), br(-34, 81), br(20, 84), br(42, 82), br(46, 70), br(42, 58)]), True)
# escudo da testa, espinhos e bochechas
E = (0, 220, 120); laje(A, 'elmo', [[(-60, 98, 168), (0, 104, 192), (60, 98, 168)], [(-66, 124, 212), (0, 128, 254), (66, 124, 212)], [(-58, 166, 246), (0, 203, 290), (58, 166, 246)]], 18, False, 6, 3, E)
laje(A, 'espinho', [[(50, 146, 222), (92, 146, 160), (120, 154, 104)], [(58, 182, 222), (92, 190, 170), (122, 160, 104)]], 14, True, 4, 2, E); laje(A, 'bochecha', [[(63, 182, 214), (95, 186, 160)], [(67, 256, 210), (99, 240, 164)]], 13, True, 4, 2, E)
# tijolos de pao: grossos, com vao aceso entre eles
B = lambda tag, Q, v='p', esp=42, h=(4, 12): D.telha(A, tag, Q, v, esp, h, True, 5, cresce=1.05, conico=.05)
laje(A, 'ba', [[(-66, 60, 34), (0, 48, 34), (66, 60, 34)], [(-60, 122, 158), (0, 112, 170), (60, 122, 158)]], 34, False, 4, 4, D.c); laje(A, 'bb', [[(6, 14, 24), (6, 12, -40), (6, 28, -116)], [(112, 50, 32), (118, 50, -40), (114, 72, -110)]], 34, True, 4, 4, D.c)
D.telha(A, 'bc', [(72, 92, 14), (134, 104, -58), (164, 174, -20), (78, 158, 102)], 'r', 36, (2, 12), True, 5, 1.03, conico=.05); B('bd', [(-126, 58), (-204, 100), (-158, 164), (-76, 112)]); B('be', [(-90, 142), (-180, 196), (-146, 276), (-46, 212)]); B('bf', [(86, 138), (184, 200), (204, 284), (106, 234)], 'c')
B('bg', [(84, 182), (-30, 204), (-36, 284), (80, 264)], h=(16, 22)); B('bh', [(-44, 290), (-112, 312), (-116, 352), (-34, 338)], h=(2, 10), esp=30); B('bi', [(-190, 222), (-256, 262), (-244, 334), (-154, 292)], h=(4, 16))
C3 = lambda y0, w0, y1, w1, h0, h1: [[D.ct(x * w0, y0, h0) for x in (-1, 0, 1)], [D.ct(x * w1, y1, h1) for x in (-1, 0, 1)]]
laje(A, 'ca', C3(56, 64, 144, 78, 36, 42), 36, False, 4, 4, D.c); laje(A, 'cb', C3(152, 76, 246, 98, 36, 44), 36, False, 4, 4, D.c); laje(A, 'cc', C3(262, 122, 340, 90, 36, 44), 34, False, 4, 4, D.c)
# forno: arco de tijolos, porta, soleira e dobradicas, encostados na curva do ventre
fz = lambda a, Y: 66 + 118 * max(1 - abs(a / 107) ** 2.2 - abs((Y - 312) / 98) ** 2.2, .05) ** (1 / 2.2)
VC = 332; ar = lambda r, g_: (np.sin(np.radians(g_)) * r, VC - np.cos(np.radians(g_)) * r)
for i, (g0, g1) in enumerate(((2, 34), (37, 63), (66, 92))): laje(A, 'tijolo', [[(*ar(77, x), fz(*ar(70, x)) + 12) for x in (g0, (g0 + g1) / 2, g1)], [(*ar(57, x), fz(*ar(57, x)) + 12) for x in (g0, (g0 + g1) / 2, g1)]], 16, True, 4, 1, (0, 320, 0))
gr = lambda L, d: [[(a, Y, fz(a, Y) + d) for a in np.array([-1, -.5, 0, .5, 1]) * w_] for Y, w_ in L]
laje(A, 'porta', gr([(278, 20), (292, 40), (316, 53), (340, 55), (358, 55)], 7), 10, False, 8, 1, (0, 320, 0)); laje(A, 'soleira', gr([(358, 78), (376, 76)], 13), 16, False, 6, 1, (0, 320, 0)); bloco(A, 'dobra', (65, 345, fz(65, 345) + 15), (16, 12, 6), .3, True)
A.k.update(corpo=.052, cabeca=.021, braco=.034, perna=.040); TRI = dict(corpo=2400, cabeca=2200, braco=1500, perna=900)
if __name__ == '__main__': foto(A, TRI, 1044, 2.96)
