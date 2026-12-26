"""Guerreiros esguios feitos pela ficha (030, 033 e 184), em cor chapada: mao de dedos soltos, punho de um lado so, placa em volta do braco e fio de corda.
p(a, X, Y) = ponto da ficha em pontos da regua (a = distancia do meio) e K = metros por ponto."""
from lobo_vivo import *
from chas_vivo import cranio
from feras import no
def dedos(m, c, K, e, s, palma, dedo, unha=None, par=False, n=4):
    """Mao caida de dedos soltos: c = punho; s = lado (+1 ou -1); unha pinta a garra da ponta."""
    c = V(*c); k = K * e; o = 'mao' if par else 'mao_' + ('E' if s > 0 else 'D'); q = lambda x, y, z: tuple(c + V(s * x, y, z) * k); L = not par
    m.tubo(o, [(*q(0, 4, 0), 11 * k, 14 * k), (*q(4, -14, 2), 11 * k, 18 * k), (*q(4, -28, 4), 9 * k, 16 * k)], palma, 9, (0, 0, 1) if 0 else None, par, livre=L) if 0 else elip(m, o, q(3, -12, 2), (11 * k, 19 * k, 17 * k), palma, par, 9)
    for i in range(n):
        z = (n - 1) / 2 - i; z0, z1 = 9.5 * z * 4 / n + 3, 13 * z * 4 / n + 6; r = 5.2 * (4 / n) ** .5; f = 1 - .10 * abs(z)
        m.tubo(o, [(*q(5, -22, z0), r * k, r * k), (*q(11, -22 - 18 * f, z1), r * .98 * k, r * .98 * k), (*q(6, -22 - 34 * f, z1 + 2), r * .72 * k, r * .72 * k)] + ([] if unha else [(*q(3, -22 - 40 * f, z1 + 3), r * .3 * k, r * .3 * k)]), dedo, 7, (0, 0, 1), par, livre=L)
        if unha: m.tubo(o, [(*q(7, -22 - 30 * f, z1 + 2), r * .80 * k, r * .80 * k), (*q(2, -22 - 41 * f, z1 + 4), r * .5 * k, r * .5 * k), (*q(-5, -22 - 50 * f, z1 + 6), 0, 0)], unha, 6, (0, 0, 1), par, livre=L, tampa=False)
    m.tubo(o, [(*q(-5, -4, 12), 5.6 * k, 5.6 * k), (*q(-11, -18, 21), 5.2 * k, 5.2 * k), (*q(-9, -30, 26), 3.2 * k, 3.2 * k)], dedo, 7, (0, 0, 1), par, livre=L)
    if unha: m.tubo(o, [(*q(-10, -26, 24), 4 * k, 4 * k), (*q(-6, -40, 30), 0, 0)], unha, 6, (0, 0, 1), par, livre=L, tampa=False)
def fecha(m, c, K, e, s, palma, dedo):
    """Mao fechada de um lado so, em volta de um cabo no eixo z."""
    c = V(*c); k = K * e; o = 'mao_' + ('E' if s > 0 else 'D'); elip(m, o, tuple(c + V(-2 * s, 5, 0) * k), (13 * k, 15 * k, 17 * k), palma, False, 10)
    for i in range(4): elip(m, o, tuple(c + V(7 * s, -7, 14 - 9.5 * i) * k), (10 * k, 9 * k, 5.4 * k), dedo, False, 7)
    elip(m, o, tuple(c + V(-8 * s, -2, 14) * k), (8 * k, 6 * k, 10 * k), dedo, False, 7)
def cano(m, p, K, o, A, B, L, ang, esp, pinta, n=11, dens=1.5):
    """Placa em volta de um osso inclinado: L = [(posicao 0..1, raio, bico para cima)]; 0 grau = frente, 90 = lado de fora."""
    A, B = V(*p(*A)), V(*p(*B)); w = uni(B - A); u = uni(V(0, 0, 1) - w * w[2]); v = np.cross(w, u); v = v if v[0] > 0 else -v; me = np.radians(sum(ang) / 2)
    chapa(m, o, [[A + (B - A) * k + (v * np.sin(g) + u * np.cos(g)) * r * K - w * b * K * max(0, np.cos(g - me)) ** 2 for g in np.radians(np.linspace(*ang, n))] for k, r, b in L], esp * K, pinta, (1, 0, .3), True, dens)
def fio(m, o, P, r, pinta, par=True): friso(m, o, [V(*q) for q in P], r, pinta, par, 5)
