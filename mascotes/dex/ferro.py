"""Kit da familia da Ferruguelra (997 a 1000): gomo de armadura, porca sextavada com furo, garra, colar com rebites, leque de nervuras e pano com furo de verdade. a = lado, Y para baixo, z para a frente."""
from cera import *
from palha import chifre as chifre_
from manta import losango
def gomo(A, tag, a, b, r0, r1, par=True, n=9, bojo=1.07, r2=1., fim=.30, p=.70):
    """Segmento de armadura de a ate b: barril com as pontas fechadas, que encaixa no vizinho e deixa a junta marcada."""
    a, b = V(*a), V(*b); T = np.linalg.norm(b - a); torno(A, tag, a, [(-.10 * T, r0 * fim), (-.03 * T, r0 * p), (.10 * T, r0 * .95), (.34 * T, (r0 * .66 + r1 * .34) * bojo), (.66 * T, (r0 * .34 + r1 * .66) * bojo), (.90 * T, r1 * .93), (1.03 * T, r1 * p), (1.09 * T, r1 * fim)], b - a, n, par, r2)
def gomos(A, tag, L, n=14, **k):
    """Corrente de segmentos: L = (a, Y, z, raio); cada um entra no seguinte."""
    for a, b in zip(L, L[1:]): gomo(A, tag, a[:3], b[:3], a[3], b[3] * .96, False, n, **k)
def garra(A, tag, L, n=6, liso=2): chifre_(A, L, n, tag, liso)
def espinho(A, tag, L, par=True, n=8, liso=2, cima=(0, -1, .01)): tronco(A, tag, L, n, par, liso, cima)      # ponta de lamina: L = (a, Y, z, meia largura, meia altura)
def bola_(A, tag, c, r, par=True, n=10): c = V(*c); torno(A, tag, c, [(-r * np.cos(q), max(r * np.sin(q), .3)) for q in np.linspace(.05, np.pi - .05, 7)], BX, n, par)
def porca(A, tag, H, frente, fundo, furo, R, funda, c, quina=.90, chanfro=14):
    """Porca sextavada: H = [(a, Y)] de cima para baixo no lado +a (alto, quina, baixo); o furo redondo fica na face de cima de cada lado. furo = (posicao 0..1 na face, z)."""
    (x0, y0), (x1, y1), (x2, y2) = H; f = V(x1 - x0, y1 - y0); T = np.linalg.norm(f); f = f / T; nrm = V(f[1], -f[0]); s0 = T * furo[0]; k3 = np.arange(-3, 4)
    def lado(j):                                                            # j = linha: -3..3 passa pelo furo; fora disso a face e lisa
        L = [(x0, y0, None, 0.)]
        for i in k3:
            k = max(abs(i), abs(j)) if abs(j) <= 3 else 9
            if k == 9: L.append((*(V(x0, y0) + f * (s0 + R * i / 3)), None, 0.)); continue
            d = V(i, j) / (np.hypot(i, j) or 1); q = {3: R, 2: R * .80, 1: R * .40, 0: 0}[k]; h = {3: 0, 2: funda * .92, 1: funda, 0: funda}[k]; p = V(x0, y0) + f * (s0 + d[0] * q) - nrm * h; L.append((*p, furo[1] + d[1] * q, 1.))
        return L + [(x1, y1, None, 0.), (x2, y2, None, 0.)]
    G = []; zf, zt = (lambda Y: I(Y, *frente)), (lambda Y: I(Y, *fundo))
    def linha(j, k, z):
        q = lado(j); q = [(a, Y, z(Y) if zz is None else zz) for a, Y, zz, _ in q]; q = q + [(-a, Y, zz) for a, Y, zz in q[::-1]]; q.append(q[0]); return [(a * k, c + (Y - c) * k, zz) for a, Y, zz in q]
    G.append(linha(9, .01, lambda Y: zf(c) + 5)); G.append(linha(9, quina, lambda Y: zf(Y))); G.append(linha(9, 1, lambda Y: zf(Y) - chanfro))
    for j in k3[::-1]: G.append(linha(j, 1, lambda Y, j=j: furo[1] + R * j / 3))
    G.append(linha(9, 1, lambda Y: zt(Y) + chanfro)); G.append(linha(9, quina, lambda Y: zt(Y))); G.append(linha(9, .01, lambda Y: zt(c) - 12)); A.em(tag); A.grade(np.array(G), False)
def pano(A, tag, L1, L2, beira=0., furo=None, barriga=0., nu=7, nv=5, par=True, m=20):
    """Pano entre duas nervuras. beira > 0 = arco para fora, < 0 = recorte; furo = (u ao longo, v entre as nervuras, raio u, raio v): buraco de verdade."""
    P, Q = (curva(L, 6) for L in (L1, L2)); at = lambda C, u: np.stack([I(u, np.linspace(0, 1, len(C)), C[:, i]) for i in range(3)], -1); nn = uni(np.cross(P[-1] - P[0], Q[-1] - Q[0]))
    def F(u, v):
        w = u * (1 + beira * 4 * v * (1 - v)); X, Y = at(P, np.minimum(w, 1)), at(Q, np.minimum(w, 1)); k = np.maximum(w - 1, 0)[..., None]; return (X + (P[-1] - P[0]) * k) * (1 - v)[..., None] + (Y + (Q[-1] - Q[0]) * k) * v[..., None] + nn * (barriga * np.sin(np.pi * v) * np.sin(np.pi * np.minimum(u, .9)))[..., None]
    A.em(tag)
    if furo is None: A.grade(F(*np.meshgrid(np.linspace(0.02, 1, nu + 1), np.linspace(0, 1, nv + 1), indexing='ij')), par, 2); return
    u0, v0, ru, rv_ = furo; w = np.linspace(0, 2 * np.pi, m + 1); w[-1] -= .004; c, s = np.cos(w), np.sin(w); k = 1 / np.maximum(abs(c), abs(s)); U1, V1 = np.clip(.51 + .49 * c * k, .02, 1), np.clip(.5 + .5 * s * k, 0, 1); r = 1 + .12 * np.sin(3 * w + 1); U0, V0 = u0 + ru * c * r, v0 + rv_ * s * r
    A.grade(np.array([F(U1 + (U0 - U1) * t, V1 + (V0 - V1) * t) for t in (0, .4, .75, 1)]), par, 2)
def bico_(A, tag, L, n=2): losango(A, tag, L, n, False)
