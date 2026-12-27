"""Pecas compridas e soltas (385, 386, 387): corpo ou rabo em tubo que dobra em ate tres ossos, vela entre duas beiras e disco de orelha."""
import numpy as np
from lowpoly import V, uni
from cavaleiro_vivo import *
from feras import *
from vivo import *
from preguica import Rosto
__all__ = ['cobra', 'ang', 'vela', 'disco', 'Riso', 'esfera']
SV = lambda L, n=2: suave(np.array(L, float), n)
def cobra(P, ossos, L, cortes, f, n=12, achata=1., olha=(0, 0, 1), macio=.10, v=3, dens=1.8):
    """Tubo de uma pele so por L = [(a, X, Y, raio)]; cortes = fracoes do comprimento em que o osso seguinte assume. Na pintura, ang(t) = 0 no lado, 90 na face que olha para `olha`."""
    Q = SV(L, v); C = np.array([P.p(*q[:3]) for q in Q]); T = uni(np.gradient(C, axis=0)); b = V(*olha) - T * (T @ V(*olha))[:, None]; b = uni(b); l = np.cross(T, b); r = np.maximum(Q[:, 3], .15) * P.K; th = np.linspace(-np.pi, np.pi, n + 1)
    G = np.array([[c + (li * np.cos(q) + bi * np.sin(q) * achata) * ri for q in th] for c, li, bi, ri in zip(C, l, b, r)]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; s /= s[-1]
    W = np.stack([np.ones(len(s))] + [degrau(s, c - macio, c + macio) for c in cortes] + [np.zeros(len(s))], 1); W = W[:, :-1] - W[:, 1:]; couro(P.m, list(ossos), G, np.repeat(W[:, None], n + 1, 1), f, dens, tuple(C.mean(0))); P.m.pecas[-1].update(par=False, livre=True)
def ang(t): return t.u * 360 - 180
def vela(P, o, A, B, f, esp=2.4, olha=(0, 0, 1), par=False, cols=(0, .33, .67, 1), barriga=0., dens=1.8, n=1, avesso=None):
    """Pano entre as beiras A e B = [(a, X, Y)], ponto a ponto; barriga estufa o meio para `olha`."""
    A, B = (SV(q, n) if n > 1 else np.array(q, float) for q in (A, B)); w = np.sin(np.pi * np.linspace(0, 1, len(A))); H = chapa(P.m, o, [[V(*P.p(*(a * (1 - r) + b * r))) + V(*olha) * barriga * P.K * np.sin(np.pi * r) * k for r in cols] for a, b, k in zip(A, B, w)], esp * P.K, f, olha, par, dens)
    if avesso is not None: forro(P.m, o, H, olha, (esp + 1.4) * P.K, avesso, par)
    return H
def disco(P, o, c, n, r, fora, dentro, grosso=6., par=True):
    """Orelha redonda: lente de borda grossa e miolo de outra cor. r = (largura, altura)."""
    c, n = V(*P.p(*c)), uni(V(*n)); K = P.K; q = [tuple(n)]
    for L, cor, k in ((((-1.1, .45), (-.7, .85), (0, 1), (.6, .96), (.85, .80), (.5, .6)), fora, 16), (((.3, .72), (.92, .72), (.80, .45), (.74, 0)), dentro, 14)): P.m.tubo(o, [(*(c + n * h * grosso * K), r[1] * w * K, r[0] * w * K) for h, w in L], cor, k, (1, 0, 0), par, 1.6, livre=not par, tampa=False, tang=q * len(L))
def esfera(P, o, c, r, cor, par=True, n=16, k=9):
    """Bola lisa de verdade: `bola` com raio grande sai facetada."""
    c = V(*P.p(*c)); P.m.tubo(o, [(*(c + V(0, -np.cos(g), 0) * r * P.K), max(np.sin(g), 0) * r * P.K, max(np.sin(g), 0) * r * P.K) for g in np.linspace(0, np.pi, k)], cor, n, (0, 0, 1), par, 1.6, livre=not par, tampa=False)
class Riso(Rosto):
    """Rosto de sorriso com cantos para cima (alto = quanto sobem) e tampa que acompanha a normal, sem degrau dos lados."""
    alto = 10.
    def bt(s, a): return s.Y - s.alto * np.clip(abs(a) / s.w, 0, 1.2) ** 1.9
    def ponta(s): return s.raiz(lambda X: s.campo(0., X, float(np.interp(X, *s.e))), s.d, s.f) - .05
    def costas(s): return s.raiz(lambda X: s.campo(0., X, float(np.interp(X, *s.e))), s.d, s.d + 160) + .05
    def boca(s, t, X, Y, a, frente, tinta, fundo, ling):
        f = X < frente; b = lambda g: s.bt(a) - g + (s.h + 2 * g) * np.sqrt(np.clip(1 - (a / (s.w + g)) ** 2, 0, 1)); u = f & (Y > s.bt(a)) & (Y < b(0)) & (a < s.w); t.cor(tinta, f & (Y > s.bt(a) - 1.3) & (Y < b(1.3)) & (a < s.w + 1.3)); t.cor(fundo, u); t.cor(ling, u & ((a / (.62 * s.w)) ** 2 + ((Y - s.Y - 1.02 * s.h) / (.55 * s.h)) ** 2 < 1))
    def tampa(s, cor):
        K = s.P.K; q_ = np.linspace(-1, 1, 13); G = []
        for r in (0, .07, .26, .46, .66, .84, 1):
            L = []
            for q in q_: a = q * 1.10 * s.w; y = float(s.bt(a)) - .3 + (s.h * np.sqrt(max(0, 1 - min(1, abs(q)) ** 2.2)) + 4.6) * r; o = V(*s.sup(a, y)); n = uni(np.cross(V(*s.sup(a + 1, y)) - V(*s.sup(a - 1, y)), V(*s.sup(a, y - 1)) - V(*s.sup(a, y + 1)))); n = n if n[2] > 0 else -n; L.append(o + n * K * (-1.7 if abs(q) == 1 or r in (0, 1) else .5))
            G.append(L)
        chapa(s.P.m, 'queixo', G, 1.2 * K, cor, (0, 0, 1), False, 2.4)
