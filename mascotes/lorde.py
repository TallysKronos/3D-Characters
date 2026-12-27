"""Lordes das trevas (966 a 968): corda trancada de duas cores, argola lisa, dedos de garra, losango lapidado, pingente e laco de fitas."""
import numpy as np
from lowpoly import V, uni
from chas_vivo import tronco_
from dragao_pipa import rente_
from polvo import no_redondo
from sino import *
from lobo_vivo import petala
def corda_(P, ossos, L, r, a, b, k, cortes=(), par=False, n=7, v=2, dens=1.8, fino=.10):
    """Corda por L = [(a, X, Y)] ou (a, X, Y, raio): k voltas de duas cores com risco escuro entre os fios."""
    A, B = c1(a), c1(b); T = c1('1c0f26')
    def f(t): q = (t.v * k + t.u * 2) % 1; t.cor(A); t.cor(B, q > .5); t.cor(T, (q < fino) | (abs(q - .5) < fino * .6)); return t.img
    return tubo_(P, ossos, [(*q[:3], q[3] if len(q) > 3 else r, q[3] if len(q) > 3 else r) for q in L], f, n, (.3, .2, 1), cortes, par, v, dens, ini=True)
def argola(P, o, L, r, cor, par=False, n=5, v=1): Q = SV(L + L[:1], v); Molde(P.m, P.R).fio(o, [tuple(q) for q in Q], r, cor, par, n, True, 1.2)
def dedos(P, o, palma, pontas, r, pele, garra, curva=(0, 0, 0), meio=.52, par=True, n=5):
    """Dedos de garra: da palma ate a junta na cor da pele, da junta ate a ponta na cor da garra; curva empurra a junta."""
    A, c = np.array(palma, float), np.array(curva, float)
    for q in pontas:
        B = np.array(q, float); M = A + (B - A) * meio + c; P.mc(o, [(*A, r * .8), (*((A + M) / 2 + c * .3), r), (*M, r * .92), (*(M + (B - M) * .12), r * .3)], pele, 1., n, par, 1)
        P.mc(o, [(*(M - (B - M) * .10), r * .5), (*(M + (B - M) * .02), r * 1.12), (*((M + B) / 2 + c * .45), r * .78), (*B, 0)], garra, 1., n, par, 1)
def gema_(P, o, c, n, w, h, alto, cores, par=False, cima=(0, 1, 0), meio=0.):
    """Losango lapidado de quatro faces; meio sobe (+) ou desce (-) a parte mais larga."""
    c, n = V(*P.p(*c)), uni(V(*n)); u = uni(np.cross(V(*cima), n)); v = np.cross(n, u); K = P.K; g = lambda a, b, z: c + (u * a * w + v * b * h + n * z) * K; C = [c1(q) for q in cores]
    def q(t): e, d = t.c < .5, t.r < .5; t.cor(C[0], e & d); t.cor(C[1], ~e & d); t.cor(C[2], e & ~d); t.cor(C[3], ~e & ~d); return t.img
    chapa(P.m, o, [[g(0, 1, 0)] * 3, [g(-.5, (1 + meio) / 2, 0), g(0, (1 + meio) / 2, alto * .5), g(.5, (1 + meio) / 2, 0)], [g(-1, meio, 0), g(0, meio, alto), g(1, meio, 0)], [g(-.5, (meio - 1) / 2, 0), g(0, (meio - 1) / 2, alto * .5), g(.5, (meio - 1) / 2, 0)], [g(0, -1, 0)] * 3], 1.6 * K, q, tuple(n), par, 2.4)
def pingente(P, o, A, B, w, pinta, meio=.38, esp=5., olha=(1, 0, 0)):
    """Losango pendurado de A (alto) a B (ponta), grosso no meio dos dois lados."""
    A, B = V(*P.p(*A)), V(*P.p(*B)); d = uni(B - A); L = np.linalg.norm(B - A); K = P.K
    P.m.tubo(o, [(*(A + d * L * f), w * k * K, esp * k * K) for f, k in ((0, .06), (meio, 1), (1, 0))], pinta, 8, olha, False, 2.4, livre=True, tampa=False, tang=[tuple(d)] * 3)
def rosa(P, o, c, r, cor, miolo, par=False):
    """Flor de cinco petalas redondas com miolo."""
    a, X, Y = c; esfera(P, o, (a, X - r * .35, Y), r * .5, miolo, par, 6, 4)
    for i in range(5): g = np.radians(90 + 72 * i); esfera(P, o, (a + r * .74 * np.cos(g), X, Y - r * .74 * np.sin(g)), r * .55, cor, par, 6, 4)
