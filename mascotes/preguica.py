"""Pecas que se repetem na linha Preguica do cacau (365, 366, 367): pelo em mechas, garras, folhas, orelha de folha, rabiola, cordao dourado, casca por crista e beira, cabeca de duas massas com boca de tampa."""
import numpy as np
from lowpoly import V, uni
from cavaleiro_vivo import *
from feras import *
from vivo import *
from canino_vivo import mecha
from voo import molde
SV = lambda L, n=2: suave(np.array(L, float), n)

class Peles:
    """Guarda o mon e a regua; as medidas entram em pontos da ficha (a, X, Y)."""
    def __init__(s, m, R): s.m, s.R, s.K = m, R, R.k
    def p(s, a, X, Y): return tuple(s.R.p(a * s.K, X, Y))
    def mc(s, o, q, f, h=.55, n=7, par=None, v=2): mecha(s.m, o, s.R, [(a * s.K, X, Y, r) for a, X, Y, r in q], f, h, par, n, 1.3, v)
    def tufo(s, o, q, f, h=.5): s.m.tubo(o, [(*s.p(a, X, Y), r * s.K, r * h * s.K) for a, X, Y, r in SV(q)], f, 6, (0, 0, 1), True, 1.4, tampa=False)
    def fio(s, o, L, r, cor, par=True, n=8, suaviza=True):
        """Cordao sem torcao; L em pontos da ficha, ou ja em metros com suaviza=None."""
        P = np.array(L, float) if suaviza is None else np.array([s.p(*q) for q in (SV(L) if suaviza else L)]); T = uni(np.gradient(P, axis=0)); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]
        s.m.tubo(o, [(*q, r * s.K, r * s.K) for q in P], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C)
    def bola(s, o, c, r, cor, par=True, n=9): elip(s.m, o, s.p(*c), (r * s.K,) * 3, cor, par, n)
    def folha(s, o, L, lado, cor, esp=3., arco=4, par=False, dens=1.8, n=3):
        """Folha pela linha do meio: L = [(a, X, Y, meia largura)]; lado = para onde a face olha."""
        Q = SV(L, n); P = np.array([s.p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); E = uni(np.cross(T, V(*lado))); N = np.cross(E, T); K = s.K
        return chapa(s.m, o, [[P[k] + E[k] * max(Q[k, 3], .3) * K * h - N[k] * (1 - h * h) * -arco * K * min(1, Q[k, 3] / 10) for h in (-1, -.5, 0, .5, 1)] for k in range(len(Q))], esp * K, cor, lado, par, dens)
    def orelha(s, o, I, F, cor, sombra, fundo, dobra, olha=(.2, 0, 1), dens=2., esp=3.4, miolo=(.40, .80)):
        """Orelha de folha entre a beira de dentro (I) e a de fora (F)."""
        I, F = SV(I), SV(F); G = [[a * (1 - q) + b * q + V(0, dobra * np.sin(np.pi * q) * np.sin(np.pi * min(1, .12 + i / (len(I) - 1))), 0) for q in (0, .2, .4, .6, .8, 1)] for i, (a, b) in enumerate(zip(I, F))]; c, e, u = map(c1, (cor, sombra, fundo))
        def f(t): t.cor(c); t.cor(e, t.c > .90); t.cor(u, (t.c > miolo[0] + .16 * t.r) & (t.c < miolo[1]) & (t.r < .78)); return t.img
        H = chapa(s.m, o, [[s.p(*q) for q in l] for l in G], esp * s.K, f, olha, True, dens); forro(s.m, o, H, olha, (esp + 1.4) * s.K, dupla(cor, sombra), True)
    def garras(s, o, A, X, Y0, Y1, r, cor, frente=14, abre=0.):
        """Garras compridas que saem da mao, avancam e descem ate o chao; A = afastamentos do meio."""
        h = Y1 - Y0; c = sum(A) / len(A)
        for a in A: b = a + abre * (a - c); s.m.tubo(o, [(*s.p(q, x, y), k * r * s.K, k * r * s.K) for q, x, y, k in SV([(a, X + 8, Y0 + .06 * h, .80), (a, X - frente * .55, Y0 + .20 * h, 1.), ((a + b) / 2, X - frente, Y0 + .52 * h, .92), (b, X - frente * .85, Y0 + .82 * h, .52), (b, X - frente * .4, Y1, 0)])], cor, 8, (0, 0, 1), True, 1.5, tampa=False)
    def rabiola(s, o, X, Y, pontas, w, corda, creme, r=10, rumo=(8, -5)):
        """No de corda e duas folhas creme; pontas = (X, Y) de cada folha."""
        for i, k in enumerate((1, 1.08, .88)): elip(s.m, o, s.p(0, X + rumo[0] * (i - 1), Y + rumo[1] * (i - 1)), (r * k * s.K, r * k * s.K, r * .58 * s.K), corda, False, 11, 'z')
        c, e = c1(creme[0]), c1(creme[1]); X0, Y0 = X + rumo[0] * 1.6, Y + rumo[1] * 1.6
        def f(t): t.cor(c); t.cor(e, (t.c > .74) & (t.r < .8) | (abs(t.c - .5) < .035) & (t.r < .6)); return t.img
        for g, (X1, Y1), b in zip((1, -1), pontas, (-1, 1)):
            d = np.array((X1 - X0, Y1 - Y0)); q = np.array((-d[1], d[0])) * b * .10; L = [(g * (3 + 25 * t), X0 + d[0] * t + q[0] * np.sin(np.pi * t), Y0 + d[1] * t + q[1] * np.sin(np.pi * t), w * k) for t, k in ((0, .22), (.28, .82), (.55, 1), (.80, .56), (1, .03))]; s.folha(o, L, (.70 * g, .12, .70), f, 3., 3)
class Casca:
    """Casca entre a crista S = [(X, Y)] e a beira E = [(a, X, Y)]; ponto(u, g, folga): u de 0 a 1 da frente para tras, g de 0 (crista) a 90 (beira)."""
    def __init__(s, P, S, E, n=3): s.P = P; s.S, s.E = SV(S, n), SV(E, n); s.u = np.linspace(0, 1, len(s.S)); s.v = np.linspace(0, 1, len(s.E))
    def ficha(s, u, g, f=0.):
        sg = -1 if g < 0 else 1; g = np.radians(min(abs(g), 104)); X0, Y0 = (np.interp(u, s.u, s.S[:, k]) for k in (0, 1)); a, X1, Y1 = (np.interp(u, s.v, s.E[:, k]) for k in (0, 1, 2)); q = 1 - np.cos(g); z = np.sin(g) ** .95 if g > 0 else 0; return (sg * (a + f) * z, X0 * (1 - q) + X1 * q, Y0 * (1 - q) + Y1 * q - f * np.cos(g))
    def ponto(s, u, g, f=0.): return s.P.p(*s.ficha(u, g, f))
    def folha(s, o, A, B, w, f, cor, esp=3., ponta=6., dens=1.6, par=True, olha=(.6, .7, -.3)):
        """Folha deitada na casca, do pe A = (u, g) ate a ponta B; w = meia largura em graus; f = folga da camada."""
        G = []
        for r, k in ((0, .30), (.12, .66), (.30, .95), (.50, 1), (.70, .78), (.87, .40), (1, .02)):
            u, g = A[0] + (B[0] - A[0]) * r, A[1] + (B[1] - A[1]) * r; d = np.array(((B[0] - A[0]) * 170, B[1] - A[1])); d = d / np.hypot(*d); G.append([s.ponto(np.clip(u - d[1] * w * k * h / 170, 0, 1), g + d[0] * w * k * h, f + ponta * r ** 1.6 + 2.5 * (1 - h * h)) for h in (-1, -.5, 0, .5, 1)])
        return chapa(s.P.m, o, G, esp * s.P.K, cor, olha, par, dens)
def cor_folha(cor, sombra, nervo, beira=None):
    c, e, n = map(c1, (cor, sombra, nervo)); b = c1(beira) if beira else None
    def f(t):
        t.cor(c); t.cor(e, t.c > .60 + .10 * np.sin(t.r * 5)); t.cor(n, (abs(t.c - .5) < .028) & (t.r < .86))
        if b is not None: t.cor(b, (t.c < .09) | (t.r > .93))
        return t.img
    return f
class Rosto:
    """Cabeca de duas massas numa pele so. M = [((0, Y, X), (lado, cima, baixo, frente, tras), expoente)]; boca = (Y, meia largura, altura) pintada aberta, com tampa no osso queixo."""
    def __init__(s, P, M, dentro, fora, eixo, boca): s.P, s.M, s.d, s.f, s.e, (s.Y, s.w, s.h) = P, M, dentro, fora, eixo, boca
    def campo(s, a, X, Y):
        G = []
        for (_, y0, x0), (l, c, b, fr, tr), e in s.M: dy, dx = y0 - Y, x0 - X; G.append((abs(a / l) ** e + abs(dy / np.where(dy > 0, c, b)) ** e + abs(dx / np.where(dx > 0, fr, tr)) ** e) ** (1 / e))
        return -np.log(np.exp(-9 * np.array(G)).sum(0)) / 9
    @staticmethod
    def raiz(g, A, B):
        for _ in range(34): c = (A + B) / 2; A, B = (c, B) if g(c) < 1 else (A, c)
        return (A + B) / 2
    def sup(s, a, Y, h=0.): return s.P.p(a, s.raiz(lambda X: s.campo(a, X, Y), s.d, s.f) - h, Y)
    def anel(s, X):
        y0 = float(np.interp(X, *s.e)); L = []
        for v in np.radians(np.linspace(0, 180, 21)): r = s.raiz(lambda q: s.campo(q * np.sin(v), X, y0 - q * np.cos(v)), 0., 140.) if s.campo(0., X, y0) < 1 else 0.; L.append(s.P.p(r * np.sin(v), X, y0 - r * np.cos(v)))
        return L
    def bt(s, a): return s.Y - .13 * s.w * np.cos(np.pi * np.clip(abs(a) / (.52 * s.w), 0, 2))
    def boca(s, t, X, Y, a, frente, tinta, fundo, ling):
        f = X < frente; y = np.maximum(0, Y - s.Y); u = f & (Y > s.bt(a)) & ((a / s.w) ** 2.2 + (y / s.h) ** 2 < 1); t.cor(tinta, f & ((a / (s.w + 1.4)) ** 2.2 + (y / (s.h + 1.4)) ** 2 < 1) & (Y > s.bt(a) - 1.4)); t.cor(fundo, u); t.cor(ling, u & ((a / (.65 * s.w)) ** 2 + ((Y - s.Y - 1.02 * s.h) / (.62 * s.h)) ** 2 < 1))
    def pele(s, Xs, cara, dens=2.6): molde(s.P.m, 'cabeca', [s.anel(X) for X in Xs], cara, dens); s.P.m.pecas[-1]['solido'] = s.P.m.pecas[-1]['espelho'] = True
    def tampa(s, cor): b = s.Y + 1.15 * s.h; chapa(s.P.m, 'queixo', [[s.sup(q * 1.17 * s.w * np.sqrt(1 - (r * .93) ** 2.4), s.bt(q * 1.04 * s.w) - .2 + (b - s.bt(q * 1.04 * s.w)) * r, -2.8 if abs(q) == 1 or r in (0, 1) else -.4 if r == .9 else 1.) for q in np.linspace(-1, 1, 13)] for r in (0, .06, .26, .44, .62, .78, .9, 1)], 1.4 * s.P.K, cor, (0, 0, 1), False, 2.4)
    def presa(s, a, h, r, o='cabeca', cor='fff6e4'): y = float(s.bt(a)) - 1.5; m, K = s.P.m, s.P.K; m.tubo(o, [(*s.sup(a, y, .6), r * K, r * .85 * K), (*s.sup(a, y + h * .4, 2.6), r * .85 * K, r * .7 * K), (*s.sup(a * .98, y + h, 3.4), 0, 0)], lambda t: t.cor(c1(cor)).img, 8, par=True, tampa=False)
