"""Kit da familia do Canhastro (1025 a 1028): canhao de boca acesa, propulsor de costas com lamina no alto, foguete, mangueira, perna de garra e chifre. a = lado, Y para baixo, z para a frente. Medidas em pontos da prancha (1536 x 1024)."""
from orvalho import *
UP = dict(frente=(0, 1, 0))
def canhao_(A, k, c0, c1, r, r0=.70, n=16, par=True, aba=.80, funda=.05):
    """Canhao de c0 (ombro) a c1 (boca): ombro arredondado, corpo reto e aba na ponta. Pecas: cano+k e boca+k (disco escuro, onde se pintam os aros)."""
    c0, c1 = V(*c0), V(*c1); T = np.linalg.norm(c1 - c0); d = c1 - c0
    torno(A, 'cano' + k, c0, [(-.07 * T, r * .20), (-.05 * T, r * r0 * .75), (.02 * T, r * r0), (.13 * T, r * .93), (.22 * T, r), (aba * T, r), (aba * T + 1.5, r * .955), (aba * T + 3, r), (.965 * T, r * .985), (T, r * .92), (T + .3, r * .83)], d, n, par)
    forro(A, 'boca' + k, c1, [(.2, r * .835), (-funda * T, r * .78), (-funda * T - 1, r * .40), (-funda * T - 1.2, .3)], d, n, par)
def propulsor(A, k, c0, c1, r, ponta, n=18, par=True, ini=.62):
    """Propulsor das costas: cilindro de c0 a c1, boca acesa virada para tras e o alto que segue ate a lamina `ponta`."""
    c0, c1, p = V(*c0), V(*c1), V(*ponta); T = np.linalg.norm(c1 - c0); d = (c1 - c0) / T; u = p - c1; u = uni(u - d * (u @ d)); s = np.cross(d, u); w = np.linspace(0, 2 * np.pi, n + 1); o = np.cos(w)[:, None] * u + np.sin(w)[:, None] * s; h = np.clip((np.cos(w) - .05) / .95, 0, 1)[:, None]
    an = lambda z, q: c0 + d * z * T + o * r * q; f, i = an(1., 1.), an(1., .84); G = [an(-.16, .02), an(-.13, ini * .7), an(-.03, ini + .16), an(.16, .97), an(.34, 1.), an(.36, .97), an(.38, 1.), f, f + (p - f) * h * .5 + u * (h * (1 - h) * r * .25), f + (p - f) * h * .97, i + (p - i) * h * .93, i + (p - i) * h * .45, i]
    A.em('cano' + k); A.grade(np.array(G), par); forro(A, 'boca' + k, c1, [(0, r * .85), (-.10 * T, r * .80), (-.11 * T, r * .4), (-.112 * T, .3)], d, n, par)
def garras(A, tag, L, r, par=True):
    """Dedos do pe que terminam em garra: L = [(raiz, ponta)]; r = meia largura."""
    for a, b in L:
        a, b = V(*a), V(*b); q = lambda t, y: a + (b - a) * t + V(0, y, 0); H = b[1] - a[1]; tronco(A, tag, [(*q(-.10, 0), r * .2, r * .2), (*q(0, 0), r * .80, r * .75), (*q(.30, -H * .12), r * 1.02, r * 1.0), (*q(.58, -H * .10), r * 1.0, r * .92), (*q(.84, -H * .03), r * .60, r * .55), (*b, .5, .5)], 9, par, 2)
def espinhos(A, parte, L, une=6):
    """Pontas do rosto, na propria pele: L = [(raiz, ponta, r)]."""
    for a, b, r in L: a, b = V(*a), V(*b); A.g(parte, 'espinho', [(*a, r, r), (*b, 1., 1.)], une)
def rabo_(A, L, n=14, tag='cauda'): tronco(A, tag, L, n, False, 3)      # L = (a, Y, z, meia largura, meia altura); nasce dentro do quadril
def chifre_l(A, tag, L, n=10, par=True): tronco(A, tag, [(*q[:3], q[3], q[3] * .86) for q in L], n, par, 3)
