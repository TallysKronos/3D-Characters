"""Kit da familia do Magnolito (1037 a 1040), fauna do planeta Rosalua: pedra facetada de verdade (poliedro convexo de faces planas), diapasao de ouro chanfrado, anel de menta e punho de tres dedos. a = lado, Y para baixo, z para a frente. Medidas em pontos da prancha (1536 x 1024)."""
from orvalho import *
def direcoes(n, seme=0, sim=False):
    """n direcoes bem espalhadas; sim = simetricas em a (metade espelhada)."""
    r = np.random.default_rng(seme); k = n // 2 if sim else n; P = r.normal(size=(k, 3)); P /= np.linalg.norm(P, axis=1)[:, None]
    for i in range(160):
        Q = np.concatenate([P, P * [-1, 1, 1]]) if sim else P; d = P[:, None] - Q[None]; L = np.linalg.norm(d, axis=2); F = (d / (L ** 3 + .012)[..., None]).sum(1); P = P + F * .9 / n * (1 - i / 160); P /= np.linalg.norm(P, axis=1)[:, None]
    if sim: P[:, 0] = np.where(abs(P[:, 0]) < .16, 0, abs(P[:, 0]))      # quina no plano do meio vira face inteira
    return np.unique(np.round(np.concatenate([P, P * [-1, 1, 1]]) if sim else P, 6) + 0., axis=0)
def _faces(N, D, minimo):
    """Poliedro n.x <= d: devolve [(indice do plano, pontos)]; plano de face miuda demais sai e a vizinha cresce."""
    vivo = list(range(len(N)))
    while True:
        F = []
        for i in vivo:
            n = N[i]; u = uni(np.cross(n, (0, 1., .01) if abs(n[1]) < .9 else (1., 0, .01))); v = np.cross(n, u); P = [n * D[i] + (u * a + v * b) * 4e3 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            for j in vivo:
                if j == i or not P: continue
                s = [N[j] @ p - D[j] for p in P]; Q = []
                for k in range(len(P)):
                    a, b = s[k - 1], s[k]
                    if (a <= 1e-7) != (b <= 1e-7): Q.append(P[k - 1] + (P[k] - P[k - 1]) * a / (a - b))
                    if b <= 1e-7: Q.append(P[k])
                P = Q
            P = [p for k, p in enumerate(P) if np.linalg.norm(p - P[k - 1]) > 1e-3]
            ar = .5 * np.linalg.norm(sum((np.cross(P[k] - P[0], P[k + 1] - P[0]) for k in range(1, len(P) - 1)), np.zeros(3))) if len(P) > 2 else 0; F.append((i, P, ar))
        m = np.median([a for *_, a in F if a > 0]); fora = [i for i, _, a in F if a < m * minimo]
        if not fora: return [(i, np.array(P)) for i, P, _ in F]
        vivo = [i for i in vivo if i not in fora[:max(1, len(fora) // 2)]]
class Pedra:
    """Poliedro guardado em pontos do desenho: f = [(indice, pontos)], N e D = planos; z(a, Y) = profundidade da frente e normal ali."""
    def __init__(s, N, D, F, fixos): s.N, s.D, s.F, s.fixos = N, D, F, fixos
    def z(s, a, Y): q = [((s.D[i] - s.N[i][0] * a - s.N[i][1] * Y) / s.N[i][2], i) for i, _ in s.F if s.N[i][2] > .05]; z, i = min(q); return z, s.N[i]
def pedra(A, tag, S, n=24, seme=0, par=True, planos=(), sim=None, justo=.965, minimo=.16, pula=(), gira=None):
    """S = [(centro, raios)] de elipsoides cuja casca a pedra envolve; planos = [(normal, ponto)] de cortes escolhidos (os primeiros indices). pula = cortes que ficam sem face. gira(p) = leva o ponto do desenho para o repouso."""
    C, R = np.array([q[0] for q in S], float), np.array([(q[1],) * 3 if np.isscalar(q[1]) else q[1] for q in S], float); caixa = ((C + R).max(0) - (C - R).min(0)) / 2; sim = (not par) if sim is None else sim
    U_ = direcoes(n, seme, sim) / caixa; U_ /= np.linalg.norm(U_, axis=1)[:, None]; h = lambda n_: max(C[i] @ n_ + np.linalg.norm(R[i] * n_) for i in range(len(C))); m = C.mean(0); N, D = [], []
    for q, p in planos: q = uni(V(*q)); N.append(q); D.append(q @ V(*p))
    for q in U_:
        if any(q @ k > .955 for k in N[:len(planos)]): continue
        N.append(q); D.append(m @ q + (h(q) - m @ q) * justo)
    F = _faces(np.array(N), np.array(D), minimo); P = Pedra(np.array(N), np.array(D), F, len(planos)); A.R = getattr(A, 'R', []); L = []
    for i, Q in F:
        if i in pula: continue
        if gira: Q = np.array([gira(p) for p in Q])
        X = Q * [1, -1, 1] * A.U + [0, A.chao * A.U, 0]; f = np.cross(X[1] - X[0], X[2] - X[0]); nn = N[i] * [1, -1, 1]; nn = nn if not gira else (gira(N[i] * 100) - gira(N[i] * 0)) / 100 * [1, -1, 1]
        if f @ nn < 0: X = X[::-1]
        L.append((i, X, uni(nn))); A.solta(X, np.array([(0, k, k + 1) for k in range(1, len(X) - 1)]), par)
    A.R.append((tag, L, par)); return P
def bloco(A, tag, c, r, ch=.28, par=True, eixo=None, topo=1., seme=0):
    """Tijolo de quinas chanfradas: r = meias medidas; topo < 1 estreita a parte de cima (forma de casco); eixo = matriz 3 x 3 opcional."""
    E = np.eye(3) if eixo is None else np.array(eixo); c = V(*c); r = V(*r); k = min(r) * ch; P = []
    for i in range(3):
        for s in (1, -1): d = np.zeros(3); d[i] = s; P.append((d, d * r))
    for i, j in ((0, 1), (0, 2), (1, 2)):
        for s in (1, -1):
            for t in (1, -1): d = np.zeros(3); d[i], d[j] = s, t; q = np.zeros(3); q[i], q[j] = s * (r[i] - k), t * r[j]; P.append((d, q))
    if topo < 1: P = [(((n[0], -(1 - topo) * r[0] / (2 * r[1]) * 1.0, 0) if abs(n[0]) == 1 and n[1] == n[2] == 0 else n), p) for n, p in P]
    pl = [(E @ V(*n), c + E @ V(*p)) for n, p in P]; return pedra(A, tag, [(c, float(np.linalg.norm(r)) * 1.2)], 0 or 4, seme, par, pl, False, 1.2, .01)
def barra(A, tag, L, N, ch=.30, par=False, mitra=False, liso=0):
    """Barra de ouro: L = [(a, Y, z, meia largura, meia grossura)], N = para onde a face larga olha. Na pintura int(t.u * 8): 0 = frente, 2 e 6 = lados, 4 = costas, impares = chanfros. mitra = a primeira ponta corta reta no plano a = 0."""
    C = curva(L, liso) if liso else np.array(L, float); X, r = C[:, :3], C[:, 3:]; t = UN(np.gradient(X, axis=0)); N = uni(V(*N)); G = []; lado = 1
    def anel(x, d, w, h, k=1., reto=False):
        n = uni(N - d * (N @ d)); s = np.cross(d, n)
        if reto: s, n = s - d * s[0] / d[0], n - d * n[0] / d[0]
        c = min(w, h) * ch; return np.array([x + (s * a + n * b) * k for a, b in ((-(w - c), h), (w - c, h), (w, h - c), (w, -(h - c)), (w - c, -h), (-(w - c), -h), (-w, -(h - c)), (-w, h - c), (-(w - c), h))])
    n = len(X); f = lambda i, k, e: anel(X[i] + t[i] * e, t[i], *r[i], k, mitra and i == 0); c0, c1 = min(r[0]) * ch, min(r[-1]) * ch
    G = ([f(0, .01, 0), f(0, 1, 0)] if mitra else [f(0, .01, -c0), f(0, .76, -c0), f(0, 1, 0)]) + [f(i, 1, 0) for i in range(1, n - 1)] + [f(n - 1, 1, 0), f(n - 1, .76, c1), f(n - 1, .01, c1)]; A.em(tag); A.grade(np.array(G), par)
def diapasao(A, tag, pt, c, R, W, abre, cabo, esp, n=18, gira=None):
    """Lua de ouro com cabo. pt(a, Y) = ponto no plano inclinado; c = (a, Y) do centro; R = raio do meio da barra; W = [(0 no fundo .. 1 na ponta, meia largura)]; abre = graus da ponta a partir do alto; cabo = [(Y, meia largura, meia grossura)]."""
    o = V(*pt(0, 0)); N = uni(np.cross(V(*pt(1, 0)) - o, V(*pt(0, 1)) - o)); N = N if N[2] > 0 else -N; g = np.linspace(-(180 - abre), 180 - abre, n + 1); gi = gira or (lambda p: p); L = []
    for x in g: s = abs(x) / (180 - abre); w = I(s, [q[0] for q in W], [q[1] for q in W]); k = np.radians(180 - x); L.append((*gi(V(*pt(c[0] + np.sin(k) * R, c[1] - np.cos(k) * R))), w, esp * (.86 + .14 * w / W[0][1])))
    Ng = gi(N * 100) - gi(N * 0); barra(A, tag, L, Ng); barra(A, tag + 'c', [(*gi(V(*pt(c[0], Y))), w, h) for Y, w, h in cabo], Ng)
def anel_m(A, tag, c, eixo, r, h, par=True, n=10): torno(A, tag, c, [(-h / 2, .3), (-h / 2, r * .90), (-h * .3, r), (h * .3, r), (h / 2, r * .90), (h / 2, .3)], eixo, n, par)
def punho(A, c, r, chao, tag='punho', ded='dedo', seme=3, n=20):
    """Punho enorme: no dos dedos em quilha, chao cortado e tres dedos em laje que acompanham a curva da frente. r = (meio lado, meio alto, meia fundura)."""
    a, Y, z = c; x, y, w = r; pedra(A, tag, [((a, Y - y * .06, z - w * .12), (x, y * .94, w * .88)), ((a, Y + y * .40, z - w * .10), (x * .92, y * .60, w * .84))], n, seme, True, [((0, 1, 0), (a, chao, z)), ((.30, -.66, .72), (a, Y - y * .30, z + w * .66)), ((-.30, -.66, .72), (a, Y - y * .30, z + w * .66)), ((.62, -.05, .72), (a + x * .72, Y, z + w * .52)), ((-.62, -.05, .72), (a - x * .72, Y, z + w * .52))])
    for i, k in enumerate((-1, 0, 1)):
        g = np.radians(17 * k); E = np.array([[np.cos(g), 0, np.sin(g)], [0, 1, .10], [-np.sin(g), 0, np.cos(g)]]); bloco(A, ded, (a + x * .59 * k, Y + y * (.38 if k else .33), z + w * (.57 if k else .66)), (x * .315, y * (.62 if k else .67), w * .30), .52, True, E, seme=i)
def atras(A, tags, a, Y):
    """z da pedra mais recuada em (a, Y): para deitar um fio por fora, nas costas."""
    x, y, _ = A.p(a, Y, 0); m = 0.
    for tag, L, par in A.R:
        if tag not in tags: continue
        lo, hi, dentro = -1e9, 1e9, True
        for _, X, n in L:
            d = np.asarray(X[0]) @ n - n[0] * x - n[1] * y
            if n[2] < -1e-6: lo = max(lo, d / n[2])
            elif n[2] > 1e-6: hi = min(hi, d / n[2])
            elif d < 0: dentro = False
        if dentro and lo < hi: m = min(m, lo)
    return m / A.U
def I2(x, P): return I(x, [q[0] for q in P], [q[1] for q in P])
