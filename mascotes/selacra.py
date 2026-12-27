"""Pecas da linha Selacrabio (391, 392): faixa de pano em volta do membro, tira que segue a pele, amarra e no de quatro bolas, canhao de lacre, corda de dois cordoes, medalha com fitas e pe em cupula. Medidas em pontos da ficha (a, X, Y)."""
import numpy as np
from lowpoly import V, uni
from cavaleiro_vivo import *
from feras import *
from vivo import *
from tiras import SV
_TU, _RX, _OU, _CR, _NO = ('0c8c8a', '075f62'), ('661a4c', '430e33'), ('f8ac3e', 'c27c22'), ('fde2c2', 'd8b292'), ('18b8b2', '0c8482')
tur, roxo, ouro, creme, nozes = (dupla(*c) for c in (_TU, _RX, _OU, _CR, _NO)); TU, TUE, RX, RXE, OU, OUE, CR, CRE, NZ, NZE = map(c1, (*_TU, *_RX, *_OU, *_CR, *_NO)); BREU, TINTA = c1('2c0822'), c1('1a0a18')
def banda(P, o, c, d, r, w, cor=creme, par=True, rz=None, h=2.6, n=12, frente=(0, 0, 1)):
    """Volta de faixa: anel de largura w em torno de c, no rumo d (inclinado = faixa cruzada); r de lado, rz de frente."""
    d, c, K = uni(V(*d)), V(*P.p(*c)), P.K; rz = r if rz is None else rz
    P.m.tubo(o, [(*(c + d * x * K), (r + e) * K, (rz + e) * K) for x, e in ((-w / 2, -3), (-w / 2 + .6, h), (w / 2 - .6, h), (w / 2, -3))], cor, n, frente, par, 1.2, tampa=False, livre=not par)
def anel(P, o, c, d, L, cor, par=True, n=10, frente=(0, 0, 1), metros=False, dens=1.2):
    """Peca torneada: L = [(altura no rumo d, raio)]."""
    d, K = uni(V(*d)), P.K; c = V(*c) if metros else V(*P.p(*c)); P.m.tubo(o, [(*(c + d * x * K), r * K, r * K) for x, r in L], cor, n, frente, par, dens, tampa=False, livre=not par, tang=[tuple(d)] * len(L))
def duas_voltas(P, o, c, d, r, cor=nozes, par=True, frente=(0, 0, 1), metros=False): anel(P, o, c, d, [(x * r, q * r) for x, q in ((-.80, .6), (-.62, 1), (-.16, 1), (0, .8), (.16, 1), (.62, 1), (.80, .6))], cor, par, 9, frente, metros)
def flor(P, o, c, r, u=(1, 0, 0), v=(0, 1, 0), par=True):
    c, u, v = V(*P.p(*c)), V(*u), V(*v); [elip(P.m, o, tuple(c + (u * a + v * b) * r * .86 * P.K), (r * P.K,) * 3, nozes, par, 6) for a, b in ((1, 1), (-1, 1), (1, -1), (-1, -1))]
def cruz(P, o, L, w, na, cor=creme, h=2.6, dens=1.6, olha=(0, 0, 1), par=False, n=3):
    """Tira que segue a pele: L = [(a, Y)], na(a, Y, folga) = ponto em metros, w = meia largura."""
    Q = SV(L, n); T = np.gradient(Q, axis=0); T /= np.hypot(*T.T)[:, None]; W = np.broadcast_to(w, len(Q)); return chapa(P.m, o, [[V(*na(q[0] - t[1] * k * f, q[1] + t[0] * k * f, h if abs(f) < 1 else h - 1)) for f in (-1, -.5, 0, .5, 1)] for q, t, k in zip(Q, T, W)], 2.6 * P.K, cor, olha, par, dens)
selo, fundo = dupla(*_OU, -.75), dupla(*_TU, -.85)
def canhao(P, o, L, R, casca, lacre, blocos=(20, 92, 164, 236, 308), boca='mao'):
    """Antebraco-canhao par: L = [(a, X, Y, raio)] do cotovelo ate a boca; lacre = (face do lado E, face do lado D), cada uma 'lacre', 'furo' ou 'barra'. Devolve (centro da boca, rumo)."""
    m, K = P.m, P.K; Q = SV(L, 2); C = np.array([P.p(*q[:3]) for q in Q]); w = uni(C[-1] - C[-3]); c = C[-1]; f = uni(np.cross(w, V(1, 0, 0))); f = f if f[1] > 0 else -f; l = np.cross(f, w); l = l if l[0] > 0 else -l
    m.tubo(o, [(*q, r * K, r * K) for q, r in zip(C, Q[:, 3])], casca, 13, tuple(f), True, 1.4, tampa=False)
    anel(P, boca, c, w, [(-11, R * .80), (-10, R), (6, R), (8, R * .95), (8, R * .82), (3, R * .79)], ouro, True, 16, tuple(f), True)
    for g in np.radians(blocos):
        e = l * np.sin(g) + f * np.cos(g); t = np.cross(w, e); q = lambda x, y, z: c + (w * x + e * y + t * z) * K
        chapa(m, boca, [[q(-13, R - 3, z), q(-13, R + 5, z), q(9, R + 5, z), q(11, R + 1, z), q(11, R - 11, z)] for z in (-R * .16, R * .16)], 5 * K, ouro, tuple(w + e), True, 1.2)
    for s, k in ((1, lacre[0]), (-1, lacre[1])):
        E = V(s, 1, 1); O = boca + ('_E' if s > 0 else '_D'); a, b, u, v = c * E, w * E, f * E, l * E; pt = lambda x, y, h: a + (v * x + u * y) * R * K + b * h * K
        if k == 'furo': m.tubo(O, [(*(a + b * h * K), r * R * K, r * R * K) for h, r in ((3, .80), (3.4, .54), (1, .50))], roxo, 16, tuple(u), livre=True, dens=1.6, tampa=False); m.tubo(O, [(*(a + b * h * K), r * R * K, r * R * K) for h, r in ((2.6, .53), (-16, .48), (-16.5, 0))], lambda t: t.cor(BREU).img, 16, tuple(u), livre=True, tampa=False)
        else: m.tubo(O, [(*(a + b * h * K), r * R * K, r * R * K) for h, r in ((3, .80), (3.4, .60), (3.6, 0))], fundo, 16, tuple(u), livre=True, dens=1.6, tampa=False)
        if k == 'lacre':
            for z in (1, -1):
                y = np.linspace(-1, 1, 11) * .97; chapa(m, O, [[pt(z * (.045 + (.62 * np.sqrt(1 - j * j) - .045) * r) if .62 * np.sqrt(1 - j * j) > .045 else z * .045, j * .62, 9 - 1.6 * r ** 3) for j in y] for r in (0, .5, 1)], 6 * K, selo, tuple(b), False, 1.4)
        if k == 'barra': chapa(m, O, [[pt(x, y, 7) for y in np.linspace(-.80, .80, 5)] for x in (-.075, .075)], 4 * K, selo, tuple(b), False, 1.4)
    return c, w
def corda2(P, trechos, r, cores=(tur, roxo)):
    """Corda de dois cordoes: trechos = [(osso, [pontos em metros])]."""
    K, k = P.K, 0
    for o, L in trechos:
        L = [V(*q) for q in L]; D = np.r_[0, np.cumsum([np.linalg.norm(y - x) for x, y in zip(L, L[1:])])]; at = lambda s: V(*[np.interp(s, D, [q[i] for q in L]) for i in range(3)]); n = max(2, round(D[-1] / (1.5 * r * K)))
        for j in range(n): x, y = at(D[-1] * max(0, j - .28) / n), at(min(D[-1], D[-1] * (j + 1.2) / n)); d = uni(y - x); l = uni(np.cross(d, V(1, .1, .05) if abs(d[0]) < .7 else V(0, .3, 1))) * r * .74 * K; k += 1; P.m.tubo(o, [(*(x + (y - x) * q + l * (2 * q - 1)), r * w * K, r * w * K) for q, w in ((-.30, .36), (.10, .74), (.5, .88), (.90, .74), (1.30, .36))], cores[k % 2], 7, (1, .1, 0), tampa=False, livre=True)
def medalha(P, o, c, olha, R, fitas, larg=8):
    """Medalha de argola dourada; fitas = pontas (a, X, Y) das duas fitas creme."""
    m, K = P.m, P.K; C, w = V(*P.p(*c)), uni(V(*olha)); u = uni(np.cross(V(0, 1, 0), w))
    m.tubo(o, [(*(C + w * h * K), r * R * K, r * R * K) for h, r in ((-4.4, .76), (-5, 1), (5, 1), (4.4, .76))], ouro, 18, (0, 1, 0), livre=True, tampa=False)
    def f(t): d = np.stack([t.x, t.y, t.z], -1) - C; x = d @ u / (R * K); q = np.hypot(x, d[..., 1] / (R * K)); t.cor(RX); t.cor(OU, (q < .58) & (abs(x) > .09)); return t.img
    for s in (1, -1): chapa(m, o, [[C + w * s * 3 * K + (u * x * .80 * np.cos(g) + V(0, 1, 0) * .80 * np.sin(g)) * R * K for x in (-1, -.5, 0, .5, 1)] for g in np.radians(np.linspace(-90, 90, 9))], 1.5 * K, f, tuple(w * s), False, 3.)
    for i, q in enumerate(fitas): a = np.array((c[0], c[1], c[2] + R * .9)); b = np.array(q, float); lamina(m, o, [(*P.p(*(a + (b - a) * t + np.array((0, 0, 0)))), k * larg * K) for t, k in ((0, .45), (.4, .9), (.78, 1.1), (1, .04))], 2.6 * K, creme, tuple(w + V(0, 0, .01 * i)), .4 * K, False, 1.4)
def pe_(P, o, a, X, Y0, Y1, rx, rz, faixa=.15):
    """Pe em cupula: turquesa com faixa dourada no meio e bloco dourado no calcanhar."""
    h = Y1 - Y0; K = P.K
    def f(t):
        x, z = (abs(t.x) / K - a) / rx, (X - P.R.X(t.z)) / rz; t.cor(TU); t.cor(TUE, (z < -.1) & (x < 0) | (t.n[..., 0] * np.sign(t.x) < -.62)); g = (abs(x) < faixa) & (z > -.1) | (z < -.42) | (P.R.Y(t.y) > Y1 - h * .13); t.cor(OU, g); t.cor(OUE, g & ((t.n[..., 0] * np.sign(t.x) < -.5) | (z < -.42) & (x < 0))); return t.img
    P.m.tubo(o, [(*P.p(a, X + rz * .10 * (1 - y), Y1 - h * y), rx * w * K, rz * w * K) for y, w in ((1, .40), (.93, .62), (.72, .80), (.42, .93), (.12, 1), (0, .98))], f, 16, (0, 0, 1), True, 2.)
