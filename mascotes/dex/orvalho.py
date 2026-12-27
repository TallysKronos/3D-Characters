"""Kit da familia da Orvalatriz (1021 a 1024): gota pendurada, gota deitada no pano, perna de agulha, tenda por colunas, telhado de pagode com cantos erguidos, fio de contas e placa em folha. a = lado, Y para baixo, z para a frente."""
from truque import *
def pingente(A, tag, c, h, r, par=False, n=8): torno(A, tag, c, [(0, .3), (h * .16, r * .14), (h * .40, r * .46), (h * .62, r * .88), (h * .78, r), (h * .92, r * .72), (h, .3)], BX, n, par)
def deitada(A, tag, P, N, d, h, r, par=True, gordo=.42):
    """Gota colada no pano: P = meio da barriga, N = para fora, d = para onde ela escorre."""
    P, N = V(*P), uni(V(*N)); d = V(*d); d = uni(d - N * (d @ N)); tronco(A, tag, [(*(P + d * h * q + N * r * .34), r * k, r * k * gordo) for q, k in ((-.74, .02), (-.52, .14), (-.26, .46), (-.04, .90), (.10, 1.), (.22, .74), (.28, .05))], 8, par, 1, tuple(N))
def perna(A, k, quadril, joelho, tornozelo, ponta, r, R, par=True, arco=0., capa=0., n=7):
    """Perna de aranha: osso branco dobrado no joelho e agulha dourada. Pecas: osso+k, agulha+k e joelho+k (capa > 0)."""
    q, j, t, p_ = (V(*x) for x in (quadril, joelho, tornozelo, ponta)); u, w = uni(q - j), uni(t - j); d = min(np.linalg.norm(q - j), np.linalg.norm(t - j)) * .16
    A.em('osso' + k); A.tubo([q, j + u * d, j + (u + w) * d * .25, j + w * d, t], [r * 1.15, r * .95, r * 1.1, r * .95, r * 1.1], n, par, 0)
    e = p_ - t; L = np.linalg.norm(e); e = e / L; f = V(p_[0] - q[0], 0, p_[2] - q[2]); f = uni(f - e * (f @ e)); x = lambda s: t + e * L * s + f * arco * np.sin(np.pi * np.clip(s, 0, 1)); A.em('agulha' + k); A.tubo([x(s) for s in (-.045, -.04, .0, .05, .12, .4, .75, 1.)], [r * .5, R * .82, R * 1.04, R * .98, R * .72, R * .56, R * .30, .5], n, par, 0)
    if capa: b = uni(u + w); A.em('joelho' + k); A.tubo([j + w * capa * 1.5, j + w * capa * .7, j - b * capa * .12, j - b * capa * .9 + u * capa * .1], [r * 1.0, r * 1.5, r * 1.45, .4], n, par, 0)
class Tenda:
    """Pano por colunas: C = [[pontos do alto a barra]] da frente (a = 0 ou beira) para tras. nu = colunas entre duas nervuras; cai = quanto o pano afunda entre elas."""
    def __init__(s, C, nv=7, nu=3, cai=0., dentro=(0, 200, -40)):
        N = [entre(c, nv) if len(c) > 2 else np.array([V(*c[0]) + (V(*c[1]) - V(*c[0])) * t for t in np.linspace(0, 1, nv + 1)]) for c in C]; F = []; o = V(*dentro); v = np.linspace(0, 1, nv + 1)[:, None]
        for a, b in zip(N, N[1:]):
            for t in np.arange(nu) / nu: x = a * (1 - t) + b * t; F.append(x + uni_l(o - x) * cai * np.sin(np.pi * t) * v)
        s.F = np.stack(F + [N[-1]], 1); s.nu, s.o = nu, o; c = s.F[-1, :, 0] > 1; s.F[:, c, 0] = np.maximum(s.F[:, c, 0], 1.2)      # so a coluna do meio encosta no plano a = 0
    def em(s, c, v):
        """Ponto, normal para fora e descida na coluna c (em nervuras) e altura v (0..1)."""
        F = s.F; x, y = c * s.nu, v * (len(F) - 1); i, j = min(int(y), len(F) - 2), min(int(x), F.shape[1] - 2); p, q = y - i, x - j; P = (F[i, j] * (1 - q) + F[i, j + 1] * q) * (1 - p) + (F[i + 1, j] * (1 - q) + F[i + 1, j + 1] * q) * p; d = F[i + 1, j] - F[i, j]; n = uni(np.cross(F[i + 1, j + 1] - F[i + 1, j], d)); return P, n if n @ (P - s.o) > 0 else -n, uni(d)
    def barra(s, c0=0, c1=None): return s.F[-1, int(c0 * s.nu):None if c1 is None else int(c1 * s.nu) + 1]
    def nervura(s, c): return s.F[:, int(c * s.nu)]
def uni_l(q): return q / (np.linalg.norm(q, axis=-1, keepdims=True) + 1e-9)
def telhado(A, tag, y0, R, Y, sag, n=8, per=4, nv=6, r0=5., esp=4., curvo=1.9, rec=.90, z0=0., fr=1.05):
    """Telhado de pagode: R(graus) e Y(graus) = raio e altura do canto; entre os cantos a beira recua e desce sag. Devolve f(graus, s) = ponto da face de fora e a linha da beira."""
    def f(g, s):
        k = 1 - abs(np.sin(np.radians(g * n / 2))) ** fr; r = r0 + (R(g) * (rec + (1 - rec) * k) - r0) * s; y = Y(g) + sag * (1 - k); h = y0 + (y - y0) * (1 - (1 - s) ** curvo); return V(np.sin(np.radians(g)) * r, h - sag * .22 * k * np.sin(np.pi * s), z0 + np.cos(np.radians(g)) * r)
    G = np.linspace(0, 360, n * per + 1); F = np.array([[f(g, s) for g in G] for s in np.linspace(0, 1, nv + 1)]); casca_(A, tag, F, (0, y0 + 400, z0), esp, esp * 1.2); return f, np.array([f(g, 1) for g in np.linspace(0, 360, n * per * 1 + 1)])
def contas(A, tag, P, Q, cai, r, n=8, par=False, lado=4):
    """Fio de contas em barriga de P a Q: um tubo so que engorda em cada conta."""
    P, Q = V(*P), V(*Q); t = np.linspace(0, 1, n * 2 + 1); A.em(tag); A.tubo([P + (Q - P) * x + V(0, cai * 4 * x * (1 - x), 0) for x in t], [r * (.28 if i % 2 == 0 else 1.) for i in range(len(t))], lado, par, 0)
def placa(A, tag, L, w, fora, par=False, copa=.30, esp=4., nv=8, nu=6, forma=((0, .55), (.35, .95), (.55, 1.), (.78, .66), (.92, .28), (1., .02))):
    """Placa em folha que acompanha o corpo: L = caminho da raiz a ponta, w = meia largura, fora = eixo do corpo (a, z) para saber onde e fora; copa = quanto as beiras viram para dentro."""
    C = entre(L, nv); t = UN(np.gradient(C, axis=0)); F = []
    for i, (c, d) in enumerate(zip(C, t)):
        o = V(c[0] - fora[0], 0, c[2] - fora[1]); o = uni(o - d * (o @ d) + 1e-6); s = uni(np.cross(d, o)); k = w * I(i / nv, [q[0] for q in forma], [q[1] for q in forma]); F.append([c + s * k * x - o * copa * k * x * x for x in np.linspace(-1, 1, nu + 1)])
    casca_(A, tag, np.array(F), (fora[0], C[:, 1].mean(), fora[1]), esp, esp, par); return C
