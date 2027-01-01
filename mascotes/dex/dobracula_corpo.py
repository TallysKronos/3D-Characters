"""Volume do Dobracula novo (086), adulto, medido na prancha aprovada em 31/12/2026: a = X - 348 da frente, z = 1310 - X do perfil, chao 703.
Corpo de bipede com todas as dobras livres; cada placa e rigida e mora num osso so. A espada fica na mao esquerda (a > 0) e as fitas no ombro direito (a < 0)."""
from portao import *
from batuque import punho_f
from moldura import florno
from truque import casca_
from carta import fecha_g, CURTA
from cofre import viga
A = Argila(.00334, 703); g = A.g
def sub_(L, n):
    """Mais pontos numa linha, sem arredondar as quinas."""
    L = np.array(L, float); k = np.linspace(0, len(L) - 1, (len(L) - 1) * n + 1); return np.stack([np.interp(k, range(len(L)), L[:, i]) for i in range(L.shape[1])], 1)
def filete(L, nor, w=2.6, d=1.7, par=True, tag='ouro', n=1):
    """Debrum de ouro: barra de quatro quinas; nor = para onde olha a face larga."""
    L = sub_(L, n); nor = np.broadcast_to(np.array(nor, float), L.shape) if np.ndim(nor) < 2 else sub_(nor, n); t = np.gradient(L, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; u = nor - t * (nor * t).sum(1)[:, None]; u /= np.linalg.norm(u, axis=1)[:, None] + 1e-9; s = np.cross(t, u)
    G = [[L[i] + s[i] * x * w * k + u[i] * y * d * k for x, y in ((1, -1), (.8, 1), (-.8, 1), (-1, -1), (1, -1))] for i, k in [(0, .03), *[(i, 1) for i in range(len(L))], (len(L) - 1, .03)]]; fecha_g(A, tag, np.array(G), par)
def meia(tag, c0, c1, para, P, n=8, esp=3., par=True, lar=None):
    """Placa que abraca o membro: P = [(avanco 0..1, raio, meio angulo, bico)]; para = lado do meio da placa; bico = quanto o meio anda a mais no eixo, em fracao. Devolve a grade de fora."""
    c0, c1 = V(*c0), V(*c1); d = c1 - c0; H = np.linalg.norm(d); d = d / H; f = V(*para); f = uni(f - d * (f @ d)); s = np.cross(d, f); q = np.linspace(-1, 1, n + 1); F = []
    for h, r, ab, b in P: w = np.radians(ab) * q; F.append(c0 + d * ((h + b * (1 - np.minimum(1, abs(q) * ab / (lar or ab)))) * H)[:, None] + (f * np.cos(w)[:, None] + s * np.sin(w)[:, None]) * (r * (1 + .07 * (1 - abs(q)))) [:, None])
    return np.array(casca_(A, tag, F, tuple((c0 + c1) / 2), esp, esp, par))
def folha(tag, R, P, w, olha, esp=2.6, arco=(0, 0, 0), par=True, pf=((0, .30), (.32, .92), (.50, 1.), (.78, .60), (1., .02))): pena(A, tag, R, P, w, olha, esp, arco, par, 6, pf)
# ---------------- cabeca: cranio estreito, testa marcada, focinho comprido
g('cab', 'cranio', [(0, 105, -34, 16, 14), (0, 98, -18, 22, 19.5), (0, 95, -2, 21, 16.5), (0, 98, 11, 17.5, 13), (0, 104, 22, 14, 9)], 7, **UPF)
g('cab', 'focinho', [(0, 111, 6, 21, 15), (0, 115, 24, 16, 11.5), (0, 119.5, 42, 11.5, 9), (0, 121.5, 55, 8, 6.4)], 6, **UPF, ponta=.6)
g('cab', 'cenho', [(7, 100, 20, 4, 2.8), (14, 97, 14, 4.5, 3), (21, 94, 4, 4, 3)], 5, par=True)
g('cab', 'maca', [(18, 112, 0, 8, 11), (22, 116, -12, 8, 12)], 8, par=True)
g('cab', 'nuca', [(0, 112, -24, 22, 19), (0, 132, -19, 21, 21), (0, 150, -13, 22, 22)], 8)
ovo(A, 'nariz', (0, 117.5, 58), 5.6, 4.2, 4.4, 10, 6)
for L, w in (([(24, 104, -16), (33, 113, -22), (37, 122, -28)], 7), ([(22, 120, -14), (29, 132, -18), (31, 145, -22)], 7)): tronco(A, 'tufo', [(*L[0], w, w * .5), (*L[1], w * .8, w * .4), (*L[2], .4, .4)], 6, True, 2, (1, 0, 0))
folha('bochecha', (25, 103, -1), (23, 150, -5), 14, (.72, 0, .70), 2.6, (2, 0, 1), pf=((0, .5), (.2, 1.), (.5, .72), (1., .02)))
tronco(A, 'presa', [(7.4, 122, 42, 3, 4.4), (7.4, 128, 42, 2.9, 4.2), (7, 136, 41, 1.9, 2.7), (6.4, 144, 39.5, .3, .3)], 7, True, 2, (0, 0, 1))
# orelha: dobra viva na frente; u 0 a .25 = face creme, o resto e escuro
def orelha(tag, e):
    R = [[(16, 90, 4), (27, 97, -16), (17, 96, -25), (4, 88, -8)], [(15, 78, 4), (41, 75, -30), (23, 74, -31), (3, 77, -8)], [(18, 46, -3), (32, 47, -23), (23, 46, -23), (12, 46, -9)], [(19.5, 14, -13), (20, 15, -14), (20, 15, -14), (19, 14.5, -13.5)]]
    G = np.array([sub_([*r, r[0]], 3) for r in R]) * [e, 1, 1]; G = np.array([sub_(G[:, j], 3) for j in range(G.shape[1])]).transpose(1, 0, 2); A.em(tag); A.grade(G if e > 0 else G[:, ::-1], False)
orelha('orelhe', 1); orelha('orelhd', -1)
casca_(A, 'dobra', np.array([sub_(q, 2) for q in ([(20, 15, -12), (20.6, 15.4, -13)], [(29, 42, -17), (34, 38, -28)], [(33.5, 59, -21), (47, 58, -43)])]), (10, 60, -30), 2, 2)
# ---------------- tronco
T = lambda nome, L, une=8, liso=2, **k: g('corpo', nome, L, une, liso, **k)
T('pescoco', [(0, 138, -18, 21, 21), (0, 158, -14, 23, 22), (0, 176, -8, 30, 24)], 10)
T('tronco', [(0, 176, -8, 44, 24), (0, 196, 2, 54, 36), (0, 222, 10, 50, 41), (0, 250, 18, 41, 36), (0, 278, 24, 35, 30), (0, 300, 22, 36, 31), (0, 326, 15, 42, 36), (0, 350, 10, 37, 36), (0, 368, 8, 25, 28)], 9)
T('peitoral', [(16, 196, 24, 19, 18), (30, 212, 27, 20, 19), (38, 226, 20, 14, 16)], 8, par=True)
T('dorsal', [(38, 198, -16, 18, 18), (43, 222, -6, 14, 24), (36, 254, 4, 10, 20)], 9, par=True)
# ---------------- braco: deltoide, biceps, cotovelo, antebraco em gota
OM, CO, PU = (70, 188, -20), (123, 262, -32), (184, 313, -24)
T('ombro', [(56, 184, -17, 22, 20), (74, 194, -20, 23, 22), (86, 212, -23, 20, 20)], 7, par=True)
T('braco', [(80, 204, -22, 20, 20), (98, 227, -26, 19.5, 20), (112, 247, -30, 16, 17), (123, 262, -32, 14, 15)], 7, par=True)
T('antebraco', [(123, 262, -32, 14.5, 15), (138, 275, -31, 18, 18), (155, 289, -28, 16.5, 16.5), (172, 303, -25, 12.5, 12.5), (186, 315, -24, 11.5, 10.5)], 6, par=True)
T('palma', [(186, 314, -24, 12, 11), (196, 326, -23, 14, 10.5), (205, 338, -22, 15, 9)], 5, par=True, frente=(0, 0, 1))
# ---------------- perna: coxa forte, joelho estreito, panturrilha alta, tornozelo fino
QU, JO, TO_ = (32, 350, 12), (64, 480, 14), (96, 655, -4)
T('gluteo', [(26, 338, -8, 24, 24), (33, 362, -4, 26, 26)], 10, par=True)
T('coxa', [(30, 346, 12, 30, 34), (38, 380, 16, 32, 36), (47, 415, 18, 29, 32), (57, 450, 16, 23.5, 25), (64, 480, 14, 20, 22)], 8, par=True)
T('canela', [(64, 480, 14, 20, 22), (69, 502, 6, 24, 25), (73, 522, 0, 25, 26), (79, 552, -3, 19, 20), (85, 585, -4, 15, 16), (91, 620, -4, 15, 16), (96, 650, -4, 18, 19)], 6, par=True)
g('corpo', 'pe', [(98, 664, -10, 23, 20), (101, 672, 12, 29, 19), (105, 682, 36, 35, 15), (107, 687, 54, 37, 12)], 7, **UPF, par=True)
g('corpo', 'calcanhar', [(98, 684, -12, 20, 18), (99, 690, -6, 22, 13)], 6, par=True)
DP = ((80, 84, 9.5), (99, 92, 11), (120, 90, 11), (138, 80, 9.5))
for i, (x, zp, r) in enumerate(DP):
    g('corpo', 'dedo', [(x * .6 + 42, 681, 44, r, 12), (x, 683, 62, r * 1.05, 13)], 2.5, **UPF, par=True)
    tronco(A, f'garra{i}', [(x, 682, 56, r * .72, 9), (x + .6, 684, 68, r * 1.06, 14.5), (x + 1.2, 690, zp - 3, r * .84, 10.5), (x + 1.6, 701, zp + 13, .4, .5)], 8, True, 3)
A.k.update(corpo=.0125, cab=.0078); TRI = dict(corpo=7600, cab=2000)
# ---------------- mao direita aberta e mao esquerda fechada no cabo
B_ = lambda q, e: (q[0] * e, q[1], q[2])
DD = [((203, 342, -10), (211, 356, -5), (215, 369, -4), (213, 383, -5), 5.4), ((208, 343, -18), (218, 358, -16), (222, 372, -16), (220, 388, -16), 5.8), ((210, 341, -27), (220, 355, -28), (224, 369, -28), (222, 383, -27), 5.6), ((208, 338, -35), (216, 350, -38), (219, 361, -38), (217, 372, -37), 4.8)]
for a, b, c, d, r in DD:
    tronco(A, 'dedod', [(*B_(a, -1), r, r), (*B_(b, -1), r, r), (*B_(c, -1), r * .9, r * .9), (*B_(d, -1), .5, .5)], 7, False, 2, (0, 0, 1))
    for p, q, w in ((a, b, 1.15), (c, d, 1.12)): p_, q_ = V(*B_(p, -1)), V(*B_(q, -1)); o = uni(V(-.8, -.55, 0)); pena(A, 'falange', tuple(p_ + (q_ - p_) * .02 + o * r * .45), tuple(p_ + (q_ - p_) * (.92 if w > 1.13 else 1.12) + o * r * .35), r * w, tuple(o), 2.6, (0, 0, 0), False, 6, ((0, .55), (.3, 1.), (.7, .85), (1., .12)))
tronco(A, 'dedod', [(-190, 326, -12, 5.6, 5.6), (-189, 340, -2, 5.6, 5.6), (-188, 352, 2, 4.8, 4.8), (-187, 364, 3, .5, .5)], 7, False, 2, (0, 0, 1)); pena(A, 'falange', (-189, 334, 3), (-187, 366, 7), 5.4, (.2, 0, 1), 2.4, (0, 0, 0), False, 6, ((0, .5), (.4, 1.), (1., .05)))
EP = uni(V(.10, .22, .97)); MC = V(204, 343, -20); punho_f(A, 'punho', tuple(MC), tuple(EP), (-.75, .62, 0), 17.5, False, -1)
for k in (-.66, -.22, .22, .66): p = MC + EP * 17.5 * k * 1.1; o = uni(V(.80, .55, 0)); pena(A, 'falangee', tuple(p + V(.55, -.75, 0) * 15.5), tuple(p + V(.72, .66, 0) * 20.5), 4.6, (.95, .1, 0), 2.8, (3.5, 0, 0), False, 6, ((0, .5), (.35, 1.), (.75, .9), (1., .4)))
pena(A, 'dorso', (-188, 317, -23), (-207, 342, -23), 12, (-.8, -.6, 0), 2.6, (-2, -2, 0), False, 6, ((0, .6), (.5, 1.), (1., .5))); pena(A, 'dorsoe', (188, 317, -23), (212, 334, -21), 12, (.8, -.6, 0), 2.6, (2, -2, 0), False, 6, ((0, .6), (.5, 1.), (1., .5)))
# ---------------- espada: cabo trancado, guarda em losango com asas, lamina de quina
ez = lambda s, x=0., h=0.: tuple(MC + EP * s + ES * x + EN * h); ES = uni(np.cross(EP, V(1, 0, 0))); EN = np.cross(ES, EP)
torno(A, 'cabo', ez(0), [(-34, .3), (-34, 5.), (30, 5.), (30, .3)], tuple(EP), 8, False); torno(A, 'ourof', ez(0), [(-47, .3), (-45, 6), (-40, 8.4), (-35, 6.6), (-33, 4), (-33, .3)], tuple(EP), 8, False); torno(A, 'ourof', ez(0), [(24, 4), (25, 7.4), (30, 7.8), (32, 4)], tuple(EP), 8, False)
losa(A, 'guarda', ez(44), tuple(EN), tuple(EP), 13, 15, 6.5); losa(A, 'gema', ez(44, 0, 3.4), tuple(EN), tuple(EP), 7, 8.5, 5); losa(A, 'gema', ez(44, 0, -3.4), tuple(EN), tuple(EP), 7, 8.5, 5)
for e in (1, -1):
    pena(A, 'asag', ez(45, 8 * e), ez(38, 45 * e), 6, tuple(EN), 3.2, tuple(EP * 7), False, 6, ((0, .8), (.45, 1.), (1., .02))); pena(A, 'asav', ez(49, 6 * e), ez(68, 27 * e), 7.5, tuple(EN), 1.8, tuple(-EP * 5), False, 6, ((0, .7), (.5, 1.), (1., .03)))
lam_ = [(50, 9), (72, 10), (82, 15), (104, 10), (200, 7.6), (290, 4.6), (330, .3)]; G = np.array([[V(*ez(s, w * x, 3.8 * h * min(1, w / 5))) for x, h in ((1, 0), (.28, .8), (0, 1), (-.28, .8), (-1, 0), (-.28, -.8), (0, -1), (.28, -.8), (1, 0))] for s, w in lam_]); fecha_g(A, 'lamina', G, False)
# ---------------- peitoral, gola de ouro, rede de cordao
PT = [[(0, 181, 44), (10, 175, 41), (20, 168, 34), (29, 161, 22)], [(0, 196, 54), (14, 192, 50), (28, 188, 41), (41, 184, 26)], [(0, 214, 61), (14, 212, 57), (28, 210, 48), (41, 208, 33)], [(0, 236, 64), (11, 235, 61), (21, 234, 55), (31, 233, 46)], [(0, 262, 62), (6, 261, 60), (11, 260, 58), (16, 259, 54)], [(0, 292, 57), (1, 291, 57), (2, 290, 56.5), (3, 289, 56)]]
PT = np.array([sub_(r, 2) for r in PT]); casca_(A, 'peito', PT, (0, 225, 10), 3.5, 3.5, True); Pn = lambda L: [tuple(uni(V(q[0] * .9, -.05, q[2] - 8))) for q in L]
q = [(0, 182.5, 46.5), (10, 176, 43), (20, 169, 36), (31, 160, 23)]; filete(q, Pn(q), 3.6, 2.2, tag='ourop'); q = [(32, 233, 48), (17, 260, 56.5), (1, 292, 59.5)]; filete(q, Pn(q), 2.4, 2.2, n=2, tag='ourop')
RD = dict(a=(44, 187, 27), b=(0, 208, 62), c=(28, 232, 53)); [corda(A, 'cordao', L, 2.1, True, 5, 2) for L in ([RD['a'], (22, 198, 51), RD['b']], [RD['b'], (14, 221, 61), RD['c']], [RD['a'], (38, 210, 42), RD['c']])]
def flor_(tag, c, r, n, par=True):
    """Flor de cordao: cinco gomos cheios em volta de um miolo."""
    c, n = V(*c), uni(V(*n)); y = uni(V(0, -1, 0) + n * n[1]); x = np.cross(y, n); k = 7 if r > 10 else 6
    for i in range(5): w = 2 * np.pi * i / 5; torno(A, tag, tuple(c + (y * np.cos(w) + x * np.sin(w)) * r * .58), [(-r * .30, .3), (-r * .22, r * .36), (r * .08, r * .43), (r * .30, r * .24), (r * .34, .3)], tuple(n), k, par)
    torno(A, tag + 'm', tuple(c + n * r * .22), [(-r * .1, r * .32), (r * .18, r * .26), (r * .28, .3)], tuple(n), k, par)
flor_('flor', RD['a'], 11.5, (.55, -.1, .83)); flor_('flor', RD['b'], 7, (0, 0, 1), False); flor_('flor', RD['c'], 6.6, (.45, 0, .9))
for L in ([(44, 190, 26), (70, 207, 22), (102, 217, 4), (122, 222, -18)], [(44, 190, 26), (66, 216, 18), (96, 229, 2), (118, 233, -20)]): corda(A, 'cordaob', L, 2.0, True, 5, 3)
# ---------------- ombreiras em tres camadas: a de cima no peito, as outras no braco
def telha(tag, L, esp=3.2): F = np.array([sub_(r, 2) for r in L]); casca_(A, tag, F, (66, 205, -24), esp, esp, True); return F
telha('ombra', [[(44, 188, 15), (45, 170, 9), (46, 160, -6), (47, 156, -25), (46, 160, -44), (45, 172, -57), (44, 190, -61)], [(64, 190, 19), (74, 173, 13), (80, 161, -5), (83, 157, -25), (80, 161, -46), (74, 174, -60), (64, 192, -64)], [(72, 197, 20), (90, 181, 14), (104, 170, -6), (112, 164, -25), (104, 170, -46), (90, 182, -61), (72, 199, -65)]])
O2 = telha('ombrb', [[(58, 192, 15), (74, 181, 10), (84, 173, -6), (88, 171, -25), (84, 173, -45), (74, 182, -54), (58, 194, -54)], [(62, 199, 20), (88, 194, 14), (105, 191, -5), (111, 190, -25), (105, 191, -46), (88, 195, -60), (62, 201, -57)], [(66, 205, 22), (98, 207, 17), (117, 214, -3), (128, 223, -25), (117, 214, -48), (98, 208, -63), (68, 207, -58)]])
filete(O2[-1][::2], [tuple(uni(V(*p) - V(50, 205, -24))) for p in O2[-1][::2]], 3.4, 2.4, tag='ourobr')
O3 = telha('ombrc', [[(70, 200, 15), (92, 196, 10), (104, 196, -6), (108, 197, -25), (104, 196, -44), (92, 197, -55), (70, 202, -59)], [(74, 214, 19), (101, 219, 13), (120, 227, -5), (133, 238, -25), (120, 227, -46), (101, 220, -61), (74, 216, -64)]])
filete(O3[-1][::2], [tuple(uni(V(*p) - V(56, 215, -24))) for p in O3[-1][::2]], 2.8, 2.2, tag='ourobr')
# ---------------- antebraco: cotoveleira e braçal com ponta, pulseira
FO_ = (.62, -.72, -.32); meia('cotov', CO, PU, FO_, [(-.14, 17.5, 62, -.14), (.06, 20, 92, -.02), (.24, 20.5, 96, .10)], 8)
F = meia('bracal', CO, PU, FO_, [(.30, 21.5, 84, -.20), (.48, 21, 96, -.05), (.72, 17, 104, 0), (.93, 14.5, 112, 0)], 10)
for j in (0, -1): q = F[:, j]; filete(q, [tuple(uni(p - (V(*CO) + (V(*PU) - V(*CO)) * uni_ * 1.))) for p, uni_ in zip(q, (.3, .48, .72, .93))], 2.8, 1.8, tag='ouroa')
torus(A, 'pulso', tuple(V(*PU) - uni(V(*PU) - V(*CO)) * 3), tuple(V(*PU) - V(*CO)), 15, 4.4, True, 14, 6)
# ---------------- cinto, laco e saiote em folhas
torno(A, 'cinto', (0, 302, 22), [(-8, 30), (-8, 37.5), (-5, 39), (5, 40.5), (8, 40), (8, 30)], (0, 1, 0), 24, False, .87)
for s, (p, q, r_, o) in enumerate((((10, 297, 58), (42, 283, 32), 7, 'lacoc'), ((10, 306, 59), (46, 306, 34), 11, 'lacop'))): pena(A, o, p, q, r_, (.55, -.1, .83), 2.6, (5, 0, 8), True, 6, ((0, .5), (.55, .9), (.85, 1.), (1., .55)))
for L in ([(8, 300, 62), (26, 295, 57), (45, 293, 35)], [(8, 312, 62), (22, 318, 58), (36, 319, 47), (49, 302, 33)]): filete(L, Pn(L), 2.3, 1.8, tag='ouroc')
flor_('florg', (0, 306, 62), 15, (0, 0, 1), False)
OL = lambda R: tuple(uni(V(R[0], -8, R[2] - 8)))
folha('saiam', (0, 314, 60), (0, 418, 70), 14.5, (0, 0, 1), 3, (0, 0, 5), False, ((0, .10), (.42, 1.), (.55, .95), (1., .02))); folha('saian', (0, 312, 54), (0, 441, 60), 25, (0, 0, 1), 2.4, (0, 0, 5), False)
for L in ([(3, 318, 62), (17, 358, 71), (3, 420, 72)],): filete(L, (0, 0, 1), 1.8, 1.5, n=2, tag='ourom')
folha('saiaf', (9, 315, 59), (57, 410, 50), 17, (.45, -.05, .9), 2.8, (2, 0, 9)); folha('saiav', (10, 322, 54), (34, 398, 54), 16, (.3, 0, .95), 1.8, (0, 0, 6))
folha('saial', (15, 313, 56), (103, 405, -10), 22, (.72, -.35, .6), 3, (9, -7, 12)); folha('saiab', (36, 340, 52), (84, 430, 18), 14, (.75, -.1, .65), 2.4, (4, 0, 6))
folha('saiac', (30, 305, 42), (74, 338, -6), 11, (.85, -.4, .3), 2.6, (6, -3, 2))
folha('saiat', (22, 313, -8), (84, 404, -44), 19, (.72, -.3, -.62), 2.8, (7, -5, -8)); folha('saiau', (12, 313, -11), (46, 420, -42), 17, (.35, -.15, -.9), 2.8, (2, 0, -9)); folha('saiaw', (0, 312, -11), (0, 430, -38), 16, (0, -.1, -1), 3, (0, 0, -9), False)
# ---------------- perna: coxote, joelheira, panturrilha, caneleira, tornozeleira
meia('coxote', (40, 405, 18), JO, (.62, 0, .78), [(.10, 28, 20, -.06), (.42, 30.5, 58, -.08), (.74, 27.5, 52, .02)], 8, 2.6)
JL = [[(43, 468, 31), (52, 456, 44), (63, 447, 48), (76, 451, 41), (87, 456, 24)], [(38, 474, 27), (51, 480, 46), (66, 484, 54), (82, 474, 44), (93, 462, 18)], [(41, 484, 26), (54, 495, 40), (70, 508, 40), (83, 493, 34), (92, 474, 17)]]
F = np.array([sub_(r, 2) for r in JL]); casca_(A, 'joelho', F, (64, 480, 8), 4, 4, True); filete(JL[2], [tuple(uni(V(*p) - V(64, 486, 8))) for p in JL[2]], 4.2, 2.8, tag='ourocn')
meia('pant', (67, 496, 8), (82, 568, -4), (.10, 0, -1), [(-.02, 27, 118, -.10), (.30, 29.5, 128, .02), (.62, 24.5, 112, .05), (.98, 17.5, 70, -.04)], 10, 2.8)
F = meia('torna', (82, 566, -4), (92, 618, -4), (.05, 0, 1), [(.36, 17.5, 172, -.50), (.66, 21.5, 172, -.46), (.98, 25, 172, -.56)], 14, 3, lar=100); filete(F[-1], [tuple(uni(V(*p) - V(89, 606, -4))) for p in F[-1]], 3.4, 2.4, tag='ourocn')
F = meia('caneb', (88, 592, -4), (97, 658, -2), (.10, 0, 1), [(.06, 18.5, 46, 0), (.48, 18.5, 30, 0), (.72, 22.5, 66, 0), (.99, 28, 78, -.16)], 10, 2.8); filete(F[-1], [tuple(uni(V(*p) - V(96, 655, -2))) for p in F[-1]], 2.6, 1.8, tag='ourocn')
F = meia('canet', (88, 592, -4), (97, 658, -2), (-.10, 0, -1), [(.30, 18, 40, 0), (.70, 21, 52, 0), (.99, 24, 62, 0)], 8, 2.8)
PC_ = lambda L, h=1.4: [tuple(q) for q in apoia(A, 'corpo', L, h)]
F = PC_([(76, 674, 14), (84, 667, 28), (102, 661, 38), (120, 667, 28), (128, 674, 13)]); filete(F, [tuple(uni(V(*p) - V(101, 690, 4))) for p in F], 3.2, 2., n=2, tag='ouropt')
for L in ([(74, 674, 14), (73, 686, 10), (78, 697, 8)], [(130, 674, 13), (131, 686, 9), (126, 697, 7)]): L = PC_(L); filete(L, [tuple(uni(V(*p) - V(101, 682, 8))) for p in L], 3, 1.8, tag='ouropt')
# ---------------- gola alta: fora escura, dentro vinho
GO = [((0, 173, -50), (0, 103, -110)), ((24, 171, -49), (46, 107, -112)), ((42, 168, -36), (84, 117, -102)), ((50, 169, -14), (112, 130, -80)), ((47, 174, 7), (74, 144, -28)), ((41, 182, 20), (50, 167, 8))]
q = np.linspace(0, 1, 6); F = np.array([[V(*b) + (V(*t) - V(*b)) * s + V(0, 1, 0) * 9 * np.sin(np.pi * s) * (i < 4) for i, (b, t) in enumerate(GO)] for s in q]); F = np.array([sub_(r, 2) for r in F]); casca_(A, 'gola', F, (0, 150, -10), 3, 3, True)
L = F[-1]; filete(L, [tuple(uni(V(x, 0, z + 10))) for x, _, z in L], 3.4, 2.6, tag='ourogo')
# ---------------- capa de papel: pregas vivas e barra em pontas
CP = [((0, 174, -54), (0, 380, -126), (0, 606, -166)), ((20, 174, -50), (32, 380, -112), (44, 574, -146)), ((36, 175, -52), (62, 380, -118), (88, 612, -152)), ((50, 177, -44), (94, 380, -98), (134, 572, -124)), ((62, 181, -46), (124, 380, -90), (184, 592, -118)), ((68, 187, -38), (136, 384, -72), (214, 657, -96)), ((68, 192, -32), (118, 384, -60), (172, 560, -72)), ((66, 197, -28), (104, 384, -54), (134, 492, -56))]
cols = [curva(c, 5) for c in CP]; F = np.array(cols).transpose(1, 0, 2); casca_(A, 'capa', F, (0, 400, 60), 2.8, 2.8, True)
B = F[-1]; filete(B, [tuple(uni(V(x * .3, .1, -1))) for x, _, z in B], 4.2, 2.6, tag='ourob'); L = F[:, -1]; filete(L, (.55, 0, .8), 4., 2.4, tag='ourol')
# ---------------- fitas do ombro direito
flor_('florf', (-138, 192, -34), 9, (-.4, -.1, .9), False)
for L in ([(-120, 212, -28), (-132, 207, -30), (-136, 198, -33)], [(-116, 226, -28), (-134, 216, -32), (-139, 200, -34)]): corda(A, 'cordaof', L, 2., False, 5, 3)
fita_(A, 'fita', [(-140, 188, -36, 5, (.1, -.9, .4)), (-158, 158, -44, 10, (-.5, -.8, .3)), (-192, 142, -58, 14, (0, -1, .2)), (-232, 152, -76, 15, (.3, -.9, .2)), (-268, 186, -94, 9, (.5, -.8, .2))], -14, 1.8, 8, 4, False); fita_(A, 'laco', [(-140, 196, -36, 5, (.1, -.9, .4)), (-164, 196, -46, 10, (.1, -.95, .3)), (-196, 208, -60, 14, (.3, -.9, .2)), (-232, 236, -76, 15, (.5, -.8, .2)), (-262, 272, -92, 8, (.6, -.7, .2))], -14, 1.8, 8, 4, False)
if __name__ == '__main__':
    from collections import Counter
    q = Counter(); [q.update({t: (G.shape[0] - 1) * (G.shape[1] - 1) * 2 * (2 if p_ else 1) * f}) for t, G, p_, f in A.F]; print(sum(q.values()), q.most_common(16)); A.faz(TRI); S = os.path.join(AQUI, '..', 'ferramentas', '_saida', 'dobracula_novo'); A.retrato(os.path.join(S, 'vol.png'), (0, -45, -90, 180), 1000, 900, (0, 1.15, -.1, 1.32))
    import sys
    if 'perto' in sys.argv: A.retrato(os.path.join(S, 'vol_cab.png'), (0, -45, -90, 180), 700, 800, (0, 2.0, 0, 4.2)); A.retrato(os.path.join(S, 'vol_pe.png'), (0, -45, -90, 180), 700, 700, (0, .42, 0, 3.4))
