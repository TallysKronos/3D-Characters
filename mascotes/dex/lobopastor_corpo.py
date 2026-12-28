"""Volume do Lobo-Pastor (1053), medido em refs/opus-15/Lobo-Pastor/prancha3d.png: a = X - 390, Y da frente, chao 480; perfil Y = Yp - 512 e z = 370 - Xp. Cajado na direita anatomica (-a), asa do manto e corrente na esquerda (+a). A frente manda na altura da cabeca."""
from batuque import *
from cofre import ovo
A = Argila(.0036, 480); g = A.g
# ---- cabeca do lobo e mascara de carneiro por cima, peca separada
g('cabeca', 'cranio', [(0, 142, 56, 26, 28), (0, 160, 64, 44, 42), (0, 184, 72, 47, 44), (0, 204, 74, 38, 38), (0, 224, 72, 22, 26)], 9, 2, ponta=.3)
g('cabeca', 'focinho', [(0, 196, 92, 34, 24), (0, 205, 116, 21, 18), (0, 213, 140, 14, 13.5), (0, 218, 158, 10.5, 10.5), (0, 219, 169, 6, 6)], 8, **UPF, ponta=.4)
g('corpo', 'tronco', [(0, 178, -10, 44, 44), (0, 205, -18, 66, 58), (0, 240, -20, 70, 62), (0, 280, -16, 60, 54), (0, 305, -12, 48, 44), (0, 322, -10, 26, 28)], 12, 2)
g('corpo', 'coxa', [(38, 292, -8, 34, 34), (56, 318, 2, 32, 33), (68, 346, 8, 25, 28), (74, 372, -8, 18, 20), (78, 392, -18, 16, 18), (82, 418, -14, 14, 15), (86, 444, -8, 18, 19)], 9, 2, par=True)
bolha(g, 'corpo', 'pe', (92, 460, 14), 27, 17, 34, 8)
J = brota(A, 'cabeca', (0, 180, 60))
for L in ([(38, 190, 88, 7, 5), (50, 200, 74, 12, 6), (62, 210, 62, 8, 4), (76, 214, 50, .5, .5)], [(36, 204, 92, 6, 5), (46, 216, 82, 11, 6), (52, 230, 74, 7, 4), (60, 240, 66, .5, .5)]): J('bochecha', L)
def casca_m(tag, F, n=25, m=9, esp=3.5):
    """Casca aberta com espessura: F(u, v) -> ponto e normal; u -1..1 de lado a lado, v 0..1 de cima a barra."""
    U_, V_ = np.linspace(-1, 1, n), np.linspace(0, 1, m); P = np.array([[F(u, v)[0] for u in U_] for v in V_]); N = np.array([[F(u, v)[1] for u in U_] for v in V_]); A.em(tag); A.grade(np.r_[P, (P[-1:] - N[-1:] * esp), P[-2:-4:-1] - N[-2:-4:-1] * esp], False)
CM, RM = V(0, 172, 66), V(55, 46, 60)
def masc_(u, v):
    w = np.radians(u * 118); barra = np.interp(abs(u), [0, .10, .30, .48, .62, .80, 1], [22, 7, -13, -17, 4, 8, 0]); y = -1 + v * (1 + barra / RM[1]); y = min(y, .60); k = max(0., 1 - min(y, 0) ** 2) ** .5; k *= 1 + .10 * max(0, y); n = V(np.sin(w) * k, y, np.cos(w) * k); return CM + n * RM, uni(n)
casca_m('mascara', masc_)
for L in ([(46, 170, 88, 8, 4), (58, 176, 80, 11, 5), (70, 182, 68, 7, 4), (80, 178, 58, .5, .5)],): tronco(A, 'aba', L, 7, True, 3, (0, 1, .3))
q = np.linspace(0, 1, 15); w = np.radians(150 - 500 * q); r = 17.5 * (1 - q) ** .75 + 1.5; tronco(A, 'chifre', [(51 + np.cos(x) * k * .92 + 3 * s, 158 - np.sin(x) * k, 92 + 9 * s - np.cos(x) * k * .42, 8.6 * (1 - s) + 2.2, 8.6 * (1 - s) + 2.2) for x, k, s in zip(w, r, q)], 8, True, 1, (0, 0, 1))
tronco(A, 'orelha', [(29, 152, 88, 13, 8), (38, 134, 87, 15, 8), (46, 116, 84, 10, 5), (54, 97, 80, .5, .5)], 8, True, 3, (0, 0, 1))
# ---- la em gomos facetados
CL, RL = V(-10, 130, -62), V(104, 104, 108)
def gomo(tag, az, el, r, giro=0., alto=17., k=(1, .86, 1.06, .92, 1.08, .88)):
    """Gomo de la: hexagono torto de cantos vivos pousado no elipsoide. az 0 = frente, 90 = +a; el 90 = topo."""
    a, e = np.radians(az), np.radians(el); n = V(np.sin(a) * np.cos(e), -np.sin(e), np.cos(a) * np.cos(e)); c = CL + n * RL; n = uni(n / RL); q = uni(V(n[0], n[1] * -1, n[2])); _, ex, ey, _ = plano(A, tag, c, q if False else n); w = np.radians(giro + 60 * np.arange(7)); R = r * np.array([*k, k[0]]); W = np.stack([np.interp(np.linspace(0, 6, 13), range(7), R * f(w)) for f in (np.cos, np.sin)], 1)
    G = np.array([c + n * h + (ex * W[:, :1] + ey * W[:, 1:]) * s + ey * dy for h, s, dy in ((-22, .96, 0), (4, 1., 2), (alto * .80, .90, 3), (alto, .74, 0), (alto * 1.10, .30, -2), (alto * 1.12, .01, -2))]); A.em(tag); A.grade(fora_(G), False)
GOMOS = [(0, 88, 54, 10)] + [(a, 56, 52, a * .7) for a in (0, 52, 104, 156, 208, 260, 308)] + [(a, 24, 50, a * 1.3) for a in (24, 62, 98, 134, 172, 210, 248, 288, 332)] + [(a, -8, 48, a * .9) for a in (150, 186, 222, 262, 304)] + [(a, -36, 44, a) for a in (160, 200, 240, 282)]
ALTOS = (30, 22, 34, 25, 31, 20, 28)
for i, (a, e, r, w_) in enumerate(GOMOS): gomo(f'gomo{i}', a, e, r * (1.04, .92, 1.10)[i % 3], w_, ALTOS[i % 7])
# ---- escamas de la: juba, peito e saia
def escama(tag, a0, Y0, z0, a1, Y1, z1, w, esp=5., fora=9., par=True):
    """Mecha chata em losango comprido, com vinco no meio: da raiz a ponta."""
    p0, p1 = V(a0, Y0, z0), V(a1, Y1, z1); o = uni(V(a0 + a1, 0, (z0 + z1) + 44)); L = [(0, .55), (.22, .92), (.46, 1.), (.72, .62), (1, .01)]; d = uni(p1 - p0); s = uni(np.cross(d, o)); n = uni(np.cross(s, d)); n = n if n @ o > 0 else -n
    G = np.array([p0 + (p1 - p0) * t + n * (np.sin(np.pi * t) * fora) + np.outer([-1, -.5, 0, .5, 1, 0, -1], s) * w * k + np.outer([0, .7, 1, .7, 0, -.6, 0], n) * esp * min(1, k * 1.6) for t, k in L]); A.em(tag); A.grade(fora_(G), par)
def roda_(tag, Y0, Y1, r0, r1, w, angs, zc=-20, rz=.95, fora=9.):
    for g_ in angs: q = np.radians(g_); meio = g_ in (0, 180); escama(tag, r0 * np.sin(q), Y0, zc + r0 * rz * np.cos(q), r1 * np.sin(q), Y1, zc + r1 * rz * np.cos(q), w * 1.16, 6.5, fora + 3, not meio)
roda_('saia', 292, 352, 52, 66, 24, (0, 34, 146, 180)); roda_('saia', 272, 334, 62, 84, 26, (16, 52, 90, 128, 164)); roda_('saia', 240, 304, 68, 92, 27, (0, 34, 70, 108, 146, 180)); roda_('saia', 208, 272, 64, 96, 28, (52, 90, 126, 162))
for L in ((0, 226, 82, 0, 300, 82, 25), (24, 224, 80, 30, 288, 80, 23), (46, 214, 70, 60, 268, 74, 22), (56, 196, 58, 86, 240, 60, 21), (58, 176, 46, 96, 208, 40, 20), (54, 158, 40, 92, 176, 26, 19), (34, 210, 86, 42, 256, 98, 18), (50, 196, 76, 72, 232, 80, 17), (54, 178, 66, 84, 202, 62, 17), (14, 220, 92, 14, 262, 100, 17)): escama('juba', *L, par=L[0] != 0)
# ---- manto: tres pontas para baixo e a asa de lona da esquerda
def pano(tag, G, par=False): A.em(tag); A.grade(np.array(G, float), par, 2)
def aba_(tag, L, w, lado, fora, bojo, par):
    """Ponta de casaco com avesso proprio: t.u de 0 a .5 e o lado de fora, de .5 a 1 o forro."""
    C = curva(np.array(L, float), 4); q = np.linspace(-1, 1, 7); s = uni(V(*lado)); f = V(*fora); W = np.interp(np.linspace(0, 1, len(C)), [0, .3, .6, 1], [w * .7, w, w * .7, .4]); G = []
    for c, k in zip(C, W): r = [c + s * x * k + f * (1 - x * x) * k * bojo for x in q]; G.append(r + [x - f * min(2.2, k * .3) for x in r[::-1]] + [r[0]])
    G = np.array(G); a = np.cross(G[4, 4] - G[4, 2], G[5, 3] - G[3, 3]) @ f; A.em(tag); A.grade(G, par); A.AV = getattr(A, 'AV', {}); A.AV[tag] = a
def ponta_(L, w, lado, par, bojo=.28):
    C = curva(np.array(L, float), 4); q = np.linspace(-1, 1, 7); s = uni(V(*lado)); o = uni(np.cross(C[-1] - C[0], s)); W = np.interp(np.linspace(0, 1, len(C)), [0, .3, .6, 1], [w * .7, w, w * .7, .4]); return [[c + s * x * k - o * (1 - x * x) * k * bojo * (1 if o[2] > 0 else -1) for x in q] for c, k in zip(C, W)]
aba_('rabo', [(0, 262, -88), (0, 320, -112), (0, 380, -124), (0, 446, -122)], 34, (1, 0, 0), (0, 0, -1), .32, False); aba_('abal', [(62, 258, -30), (92, 304, -46), (118, 354, -62), (136, 408, -78)], 34, (.25, .1, -1), (1, -.3, .1), .65, True)
S0, T1, T2, TP, K1, K2 = V(80, 212, -4), V(121, 160, -56), V(144, 120, -106), V(165, 110, -152), V(106, 226, -52), V(150, 183, -136)
FX = curva(np.array([(60, 168, 46), (84, 128, 2), (100, 98, -50), (124, 80, -100), (162, 101, -152)], float), 6); FB = curva(np.array([(86, 218, 14), (110, 190, -24), T1, T2, TP], float), 6)      # beira de cima e de baixo da faixa clara
pano('faixa', [[a * (1 - x) + b * x + V(7, -3, 0) * np.sin(np.pi * x) for x in np.linspace(0, 1, 6)] for a, b in zip(FX, FB)])
def lona(p, q, a, b, cava):
    """Pano vermelho entre a beira de cima (p-q) e as pontas a, b, com a barra cavada."""
    return [[(p * (1 - u) + q * u) * (1 - v) + (a * (1 - u) + b * u + (((p + q) / 2 - (a + b) / 2) * cava * 4 * u * (1 - u))) * v - V(6, 0, 0) * np.sin(np.pi * u) * v for v in np.linspace(0, 1, 5)] for u in np.linspace(0, 1, 9)]
B0 = V(86, 218, 14); pano('lona', lona(B0, T1, V(84, 224, 4), K1, .22)); pano('lona', lona(T1, T2, K1, K2, .28)); pano('lona', lona(T2, TP, K2, TP + V(1, 3, -1), .30))
for a, b in ((V(86, 200, -14), K1), (T1, K1), (T1, K2), (T2, K2)): corda(A, 'vareta', [tuple(a), tuple((a + b) / 2), tuple(b)], 3.4, False, 7, 1)
for c, r in ((T1, 6.5), (T2, 6), (K1, 7), (K2, 7)): ovo(A, 'bola', tuple(c), r, r, r, 10, 7, False)
# corrente de losangos e guizo, da ponta do manto
CX, CZ = 188, -176; ovo(A, 'bola', tuple(TP), 8, 8, 8, 10, 7, False)
for g_ in (100, 40): e = V(np.cos(np.radians(g_)), -np.sin(np.radians(g_)), 0); f = V(e[1], -e[0], 0); corda(A, 'laco', [tuple(TP + e * x + f * y) for x, y in ((6, 0), (18, -9), (33, -9), (40, 0), (33, 9), (18, 9))], 3.2, False, 6, 3, True)
corda(A, 'fio', [tuple(TP), (176, 120, -164), (184, 132, -174)], 3, False, 6, 2); [ovo(A, f'elo{i}', (CX, Y, CZ), 5.5, 5.5, 5.5, 9, 6, False) for i, Y in enumerate((135, 193, 250))]; [ovo(A, 'eloc', (CX, Y, CZ), r, r, r, 9, 6, False) for Y, r in ((308, 6), (318, 8))]
def losango(tag, c, w, h, esp=5., par=False, n=(0, 0, 1)):
    c, ex, ey, n = plano(A, tag, c, n); O = [(0, -h), (w, 0), (0, h), (-w, 0), (0, -h)]; A.em(tag); A.grade(fora_(np.array([[c + n * k * esp + (ex * x + ey * y) * s for x, y in O] for k, s in ((-1, .02), (-.7, .96), (.7, .96), (1, .02))])), par)
for i, Y in enumerate((164, 222, 279)): losango(f'los{i}', (CX, Y, CZ), 18, 26)
ovo(A, 'guizo', (CX, 344, CZ), 23, 23, 23, 16, 11, False); corda(A, 'aro', [(CX + 23.5 * np.cos(q), 343, CZ + 23.5 * np.sin(q)) for q in np.linspace(0, 2 * np.pi, 17)[:-1]], 2.6, False, 6, 1, True)
corda(A, 'colar', [(-52, 214, 88), (-30, 238, 100), (0, 249, 106), (30, 238, 100), (52, 214, 88)], 2.6, False, 6, 3); ovo(A, 'contac', (0, 250, 107), 6, 6, 6, 9, 6, False); ovo(A, 'contac', (36, 234, 99), 5.5, 5.5, 5.5, 9, 6, True); losango('pend0', (0, 276, 108), 21, 27, 4.); losango('pendl', (38, 256, 99), 17, 23, 4., True, (.35, 0, 1))
# ---- cajado
XS, ZS = -166, 118; torno(A, 'cabo', (XS, 478, ZS), [(0, .4), (0, 14), (12, 14), (18, 9.5), (58, 9.5), (60, 12.5), (68, 12.5), (70, 9.5), (118, 9.5), (120, 12.5), (128, 12.5), (130, 9.5), (386, 9), (388, 12.5), (396, 12.5), (398, 9)], (0, -1, 0), 12, False)
HX = lambda x, y: (XS + (x + 166) * .90, y, ZS - (x + 166) * .42)
tronco(A, 'foice', [(*HX(x, y), w, h) for x, y, w, h in ((-166, 92, 9, 9), (-168, 82, 10, 9), (-182, 66, 11, 9), (-186, 46, 12, 9), (-176, 26, 13, 8), (-156, 16, 13, 7), (-136, 20, 11, 6), (-120, 36, 8, 4.5), (-112, 54, 4.5, 3), (-111, 70, .5, .5))], 8, False, 3, (.42, 0, .90))
trancada(A, 'enrola', [(XS, 176, ZS), (XS, 206, ZS)], 9.5, 6, 3, False); no_c(A, 'noc', (XS, 238, ZS + 13), 14, (1, 0, 0), (0, 0, 1), False)
for x, y in ((-13, 276), (3, 292)): corda(A, 'cordel', [(XS + x * .3, 248, ZS + 12), (XS + x, y - 14, ZS + 13)], 2.4, False, 6, 1); ovo(A, 'contav', (XS + x, y - 12, ZS + 13), 5, 5, 5, 8, 6, False); franja_(A, (XS + x, y - 9, ZS + 13), (XS + x * 1.1, y + 28, ZS + 13), 9, False, 'franja', 10)
# ---- bracos
OD, CD, MD = (-70, 222, 4), (-124, 254, 58), (-162, 176, 112); OE, CE, ME = (68, 230, 2), (92, 266, -30), (124, 262, 42)
tronco(A, 'bracoD', [(-44, 214, -6, 18, 18), (-72, 222, 4, 20, 20), (-100, 242, 32, 17, 17), (-122, 254, 56, 16, 16), (-138, 234, 76, 16, 16), (-150, 206, 94, 13, 13), (-157, 188, 106, 10, 10), (-160, 180, 110, 6, 6)], 12, False, 3)
tronco(A, 'bracoE', [(44, 218, 4, 18, 18), (68, 232, 2, 20, 20), (84, 252, -16, 17, 17), (94, 266, -28, 16, 15), (106, 266, -8, 15, 15), (117, 264, 18, 12, 12), (124, 262, 40, 10, 10), (126, 262, 48, 6, 6)], 12, False, 3)
punho_f(A, 'maoD', (-166, 162, 118), (0, -1, 0), (.55, 0, .85), 21, False)
for k in (-.66, -.22, .22, .66): Y = 162 - k * 23; tronco(A, 'garram', [(-150, Y, 136, 5, 4.5), (-143, Y + 3, 137, 4.4, 3.6), (-134, Y + 10, 133, .4, .4)], 6, False, 2, (0, -1, 0))
ovo(A, 'maoE', (131, 257, 58), 15, 13, 17, 12, 8, False)
for (x, y, z), (x1, y1, z1), (x2, y2, z2), r in (((124, 250, 70), (124, 238, 82), (130, 226, 84), 5.6), ((134, 249, 72), (138, 234, 82), (146, 222, 82), 5.8), ((142, 251, 66), (152, 236, 72), (161, 224, 70), 5.8), ((144, 258, 54), (158, 250, 54), (166, 238, 52), 5.6)): tronco(A, 'dedo', [(x, y, z, r + 1, r + 1), ((x + x1) / 2 + 1, (y + y1) / 2 + 2, (z + z1) / 2 + 1, r, r), (x1, y1, z1, r * .9, r * .9), (x1 + (x2 - x1) * .3, y1 + (y2 - y1) * .3, z1, 2, 2)], 7, False, 2); tronco(A, 'garram', [(x1, y1, z1, r * .7, r * .7), ((x1 + x2) / 2 + 2, (y1 + y2) / 2, (z1 + z2) / 2, r * .62, r * .62), (x2 - 4, y2 - 6, z2 - 3, .4, .4)], 6, False, 2)
for a, z, x in ((78, 40, -5), (95, 46, 0), (112, 38, 6)): tronco(A, 'garra', [(a - x * .3, 460, z - 6, 9.5, 10), (a, 460, z + 8, 9, 9), (a + x * .5, 470, z + 22, 5.5, 5.5), (a + x, 479, z + 32, .5, .5)], 8, True, 2, (0, -1, 0))
TRI = dict(cabeca=3000, corpo=4200); A.k.update(cabeca=.0125, corpo=.016)
if __name__ == '__main__': foto(A, TRI, 1053, 1.85)
