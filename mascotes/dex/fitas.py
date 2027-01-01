"""Kit da familia do Velarco (1087 a 1090): fita de ponta em forquilha, lua de escudo e cauda de flecha. a = lado, Y para baixo, z para a frente. Medidas tiradas das pranchas reduzidas a 1300 pontos de largura."""
from arlequim import *
def fita_(A, tag, L, garfo=0., esp=2.2, n=12, liso=5, par=True, onde=.55):
    """Fita grossa de ponta em forquilha. L = [(a, Y, z, meia largura, (lado, Y, frente) da face de fora)]; garfo = fundo do corte da ponta. Guarda o caminho em A.bandas, a face em A.faces e o lado de fora em A.fora (sinal de sen(2 pi u))."""
    Q = curva(np.array([(*q[:4], *q[4]) for q in L], float), liso); C = Q[:, :3]; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; D = s[-1]; m = max(len(C), 14); l = np.linspace(0, 1, m); l = np.where(l > onde, onde + (1 - onde) * (np.maximum(l - onde, 0) / (1 - onde)) ** .85, l); w = np.linspace(0, 2 * np.pi, n + 1); c, k = np.cos(w), np.sin(w); x = np.sign(c) * abs(c) ** .85; h = np.sign(k) * abs(k) ** .8
    T0 = uni_l(np.gradient(C, axis=0)); N0 = Q[:, 4:]; N0 = uni_l(N0 - T0 * (N0 * T0).sum(1)[:, None]); S0 = np.cross(T0, N0); g = garfo / D; e = np.clip((l - onde) / (1 - onde), 0, 1) ** 1.3; G = np.zeros((m, n + 1, 3))
    for j in range(n + 1):
        q = l * (1 - g * (1 - abs(x[j])) * e) * D; at = lambda M: np.stack([np.interp(q, s, M[:, i]) for i in range(M.shape[1])], 1); W = at(Q[:, 3:4]); t = np.interp(l, (0, .08, .93, 1), (esp * .7, esp, esp * .8, .12)); G[:, j] = at(C) + uni_l(at(S0)) * x[j] * W + uni_l(at(N0)) * (h[j] * t)[:, None]
    G[:, -1] += uni_l(np.stack([np.interp(l * D, s, N0[:, i]) for i in range(3)], 1)) * .02; q = G * [1, -1, 1]; X = np.cross(np.gradient(q, axis=0), np.gradient(q, axis=1)); i = m // 3; ok = X[i, n // 4] @ (q[i, n // 4] - q[i].mean(0)) > 0; G = G if ok else G[:, ::-1]
    for nome in ('bandas', 'faces', 'fora'):
        if not hasattr(A, nome): setattr(A, nome, {})
    A.em(tag); A.grade(G, par); W = A.F[-1][1]; v = np.r_[0, np.cumsum(np.linalg.norm(np.diff(W, axis=0), axis=2).max(1))]; CC = np.stack([np.interp(l * D, s, C[:, i]) for i in range(3)], 1); A.bandas[tag] = (CC, l, v / v[-1], v[-1]); A.faces[tag] = np.stack([np.interp(l * D, s, N0[:, i]) for i in range(3)], 1); A.fora[tag] = 1 if ok else -1
def lua_(A, tag, c, d, R, w, esp, abre=132., par=True, n=10, m=25):
    """Lua crescente: c = centro, d = para onde as costas dela apontam (no plano do escudo, com a vertical); R = raio do meio, w = meia largura no meio."""
    c, d = V(*c), uni(V(*d)); u = V(0, -1., 0); N = np.cross(d, u); L = []
    for g in np.linspace(-abre, abre, m): q = np.radians(g); k = max(.02, 1 - (abs(g) / abre) ** 2.4); r = R + (1 - k) * w * .55; L.append((*(c + d * r * np.cos(q) + u * r * np.sin(q)), w * k, max(.3, esp * min(1, 1.6 * k))))
    tronco(A, tag, L, n, par, 1, tuple(N))
def flecha_(A, tag, R, P, w, olha, esp=4., par=False): pena(A, tag, R, P, w, olha, esp, (0, 0, 0), par, 8, ((0, .30), (.02, 1.), (.30, .74), (.62, .42), (.90, .12), (1., .02)))
