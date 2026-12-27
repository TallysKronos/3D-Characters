"""Kit da familia da Salicraca (1009 a 1012): casco em cupula com treliça em relevo, beira ondulada ou de espuma, tubo de sal com bocal dourado, crista de espuma e nadadeira em folha. a = lado, Y para baixo, z para a frente.
Os tubos ficam numa crista em diagonal (o lado +a recua, o outro avanca): e o que bate com a frente, o perfil e as costas das pranchas ao mesmo tempo."""
from fumaca import *
SEN, COS = lambda g: float(np.sin(np.radians(g))), lambda g: float(np.cos(np.radians(g)))
class Concha:
    """Cupula do casco: rx, rz = meias medidas; cz = centro; topo = Y do alto; beira(graus) = Y da barra. (g, s): g = graus em volta (0 = frente), s = 0 no alto e 1 na barra."""
    def __init__(s, rx, rz, cz, topo, beira, e=1.): s.rx, s.rz, s.cz, s.topo, s.beira, s.e = rx, rz, cz, topo, beira, e
    def p(s, g, q, h=0.):
        t = q * np.pi / 2; r = np.sin(t) ** s.e; Y = s.beira(g) - (s.beira(g) - s.topo) * np.cos(t); n = uni(V(SEN(g) * r / s.rx * 200, -np.cos(t) * 1.1 - .05, COS(g) * r / s.rz * 200)); return V(s.rx * SEN(g) * r, Y, s.cz + s.rz * COS(g) * r) + n * h
    def onde(s, a, z): x, w = a / s.rx, (z - s.cz) / s.rz; return float(np.degrees(np.arctan2(x, w))), float(np.arcsin(min(1, np.hypot(x, w) ** (1 / s.e))) * 2 / np.pi)
    def cupula(s, A, tag, n=32, m=8): A.em(tag); A.grade(np.array([[s.p(g, q) for g in np.linspace(0, 360, n + 1)] for q in np.linspace(.02, 1, m)]), False)
    def risco(s, A, tag, a, b, r, h=0., n=3): A.em(tag); par = not (a[0] % 180 == 0 and b[0] % 180 == 0); A.tubo([s.p(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, h) for t in np.linspace(0, 1, n)], [r, r], 5, par, 0)
    def no(s, A, tag, g, q, r, h=0., n=7): c = s.p(g, q, h); bola_(A, tag, c, r, g % 180 != 0, n)
    def barra(s, A, tag, w, h, N=80, m=8, sai=1.04, gomos=0, incha=.25, quina=1., tomba=0., desce=0.):
        """Barra em volta do casco: w, h = meia largura e meia altura do corte; gomos = bolhas de espuma; quina < 1 = corte quadrado; tomba = graus que o alto entra."""
        q = np.linspace(0, 2 * np.pi, m + 1); c, z = np.sign(np.cos(q)) * abs(np.cos(q)) ** quina, np.sign(np.sin(q)) * abs(np.sin(q)) ** quina; t = np.radians(tomba); G = []
        for g in np.linspace(0, 360, N + 1):
            o = uni(V(SEN(g) / s.rx, 0, COS(g) / s.rz)); k = 1 + incha * (abs(np.sin(np.radians(g) * gomos / 2)) ** .8 - .5) if gomos else 1.; p = V(s.rx * sai * SEN(g), s.beira(g) + desce, s.cz + s.rz * sai * COS(g)); x, y = c * w * k, z * h * k
            G.append(p + o * (x * np.cos(t) - y * np.sin(t))[:, None] + V(0, -1, 0) * (x * np.sin(t) + y * np.cos(t))[:, None])
        A.em(tag); A.grade(np.array(G), False)
def espuma(A, tag, L, r, gomos=10, incha=.28, n=7, par=False):
    """Cordao de espuma pelos pontos L: bolhas numa peca so."""
    C = curva(L, 8); k = np.linspace(0, 1, gomos * 3 + 1); C = np.stack([I(k, np.linspace(0, 1, len(C)), C[:, i]) for i in range(3)], 1); r = I(k, np.linspace(0, 1, len(r)), r) if hasattr(r, '__len__') else np.full(len(k), float(r)); A.em(tag); A.tubo(C, r * (1 + incha * (abs(np.sin(np.pi * k * gomos)) ** .7 - .5)), n, par, 0)
def crista_(A, C, D, a1, meia, r, gomos=14, z0=0., tag='crista', sobe=4.):
    """Espuma em volta da fileira de tubos: um cordao na frente e outro atras, que se juntam nas pontas da diagonal; meia = quanto se afasta da fileira no centro."""
    n = V(D, 1.) / np.hypot(1, D)
    for i, e in enumerate((1, -1)):
        L = []
        for t in np.linspace(-1, 1, 11): a = a1 * t; k = e * meia * (1 - abs(t) ** 2.6); x, z = a + n[0] * k, z0 - a * D + n[1] * k; L.append(tuple(C.p(*C.onde(x, z), sobe)))
        espuma(A, f'{tag}{i}', L, [r * .7, r, r * 1.05, r, r * 1.05, r, r * .7], gomos, .40)
def tubo_(A, k, base, topo, r, R, h, onda=0., par=False, n=16, saia=1.15, cor=''):
    """Tubo de sal: r = raio na cintura, R = raio do bocal, h = altura do bocal; onda = quanto o ouro escorre. Pecas: tubo+k, bocal+k e fundo+k."""
    b, t = V(*base), V(*topo); T = np.linalg.norm(t - b); e = (t - b) / T; s = R * .87; torno(A, cor + 'tubo' + k, b, [(-T * .24, r * saia * 1.02), (T * .10, r * saia), (T * .34, r * 1.02), (T * .58, r), (T * .80, (r * .7 + s * .3)), (T - h * .5, s)], e, n, par)
    w = np.linspace(0, 2 * np.pi, n * 2 + 1 if onda else n + 1); d, u, v = eixos_(e); f = lambda z, q: t + d * np.broadcast_to(z, w.shape)[:, None] + (np.cos(w)[:, None] * u + np.sin(w)[:, None] * v) * q
    o = onda * (.5 + .5 * np.cos(w * 7)) + onda * .5 * (.5 + .5 * np.cos(w * 3 + 1)); A.em(cor + 'bocal' + k); A.grade(np.array([f(-h - o + 2, R * .80), f(-h - o, R * .93), f(-h * .62, R), f(-h * .22, R), f(0., R * .92), f(0., R * .72)]), par); forro(A, 'fundo' + k, t, [(-.5, R * .735), (-h * .55, R * .66), (-h * .75, .4)], e, n, par)
def cristal(A, tag, base, topo, r, r2, par=True, n=6): b, t = V(*base), V(*topo); T = np.linalg.norm(t - b); torno(A, tag, b, [(0, r), (T * .62, r * 1.02), (T * .72, r * 1.0), (T * .97, r * .60), (T, .4)], t - b, n, par, r2)
def folha(A, tag, L, cima, n=10, liso=3, w=1.08, h=1.22): tronco(A, tag, [(*q[:3], q[3] * w, q[4] * h) for q in L], n, True, liso, cima)      # nadadeira: L = (a, Y, z, meia largura, meia grossura) da raiz a ponta
def listra(A, tag, C, a, b, r, **k): C.risco(A, tag, a, b, r, **k)
