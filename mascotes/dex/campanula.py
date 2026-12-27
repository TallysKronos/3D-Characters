"""Kit da familia da Rolhama (989 a 992): sino torneado, aro com rebites, mangueira listrada, argola, chapa de fechadura e perna de pistao. a = lado, Y para baixo, z para a frente."""
from novelo import *
BX = (0, 1, 0)                                                              # eixo em pe, de cima para baixo
def torno(A, tag, c, P, e=BX, n=20, par=False, r2=1.):
    """Peca torneada com a volta comecando na frente: P = [(avanco no eixo, raio)]; r2 = achatamento de frente a fundo. Na pintura t.u = 0 na frente e .25 no lado +a."""
    c, e = V(*c), uni(V(*e)); f = V(0, 0, 1) - e * e[2]; f = uni(f if np.linalg.norm(f) > .1 else V(0, -1, 0) - e * -e[1]); s = uni(np.cross(e, f)); s = s if s[0] >= 0 else -s; w = np.linspace(0, 2 * np.pi, n + 1); G = np.array([c + e * h + f * (np.cos(w) * r * r2)[:, None] + s * (np.sin(w) * r)[:, None] for h, r in P]); A.em(tag); A.grade(G, par); return e, f, s
def aro_(A, tag, c, h, r, e=BX, n=16, par=False, r2=1., dentro=.7, q=.16, reb=0, rr=4., fase=0., r1=None):
    """Aro ou colar de metal com quina chanfrada: h = altura, r = raio de cima, r1 = raio de baixo; reb = quantos rebites pintados."""
    r1 = r1 or r; b = min(h * q * 1.6, r * q); e, f, s = torno(A, tag, c, [(-h / 2, r * dentro), (-h / 2, r - b), (-h / 2 + b, r), (h / 2 - b, r1), (h / 2, r1 - b), (h / 2, r1 * dentro)], e, n, par, r2)
    if reb: g = (np.arange(reb) + fase) * 2 * np.pi / reb; m = (r + r1) / 2; rebites(A, tag, [V(*c) + f * np.cos(x) * m * r2 + s * np.sin(x) * m for x in g], rr)
def rebites(A, tag, L, r): A.reb = getattr(A, 'reb', {}); A.reb.setdefault(tag.rstrip('0123456789'), []).extend([(*q, r) for q in L])
def cabecas(A, tag, L, c, r, par=False, eixo=False):
    """Rebites em relevo, para os poucos que aparecem na silhueta."""
    for q in L: d = V(*q) - V(*c); d[1] = d[1] if eixo else 0; disco(A, tag, q, d, [(-r * .3, r * 1.0), (r * .25, r * .92), (r * .6, r * .55), (r * .72, .2)], 8, par)
def forro(A, tag, c, P, e=BX, n=16, par=False, r2=1.):
    """Lado de dentro do sino: P = [(avanco, raio)] da boca para o fundo."""
    c, e = V(*c), uni(V(*e)); f = V(0, 0, 1) - e * e[2]; f = uni(f if np.linalg.norm(f) > .1 else V(0, -1, 0)); s = np.cross(e, f); w = np.linspace(0, 2 * np.pi - .004, n + 1); aberta(A, tag, [c + e * h + f * (np.cos(w) * r * r2)[:, None] + s * (np.sin(w) * r)[:, None] for h, r in P], lambda q: e * 1. + (c - q) * .001, par)
def mangueira(A, tag, L, r, n=8, par=False, liso=4): r = r if hasattr(r, '__len__') else [r, r]; A.em(tag); A.tubo(L, r, n, par, liso)
def argola(A, tag, c, R, r, giro=0., par=False, n=12, m=6, tomba=0.):
    """Argola em pe, de frente quando giro = 0."""
    g, t = np.radians(giro), np.radians(tomba); s = V(np.cos(g), 0, -np.sin(g)); k = V(0, -np.cos(t), 0) + V(np.sin(g), 0, np.cos(g)) * np.sin(t); corda(A, tag, [tuple(V(*c) + s * R * np.sin(w) + k * R * np.cos(w)) for w in np.linspace(0, 2 * np.pi, n + 1)[:-1]], r, par, m, 1, True)
def chapa(A, tag, c, w, h, d, tomba=0., par=False, r=.18, w1=None):
    """Chapa de fechadura: w x h (w1 = largura de baixo), d de espessura, tomba = graus que o alto recua."""
    g = np.radians(tomba); up, nz = V(0, -np.cos(g), -np.sin(g)), V(0, -np.sin(g), np.cos(g)); w1 = w1 or w; L = []
    for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for a in (0, 45, 90): x = np.radians(a0 + a); L.append((sx * (1 - r) + r * np.cos(x), sy * (1 - r * w / h) + r * w / h * np.sin(x)))
    L = np.array(L + L[:1]); W = np.where(L[:, 1] > 0, w, w1) / 2; f = lambda k, z: V(*c) + (L[:, :1] * W[:, None] * k) * V(1, 0, 0) + L[:, 1:] * (h / 2 * (1 - (1 - k) * w / h)) * up + nz * z; A.em(tag); A.grade(np.array([f(.96, -d / 2), f(1, -d / 3), f(1, d / 4), f(.93, d / 2), f(.5, d / 2), f(.01, d / 2)]), par); return nz
def pistao(A, k, a, b, segs, par=True, n=10):
    """Perna de pistao de a ate b. segs = [(parte, tipo, de, ate, raio, raio1, rebites)] com de/ate em 0..1 do caminho; tipos: tubo, colar. A peca se chama parte + k."""
    a, b = V(*a), V(*b); e = uni(b - a); T = np.linalg.norm(b - a)
    for parte, tipo, t0, t1, r0, r1, reb in segs:
        if tipo == 'colar': aro_(A, 'a' + parte + k, a + e * T * (t0 + t1) / 2, T * (t1 - t0), r0, e, n + 2, par, 1., .6, .16, reb, max(2.6, r0 * .11), .5, r1)
        else: torno(A, parte + k, a, [(T * t0, r0 * .5), (T * t0, r0), (T * (t0 + t1) / 2, (r0 + r1) / 2), (T * t1, r1)], e, n, par)
def base_(A, tag, c, Y0, Y1, r0, r1, par=True, n=16, reb=8, rr=4., fase=.5):
    """Pe em tronco de cone, chato no chao."""
    a, z = c; torno(A, tag, (a, 0, z), [(Y0, r0 * .6), (Y0, r0 * .96), (Y0 + 3, r0), (Y1 - 6, r1), (Y1 - 1, r1 * .99), (Y1, r1 * .93), (Y1, .3)], BX, n, par); g = (np.arange(reb) + fase) * 2 * np.pi / reb; m = (r0 + r1) / 2; rebites(A, tag, [(a + np.sin(x) * m, (Y0 + Y1) / 2, z + np.cos(x) * m) for x in g], rr)
def pinga(A, tag, L, r=4.):
    for a, Y, z, h in L: pingo(A, (a, Y, z), h, r, tag, False, 6)
