"""Pecas da familia Makareu (Makim, Makarim, Makaronda, Makareu): leques de nadadeira, patas palmadas, corda trancada, nos e losango da cauda.
Todas recebem um Molde(m, R), que guarda a mascote e a regua."""
import numpy as np
from lowpoly import V, uni
from vivo import suave
from cavaleiro_vivo import chapa, elip
SV = lambda L, n=2: suave(np.array(L, float), n)
def risco(u, v, L):
    """Traco de largura variavel: L = (u, v, meia largura)."""
    q = np.zeros(u.shape, bool)
    for (a, b, w), (c, d, z) in zip(L, L[1:]): s = np.clip(((u - a) * (c - a) + (v - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2 + 1e-9), 0, 1); q |= np.hypot(u - a - s * (c - a), v - b - s * (d - b)) < w + s * (z - w)
    return q
class Molde:
    def __init__(s, m, R): s.m, s.R, s.K = m, R, R.k
    def p(s, a, X, Y): return tuple(s.R.p(a * s.K, X, Y))
    def fio(s, o, L, r, cor, par=True, n=7, fecha=False, dens=.8):
        """Cano liso por pontos (a, X, Y); r em pontos da regua, um valor ou um por ponto."""
        P = np.array([s.p(*q) for q in L], float); T = np.gradient(P, axis=0)
        if fecha: T[0] = T[-1] = P[1] - P[-2]
        T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(np.array(r, float) * s.K, len(P)); s.m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, dens, livre=not par, tang=T, corte=C, tampa=not fecha)
    def no(s, o, c, e, r, cor, par=False, n=3, passo=.72):
        """No de corda: n voltas ao longo da direcao e (no mundo)."""
        c, e = V(*s.p(*c)), uni(V(*e)); f = V(0, 0, 1) if abs(e[2]) < .8 else V(0, 1, 0); r = r * s.K
        for i in range(n): b = c + e * r * passo * (i - (n - 1) / 2); k = 1 if n < 3 or i % 2 else .88; s.m.tubo(o, [(*(b + e * r * h), r * w * k, r * w * k) for h, w in ((-.46, .66), (-.2, 1), (.2, 1), (.46, .66))], cor, 9, tuple(f), par, livre=not par, tang=[tuple(e)] * 4, dens=.8)
    def tranca(s, o, Q, r, cores, n):
        """Corda de duas cores: gomos inclinados que alternam de lado."""
        P = np.array([s.p(*q) for q in Q]); c0 = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Tg = uni(np.gradient(P, axis=0)); K = s.K; h_ = c0[-1] / n / K * .95; s.fio(o, Q[::2], r * .7, cores[0], False, 6)
        for i in range(n):
            f = c0[-1] * (i + .5) / n; c = np.array([np.interp(f, c0, P[:, k]) for k in range(3)]); tg = uni(np.array([np.interp(f, c0, Tg[:, k]) for k in range(3)])); e = 1 if i % 2 else -1; up = uni(np.cross(tg, V(1, 0, 0))); d = uni(tg + V(e * .55, 0, 0) + up * .25 * e); s.m.tubo(o, [(*(c + V(e * r * .33 * K, 0, 0) + d * h * h_ * K), q * r * K, q * r * K) for h, q in ((-1, 0), (-.55, .78), (0, 1), (.55, .78), (1, 0))], cores[i % 2], 7, (0, 1, 0), livre=True, tampa=False, tang=[tuple(d)] * 5)
    def leque(s, o, base, pontas, pinta, esp=3., recorte=.16, por=4, linhas=5, olha=(.6, .1, .6), par=True, dens=1.5, cava=0., barriga=None):
        """Nadadeira de varetas: base (pontos) e pontas (a, X, Y); entre duas pontas a beira recua `recorte` (ou o valor de barriga[i]; negativo estufa). cava afunda o pano na direcao de olha."""
        base, T = np.array(base, float), np.array(pontas, float); n = len(T) - 1; c = np.linspace(0, n, n * por + 1); B = np.stack([np.interp(c / n, np.linspace(0, 1, len(base)), base[:, k]) for k in range(3)], 1); E = np.stack([np.interp(c, range(n + 1), T[:, k]) for k in range(3)], 1); f = c % 1; w = np.sin(np.pi * f); d = np.array([(barriga or [recorte] * n)[min(int(q), n - 1)] for q in c]); E = E + (B - E) * (d * w ** .8)[:, None]; o_ = uni(V(*olha)); L = []
        for r in np.linspace(0, 1, linhas): q = B * (1 - r) + E * r; L.append([tuple(V(*s.p(*a)) - o_ * (cava * np.sin(np.pi * r) + esp * .5 * k * r) * s.K) for a, k in zip(q, w)])
        def f_(t): t.q = t.c * n; t.f = abs(t.q % 1 - .5) * 2; return pinta(t)      # t.q: em que gomo; t.f: 1 na vareta, 0 no meio do pano
        return chapa(s.m, o, L, esp * s.K, f_, olha, par, dens)
    def pata(s, o, AN, pontas, r, cor, unha, web, garra=0., cresce=.30, esp=3., alto=6., olha=(0, .8, .6)):
        """Pata palmada: dedos que abrem do punho AN ate as pontas, membrana entre eles e unha. garra: comprimento da unha afiada; 0 faz unha redonda."""
        AN, T = np.array(AN, float), np.array(pontas, float); K = s.K
        for q in T:
            L = SV([AN + (q - AN) * f + np.array((0, 0, -alto * np.sin(np.pi * f) * .5)) for f in (0, .35, .7, 1)], 2); P = np.array([s.p(*x) for x in L]); Tg = uni(np.gradient(P, axis=0)); W = np.interp(np.linspace(0, 1, len(P)), [0, .3, .8, 1], [r * .8, r * .9, r, r * .8]) * K; s.m.tubo(o, [(*x, w, w) for x, w in zip(P, W)], cor, 8, (1, 0, .2), True, 1.1, tang=Tg)
            d = Tg[-1]
            if garra: c = P[-1] - d * r * K; s.m.tubo(o, [(*(c + d * h * K + V(0, -v * K, 0)), w * K, w * K) for h, v, w in ((-1, 0, r * .7), (r * .6, 0, r * 1.08), (r + garra * .45, garra * .05, r * .72), (r + garra, garra * .22, 0))], unha, 8, (1, 0, .2), True, 1.1, tampa=False)
            else: elip(s.m, o, tuple(P[-1] - d * r * .15 * K), (r * .98 * K, r * 1.02 * K, r * .98 * K), unha, True, 9)
        c = np.linspace(0, len(T) - 1, (len(T) - 1) * 4 + 1); E = np.stack([np.interp(c, range(len(T)), T[:, k]) for k in range(3)], 1); w = np.sin(np.pi * (c % 1)); E = E + (AN - E) * (cresce * .55 * w)[:, None]; G = []
        for f in (.1, .4, .7, 1.): G.append([s.p(*(AN + (e - AN) * f + np.array((0, 0, -alto * np.sin(np.pi * f) * .5)))) for e in E])
        def f_(t): t.f = abs((t.c * (len(T) - 1)) % 1 - .5) * 2; return web(t)
        chapa(s.m, o, G, esp * K, f_, olha, True, 1.6)
    def furo(s, o, c, n, lado, ru, rv, cor, cima, alto=.8):
        """Narina: disco escuro oval colado na face. c = centro no mundo; n = para fora; cima = eixo comprido; lado = distancia do meio."""
        c, n = V(*c) + V(lado * s.K, 0, 0), uni(V(*n)); s.m.tubo(o, [(*(c + n * h * s.K), ru * w * s.K, rv * w * s.K) for h, w in ((-1, 1), (alto, 1), (alto + .3, .7))], cor, 10, tuple(cima), True, .8, tang=[tuple(n)] * 3)
    def losango(s, o, B, u, v, larg, alt, meio, pinta, esp=4., par=False, dens=2.2):
        """Losango da ponta: B = ponto de baixo; u, v = direcoes (a, X, Y) da largura e da altura; meio = altura da parte mais larga (0..1)."""
        B, u, v = (np.array(q, float) for q in (B, u, v)); G = []
        for f, w in ((0, .02), (meio * .5, .5), (meio, 1), ((1 + meio) / 2, .5), (1, .02)): G.append([s.p(*(B + v * alt * f + u * larg * w * c)) for c in (-1, -.5, 0, .5, 1)])
        n = np.cross(V(*s.p(*(B + u))) - V(*s.p(*B)), V(*s.p(*(B + v))) - V(*s.p(*B))); n = uni(n); G = np.array(G); G = G + n * (esp / 2 * s.K)
        def f_(t): h = t.r; t.w = abs(t.c - .5) * 2; t.h = h; return pinta(t)
        chapa(s.m, o, G, esp * s.K, f_, tuple(n), par, dens)
    def fita(s, o, Q, n, cor, esp=2.4, par=False, bico=.6):
        """Fita solta: Q = (a, X, Y, meia largura); termina em rabo de andorinha."""
        Q = np.array(Q, float); P = np.array([s.p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); n = uni(V(*n)); G = []
        for i, (e, t, w) in enumerate(zip(P, T, Q[:, 3])): l = uni(np.cross(t, n)); G.append([tuple(e + l * w * s.K * c + t * (abs(c) * w * bico * s.K if i == len(P) - 1 else 0)) for c in (-1, -.5, 0, .5, 1)])
        chapa(s.m, o, G, esp * s.K, cor, tuple(n), par, 1.5)
