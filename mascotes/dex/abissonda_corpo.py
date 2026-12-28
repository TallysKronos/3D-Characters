"""Volume da Abissonda (1052), medido em refs/opus-15/Abissonda/prancha3d.png: a = X - 391, Y da frente, flutua (chao 540); perfil Y = Yp - 495 e z = 330 - Xp.
Tubarao-martelo abissal com dois sinos no lugar das nadadeiras, cabine de bolha e fitas. A bolha transparente mora em outro arquivo (bolha() devolve a malha), presa ao osso 'bolha'."""
from batuque import *
from cofre import viga, anel, ovo
A = Argila(.0082, 540); g = A.g
CO = [(150, 306, 60, 44), (110, 305, 74, 53), (60, 305, 83, 59), (0, 305, 87, 61), (-60, 305, 84, 60), (-115, 305, 74, 57), (-165, 302, 60, 51), (-215, 292, 45, 43), (-258, 270, 31, 35), (-290, 238, 21, 28), (-307, 200, 15, 21), (-312, 164, 11, 15)]
g('corpo', 'corpo', [(0, Y, z, w, h) for z, Y, w, h in CO], 10, **UPF, ponta=.4)
def lado(Y, z, f=0.): z_ = -z; c, w, h = [float(np.interp(z_, [-q[0] for q in CO], [q[i] for q in CO])) for i in (1, 2, 3)]; return ((w + f) * (max(0., 1 - ((Y - c) / (h + f)) ** 2)) ** .5, Y, z)
g('corpo', 'poco', [(0, 200, 0, 58, 64), (0, 268, 0, 56, 62), (0, 290, 0, 43, 58), (0, 322, 0, 39, 54)], 3, cava=True, quad=3., ponta=.05)
# cabeca: martelo em arco, focinho e boca de dentes
g('cabeca', 'martelo', [(0, 281, 246, 24, 38), (30, 278, 236, 22, 35), (62, 274, 214, 18, 28), (98, 276, 190, 17, 24), (130, 280, 170, 21, 27), (158, 283, 156, 29, 35), (176, 284, 150, 28, 33)], 8, frente=(0, -1, 0), ponta=.75, par=True)
g('cabeca', 'testa', [(0, 280, 110, 74, 40), (0, 274, 160, 64, 34), (0, 274, 205, 46, 26), (0, 278, 240, 24, 16)], 12, **UPF, ponta=.4)
g('cabeca', 'focinho', [(0, 314, 112, 74, 56), (0, 317, 140, 75, 57)] + [(0, 319.5, 165 + 97 * np.sin(q), 75 * np.cos(q) ** .9, 58 * np.cos(q) ** .9) for q in np.radians([2, 14, 26, 37, 47, 56, 64, 71, 77, 82, 86, 88.5])], 8, **UPF, ponta=.2)
BO = [(y, 49 * max(0., 1 - ((y - 318) / 25) ** 2) ** .5) for y in np.linspace(311, 341, 16)]; boca_d(g, 'cabeca', BO, 302, 200, 3.)
g('cabeca', 'labio', [(0, 309, 196, 34, 12), (0, 310, 234, 30, 12), (0, 309, 250, 20, 9)], 4, **UPF, ponta=.6)
lingua(A, 'lingua', [(0, 339, 196, 24, 8), (0, 336, 220, 23, 8), (0, 336, 236, 15, 6), (0, 339, 244, .5, .5)], 10, 2)
def zb(a): return 257 - .0185 * a * a
for a in (7, 20, 33): y0 = 319 - 12 * (a / 43) ** 2; garra_(A, 'dente', [(a, y0 - 3, zb(a) - 13, 6, 4), (a, y0 + 1, zb(a) - 12, 5.4, 3.6), (a, y0 + 11, zb(a) - 13, .4, .4)], (0, 0, 1), True, 5, 1)
for a, Y in ((0, 342), (13, 340), (24, 334)): garra_(A, 'dente', [(a, Y + 1, zb(a) - 32, 5, 3.4), (a, Y - 4, zb(a) - 29, 4.6, 3.2), (a, Y - 12, zb(a) - 25, .4, .4)], (0, 0, 1), a > 0, 5, 1)
tronco(A, 'chifre', [(178, 280, 138, 20, 24), (189, 260, 137, 17, 21), (186, 244, 140, 13, 17), (171, 232, 146, 8, 10), (145, 224, 152, .5, .5)], 8, True, 3, (0, 0, 1))
# cauda: duas nadadeiras de lua
zc = lambda a, Y: -311 + .84 * a - .30 * (160 - Y)
def nadadeira(tag, FO_, DE, esp=9., n=5, liso=3):
    """Lua inteira com o cabo na barriga de dentro: beira de fora e de dentro casadas ponto a ponto, corte em lente."""
    O, I_ = curva(FO_, liso), curva(DE, liso); v = np.r_[np.linspace(0, 1, n), np.linspace(1, 0, n)[1:]]; e = np.r_[np.sin(np.pi * np.linspace(0, 1, n)), -np.sin(np.pi * np.linspace(1, 0, n))[1:]]; G = []
    for o, i in zip(O, I_): q = o[None] * (1 - v[:, None]) + i[None] * v[:, None]; k = min(1., np.linalg.norm(o - i) / 34); no = uni(V(-.84, -.30, 1)); G.append(np.stack([q[:, 0], q[:, 1], zc(q[:, 0], q[:, 1])], 1) + no * (e * esp * k)[:, None])
    A.em(tag); A.grade(np.array(G), True)
nadadeira('lua', [(21, 14), (46, 17), (73, 26), (98, 40), (121, 59), (138, 82), (148, 107), (153, 131), (152, 154)], [(21, 14), (45, 36), (48, 58), (38, 84), (0, 158), (44, 113), (80, 98), (118, 107), (152, 154)])
g('corpo', 'raiz', [(0, 206, -308, 14, 18), (0, 168, -314, 11, 14), (0, 150, -312, 7, 10)], 6, ponta=.5)
# cabine: beira, quatro bolas, banco e manche
RB = lambda q, k=1.: (86 * k * np.sign(np.cos(q)) * abs(np.cos(q)) ** .8, 243, 88 * k * np.sign(np.sin(q)) * abs(np.sin(q)) ** .8); Q24 = np.linspace(0, 2 * np.pi, 25); A.em('piso'); A.grade(np.array([[(RB(q, k)[0], 246, RB(q, k)[2]) for q in Q24] for k in (1., .66)]), False)
corda(A, 'beira', [RB(q) for q in Q24[:-1]], 7, False, 8, 1, True); [ovo(A, 'bola', (90, 236, z), 17, 17, 17, 12, 8, True) for z in (90, -92)]
def bloco(tag, c, w, h, d, tomba=0., ch=.22, par=False): c = V(*c); u = V(0, np.cos(np.radians(tomba)), np.sin(np.radians(tomba))) * h; viga(A, tag, [c - u, c - u * .5, c + u * .5, c + u], (0, 0, 1), w, d, par, ch)
bloco('estofo', (0, 236, -45), 34, 44, 9, 10, .4); bloco('estofo', (0, 279, -18), 34, 11, 30, 0, .3)
corda(A, 'arco', [(43, 262, 20), (43, 242, 14), (42, 232, -8), (42, 210, -28), (38, 191, -44), (22, 184, -52), (-22, 184, -52), (-38, 191, -44), (-42, 210, -28), (-42, 232, -8), (-43, 242, 14), (-43, 262, 20)], 6, False, 8, 3); bloco('painel', (0, 258, 46), 34, 20, 9, -16, .3); corda(A, 'manche', [(17, 244, 40), (18, 234, 34), (19, 226, 28)], 4, True, 6, 1)
# sinos e badalos
EIX = uni(V(.19, .90, .38)); T0 = V(82, 306, 58); sino = lambda h, r: (h, r)
torno(A, 'sino', T0, [(-6, .4), (-5, 22), (0, 34), (10, 41), (32, 47), (66, 56), (100, 67), (124, 77), (132, 86), (140, 88), (144, 84), (140, 77)], EIX, 24, True); torno(A, 'dentro', T0, [(141, 78), (122, 68), (80, 54), (40, 40), (24, .4)], EIX, 20, True)
P0 = T0 + EIX * 60; BL = T0 + EIX * 137 + V(0, 4, 6); D_ = BL - P0
for s, r in ((.12, 6), (.32, 6), (.50, 6.5), (.66, 7), (.80, 7.5)): ovo(A, 'conta', tuple(P0 + D_ * s), r, r * 1.35, r, 8, 5, True)
corda(A, 'conta', [tuple(P0 - D_ * .1), tuple(P0 + D_ * .9)], 3.2, True, 5, 0); ovo(A, 'badalo', tuple(BL), 21, 21, 21, 14, 9, True)
# cordas vermelhas e fitas
trancada(A, 'corda', [(90, 246, 92), (100, 262, 62), (102, 284, 26), (99, 308, -8)], 5, 6.5, 5); trancada(A, 'corda', [(90, 248, 88), (100, 268, 40), (102, 276, -10), (98, 268, -58), (90, 248, -90)], 4.5, 5.5, 7); no_c(A, 'no', (92, 254, 92), 13, (0, .5, -1), (1, 0, 0), True); no_c(A, 'no', (92, 254, -92), 13, (0, 0, 1), (1, 0, -.3), True)
F1 = [(100, 304, -6, 9, 5), (112, 330, -40, 10, 5), (138, 362, -84, 13, 4), (174, 384, -132, 17, 4), (206, 388, -182, 20, 3.5), (232, 388, -222, 22, 3), (240, 398, -244, 21, 2)]; F2 = [(99, 308, 0, 9, 5), (116, 346, -22, 11, 5), (142, 386, -52, 14, 4), (172, 424, -88, 18, 4), (196, 452, -124, 21, 3.5), (206, 470, -156, 23, 3), (200, 486, -178, 22, 2)]; F3 = [(94, 262, -96, 7, 5), (100, 282, -100, 10, 5), (104, 304, -102, 13, 4), (103, 324, -102, 15, 2.5)]
def fita_v(tag, L, lado_, racha=16.):
    """Fita chata com a ponta em V; lado_ = para onde vai a largura."""
    C = curva(L, 4); X = C[:, :3]; n1 = lambda q: q / np.linalg.norm(q, axis=1)[:, None]; t = n1(np.gradient(X, axis=0)); w = np.array(lado_, float); w = n1(w - t * (t @ w)[:, None]); n = np.cross(t, w); q = np.linspace(-1, 1, 5); G = X[:, None] + w[:, None] * (q[None, :, None] * C[:, 3][:, None, None]) + n[:, None] * ((1 - q ** 2)[None, :, None] * C[:, 3][:, None, None] * .22)
    G[-1] += t[-1] * (racha * (abs(q) - .5))[:, None]; A.em(tag); A.grade(G, True, 2)
F1, F2 = [q[:4] for q in F1], [q[:4] for q in F2]
fita_v('fita', F1, (.25, 1, .2)); fita_v('fitb', F2, (.7, .55, .7)); fita_v('fitc', [q[:4] for q in F3], (0, 0, 1), 10.)
def bolha(n=64, m=26):
    """Casca de vidro: esfera cortada na beira. Devolve P (metros), N e T."""
    R_, C, f0 = 88., V(0, 222, 0), np.degrees(np.arccos(-22 / 88.)); w, h = np.linspace(0, 2 * np.pi, n + 1), np.radians(np.linspace(0, f0, m + 1)); N = np.array([[(np.sin(b) * np.sin(a), np.cos(b), np.sin(b) * np.cos(a)) for a in w] for b in h]).reshape(-1, 3); P = np.array([A.p(*(C + q * V(1, -1, 1) * R_)) for q in N]); i = np.arange(len(N)).reshape(m + 1, n + 1); a, b, c, d = i[:-1, :-1].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel(), i[:-1, 1:].ravel(); return P, N, np.r_[np.c_[a, b, c], np.c_[a, c, d]]
TRI = dict(corpo=3400, cabeca=6400); A.k.update(corpo=.026, cabeca=.014)
if __name__ == '__main__': foto(A, TRI, 1052, 4.0)
