"""Pecas de guerreiro alado de pipa: membrana em leque, haste com nos, punho em volta de cabo em pe e faixa em bico."""
from general_vivo import *
from vivo import elip
from feras import no
def misto(a, b, f): return np.array(a, float) * (1 - f) + np.array(b, float) * f
def bez(a, b, l, f):
    """Curva de a ate b; l = quanto o ponto de controle sai do meio."""
    a, b = np.array(a, float), np.array(b, float); c = (a + b) / 2 + np.array(l, float); return a * (1 - f) ** 2 + c * 2 * f * (1 - f) + b * f * f
def leque_(m, p, K, o, J, fora, sobe, pinta, olha=(0, 0, 1), esp=3, n=5, dens=1.4):
    """Membrana em leque: J = junta de onde saem as varetas; fora = pontos da beira de fora; sobe = barriga da ultima vareta."""
    k = len(fora) - 1; chapa(m, o, [[p(*bez(J, q, np.array(sobe, float) * i / k, f)) for i, q in enumerate(fora)] for f in np.linspace(.05, 1, n)], esp * K, pinta, olha, True, dens)
    return [[p(*bez(J, q, np.array(sobe, float) * i / k, f)) for f in np.linspace(.02, 1, 6)] for i, q in enumerate(fora)]
def haste(m, p, K, o, L, r, pinta, nos=(), rn=0, pn=None, par=True):
    """Cano por pontos em (a, X, Y); nos = indices com no de corda; r pode afinar: (inicio, fim)."""
    P = [V(*p(*q)) for q in L]; r = np.linspace(*r, len(P)) if np.ndim(r) else [r] * len(P); T = uni(np.gradient(np.array(P), axis=0))
    m.tubo(o, [(*q, a * K, a * K) for q, a in zip(P, r)], pinta, 7, (.13, .31, .94), par, livre=not par, tang=list(T))
    for i in nos: no(m, o, tuple(P[i]), rn * K, pn or pinta, tuple(T[i]), par, 8)
def punho_v(m, c, K, e, s, palma, dedo):
    """Mao fechada em volta de um cabo no eixo y, dedos para a frente."""
    c = V(*c); k = K * e; o = 'mao_' + ('E' if s > 0 else 'D'); elip(m, o, tuple(c + V(4 * s, 0, -4) * k), (15 * k, 20 * k, 14 * k), palma, False, 10)
    for i in range(4): elip(m, o, tuple(c + V((2 - abs(i - 1.5)) * s, 14 - 9.5 * i, 11) * k), (13 * k, 5.6 * k, 9 * k), dedo, False, 8)
    elip(m, o, tuple(c + V(-11 * s, 8, 6) * k), (6 * k, 11 * k, 9 * k), dedo, False, 7)
def pena_(m, p, K, o, L, cor, olha, par=True, dobra=8, esp=5, dens=1.3): petala(m, p, K, o, L, cor, olha, par, esp, dobra, dens)
