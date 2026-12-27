"""Linha Vortim (425 a 427): polvos de oito bracos com onda creme e avesso laranja, selo de corda, rabicho trancado com nadadeira em meia-lua e cabeca em volta inteira (desenho de um lado so)."""
import numpy as np
from lowpoly import V, uni
from cavaleiro_vivo import *
from feras import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import risco, Molde
from voo import poli
from tiras import Riso, ang, esfera
from selacra import corda2
SV = lambda L, n=2: suave(np.array(L, float), n)
RO_, LA_, CR_, IN_, BA_ = ('9a3497', '6a1f6e'), ('fbad3c', 'd07c1e'), ('feeccd', 'dcb98a'), ('4a2486', '331663'), ('f2d596', 'c9a05e')
roxo, laranja, creme, anil, palha = (dupla(*c) for c in (RO_, LA_, CR_, IN_, BA_))
RO, ROE, LA, LAE, CR, CRE, IN, INE, BA, BAE = map(c1, (*RO_, *LA_, *CR_, *IN_, *BA_)); RISCO = c1('8a6238')
def anzol(u, v, x, y, s, rabo=True, lado=1):
    """Onda em gancho (o "2" da testa): centro x, y e tamanho s; rabo puxa a volta para baixo; lado espelha."""
    L = [(-.78, .02, 0), (-.62, -.36, .07), (-.18, -.62, .18), (.32, -.50, .28), (.56, -.06, .33)] + ([(.34, .42, .30), (-.20, .80, .24), (-.80, 1.10, .0)] if rabo else [(.58, .50, .38)]); return risco((u - x) * lado / s, (v - y) / s, [tuple(q) for q in SV(L, 3)])
class Bola:
    """Cabeca de volta inteira: L = [(Y, X da frente, X de tras, meia largura do lado E, do lado D)] de cima para baixo."""
    def __init__(s, P, L, n=2, e=1.): s.P, s.e = P, e; Q = SV([(*q, q[3])[:5] for q in L], n); Q[:, 3:] = np.maximum(Q[:, 3:], 0); Q[[0, -1], 3:] = 0; s.Q = Q
    def v(s, Y, k): return float(np.interp(Y, s.Q[:, 0], s.Q[:, k]))
    def pt(s, g, Y, h=0.): f, b, w = s.v(Y, 1), s.v(Y, 2), s.v(Y, 3 if np.sin(g) >= 0 else 4); q = np.sin(g); return np.sign(q) * abs(q) ** s.e * (w + h), (f + b) / 2 - ((b - f) / 2 + h) * np.cos(g), Y
    def ang(s, a, Y): return float(np.sign(a) * np.arcsin(min(.999, abs(a) / max(s.v(Y, 3 if a >= 0 else 4), .1)) ** (1 / s.e)))
    def rente(s, a, Y, h=0.): return s.P.p(*s.pt(s.ang(a, Y), Y, h))
    def plano(s, a, Y, d=6):
        """Ponto e normal da pele na frente."""
        q = lambda x, y: V(*s.rente(x, y)); n = uni(np.cross(q(a + d, Y) - q(a - d, Y), q(a, Y - d) - q(a, Y + d))); return q(a, Y), n if n[2] > 0 else -n
    def pele(s, o, cor, n=32, dens=2.6, passo=4):
        G = np.array([[s.P.p(*s.pt(g, Y)) for g in np.linspace(-np.pi, np.pi, n + 1)] for Y in s.Q[:, 0]]); c = tuple(G.mean((0, 1)))
        for i in range(0, n, passo): g = G[:, i:i + passo + 1]; couro(s.P.m, [o], g, np.ones((*g.shape[:2], 1)), cor, dens, c); s.P.m.pecas[-1].update(par=False, livre=True)
class Face(Riso):
    """Boca do Riso em cima de uma Bola: boca = (Y do labio, meia largura, altura)."""
    def __init__(s, P, B, boca, alto): s.P, s.B, s.alto, (s.Y, s.w, s.h) = P, B, alto, boca
    def sup(s, a, Y, h=0.): return s.B.rente(a, Y, h)
    def medida(s): K = s.P.K; x = s.B.v(s.Y, 1); y, z = lambda Y: float(s.P.p(0, 0, Y)[1]), lambda X: float(s.P.p(0, X, 0)[2]); return dict(y=round(y(s.Y), 4), z=round(z(x + 6), 4), l=round(s.w * K, 4), fim=round(z(x - 6), 4), k=.10, teto=round(y(s.Y - 4), 4), pintada=0)
def onda(comp, lc=((0, .24, .44, .60, .80, 1), (180, 172, 122, 96, 52, 5)), lo=((0, .3, .5, .7, .86, 1), (184, 180, 158, 124, 92, 60)), gancho=(.50, 78, 17), meia=60):
    """Pintura do braco: roxo por fora, onda creme com gancho e avesso laranja. t.s = 0 na base e 1 na ponta; t.w = 0 na beira de fora, 90 na face, 180 na beira de dentro."""
    def f(t):
        s, w = t.s, t.w; e = t.n[..., 1] < -.78; t.cor(RO); t.cor(ROE, e | (s < .10)); c = (w > np.interp(s, *lc)) & (w < 256); g = gancho and anzol(s * comp, w / 180 * meia, gancho[0] * comp, gancho[1] / 180 * meia, gancho[2], False); c = c | (g if gancho else False); t.cor(CR, c); t.cor(CRE, c & e); o = (w > np.interp(s, *lo)) & (w < 240); t.cor(LA, o); t.cor(LAE, o & (e | (s < .22) | (w > 212))); return t.img
    return f
class Tenta:
    """Braco em par de tres ossos (ten{i}a, b, c): L = [(a, X, Y, meia largura, meia grossura)]; olha = para onde vira a face roxa."""
    def __init__(s, P, i, L, cor, olha=(0, 0, 1), cortes=(.30, .62), pai='corpo', n=10, v=3, dens=1.9, macio=.12):
        m = P.m; Q = SV(L, v); s.C = C = np.array([P.p(*q[:3]) for q in Q]); T = uni(np.gradient(C, axis=0)); b = uni(V(*olha) - T * (T @ V(*olha))[:, None]); l = np.cross(T, b); w, h = (np.maximum(Q[:, k], .12) * P.K for k in (3, 4)); th = np.linspace(-np.pi, np.pi, n + 1); s.P, s.b, s.l, s.wh, s.T = P, b, l, (w, h), T
        G = np.array([[c + li * np.cos(q) * wi + bi * np.sin(q) * hi for q in th] for c, li, bi, wi, hi in zip(C, l, b, w, h)]); s.s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; s.comp = s.s[-1] / P.K; s.s /= s.s[-1]; s.o = [f'ten{i}{k}' for k in 'abc']
        for o, f in zip(s.o, (.02, *cortes)): m.osso(o, pai, tuple(s.em(s.C, f)), True); pai = o
        W = np.stack([np.ones(len(C))] + [degrau(s.s, c - macio, c + macio) for c in cortes] + [np.zeros(len(C))], 1); W = W[:, :-1] - W[:, 1:]; pin = cor(s.comp) if getattr(cor, 'comp', 0) else cor
        def f_(t): t.w = (180 - ang(t)) % 360; t.s = t.v; return pin(t)
        couro(m, [o + '_E' for o in s.o], G, np.repeat(W[:, None], n + 1, 1), f_, dens, tuple(C.mean(0)))
    def em(s, A, f): return np.array([np.interp(f, s.s, A[:, k]) for k in range(3)])
    def osso(s, f, cortes=(.30, .62)): return s.o[sum(f > c for c in cortes)]
    def pele(s, f, w, folga=0.):
        q = np.radians(180 - w); l, b = uni(s.em(s.l, f)), uni(s.em(s.b, f)); u, h = (float(np.interp(f, s.s, x)) for x in s.wh); d = l * np.cos(q) * u + b * np.sin(q) * h; n = uni(l * np.cos(q) / max(u, 1e-4) + b * np.sin(q) / max(h, 1e-4)); return s.em(s.C, f) + d + n * folga * s.P.K, n
    def selo(s, f, w, r): c, n = s.pele(f, w, -1.); selo(s.P, s.osso(f), c, n, r)
    def argola(s, f, larg, cor, folga=2., voltas=1):
        """Aro em volta do braco."""
        K = s.P.K; c, t = s.em(s.C, f), uni(s.em(s.T, f)); u, h = (float(np.interp(f, s.s, x)) + folga * K for x in s.wh); r = max(u, h) if abs(u - h) < 3 * K else None
        for i in range(voltas): x = (i - (voltas - 1) / 2) * larg * .9; s.P.m.tubo(s.osso(f), [(*(c + t * (x + e * larg / 2) * K), u * q, h * q) for e, q in ((-1, .93), (-.55, 1.05), (.55, 1.05), (1, .93))], cor, 11, tuple(uni(s.em(s.b, f))), True, 1.2, tampa=False, tang=[tuple(t)] * 4)
def selo(P, o, c, n, r, par=True, cor=(CR, CRE)):
    """Selo redondo de corda: aro e trama em xis."""
    c, n = V(*c), uni(V(*n)); u = uni(np.cross(V(.1, 1, .05), n)); v = np.cross(n, u); K = P.K; L = r * K
    def f(t): d = np.stack([abs(t.x) if par else t.x, t.y, t.z], -1) - c; a, b = d @ u / L, d @ v / L; q = np.hypot(a, b); t.cor(cor[0]); t.cor(cor[1], t.n[..., 1] < -.5); g = (q < .66) & (np.minimum(abs(abs(a + b) - .30), abs(abs(a - b) - .30)) < .055); t.cor(RISCO, (abs(q - .70) < .05) | g); return t.img
    P.m.tubo(o, [(*(c + n * h * r / 9 * K), L * q, L * q) for h, q in ((-2, .94), (1.6, 1), (3.2, .88), (4, .5), (4.3, 0))], f, 14, tuple(v), par, 3., livre=True, tampa=False, tang=[tuple(n)] * 5)
def rabicho(P, ossos, L, r, d, sobe, cores=(roxo, creme)):
    """Corda por L = [(a, X, Y)] dividida nos ossos dados (o ultimo leva a nadadeira); d = comprimento da nadadeira em (a, X); sobe = (altura da ponta de cima, descida da de baixo)."""
    M = Molde(P.m, P.R); Q = SV(L, 3); k = len(ossos) - 1; c = np.linspace(0, len(Q) - 1, k + 1).astype(int); q_ = [P.p(*q) for q in Q]; corda2(P, tuple((ossos[i], q_[c[i]:c[i + 1] + 1]) for i in range(k)), r, cores)
    B = np.array(L[-1], float); D = np.array((*d, 0.)); M.fio(ossos[-1], [B - D * .06, B + D * .05], r * 1.25, creme, False, 8); up, dn = sobe
    A_ = SV([(.02, .10), (.24, .52), (.60, .90), (1.06, 1.0)], 3); B_ = SV([(.02, -.12), (.30, -.16), (.62, -.44), (.94, -1.0)], 3); G = []
    for a, b in zip(A_, B_):
        l = []
        for x in np.linspace(0, 1, 7): q = a * (1 - x) + b * x; s = q[0] - .27 * np.sin(np.pi * x) * a[0] ** 2.2; l.append(P.p(*(B + D * s - np.array((0, 0, 1.)) * (q[1] * (up if q[1] > 0 else dn)))))
        G.append(l)
    n = np.cross(V(d[0], 0, -d[1]), V(0, 1, 0))
    def f(t): t.cor(RO); t.cor(ROE, t.r < .14); q = (t.c > .60 - .10 * np.sin(np.pi * t.r)) & (t.r > .10) | anzol(t.r * 2.2, t.c * 1.3, 1.30, .66, .42, False); t.cor(CR, q); t.cor(CRE, q & (t.r < .22)); return t.img
    chapa(P.m, ossos[-1], G, 2.6 * P.K, f, tuple(uni(n)), False, 2.6)
def no_redondo(P, o, c, R, r, cor):
    """No de corda em bola: seis gomos redondos em volta de um miolo."""
    a, X, Y = c; esfera(P, o, c, R * .95, cor, False, 10, 7)
    for i in range(6): g = np.pi / 6 + i * np.pi / 3; esfera(P, o, (a + R * .78 * np.cos(g), X - R * .30 * (-1) ** i, Y - R * .78 * np.sin(g)), r, cor, False, 9, 6)
def aneis(P, o, G, cor, dens=2.4, passo=4):
    """Pele fechada por aneis G [linha][coluna] = (a, X, Y); t.r = linha de 0 a 1."""
    G = np.array([[P.p(*q) for q in l] for l in G], float); c = tuple(G.mean((0, 1)))
    for i in range(0, G.shape[1] - 1, passo):
        g = G[:, i:i + passo + 1]; y = np.r_[0, np.cumsum(np.linalg.norm(np.diff(g, axis=0), axis=2).max(1))]; y /= y[-1]
        def f(t, y=y): t.r = np.interp(t.v, y, np.linspace(0, 1, len(y))); return cor(t)
        couro(P.m, [o], g, np.ones((*g.shape[:2], 1)), f, dens, c); P.m.pecas[-1].update(par=False, livre=True)
def anima_polvo(m, H, n=4, g=1., mexe={}, tempos={}, golpe=1., queda=24, cab=1.):
    """Oito bracos em par (ten1 embaixo na frente, ten4 atras): respira ondulando, anda remando, ergue os bracos e bate, tomba de lado."""
    def b(i, a=0, b_=None, c=None, l=(1, -1)):
        r = {}; a, b_, c = (q if isinstance(q, tuple) else (0, 0, q or 0) for q in (a, b_, c))
        for e, s in zip('ED', (1, -1)):
            if s in l: r.update({f'ten{i}{k}_{e}': (x, y * s, z * s) for k, (x, y, z) in zip('abc', (a, b_, c))})
        return r
    J = lambda *q: {k: v for d in q for k, v in d.items()}; tem = range(1, n + 1)
    def flui(f, k=1, w=1.): return J(*(b(i, w * (1.2 + .9 * i) * g * S(f, k, .13 * i), w * (2 + i) * g * S(f, k, .13 * i - .14), w * (4 + 1.6 * i) * g * S(f, k, .13 * i - .28)) for i in tem))
    esp = lambda f: {'corpo': (1.2 * S(f, 1, .1), 0, 1.4 * S(f, 1, .25)), 'cabeca': (-1.8 * cab * S(f, 1, -.1), 3 * cab * S(f, 1, .3), 0), **flui(f)}
    def anda(f):
        r = {'corpo': (5 + 2 * S(f, 2), 5 * S(f), 3.5 * S(f, 1, .25)), 'cabeca': (-4 * cab, -4 * cab * S(f), 0), **flui(f, 2, .8)}
        for e, s in ((1, 0.), (-1, .5)):
            for i, d in ((1, 0.), (2, .5)): p = f + s + d; o, sb = S(p), max(0., S(p, 1, .25)); r.update(b(i, (13 * o, 0, 5 * sb) if i == 1 else (0, 15 * o, 13 * sb), (-6 * sb, 0, 4 * sb), (0, 0, -9 * sb), (e,)))
        return r
    Z = esp(0); arma = {'corpo': (-9, 0, 0), 'cabeca': (4 * cab, 0, 0), 'pos': (0, 0, -.05 * H), **b(1, (-26 * golpe, 0, 14), (-16, 0, 6), -10), **b(2, (0, -10, 38 * golpe), 14, 16), **b(3, 20, 12, 14), **b(4, 10, 8, 10)}; fundo = {**arma, 'corpo': (-12, 0, 0), **b(2, (0, -12, 46 * golpe), 18, 22)}
    bate = {'corpo': (13, 0, 0), 'cabeca': (-9 * cab, 0, 0), 'pos': (0, 0, .13 * H), **b(1, (-16, 0, 4), (10, 0, 0), 0), **b(2, (0, -46 * golpe, -8), (0, -18, -6), -14), **b(3, (0, -14, -10), -8, -10), **b(4, -8, -8, -8)}
    at = cena((0, Z), (.26, arma), (.38, fundo), (.47, bate, 'bate'), (.54, {**bate, 'corpo': (9, 0, 0)}), (.61, bate, 'bate'), (.82, {'corpo': (-3, 0, 0), 'pos': (0, 0, .04 * H), **flui(.2)}), (1, Z))
    leva = {'corpo': (-13, 8, 8), 'cabeca': (-8 * cab, -8 * cab, 5), 'pos': (0, 0, -.08 * H), **b(1, 16, 10, 12), **b(2, 20, 12, 14), **b(3, 16, 12, 12), **b(4, 12, 10, 10)}; dobra = {'corpo': (8, -3, -5), 'cabeca': (6 * cab, 4, -4), 'pos': (0, 0, -.05 * H), **b(1, -5, -6, -8), **b(2, -6, -8, -10), **b(3, -12, -10, -12), **b(4, -12, -10, -12)}
    da = cena((0, Z), (.13, leva, 'bate'), (.24, {**leva, 'corpo': (-11, 6, 10)}), (.48, dobra), (1, Z))
    def vit(f): h, q = pula(f); a = S(f, 2, .1); return {'corpo': (-6 * h + 5 * q, 0, 6 * S(f)), 'cabeca': (-7 * h * cab, 0, 5 * S(f)), 'salto': .12 * H * h, **b(1, 10 * h - 3 * q, 8 * h, 14 * h), **b(2, 26 * h - 4 * q, 12 * h + 4 * a, 18 * h), **b(3, 18 * h - 6 * q, 10 * h + 6 * a, 14 * h), **b(4, 12 * h - 6 * q, 8 * h + 6 * a, 12 * h)}
    C = {'corpo': (-5, 0, queda * .6), 'cabeca': (4 * cab, 0, 9 * cab), 'pos': (-.02 * H, 0, 0), **b(1, (40, 0, 34), (16, 0, 10), 8), **b(2, (0, 16, 6), -8, -12), **b(3, -24, -14, -16), **b(4, -46, -20, -18)}
    mole = {'corpo': (4, 0, -9), 'cabeca': (8 * cab, 0, -8 * cab), **b(1, 8, 4, 0), **b(2, 6, -4, -6), **b(3, -12, -8, -10), **b(4, -16, -12, -12)}
    qu = cena((0, Z), (.08, leva, 'bate'), (.24, mole), (.38, {**mole, 'corpo': (5, 0, 8), 'cabeca': (6, 0, 8)}), (.55, {**C, 'cabeca': (0, 4, 2)}, 'cai'), (.62, {**C, 'corpo': (-3, 0, queda * .45), **b(1, (36, 0, 29), (12, 0, 6), 4)}, 'bate'), (.71, C, 'cai'), (1, C))
    return fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), mexe, {}, dict(espera=2.6, andar=1., ataque=1.25, dano=.9, vitoria=1.4, queda=2.), tempos)
