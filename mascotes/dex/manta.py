"""Kit da familia da Sebarraia (981 a 984): corpo e cauda numa volta so, asa em lamina com beira recortada, fio que termina em gota e facetas em leque. a = lado, Y para baixo, z para a frente."""
from chorume import *
def tronco(A, tag, R, n=20, par=False, liso=2, cima=(0, -1, 0)):
    """Corpo inteirico ao longo de um caminho: R = [(a, Y, z, meia largura, meia altura)]; na pintura t.u = 0 em cima e t.v corre pelo caminho."""
    C = curva(R, liso); X = C[:, :3]; r = np.maximum(C[:, 3:], .3); t = np.gradient(X, axis=0); t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9; v = V(*cima); v = uni(v - t[0] * (v @ t[0])); w = np.linspace(0, 2 * np.pi, n + 1); G = []
    for x, d, (a, b) in zip(X, t, r): v = uni(v - d * (v @ d)); u = np.cross(d, v); G.append(x + np.cos(w)[:, None] * v * b + np.sin(w)[:, None] * u * a)
    A.em(tag); A.grade(np.array(G), par); return np.array(G)
def fio(A, tag, L, r=5., R=12., par=True, n=6, cauda=4.4, fim=True, raiz=0., abre=26.):
    """Fio que engorda aos poucos e termina em gota: L = caminho; r = grossura do fio (ou lista); R = raio da gota; raiz = grossura onde ele nasce da pele, que afina em abre."""
    C = curva(L, 8); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; T = s[-1]; Z = min(R * cauda, T * .8); k = np.array([1, .74, .52, .36, .22, .10, .03, 0]) * Z; a = T - k[0]; q = np.r_[np.linspace(0, a, max(4, int(a / 24))), T - k[1:]] if fim else np.linspace(0, T, max(6, int(T / 22))); X = np.stack([I(q, s, C[:, i]) for i in range(3)], 1)
    base = I(np.linspace(0, 1, len(q)), np.linspace(0, 1, len(r)), r) if hasattr(r, '__len__') else np.full(len(q), float(r))
    if fim: b = base[-8]; base[-7:] = [b + (R - b) * .16, b + (R - b) * .46, R * .84, R, R * .90, R * .52, .3]
    if not fim: base[-1] *= .1
    if not raiz: base[0] *= .1
    if raiz: base = np.maximum(base, raiz * np.clip(1 - q / abre, 0, 1) ** 1.3)
    A.em(tag); A.tubo([tuple(x) for x in X], list(base), n, par, 0)
def asa(A, tag, S, z, alto=9., par=True, m=3, liso=1, copa=0.):
    """Asa em lamina: S = [((a, Y) de cima, (a, Y) de baixo[, grossura])]; z(a, Y) da a profundidade; copa > 0 arqueia para a frente."""
    P = [[np.array([*q, z(*q)] if len(q) == 2 else q, float) for q in s[:2]] for s in S]; T, B = (np.array([p[i] for p in P]) for i in (0, 1)); h = np.array([s[2] if len(s) > 2 else alto for s in S], float)
    if liso > 1: T, B = curva(T, liso), curva(B, liso); h = I(np.linspace(0, 1, len(T)), np.linspace(0, 1, len(h)), h)
    N = np.cross(np.gradient((T + B) / 2, axis=0), B - T); N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9; N *= np.where(N[:, 2:] < 0, -1, 1); w = np.linalg.norm(B - T, axis=1); h = np.minimum(h, w * .4)[:, None]; e = np.linspace(0, 1, m + 1); f = lambda s: np.sin(np.pi * s) ** .8
    G = [T * (1 - s) + B * s + N * (h + copa * w[:, None]) * f(s) for s in e] + [T * (1 - s) + B * s + N * (copa * w[:, None] - h) * f(s) for s in e[-2::-1]]; A.em(tag); A.grade(np.stack(G, 1), par)
def leque(A, tag, S, L, n=3, par=True, olha=(0, 0, 1), funda=0.):
    """Faceta: do canto S ate a linha L, com n fileiras; funda afunda o meio na direcao contraria a olha."""
    L = np.array(L, float); s = np.linspace(0, 1, n + 1); b = np.sin(np.pi * np.linspace(0, 1, len(L)))[:, None]; G = np.array([V(*S) * (1 - k) + L * k - V(*olha) * funda * 4 * k * (1 - k) * b for k in s]); G[0] += (L - V(*S)) * 1e-4; q = G * [1, -1, 1]; nn = sum(np.cross(q[i + 1, j] - q[i, j], q[i, j + 1] - q[i, j]) for i in range(n) for j in range(len(L) - 1)); A.em(tag); A.grade(G if nn @ (V(*olha) * [1, -1, 1]) > 0 else G[:, ::-1], par)
def losango(A, tag, L, n=2, par=False):
    """Focinho em losango: quina em cima, embaixo e nos lados; L = (a, Y, z, meia largura, meia altura)."""
    C = curva(L, n); X = C[:, :3]; t = np.gradient(X, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; G = []; e = V(1, 0, 0)
    for x, d, (w, h) in zip(X, t, np.maximum(C[:, 3:], .3)): c = uni(np.cross(d, e)); c = c if c[1] < 0 or c[2] > 0 else -c; G.append([x + c * h * i + e * w * j for i, j in ((1, 0), (.62, .52), (.06, 1), (-.6, .5), (-1, 0), (-.6, -.5), (.06, -1), (.62, -.52), (1, 0))])
    A.em(tag); A.grade(np.array(G), par)
