"""Volume do Veuprumo (1099, numero provisorio), adulto, medido em refs/veuprumo/cor.png (prancha refeita e aprovada em 2026-12-30): a = X - 243 da frente, z = 1300 - X do perfil, chao 468.
Decisoes: os dois perfis trocam a pata de tras que vai a frente, entao o corpo nasce simetrico e a passada fica para a pose; a rede e a lamina sao rigidas no torax; a lamina fica na direita do personagem (-a)."""
from portao import *
from moldura import dedo_g
from carta import fecha_g
A = Argila(.0053, 468); g = A.g
RAD = lambda q: np.array([np.sin(q), -np.cos(q), 0.])                       # q = 0 em cima, 90 graus no lado +a
def mecha(tag, L, w, par=True, chato=.42, cima=(0, -1, 0), n=7):
    """Mecha chata e pontuda; cima = para onde a face larga olha."""
    W = np.interp(np.linspace(0, 1, len(L)), (0, .33, .67, 1), (.62, 1., .62, .01)) * w; tronco(A, tag, [(*q, max(k, .4), max(k * chato, .4)) for q, k in zip(L, W)], n, par, 3, cima)
# ---- cabeca: cranio largo de tigre, focinho curto e queixo aberto em peca propria
g('cabeca', 'nuca', [(0, 216, 196, 62, 56), (0, 208, 232, 62, 56)], 14, **UPF)
g('cabeca', 'cranio', [(0, 204, 240, 52, 44), (0, 204, 264, 45, 36), (0, 212, 284, 33, 25)], 10, **UPF)
g('cabeca', 'focinho', [(0, 222, 284, 31, 22), (0, 229, 304, 26, 17), (0, 232, 320, 21, 13), (0, 232, 328, 14, 9)], 8, **UPF, ponta=.6)
g('cabeca', 'bigodeira', [(15, 237, 300, 16, 12), (14, 239, 318, 14, 11)], 6, **UPF, par=True)
g('cabeca', 'cenho', [(8, 208, 302, 9, 6), (22, 196, 296, 12, 7), (38, 186, 280, 12, 7), (48, 180, 260, 9, 6)], 11, par=True)
g('cabeca', 'maca', [(42, 230, 262, 17, 17), (33, 233, 284, 12, 12)], 6, par=True)
g('cabeca', 'canto', [(38, 238, 254, 14, 16), (40, 256, 240, 13, 16), (37, 272, 230, 12, 15)], 8, par=True)
g('queixo', 'queixo', [(0, 262, 222, 44, 24), (0, 282, 250, 36, 20), (0, 297, 272, 28, 15), (0, 299, 290, 19, 12)], 8, **UPF, ponta=.6)
ovo(A, 'nariz', (0, 222, 330), 13, 8, 8, 12, 7); ovo(A, 'goela', (0, 250, 240), 34, 26, 26, 14, 8)
tronco(A, 'lingua', [(0, 262, 238, 18, 7), (0, 270, 258, 18, 7), (0, 282, 276, 15, 6), (0, 287, 290, 9, 4), (0, 288, 295, .4, .4)], 10, False, 3)
def dente(tag, c, h, r, inc=0.): x, Y, z = c; s = np.sign(h); tronco(A, tag, [(x, Y - s * 5, z, r, r), (x, Y, z, r, r), (x, Y + h * .55, z + inc * .5, r * .66, r * .66), (x * .98, Y + h, z + inc, .4, .4)], 7, True, 2, (0, 0, 1))
dente('dentec', (19, 243, 316), 27, 6, -4); dente('dentec', (6, 243, 326), 8, 3.6); dente('dentec', (13, 244, 323), 8, 3.4); dente('dentec', (27, 244, 298), 11, 5); dente('dentec', (31, 244, 282), 10, 5)
dente('denteb', (17, 286, 286), -24, 5.4, 3); dente('denteb', (5, 288, 293), -8, 3.2); dente('denteb', (11, 288, 291), -8, 3.2); dente('denteb', (24, 280, 270), -11, 4.6); dente('denteb', (28, 270, 254), -9, 4.6)
tronco(A, 'orelha', [(50, 200, 258, 17, 9), (66, 186, 260, 23, 10), (82, 166, 258, 17, 8), (95, 146, 254, 7, 5), (101, 135, 252, .4, .4)], 12, True, 3, (.35, 0, .94))
# ---- tronco em duas massas, peito e bacia; a cintura mais fina entre elas e onde o corpo torce
M_ = lambda nome, L, une=7, liso=2, **k: g('corpo', nome, L, une, liso, par=True, **k)      # musculo: massa propria, com vinco em volta (uniao curta)
g('corpo', 'tronco', [(0, 222, 178, 72, 62), (0, 236, 130, 100, 80), (0, 248, 84, 106, 88), (0, 266, 26, 92, 74), (0, 284, -26, 72, 54), (0, 287, -66, 65, 46), (0, 280, -112, 74, 52), (0, 280, -152, 56, 44)], 14, 2, **UPF)
g('corpo', 'peito', [(0, 296, 148, 40, 34), (0, 322, 106, 50, 30)], 18, **UPF)
M_('peitoral', [(24, 284, 176, 26, 26), (52, 292, 158, 36, 32), (84, 284, 128, 34, 34)], 9)
M_('dorsal', [(84, 232, 34, 30, 40), (78, 262, 6, 26, 40), (64, 288, -20, 16, 26)], 10)
# ---- braco da frente: escapula, ombro em bola, biceps na frente, triceps atras, cotovelo e antebraco em gota
M_('escapula', [(58, 186, 66, 28, 38), (82, 212, 80, 42, 50), (98, 236, 84, 40, 46)], 9)
M_('ombro', [(110, 230, 98, 42, 44), (121, 252, 100, 48, 52), (124, 274, 102, 38, 40)], 4)
M_('triceps', [(106, 262, 58, 28, 30), (115, 288, 58, 32, 31), (118, 310, 72, 25, 24)], 3)
M_('biceps', [(120, 276, 118, 26, 26), (124, 296, 128, 31, 30), (122, 314, 124, 26, 24)], 3)
M_('cotovelo', [(118, 306, 74, 20, 20), (119, 322, 80, 19, 19)], 6, 0)
M_('antebraco', [(120, 312, 96, 36, 36), (123, 332, 120, 45, 44), (125, 352, 148, 43, 43), (125, 370, 172, 36, 35), (125, 384, 186, 33, 33), (125, 402, 196, 42, 42)], 7)
g('corpo', 'pe', [(125, 416, 194, 50, 34), (125, 430, 210, 57, 28), (125, 440, 206, 52, 28)], 12, **UPF, par=True)
for x, z, r in ((-49, 236, 19), (-17, 252, 21), (17, 252, 21), (49, 236, 19)): g('corpo', 'dedo', [(125 + x * .92, 424, z - 20, r, 21), (125 + x, 438, z, r, 21), (125 + x * 1.03, 448, z + 11, r * .85, 16)], 1.5, **UPF, par=True); dedo_g(A, 'unhaa' if x < 0 else 'unhab', [((125 + x * 1.03, 446, z + 16), (125 + x * 1.08, 468, z + 40), 10)])
# ---- perna de tras em Z: gluteo, coxa na frente e atras, joelho a frente, panturrilha, jarrete atras
M_('gluteo', [(44, 250, -108, 32, 38), (68, 270, -124, 36, 38), (88, 298, -128, 34, 33), (98, 322, -122, 27, 25)], 4)
M_('coxa', [(66, 262, -92, 40, 44), (88, 288, -82, 47, 46), (99, 314, -72, 42, 38), (100, 332, -70, 34, 30)], 4)
M_('joelho', [(97, 326, -62, 31, 28), (99, 342, -64, 28, 25)], 8, 0)
M_('canela', [(96, 324, -104, 35, 34), (100, 342, -106, 38, 35), (102, 360, -114, 34, 32), (102, 378, -122, 30, 30)], 6)
M_('jarrete', [(101, 370, -134, 25, 25), (101, 386, -131, 28, 28), (102, 404, -120, 35, 34), (102, 416, -110, 40, 36)], 8)
g('corpo', 'pet', [(102, 424, -108, 43, 32), (102, 438, -92, 48, 24), (102, 444, -92, 44, 24)], 12, **UPF, par=True)
for x, z, r in ((-41, -68, 16), (-14, -54, 18), (14, -54, 18), (41, -68, 16)): g('corpo', 'dedot', [(102 + x * .92, 432, z - 18, r, 18), (102 + x, 442, z, r, 18), (102 + x * 1.03, 451, z + 9, r * .85, 13)], 1.5, **UPF, par=True); dedo_g(A, 'unhata' if x < 0 else 'unhatb', [((102 + x * 1.03, 449, z + 13), (102 + x * 1.08, 468, z + 33), 8.6)])
A.k.update(cabeca=.0095, queixo=.010, corpo=.0135); TRI = dict(cabeca=3400, queixo=500, corpo=13000)
# ---- juba: quatro voltas de mechas chatas, das bochechas ao dorso; cada mecha olha para fora
def volta(tag, N, q0, q1, raiz, ponta, w, cai=14., curta=0.):
    """Fileira de mechas compridas em S, uma por angulo de q0 a q1 (graus, 0 em cima); raiz e ponta = (z, raio, centro y).
    cai = quantos graus a ponta escorrega para baixo; curta = quanto encolhe do lado, para o ombro aparecer."""
    for i, q in enumerate(np.linspace(q0, q1, N)):
        s_ = np.sin(5.3 * i + raiz[0]); q = q if q in (0, 180) else q + 4.5 * s_; g_ = 1 + .30 * np.sin(4.1 * i + raiz[0] * .7)      # tamanho e angulo variam, senao vira espiga
        c = curta * float(np.clip((q - 42) / 26, 0, 1) * np.clip((168 - q) / 26, 0, 1)); k = (.92 + .28 * g_ * .5) * (1 - c); L = []
        for u, r, a in ((0, 0, 0), (.16, .42, .05), (.40, .66, .25), (.70, .78, .62), (1., 1.16 - .30 * c, .85)):
            d = RAD(np.radians(q + (cai * a if 0 < q < 180 else 0))); L.append(tuple(V(0, raiz[2] + (ponta[2] - raiz[2]) * u, raiz[0] + (ponta[0] - raiz[0]) * u * k) + d * (raiz[1] + (ponta[1] - raiz[1]) * r)))
        mecha(tag + ('e' if (i + int(raiz[0])) % 2 == 0 else ''), [tuple(x) for x in curva(L, 2)], w * g_, q not in (0, 180), .55, tuple(RAD(np.radians(q))), 5)
ovo(A, 'jubam', (0, 214, 176), 92, 84, 74, 14, 9)
volta('juba1', 7, 0, 138, (244, 48, 204), (150, 132, 204), 20, 10)
volta('juba2', 7, 11, 146, (220, 64, 206), (108, 170, 208), 26, 13, .15)
volta('juba3', 8, 0, 142, (194, 76, 210), (48, 172, 222), 28, 15, .58)
volta('juba4', 4, 10, 62, (150, 86, 214), (-8, 166, 232), 31, 16, .40)
for L, w in (([(34, 238, 268), (50, 246, 252), (68, 258, 234), (84, 280, 216)], 17), ([(34, 264, 248), (46, 280, 236), (58, 302, 222), (62, 332, 210)], 19), ([(18, 288, 256), (28, 306, 244), (34, 326, 232), (30, 354, 222)], 18)): mecha('barba', L, w, True, .5, (.6, 0, .8))
mecha('cavanhaque', [(0, 294, 286), (0, 306, 288), (0, 316, 284), (0, 328, 276)], 11, False, .7, (0, 0, 1))
for L, w in (([(0, 172, 292), (0, 152, 278), (0, 132, 254), (0, 112, 218)], 17),): mecha('topete', L, w, False, .5, (0, -.6, .8))
for L, w in (([(14, 170, 288), (24, 150, 272), (30, 130, 246), (34, 114, 210)], 15), ([(30, 172, 274), (42, 154, 256), (48, 136, 230), (52, 122, 196)], 14)): mecha('topete', L, w, True, .5, (.3, -.6, .7))
# ---- pelo do jarrete
for L, w in (([(100, 358, -140), (102, 370, -153), (102, 382, -160), (102, 394, -162)], 10),): mecha('tufot', L, w, True, .5, (0, 0, -1))
# ---- cauda grossa em gancho
tronco(A, 'cauda', [(0, 262, -138, 35, 31), (0, 242, -160, 38, 32), (0, 246, -188, 40, 33), (0, 276, -209, 40, 33), (0, 318, -214, 39, 32), (0, 358, -206, 36, 30), (0, 392, -194, 28, 24), (0, 418, -181, 15, 13), (0, 438, -170, .5, .5)], 16, False, 3)
# ---- esfera de gelo, tampa e rede
CB, RB = V(0, 158, -72), V(98, 92, 92); ovo(A, 'esfera', tuple(CB), *RB, 32, 17)
torno(A, 'tampa', (0, 71, -72), [(-8, 36), (3, 36), (11, 31), (18, 20), (20, .4)], (0, -1, 0), 14)
def nab(lat, lon, k=1.0): a, b = np.radians(lat), np.radians(lon); return CB + RB * k * V(np.cos(a) * np.sin(b), -np.sin(a), np.cos(a) * np.cos(b))
LON = range(0, 360, 60); LAT = (58, 12, -38)
for i in LON: corda(A, 'rede', [tuple(nab(l, i)) for l in (58, 44, 28, 12, -4, -21, -38)], 5, False, 6, 2)
for l, cai in zip(LAT, (0, -9, 0)): corda(A, 'rede', [tuple(nab(l + cai * abs(np.sin(np.radians(i * 3))), i)) for i in range(0, 360, 20)], 5 if l < 50 else 5.6, False, 6, 1, True)
for l in LAT:
    for i in LON: c = nab(l, i, 1.02); ovo(A, 'no', tuple(c), 10, 9, 10, 9, 6); n = uni(c - CB); torus(A, 'nol', tuple(c + n * 2), tuple(uni(np.cross(n, (.3, 1, .2)))), 8.4, 2.6, False, 9, 4)
anel(A, 'argola', (-26, 116, 14), (.72, .12, .68), 25, 5.4, False, 18, 7)
# ---- arnes: lados, espaduas e colar com losango
AR = lambda L, h=4: [tuple(q) for q in apoia(A, 'corpo', [V(*q) for q in L], h)]; NO = AR([(130, 262, 26)], 6)[0]
corda(A, 'arnes', [tuple(nab(-38, 60)), *AR([(104, 226, 4), (124, 244, 18)]), NO], 5, True, 6, 3); corda(A, 'arnes', [tuple(nab(-38, 120)), *AR([(108, 236, -72), (120, 254, -26)], 9), NO], 5, True, 6, 3)
ovo(A, 'noa', NO, 10, 9, 10, 9, 6, True)
corda(A, 'colar', [(84, 268, 196), (62, 300, 206), (34, 322, 208), (0, 334, 208)], 6, True, 7, 3); ovo(A, 'noc', (0, 334, 212), 13, 12, 11, 10, 7); losa(A, 'losango', (0, 378, 210), (0, -.10, 1), (0, -1, -.1), 18, 34, 11)
for x, Y, w in ((0, 348, 18), (32, 366, 20), (60, 350, 18)): pena(A, 'babadoe' if x == 32 else 'babado', (x * .9, 312, 184), (x, Y, 188), w, (x * .008, 0, 1), 4, (0, 0, 8), x > 0, 6, ((0, .8), (.3, 1.), (.7, .55), (1., .02)))
# ---- panos dos lados: tres varetas estreitas, com cotovelo e coxa a vista
PN = [[(92, 206, 4), (150, 250, 20), (182, 322, 14)], [(94, 206, -28), (186, 282, -26), (232, 414, -40)], [(92, 208, -62), (170, 262, -74), (218, 334, -92)]]
A.em('pano'); A.leque(PN, .24, 0, 10, 4, True)
for L in PN: corda(A, 'vareta', [tuple(V(*q) + V(1.5, 0, 0)) for q in L], [3.4, 3, 1.2], True, 5, 4)
for q in ((186, 282, -26), (170, 262, -74)): ovo(A, 'bola', q, 7.5, 7.5, 7.5, 9, 6, True)
# ---- manopla de tres placas em bico e punhos de corda
def manga(tag, c0, c1, r, larga, bico=20., n=20, par=True, abre=0.):
    """Placa em volta do membro com a beira em V para a frente; larga = quanto desce pelo eixo."""
    c0, c1 = V(*c0), V(*c1); e = uni(c1 - c0); f = V(.50, 0, .87); f = uni(f - e * (f @ e)); s = np.cross(e, f); w = np.linspace(0, 2 * np.pi, n + 1); k = np.abs((w + np.pi) % (2 * np.pi) - np.pi) / np.pi; sobe = -bico * np.maximum(0, 1 - 2 * k)
    o = f * np.cos(w)[:, None] + s * np.sin(w)[:, None]; G = np.array([c0 + e * (h + sobe)[:, None] + o * R for h, R in ((0, r - 9), (-1, r + abre + 3), (3, r + abre + 8), (larga - 3, r + 5), (larga, r + 1), (larga, r - 9))]); fecha_g(A, tag, G, par)
for i, (u, r, ab) in enumerate(((.14, 48, 7), (.42, 46.5, 5), (.68, 39, 5))): p, q = V(121, 306, 100), V(125, 374, 178); manga('manga%d' % i, tuple(p + (q - p) * u), tuple(q), r, 37, 34, 20, True, ab)
def punho(tag, c, eixo, r, gr, par=True):
    """Corda trancada: dois fios que se enrolam."""
    e = uni(V(*eixo)); f = uni(V(0, 0, 1) - e * e[2]); s = np.cross(e, f)
    for h in (0, np.pi): corda(A, tag, [tuple(V(*c) + (f * np.cos(w) + s * np.sin(w)) * (r + gr * .55 * np.cos(6 * w + h)) + e * gr * .85 * np.sin(6 * w + h)) for w in np.linspace(0, 2 * np.pi, 37)[:-1]], gr, par, 6, 1, True)
punho('punho', (125, 388, 189), (0, 1, .45), 40, 8.4); punho('punhot', (102, 398, -122), (0, 1, .35), 38, 7)
# ---- lamina de gelo na direita: cabo, barra com tres pontas e a foice que desce a frente
corda(A, 'cabo', [(-24, 118, -4), (-62, 92, 36), (-104, 72, 78), (-138, 74, 122)], 8.5, False, 8, 3); corda(A, 'cabo', [(-134, 84, 120), (-104, 118, 118), (-44, 168, 118)], 8, False, 8, 3)
def lasca(L, w, esp): tronco(A, 'lamina', [(*q, max(a * .80, .3), max(a * esp, .3)) for q, a in zip(L, w)], 4, False, 2, tuple(NL))
EL = uni(V(-72, 100, 95) + V(-95, 59, 185)); NL = uni(np.cross(EL, V(-.5, -1, .1)))
lasca([(-88, 56, 34), (-112, 62, 76), (-142, 74, 124), (-174, 92, 172), (-200, 126, 202), (-214, 164, 218), (-220, 198, 226)], (12, 17, 29, 23, 15, 9, .3), .42)
lasca([(-150, 80, 134), (-164, 58, 154), (-172, 40, 178), (-172, 24, 208)], (27, 21, 12, .3), .45)
lasca([(-122, 66, 92), (-124, 48, 92), (-122, 30, 104), (-124, 10, 122)], (14, 13, 8, .3), .45)
lasca([(-100, 60, 54), (-98, 42, 46), (-92, 26, 52), (-90, 8, 70)], (13, 12, 7, .3), .45)
lasca([(-108, 62, 68), (-84, 52, 20), (-66, 38, -12), (-48, 12, -48)], (14, 13, 9, .3), .45)
for c, r in (((-132, 72, 112), 17), ((-120, 68, 94), 16), ((-92, 62, 48), 14), ((-130, 96, 120), 11)):
    for h in (-4.6, 4.6): torus(A, 'amarra', tuple(V(*c) + EL * h), tuple(EL), r, 4.4, False, 12, 5)
if __name__ == '__main__':
    from collections import Counter
    q = Counter(); [q.update({t: (G.shape[0] - 1) * (G.shape[1] - 1) * 2 * (2 if p_ else 1) * f}) for t, G, p_, f in A.F]; print(sum(q.values()), q.most_common(14)); A.faz(TRI); A.retrato(os.path.join(AQUI, '..', 'ferramentas', '_saida', 'vol1099.png'), (0, -45, -90, 180, 135, 90), 760, 860, (0, 1.22, .24, 1.16))
