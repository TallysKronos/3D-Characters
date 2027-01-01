"""Kit da familia do Duplarcano (1083 a 1086): capuz de quinas, guizo, corda que guarda o caminho, mao de luva e sombra. a = lado, Y para baixo, z para a frente. Medidas tiradas das pranchas reduzidas a 1300 pontos de largura."""
from concha import *
import pele as _pl
from argila import curva as _cv
class Casco:
    """Gomo de secao livre para a pele: em cada altura, o contorno e o casco convexo de um oval e das quinas. Vale para capuz de pano esticado, que barra redonda nenhuma desenha."""
    def __init__(s, nome, T, ossos, une):
        T = [(float(q[0]), float(q[1]), np.array(q[2], float)) for q in T]; T.sort(key=lambda q: q[0]); s.nome, s.une, s.par, s.cava = nome, une, True, False; s.osso = [o[0] for o in ossos][:1] if ossos and ossos != 'x' else ['x']
        s.y, s.z, s.r = np.array([q[0] for q in T]), np.array([q[1] for q in T]), np.stack([q[2] for q in T]); m = s.r.max(); s.R = np.array([m * .5] * 2); s.lo = np.array([-m, s.y[0], s.z.min() - m]); s.hi = np.array([m, s.y[-1], s.z.max() + m])
    def _f(s, q):
        y = np.clip(q[:, 1], s.y[0], s.y[-1]); z = q[:, 2] - np.interp(y, s.y, s.z); g = (np.arctan2(np.abs(q[:, 0]), z) / np.pi) * (s.r.shape[1] - 1); j = np.minimum(g.astype(int), s.r.shape[1] - 2); b = g - j; i = np.clip(np.searchsorted(s.y, y) - 1, 0, len(s.y) - 2); a = (y - s.y[i]) / (s.y[i + 1] - s.y[i]); R = (s.r[i, j] * (1 - b) + s.r[i, j + 1] * b) * (1 - a) + (s.r[i + 1, j] * (1 - b) + s.r[i + 1, j + 1] * b) * a
        return np.hypot(q[:, 0], z) - R
    def dist(s, q, tudo=False):
        q = np.asarray(q, float); f = s._f(q); e = 2e-3; G = np.stack([(s._f(q + d) - s._f(q - d)) / (2 * e) for d in np.eye(3) * e], 1); d = f / np.clip(np.linalg.norm(G, axis=1), 1., 4.); fim = np.maximum(s.y[0] - q[:, 1], q[:, 1] - s.y[-1]); d = np.where(fim > 0, np.hypot(np.maximum(d, 0), fim), np.maximum(d, fim)); d = d.astype(np.float32)
        return d[:, None] if tudo else (d, np.clip((q[:, 1] - s.y[0]) / (s.y[-1] - s.y[0]), 0, 1).astype(np.float32))
_gomo = _pl.Pele.gomo
def _gomo_c(s, nome, pts, ossos, une=None, casco=None, **k):
    """Gomo comum, ou o casco de secao livre quando a peca traz `casco`."""
    if casco is None: return _gomo(s, nome, pts, ossos, une, **k)
    s.G.append(Casco(nome, casco, ossos, s.une if une is None else une)); return s
_pl.Pele.gomo = _gomo_c
def casco(A, parte, nome, L, une=10., liso=5, n=73):
    """L = [(Y, meia largura, meio fundo, z do oval, [(a, z, raio) das quinas])], de cima para baixo, com o mesmo numero de quinas em toda altura."""
    k = len(L[0][4]); Q = _cv([(*q[:4], *[x for c in q[4] for x in c]) for q in L], liso); T = []; w = np.linspace(0, 2 * np.pi, 121)[:-1]; g = np.linspace(0, np.pi, n)
    for q in Q:
        P = [np.c_[np.sin(w) * max(q[1], .5), q[3] + np.cos(w) * max(q[2], .5)]]
        for i in range(k):
            a, z, r = q[4 + 3 * i:7 + 3 * i]; r = max(r, .5)
            for e in (1, -1): P.append(np.c_[a * e + np.sin(w[::5]) * r, z + np.cos(w[::5]) * r])
        P = np.concatenate(P); d = np.c_[np.sin(g), np.cos(g)]; hz = (P[:, 1].max() + P[:, 1].min()) / 2; P = P - [0, hz]; N = np.linspace(0, 2 * np.pi, 361)[:-1]; N = np.c_[np.sin(N), np.cos(N)]; h = (P @ N.T).max(0); c = d @ N.T; R = np.where(c > 1e-3, h[None] / np.maximum(c, 1e-3), 1e9).min(1); T.append((float((A.chao - q[0]) * A.U), float(hz * A.U), [round(float(x * A.U), 6) for x in R]))
    m = max(max(t[2]) for t in T) / A.U; A.g(parte, nome, [(0, L[0][0], 0, m, m), (0, L[-1][0], 0, m, m)], une, casco=T)
def corda_(A, tag, pts, r, n=8, passo=5, fecha=False):
    """Corda grossa por pts. Guarda o caminho para `em` e `veste`; fecha = a ponta volta ao comeco."""
    C = curva(pts, passo)[:, :3]; T = uni_(np.gradient(C, axis=0)); T = T if not fecha else np.r_[[uni(T[0] + T[-1])], T[1:-1], [uni(T[0] + T[-1])]]; u = [uni(np.cross(T[0], (.31, .2, .93)))]
    for d in T[1:]: u.append(uni(u[-1] - d * (u[-1] @ d)))
    u = np.array(u)
    if fecha:      # reparte a torcao que sobra na volta inteira
        x, y = u[0], np.cross(T[0], u[0]); g = np.arctan2(u[-1] @ y, u[-1] @ x); w = -g * np.linspace(0, 1, len(C)); u = u * np.cos(w)[:, None] + np.cross(T, u) * np.sin(w)[:, None]
    v = np.cross(T, u); w = np.linspace(0, 2 * np.pi, n + 1); R = np.full(len(C), float(r))
    if not fecha: R[0] = R[-1] = .4; R[1] = R[-2] = r * .9
    G = C[:, None] + (np.cos(w)[None, :, None] * u[:, None] + np.sin(w)[None, :, None] * v[:, None]) * R[:, None, None]; A.em(tag); A.grade(G, False); W = A.F[-1][1]; q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(W, axis=0), axis=2).max(1))]; A.bandas = getattr(A, 'bandas', {}); A.bandas[tag] = (C, np.linspace(0, 1, len(C)), q / q[-1], q[-1]); return C
def no_caminho(C, n, fecha=False):
    """n nos repartidos por igual no caminho da corda: (lugar 0..1 na lista de aneis, ponto)."""
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; k = np.linspace(0, 1, len(C)); s = np.linspace(0, 1, n + 1)[:-1] if fecha else np.linspace(0, 1, n); q = [float(np.interp(x * d[-1], d, k)) for x in s]; return q, [tuple(float(np.interp(x, k, C[:, i])) for i in range(3)) for x in q]
def luva(A, tag, P, d, cima, palma, dedos, r, par=True, fino=.62):
    """Mao aberta: P = punho, d = para onde aponta, cima = costas da mao; dedos = [(abre em graus, comprimento)]; o primeiro e o polegar."""
    P, d = V(*P), uni(V(*d)); u = V(*cima); u = uni(u - d * (u @ d)); s = np.cross(d, u); tronco(A, tag, [(*(P + d * palma * q), r * k, r * h) for q, k, h in ((-.12, .5, .4), (.0, .62, .5), (.45, 1., .60), (.85, 1.05, .56), (1.12, .75, .42), (1.2, .1, .1))], 9, par, 2, tuple(u))
    for i, (g, L) in enumerate(dedos):
        g = np.radians(g); e = d * np.cos(g) + s * np.sin(g); O = P + d * palma * (.45 if i == 0 else .82) + s * np.sin(g) * r * .75; f = r * fino * .5; tronco(A, tag + 'd', [(*(O + e * L * q + u * L * .10 * np.sin(np.pi * q)), f * k, f * k) for q, k in ((0, .9), (.4, 1.), (.8, .95), (.95, .7), (1., .08))], 7, par, 2, tuple(u))
def guizo_(A, tag, c, r, par=True): bola(A, tag, c, r, par, 12)
def torus(A, tag, c, eixo, r, fio, par=True, n=14, m=7, achata=1.):
    """Pulseira: argola de fio grosso em volta de um eixo."""
    e = uni(V(*eixo)); u = uni(np.cross(e, (0, .02, 1.))); v = np.cross(e, u); anel_t(A, tag, [V(*c) + u * r * np.cos(q) + v * r * achata * np.sin(q) for q in np.linspace(0, 2 * np.pi, n + 1)[:-1]], fio, par, m)
def losango_(A, tag, c, w, h, N=(0, 0, 1), esp=6., par=False):
    """Pedra em losango: c = meio, w e h = meias medidas, N = para onde olha."""
    c, N = V(*c), uni(V(*N)); s = V(0, 1., 0); s = uni(s - N * (s @ N)); pena(A, tag, tuple(c - s * h), tuple(c + s * h), w, tuple(N), esp, (0, 0, 0), par, 4, ((0, .04), (.45, 1.), (1., .04)))
