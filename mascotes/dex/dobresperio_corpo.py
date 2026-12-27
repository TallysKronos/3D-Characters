"""Volume do Dobresperio (968), medido em dex/pranchas/968_argila.png: a = X - 405 da frente (positivo = lado da corda), Y da frente (487 = ponta do badalo), z = 385 - X do perfil."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from argila import Argila, curva
A = Argila(.0063, 487); g = A.g; V = lambda *q: np.array(q, float); uni = lambda v: v / np.linalg.norm(v); I = np.interp; CIMA = dict(frente=(0, 1, 0))
def unha(L, n=6, par=False): C = curva([q[:3] for q in L], 2); A.tubo(C, I(np.linspace(0, 1, len(C)), np.linspace(0, 1, len(L)), [q[3] for q in L]), n, par, 0)
def fio(L, r, n=5, par=False, liso=3): A.tubo(L, r if hasattr(r, '__len__') else [r, r], n, par, liso)
# ---- saia de sino: cintura finissima que abre ate a boca, inclinada para mostrar o lado de dentro
SA = np.array([(196, 21, 19, 2), (208, 30, 27, 2), (222, 42, 39, 1), (242, 62, 57, 0), (268, 81, 77, -2), (300, 100, 97, -4), (338, 121, 118, -6), (366, 137, 133, -7), (384, 150, 146, -8)], float); T_ = 21.
def sai(Y, gr, h=0.):
    a, b, zc = (I(Y, SA[:, 0], SA[:, i]) for i in (1, 2, 3)); gr = np.radians(gr); t = np.radians(T_ * I(Y, [200, 300, 384], [.15, .72, 1])); z = (b + h) * np.cos(gr); return V((a + h) * np.sin(gr), Y - z * np.sin(t), zc + z * np.cos(t))
NV = 14; Ys = [196, 206, 218, 236, 262, 296, 338, 384]; gs = np.linspace(0, 360, NV * 3 + 1); A.em('saia'); A.grade(np.array([[sai(Y, q, -1.2 - 4.5 * I(Y, [200, 384], [0, 1]) * (i % 3 > 0)) for i, q in enumerate(gs)] for Y in Ys]), False)
A.em('dentro'); gd = np.linspace(359.9, 0, NV * 2 + 1); A.grade(np.array([[sai(Y, q, -8 - 9 * (i % 2)) for i, q in enumerate(gd)] for Y in (250, 280, 320, 356, 386)]), False)
A.em('vareta')
for i in range(NV): A.tubo([sai(Y, i * 360 / NV, 1.) for Y in (219, 238, 264, 298, 340, 382)], [2, 3.2, 3.8, 4.2, 4.8, 5.4], 5, False, 0)
A.em('beira'); q = np.array([sai(384, x, 0) for x in gs]); A.tubo(q, [7.4, 7.4], 6, False, 0)
for Y, r in ((219, 3.8), (238, 4.4)): A.em('cinto'); A.tubo([sai(Y, x, 2) for x in np.linspace(0, 360, 25)], [r, r], 5, False, 0)
for i in range(NV):                                                         # presa curva com capuz de ouro em cada vareta
    x = i * 360 / NV; c = sai(384, x); f = uni(c - V(0, c[1], -8)); d = V(0, 1, 0); A.em('capuz'); A.tubo([c - d * 9, c - d * 3 + f * 1, c + d * 6 + f * 1], [6, 14, 11.5], 8, False, 0); A.em('presa'); unha([(*(c + d * 3), 10.6), (*(c + d * 16 + f * 3), 10), (*(c + d * 32 + f * 1.6), 6.4), (*(c + d * 50 - f * 7), .4)], 6)
# ---- badalo em espigao
A.em('badalo'); A.tubo([(0, 296, -4), (0, 344, 2), (0, 366, 6), (0, 420, 14), (0, 456, 19), (0, 487, 23)], [9, 12.5, 14, 10, 6, .4], 8, False, 0); A.em('flange'); A.tubo([(0, 336, 1), (0, 341, 1.6), (0, 349, 2.6), (0, 354, 3.4)], [12, 21, 21, 13], 9, False, 0)
# ---- corpete: peito aberto em V, cintura de vespa
g('tronco', 'corpete', [(0, 204, 2, 25, 22), (0, 190, 2, 19, 17), (0, 176, 2, 21, 18), (0, 156, 1, 33, 24), (0, 138, -2, 42, 26), (0, 122, -6, 28, 20), (0, 106, -4, 13, 13)], 8); g('tronco', 'ombro', [(26, 140, -4, 22, 20), (48, 142, -6, 20, 20)], 8); g('tronco', 'peito', [(12, 150, 16, 13, 10), (24, 142, 14, 12, 10)], 6)
A.em('aroc'); A.aro((0, 186, 2), (0, 1, 0), 19, 8, 5, False, 14, 17)
A.em('lirio'); L = []
for Y, r, k in ((193, 17, 0), (186, 21, 0), (178, 29, 1), (171, 39, 2.6)): L.append([(r * np.sin(x), Y - 5 * k * abs(np.cos(2 * x)) ** 3, 2 + r * .84 * np.cos(x)) for x in np.linspace(0, 2 * np.pi, 25)])
A.grade(np.array(L), False, 2)
for y, z, r, h in ((183, 24, 7, 13), (232, 63, 8.5, 17)):                    # gemas em losango na cintura e no cinto
    A.em('gemat' if y < 200 else 'gemas'); A.grade(np.array([[(0, y - h, z), (0, y - h, z)], [(-r, y, z), (0, y, z + r * .7)], [(0, y + h, z + 2), (0, y + h, z + 2)]], float), False); A.grade(np.array([[(0, y - h, z), (0, y - h, z)], [(0, y, z + r * .7), (r, y, z)], [(0, y + h, z + 2), (0, y + h, z + 2)]], float), False); A.em('aroat' if y < 200 else 'aroas'); A.tubo([(0, y - h - 3, z), (r + 3, y, z), (0, y + h + 3, z + 2), (-r - 3, y, z), (0, y - h - 3, z)], [2, 2], 4, False, 0)
# ---- gola alta em funil, aberta na frente, com pontas para fora
gg = np.linspace(38, 322, 15); A.em('gola'); L = []
for t in np.linspace(0, 1, 5): L.append([(I(t, [0, .45, 1], [23, 31, 58]) * np.sin(np.radians(x)) * (1 + .10 * t * abs(np.sin(np.radians(x)))), 140 - 54 * t - 7 * t * t * abs(np.sin(np.radians(x))) ** 6, -6 + I(t, [0, 1], [20, 31]) * np.cos(np.radians(x)) - 5 * t) for x in gg])
A.grade(np.array(L), False, 2); A.em('golab'); A.tubo(L[-1], [2.4, 2.4], 4, False, 0)
for i in (0, -1): A.tubo([q[i] for q in L], [1.6, 2.4], 4, False, 0)
# ---- cabeca palida e afilada, barba em penas, coroa de agulha e chifres em lamina
g('cabeca', 'cranio', [(0, 84, -5, 16, 16), (0, 92, 2, 15, 14), (0, 100, 9, 10.5, 10), (0, 107, 17, 5.5, 5.5), (0, 112, 22, 2.4, 2.4)], 4); g('cabeca', 'malar', [(6, 100, 14, 3, 3), (13, 95, 8, 3.4, 3.4), (22, 88, -3, .5, .5)], 2, 2); g('cabeca', 'orbita', [(4, 97, 16, 2, 2), (8.5, 93.5, 12, 3, 2.4), (13, 90, 6, 1.6, 1.6)], 1.6, cava=True); g('cabeca', 'pescoco', [(0, 100, -6, 11, 11), (0, 122, -6, 14, 13)], 4)
g('cabeca', 'fundo', [(0, 108, 9, 13, 8), (0, 122, 13, 16, 8), (0, 138, 17, 11, 7)], 5)
A.em('barba')                                                               # penas soltas em tres camadas, da mais comprida para a mais curta
for a, y, z, w, da, z0 in ((0, 166, 30, 8, 0, 0), (13, 157, 28, 7, 4, 0), (24, 146, 24, 6.6, 6, 0), (7, 147, 34, 6.4, 1, 4), (32, 133, 18, 6, 6, 0), (18, 136, 31, 6, 4, 4), (0, 138, 37, 6, 0, 7), (37, 120, 13, 5.4, 4, 1), (26, 123, 24, 5.2, 4, 5), (10, 128, 34, 5.2, 2, 7), (36, 107, 9, 4.6, 1, 3), (27, 98, 9, 4, -2, 4)):
    b = V(a * .22, 107 - (y < 104) * 3, 19 + z0); e = V(a, y, z); q = b * .5 + e * .5 + V(da * .6, 0, 3); A.mecha([(*b, w * .45, 1.6), (*(b * .72 + q * .28), w * .85, 3), (*q, w, 3.2), (*(q * .45 + e * .55), w * .62, 2.4), (*e, .3, .3)], (0, 120, -10), 6, 2, a > 0)
g('coroa', 'elmo', [(0, 88, -7, 19, 18), (0, 79, -8, 19, 18), (0, 70, -11, 13.5, 13), (0, 58, -14, 9.5, 9.5)], 3, ponta=.4); g('coroa', 'agulha', [(0, 64, -12, 13, 12.4), (0, 53, -15, 11.6, 11), (0, 44, -18, 8, 8), (0, 28, -24, 5, 5), (0, 23, -26, 5.4, 5.4), (0, 8, -33, .4, .4)], 2)
for x, z, y in ((0, 8, 60), (12, 1, 56), (13, -16, 54), (0, -26, 56)): g('coroa', 'pinaculo', [(x, 82, z, 4, 4), (x * .92, 70, z - 3, 3, 3), (x * .86, y, z - 7, .4, .4)], 1.4, par=x > 0)
g('coroa', 'aba', [(3, 87, 11, 2, 2), (11, 81, 8, 2.4, 2.4), (19, 77, -4, 2.4, 2.4)], 1.6)
A.em('chifre'); C = curva([(10, 82, -6, 5), (24, 75, -12, 6.4), (40, 65, -20, 8.4), (51, 51, -29, 10.6), (47, 36, -38, 8.6), (34, 25, -45, 5), (17, 15, -51, .4)], 3); t = np.gradient(C[:, :3], axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; n_ = np.cross(t, V(.15, .25, 1)); n_ /= np.linalg.norm(n_, axis=1)[:, None]; e_ = np.cross(t, n_)
A.grade(np.array([[c[:3] + n * c[3] * np.cos(w) * (1.25 if np.cos(w) < 0 else .8) + e * c[3] * .36 * np.sin(w) for w in np.linspace(0, 2 * np.pi, 9)] for c, n, e in zip(C, n_, e_)]))
# ---- torres de orgao sobre os ombros, numa concha de ouro
TC = V(76, 134, -8); A.em('concha'); A.tubo([TC + V(-12, 30, 2), TC + V(-6, 20, 1), TC + V(0, 9, 0), TC + V(0, 1, 0)], [3, 16, 28, 33], 12, True, 0); A.em('prato'); A.tubo([TC + V(0, 3, 0), TC + V(0, -1, 0), TC + V(0, -5, 0), TC + V(0, -5.5, 0)], [33, 36, 34, .5], 14, True, 0)
for x, z, y, r in ((-28, 6, 116, 5), (-19, 15, 108, 5.6), (-8, 20, 97, 6.2), (6, 14, 53, 8.4), (18, 10, 74, 7), (28, 1, 84, 6.4), (-15, -12, 101, 6), (3, -14, 78, 7.4), (20, -13, 86, 6.4)):
    x, z, r = x * .9, z * .9, r * .92; b = TC + V(x, -4, z); h = V(TC[0] + x, y, TC[2] + z); A.em('tubo'); A.tubo([b, (b + h) / 2, h], [r, r, r], 7, True, 0); A.em('telha'); A.tubo([h + V(0, 2.5, 0), h + V(0, -.5, 0), h + V(0, -r * .9, 0), h + V(0, -r * 2.6, 0)], [r * 1.1, r * 1.34, r * .75, .3], 7, True, 0)
def flor(c, r, n, tag='no', par=True):
    c = V(*c); n = uni(V(*n)); u = uni(np.cross(n, (0, 1, 0))); v = np.cross(n, u)
    for w in np.arange(5) * 2 * np.pi / 5 + .3: q = c + (u * np.sin(w) + v * np.cos(w)) * r * 1.05; A.em(tag); A.tubo([q - n * r * .55, q - n * r * .1, q + n * r * .45], [r * .3, r * .72, r * .2], 5, par, 0)
    A.tubo([c, c + n * r * .5, c + n * r * .85], [r * .9, r * .7, .3], 5, par, 0)
flor((37, 134, 24), 6.4, (.3, 0, 1), 'flora'); flor((0, 111, 35), 5, (0, 0, 1), 'florb', False)
# ---- bracos: um baixo a frente (E), um erguido (D); mangas de morcego que nascem do ombro
A.um.update(bracoE=1, bracoD=-1, mangaE=1, mangaD=-1)
def dedo(parte, s, base, junta, ponta, r, alto):
    """Dedo de osso: falange, no, argola de ouro e garra comprida em foice."""
    b, j, t = V(*base), V(*junta), V(*ponta); g(parte, 'dedo', [(*b, r * 1.15, r * 1.15), (*((b + j) / 2), r * .82, r * .82), (*j, r * 1.12, r * 1.12)], 2.5); d = uni(j - b); a = V(*alto); q = lambda k: j * (1 - k) ** 2 + 2 * k * (1 - k) * ((j + t) / 2 + a) + t * k * k; S = lambda v: tuple(V(s, 1, 1) * v)
    A.em('argola' + parte[-1]); A.tubo([S(j - d * 1.5), S(j), S(j + d * 3), S(j + d * 4.5)], [r * 1.05, r * 1.5, r * 1.45, r], 7, False, 0); A.em('garra' + parte[-1]); unha([(*S(j + d * 1), r * 1.05), (*S(q(.12)), r * 1.28), (*S(q(.34)), r * 1.15), (*S(q(.58)), r * .82), (*S(q(.82)), r * .42), (*S(t), .3)], 6)
def cuffs(tag, s, L):
    for c, e, r, x in L: c, e = V(*c) * V(s, 1, 1), uni(V(*e) * V(s, 1, 1)); u = uni(np.cross(e, (0, .02, 1))); v = np.cross(e, u); w = np.linspace(0, 2 * np.pi, 13); o = np.cos(w)[:, None] * u + np.sin(w)[:, None] * v; A.em(tag); A.grade(np.array([c + e * x * q + o * r * k for q, k in ((-1, .9), (-.2, 1.1), (.5, 1.34), (.75, 1.3), (.55, .95))]), False)
g('bracoE', 'braco', [(52, 144, -2, 20, 20), (78, 162, 4, 20, 20), (97, 184, 14, 17, 17), (107, 206, 34, 14, 14), (112, 222, 54, 11, 11)], 6); g('bracoE', 'palma', [(112, 222, 54, 12, 11), (112, 234, 70, 18, 12), (112, 242, 82, 17, 9)], 5)
cuffs('cremaE', 1, [((84, 167, 6), (.62, .72, .25), 19.5, 13)]); cuffs('cremeE', 1, [((98, 187, 17), (.42, .72, .55), 17.5, 13), ((106, 204, 33), (.25, .62, .74), 15, 12)]); cuffs('ouroE', 1, [((111, 220, 52), (.12, .55, .8), 12.5, 7)])
for b, j, t, r, h in (((98, 238, 78), (76, 240, 96), (56, 282, 116), 6.2, (-16, -14, 6)), ((108, 246, 88), (104, 254, 114), (106, 306, 136), 6.6, (0, -10, 18)), ((120, 246, 86), (132, 258, 108), (146, 310, 124), 6.4, (12, -8, 14)), ((127, 240, 74), (150, 250, 84), (172, 296, 92), 5.8, (14, -10, 8))): dedo('bracoE', 1, b, j, t, r, h)
g('bracoD', 'braco', [(52, 144, -2, 20, 20), (84, 152, 14, 20, 20), (118, 156, 34, 18, 18), (140, 148, 50, 17, 17), (150, 124, 62, 14, 14), (150, 100, 70, 11, 11)], 6); g('bracoD', 'palma', [(150, 100, 70, 12, 11), (147, 84, 76, 18, 12), (144, 72, 80, 18, 9)], 5)
cuffs('cremeD', -1, [((146, 138, 55), (.25, -.85, .4), 17.5, 13)]); cuffs('cremaD', -1, [((122, 157, 36), (.8, -.1, .55), 20, 16)]); cuffs('ouroD', -1, [((150, 102, 69), (0, -.95, .3), 12.5, 7)])
for b, j, t, r, h in (((158, 74, 78), (168, 48, 86), (142, 12, 108), 6.4, (20, -18, 4)), ((146, 68, 82), (140, 40, 94), (110, 26, 122), 6.6, (8, -22, 6)), ((134, 72, 84), (118, 56, 98), (100, 64, 124), 6.2, (-4, -20, 6)), ((132, 84, 80), (116, 80, 92), (114, 106, 112), 5.6, (-14, -6, 8))): dedo('bracoD', -1, b, j, t, r, h)
def foice(tag, s, fora, pontas, funda, bojo=8, dobra=6., estica=16, nv=5, passo=5):
    """Pano em foice: borda de fora lisa, borda de dentro em recortes (pontas = onde o pano pinga), nervura em cada ponta. A ultima ponta fecha a foice."""
    O = curva(fora, 6); P = [V(*q) for q in pontas]; d = np.r_[0, np.cumsum([np.linalg.norm(b - a) for a, b in zip(P, P[1:])])]; d /= d[-1]; D = np.r_[0, np.cumsum(np.linalg.norm(np.diff(O, axis=0), axis=1))]; D /= D[-1]
    P[1:-1] = [q + uni(q - P[i] + V(0, 12, 0)) * estica for i, q in enumerate(P[1:-1])]; at = lambda u: V(*[I(u, D, O[:, i]) for i in range(3)]); C = []; w0 = []
    for i, (a, b) in enumerate(zip(P, P[1:])):
        for w in np.linspace(0, 1, passo + 1)[(i > 0):]:
            u = d[i] * (1 - w) + d[i + 1] * w; o = at(u); c = (a + b) / 2; c = c + (at((d[i] + d[i + 1]) / 2) - c) * (funda[i] if hasattr(funda, '__len__') else funda); w = w if w in (0, 1) else .5 - .5 * np.sign(.5 - w) * abs(1 - 2 * w) ** .8; e = a * (1 - w) ** 2 + 2 * w * (1 - w) * c + b * w * w; C.append((o, e)); w0.append(np.cos(2 * np.pi * w))
    v = np.linspace(0, 1, nv + 1); G = np.array([[o * (1 - k) + e * k for k in v] for o, e in C]); n = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); n /= np.linalg.norm(n, axis=2)[..., None] + 1e-9; n = uni(n.mean((0, 1))); n = n * (1 if n[2] < 0 else -1)
    L = np.linalg.norm(G[:, -1] - G[:, 0], axis=1); L = np.minimum(L / 60, 1); G = G + n * ((bojo * np.sin(np.pi * v) + dobra * np.array(w0)[:, None] * v ** .7) * L[:, None])[..., None]
    A.em(tag); A.grade(G * V(s, 1, 1), False, 2)
foice('panoE', 1, [(44, 124, -24), (92, 156, -50), (146, 214, -84), (188, 284, -108), (214, 352, -120), (213, 412, -114), (188, 474, -96)], [(40, 150, 18), (56, 216, 26), (94, 262, 6), (130, 302, -24), (158, 346, -52), (180, 394, -78), (188, 474, -96)], (.2, .62, .66, .7, .74, .62), 12, 7)
foice('ganchoE', 1, [(44, 122, -30), (108, 146, -66), (170, 194, -108), (212, 244, -132), (232, 318, -142)], [(44, 140, -20), (118, 190, -68), (176, 248, -108), (232, 318, -142)], (0, .1, .8), 6, 2, 0)
foice('frenteE', 1, [(46, 134, 16), (66, 162, 18), (74, 204, 12), (74, 262, -4)], [(34, 146, 12), (36, 190, 10), (50, 222, 4), (74, 262, -4)], (.2, .6, .7), 4, 2, 8)
foice('panoD', -1, [(44, 124, -22), (110, 146, -16), (166, 188, -14), (200, 246, -34), (214, 312, -60), (204, 372, -82), (170, 430, -92)], [(38, 152, 4), (48, 218, 0), (84, 262, -14), (122, 294, -36), (156, 338, -62), (170, 430, -92)], (.2, .62, .66, .72, .66), 12, 7)
foice('ganchoD', -1, [(146, 104, 74), (170, 110, 58), (194, 150, 30), (212, 196, 6), (224, 246, -14)], [(130, 150, 50), (152, 192, 30), (184, 210, 8), (224, 246, -14)], (.1, .3, .8), 5, 2, 0)
foice('ganchoF', -1, [(100, 140, -26), (164, 166, -26), (210, 220, -50), (232, 316, -80)], [(96, 160, -14), (148, 208, -26), (190, 256, -48), (232, 316, -80)], (0, .1, .8), 6, 2, 0)
foice('frenteD', -1, [(42, 134, 16), (84, 134, 38), (122, 146, 62), (150, 190, 48), (140, 268, 12)], [(38, 152, 14), (52, 204, 16), (88, 230, 20), (140, 268, 12)], (.3, .62, .72), 7, 4, 14)
g('mangaE', 'manga', [(44, 142, -8, 22, 22), (72, 158, -2, 24, 23), (88, 174, 6, 21, 21)], 6); g('mangaD', 'manga', [(44, 142, -8, 22, 22), (84, 153, 10, 21, 20), (118, 157, 32, 20, 20)], 6)
A.em('capa'); A.mecha([(38, 140, 14, 9, 3), (47, 154, 22, 15, 3), (53, 170, 23, 10, 3), (60, 188, 22, .4, .4)], (30, 160, -60), 6, 2); A.mecha([(98, 142, -2, 9, 3), (108, 158, 2, 11, 3), (116, 172, 2, 7, 3), (126, 184, 0, .4, .4)], (60, 150, -40), 6, 2)
# ---- de um lado so: corda em laco, flores, fitas e guizo
C = curva([(108, 136, -18), (122, 118, -26), (146, 98, -40), (176, 98, -52), (200, 118, -60), (205, 146, -62), (186, 174, -58), (156, 188, -48), (124, 184, -34), (98, 168, -22)], 4); t = np.gradient(C, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; u = np.cross(t, (.2, .1, .97)); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(t, u); w = np.linspace(0, 26, len(C))
for i, f in enumerate((0, np.pi)): A.em('corda' + 'ab'[i]); A.tubo(C + (np.cos(w + f)[:, None] * u + np.sin(w + f)[:, None] * v) * 3.6, [5.6, 5.6], 6, False, 0)
flor((122, 120, -17), 8, (.1, 0, 1), 'florv', False); flor((184, 176, -48), 8, (.1, 0, 1), 'florv', False)
A.em('fita')
for L in ([(122, 122, -14, 3, 1.6), (124, 142, -10, 6, 1.6), (120, 158, -12, 6, 1.6), (118, 172, -16, .4, .4)], [(124, 122, -14, 3, 1.6), (142, 134, -10, 6, 1.6), (156, 142, -14, 6, 1.6), (170, 158, -18, .4, .4)], [(184, 178, -44, 3, 1.6), (182, 198, -40, 6, 1.6), (176, 214, -42, 6, 1.6), (174, 230, -46, .4, .4)], [(186, 178, -44, 3, 1.6), (204, 184, -40, 6, 1.6), (218, 192, -44, 6, 1.6), (232, 208, -48, .4, .4)]): A.em('fitag' if L[0][0] > 150 else 'fita'); A.mecha(L, (150, 150, -200), 5, 2, False)
A.em('elo'); fio([(188, 180, -46), (200, 194, -44), (210, 210, -44)], 1.8, 4); A.em('guizo'); A.tubo([(210, 206, -44), (210, 209, -44), (210, 214, -44), (210, 217, -44), (210, 218, -44)], [3, 7, 7, 4, 4], 8, False, 0); w = np.linspace(.12, np.pi - .02, 8); A.tubo([(210, 236 - 18 * np.cos(q), -44) for q in w], list(18 * np.sin(w)), 12, False, 0); A.em('guizob'); A.aro((210, 236, -44), (0, 1, 0), 17.4, 3.4, 1.8, False, 12)
A.k.update(cabeca=.006, coroa=.0065, bracoE=.0095, bracoD=.0095, tronco=.0105, mangaE=.0125, mangaD=.0125)
TRI = dict(tronco=1200, cabeca=1300, coroa=1300, bracoE=2600, bracoD=2600, mangaE=500, mangaD=600)
if __name__ == '__main__':
    S = os.path.join(AQUI, '..', 'ferramentas', '_saida'); A.faz(TRI); A.retrato(os.path.join(S, 'vol968.png'), foco=(0, 1.55, 0, 1.)); A.retrato(os.path.join(S, 'zoom968.png'), foco=(0, 2.35, 0, 2.1))
