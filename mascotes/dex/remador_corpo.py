"""Volume do Ornitorrinco-Remador (1054), medido em refs/opus-15/Ornitorrinco-Remador/prancha3d.png: a = X - 383, Y da frente, chao 468; perfil (6% maior na prancha): Y = (Yp - 497) / 1.065 + 10, z = (385 - Xp) / 1.065.
Um remo so, de duas pas, com duas pegadas: a mao direita embaixo e a esquerda em cima."""
from batuque import *
from cofre import ovo, anel
A = Argila(.0036, 468); g = A.g; R1 = lambda *v: V(*v)
g('cabeca', 'cranio', [(0, 74, 14, 30, 30), (0, 90, 20, 50, 46), (0, 112, 24, 54, 48), (0, 134, 22, 50, 44), (0, 158, 14, 50, 42), (0, 178, 8, 46, 40)], 12, 2, ponta=.3)
g('corpo', 'tronco', [(0, 142, 8, 46, 40), (0, 166, 6, 68, 50), (0, 200, 6, 84, 60), (0, 246, 12, 92, 72), (0, 290, 14, 92, 74), (0, 330, 12, 78, 70), (0, 370, 10, 58, 58), (0, 398, 8, 32, 34)], 14, 2)
g('corpo', 'coxa', [(58, 300, 0, 34, 44), (76, 328, 2, 48, 56), (82, 356, 4, 49, 56), (86, 384, 2, 38, 42), (88, 406, -2, 25, 28), (88, 430, -4, 22, 25), (88, 446, -2, 22, 25)], 5, 2, par=True)
J = brota(A, 'cabeca', (0, 118, 20))
for L in ([(40, 112, 44, 10, 7), (56, 118, 34, 16, 8), (74, 124, 22, 10, 5), (92, 122, 12, .5, .5)], [(42, 130, 42, 10, 7), (56, 136, 32, 14, 8), (70, 144, 20, 8, 4), (84, 147, 10, .5, .5)], [(44, 124, 0, 12, 8), (60, 132, -10, 16, 8), (74, 142, -20, 9, 4), (86, 146, -28, .5, .5)], [(24, 132, -30, 12, 8), (34, 142, -42, 15, 8), (42, 154, -48, 8, 4), (48, 162, -54, .5, .5)]): J('tufo', L)
# bico chato: uma casca de duas metades
def bico():
    Z = [(48, 28, 124, 11, 11), (64, 32, 124, 12, 12), (84, 38, 127, 11, 10), (104, 44, 131, 9, 9), (120, 43, 133, 8, 8), (131, 34, 134, 6.5, 6.5), (138, 18, 135, 4, 4), (140, .5, 135, .5, .5)]; Z = curva(np.array(Z, float), 2); w = np.linspace(0, 2 * np.pi, 21); G = []
    for z, r, Y, c, b in Z: s, q = np.sin(w), np.cos(w); y = np.where(q > 0, -c * q ** .8, b * abs(q) ** .8) if False else -np.sign(q) * abs(q) ** .85 * np.where(q > 0, c, b); G.append(np.stack([r * np.sign(s) * abs(s) ** .8, Y + y + 5.5 * (s ** 2) * (r / 44) ** 2, np.full(21, z)], 1))
    A.em('bico'); A.grade(fora_(np.array(G)), False)
bico()
# ---- chapeu de oito gomos, quatro bolas; por baixo, forro escuro
ZC = 18; TOPO = V(0, 42, 4); AB = [V(133, 97, ZC), V(-133, 97, ZC)]
VIRA = False
def chapeu():
    w = np.linspace(0, 2 * np.pi, 33); f = abs(((w * 4 / (2 * np.pi)) % 1) - .5) * 2; r = .84 + .16 * f ** 1.5; Y = 96 - 7 * (1 - f); rim = np.stack([np.sin(w) * 133 * r, Y, ZC + np.cos(w) * 119 * r], 1); G = [TOPO * (1 - h) + rim * h + V(0, 5, 0) * np.sin(np.pi * h) for h in (.02, .25, .5, .75, .96)] + [rim] + [rim + V(0, 3, 0)] + [(V(0, 80, 10) * (1 - h) + (rim + V(0, 3, 0)) * h) for h in (.9, .6, .3)]
    A.em('chapeu'); A.grade(np.array(G)[:, ::-1] if VIRA else np.array(G), False)
chapeu(); ovo(A, 'bolac', (0, 25, 2), 17, 16, 17, 14, 9, False); anel(A, 'cordaC', (0, 41, 3), (0, 1, 0), 9, 4, False, 12, 6)
for b in AB:
    q = lambda h, s=0: tuple(TOPO * (1 - h) + b * h + V(0, 5 * np.sin(np.pi * h) - 3.2 - s, 0)); corda(A, 'cordaC', [q(.06), q(.35), q(.68), q(.97)], 3.4, False, 7, 2); ovo(A, 'bolac', tuple(b + V(0, -1, 0)), 11.5, 11.5, 11.5, 12, 8, False); d = uni(b - TOPO); torno(A, 'cordaC', q(.60), [(-6, 3), (-5, 5.4), (5, 5.4), (6, 3)], d, 8, False)
# ---- remo
P0, P1 = V(-276, 447, 244), V(317, 15, -30); DR = P1 - P0; LR = np.linalg.norm(DR); DR = DR / LR; at = lambda t: P0 + DR * LR * t; GD, GE = at(.352), at(.690)
torno(A, 'cabo', tuple(at(.22)), [(0, .5), (0, 7.5), (LR * .22, 7.5), (LR * .222, 9.5), (LR * .236, 9.5), (LR * .238, 7.5), (LR * .32, 7.5), (LR * .322, 9.5), (LR * .336, 9.5), (LR * .338, 7.5), (LR * .565, 7.5), (LR * .565, .5)], DR, 10, False)
NR = V(.42, 0, .90); NR = uni(NR - DR * (NR @ DR)); WR = np.cross(NR, DR)
A.PN = getattr(A, 'PN', {})
def pa(tag, neck, d, L):
    """Pa de lona: losango torto com quatro varetas que saem da amarra."""
    w_ = np.cross(NR, d); O = [(0, -10), (.20, -30), (.37, -46), (.66, -34), (1, 0), (.80, 22), (.54, 42), (.24, 30), (0, 10), (0, -10)]; A.PN[tag] = (neck, d, w_, NR); O = np.array([(u * L, v) for u, v in O]); m_ = V(L * .45, 0, 0)[:2]
    G = np.array([neck + NR * h + d * (m_[0] + (O[:, :1] - m_[0]) * s) + w_ * (O[:, 1:] * s) for h, s in ((-3.6, .02), (-3.2, .5), (-2.2, .97), (0, 1.), (2.2, .97), (3.2, .5), (3.6, .02))]); A.em(tag); A.grade(fora_(G), False)
    for e in ((.40, -40), (.70, -26), (.985, 0), (.60, 34)): corda(A, 'vara', [tuple(neck - d * 6), tuple(neck + d * L * e[0] * .5 + w_ * e[1] * .52), tuple(neck + d * L * e[0] + w_ * e[1])], 4.4, False, 7, 2)
    for k in (-10, 0, 10): anel(A, 'amarra', tuple(neck + d * k), tuple(uni(d + w_ * (.28 if k else -.3))), 11.5, 5, False, 12, 6)
pa('pa0', at(.245), -DR, LR * .245); pa('pa1', at(.782), DR, LR * .218)
# ---- bracos
OD, CD, MD = (-78, 172, 2), (-116, 236, 26), tuple(GD); OE, CE, ME = (78, 170, 0), (138, 224, 14), tuple(GE)
tronco(A, 'bracoD', [(-56, 164, 2, 26, 26), (-82, 174, 2, 30, 30), (-104, 202, 12, 28, 28), (-116, 232, 26, 26, 26), (-106, 256, 58, 24, 24), (-88, 276, 90, 21, 21), (-72, 286, 110, 16, 16)], 13, False, 3)
tronco(A, 'bracoE', [(56, 160, 0, 26, 26), (84, 170, -2, 29, 29), (112, 200, 0, 29, 29), (138, 224, 10, 27, 27), (144, 204, 30, 23, 23), (138, 178, 46, 20, 20), (134, 160, 52, 15, 15)], 13, False, 3)
def manga(tag, c0, c1, r0, r1, bico_, par=False, m=26):
    """Punho largo do gibao: boca aberta com uma ponta comprida virada para `bico_`; t.u de 0 a .5 e fora."""
    c0, c1 = V(*c0), V(*c1); d = uni(c1 - c0); H = np.linalg.norm(c1 - c0); f = V(*bico_); f = uni(f - d * (f @ d)); s = np.cross(d, f); w = np.linspace(0, 2 * np.pi, m + 1); q = np.clip(np.cos(w), 0, 1) ** 3; q2 = np.clip(np.cos(w * 3), 0, 1) ** 3; G = []
    for h, k, e, dentro in ((0, .90, 0, 0), (.06, 1., 0, 0), (.4, 1.0, .1, 0), (.75, 1.06, .45, 0), (1, 1.10, 1., 0), (1, 1.04, 1., 1), (.7, .96, .45, 1), (.4, .92, .1, 1)): r = (r0 + (r1 - r0) * h) * k; G.append(c0 + d * (h * H + e * (-q * 6 + q2 * 7))[:, None] + (f * np.cos(w)[:, None] + s * np.sin(w)[:, None]) * (r * (1 + e * (q * .75 + q2 * .10)))[:, None])
    A.em(tag); A.grade(np.array(G), par)
manga('mangaD', (-108, 206, 14), (-98, 266, 72), 31, 35, (-1, .35, -.1)); manga('mangaE', (126, 212, 2), (141, 188, 42), 34, 36, (.55, .8, -.2))
punho_f(A, 'maoD', tuple(GD), tuple(DR), (.15, .1, 1), 27, False); punho_f(A, 'maoE', tuple(GE), tuple(DR), (-.1, 0, 1), 27, False, -1)
# ---- faixa, nos e rabo
CT = lambda q, Y, f=4: V(np.sin(q) * (97 + f), Y, 13 + np.cos(q) * (78 + f))
for Y, k, r in ((272, 12, 10), (288, 14, 11), (304, 16, 11)): corda(A, 'faixa', [tuple(CT(q, Y + k * np.sin(q) + (0 if Y < 300 else 4), 1)) for q in np.linspace(0, 2 * np.pi, 21)[:-1]], r, False, 8, 1, True)
def no_flor(c, frente, lado):
    c = V(*c); f = uni(V(*frente)); s = uni(V(*lado)); b = V(0, 1, 0)
    for u, v in ((0, -22), (-26, 2), (26, 2)): m_ = c + s * u + b * v + f * 5; w = np.linspace(0, 2 * np.pi, 11)[:-1]; corda(A, 'nof', [tuple(m_ + s * np.cos(x) * (15 if v < 0 else 17) + b * np.sin(x) * (16 if v < 0 else 12)) for x in w], 5.6, False, 7, 1, True)
    ovo(A, 'nof', tuple(c + f * 6), 11, 11, 10, 10, 7, False); corda(A, 'nof', [tuple(c + s * 12 - b * 10 + f * 13), tuple(c - s * 12 + b * 10 + f * 13)], 5, False, 7, 1)
    for i, (u, v) in enumerate(((-12, 56), (15, 60))): corda(A, 'pingo', [tuple(c + b * 8 + s * u * .3 + f * 6), tuple(c + s * u * .8 + b * v * .5 + f * 8), tuple(c + s * u + b * (v - 10) + f * 6)], 5.4, False, 7, 2); ovo(A, 'pingo', tuple(c + s * u + b * v + f * 6), 14.5, 14.5, 14.5, 12, 8, False)
NF = V(34, 304, 92); no_flor(NF, (.25, 0, 1), (1, 0, -.25)); NC = V(31, 300, -72); no_flor(NC, (.25, 0, -1), (-1, 0, -.25))
RB = V(100, 322, -52); RC = V(188, 382, -200); dr = uni(RC - RB); corda(A, 'faixa', [(74, 304, -46), tuple(RB - dr * 4), tuple(RB + dr * 22)], 13, False, 8, 2)
tronco(A, 'cauda', [(*(RB + dr * h), r, r * .92) for h, r in ((14, 14), (28, 20), (48, 42), (80, 62), (118, 71), (156, 66), (186, 46), (201, 20), (205, .5))], 20, False, 3, (0, 1, 0))
for h in (12, 25, 38): anel(A, 'corr', tuple(RB + dr * h), tuple(uni(dr + V(0, .2 * (1 if h == 25 else -1), 0))), 21 + h * .14, 6.5, False, 14, 7)
for i, L in enumerate(([(128, 326, -76), (146, 286, -100), (180, 262, -136), (222, 256, -168), (246, 262, -186)], [(132, 332, -72), (160, 306, -96), (200, 292, -132), (242, 292, -166), (268, 302, -186)])):
    C = curva(np.array(L, float), 4); n = len(C); G = []
    for j, c in enumerate(C): t = j / (n - 1); w_ = 10 + 9 * np.sin(np.pi * min(1, t * 1.1) * .62); s = uni(np.cross(C[min(j + 1, n - 1)] - C[max(j - 1, 0)], V(.75, .1, .62))); e = np.linspace(-1, 1, 5); corte = np.array([14, 2, -14, 2, 14]) * max(0, (t - .72) / .28); T_ = uni(C[min(j + 1, n - 1)] - C[max(j - 1, 0)]); G.append(c + s * (e * w_)[:, None] + T_ * corte[:, None])
    A.em(f'fita{i}'); A.grade(np.array(G), False, 2)
# ---- rolo nas costas, tres amarras e alcas
RO0, RO1 = V(116, 176, -74), V(-122, 178, -84); er = uni(RO1 - RO0); LL = np.linalg.norm(RO1 - RO0); torno(A, 'rolo', tuple(RO0), [(-1, .5), (0, 20), (1, 31), (4, 33), (LL * .5, 33), (LL - 4, 33), (LL - 1, 31), (LL, 20), (LL + 1, .5)], er, 22, False)
for h in (.20, .47, .74): c = RO0 + er * LL * h; anel(A, 'alca', tuple(c), tuple(er), 34.5, 4.2, False, 20, 6); no_c(A, 'alca', tuple(c + V(0, 10, -35)), 7.5, tuple(er), (0, 0, -1), False)
for e in (1, -1): corda(A, 'alca', [(e * 58, 150, -66), (e * 62, 138, -34), (e * 60, 138, 4), (e * 56, 152, 42), (e * 60, 182, 62), (e * 76, 214, 58), (e * 92, 226, 26), (e * 88, 214, -30), (e * 74, 196, -60)], 4.4, False, 7, 3); no_c(A, 'alca', (e * 60, 184, 66), 8.5, (0, 1, 0), (0, 0, 1), False)
# ---- pes de pato e esporao
def pe():
    """Pe de pato: anel com tres dedos, membrana cavada e calcanhar redondo, tudo numa casca."""
    B = [(40, 92), (62, 88), (98, 122), (130, 90), (180, 54), (136, 6), (118, -30), (88, -40), (60, -30), (50, 20)]; n = 6; R = []
    for i, (q, r) in enumerate(zip(B, B[1:] + B[:1])):
        for k in range(n): t = k / n; R.append((q[0] + (r[0] - q[0]) * t, q[1] + (r[1] - q[1]) * t))
    R = np.array(R + R[:1]); c = np.array([88., -8.]); f = R[:, 1] > 30; dg = np.zeros(len(R)); dg[[0, n * 2, n * 4, len(R) - 1]] = 1; G = []
    for i in range(len(R)): dg[i] = max(np.exp(-((i - j) / 2.2) ** 2) for j in (0, n * 2, n * 4, len(R) - 1))
    for h, alt in ((.16, 52), (.24, 44), (.42, 30), (.62, 18), (.82, 9), (.96, 5), (1., 1.5), (.9, 0), (.4, 0)):
        q = c + (R - c) * h; G.append(np.stack([q[:, 0], 468 - alt - dg * (alt * .22 * h if alt > 2 else 0), q[:, 1]], 1))
    A.em('pe'); A.grade(fora_(np.array(G)), True)
pe()
tronco(A, 'esporao', [(60, 436, -22, 7, 7), (48, 434, -24, 7, 7), (42, 424, -26, 5, 5), (40, 410, -28, .5, .5)], 8, True, 3)
TRI = dict(cabeca=2200, corpo=6000); A.k.update(cabeca=.0125, corpo=.015)
if __name__ == '__main__': foto(A, TRI, 1054, 2.2)
