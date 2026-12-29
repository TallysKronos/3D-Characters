"""Volume do Tigre de Basalto (1057), medido em refs/opus-22/16-Tigre-de-Basalto/prancha3d.png: a = X - 388, Y da frente, chao 466; perfil Y = (Yp - 506) / 1.066 + 12 e z = (410 - Xp) / 1.066.
Punho direito (-a) apoiado no chao, esquerdo (+a) erguido. Manoplas: aneis de colunas de basalto com a lava aparecendo nos cortes."""
from batuque import *
from cofre import ovo, anel, viga
A = Argila(.0046, 466); g = A.g
# ---- cabeca: bocarra aberta em repouso
g('cabeca', 'cranio', [(0, 88, 92, 30, 24), (0, 99, 99, 39, 32), (0, 116, 102, 42, 36), (0, 136, 98, 40, 34), (0, 160, 88, 36, 28)], 8, 2, ponta=.35)
g('cabeca', 'focinho', [(0, 112, 128, 28, 15), (0, 119, 146, 29, 15), (0, 123, 158, 25, 13), (0, 124, 167, 15, 9)], 6, **UPF, ponta=.6)
g('cabeca', 'cenho', [(11, 101, 134, 10, 6), (24, 100, 127, 11, 6), (33, 98, 114, 8, 5)], 5, 2, par=True)
g('cabeca', 'queixo', [(0, 180, 100, 24, 12), (0, 184, 118, 22, 11), (0, 185, 132, 17, 9), (0, 185, 140, 9, 6)], 6, **UPF, ponta=.6)
g('cabeca', 'barba', [(0, 184, 126, 15, 11), (0, 196, 124, 8, 7), (0, 205, 122, 1, 1)], 5)
# ---- corpo inclinado para a frente
g('corpo', 'tronco', [(0, 172, 44, 46, 38), (0, 190, 42, 80, 48), (0, 214, 38, 86, 56), (0, 240, 30, 70, 52), (0, 266, 18, 55, 45), (0, 292, 4, 58, 45), (0, 316, 0, 58, 43), (0, 332, 0, 40, 34)], 12, 2)
g('corpo', 'coxa', [(40, 300, 2, 36, 40), (68, 318, 10, 43, 45), (88, 342, 10, 41, 42), (92, 364, -6, 32, 34), (92, 384, -30, 25, 29), (94, 402, -40, 22, 25), (98, 424, -34, 27, 29)], 9, 2, par=True)
bolha(g, 'corpo', 'pe', (106, 446, -16), 45, 20, 45, 9)
for a, z, r in ((78, 16, 17), (108, 24, 18), (138, 16, 17)): g('corpo', 'dedo', [(a * .96 + 4, 446, z - 22, r, 18), (a, 449, z - 2, r, 17), (a + 1, 453, z + 9, r * .8, 13)], 5, 2, **UPF, par=True)
# ---- boca
ovo(A, 'goela', (0, 157, 100), 23, 23, 20, 14, 8, False); ovo(A, 'nariz', (0, 116, 166), 13, 7, 7, 10, 7, False)
tronco(A, 'lingua', [(0, 172, 104, 14, 6), (0, 169, 120, 14, 6), (0, 172, 132, 10, 5), (0, 175, 138, .5, .5)], 9, False, 3, (0, 1, 0))
def dente(tag, c, h, r): x, Y, z = c; s = 1 if h > 0 else -1; tronco(A, tag, [(x, Y - s * 4, z, r, r), (x, Y, z, r, r), (x * 1.02, Y + h * .55, z + 1.5, r * .62, r * .62), (x * 1.02, Y + h, z + 1, .4, .4)], 7, True, 2, (0, 0, 1))
dente('dentec', (11, 134, 158), 10, 3.6); dente('dentec', (4, 134, 163), 5, 2.4); dente('denteb', (11.5, 179, 132), -13, 4); dente('denteb', (4.5, 180, 136), -5, 2.4)
tronco(A, 'sabre', [(23, 124, 146, 8, 9), (24, 134, 150, 8, 9), (25, 158, 152, 7.4, 8.4), (24.5, 184, 146, 5.6, 6.4), (22, 206, 136, 2.6, 3), (20.5, 214, 131, .4, .4)], 10, True, 3, (0, 0, 1))
def placa(tag, L, esp, par=False):
    L = np.array(L, float); c = L.mean(0); n = uni(np.cross(L[1] - L[0], L[2] - L[0])); n = n if n[2] > 0 else -n; L = np.r_[L, L[:1]]; A.em(tag); A.grade(fora_(np.array([c + (L - c) * s + n * k * esp for k, s in ((-1, .02), (-1, .9), (-.6, 1), (.6, 1), (1, .9), (1, .02))])), par)
placa('gema', [(0, 88, 135), (8.5, 99.5, 142), (0, 111, 149), (-8.5, 99.5, 142)], 4.2)
tronco(A, 'orelha', [(34, 98, 106, 13, 6), (41, 89, 105, 15.5, 7), (47, 79, 103, 12.5, 5.5), (50, 72, 102, 3, 2)], 11, True, 3, (.25, 0, 1))
def mecha(L, w, tag='juba', par=True, chato=.5, cima=(0, 0, 1), n=7): w = w * (1.22 if tag in ('juba', 'nuca') else 1); W = np.interp(np.linspace(0, 1, len(L)), [0, .33, .67, 1], [w * .8, w, w * .62, .01]); tronco(A, tag, [(*q, max(k, .5), max(k * chato, .5)) for q, k in zip(L, W)], n, par, 2, cima)
# bigodes de pelo creme nas bochechas
for L, w in ([[(26, 122, 126), (42, 124, 120), (56, 127, 108), (70, 126, 98)], 12], [[(26, 136, 124), (42, 142, 115), (55, 148, 104), (68, 151, 94)], 13], [[(25, 152, 118), (38, 162, 109), (47, 172, 100), (54, 183, 92)], 12]): mecha(L, w, 'bochecha')
# ---- juba: massa por baixo e labaredas por cima, das pontas de cima ate as costas
ovo(A, 'jubam', (0, 132, 58), 56, 66, 54, 14, 9, False)
for L, w in ([[(26, 84, 84), (40, 66, 74), (52, 58, 60), (50, 40, 50)], 17], [[(38, 92, 74), (56, 84, 62), (72, 78, 48), (74, 58, 40)], 16], [[(44, 108, 70), (64, 106, 58), (82, 106, 46), (92, 86, 36)], 16], [[(46, 126, 72), (68, 130, 60), (86, 130, 48), (96, 114, 38)], 16], [[(44, 144, 80), (62, 152, 74), (76, 160, 66), (88, 156, 56)], 17], [[(38, 160, 92), (52, 176, 90), (58, 192, 84), (54, 210, 76)], 17], [[(26, 176, 96), (36, 192, 98), (38, 206, 94), (32, 222, 86)], 15]): mecha(L, w)
for L, w, par in ([[(0, 92, 116), (-8, 70, 104), (-4, 46, 82), (14, 18, 62)], 21, False], [[(20, 94, 112), (26, 76, 100), (38, 60, 82), (36, 38, 66)], 15, True], [[(20, 80, 70), (26, 58, 48), (28, 50, 20), (30, 30, 2)], 19, True], [[(0, 78, 50), (0, 60, 16), (-2, 60, -14), (-4, 42, -38)], 22, False], [[(36, 96, 44), (48, 84, 16), (54, 88, -12), (60, 72, -34)], 18, True], [[(18, 90, 20), (22, 84, -18), (24, 96, -48), (30, 92, -74)], 21, True], [[(46, 122, 40), (60, 122, 10), (66, 134, -16), (74, 134, -40)], 19, True], [[(0, 104, 14), (0, 108, -34), (0, 132, -62), (4, 150, -84)], 25, False], [[(28, 120, 10), (34, 128, -30), (38, 150, -52), (42, 164, -72)], 22, True], [[(48, 148, 34), (58, 158, 4), (58, 178, -14), (62, 194, -34)], 19, True], [[(14, 146, -10), (17, 164, -40), (18, 188, -48), (22, 206, -62)], 21, True], [[(32, 160, 6), (38, 180, -16), (36, 202, -22), (38, 218, -34)], 18, True], [[(0, 170, -14), (0, 192, -36), (0, 216, -34), (-2, 244, -30)], 20, False]): mecha(L, w, 'nuca', par, .55, (0, 0, -1))
# ---- peito de pelo creme
for L, w in ([[(16, 206, 88), (38, 208, 90), (58, 206, 82), (80, 200, 70)], 13], [[(14, 222, 92), (36, 228, 88), (56, 232, 78), (76, 232, 62)], 13], [[(12, 240, 88), (30, 248, 82), (46, 256, 70), (60, 260, 56)], 12], [[(8, 262, 72), (22, 272, 66), (32, 284, 56), (38, 296, 46)], 11]): mecha(L, w, 'peito')
mecha([(0, 196, 100), (0, 218, 98), (0, 236, 92), (0, 256, 84)], 20, 'peito', False); mecha([(0, 268, 66), (0, 296, 56), (0, 326, 50), (3, 358, 42)], 21, 'peito', False); mecha([(12, 280, 60), (15, 300, 53), (16, 318, 48), (13, 334, 44)], 12, 'peito')
# ---- asas de lona em duas varas com bolas
B1, B2, PT, CA, RZ = V(88, 160, 14), V(162, 50, -50), V(294, 10, -206), V(224, 98, -128), V(100, 172, -8)
vara = curva(np.array([B1, V(126, 104, -16), B2, V(226, 24, -124), PT]), 6); corda(A, 'vara', [tuple(q) for q in vara[::2]], [5, 5, 5, 5, 5, 4.4, 3.6, 3, 2.2, 1.4, .8, .4, .3], True, 7, 1)
corda(A, 'alca', [(8, 238, 106), (30, 216, 104), (54, 192, 96), (76, 170, 64), tuple(B1)], 5.6, True, 7, 3); corda(A, 'alcat', [tuple(B1), (88, 170, -14), (74, 192, -22), (60, 212, -20)], 4.4, True, 7, 3)
for c, r in ((B1, 12), (B2, 11)): t = uni(B2 - B1) if r == 12 else uni(V(1, -.75, -1)); ovo(A, 'bolav' if r == 12 else 'bolat', tuple(c), r, r, r, 12, 8, True); [anel(A, 'aneisv' if r == 12 else 'aneist', tuple(c + t * h), tuple(t), r * .74, r * .34, True, 12, 5) for h in (-r * .62, r * .62)]
baixo = np.r_[[RZ + (CA - RZ) * u + V(-6, -14, 4) * np.sin(np.pi * u) for u in np.linspace(0, 1, 8)], [CA + (PT - CA) * u + V(-9, -10, 4) * np.sin(np.pi * u) for u in np.linspace(0, 1, 6)[1:]]]; s_ = np.linspace(0, 1, 13); L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(vara, axis=0), axis=1))]; L_ /= L_[-1]; alto = np.stack([I(s_, L_, vara[:, i]) for i in range(3)], 1); bx = np.stack([I(s_, np.linspace(0, 1, 13) if len(baixo) == 13 else np.linspace(0, 1, len(baixo)), baixo[:, i]) for i in range(3)], 1)
no_ = uni(np.cross(PT - B1, CA - B1)); A.em('vela'); A.grade(np.array([[a_ * (1 - v) + b_ * v + no_ * 7 * np.sin(np.pi * v) * np.sin(np.pi * min(u * 1.1, 1)) for v in np.linspace(0, 1, 6)] for u, a_, b_ in zip(s_, alto, bx)]), True, 2)
# ---- laco verde
NO_ = V(8, 244, 108); f_ = V(0, 0, 1)
for e in (1, -1): corda(A, 'laco', [tuple(NO_ + V(e * x, y, z)) for x, y, z in ((3, 0, 4), (15, -11, 6), (27, -9, 3), (29, 2, 1), (19, 9, 4), (6, 5, 6))], 4.6, False, 7, 3, True); tronco(A, 'pontal', [(*(NO_ + V(e * 3, 4, 2)), 4, 3), (*(NO_ + V(e * 9, 24, 1)), 7, 4), (*(NO_ + V(e * 14, 50, -4)), 10, 5), (*(NO_ + V(e * 14.4, 53, -4)), 8, 4)], 8, False, 2, (0, 0, 1))
ovo(A, 'laco', tuple(NO_ + V(0, 1, 5)), 9.5, 9, 8, 10, 7, False)
# ---- rabo, unhas dos pes e bracos
tronco(A, 'rabo', [(0, 290, -34, 12, 12), (14, 300, -56, 16, 16), (42, 306, -74, 19, 19), (70, 296, -86, 18, 18), (88, 276, -92, 11, 11), (94, 254, -94, .5, .5)], 10, False, 3); mecha([(40, 308, -76), (60, 316, -84), (80, 312, -92), (102, 298, -96)], 13, 'rabop', False, .8); mecha([(0, 292, -40), (0, 316, -50), (0, 336, -48), (0, 358, -40)], 15, 'rabob', False, .6)
for a, z, x in ((76, 20, -2), (108, 28, 0), (142, 20, 4)): tronco(A, 'unha', [(a, 442, z - 8, 11, 11), (a, 444, z + 5, 12, 12), (a + x * .6, 453, z + 18, 8.5, 9), (a + x, 465, z + 28, .5, .5)], 8, True, 2, (0, -1, 0))
OD, CD, MD = (-86, 192, 30), (-122, 232, 58), (-134, 250, 80); OE, CE, ME = (86, 192, 26), (122, 246, 4), (150, 264, 2)
tronco(A, 'bracoD', [(-48, 190, 34, 34, 34), (-82, 188, 32, 42, 42), (-106, 206, 40, 37, 37), (-120, 228, 56, 30, 30), (-134, 250, 80, 28, 28), (-142, 276, 92, 24, 24)], 13, False, 3)
tronco(A, 'bracoE', [(48, 190, 34, 34, 34), (82, 188, 28, 42, 42), (106, 212, 18, 37, 37), (122, 242, 6, 31, 31), (146, 262, 2, 28, 28), (166, 240, 2, 24, 24)], 13, False, 3)
for x, y, z, dx, dy, dz in ((-104, 236, 82, -8, 26, 14), (-112, 222, 86, -22, 24, 10), (-140, 226, 62, -20, 18, 8)): mecha([(x, y, z), (x + dx * .35, y + dy * .35, z + dz * .35), (x + dx * .7, y + dy * .7, z + dz * .7), (x + dx * 1.5, y + dy * 1.5, z + dz * 1.5)], 13, 'tufo', False)
# ---- manoplas
def coluna(tag, c0, c1, r, k=6, giro=0., pontas=(.5, .5)):
    """Coluna de basalto: prisma de k lados com as duas bocas chanfradas, facetas vivas."""
    c0, c1 = V(*c0), V(*c1); L = np.linalg.norm(c1 - c0); d = (c1 - c0) / L; u = uni(np.cross(d, V(.21, .3, .93))); v = np.cross(d, u); q = np.radians(giro) + np.linspace(0, 2 * np.pi, k + 1); R = lambda h, s: [c0 + d * h + (u * np.cos(x) + v * np.sin(x)) * r * s for x in q]; e0, e1 = r * pontas[0] * .5, r * pontas[1] * .5; F = [R(0, .02), R(0, .72), R(e0, 1.), R(L - e1, 1.), R(L, .72), R(L, .02)]; m_ = (c0 + c1) / 2
    for a, b in zip(F, F[1:]):
        for i in range(k): G = np.array([[a[i], a[i + 1]], [b[i], b[i + 1]]]); f = np.cross((G[0, 1] - G[0, 0] + 1e-7) * [1, -1, 1], (G[1, 0] - G[0, 0]) * [1, -1, 1]); w = (G.reshape(-1, 3).mean(0) - m_) * [1, -1, 1]; A.em(tag); A.grade(G[:, ::-1] if f @ w > 0 else G, False)
FX = (11.5, 6.6)
def manopla(l, P0, P1, frente, C, n, topo, gira=0., lava=9., zg=1., piso=None):
    """C = [(altura no eixo, raio lado, raio frente)] em cada corte; entre dois cortes vai um anel de n colunas; topo = quanto cada coluna de cima sobra."""
    P0, P1 = V(*P0), V(*P1); d = uni(P1 - P0); fr = V(*frente); fr = uni(fr - d * (fr @ d)); la = np.cross(d, fr); q = np.radians(gira) + np.linspace(0, 2 * np.pi, n + 1)[:-1]; em = lambda h, k, s, ra, rb: P0 + d * h + (la * np.cos(q[k]) * ra + fr * np.sin(q[k]) * rb) * s
    zig = lambda i, k: 0. if i in (0, len(C) - 1) else ((9 if (k + i) % 2 else -9) + (3, -2, 0, 2, -3, 1)[(k + 2 * i) % 6]) * zg
    for i, ((h0, a0, b0), (h1, a1, b1)) in enumerate(zip(C, C[1:])):
        for k in range(n):
            rc = np.pi * (a0 + b0 + a1 + b1) / 4 / n * 1.22; s = lambda a, b: 1 - rc * .62 / ((a + b) / 2); z0 = h0 + zig(i, k) + (lava / 2 if i else -topo[k % len(topo)]); z1 = h1 + zig(i + 1, k) - (lava / 2 if i < len(C) - 2 else 0); p0, p1 = em(z0, k, s(a0, b0), a0, b0), em(z1, k, s(a1, b1), a1, b1); p1 = p1 if piso is None or i < len(C) - 2 else p1 + d * (piso - rc * .42 - p1[1]) / d[1]; coluna('colE' if l == 'E' else 'colD', p0, p1, rc, 6, 30 + 17 * k, (.9 if not i else .3, .3 if i < len(C) - 2 else .9))
    H = np.array([c[0] for c in C]); hs = np.linspace(H[0] + 6, H[-1] - 8, 9); w = np.linspace(0, 2 * np.pi, 17); G = np.array([[P0 + d * h + (la * np.cos(x) * I(h, H, [c[1] for c in C]) + fr * np.sin(x) * I(h, H, [c[2] for c in C])) * .86 for x in w] for h in hs]); G = np.concatenate([(P0 + d * hs[0]) * np.ones((1, 17, 3)), G, (P0 + d * hs[-1]) * np.ones((1, 17, 3))]); A.em('lava' + l); A.grade(fora_(G), False)
    for i in range(1, len(C) - 1):                                         # faixa de lava em zigue-zague, rente a pedra, passando pelos cortes das colunas
        h, a, b = C[i]; a += FX[0]; b += FX[0]; hk = [h + zig(i, k) for k in range(n)]; R = [em(hk[k % n] + dh, k % n, s_, a, b) for dh, s_ in ((-FX[1], .80), (-FX[1], 1.), (FX[1], 1.), (FX[1], .80)) for k in range(n + 1)]; A.em('faixa' + l); A.grade(fora_(np.array(R).reshape(4, n + 1, 3)), False)
    return d, fr, la
manopla('D', (-134, 232, 84), (-187, 460, 143), (0, 0, 1), [(0, 48, 44), (88, 66, 54), (150, 72, 60), (236, 80, 64)], 8, (14, 4, 22, 8, 0, 16, 6, 12), 12, 13., 1.05, 467)
def garra_g(l, L, w, chato=.8, cima=(0, 0, 1)): tronco(A, 'garra' + l, [(*q, max(w * k, .5), max(w * k * chato, .5)) for q, k in zip(L, (.86, 1., .74, .02))], 6, False, 1, cima)
for x, z in ((-240, 176), (-188, 192), (-134, 184)): coluna('colD', (x * .985 - 3, 396, z - 26), (x, 440, z - 8), 27, 6, 0, (.9, .7)); garra_g('D', [(x, 412, z - 4), (x, 426, z + 6), (x, 448, z + 12), (x + (-188 - x) * .05, 466, z + 13)], 20)
manopla('E', (150, 270, 0), (214, 158, 4), (0, 0, 1), [(-4, 44, 42), (34, 54, 50), (70, 60, 55), (124, 54, 50)], 8, (4, 10, 0, 7, 2, 9, 5, 3), 14, 12., .75); ovo(A, 'palmaE', (213, 160, 4), 44, 34, 42, 12, 8, False)
for K_, Gx in (([(236, 168, 0), (252, 122, 14)], [(252, 128, 14), (246, 102, 24), (226, 94, 40), (198, 108, 56)]), ([(224, 176, 26), (236, 138, 46)], [(236, 144, 46), (232, 124, 58), (214, 122, 72), (190, 138, 82)]), ([(186, 192, 24), (163, 156, 36)], [(164, 162, 36), (156, 142, 46), (164, 126, 58), (182, 116, 68)])): coluna('colE', *K_, 25, 6, 10, (.6, .9)); garra_g('E', Gx, 19, .8, (0, 1, .3))
TRI = dict(cabeca=2600, corpo=4200); A.k.update(cabeca=.011, corpo=.018)
if __name__ == '__main__':
    if 'conta' in __import__('sys').argv: from collections import Counter; q = Counter(); [q.update({t: (G.shape[0] - 1) * (G.shape[1] - 1) * 2 * (2 if p_ else 1) * f}) for t, G, p_, f in A.F]; print(q.most_common(30))
    foto(A, TRI, 1057, 2.2)
