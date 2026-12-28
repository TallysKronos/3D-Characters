"""Kit da familia do Fornalodonte (1041 a 1044), fome: fatia de pao torrado que cobre o corpo em telha, flor de cinco petalas pintada, boca aberta em D e garra de miolo. a = lado, Y para baixo, z para a frente."""
from fole import *
from rocha import bloco, pedra
def _volta(n=4, p=11.):
    """Contorno de um quadrado de cantos macios, (u, v) em -1..1: comeca no canto de cima e corre pelos quatro lados."""
    t = np.linspace(-1, 1, n + 1)[:-1]; o = np.ones(n); q = np.concatenate([np.c_[t, -o], np.c_[o, t], np.c_[-t, o], np.c_[-o, -t]]); q = q / ((abs(q) ** p).sum(1) ** (1 / p))[:, None]; return np.r_[q, q[:1]]
def _em(P, u, v):
    """Ponto da grade de controle P[linha][coluna] em (u, v) de -1 a 1."""
    n, k = P.shape[:2]; y = np.clip((np.asarray(v) + 1) / 2 * (n - 1), 0, n - 1); x = np.clip((np.asarray(u) + 1) / 2 * (k - 1), 0, k - 1); i, j = np.minimum(y.astype(int), n - 2), np.minimum(x.astype(int), k - 2); b, a = (y - i)[..., None], (x - j)[..., None]
    return (P[i, j] * (1 - a) + P[i, j + 1] * a) * (1 - b) + (P[i + 1, j] * (1 - a) + P[i + 1, j + 1] * a) * b
def laje(A, tag, P, esp=24., par=True, n=4, copa=0., fora=None, conico=.0, cresce=1.05):
    """Fatia de pao: P = grade de controle da face de cima, linhas de cima para baixo; esp = grossura para dentro; copa = quanto o meio estufa; conico = quanto o fundo encolhe. fora = ponto do miolo do corpo (a face olha para longe dele).
    Guarda em A.LA[tag] o que a pintura precisa: aneis (s, altura) e meias medidas."""
    P = np.array(P, float); q = _volta(n); c = P.reshape(-1, 3).mean(0); fora = V(*(fora if fora is not None else (0, 270, -40))); d = 1e-2
    def nml(u, v): w = lambda x: np.clip(x, -.55, .55); u, v = w(u), w(v); f = np.cross(_em(P, u + .4, v) - _em(P, u - .4, v), _em(P, u, v + .4) - _em(P, u, v - .4)); f = f / np.linalg.norm(f, axis=-1, keepdims=True); return f if (f.reshape(-1, 3).mean(0) @ (c - fora)) > 0 else -f
    R = [(.004, 0), (.55, 0), (.90, 0), (1., -.16), (1., -.84), (.93, -1.), (.35, -1.)]; G = []; P = (P - c) * cresce + c
    for s, h in R:
        u, v = q[:, 0] * s * (1 - conico * max(0, -h)), q[:, 1] * s * (1 - conico * max(0, -h)); G.append(_em(P, u, v) + nml(u, v) * (copa * (1 - np.maximum(abs(u), abs(v)) ** 2) + h * esp)[:, None])
    G = np.array(G); G = G if _sai(G, c - nml(np.zeros(1), np.zeros(1))[0] * esp / 2) else G[:, ::-1]; A.em(tag); A.grade(G, par)
    x = np.linalg.norm(_em(P, 1., 0.) - _em(P, -1., 0.)) / 2; y = np.linalg.norm(_em(P, 0., 1.) - _em(P, 0., -1.)) / 2; v = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).max(1))]; A.LA = getattr(A, 'LA', {}); A.LA[tag] = dict(v=v / v[-1], s=[r[0] for r in R], q=q if _mesma(G, P, q) else q[::-1], w=x, h=y, P=P, fora=fora, esp=esp, par=par)
def _sai(G, c): i, j = 3, 2; g = G * [1, -1, 1]; c = c * [1, -1, 1]; f = np.cross(g[i + 1, j] - g[i, j], g[i, j + 1] - g[i, j]); return f @ (g[i, j] - c) > 0
def _mesma(G, P, q): return np.linalg.norm(G[2] - _em(P, q[:, 0] * .9, q[:, 1] * .9)) <= np.linalg.norm(G[2] - _em(P, q[::-1, 0] * .9, q[::-1, 1] * .9))
class Domo:
    """Casco em ovo: c = centro, r = raios, e = quanto e cheio. pf(z, Y, h) acha o lado a pelo perfil; ct(a, Y, h, -1) acha a fundura pelas costas (ou frente, +1)."""
    def __init__(s, c, r, e=2.3): s.c, s.r, s.e = V(*c), V(*r), e
    def _f(s, i, x, y, h): r = s.r + h; j, k = [q for q in range(3) if q != i]; w = max(1 - abs((x - s.c[j]) / r[j]) ** s.e - abs((y - s.c[k]) / r[k]) ** s.e, .02); return r[i] * w ** (1 / s.e)
    def pf(s, z, Y, h=0.): return V(s.c[0] + s._f(0, Y, z, h), Y, z)
    def ct(s, a, Y, h=0., e=-1): return V(a, Y, s.c[2] + e * s._f(2, a, Y, h))
    def em(s, p, h=0.):
        """Leva o ponto (a, Y, z) para o casco, em linha reta a partir do centro."""
        d = V(*p) - s.c; return s.c + d / ((abs(d) / (s.r + h)) ** s.e).sum() ** (1 / s.e)
    def telha(s, A, tag, Q, vista='p', esp=24., h=(8., 30.), par=True, copa=6., cresce=1.17, **k):
        """Q = quatro cantos (cima frente, cima tras, baixo tras, baixo frente) no perfil (z, Y) ou nas costas (a, Y); h = altura da beira de cima e da de baixo sobre o casco: a de baixo cobre a fileira seguinte."""
        m = np.mean(Q, 0); a, b, c, d = [tuple((np.array(q) - m) * cresce + m) for q in Q]; f = (lambda q, x: s.pf(q[0], q[1], x)) if vista == 'p' else (lambda q, x: s.em(q, x)) if vista == 'r' else (lambda q, x: s.ct(q[0], q[1], x)); L = lambda p, q, x: [f(tuple(np.array(p) + (np.array(q) - np.array(p)) * t), x) for t in (0, .5, 1)]
        T, B = np.array(L(a, b, h[0] + esp)), np.array(L(d, c, h[1] + esp)); laje(A, tag, [T, B], esp, par, 4, copa, s.c, **k)
def boca_d(g, parte, L, z0, z1, h=9., nome='boca', funil=.94):
    """Boca aberta em D: L = [(Y, meia largura)] de cima para baixo; z0 = na frente da pele, z1 = fundo."""
    for y, w in L: g(parte, nome, [(0, y, z0, w, h), (0, y, z1, w * funil, h)], 1.5, cava=True, ponta=.4, **UPF)
def garra_(A, tag, L, cima=(0, -1, 0), par=True, n=6, liso=2): tronco(A, tag, L, n, par, liso, cima)      # garra de miolo: L = (a, Y, z, meia largura, meia grossura) ate a ponta viva
def torta(A, parte, outra, tri, grao):
    """Pele torta: o lado +a vem dos gomos de `parte` e o -a dos de `outra`, soldados no plano do meio numa malha so. Deixa a malha pronta no lugar em que argila a procura; meio_campo() acerta a pintura."""
    import os, pickle
    from types import SimpleNamespace as SN
    from argila import _chave, Pele
    from pele import simplifica
    gs = A.G[parte]; go = A.G.pop(outra); A.um[parte] = 1; A.k[parte] = grao; A.OUTRA = getattr(A, 'OUTRA', {}); A.OUTRA[parte] = go; h = _chave(gs, tri, grao, A.U) + '.pkl'; marca = _chave(go, tri, grao, A.U) + '.par'
    if os.path.exists(h) and os.path.exists(marca) and open(marca).read() == os.path.basename(h): return
    R = []
    for G, e in ((gs, 1), (go, -1)):
        p = Pele(SN(), tri, grao, .02)
        for n, pts, une, k in G: p.gomo(n, pts, 'x', une, **k)
        P, T = p._rede(); R.append((P * [e, 1, 1], T[:, ::e], p))
    P = np.concatenate([R[0][0], R[1][0]]); T = np.concatenate([R[0][1], R[1][1] + len(R[0][0])]); m = np.flatnonzero(abs(P[:, 0]) < grao * .3); P[m, 0] = 0; ch = np.round(P[m] / (grao * .5)).astype(int); _, pr, iv = np.unique(ch, axis=0, return_index=True, return_inverse=True); mapa = np.arange(len(P)); mapa[m] = m[pr][iv.ravel()]; T = mapa[T]; T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]
    us, iv = np.unique(T, return_inverse=True); P, T = P[us], iv.reshape(-1, 3); cheia = len(T); P, T = simplifica(P + [9., 0, 0], T, tri, np.ones(len(P))); P = P - [9., 0, 0];      # longe do zero, senao ela trata o lado -a como o plano do meio
    P[:, 1] = np.maximum(P[:, 1], 0); d = P[:, 0] < 0; N = R[0][2].normal(P); N[d] = R[1][2].normal(P[d] * [-1, 1, 1]) * [-1, 1, 1]; pickle.dump((parte, P, T, N, cheia), open(h, 'wb')); open(marca, 'w').write(os.path.basename(h))
def meio_campo(A, PL, parte):
    """Depois do monta: o campo do lado -a passa a ser o dos gomos do outro lado."""
    from types import SimpleNamespace as SN
    from argila import Pele
    p = PL[parte]; o = Pele(SN(), p.tri, p.h, .02); c = p.campo
    for n, pts, une, k in A.OUTRA[parte]: o.gomo(n, pts, 'x', une, **k)
    def campo(q, tudo=False):
        q = np.asarray(q); d = q[:, 0] < 0; r = c(q, tudo); s = o.campo(q[d] * [-1, 1, 1], tudo) if d.any() else None
        if s is None: return r
        if not tudo: r = r.copy(); r[d] = s; return r
        for a, b in zip(r[::2], s[::2]): a[d] = b
        return r
    p.campo = campo
