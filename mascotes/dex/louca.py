"""Kit da familia do Loucatlas (1071 a 1074): louca de torno, laco com borla e pata de sino. a = lado, Y para baixo, z para a frente."""
from bordado import *
def tigela(A, tag, c, fora, dentro, n=28, eixo=(0, 1, 0), par=False):
    """Peca de torno com lado de dentro. fora e dentro = [(avanco, raio)] da borda ao fundo, no sentido do eixo."""
    gira_(A, tag, c, [*reversed(dentro), *fora], eixo, n, par)
def gira_(A, tag, c, P, eixo=(0, 1, 0), n=28, par=False):
    """Torno com a frente e o verso certos. O `torno` comum aponta toda a peca para longe do eixo, e o lado de dentro da louca saia com a tinta de fora. A emenda fica atras."""
    c, e = V(*c), uni(V(*eixo)); f = V(0, 0, 1) - e * e[2]; f = uni(f if np.linalg.norm(f) > .1 else V(0, 1, 0) - e * e[1]); s = np.cross(e, f); w = np.linspace(-np.pi, np.pi, n + 1)
    G = np.array([c + e * h + f * (np.cos(w) * r)[:, None] + s * (np.sin(w) * r)[:, None] for h, r in P]); G[:, -1] += s * .02 / 1.; Q = G * [1, -1, 1]; N = np.cross(np.gradient(Q, axis=0), np.gradient(Q, axis=1)); i = int(np.argmax([r for _, r in P])); j = n // 2
    if N[i, j] @ (Q[i, j] - Q[i].mean(0)) < 0: G = G[:, ::-1]
    A.em(tag); A.grade(G, par)
def pata(A, tag, L, n=14):
    """Pata de sino: L = [(a, Y, z, meia largura, meio comprimento)] de cima ate o chao."""
    tronco(A, tag, L, n, True, 2)
def laco(A, tag, c, r, lado=(1, 0, 0), fora=(0, 0, 1), par=True, fitas=(1.9, 2.6), aro=False):
    """Bola de ouro com duas alcas e duas fitas. lado = para onde as alcas abrem; fora = para longe do corpo."""
    c, l, f = V(*c), uni(V(*lado)), uni(V(*fora)); torno(A, tag + 'o', tuple(c), [(-r * k, r * q) for k, q in ((1, .02), (.72, .70), (0, 1), (-.72, .70), (-1, .02))], (0, 1, 0), 10, par)
    for i, e in (('a', 1), ('b', -1)):
        pena(A, tag + 'v' + i, c + l * e * r * .5, c + l * e * r * 2.7 + V(0, -r * .5, 0), r * .72, f + V(0, .3, 0), r * .34, (0, -r * .3, 0), par, 8, ((0, .35), (.3, .8), (.7, 1.), (.92, .7), (1., .1)))
        pena(A, tag + 'f' + i, c + V(0, r * .5, 0), c + l * e * r * (.9 if e > 0 else .75) + V(0, r * (fitas[0] if e > 0 else fitas[1]) * 1.75, 0) + f * r * .3, r * .50, f, r * .20, (0, 0, 0), par, 6, ((0, .5), (.3, .8), (.9, 1.), (1., .85)))
    if aro: anel_t(A, tag + 'r', [c + V(0, -r * 1.7, 0) + l * r * .95 * np.cos(q) + V(0, 1, 0) * r * 1.05 * np.sin(q) for q in np.linspace(0, 2 * np.pi, 15)[:-1]], r * .36, par, 6)
def borlas(A, tag, c, r, comp, par=True): torno(A, tag, c, [(0, .3), (0, r * .5), (comp * .10, r * .85), (comp * .22, r * .62), (comp * .5, r * .85), (comp, r), (comp, .3)], (0, 1, 0), 10, par)
