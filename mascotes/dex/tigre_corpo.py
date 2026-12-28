"""Volume do Tigre-de-Cristal (1055), medido em refs/opus-15/Tigre-de-Cristal/prancha3d.png: a = X - 398, Y da frente, chao 481; perfil (3% maior): Y = (Yp - 508) / 1.03 + 5, z = (375 - Xp) / 1.03.
Manopla de cristal na direita anatomica (-a), escudo na esquerda (+a), com pegador e duas correias por dentro. Sem a terceira correia da prancha, como manda o guia."""
from batuque import *
from cofre import ovo, anel, viga
A = Argila(.0040, 481); g = A.g; A.PN = {}
# ---- cabeca de bocarra aberta: cranio, focinho curto e queixo proprio
g('cabeca', 'cranio', [(0, 26, -2, 26, 26), (0, 38, 4, 42, 40), (0, 56, 10, 48, 46), (0, 76, 8, 48, 46), (0, 98, 0, 44, 42), (0, 122, -8, 42, 40), (0, 140, -14, 36, 36)], 9, 2, ponta=.35)
g('cabeca', 'focinho', [(0, 66, 44, 24, 13), (0, 70, 62, 23, 13), (0, 73, 76, 19, 11), (0, 74, 84, 11, 8)], 6, **UPF, ponta=.6)
g('cabeca', 'cenho', [(16, 55, 42, 12, 7), (22, 54, 38, 13, 7)], 6, **UPF, par=True)
g('cabeca', 'queixo', [(0, 112, 34, 21, 9), (0, 116, 50, 19, 9), (0, 118, 62, 15, 8), (0, 118, 69, 8, 6)], 6, **UPF, ponta=.6)
g('corpo', 'tronco', [(0, 112, -14, 44, 34), (0, 134, -12, 74, 44), (0, 158, -10, 80, 52), (0, 182, -10, 72, 48), (0, 210, -8, 54, 40), (0, 236, -6, 47, 37), (0, 262, -6, 54, 42), (0, 296, -6, 58, 44), (0, 318, -6, 40, 34)], 12, 2)
g('corpo', 'coxa', [(38, 288, 0, 34, 38), (54, 312, 4, 40, 44), (64, 340, 4, 38, 42), (74, 366, -4, 30, 33), (84, 392, -14, 23, 26), (94, 414, -20, 21, 23), (100, 440, -14, 25, 28)], 9, 2, par=True)
bolha(g, 'corpo', 'pe', (112, 460, 10), 44, 20, 42, 9)
for a, z, r in ((82, 38, 15), (106, 48, 16), (130, 44, 15), (150, 28, 13)): g('corpo', 'dedo', [(a - (a - 112) * .2, 462, z - 14, r, 15), (a, 465, z, r, 14), (a + 1, 468, z + 8, r * .8, 11)], 5, 2, **UPF, par=True)
# ---- focinho em volta da bocarra: dentes, lingua, nariz
ovo(A, 'goela', (0, 96, 40), 19, 15, 16, 14, 8, False); ovo(A, 'nariz', (0, 66, 85), 9, 5.5, 6, 10, 7, False); tronco(A, 'lingua', [(0, 104, 38, 12, 5), (0, 104, 52, 12, 5), (0, 108, 62, 8, 4), (0, 109, 67, .5, .5)], 9, False, 3, (0, 1, 0))
def dente(tag, c, h, r): x, Y, z = c; s = 1 if h > 0 else -1; tronco(A, tag, [(x, Y - s * 4, z, r, r), (x, Y, z, r, r), (x * 1.02, Y + h * .55, z + 1.5, r * .62, r * .62), (x * 1.02, Y + h, z + 1, .4, .4)], 7, True, 2, (0, 0, 1))
dente('dentec', (13, 82, 70), 21, 4.4); dente('dentec', (6, 82, 79), 7, 2.6); dente('dentec', (17, 82, 56), 8, 3); dente('denteb', (11, 110, 60), -15, 4); dente('denteb', (4.5, 111, 66), -6, 2.4)
tronco(A, 'orelha', [(38, 40, -4, 13, 6), (45, 32, -6, 14.5, 7), (50, 24, -7, 10, 5), (52, 18, -8, 2, 2)], 10, True, 3, (0, 0, 1))
# ---- cicatriz costurada so em cima do olho esquerdo dele
def risco(L): corda(A, 'cicatriz', [tuple(q) for q in apoia(A, 'cabeca', [V(*q) for q in L], .6)], .85, False, 5, 1)
risco([(12, 52, 50), (22, 49, 48), (32, 49, 42), (40, 52, 34)])
for x, y in ((16, 50.5), (22, 49), (28, 48.8), (34, 49.6)): risco([(x - 1, y - 4, 46), (x + 1, y + 4, 46)])
# ---- coroa
def placa(tag, L, esp, par=False):
    """Placa de pontas vivas: contorno L (a, Y, z) em ordem, com espessura para a frente."""
    L = np.array(L, float); c = L.mean(0); n = uni(np.cross(L[1] - L[0], L[2] - L[0])); n = n if n[2] > 0 or abs(n[2]) < .2 and n[0] > 0 else -n; L = np.r_[L, L[:1]]; A.em(tag); A.grade(fora_(np.array([c + (L - c) * s + n * k * esp for k, s in ((-1, .02), (-1, .9), (-.6, 1), (.6, 1), (1, .9), (1, .02))])), par); return c, n
placa('coroa', [(0, 13, 50), (13, 36, 53), (0, 60, 57), (-13, 36, 53)], 3); placa('coroa', [(12, 40, 52), (24, 24, 44), (34, 44, 40), (22, 47, 47)], 2.4, True); placa('gema', [(0, 22, 53.5), (7.5, 37, 56), (0, 53, 58.5), (-7.5, 37, 56)], 4)
# ---- juba: mechas em chama; a de tras ate as costas
def mecha(L, w, tag='juba', par=True, chato=.45, cima=(0, 0, 1)): n = len(L); W = np.interp(np.linspace(0, 1, n), [0, .33, .67, 1], [w * .8, w, w * .56, .01]); tronco(A, tag, [(*q, max(k, .5), max(k * chato, .5)) for q, k in zip(L, W)], 7, par, 2, cima)
for L, w in ([[(36, 56, 22), (52, 64, 14), (64, 74, 4), (70, 88, -4)], 15], [[(38, 76, 22), (52, 88, 16), (60, 102, 8), (62, 116, 2)], 16], [[(32, 96, 26), (42, 110, 24), (46, 126, 18), (44, 140, 12)], 15], [[(20, 114, 30), (24, 128, 32), (22, 142, 30), (16, 156, 26)], 14], [[(40, 44, 2), (56, 46, -10), (68, 54, -20), (74, 68, -28)], 15], [[(42, 66, 0), (58, 78, -10), (68, 94, -20), (70, 112, -28)], 17], [[(38, 92, -4), (52, 108, -14), (58, 126, -22), (56, 144, -30)], 17]): mecha([(x * (1, .98, 1.08, 1.30)[i], y + (0, 0, 0, 2)[i], z + 3) for i, (x, y, z) in enumerate(L)], w * 1.08)
mecha([(0, 122, 38), (0, 136, 40), (0, 150, 38), (0, 170, 32)], 15, 'juba', False)
for L, w, par in ([[(10, 26, 20), (12, 12, -2), (16, 8, -28), (20, 18, -52)], 14, True], [[(26, 28, 4), (34, 18, -18), (38, 22, -42), (38, 38, -62)], 15, True], [[(0, 24, 6), (0, 8, -18), (-3, 14, -46), (-6, 36, -68)], 16, False], [[(14, 34, -26), (18, 40, -58), (22, 60, -80), (22, 86, -90)], 19, True], [[(30, 50, -28), (40, 62, -52), (46, 84, -66), (44, 110, -74)], 19, True], [[(0, 44, -34), (0, 60, -72), (-2, 92, -94), (-6, 120, -94)], 21, False], [[(16, 76, -44), (20, 94, -72), (22, 118, -80), (17, 142, -78)], 20, True], [[(34, 90, -36), (42, 106, -54), (40, 126, -62), (32, 144, -66)], 18, True], [[(0, 100, -50), (0, 118, -76), (1, 134, -80), (2, 150, -74)], 18, False]): mecha([(x * (1, 1, 1.05, 1.25)[i], y - (0, 5, 13, 20)[i] * (L[0][1] < 45), z) for i, (x, y, z) in enumerate(L)], w, 'crista' if L[0][1] < 45 else 'nuca', par, .5, (0, 0, -1))
# ---- montanhas nos ombros: vela de quatro cantos com duas varas
M0, M1, M2, M3 = V(80, 120, -30), V(174, 72, -56), V(103, 2, -84), V(73, 42, -30)
def vela():
    n = 9; G = []
    for u in np.linspace(0, 1, n):
        r = []
        for v in np.linspace(0, 1, n): q = (M0 * (1 - u) + M1 * u) * (1 - v) + (M3 * (1 - u) + M2 * u) * v; q = q + V(0, 0, 9) * np.sin(np.pi * u) * np.sin(np.pi * v); r.append(q)
        G.append(r)
    G = np.array(G); f = np.array([[V(0, 0, 1)] * n] * n) * 1.6; F, B = G + f, G - f; A.em('vela'); A.grade(F, True, 1); A.em('velat'); A.grade(B[:, ::-1], True, 1)
vela()
NO_ = V(0, 166, 46); NT = V(-2, 160, -64)
corda(A, 'vara', [(4, 164, 46), (34, 146, 42), (62, 126, 26), (80, 116, 4), (92, 109, -26), tuple(M1)], 3.7, True, 5, 3); corda(A, 'vara', [(5, 160, 47), (30, 138, 44), (52, 114, 30), (64, 90, 2), (69, 64, -22), tuple(M3)], 4.2, True, 5, 3)
corda(A, 'vara', [(4, 159, -62), (34, 138, -60), (66, 122, -52), (96, 106, -42), tuple(M1)], 3.7, True, 5, 3); corda(A, 'vara', [(5, 156, -62), (32, 128, -62), (56, 104, -56), (66, 76, -44), tuple(M3)], 4.2, True, 5, 3)
for q, r in ((M1, 7.5), (M3, 6.8)): ovo(A, 'bola', tuple(q), r, r, r, 11, 7, True)
for c, n in (((76, 116, 8), (.7, -.4, -.6)), ((78, 114, -48), (.8, -.5, .1))): anel(A, 'nozinho', c, tuple(uni(V(*n))), 7, 3.4, True, 10, 5)
def laco(c, f, s, tag, k=1.):
    c, f, s = V(*c), uni(V(*f)), uni(V(*s)); b = V(0, 1, 0)
    for e in (1, -1): corda(A, tag, [tuple(c + s * e * x * k + b * y * k + f * 4) for x, y in ((4, 0), (13, -9), (23, -8), (25, 2), (17, 9), (6, 4))], 3.7 * k, False, 6, 3, True)
    ovo(A, tag, tuple(c + f * 5), 8 * k, 8 * k, 7 * k, 9, 6, False); T_ = tag.replace('laco', 'borla')
    for e, h in ((-1, 30), (1, 32)): p0, p1 = c + s * e * 4 * k + f * 4, c + s * e * 12 * k + b * h * k + f * 4; corda(A, T_, [tuple(p0), tuple((p0 + p1) / 2 + s * e * 2 * k), tuple(p1)], 2.6 * k, False, 6, 2); franja_(A, tuple(p1 - b * 2), tuple(p1 + s * e * 2 + b * 26 * k), 7.5 * k, False, T_ + 'f', 10)
laco(NO_, (0, 0, 1), (1, 0, 0), 'lacoF'); laco(NT, (0, 0, -1), (1, 0, 0), 'lacoC')
# ---- saiote e cinto
for Y, r in ((238, 4.6), (248, 4.6)): corda(A, 'cinto', [(np.sin(q) * (54 if Y < 240 else 56), Y - 9 * max(0, np.cos(q)) ** 6 * (1 if Y < 240 else 0) + 6 * max(0, np.cos(q)) ** 6, -6 + np.cos(q) * (43 if Y < 240 else 45)) for q in np.linspace(0, 2 * np.pi, 25)[:-1]], r, False, 5, 1, True)
def aba(tag, topo, L, W, fora, par, bojo=.18):
    """Pano do saiote, com avesso: fora = para onde olha. t.u de 0 a .5 e o lado de fora."""
    C = curva(np.array(L, float), 3); q = np.linspace(-1, 1, 5); f = uni(V(*fora)); T_ = uni(C[-1] - C[0]); s = uni(np.cross(T_, f)); s = s if s @ V(1, 0, 0) >= 0 else -s; w = np.interp(np.linspace(0, 1, len(C)), topo, W); G = []
    for c, k in zip(C, w): r = [c + s * x * k + f * (1 - x * x) * k * bojo for x in q]; G.append(r + [x - f * min(2.4, k * .3) for x in r[::-1]] + [r[0]])
    A.em(tag); A.grade(np.array(G)[:, ::-1] if np.cross(s, T_) @ f < 0 else np.array(G), par); A.AB = getattr(A, 'AB', {}); A.AB[tag] = np.cross(s, T_) @ f
TP = [0, .3, .70, 1]
aba('abaF', TP, [(4, 246, 40), (2, 300, 56), (0, 350, 58), (-4, 400, 50)], [20, 25, 27, .4], (0, 0, 1), False); aba('abaL', TP, [(38, 246, 26), (60, 276, 36), (82, 300, 30), (106, 326, 14)], [25, 32, 27, .4], (.62, -.5, .62), True); aba('abaS', TP, [(50, 246, -10), (72, 282, -18), (88, 316, -26), (104, 344, -34)], [24, 34, 28, .4], (.90, -.35, -.05), True)
aba('abaC', TP, [(28, 246, -38), (40, 290, -58), (48, 340, -70), (52, 386, -78)], [24, 32, 27, .4], (.25, -.2, -1), True); aba('abaM', TP, [(0, 246, -44), (2, 300, -64), (6, 350, -72), (14, 404, -72)], [22, 27, 25, .4], (0, -.1, -1), False)
# ---- pernas: garras e tornozeleiras de corda
for a, z, x in ((82, 52, -5), (106, 63, -1), (131, 59, 5), (152, 42, 8)): tronco(A, 'unha', [(a - x * .3, 460, z - 10, 9, 9), (a, 461, z, 8.6, 9), (a + x * .4, 469, z + 9, 5.5, 6), (a + x * .7, 480, z + 15, .5, .5)], 8, True, 2, (0, -1, 0))
trancada(A, 'torno', [(98 + np.cos(q) * 27, 414 + 3 * np.cos(q), -18 + np.sin(q) * 29) for q in np.linspace(0, 2 * np.pi, 13)[:-1]], 4.8, 6.6, 5, True, True, 5); no_c(A, 'torno', (74, 420, -2), 9, (0, 0, 1), (-1, 0, .3), True); franja_(A, (71, 426, -4), (64, 452, -2), 9, True, 'tornof', 10); franja_(A, (76, 426, 6), (74, 450, 10), 8, True, 'tornof', 10)
# ---- rabo e cristal
tronco(A, 'rabo', [(0, 278, -40, 15, 15), (-8, 292, -66, 15, 15), (-34, 304, -96, 14, 14), (-76, 308, -126, 13, 13), (-120, 308, -154, 12, 12), (-160, 310, -178, 11, 11), (-186, 322, -198, 9.5, 9.5), (-196, 336, -208, 8, 8)], 10, False, 3)
RP = V(-198, 346, -210); no_c(A, 'norabo', tuple(RP), 13, (1, 0, 0), (0, 0, 1), False); no_c(A, 'norabo', tuple(RP + V(0, 2, 0)), 11, (0, 0, 1), (1, 0, 0), False)
for x, z in ((-1, .3), (1, -.3)): q = RP + V(26 * x, 26, 14 * z); corda(A, 'norabo', [tuple(RP), tuple(RP + V(18 * x, 6, 9 * z)), tuple(q)], 2.8, False, 6, 2); franja_(A, tuple(q - V(0, 2, 0)), tuple(q + V(3 * x, 24, 0)), 8, False, 'norabof', 10)
for h in (14, 22): anel(A, 'anelr', tuple(RP + V(0, h, 0)), (0, 1, 0), 8, 4, False, 12, 6)
def cristal(tag, c, w, h0, h1, k=6, par=False, giro=0.):
    """Cristal de duas pontas, facetas vivas (cada faceta com seus vertices)."""
    c = V(*c); q = np.radians(giro) + np.linspace(0, 2 * np.pi, k + 1)
    for i in range(k): a, b = [c + V(np.cos(x) * w, 0, np.sin(x) * w) for x in q[i:i + 2]]; A.em(tag); A.grade(fora_c(np.array([[c - V(0, h0, 0)] * 2, [a, b], [c + V(0, h1, 0)] * 2]), c), par)
def fora_c(G, c): f = np.cross((G[1, 1] - G[1, 0]) * [1, -1, 1], (G[2, 0] - G[1, 0]) * [1, -1, 1]); return G[:, ::-1] if f @ ((G[1].mean(0) - c) * [1, -1, 1]) > 0 else G
cristal('cristal', tuple(RP + V(0, 58, 0)), 21, 32, 42, 6, giro=15)
# ---- braco direito e manopla de gomos de cristal
OD, CD, MD = (-84, 140, -12), (-118, 176, 6), (-160, 214, 40); OE, CE, ME = (84, 140, -12), (118, 190, -10), (128, 256, 14)
tronco(A, 'bracoD', [(-52, 134, -14, 34, 34), (-82, 138, -14, 38, 38), (-104, 160, -6, 31, 31), (-120, 180, 6, 28, 28), (-140, 196, 22, 28, 28), (-158, 212, 38, 26, 26)], 13, False, 3); tronco(A, 'bracoE', [(52, 134, -14, 34, 34), (84, 138, -14, 40, 40), (106, 160, -14, 34, 34), (118, 190, -10, 28, 28), (124, 222, 2, 27, 27), (128, 250, 12, 20, 20)], 13, False, 3)
MC = V(-172, 212, 46); MD_ = uni(V(-.42, .80, .42)); ovo(A, 'luva', tuple(MC), 44, 40, 40, 14, 9, False)
def gomo(c, d, r, L, k=6, giro=0., tag='cris'):
    """Pedra de seis lados com ponta torta, facetas vivas."""
    c, d = V(*c), uni(V(*d)); u = uni(np.cross(d, V(.2, .3, .9))); v = np.cross(d, u); q = np.radians(giro) + np.linspace(0, 2 * np.pi, k + 1); R = lambda h, s, o=0.: [c + d * h * L + (u * np.cos(x) + v * np.sin(x)) * r * s + u * o * r for x in q]; F = [R(-.25, .80), R(.30, 1.), R(.72, .84, .08), R(1., .34, .22), R(1.02, .01, .22)]
    for a, b in zip(F, F[1:]):
        for i in range(k): G = np.array([[a[i], a[i + 1]], [b[i], b[i + 1]]]); m_ = G.reshape(-1, 3).mean(0); f = np.cross((G[0, 1] - G[0, 0]) * [1, -1, 1], (G[1, 0] - G[0, 0]) * [1, -1, 1]); w = (m_ - c - d * L * .1) * [1, -1, 1]; A.em(tag); A.grade(G[:, ::-1] if f @ w > 0 else G, False)
UP = -MD_
for (x, y, z), (dx, dy, dz), r, L, gg in (((-168, 186, 66), (-.10, -.92, .42), 21, 50, 10), ((-194, 192, 52), (-.45, -.86, .25), 20, 48, 30), ((-142, 182, 56), (.10, -.95, .30), 18, 40, 50), ((-208, 204, 32), (-.75, -.62, .10), 18, 40, 0), ((-180, 180, 30), (-.20, -.98, -.05), 21, 48, 20), ((-150, 178, 26), (.12, -.95, -.20), 18, 42, 40), ((-196, 188, 14), (-.55, -.75, -.35), 19, 42, 10), ((-128, 196, 62), (.62, -.62, .48), 14, 30, 25), ((-168, 190, 4), (-.10, -.85, -.55), 19, 40, 0)): gomo((x, y, z), (dx, dy, dz), r * 1.18, L * 1.10, 6, gg)
FA = [(-222, 212, 44), (-206, 200, 72), (-176, 198, 90), (-146, 208, 90), (-124, 222, 74)]; viga(A, 'faixam', curva(np.array(FA, float), 3), [uni(q - MC) for q in curva(np.array(FA, float), 3)], 6, 3); FT = [(-222, 212, 44), (-222, 214, 14), (-196, 220, -4), (-160, 226, 2), (-130, 226, 34), (-124, 222, 74)]; viga(A, 'faixam', curva(np.array(FT, float), 3), [uni(q - MC) for q in curva(np.array(FT, float), 3)], 6, 3)
no_c(A, 'nom', (-130, 222, 82), 11, (1, .4, 0), (.3, 0, 1), False); no_c(A, 'nom', (-128, 224, 84), 9, (0, 1, 0), (.3, 0, 1), False)
for x, y in ((-104, 262), (-92, 246)): corda(A, 'borlam', [(-128, 224, 84), ((x - 128) / 2 + 4, (y + 224) / 2 - 8, 84), (x, y - 4, 82)], 2.8, False, 6, 2); franja_(A, (x, y - 6, 82), (x + 6, y + 22, 82), 8, False, 'borlamf', 10)
DEDOS = [(-210, 238, 54, -9, 0), (-186, 244, 74, -5, 8), (-158, 246, 80, 1, 10), (-132, 240, 66, 8, 4)]
for x, y, z, ex, ez in DEDOS:
    gomo((x, y - 14, z - 8), (ex * .02, .93, .34), 20, 36, 6, 15, 'cris'); ovo(A, 'nodo', (x + ex * .7, y + 20, z + 8 + ez * .4), 16.5, 14, 15, 10, 6, False); C = [(x + ex, y + 22, z + 11 + ez * .5, 13, 12), (x + ex * 1.4, y + 36, z + 19 + ez * .8, 14, 12.5), (x + ex * 1.5, y + 58, z + 22 + ez, 9.5, 8.5), (x + ex * .8, y + 78, z + 14 + ez, .5, .5)]; tronco(A, 'garrac', C, 7, False, 2, (0, 0, 1))
# ---- escudo: plano proprio (u para o lado, v para baixo, n para fora)
EC = V(150, 253, 50); EN = uni(V(.52, -.06, .85)); EU = uni(np.cross(V(0, 1, 0), EN)); EU = EU if EU[0] > 0 else -EU; EV = np.cross(EN, EU); EV = EV if EV[1] > 0 else -EV; A.PN['escudo'] = (EC, EU, EV, EN); RU, RV_ = 82, 116
def E_(x, y, n=0.): r2 = (x / RU) ** 2 + (y / RV_) ** 2; return EC + EU * x + EV * y + EN * (n + 26 * (1 - r2))
def disco(tag, lado, off):
    G = [];
    for r in (.01, .25, .5, .74, .95): G.append([E_(np.cos(q) * RU * r * (1 - .12 * max(0, np.sin(q)) ** 2), np.sin(q) * RV_ * r, off) for q in np.linspace(0, 2 * np.pi, 33)])
    G = np.array(G); f = np.cross((G[2, 1] - G[1, 0]) * [1, -1, 1], (G[1, 1] - G[1, 0]) * [1, -1, 1]); A.em(tag); A.grade(G if (f @ (EN * [1, -1, 1])) * lado > 0 else G[:, ::-1], False)
disco('lona', 1, 2.5); disco('lonat', -1, -2.5)
qs = np.linspace(0, 2 * np.pi, 33)[:-1]; aro = [E_(np.cos(q) * RU * (1 - .12 * max(0, np.sin(q)) ** 2), np.sin(q) * RV_) for q in qs]; corda(A, 'aro', [tuple(x) for x in aro], 10.5, False, 7, 1, True)
def arc(q): q = np.radians(q); return (np.cos(q) * RU * (1 - .12 * max(0, np.sin(q)) ** 2) * .98, np.sin(q) * RV_ * .98)
B0, B1, B2, B3, B4, B5 = (arc(q) for q in (212, 268, 322, 172, 10, 120)); B6 = arc(62); I0, I1, I2, I3, I4, I5 = (-36, -14), (-18, -46), (30, -44), (48, -12), (-22, 40), (32, 36); I6 = (6, 66); NOS = [B0, B1, B2, B3, B4, B5, B6, I0, I1, I2, I3, I4, I5, I6]
for a, b in ((B0, B1), (B1, B2), (B0, I1), (B1, I1), (B1, I2), (B2, I2), (B0, I0), (I0, I1), (I0, B3), (I2, I3), (I3, B2), (I3, B4), (B3, I4), (I0, I4), (I4, I5), (I5, I3), (I4, I6), (I5, I6), (I4, B5), (I6, B5), (I6, B6), (I5, B6), (B4, I5)):
    a, b = V(*a), V(*b); corda(A, 'vara_e', [tuple(E_(*(a * (1 - h) + b * h), 7)) for h in (0, 1)], 3.2, False, 5, 1)
for i, q in enumerate(NOS): r = 9.5 if i in (0, 1) else 7.8 if i < 7 else 7; ovo(A, 'bola_e', tuple(E_(*q, 8)), r, r, r, 8, 5, False)
def gema_e():
    O = [(4, -52), (26, -4), (4, 48), (-18, -4)]; t_ = E_(4, -4, 26)
    for (x, y), (x1, y1) in zip(O, O[1:] + O[:1]): a, b = E_(x, y, 5), E_(x1, y1, 5); G = np.array([[a, b], [t_, t_]]); f = np.cross((b - a) * [1, -1, 1], (t_ - a) * [1, -1, 1]); A.em('gema_e'); A.grade(G if f @ (EN * [1, -1, 1]) > 0 else G[:, ::-1], False)
gema_e()
for q in (112, 66): x, y = arc(q); c = E_(x, y, 0); d = uni(EV + EU * (.10 if q < 90 else .0) + EN * .06); torno(A, 'copo', tuple(c - d * 12), [(0, .5), (0, 17), (3, 19), (20, 18), (24, 16.5), (24, 1)], d, 14, False); tronco(A, 'presa', [(*(c + d * h - EN * b), r, r) for h, r, b in ((8, 15, 0), (28, 14, 1), (52, 9, 1), (78, .5, 2))], 11, False, 3)
# por dentro: punho no pegador e duas correias
PG0, PG1 = EC - EN * 16 + EV * -2 - EU * 12, EC - EN * 16 + EV * 52 - EU * 6; dp = uni(PG1 - PG0); torno(A, 'pega', tuple(PG0), [(-6, 1), (-6, 8), (0, 8), (0, 5.5), (54, 5.5), (54, 8), (60, 8), (60, 1)], dp, 10, False); [corda(A, 'pega', [tuple(q), tuple(q + EN * 34)], 4.5, False, 6, 1) for q in (PG0, PG1)]
MP = (PG0 + PG1) / 2; ME = tuple(MP - EV * 14); punho_f(A, 'maoE', tuple(MP), tuple(dp), tuple(EN), 23, False)
BR = curva(np.array([(84, 138, -14), (106, 160, -14), (118, 190, -10), (124, 222, 2), (128, 250, 12)], float), 6)
for i in (14, 20): c = BR[i]; d = uni(BR[i + 1] - BR[i - 1]); r = (30.5, 30)[i > 16]; anel(A, 'correia', tuple(c), tuple(d), r, 5, False, 20, 6, 1.9); s = uni(np.cross(d, EN)); s = s if s[2] < 0 else -s; o = uni(s * .7 - EN * .7); L = [c + o * (r + 5.5) + d * y + np.cross(d, o) * x for x, y in ((-9, -10), (9, -10), (9, 10), (-9, 10))]; corda(A, 'fivela', [tuple(q) for q in L], 2.6, False, 6, 1, True)
TRI = dict(cabeca=2600, corpo=4100); A.k.update(cabeca=.011, corpo=.017)
if __name__ == '__main__':
    if 'conta' in __import__('sys').argv: from collections import Counter; q = Counter(); [q.update({t: (G.shape[0] - 1) * (G.shape[1] - 1) * 2 * (2 if p_ else 1) * f}) for t, G, p_, f in A.F]; print(q.most_common(30))
    foto(A, TRI, 1055, 2.4)
