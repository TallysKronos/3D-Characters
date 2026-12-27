"""Kit da familia do Trovocal (1029 a 1032): sapo que toca a si mesmo. Bola de gomos, bochecha em sanfona, corneta de petalas com aro, laco e mao de sapo. a = lado, Y para baixo, z para a frente."""
from truque import *
UPF = dict(frente=(0, 1, 0))
def melao(A, tag, c, r, e, gomos=9, vale=.05, m=9, par=True):
    """Bola de gomos: os vales correm de um polo ao outro do eixo e; r = (lado, alto, fundo). Na pintura t.u * gomos conta os gomos e t.v vai do polo de tras (0) ao de +e (1)."""
    c, r, e = V(*c), V(*r), uni(V(*e)); u = uni(np.cross(e, (0, 1., 0))); v = np.cross(e, u); w = np.linspace(0, 2 * np.pi, gomos * 3 + 1); k = 1 - vale * (np.cos(w * gomos) * .5 + .5); G = []
    for q in np.linspace(.05, np.pi - .05, m): s = np.sin(q); G.append(c + r * (-e * np.cos(q) + (np.cos(w)[:, None] * u + np.sin(w)[:, None] * v) * s * (1 - (1 - k) * min(1, s * 1.6))[:, None]))
    A.em(tag); A.grade(np.array(G), par)
def sanfona(A, tag, c, e, L, n=18, funda=.86, par=True):
    """Bochecha em fole: L = [(avanco, raio)] das cristas; entre duas cristas nasce um vale. O primeiro e o ultimo ponto fecham a peca."""
    P = [(L[0][0], .3), (L[0][0], L[0][1] * .8)]
    for i, (h, r) in enumerate(L):
        d = (L[i + 1][0] - h if i + 1 < len(L) else h - L[i - 1][0]); P += [(h + d * .12, r * .97), (h + d * .48, r * 1.0), (h + d * .84, r * .95)]
        if i + 1 < len(L): P.append((h + d, min(r, L[i + 1][1]) * funda))
        else: P += [(h + d * 1.0, r * .60), (h + d * 1.02, .3)]
    torno(A, tag, c, P, e, n, par)
def eixo_c(C0, n0, C1, n1, t):
    """Centro e direcao do eixo da corneta em t."""
    C0, C1, n0, n1 = V(*C0), V(*C1), uni(V(*n0)), uni(V(*n1)); d = np.linalg.norm(C1 - C0) / 3; a, b = C0 + n0 * d, C1 - n1 * d; s = 1 - t; return C0 * s ** 3 + a * 3 * s * s * t + b * 3 * s * t * t + C1 * t ** 3, uni(n0 * s + n1 * t)
def corneta(A, k, C0, n0, C1, n1, r0, R, petalas=10, beira=7., onda=.055, par=True, r2=1.):
    """Corneta de flor: tubo que sai de C0 e abre em C1. Pecas: corneta+k (fora), funil+k (dentro) e labio+k (beira clara). t.u * petalas conta as petalas; t.v corre do aro a beira (fora) e da beira a garganta (dentro)."""
    w = np.linspace(0, 2 * np.pi, petalas * 4 + 1); lob = abs(np.sin(w * petalas / 2)) ** .75 - .62; e1 = uni(V(*n1)); 
    def anel(t, r, adi=0.):
        c, e = eixo_c(C0, n0, C1, n1, t); y = uni(V(0, -1, 0) - e * -e[1]); x = np.cross(y, e); q = r * (1 + onda * 1.6 * lob * t ** 3); return c + e * adi + y * (np.cos(w) * q)[:, None] + x * (np.sin(w) * q * r2)[:, None]
    ra = lambda t: r0 + (R - r0) * t ** 1.7; A.em('corneta' + k); A.grade(np.array([anel(t, ra(t)) for t in (0, .22, .44, .64, .80, .92, 1.)]), par)
    d = lambda q: e1; ab = lambda G: [g[:-1].tolist() + [(g[-1] * .985 + g[-2] * .015).tolist()] for g in G]
    fora, dentro = anel(1., R), anel(1., R - beira * 1.5, beira * .15); aberta(A, 'labio' + k, [np.array(g) for g in ab([fora, anel(1., R - beira * .1, beira * .75), anel(1., R - beira * 1.1, beira * .8), dentro])], d, par)
    aberta(A, 'funil' + k, [np.array(g) for g in ab([dentro, anel(.90, ra(.88) - 7), anel(.74, ra(.70) - 7), anel(.56, ra(.48) * .80), anel(.42, r0 * .74), anel(.34, r0 * .50), anel(.31, .5)])], d, par)
def laco(A, tag, c, P, w, e=5., olha=(0, 0, 1), no=8., par=True):
    """Laco: P = [ponta das alcas e das fitas]; w = meia largura de cada uma."""
    for p, l in zip(P, w): petala(A, tag, c, p, l, e, olha, par)
    bola_(A, tag + 'n', c, no, par, 10)
def dedos_(g, parte, L, une=3., nome='dedo'):
    """Dedos de ponta redonda: L = [(raiz, ponta, raio)]."""
    for a, b, r in L: a, b = V(*a), V(*b); g(parte, nome, [(*a, r * .82, r * .82), (*(a + (b - a) * .6), r * .84, r * .84), (*b, r, r)], une)
