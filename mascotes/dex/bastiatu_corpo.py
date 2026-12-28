"""Volume do Bastiatu (1051), medido em refs/opus-15/Bastiatu/prancha3d.png: a = X - 388, Y da frente, chao 462; perfil Y = Yp - 512 e z = 400 - Xp.
Tatu escavador com cabine: a escotilha e um pedaco do casco, modelada fechada e aberta por abre(): sobe com as duas hastes e tomba para tras na ponta delas. O banco desce para fechar."""
from batuque import *
from cofre import viga, anel, ovo
A = Argila(.0065, 462); g = A.g
# casco: tambor da frente e barril de tras em elipsoides, com um tubo curto no meio. Pontas em fatias de frente para tras saem em degraus
def _el(z, c, r): return (max(0., 1 - ((z - c) / r) ** 2)) ** .5
def _corte(z):
    f, t = _el(z, 78, 137) if z > 78 else 1., _el(z, -84, 108) if z < -84 else 1.; k = float(np.interp(z, [-10, 78], [0, 1])); return (z, 288 + (285 - 288) * k, (149 - k * .5) * f * t, (133 + 11 * k) * f * t)
CA = [_corte(z) for z in np.linspace(214, -191, 163)]
g('corpo', 'casco', [(0, _corte(z)[1], z, *_corte(z)[2:]) for z in np.linspace(78, -84, 7)], 10, **UPF, ponta=.05); bolha(g, 'corpo', 'tambor', (0, 285, 78), 148.5, 144, 137, 6); bolha(g, 'corpo', 'barril', (0, 288, -84), 149, 133, 108, 6)
R = lambda z: [float(np.interp(-z, [-c[0] for c in CA], [c[i] for c in CA])) for i in (1, 2, 3)]
def topo(a, z, f=0.): Y, w, h = R(z); return (a, Y - (h + f) * (max(0., 1 - (a / (w + f)) ** 2)) ** .5, z)           # ponto do casco visto de cima
def lado(Y, z, f=0.): c, w, h = R(z); return ((w + f) * (max(0., 1 - ((Y - c) / (h + f)) ** 2)) ** .5, Y, z)              # visto de lado
def giro(g_, z, f=0.): c, w, h = R(z); x = np.radians(g_); return ((w + f) * np.sin(x), c - (h + f) * np.cos(x), z)       # g_ = graus a partir do topo
# cabine: poco no casco, beira dourada
CZ, AW, AD = -14, 90, 74; borda = lambda q, k=1., f=0.: topo(AW * k * np.sign(np.cos(q)) * abs(np.cos(q)) ** .72, CZ + AD * k * np.sign(np.sin(q)) * abs(np.sin(q)) ** .72, f)
g('corpo', 'poco', [(0, 60, CZ, AW, AD), (0, 200, CZ, AW, AD), (0, 322, CZ, AW - 6, AD - 4)], 3, cava=True, quad=3.2, ponta=.05)
Q24 = np.linspace(0, 2 * np.pi, 25); corda(A, 'beira', [borda(q, 1.02, 3) for q in Q24[:-1]], 6.5, False, 7, 1, True)
# escotilha: o mesmo casco, um dedo acima. PV = ponta das hastes com ela fechada
PV, SOBE, TOMBA = V(0, 164, -90), 104., 5.
def abre(G): t = np.radians(TOMBA); d = np.asarray(G, float) - PV; return np.stack([d[..., 0], d[..., 1] * np.cos(t) - d[..., 2] * np.sin(t), d[..., 1] * np.sin(t) + d[..., 2] * np.cos(t)], -1) + PV + V(0, -SOBE, 0)
CUP = lambda k, q, f: V(*borda(q, 1.13 * k, 0)) - V(0, f + 34 * (1 - k * k), 0)
A.em('cupula'); A.grade(abre([[CUP(k, q, 9) for q in Q24] for k in (.01, .22, .44, .66, .84, 1.)]), False); A.em('forro'); A.grade(abre([[CUP(k, q, -1) for q in Q24[::-1]] for k in (.01, .35, .7, 1.)]), False)
corda(A, 'arocup', [tuple(abre(CUP(1.0, q, 4))) for q in Q24[:-1]], 7.5, False, 7, 1, True)
corda(A, 'haste', [(44, 176, -90), (44, 130, -90), (44, 70, -90), (44, 52, -87)], 6.5, True, 8, 1); ovo(A, 'junta', (44, 160, -88), 11, 11, 11, 9, 6, True)
# banco com barra: desce inteiro para a cabine fechar
def bloco(tag, c, w, h, d, tomba=0., ch=.22, par=False): c = V(*c); u = V(0, np.cos(np.radians(tomba)), np.sin(np.radians(tomba))) * h; viga(A, tag, [c - u, c - u * .5, c + u * .5, c + u], (0, 0, 1), w, d, par, ch)
bloco('encosto', (0, 162, -72), 38, 56, 11, 8); bloco('base', (0, 246, -40), 40, 28, 42); bloco('braco', (41, 204, -36), 8, 24, 34, 0, .3, True)
for i, Y in enumerate((126, 154, 182)): bloco('almofada', (0, Y, -58 - (Y - 162) * -.14), 28, 12, 7, 8, .3)
for z in (-46, -20): A.em('almofada'); viga(A, 'almofada', [(0, 217, z - 12), (0, 217, z - 11), (0, 217, z + 11), (0, 217, z + 12)], (0, -1, 0), 30, 7, False, .3)
corda(A, 'barra', [(-42, 200, -22), (-42, 184, -14), (-40, 172, -2), (-30, 168, 4), (0, 168, 5), (30, 168, 4), (40, 172, -2), (42, 184, -14), (42, 200, -22)], 5.5, False, 7, 3); corda(A, 'barra', [(-46, 194, -10), (46, 194, -10)], 5, False, 7, 0)
# cabeca de focinho comprido, mascara, orelhas e tufos
g('cabeca', 'cranio', [(0, 304, 188, 44, 42), (0, 303, 214, 51, 48), (0, 307, 238, 49, 43), (0, 316, 262, 39, 35), (0, 328, 284, 25, 24), (0, 340, 304, 14, 14.5), (0, 349, 320, 8, 9)], 8, **UPF, ponta=.3); ovo(A, 'nariz', (0, 349, 326), 9, 8, 9, 10, 6)
tronco(A, 'orelha', [(30, 286, 214, 14, 10), (40, 268, 216, 21, 11), (54, 244, 212, 18, 9), (68, 222, 202, 10, 6), (79, 206, 190, .5, .5)], 8, True, 3, (0, 0, 1)); gota(A, 'tufo', [(44, 318, 226, 12, 7), (56, 312, 222, 10, 6), (74, 300, 212, .5)], True, 6); gota(A, 'tufo', [(42, 332, 230, 10, 6), (52, 332, 224, 8, 5), (64, 326, 216, .5)], True, 6)
corda(A, 'testeira', [(0, 243, 226), (22, 256, 220), (42, 276, 210), (56, 300, 202)], 5.5, True, 6, 2)
# cauda e picareta: a lamina fica no plano do perfil, com volume dos lados
g('cauda', 'cauda', [(0, 306, -120, 50, 50), (0, 326, -178, 58, 60), (0, 334, -214, 60, 62), (0, 322, -254, 54, 57), (0, 292, -286, 47, 50), (0, 250, -305, 39, 40), (0, 206, -311, 32, 33), (0, 162, -305, 28, 29), (0, 122, -294, 26, 27)], 8, 3, ponta=.2); torno(A, 'colar', (0, 108, -291), [(-17, 24), (-15, 33), (-6, 36), (8, 36), (15, 33), (17, 24)], (0, 1, -.22), 16, False)
tronco(A, 'pica', [(0, 61, -153, .5, .5), (0, 50, -184, 9, 9), (0, 45, -220, 20, 20), (0, 54, -264, 29, 33), (0, 70, -306, 26, 32), (0, 98, -342, 16, 21), (0, 124, -363, 7, 10), (0, 149, -376, .5, .5)], 8, False, 3, (0, -1, 0))
# pernas, aneis e garras
g('pernaf', 'perna', [(104, 322, 56, 50, 54), (118, 352, 78, 60, 60), (130, 392, 106, 62, 60), (134, 420, 128, 66, 60)], 12, 2); bolha(g, 'pernaf', 'pe', (134, 430, 136), 82, 44, 70, 14)
g('pernat', 'perna', [(98, 336, -124, 46, 50), (112, 374, -146, 54, 54), (122, 412, -168, 52, 52)], 12, 2); bolha(g, 'pernat', 'pe', (128, 434, -178), 64, 36, 62, 12)
def anelao(tag, c, e, r, L, alto): torno(A, tag, c, [(-L * .5, r * .80), (-L * .5, r + alto * .4), (-L * .36, r + alto), (L * .36, r + alto), (L * .5, r + alto * .4), (L * .5, r * .80)], e, 18, True)
anelao('ombreira', (118, 344, 70), (.24, .82, .52), 61, 30, 9); anelao('faixa', (131, 385, 101), (.16, .78, .60), 62, 17, 8); anelao('ombreira', (107, 358, -136), (.28, .86, -.42), 53, 26, 8); anelao('faixa', (121, 402, -162), (.2, .88, -.42), 52, 16, 7)
GR = lambda L, n=8: gota(A, 'garra', L, True, n, (0, -1, .4))
for a, b, z in ((78, 76, 194), (124, 124, 200), (172, 178, 188)): GR([(a, 408, z - 24, 17, 14), (a, 402, z - 4, 25, 21), (a + (b - a) * .5, 410, z + 22, 26, 22), (b, 434, z + 42, 18, 15), (b, 461, z + 50, .5)])
for P, D in (((104, 428, -136), (.05, 1.)), ((142, 428, -134), (.42, .9)), ((172, 430, -154), (.86, .5))):
    d = V(D[0], 0, D[1]) / np.hypot(*D); q = lambda s, Y: tuple(V(*P) + d * s + V(0, Y - P[1], 0)); GR([(*q(-14, 430), 13, 11), (*q(2, 425), 19, 16), (*q(18, 434), 17, 14), (*q(34, 461), .5)])
# cordas, nos, borlas e chifres de lua
K1, K2, KT = giro(43, 150, 4), giro(79, 120, 4), giro(0, 160, 4); ZR = lambda x: np.interp(x, [0, 43, 79, 115, 150, 180], [160, 150, 120, 122, 140, 150])
corda(A, 'corda', [giro(x, ZR(x), 3) for x in np.linspace(0, 180, 17)], 7, True, 6, 1); corda(A, 'corda', [giro(x, 34, 3) for x in np.linspace(40, 180, 12)], 5.5, True, 6, 1)
CL = [(62 * np.sin(x), 306 - 70 * np.cos(x)) for x in np.linspace(0, np.pi, 11)]
def frente(a, Y, f=3.):
    """z do casco visto de frente."""
    z = np.linspace(214, 60, 160); c, w, h = np.array([R(q) for q in z]).T; r = np.hypot(a / (w + f), (Y - c) / (h + f)); return (a, Y, float(z[np.argmax(r <= 1)]) + f * .6)
corda(A, 'corda', [frente(*q) for q in CL], 6, True, 6, 1); corda(A, 'corda', [K1, frente(82, 204), frente(62, 236), frente(48, 262)], 6, True, 6, 2); corda(A, 'corda', [K2, frente(108, 268), frente(84, 278), frente(62, 296)], 6, True, 6, 2); corda(A, 'corda', [frente(46, 356), frente(66, 378), frente(84, 396)], 5.5, True, 6, 2)
B1, B2, B3 = lado(283, -70, 4), lado(306, -156, 4), topo(54, -166, 4)
corda(A, 'corda', [K2, lado(286, 84, 3), lado(304, 50, 3), lado(298, 10, 3), lado(286, -34, 3), B1, lado(288, -112, 3), B2, lado(322, -178, 3)], 6.5, True, 6, 2); corda(A, 'corda', [borda(np.radians(-35), 1.04, 3), topo(118, -66, 3), lado(238, -70, 3), B1], 6, True, 6, 2); corda(A, 'corda', [topo(0, -112, 3), topo(34, -128, 3), topo(48, -150, 3), B3, giro(38, -170, 3), giro(54, -170, 3), giro(70, -164, 3), B2, lado(350, -150, 3), lado(384, -128, 3)], 6, True, 6, 2); corda(A, 'corda', [lado(384, 40, 3), lado(386, -20, 3), lado(386, -80, 3), lado(384, -128, 3)], 6, True, 6, 2)
for c, e, o in ((K1, (.7, .7, .2), (.6, -.6, .6)), (K2, (0, 1, 0), (.8, 0, .6)), (B1, (0, .1, 1), (1, 0, 0)), (B2, (0, .2, 1), (1, 0, -.4)), (B3, (.6, .3, .2), (.3, -.6, -.7))): no_c(A, 'no', c, 13 if c is not B2 else 11, e, o, True)
def saiote(tag, a, b, r, par=True, n=10, prega=.80):
    """Borla de pregas: nasce fina, abre em saia e termina reta, com a barra em bicos."""
    a, b = V(*a), V(*b); d = uni(b - a); u = uni(np.cross(d, (0, 0, 1.))); w_ = np.cross(d, u); L = np.linalg.norm(b - a); q = np.linspace(0, 2 * np.pi, 2 * n + 1); g_ = np.where(np.arange(2 * n + 1) % 2 == 0, 1., prega); A.em(tag)
    A.grade(np.array([a + d * (L * s + L * .05 * (g_ > .9) * (s > .9))[:, None] + (np.cos(q)[:, None] * u + np.sin(q)[:, None] * w_ * .72) * (r * k * np.where(s > .1, g_, 1.))[:, None] for s, k in ((0, .30), (.10, .40), (.45, .66), (1., 1.), (1.001, .02))]), par)
no_c(A, 'noc', KT, 13, (1, 0, 0), (0, -.6, .8), False)
saiote('borlaf', V(*K2) + V(3, 10, 4), (K2[0] + 6, K2[1] + 74, K2[2] + 10), 25); saiote('borlat', V(*B1) + V(4, 10, 0), (B1[0] + 6, B1[1] + 74, B1[2]), 25); saiote('borlac', V(*KT) + V(0, 6, 13), (0, 208, 212), 20, False, 10, 1.)
tronco(A, 'lua', [(112, 196, 138, 14, 20), (120, 180, 132, 21, 30), (117, 156, 124, 17, 26), (101, 133, 116, 10, 16), (76, 116, 108, .5, .5)], 8, True, 3, (0, 0, 1)); tronco(A, 'lua', [(150, 278, 104, 14, 20), (164, 264, 98, 20, 30), (170, 242, 90, 16, 25), (164, 220, 82, 9, 15), (151, 200, 76, .5, .5)], 8, True, 3, (0, 0, 1))
tronco(A, 'luac', [(0, 152, 158, 16, 12), (0, 142, 150, 21, 12), (0, 131, 134, 17, 10), (0, 126, 114, 9, 7), (0, 128, 92, .5, .5)], 8, False, 3, (0, 0, 1))
# peito: espigoes e pingente
gota(A, 'espigao', [(64, 356, 200, 10, 8), (74, 350, 200, 27, 13), (92, 342, 192, 15, 9), (113, 330, 178, .5)], True, 4); gota(A, 'pingente', [(0, 362, 204, 8, 6), (0, 384, 210, 24, 13), (0, 412, 206, 13, 9), (0, 438, 200, .5)], False, 4)
TRI = dict(corpo=6400, cabeca=1700, cauda=900, pernaf=1100, pernat=900); A.k.update(corpo=.036, cabeca=.018, cauda=.022, pernaf=.034, pernat=.032)
if __name__ == '__main__': foto(A, TRI, 1051, 3.0)
