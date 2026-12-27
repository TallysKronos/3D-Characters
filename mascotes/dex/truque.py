"""Kit da familia do Tramburgo (1017 a 1020): capa em casca com avesso, petala de laco e de cata-vento, rabanete, borla e guizo. a = lado, Y para baixo, z para a frente."""
from goma import *
def casca_(A, tag, F, fora, esp=5., barra=8., par=False):
    """Pano de duas faces a partir de uma grade F[linha da gola a barra][coluna]; fora = ponto dentro do corpo, para saber qual face olha para fora. Na pintura t.v < .5 e a face de fora e t.v > .5 o avesso."""
    F = np.array(F, float); g = lambda F: np.cross(np.gradient(F, axis=1), np.gradient(F, axis=0)); gn = g(F)
    if ((F - V(*fora)) * gn).sum() < 0: F = F[:, ::-1]; gn = g(F)
    gn /= np.linalg.norm(gn, axis=2)[..., None] + 1e-9; v = np.linspace(0, 1, len(F)); h = I(v, (0, .85, .95, 1), (esp, esp, barra, barra * .6))[:, None, None]; G = np.concatenate([F + gn * h / 2, F[-1:] + (F[-1:] - F[-2:-1]) * .06, (F - gn * h / 2)[::-1]])
    if par: e = abs(F[0, :, 0]) < 1; G[:, e, 0] = 0                     # emenda do meio das costas fechada
    A.em(tag); A.grade(G, par); return F
def entre(C, n):
    """n + 1 pontos por igual na curva lisa que passa por C."""
    C = curva(C, 8); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; q = np.linspace(0, s[-1], n + 1); return np.stack([I(q, s, C[:, i]) for i in range(3)], 1)
def pano2(topo, base, nu, nv, onda=0., fr=3, copa=0., nml=(0, 0, 1), fase=0.):
    """Grade entre duas curvas; onda = fundura das dobras na barra (largas e macias); copa = barriga no meio, na direcao nml."""
    T, B, N = entre(topo, nu), entre(base, nu), uni(V(*nml)); u = np.linspace(0, 1, nu + 1); w = np.sin(2 * np.pi * (fr * u + fase)) * np.sin(np.pi * u) ** .4; return np.array([T * (1 - s) + B * s + N * (onda * s ** 1.3 * w + copa * np.sin(np.pi * s))[:, None] for s in np.linspace(0, 1, nv + 1)])
def petala(A, tag, c, p, w, e=5., olha=(0, 0, 1), par=False, raiz=.28, n=10, cai=0.):
    """Petala gorda que abre e termina quase reta; c = no, p = ponta, w = meia largura."""
    c, p, o = V(*c), V(*p), uni(V(*olha)); tronco(A, tag, [(*(c + (p - c) * q + o * cai * np.sin(np.pi * q)), w * k, e * h) for q, k, h in ((0, raiz, .9), (.3, .56, 1.1), (.62, .86, 1.1), (.88, 1., 1.), (.98, .90, .8), (1.02, .55, .4), (1.03, .03, .1))], n, par, 1, tuple(o))
def catavento(A, tag, c, R, w, olha, n=4, fase=20., gira=26.):
    """Cata-vento: pas curvas em volta do miolo dourado. Pecas: tag e tag+'n'."""
    c, o = V(*c), uni(V(*olha)); x = uni(np.cross((0, 1., 0), o)); y = V(0, -1, 0); y = uni(y - o * (y @ o)); f = lambda g, r: c + (x * np.sin(np.radians(g)) + y * np.cos(np.radians(g))) * r
    for i in range(n): g = fase + 360 * i / n; tronco(A, tag, [(*f(g - gira * max(0, 1 - q) ** 1.5 * .5 + gira * q * q * .8, R * q), w * k, w * .20) for q, k in ((.08, .30), (.35, .62), (.65, .92), (.88, .98), (.98, .60), (1.02, .05))], 8, False, 1, tuple(o))
    bola_(A, tag + 'n', c + o * w * .15, w * .44, False, 10)
def rabanete(A, c, r, folhas_, tag='rab', w=.42):
    """Rabanete com folhas gordas: folhas_ = [ponta]."""
    c = V(*c); torno(A, tag, c, [(-r * .92, r * .12), (-r * .86, r * .5), (-r * .55, r * .86), (0, r), (r * .5, r * .84), (r * .82, r * .48), (r * .98, r * .1), (r * 1.02, .3)], BX, 14)
    for q in folhas_: b = c + V(0, -r * .82, 0); q = V(*q); L = np.linalg.norm(q - b); tronco(A, tag + 'f', [(*(b + (q - b) * s), L * w * k, L * .07) for s, k in ((0, .16), (.3, .28), (.55, .72), (.8, .84), (.97, .42), (1.02, .04))], 8, False, 2, (0, .15, 1))
def riso(A, tag, c, r, topo, baixo, solta=2.4, n=20):
    """Boca da barriga: folha colada no elipsoide c, r. topo e baixo = [(a, Y)] do meio ao canto. Na pintura t.u corre de canto a canto e t.v do labio de cima (0) ao de baixo (1)."""
    T, B = np.array(topo, float), np.array(baixo, float); w = min(T[-1, 0], B[-1, 0]); G = []
    for s in (0, .16, .32, .465, .535, .68, .84, 1.):
        L = []
        for a in w * np.sin(np.linspace(-1, 1, n + 1) * np.pi / 2): q = curva([(*p_, 0, 0) for p_ in T], 6), curva([(*p_, 0, 0) for p_ in B], 6); Y = I(abs(a), q[0][:, 0], q[0][:, 1]) * (1 - s) + I(abs(a), q[1][:, 0], q[1][:, 1]) * s; L.append((a, Y, c[2] + solta * (1 + 2.2 * (a / w) ** 2) + r[2] * np.sqrt(max(.02, 1 - (a / r[0]) ** 2 - ((Y - c[1]) / r[1]) ** 2))))
        G.append(L)
    A.em(tag); A.grade(np.array(G), False)
def borla_(A, tag, c, h, r, par=True):
    """Borla em sino: cabeca estreita, barra larga."""
    torno(A, tag, c, [(0, .3), (h * .02, r * .34), (h * .22, r * .46), (h * .60, r * .80), (h * .94, r), (h, r * .90), (h, .3)], BX, 10, par)
def guizo(A, tag, c, r, par=True): torno(A, tag, c, [(-r * 1.1, .3), (-r * 1.0, r * .45), (-r * .5, r * .78), (r * .3, r * 1.), (r * .8, r * .96), (r * 1.0, r * .70), (r * 1.02, .3)], BX, 12, par)
def cordao(A, tag, L, r, par=True): A.em(tag); A.tubo(L, [r, r], 6, par, 3)
