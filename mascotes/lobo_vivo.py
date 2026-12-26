"""Lobos em pe feitos pela ficha (093, 130 e 131), em cor chapada: punho, pata de quatro dedos com garra, placa em volta do membro, manto em pontas, trancado e flamula de pegada.
p(a, X, Y) = ponto da ficha em pontos da regua (a = distancia do meio) e K = metros por ponto."""
import numpy as np
from lowpoly import V, uni
from corpos import *
from cenas import *
from armadura import *
from vivo import *
from canino_vivo import *
from chas_vivo import tronco_
from potro import perna, mecha, cabeca
from voo import poli
from etrusco import tranca
def dupla(cor, sombra, y=-.25):
    a, b = c1(cor), c1(sombra); return lambda t: (t.cor(a), t.cor(b, t.n[..., 1] < y), t.img)[-1]
def volta(t, g):
    """Quanto a pele de um membro (potro.perna) olha para o angulo g: 0 = frente, 90 = lado de fora, 180 = costas."""
    return np.cos(t.u * 2 * np.pi - np.radians(g))
def punho(m, o, c, K, e, palma, dedo):
    """Par de maos fechadas em volta de um cabo no eixo z; c do lado +x."""
    c = V(*c); k = K * e; elip(m, o, tuple(c + V(-2, 5, 0) * k), (13 * k, 15 * k, 17 * k), palma, True, 10)
    for i in range(4): elip(m, o, tuple(c + V(7, -7, 14 - 9.5 * i) * k), (10 * k, 9 * k, 5.4 * k), dedo, True, 7)
    elip(m, o, tuple(c + V(-8, -2, 14) * k), (8 * k, 6 * k, 10 * k), dedo, True, 7)
def patas(m, p, K, a, X0, X1, topo, chao, w, pele, unha, abre=.10):
    """Pe de lobo: calcanhar em X0, ponta das garras em X1, quatro dedos."""
    z0, z1 = p(0, X0, 0)[2], p(0, X1, 0)[2]; L = z1 - z0; h = p(0, 0, topo)[1] - p(0, 0, chao)[1]; x = a * K; w = w * K; H = (0, 1, 0)
    m.tubo('pe', [(x, h * .42, z0 + L * .02, w * .46, h * .40), (x, h * .56, z0 + L * .20, w * .64, h * .55), (x, h * .52, z0 + L * .44, w * .84, h * .50), (x, h * .36, z0 + L * .64, w * .86, h * .34)], pele, 12, H, True)
    for i in range(4):
        d = i - 1.5; dx = d * w * .48; zz = z0 + L * (.80 - .035 * d * d); g = V(d * abre, 0, 1)
        m.tubo('pe', [(x + dx * .82, h * .44, zz - L * .30, w * .24, h * .30), (x + dx * .95, h * .42, zz - L * .10, w * .27, h * .38), (x + dx, h * .32, zz, w * .25, h * .31), (x + dx, h * .24, zz + L * .05, w * .14, h * .18)], pele, 8, H, True)
        b = V(x + dx, h * .30, zz + L * .01); m.tubo('pe', [(*b, w * .15, h * .17), (*(b + g * L * .09 - V(0, h * .06, 0)), w * .11, h * .13), (*(b + g * L * .19 - V(0, h * .27, 0)), 0, 0)], unha, 6, H, True, tampa=False)
def meia(m, p, K, osso, L, ang, esp, pinta, n=11, dens=1.3):
    """Placa em volta do membro: L = [(a, X, Y, raio, bico para baixo na frente)]; ang = (de, ate) em graus, 0 = frente, 90 = lado de fora."""
    chapa(m, osso, [[V(*p(a, X, Y)) + V(r * np.sin(g), -b * max(0, np.cos(g)) ** 2, r * 1.06 * np.cos(g)) * K for g in np.radians(np.linspace(*ang, n))] for a, X, Y, r, b in L], esp * K, pinta, (1, 0, 0) if ang[0] + ang[1] > 60 else (0, 0, 1), True, dens)
def placa_(cor, sombra, barra, barra2, w=.13, bc=.09):
    """Placa de barra clara nas quatro beiras; o avesso fica na sombra."""
    a, b, c, d = map(c1, (cor, sombra, barra, barra2))
    def f(t): e = t.c > .5; t.cor(a); t.cor(b, e); q = (t.r < w) | (t.r > 1 - w) | (t.c < bc) | (t.c > 1 - bc); t.cor(c, q); t.cor(d, q & e); t.cor(d, t.c > .995); return t.img
    return f
def folha_(cor, sombra, barra=None, barra2=None, w=.20):
    """Lamina de duas aguas, com ou sem barra."""
    a, b = c1(cor), c1(sombra)
    def f(t):
        e = t.c > .5; t.cor(a); t.cor(b, e)
        if barra: q = (abs(t.c - .5) > .5 - w) | (t.r > .86); t.cor(c1(barra), q); t.cor(c1(barra2), q & e)
        return t.img
    return f
def petala(m, p, K, o, L, pinta, olha, par=True, esp=5, dobra=8, dens=1.2): lamina(m, o, [(*p(a, X, Y), max(w, .5) * K) for a, X, Y, w in L], esp * K, pinta, olha, dobra * K, par, dens)
def manto(m, p, K, osso, C, esp, cor, sombra, barra, barra2, avesso, w=.17, dens=1.5, marca=None, risca=.055):
    """Pano em pontas: C = colunas da frente para tras, cada uma [gola, meio, barra] em (a, X, Y); colunas impares sao as pontas."""
    n = len(C) - 1; G = [[V(*p(*c[i])) for c in C] for i in range(len(C[0]))]; a, b, c, d, e = map(c1, (cor, sombra, barra, barra2, avesso))
    def f(t):
        s = (t.c * n) % 2; esc = s > 1; t.cor(a); t.cor(b, esc); q = (t.r > 1 - w) | (t.c < risca) | ((np.minimum(s, 2 - s) < .13) & (t.r > .45)); t.cor(c, q); t.cor(d, q & esc)
        if marca: marca(t, c)
        t.cor(e, t.c > .995); return t.img
    chapa(m, osso, G, esp * K, f, (.4, 1, -.3), True, dens)
def rabo_(m, P, r, pinta, corte=2):
    """Trancado em cauda1 e cauda2."""
    P = [V(*q) for q in P]; m.osso('cauda1', 'quadril', P[0]); m.osso('cauda2', 'cauda1', P[corte]); tranca(m, 'cauda1', P[:corte + 1], r, pinta, r * 1.7); tranca(m, 'cauda2', P[corte:], r, pinta, r * 1.7)
def flama(m, o, topo, L, W, giro, fundo, barra, tinta, deita=0.):
    """Flamula de pegada pendurada em topo; giro abre para quem olha de lado, deita inclina para fora."""
    g, h = np.radians(giro), np.radians(deita); n, u0 = V(np.cos(g), 0, -np.sin(g)), V(np.sin(g), 0, np.cos(g)); v = V(0, -np.cos(h), 0) + u0 * np.sin(h) * -1; u = uni(np.cross(v, n)); o_ = V(*topo); P = [(-W * .25, 0), (W * .25, 0), (W, L * .42), (W * .82, L), (-W, L * .72)]; me = L * .5; F, B, T = c1(fundo), c1(barra), c1(tinta)
    m.placa(o, [o_ + u * a * 1.12 + v * (me + (b - me) * 1.08) for a, b in P], lambda t: t.cor(T).img, lambda t: t.cor(T).img, tuple(n), False, .8, livre=True)
    def pt(t):
        d = t.p - o_; x, y = d @ u, d @ v; t.cor(F); t.cor(B, y > L * (.78 + .14 * x / W)); c = L * .50; q = W * .30; t.cor(B, (x / q / 1.25) ** 2 + ((y - c - q * .5) / q) ** 2 < 1)
        for k, h_ in ((-1.5, -.45), (-.55, -1.15), (.55, -1.15), (1.5, -.45)): t.cor(B, ((x - k * q) / (q * .42)) ** 2 + ((y - c - h_ * q) / (q * .56)) ** 2 < 1)
        return t.img
    for s in (1, -1): m.placa(o, [o_ + u * a + v * b + n * .004 * s for a, b in P], pt, None, tuple(n * s), False, 2.4, livre=True)
def aneis(m, osso, P, i, r, pinta, par=True):
    """No em volta de um cano, no ponto i da linha P."""
    T = uni(V(*P[min(i + 1, len(P) - 1)]) - V(*P[max(i - 1, 0)])); q = V(*P[i]); m.tubo(osso, [(*(q + T * r * y), r * k, r * k) for y, k in ((-.8, .8), (-.5, 1), (.5, 1), (.8, .8))], pinta, 7, (.1, .2, 1), par, livre=not par)
