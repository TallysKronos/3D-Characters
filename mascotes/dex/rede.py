"""Kit do Balancorda (1045): pano em lamina que acompanha a corda, no de corda em voltas cruzadas, petala e rede de malha em losango. a = lado, Y para baixo, z para a frente."""
from pao import *
from novelo import mec
def vela(A, tag, S, h=3., par=True, m=6, liso=3, copa=0., nml=None):
    """Pano em lamina: S = [(ponto da beira 1, ponto da beira 2)] da raiz a ponta, em 3D; na pintura t.u vai de 0 (beira 1) a .5 (beira 2) por uma face e volta pela outra; copa = barriga, em partes da largura."""
    B, C = (curva([s[i] for s in S], liso) for i in (0, 1)); W = C - B; w = np.linalg.norm(W, axis=1); t = np.gradient((B + C) / 2, axis=0); N = np.cross(t, W); N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9
    for i in range(len(N)):                                                 # a face nao vira no meio do pano; ponta viva copia a vizinha
        r = N[i - 1] if i else (V(*nml) if nml is not None else N[len(N) // 2]); N[i] = r if w[i] < 1.5 else N[i] * (1 if N[i] @ r >= 0 else -1)
    if w[0] < 1.5: N[0] = N[1]
    e = np.linspace(0, 1, m + 1); g = np.minimum(h, w * .3)[:, None]; f = lambda s, k: B + W * s + N * (copa * w[:, None] * np.sin(np.pi * s) + k * g * np.sin(np.pi * s) ** .6)
    A.em(tag); G = np.stack([f(s, 1) for s in e] + [f(s, -1) for s in e[-2::-1]], 1); G[:, -1] = G[:, 0]; A.grade(G, par); return G
def no_c(A, tag, c, r, eixo, olha=(0, 0, 1), par=True, voltas=((1, .75), (1, -.75))):
    """No de corda: miolo e duas voltas gordas que se cruzam em X sobre a corda; eixo = direcao da corda, olha = de onde se ve o X."""
    c = V(*c); e = uni(V(*eixo)); o = V(*olha); o = uni(o - e * (e @ o)); s = np.cross(e, o); ovo(A, tag, c, r * .82, r * .82, r * .82, 8, 5, par)
    for k, q in voltas: corda(A, tag, volta(c, e * k + s * q, r * .74, 7), r * .40, par, 5, 2, True)
def argola(A, tag, c, r, esp, eixo, par=True, n=7): corda(A, tag, volta(c, eixo, r, n), esp, par, 5, 2, True)
class Rede:
    """Rede quadrada pendurada pelos quatro cantos: u, v de -1 a 1 (u = lado, v = frente). canto = (a, Y, z); meio = Y do meio da beira; fundo = Y do centro; entra = quanto a beira cede para dentro."""
    def __init__(s, canto, meio, fundo, entra=.16, z0=0.): s.a, s.Y, s.z = canto; s.b, s.k, s.e, s.z0 = meio - canto[1], fundo - 2 * meio + canto[1], entra, z0
    def p(s, u, v): x, y = 1 - u * u, 1 - v * v; return V(s.a * u * (1 - s.e * y), s.Y + s.b * (x + y) + s.k * x * y, s.z0 + s.z * v * (1 - s.e * x))
    def malha(s, A, tag, passo=.333, r=1.7, n=4, seg=.26):
        """Fios nas duas diagonais, de beira a beira."""
        for d in (1, -1):
            for c in np.arange(-int(1.99 / passo), int(1.99 / passo) + 1) * passo:
                u0, u1 = max(-1, c - 1), min(1, c + 1)
                if u1 - u0 < .2: continue
                q = np.linspace(u0, u1, max(3, int((u1 - u0) / seg) + 1)); A.em(tag); A.tubo([s.p(u, d * (c - u)) for u in q], [r, r], n, False, 0)
    def beira(s, A, tag, r=4.6, n=6, k=11):
        q = np.linspace(-1, 1, k)
        for v in (1, -1): A.em(tag); A.tubo([s.p(u, v) for u in q], [r, r], n, False, 0)
        A.em(tag + 'l'); A.tubo([s.p(1, v) for v in q], [r, r], n, True, 0)
