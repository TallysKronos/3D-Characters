"""Kit da familia da Equinoxia (1075 a 1078): corpo de fita com frente e verso, laco e juba. a = lado, Y para baixo, z para a frente."""
from louca import *
def uni_l(X): return X / np.maximum(np.linalg.norm(X, axis=-1, keepdims=True), 1e-9)
def banda(A, tag, L, n=12, liso=5):
    """Fita grossa. L = [(a, Y, z, meia largura, meia grossura, (lado, Y, frente) da face de fora)]. Na pintura sen(2 pi u) > 0 e a face de fora e cos(2 pi u) atravessa a fita. Guarda o caminho em A.bandas[tag]."""
    Q = curva(np.array([(*q[:5], *q[5]) for q in L], float), liso); C = Q[:, :3]; T = uni_l(np.gradient(C, axis=0)); N = Q[:, 5:]; N = uni_l(N - T * (N * T).sum(1)[:, None]); S = np.cross(T, N); w = np.linspace(0, 2 * np.pi, n + 1); c, s = np.cos(w), np.sin(w)
    G = C[:, None] + S[:, None] * (np.sign(c) * abs(c) ** .85)[None, :, None] * Q[:, 3][:, None, None] + N[:, None] * (np.sign(s) * abs(s) ** .8)[None, :, None] * Q[:, 4][:, None, None]; G[:, -1] += N * .02; q = G * [1, -1, 1]; x = np.cross(np.gradient(q, axis=0), np.gradient(q, axis=1)); i = len(C) // 2; G = G if x[i, n // 4] @ (q[i, n // 4] - q[i].mean(0)) > 0 else G[:, ::-1]; A.gira = {**getattr(A, 'gira', {}), tag: x[i, n // 4] @ (q[i, n // 4] - q[i].mean(0)) > 0}
    A.em(tag); A.grade(G, False); W = A.F[-1][1]; v = np.r_[0, np.cumsum(np.linalg.norm(np.diff(W, axis=0), axis=2).max(1))]; k = np.linspace(0, 1, len(C)); A.bandas = getattr(A, 'bandas', {}); A.bandas[tag] = (C, k, v / v[-1], v[-1])
def laco_s(A, tag, c, r, lado=(1, 0, 0), fora=(0, 0, 1), cai=(4.2, 4.2), abre=1.5):
    """Laco de fita: bola de ouro pequena, duas alcas cheias e duas pontas que caem. r = raio da bola."""
    c, l, f = V(*c), uni(V(*lado)), uni(V(*fora)); torno(A, tag + 'o', tuple(c + f * r * .5), [(-r * np.cos(q), max(.3, r * np.sin(q))) for q in np.linspace(0, np.pi, 7)], (0, 1, 0), 10)
    for i, e, h in (('a', 1, cai[0]), ('b', -1, cai[1])):
        pena(A, tag + 'v' + i, c + l * e * r * .4, c + l * e * r * 4.3 + V(0, -r * .9, 0), r * 1.55, f + V(0, .25, 0), r * .75, (0, -r * .3, 0), False, 9, ((0, .30), (.3, .72), (.7, 1.), (.93, .82), (1., .25)))
        pena(A, tag + 'f' + i, c + V(0, r * .4, 0), c + l * e * r * abre + V(0, r * h, 0) + f * r * .5, r * 1.05, f, r * .28, (0, 0, 0), False, 6, ((0, .42), (.3, .66), (.97, 1.), (1., .95)))
def em(A, tag, s): C, k, _, _ = A.bandas[tag]; return tuple(np.interp(s, k, C[:, i]) for i in range(3))
def pluma(A, tag, P, w, olha=(1, 0, 0), esp=5., par=True, n=8):
    """Mecha curva e pontuda: P = pontos (a, Y, z) da raiz a ponta."""
    C = curva(np.array(P, float), 5); q = np.linspace(0, 1, 9); C = np.stack([np.interp(q, np.linspace(0, 1, len(C)), C[:, i]) for i in range(3)], 1); k = np.interp(q, (0, .18, .42, .7, .9, 1), (.55, .85, 1., .78, .34, .03)); o = V(*olha); tronco(A, tag, [(*c, max(w * x, .4), max(esp * min(1, x * 1.4), .4)) for c, x in zip(C, k)], n, par, 1, tuple(o))
def espelho(L): return [(-q[0], *q[1:5], (-q[5][0], *q[5][1:])) for q in L]
