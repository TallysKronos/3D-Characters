"""Kit da familia dos bois-celeiro (977 a 980): saiote de palha com beira em pontas, telhado em camadas, cesto de vime, chifre, casco fendido, laco e borla. a = lado, Y para baixo, z para a frente."""
from bolor import *
_pena = lam
def lam(A, tag, L, centro, par=True, n=7, liso=2):
    """Mecha de palha: a raiz ja nasce larga, para uma emendar na outra e so a ponta ficar solta."""
    k = max(q[3] for q in L); L = [(*L[0][:3], max(L[0][3], .86 * k), L[0][4]), *L[1:]] if tag not in ('tufo', 'laco') and not tag.startswith(('laco', 'fita')) else L; _pena(A, tag, L, centro, par, n, liso)
def tri(q): return (1 + np.cos(q)) / 2
def aba(A, tag, F, n=5, dente=16, curva_=.30, m=4):
    """Aba de palha sobre a testa: F = [(meia largura, Y, z)] da nuca a beira; os lados caem e recuam."""
    x = np.linspace(-1, 1, n * 4 + 1); t = tri(np.pi * n * x); f = lambda W, Y, z, k=0., d=0.: np.stack([W * x * (1 - .04 * k * (1 - t)), Y + W * curva_ * x * x + d + dente * t * k, z - W * .55 * x * x * (1 - .0 * x)], 1); G = [f(*q, k) for q, k in zip(F, np.linspace(0, 1, len(F)) ** 3)]; aberta(A, tag, G, lambda q: V(0, -1, .6)); aberta(A, 'forro', [f(*F[-1], 1.), f(*F[-1], 1., 3) - [0, 0, 3], f(*F[-1], .6, 6) - [0, 0, 14], f(F[-2][0], F[-2][1] + 24, F[-2][2])], lambda q: V(0, 1, 0))
def franja_(A, topo, base, r, par=True, tag='borla', n=8):
    """Borla em sino, com a barra reta."""
    a, b = V(*topo), V(*base); d, u, v = eixos_(b - a); L = np.linalg.norm(b - a); w = np.linspace(0, 2 * np.pi, n + 1); A.em(tag); A.grade(np.array([a + d * L * s + (np.cos(w)[:, None] * u + np.sin(w)[:, None] * v) * r * k for s, k in ((0, .34), (.22, .62), (.6, .84), (.97, 1.04), (1., .9), (1.01, .01))]), par)
def saiote(A, tag, R, n, dente, par=True, lados=2, base=None, ini=None, dobra=3., fase=0., solto=.16, forma=2, vira=.035):
    """Volta de palha: R = [(a, Y, z, ra, rz)] de cima para baixo; n pontas; dente = comprimento (numero ou funcao dos graus, 0 = frente, + = lado esquerdo do bicho); base(graus) desce a beira; ini = graus onde comeca (aberta na frente, espelhada)."""
    c = n * lados; w = np.linspace(0, 2 * np.pi, c + 1) if ini is None else np.linspace(np.radians(ini), np.pi, c // 2 + 1); g = np.degrees((w + np.pi) % (2 * np.pi) - np.pi); f = lambda x: np.array([x(q) for q in g]) if callable(x) else np.full(len(g), float(x if x is not None else 0))
    q = tri(n * w + fase); d = f(dente) * q * (1 + solto * np.cos(3 * w) - solto * .8 * np.cos(5 * w)); b = f(base); R = [tuple(r) for r in R]; m = len(R); G = []
    for i, (a, Y, z, ra, rz) in enumerate(R + [(R[-1][0], R[-1][1] + dobra, R[-1][2], R[-1][3] * .80, R[-1][4] * .80)]):
        k = min(i / (m - 1), 1) ** forma; Y = Y - (d * .55 if i == m else 0); h = 1 + vira * (q - .5) * k; G.append(np.stack([a + ra * h * np.sin(w), Y + (d + b) * k, z + rz * h * np.cos(w)], 1))
    A.em(tag)
    if ini is None: A.grade(np.array(G), par)
    else: aberta(A, tag, G, lambda p: V(p[0], 0, p[2]), True)
def telhado(A, tag, c, topo, r, Y, pende=0., n=16, dente=5., frente=None, solta=1.):
    """Camada de telhado: c = (z do meio), topo = (Y, ra, rz) de onde nasce, r = (ra, rz) da beira, Y da beira; pende = quanto a beira desce por medida para tras; frente(graus) desce a beira."""
    m = n * 2; w = np.linspace(0, 2 * np.pi, m + 1); w2 = np.linspace(0, 2 * np.pi - .003, m + 1); gr = lambda w: np.degrees((w + np.pi) % (2 * np.pi) - np.pi); Y0, a0, z0 = topo; p0, p1 = pende if hasattr(pende, '__len__') else (0, pende); zc, zt = c if hasattr(c, '__len__') else (c, c)
    def pt(s, w, dy=0., k=1.):
        ra, rz = a0 + (r[0] - a0) * s, z0 + (r[1] - z0) * s; z = zt + (zc - zt) * s + rz * k * np.cos(w); y = Y0 + (Y - Y0) * s ** 1.08 - (p0 * (1 - s) + p1 * s) * (rz * np.cos(w)) + dy + dente * s ** 6 * tri(n * w)
        return np.stack([ra * k * np.sin(w), y + (np.array([frente(q) for q in gr(w)]) * s ** 3 if frente else 0), z], 1)
    A.em(tag); A.grade(np.array([pt(s, w) for s in (0, .35, .70, 1)] + [pt(1, w, 7, .985)]), False); aberta(A, 'forro', [pt(1, w2, 7, .985), pt(1, w2, 2, .80), pt(.7, w2, 6, .6)], lambda q: V(0, 1, 0))
def casco(A, tag, a, z, Y0, Y1, r, n=12):
    """Casco em sino com fenda na frente."""
    w = np.linspace(-np.pi, np.pi, n + 1); f = 1 - .16 * np.exp(-(w / .3) ** 2); A.em(tag); A.grade(np.array([np.stack([a + r * k * f * np.sin(w), np.full(n + 1, Y0 + (Y1 - Y0) * s), z + r * k * f * np.cos(w) * 1.04 + 2], 1) for s, k in ((0, .72), (.35, .90), (.86, 1.), (1, .97), (1, .01))]))
def chifre(A, L, n=8, tag='chifre', liso=4): C = curva([q[:3] for q in L], liso); A.em(tag); A.tubo(C, I(np.linspace(0, 1, len(C)), np.linspace(0, 1, len(L)), [q[3] for q in L]), n, True, 0)
def perna(A, k, a, z, Y0, Y1, r, H, n=7, dente=24, abre=1.24, da=0, dz=0):
    """Perna de palha: coluna de pele e uma saia por osso; H = alturas em que cada saia comeca; da, dz = quanto o alto da perna se desloca."""
    r = r * 1.0; m = len(H); e = lambda Y: (a + da * (1 - (Y - Y0) / (Y1 - Y0)), z + dz * (1 - (Y - Y0) / (Y1 - Y0))); q = np.linspace(Y0, Y1, 4); A.g('corpo', 'perna' + k, [(*e(Y)[:1], Y, e(Y)[1], r * .80, r * .80) for Y in q], 10, ponta=.4)
    for i, y in enumerate(H):
        y1 = H[i + 1] + 6 if i + 1 < m else Y1; (a0, z0), (a1, z1) = e(y), e(y1); s = 1 + .02 * (m - 1 - i); saiote(A, f'p{k}{i + 1}', ([(a0, y - r * .42, z0, r * .30, r * .30)] if i == 0 else []) + [(a0, y, z0, r * .76 * s, r * .76 * s), (a1, y1 - dente * .5, z1, r * abre * s, r * abre * s)], n, dente * (1.25 if i == 0 else 1), solto=.30)
def laco(A, tag, c, s, olha=(0, 0, 1), par=True, abre=1., cai=1., nos=True):
    """Laco: no, duas alcas que alargam e duas pontas; s = meia largura; olha = para onde aponta."""
    c = V(*c); o = uni(V(*olha)); x = uni(np.cross((0, 1., 0), o)); y = V(0, 1, 0); ce = c - o * 40; q = lambda i, j, k=0.: c + x * i * s + y * j * s + o * k * s
    for e in (-1, 1):
        lam(A, tag, [(*q(e * .05, 0), s * .10, s * .10), (*q(e * .5 * abre, -.16, .14), s * .30, s * .17), (*q(e * abre, -.10, .04), s * .42, s * .13), (*q(e * abre * 1.07, -.08), s * .34, s * .04)], ce, par, liso=1)
        lam(A, tag, [(*q(e * .05, .05), s * .10, s * .07), (*q(e * .30, .55 * cai, .06), s * .19, s * .08), (*q(e * .46, 1.05 * cai), s * .25, s * .06), (*q(e * .47, 1.10 * cai), s * .22, s * .02)], ce, par, liso=1)
    if nos: conta(A, c + o * s * .10, s * .21, par, tag + 'n')
def pendao(A, tag, c, L, r, par=True, dupla=False, dz=0.):
    """Borla pendurada: conta e franja; dupla = duas, uma embaixo da outra."""
    a, Y, z = c
    if dupla: conta(A, c, r * .55, par, tag); franja_(A, (a, Y + r * .4, z), (a, Y + L * .46, z), r * .92, par, tag); conta(A, (a, Y + L * .60, z), r * .5, par, tag + 'o'); franja_(A, (a, Y + L * .60, z), (a, Y + L, z), r, par, tag)
    else: conta(A, c, r * .55, par, tag); franja_(A, (a, Y + r * .4, z), (a, Y + L, z + dz), r, par, tag)
def cesto(A, c, r, tag='cesto', n=20):
    """Fundo escuro do celeiro: ovo fechado; a pintura poe os graos."""
    w = np.linspace(0, 2 * np.pi, n + 1); c = V(*c); A.em(tag); A.grade(np.array([np.stack([c[0] + r[0] * np.sin(p) * np.sin(w), np.full(n + 1, c[1] - r[1] * np.cos(p)), c[2] + r[2] * np.sin(p) * np.cos(w)], 1) for p in np.radians((25, 48, 70, 92, 114, 136, 158, 179))]), False)
def vime(A, c, r, ZS, esp, trilho=(), deita=0., n=6, tag='vime', p0=48):
    """Arcos de vime em volta do cesto: ZS = angulos em volta (graus, 0 = frente) do alto de cada arco; trilho = alturas (graus do polo) das voltas deitadas."""
    c = V(*c); q = lambda p, t: tuple(c + V(r[0] * np.sin(p) * np.sin(t), -r[1] * np.cos(p), r[2] * np.sin(p) * np.cos(t)))
    for t in ZS: A.em(tag); A.tubo([q(np.radians(p), np.radians(t - deita * np.sin(np.radians(t)) * (p - p0) / 100)) for p in np.linspace(p0, 172, 8)], [esp, esp], n, abs(t - 180) > 1, 0)
    for p in trilho: corda(A, tag + 'a', [q(np.radians(p), t) for t in np.linspace(0, 2 * np.pi, 21)[:-1]], esp * .85, False, 5, 1, True)

def lamina(A, tag, S, alto=24.):
    """Chifre em lamina: S = [(ponto de dentro, ponto de fora)] da base a ponta; corte em losango, com quina no meio das duas faces."""
    I_, O_ = (np.array([q[i] for q in S], float) for i in (0, 1)); M = I_ * .46 + O_ * .54; w = np.linalg.norm(O_ - I_, axis=1); N = uni(np.cross(np.gradient(M, axis=0), O_ - I_) + 1e-9); N = N * np.where(N[:, 2:] < 0, -1, 1); h = (np.minimum(alto, w * .42))[:, None]; A.em(tag); A.grade(np.stack([O_, M + N * h, I_, M - N * h, O_], 1))
