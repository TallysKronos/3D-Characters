"""Kit da familia da Cotobola (985 a 988): nuvem de algodao numa casca so, carretel com roda fofa, faixa de la, manto de mechas em anel e fita. a = lado, Y para baixo, z para a frente."""
from palha import *
from palha import _pena as pena_
from manta import tronco, fio
def mec(A, tag, L, centro, par=True, n=7, liso=2): pena_(A, tag, L, centro, par, n, liso)      # mecha com as duas pontas vivas
UN = lambda q: q / (np.linalg.norm(q, axis=-1, keepdims=True) + 1e-9)
def nuvem(A, tag, c, B, n=40, m=22, par=False, une=5., piso=None, polo='Y'):
    """Nuvem inteirica vista do centro c: cada gomo B = (a, Y, z, raio) empurra a casca; o vinco entre gomos fica no lugar. Guarda os gomos em A.gomos[tag]."""
    c = V(*c); B = np.array(B, float); p = np.linspace(.02, np.pi - .02, m + 1); w = np.linspace(0, 2 * np.pi, n + 1); d = np.stack([np.sin(p)[:, None] * np.sin(w), -np.cos(p)[:, None] * np.ones(n + 1), np.sin(p)[:, None] * np.cos(w)], -1); d = np.stack([d[..., 0], -d[..., 2], -d[..., 1]], -1) if polo == 'z' else d; R = np.full((m + 1, n + 1, len(B)), 1.)
    for i, q in enumerate(B): o = q[:3] - c; k = d @ o; e = k * k - (o @ o - q[3] ** 2); R[..., i] = np.where(e > 0, k + np.sqrt(np.maximum(e, 0)), 1.)
    r = une * np.log(np.exp(np.clip(R / une, -60, 200) - R.max(-1, keepdims=True) / une).sum(-1)) + R.max(-1); G = c + d * r[..., None]; G[:, -1] = G[:, 0]
    if piso is not None: G[..., 1] = np.minimum(G[..., 1], piso)
    A.em(tag); A.grade(G, par); A.gomos = {**getattr(A, 'gomos', {}), tag: B}; return G
def disco(A, tag, c, e, P, n=14, par=True, gomo=0., bicos=0, r2=1.):
    """Peca torneada: P = [(avanco no eixo, raio)]; gomo ondula a beira em bicos."""
    c = V(*c); d, u, v = eixos_(e); w = np.linspace(0, 2 * np.pi, n + 1); k = 1 + gomo * (abs(np.sin(w * bicos / 2)) - .87) if bicos else np.ones(n + 1); G = np.array([c + d * h + (np.cos(w)[:, None] * u + np.sin(w)[:, None] * v * r2) * (r * (k if r > .8 * max(q[1] for q in P) else k * 0 + 1))[:, None] for h, r in P]); A.em(tag); A.grade(G, par); return d, u, v
def carretel(A, k, c, e, R, larg, par=True, bicos=9, pino=1., n=18, face=.66, dupla=True, fundo=False, la=True):
    """Carretel: roda fofa de la (la+k), disco vermelho dos dois lados (disco+k) e eixo dourado (eixo+k). fundo: disco vazado com raios creme (raio+k)."""
    c = V(*c); e = uni(V(*e)); h = larg / 2; la and disco(A, 'la' + k, c, e, [(-h * .72, R * .55), (-h, R * .76), (-h * .62, R * .95), (0, R * 1.02), (h * .62, R * .95), (h, R * .76), (h * .72, R * .55)], bicos * 4, par, .16, bicos)
    for s in ((1, -1) if dupla else (1,)):
        f = e * s; q = c + f * h * .8
        if fundo: disco(A, 'disco' + k, q, f, [(0, R * face), (larg * .22, R * face * .99), (larg * .30, R * face * .90), (larg * .26, R * face * .66), (larg * .10, R * face * .60)], n, par); disco(A, 'raio' + k, q, f, [(larg * .09, R * face * .64), (larg * .15, R * face * .30), (larg * .16, .3)], n, par)
        else: disco(A, 'disco' + k, q, f, [(0, R * face), (larg * .16, R * face * .97), (larg * .20, R * face * .84), (larg * .12, R * face * .50), (larg * .12, .3)], n, par)
        disco(A, 'eixo' + k, q, f, [(larg * .08, R * .26), (larg * .20, R * .25), (larg * .24, R * .15), (larg * .30 + R * .22 * pino, R * .15), (larg * .34 + R * .24 * pino, R * .11), (larg * .34 + R * .24 * pino, .2)], 10, par)
def volta_(A, tag, c, R, nml, meia, h0=0., g0=0, g1=360, alto=4., par=False, n=30, ponta=False, m=4):
    """Faixa de la em volta de uma bola: plano de normal nml, deslocado h0 do centro; g0..g1 = arco em graus (0 = lado da frente); alto = quanto ela sobressai; ponta afina os fins."""
    c = V(*c); d = uni(V(*nml)); f = V(0, 0, 1) - d * d[2]; f = uni(f if np.linalg.norm(f) > .05 else V(0, -1, 0) - d * -d[1]); s = np.cross(d, f); G = []; k = np.linspace(-1, 1, m + 1)
    for i, g in enumerate(np.radians(np.linspace(g0, g1, n + 1))):
        o = f * np.cos(g) + s * np.sin(g); t = i / n; w = meia * (min(1, (4 * t * (1 - t)) ** .6 + .02) if ponta else 1); a = np.arcsin(np.clip(h0 / R, -1, 1)); q = [a + x * w / R for x in k]; G.append([c + (d * np.sin(x) + o * np.cos(x)) * (R + alto * (1 - .9 * (abs(y) > .99) * 1.0 - (abs(y) > .99) * .5)) for x, y in zip(q, k)])
    G = np.array(G); mid = G[n // 2, m // 2]; q = G * [1, -1, 1]; nn = np.cross(q[n // 2 + 1, m // 2] - q[n // 2, m // 2], q[n // 2, m // 2 + 1] - q[n // 2, m // 2]); A.em(tag); A.grade(G if nn @ ((mid - c) * [1, -1, 1]) > 0 else G[:, ::-1], par)
def tres(A, tag, C0, R, P, meia, alto=5., arco=None, ponta=False, n=30):
    """Faixa que passa por tres pontos P = (a, Y[, z]) da bola; arco = quantos graus ela segue antes do primeiro e depois do ultimo (None = volta inteira)."""
    c = V(*C0); Q = [uni(V(q[0], q[1], q[2] if len(q) > 2 else c[2] + np.sqrt(max(0, R * R - q[0] ** 2 - (q[1] - c[1]) ** 2))) - c) for q in P]; d = uni(np.cross(Q[1] - Q[0], Q[2] - Q[1])); d = d if d @ Q[1] >= 0 or arco is not None else -d; h = R * (d @ Q[1]); f = uni(V(0, 0, 1) - d * d[2]); s = np.cross(d, f); g = [np.degrees(np.arctan2(q @ s, q @ f)) for q in Q]
    if arco is None: volta_(A, tag, C0, R, d, meia, h, 0, 360, alto, False, n); return
    g[1] = g[0] + (g[1] - g[0]) % 360; g[2] = g[1] + (g[2] - g[1]) % 360; volta_(A, tag, C0, R, d, meia, h, g[0] - arco, g[2] + arco, alto, False, n, ponta)
def pelo(A, tag, c, giro, r, n, dente, sobe=70., r0=.55, fase=0., solto=.2, par=False, lados=4, abre=.13):
    """Andar de pelo numa volta so, inclinado: c = (Y, z) do meio da boca; giro = para onde as pontas olham (0 = para tras, 90 = para o chao); r = (meia largura, meia altura); dente(graus, 0 = em cima/atras)."""
    m = n * lados; w = np.linspace(0, 2 * np.pi, m + 1); g = abs(np.degrees((w + np.pi) % (2 * np.pi) - np.pi)); t = np.radians(giro); d = V(0, np.sin(t), -np.cos(t)); e = V(0, -np.cos(t), -np.sin(t)); q = np.sqrt(np.clip(1 - abs(((n * w + fase) / np.pi + 1) % 2 - 1), 0, 1)); L = np.array([dente(x) for x in g]) if callable(dente) else np.full(m + 1, float(dente)); L = L * q * (1 + solto * np.cos(3 * w)); G = []; o = V(0, *c)
    for s, k, l, a in ((-1, r0, 0, 0), (-.72, .5 + r0 * .5, 0, 0), (-.30, .96, 0, 0), (0, 1, .25, 0), (.0, 1.02, 1, 1), (.0, .86, .62, 0)): G.append(o + d * s * sobe + (d * (l * L)[:, None]) + (V(1, 0, 0) * (r[0] * np.sin(w))[:, None] + e * (r[1] * np.cos(w))[:, None]) * (k + a * abre * (q - .3))[:, None])
    A.em(tag); A.grade(np.array(G), par)
def manto(A, tag, R, n, dente, solto=.2, fase=0., vira=.05, par=False, lados=4, cai=0., base=None):
    """Casaco de mechas numa volta so, em torno do eixo z: R = [(Y, z, meia largura, meia altura)] da frente para tras; n bicos; dente = comprimento (numero ou funcao dos graus, 0 = em cima); cai = quanto a ponta desce; base(graus) recua a beira."""
    c = n * lados; w = np.linspace(0, 2 * np.pi, c + 1); g = abs(np.degrees((w + np.pi) % (2 * np.pi) - np.pi)); f = lambda x: np.array([x(q) for q in g]) if callable(x) else np.full(len(g), float(x if x is not None else 0)); q = tri(n * w + fase) ** 1.15; d = f(dente) * q * (1 + solto * np.cos(3 * w)); b = f(base); m = len(R); G = []
    for i, (Y, z, ra, rY) in enumerate([*R, (R[-1][0], R[-1][1] + 4, R[-1][2] * .82, R[-1][3] * .82)]):
        k = min(i / (m - 1), 1) ** 2; h = 1 + vira * (q - .4) * k; G.append(np.stack([ra * h * np.sin(w), Y - rY * h * np.cos(w) + cai * q * k * (abs(np.sin(w)) + .3), z - (d * (.55 if i == m else 1) + b) * k], 1))
    A.em(tag); A.grade(np.array(G), par)
def fita(A, tag, L, r, par=True, n=6, chato=.55, liso=4):
    """Fita de la: cheia no meio, ponta viva; r = meia largura (ou lista)."""
    r = r if hasattr(r, '__len__') else [r * .7, r, r * .95, r * .6, .3]; C = curva(L, liso); q = I(np.linspace(0, 1, len(C)), np.linspace(0, 1, len(r)), r); X = C[:, :3]; t = UN(np.gradient(X, axis=0)); u = UN(np.cross(t, (.31, .2, .93))); v = np.cross(t, u); w = np.linspace(0, 2 * np.pi, n + 1); A.em(tag); A.grade(X[:, None] + (np.cos(w)[None, :, None] * u[:, None] + np.sin(w)[None, :, None] * v[:, None] * chato) * q[:, None, None], par)
