"""Kit da familia do Portaleza (1091 a 1094): folha de porta com moldura, dobradica, telhado de beira virada e corpo em arco. a = lado, Y para baixo, z para a frente. Medidas tiradas das pranchas reduzidas a 1300 pontos de largura."""
from fitas import *
from moldura import lam, losa
LAT = dict(frente=(1, 0, 0))      # gomo que corre no plano do perfil: raios = (na direcao do vao, para o lado)
def folha_(A, tag, a, z0, z1, Yh, Yt, Yb, b=9., h=4.):
    """Folha de porta no plano do perfil. z0 = lado da dobradica, z1 = lado livre; Yh, Yt = topo em cada lado; Yb = base."""
    q = np.linspace(0, 1, 7); lam(A, tag, [((a, Yh + (Yt - Yh) * np.sin(np.pi / 2 * x) ** .8, z0 + (z1 - z0) * x), (a, Yb, z0 + (z1 - z0) * x)) for x in q], b, h, .0, True, (1, 0, 0), 1, 1)
    A.FL = getattr(A, 'FL', {}); A.FL[tag] = dict(a=a, z0=z0, z1=z1, Yh=Yh, Yt=Yt, Yb=Yb, b=b)
    for z, s in ((z0, 1), (z1, -1)): Y = Yh if z == z0 else Yt; tronco(A, tag + 'q', [(a, Y + 2, z, .3, .3), (a, Y + 2.5, z, h * 1.3, b * .45), (a, Yb - .5, z, h * 1.3, b * .45), (a, Yb, z, .3, .3)], 8, True, 1, (0, 0, 1))
    tronco(A, tag + 'q', [(a, Yb - b * .3, z0, .3, .3), (a, Yb - b * .3, z0 + .5 * np.sign(z1 - z0), h * 1.5, b * .6), (a, Yb - b * .3, z1, h * 1.5, b * .6), (a, Yb - b * .3, z1 + .5 * np.sign(z1 - z0), .3, .3)], 8, True, 1)
def dobradica_(A, tag, a, Y, z, w, h, e):
    tronco(A, tag, [(a, Y - h, z, .3, .3), (a, Y - h, z, e, w), (a, Y + h, z, e, w), (a, Y + h, z, .3, .3)], 4, True, 1, (.72, 0, .70)); bola(A, tag, (a + e * .7, Y, z), e * .62, True, 7)
def telhado_(A, tag, L, w, cai, vira_=8., esp=5., r=6.5, n=9):
    """Telhado de duas aguas que acompanha o arco. L = [(Y, z)] da cumeeira, da frente para tras; w = meia largura; cai = quanto a beira desce; vira_ = quanto a ponta sobe de novo."""
    C = curva([(0, Y, z) for Y, z in L], 3); q = np.linspace(-1, 1, n * 2 - 1); d = cai * (1 - np.cos(np.pi * np.minimum(abs(q), .86) / .86)) / 2 - vira_ * np.clip((abs(q) - .80) / .20, 0, 1) ** 2; G = C[:, None] + np.stack([q * w, d, 0 * q], -1)[None]
    for s in (1, -1):
        H = G + [0, -esp * s, 0]; f = np.cross((H[1, n] - H[0, n]) * [1, -1, 1], (H[0, n + 1] - H[0, n]) * [1, -1, 1]); A.em(tag if s > 0 else tag + 'f'); A.grade(H if f[1] * s > 0 else H[:, ::-1], False)
    B = G[:, -1]; fim = lambda X, k: [(*X[0], .3, .3), *[(*x, k, k) for x in X], (*X[-1], .3, .3)]
    tronco(A, tag + 'b', fim(B, r), 8, True, 1); [tronco(A, tag + 'b', fim(X, r), 8, False, 1) for X in (G[0], G[-1])]
