"""Kit da familia do Baritonte (1079 a 1082): orelha em disco, sino ou leque, tromba de varios ossos, bolinhas e cauda de seta. a = lado, Y para baixo, z para a frente. Medidas tiradas das pranchas reduzidas a 1300 pontos de largura."""
from seda import *
def orelha_(A, tag, C, borda, N, frente=0., tras=6., esp=4., par=True, aberta=False, nr=5, rumo=None):
    """Folha dupla que sai de C ate a borda (pontos (a, Y, z)). frente, tras = quanto o meio afunda para o lado contrario de N em cada face; rumo = para onde os dois afundam, se nao for -N (sino virado para fora). Na pintura v < .5 e a face de N, r = 1 - |2 v - 1| vai do meio a borda e u da a volta."""
    C, B, N = V(*C), np.array(borda, float), uni(V(*N)); F_ = -N if rumo is None else uni(V(*rumo)); B = B if aberta else np.r_[B, B[:1]]; r = np.linspace(0, 1, nr + 1); k = np.ones(len(B)); L = []
    if aberta: k[0] = k[-1] = .12
    for q in r: L.append(C + (B - C) * q + F_ * (frente * (1 - q ** 2.2)) + N * (esp * (1 - q ** 6) * k)[:, None])
    for q in r[::-1][1:]: L.append(C + (B - C) * q + F_ * (tras * (1 - q ** 2.2)) - N * (esp * (1 - q ** 6) * k)[:, None])
    G = np.array(L); G[:, -1] += 0 if aberta else N * .03; G[0] += (B - C) * .004; G[-1] += (B - C) * .004; q = G * [1, -1, 1]; x = np.cross(np.gradient(q, axis=0), np.gradient(q, axis=1)); i, j = 2, len(B) // 3
    A.virada = {**getattr(A, 'virada', {}), tag: x[i, j] @ (N * [1, -1, 1]) < 0}
    if A.virada[tag]: G = G[:, ::-1]
    d = np.linalg.norm(np.diff(G, axis=0), axis=2).max(1); A.rim = {**getattr(A, 'rim', {}), tag: d[:nr].sum() / d.sum()}; A.em(tag); A.grade(G, par)
def oval_(C, N, rx, ry, giro=0., n=24, ovo=0.):
    """Borda oval no plano de normal N, a partir do lado de dentro, onde a emenda some junto da cabeca. ovo > 0 alarga a parte de baixo."""
    C, N = V(*C), uni(V(*N)); la = uni(np.cross(N, (0, 1., 0))); la = la if la[0] > 0 else -la; ci = uni(np.cross(la, N)); ci = ci if ci[1] < 0 else -ci; g, w = np.radians(giro), np.linspace(0, 2 * np.pi, n + 1)[:-1] - np.pi / 2
    return [C + (la * np.cos(g) + ci * np.sin(g)) * np.sin(q) * rx * (1 - ovo * np.cos(q)) + (ci * np.cos(g) - la * np.sin(g)) * np.cos(q) * ry for q in w]
def tromba_(A, tag, L, n=12, liso=4):
    """Tromba: L = [(a, Y, z, meia largura, meia altura)]. Guarda o caminho para `em` e `veste`."""
    tronco(A, tag, L, n, False, liso); W = A.F[-1][1]; C = (W[:, :-1].mean(1)) / A.U * [1, -1, 1] + [0, A.chao, 0]; v = np.r_[0, np.cumsum(np.linalg.norm(np.diff(W, axis=0), axis=2).max(1))]; A.bandas = getattr(A, 'bandas', {}); A.bandas[tag] = (C, np.linspace(0, 1, len(C)), v / v[-1], v[-1])
def bola(A, tag, c, r, par=True, n=10): torno(A, tag, c, [(-r * np.cos(q), max(.2, r * np.sin(q))) for q in np.linspace(0, np.pi, 7)], (0, 1, 0), n, par)
def trio(A, tag, c, r, N=(0, 0, 1), par=True, giro=0.):
    c, N = V(*c), uni(V(*N)); la = uni(np.cross(N, (0, 1., 0))); ci = np.cross(la, N)
    for g in (90, 210, 330): g = np.radians(g + giro); bola(A, tag, tuple(c + (la * np.cos(g) + ci * np.sin(g)) * r * .95), r, par, 8)
def seta(A, tag, R, P, w, olha=(1, 0, 0), esp=9.): pena(A, tag, R, P, w, olha, esp, (0, 0, 0), False, 8, ((0, .25), (.10, 1.), (.30, .80), (.62, .44), (.90, .12), (1., .02)))
