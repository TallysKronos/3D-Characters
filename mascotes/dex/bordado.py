"""Kit da familia do Bordalume (1067 a 1070): pena em lamina, mecha, dedo de ave, fio de varios ossos e argola. a = lado, Y para baixo, z para a frente."""
from vela import *
FOLHA = [(0, .30), (.18, .70), (.42, 1.), (.66, .86), (.86, .46), (1., .01)]; LANCA = [(0, .22), (.30, .62), (.62, 1.), (.80, .64), (1., .01)]
def pena(A, tag, R, P, w, olha=(1, 0, 0), esp=3., arco=(0, 0, 0), par=True, n=8, pf=FOLHA):
    """Pena de R (raiz) a P (ponta): w = meia largura, olha = para onde a face larga aponta, arco = quanto o meio sai da reta. Na pintura sen(2 pi u) atravessa a pena e v corre da raiz a ponta."""
    R, P, a = V(*R), V(*P), V(*arco); d = uni(P - R); o = V(*olha); o = uni(o - d * (o @ d)); return tronco(A, tag, [(*(R + (P - R) * t + a * np.sin(np.pi * t)), max(w * k, .4), max(esp * min(1, k * 1.5), .4)) for t, k in pf], n, par, 2, tuple(o))
def dedo(A, tag, R, P, r, sobe=8., n=8):
    """Dedo de ave: sai do pe, arqueia e termina em ponta no chao."""
    R, P = V(*R), V(*P); tronco(A, tag, [(*(R + (P - R) * t - V(0, sobe, 0) * np.sin(np.pi * min(1, t * 1.05))), max(r * k, .4), max(r * h, .4)) for t, k, h in ((0, .9, .9), (.32, 1., .92), (.62, .92, .80), (.84, .52, .46), (1., .03, .03))], n, True, 2)
def fio_(A, tag, pts, r, N, osso='fio', par=False, fim=.35, n=6):
    """Fio em N pedacos e N + 1 ossos: a junta fica no meio do pedaco, e a emenda entre pedacos nunca abre. Devolve ([(osso, pai, ponto)], {tag: (ossos, onde)})."""
    C = curva(pts, 8)[:, :3]; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; at = lambda x: np.array([np.interp(x * L[-1], L, C[:, i]) for i in range(3)]); O, F = [(osso + '0', None, tuple(at(0)))], {}; k = 5
    X = np.linspace(0, 1, N * k + 1); Q = np.array([at(x) for x in X]); t = uni_(np.gradient(Q, axis=0)); u = [uni(np.cross(t[0], (.31, .2, .93)))]
    for d in t[1:]: u.append(uni(u[-1] - d * (u[-1] @ d)))
    w = np.linspace(0, 2 * np.pi, n + 1); u = np.array(u); v = np.cross(t, u); raio = np.where(X > .93, r * (1 - (1 - fim) * (X - .93) / .07), r); G = Q[:, None] + (np.cos(w)[None, :, None] * u[:, None] + np.sin(w)[None, :, None] * v[:, None]) * raio[:, None, None]
    for i in range(N): A.em(tag + 'abcdefghijkl'[i]); A.grade(G[i * k:(i + 1) * k + 1], par); F[A.tag] = ((f'{osso}{i}', f'{osso}{i + 1}'), (.5,)); O.append((f'{osso}{i + 1}', f'{osso}{i}', tuple(at((i + .5) / N))))
    return O, F
def uni_(v): return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9)
def anel_t(A, tag, C, r, par=True, n=7, liso=0): A.em(tag); A.tubo([*C, C[0]], [r, r], n, par, liso)      # tubo fechado
