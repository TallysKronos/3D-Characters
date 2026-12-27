"""Kit da familia do Viscoleque (1013 a 1016): gelatina que estica. Tenda em campo de altura presa em duas hastes, pano em pregas que se enrolam na barra, leque de goma, lingua e base de poca. a = lado, Y para baixo, z para a frente."""
from mare import *
from manta import asa
def lingua(A, tag, L, n=14, liso=3, cima=(0, -1, 0)): return tronco(A, tag, [(*q[:3], q[3] * 1.04, q[4] * 1.1) for q in L], n, False, liso, cima)      # L = (a, Y, z, meia largura, meia grossura)
def poca_(A, tag, c, rx, rz, h, n=20, par=False):
    """Poca de fundo chato: beira gorda e alto arredondado; c = (a, Y do chao, z)."""
    w = np.linspace(0, 2 * np.pi, n + 1); c = V(*c); A.em(tag); A.grade(np.array([np.stack([c[0] + rx * r * np.sin(w), np.full(n + 1, c[1] - h * y), c[2] + rz * r * np.cos(w)], 1) for r, y in ((.004, 1), (.35, .99), (.66, .90), (.88, .68), (.98, .40), (1., .20), (.94, 0), (.004, 0))]), par)
def tenda(A, tag, C, borda, alto, picos=(), n=26, m=13, labio=13., S=None):
    """Pano de goma sobre o chao: C = (Y do chao, z do meio); borda(graus) = (a, z) da beira (0 = frente, 180 = costas, lado +a); alto(a, z) = altura; picos = [(a, z)] que ganham um vertice exato."""
    Y0, z0 = C; g = np.linspace(0, 180, n + 1); B = np.array([borda(x) for x in g]); B[0, 0] = B[-1, 0] = 0; s = np.array(S) if S is not None else np.linspace(0, 1, m + 1)[1:] ** .9; c = V(0, z0); X = c + (B - c)[None] * s[:, None, None]; H = np.array([[alto(*q) for q in r] for r in X])
    for q in picos: i, j = np.unravel_index(np.argmin(np.linalg.norm(X - V(*q), axis=2)), H.shape); X[i, j] = q; H[i, j] = alto(*q)
    f = np.clip((1 - s) / .14, 0, 1); H = np.maximum(H, labio) * f[:, None] + labio * (1 - f)[:, None]; H[-1] = labio * .75; X[-1] = c + (B - c) * .985; q = lambda x, h: np.stack([x[:, 0], Y0 - h, x[:, 1]], 1); G = [q(c + (B - c) * .004, np.full(n + 1, alto(0, z0)))] + [q(x, h) for x, h in zip(X, H)] + [q(c + (B - c), np.full(n + 1, labio * .35)), q(c + (B - c) * .97, np.zeros(n + 1)), q(c + (B - c) * .004, np.zeros(n + 1))]
    A.em(tag); A.grade(np.array(G), True)
def pano_(A, tag, topo, base, nml, fr, amp, dobra=.5, fase=0., nu=48, nv=7, esp=5., barra=8., sai=0., p=1.4, onda=13., u01=(0., 1.)):
    """Pano em pregas entre duas curvas: topo e base = pontos (a, Y, z); nml = para onde o pano olha; fr = quantas pregas; amp = fundura na barra; dobra > .4 faz a prega se fechar em omega; barra = grossura da beira."""
    T, B = curva(topo, 8), curva(base, 8); at = lambda C, u: np.stack([I(u, np.linspace(0, 1, len(C)), C[:, i]) for i in range(3)], -1); u = np.linspace(*u01, nu + 1); v = np.linspace(0, 1, nv + 1); N = uni(V(*nml)); T, B = at(T, u), at(B, u); d = uni(T[-1] - T[0]); d[1] = 0; d = uni(d); L = np.linalg.norm(T[-1] - T[0]); w = 2 * np.pi * (fr * u + fase); F, V_ = [], []
    for s in v: k = s ** p; e = np.sin(np.pi * np.clip(u * 1.0, 0, 1)) ** .35; F.append(T * (1 - s) + B * s + N * (amp * k * np.sin(w) * e)[:, None] - d * (amp * dobra * k * np.sin(2 * w) * e)[:, None] + N * sai * s * s + np.outer(np.sin(w) * onda * k, (0, 1, 0))); V_.append(s)
    F = np.array(F); gn = np.cross(np.gradient(F, axis=1), np.gradient(F, axis=0)); gn /= np.linalg.norm(gn, axis=2)[..., None] + 1e-9; gn *= np.sign((gn @ N).mean()) or 1; h = I(v, (0, .8, .93, 1), (esp * .6, esp, barra, barra * .55))[:, None, None]; G = np.concatenate([F + gn * h / 2, F[-1:] + (F[-1:] - F[-2:-1]) * .06, (F - gn * h / 2)[::-1]]); A.em(tag); A.grade(G, False)
    return F
def leque_(A, k, c, eixo, g0, g1, R, r=.47, lobos=7, onda=.05, prega=5., vara=4.2, alto=1., cada=3, nv=4):
    """Leque de goma: c = no; eixo = direcao, no chao, do lado +a do leque; g0..g1 = graus de abertura (0 = eixo, 90 = para cima). Pecas: folha+k, vara+k, guia+k, bola+k. Devolve f(graus, raio) = ponto."""
    c = V(*c); h = uni(V(*eixo)); u = V(0, -1, 0) * alto; N = uni(np.cross(h, (0, 1., 0))); N = N if N[2] > 0 else -N; f = lambda g, q, e=0.: c + (h * np.cos(np.radians(g)) + u * np.sin(np.radians(g))) * q + N * e; n = lobos * cada; G = np.linspace(g0, g1, n + 1); L = []
    for v in np.linspace(0, 1, nv + 1): L.append([f(g, R * (r + (1 - r) * v) * (1 + onda * v * (abs(np.sin(np.pi * i / cada)) * 1.6 - .5)), prega * np.cos(np.pi * i / cada * 1.) * (.4 + .6 * v) + 7) for i, g in enumerate(G)])
    L = np.array(L); fr, tr = L + N * 2.6, L - N * 2.6; P = np.concatenate([fr, L[-1:] + (L[-1:] - L[-2:-1]) * .10, tr[::-1]]); A.em('folha' + k); A.grade(P, False)
    for g in np.linspace(g0, g1, lobos + 2)[1:-1]: A.em('vara' + k); A.tubo([f(g, R * .02, 2), f(g, R * (r + .06), 5)], [vara * .7, vara], 5, False, 0)
    for i, g in enumerate((g0, g1)):
        e = -1 if i == 0 else 1; A.em('guia' + k); A.tubo([f(g, 0, 3), f(g + e * 3, R * .5, 7), f(g, R * .97, 7)], [vara, vara * 1.35, vara * 1.15], 6, False, 2)
        for q, rr in ((1.0, 11.5), (.93, 9.)): b = f(g + e * (0 if q == 1. else 4.), R * q, 10); ovo(A, 'bola' + k, b, rr, rr, rr, 9, 6)
    return f
def gotas_(A, tag, c, L, r, D, par=False):
    """Pingentes chatos que caem do no: D = [(graus)]."""
    for g in D: s, k = np.sin(np.radians(g)), np.cos(np.radians(g)); c_ = V(*c); A.em(tag); A.tubo([c_ + V(s, k, .12) * L * q for q in (0, .3, .75, 1.)], [r * .35, r * .75, r, r * .7], 6, par, 0)
def bolha(g, parte, nome, c, w, h, d, une=8, **k):
    """Elipsoide liso numa pele: meia largura, meia altura e meia fundura."""
    r = min(w, d); g(parte, nome, [(c[0], c[1] - .5, c[2], w, d), (c[0], c[1] + .5, c[2], w, d)], une, ponta=h / r, **k)
def laco_g(A, tag, c, s, olha=(0, 0, 1), D=((-62, 1., .27), (62, 1., .27), (-118, 1.02, .24), (128, .95, .24)), par=True, no=.20):
    """Laco macio: petalas gordas que saem do no. D = [(graus: 0 = cima, 90 = +a; comprimento; meia largura)]."""
    c = V(*c); o = uni(V(*olha)); x = uni(np.cross((0, 1., 0), o)); y = V(0, -1, 0)
    for t, L, w in D:
        d = x * np.sin(np.radians(t)) + y * np.cos(np.radians(t)); tronco(A, tag, [(*(c + d * s * L * q + o * s * z), s * w * k, s * w * k * .62) for q, z, k in ((.05, 0, .32), (.36, .10, .74), (.72, .10, 1.), (.93, .03, .72), (1., 0, .06))], 8, par, 2, tuple(o))
    ovo(A, tag + 'n', c + o * s * .10, s * no, s * no, s * no, 8, 6, par)
