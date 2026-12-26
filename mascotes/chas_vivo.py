"""Pecas da familia Chaspiral crescida (Chavalsa e Chaspiral Imperial), em cor chapada: caracol facetado, cartola-xicara, maos, botas, rabiola de guizo e disco do cetro.
Todas recebem p(a, X, Y) = ponto da ficha em pontos da regua (a = distancia do meio) e K = metros por ponto."""
import numpy as np
from lowpoly import V, uni
from voo import *
from armadura import *
from vivo import *
from canino_vivo import *
from voo import rabiola
PE, PEE, RO, ROE, VD, VDE, AG, OU, OUE, AM, AME, BO, LG, TINTA = map(c1, ('ffe8cc', 'f0bf98', 'f4627a', 'c8364f', '1fa39f', '0f6f74', '9fe0cf', 'fbb22c', 'c97c10', '5a2a42', '38182a', '8e2740', 'f58a94', '2a0f16')); creme, rosa, verde, ouro, ameixa = duas(PE, PEE), duas(RO, ROE), duas(VD, VDE), duas(OU, OUE), duas(AM, AME)
XYZ = lambda t: np.stack([t.x, t.y, t.z], -1)
def caracol(m, o, c, r, n, esp, sent, vira=0.):
    """Cacho em tambor de oito lados com a espiral funda e facetada nas duas bocas."""
    c, n = V(*c), uni(V(*n)); u = uni(np.cross(V(0, 1, 0), n)); v = np.cross(n, u); u, v = u * np.cos(vira) + v * np.sin(vira), v * np.cos(vira) - u * np.sin(vira); A = np.arange(8) * np.pi / 4 + np.pi / 8
    def f(t):
        q = XYZ(t) - c; x, y, h = q @ u, q @ v, q @ n; d = np.max([x * np.cos(a) + y * np.sin(a) for a in A], 0) / r; g = np.arctan2(y, x * sent * np.sign(h + 1e-9)) / (2 * np.pi); e = abs(h) > esp * .80; t.cor(RO); t.cor(ROE, (t.n[..., 1] < -.35) | (e & (y < -r * .56))); ph = (d / .40 - g) % 1; t.cor(AM, e & (d < .72) & (ph < .50)); return t.img
    sem_espelho(m, o, 'cabeca', [(*(c + n * h * esp), r * k * 1.08, r * k * 1.08) for h, k in ((-1, 0), (-1, .84), (-.45, 1), (.45, 1), (1, .84), (1, 0))], f, 1.6, u, v, 8)
def cartola(m, p, K, c, eixo, copa, aba, alca, bicos, creme_aba):
    """c = (a, X, Y) da base; eixo = para onde a copa sobe; copa = [(altura, raio)]; aba = (meia largura, meio fundo, quanto os lados sobem, quanto a frente desce); alca = (a, X, Y, raio); bicos = [(giro, altura, meia largura)]."""
    b, e = V(*p(*c)), uni(V(*eixo)); l = uni(V(1, 0, 0) - e * e[0]); f = np.cross(l, e); f = f if f[2] > 0 else -f; h1, r1 = copa[-1]
    def cp(t): q = XYZ(t) - b; g = np.degrees(np.arctan2(q @ l, q @ f)); y = q @ e / K; t.cor(PE); t.cor(PEE, (g > 62) & (g < 130)); t.cor(VD, (g < -12) & (g > -88)); t.cor(VDE, (g < -50) & (g > -88)); t.cor(VD, (g > 130)); t.cor(AM, y < copa[0][0] + 8); t.cor(OU, y > h1 - 8); return t.img
    sem_espelho(m, 'cabeca', 'tronco', [(*(b + e * h * K), r * K, r * K) for h, r in copa], cp, 1.7, l, f, 12); m.tubo('cabeca', [(*(b + e * (h1 - d) * K), r * K, r * K) for d, r in ((0, r1), (0, r1 - 6), (16, r1 - 10), (16, 0))], lambda t: (t.cor(AM), t.cor(OU, t.v < .22), t.img)[-1], 12, (0, 0, 1), livre=True, tampa=False)
    W, Z, sobe, desce = aba; th = np.linspace(0, 2 * np.pi, 19)
    G = [[b + (l * W * q * np.sin(g) + f * Z * q * np.cos(g) + e * ((sobe * abs(np.sin(g)) ** 2.4 * q ** 3) - desce * np.cos(g) * q ** 2)) * K for g in th] for q in (.38, .66, .86, 1.)]
    chapa(m, 'cabeca', G, 6 * K, lambda t: (t.cor(PE if creme_aba else OU), t.cor(OU, t.r > .84), t.cor(AM if creme_aba else OUE, t.c > .995), t.cor(OU, (t.c > .995) & (t.r > .80)), t.img)[-1], tuple(e), False, 1.3)
    for g, h, w in bicos: d = l * np.sin(np.radians(g)) + f * np.cos(np.radians(g)); q = b + (e * (h1 - 5) + d * (r1 - 1)) * K; lamina(m, 'cabeca', [(*q, w * K), (*(q + (e * h * .5 + d * h * .12) * K), w * .5 * K), (*(q + (e * h + d * h * .3) * K), .001)], 5 * K, ouro, tuple(d), .004, False)
    a, X, Y, r = alca; q = V(*p(a, X, Y)); aro(m, 'cabeca', tuple(q), r * K, r * K, 6 * K, ouro, 12, (0, 0, 1))
def mao(m, o, c, d, K, s, aberta, par=False):
    """Mao de dedos finos: c = punho, d = para onde os dedos apontam."""
    c, d = V(*c), uni(V(*d)); z = V(0, 0, 1) - d * d[2]; z = uni(z); q = np.cross(d, z); elip(m, o, tuple(c + d * 12 * K), (12 * K, 16 * K, 13 * K), creme, False, 9)
    for i in range(4):
        b = c + d * 20 * K + z * (12 - 8 * i) * K; L = (30, 36, 33, 25)[i] * K; e = b + d * L + z * (10 - 9 * i) * K * .9 + q * s * 3 * K; pts = [b, (b + e) / 2 - q * s * 3 * K, e]; m.tubo(o, [(*x, r * K, r * K) for x, r in zip(pts, (4.6, 4.3, 1.4))], creme, 6, tuple(q), livre=True)
    b = c + d * 8 * K + z * 11 * K; e = b + d * 20 * K + z * 17 * K; m.tubo(o, [(*x, r * K, r * K) for x, r in zip((b, (b + e) / 2 + z * 3 * K, e), (5, 4.6, 1.4))], creme, 6, tuple(q), livre=True)
def punho(m, o, c, K, s):
    """Mao fechada em volta de um cabo que corre no eixo z."""
    c = V(*c); elip(m, o, tuple(c + V(-s * 2 * K, 5 * K, 0)), (13 * K, 15 * K, 17 * K), creme, False, 10)
    for i in range(4): elip(m, o, tuple(c + V(s * 7, -7, 14 - 9.5 * i) * K), (10 * K, 9 * K, 5.4 * K), creme, False, 7)
    elip(m, o, tuple(c + V(-s * 8, -2, 14) * K), (8 * K, 6 * K, 10 * K), creme, False, 7)
def bota(m, p, K, a, L, salto, da=0.):
    """L = [(X, Y, meia largura, meia altura)] do calcanhar ao bico; salto = (X, Y de cima, Y do chao, raio)."""
    z = [p(0, q[0], 0)[2] for q in L]; z0, z1 = z[0], z[-1]
    def f(t): s = (t.z - z0) / (z1 - z0); t.cor(VD); t.cor(PE, (s > .26) & (s < .66)); t.cor(PEE, (s > .26) & (s < .66) & (t.n[..., 0] > .6)); t.cor(VDE, (s <= .26) & (t.n[..., 1] < -.2)); t.cor(OU, t.y < p(0, 0, salto[2])[1] + 9 * K); return t.img
    m.tubo('pe', [(*p(a + da * i, X, Y), w * K, h * K) for i, (X, Y, w, h) in enumerate(L)], f, 12, (0, 1, 0), True, 1.5); X, Y0, Y1, r = salto; m.tubo('pe', [(*p(a, X, Y0), r * 1.15 * K, r * 1.25 * K), (*p(a, X, Y1), r * K, r * 1.05 * K)], ouro, 8, (0, 0, 1), True)
def guizo_(m, p, K, pts, pingentes, r):
    """Rabiola verde com pingentes de losango e guizo na ponta. pts = [(a, X, Y, raio)]; pingentes = [(a, X, Y do no, cor, sombra, miolo)]."""
    u = rabiola(m, 'cauda', 'quadril', [(*p(*q[:3]), q[3] * K) for q in pts], verde, (0, 2, len(pts) - 2), 8, 1.); a, X, Y = pts[-1][:3]; bola(m, u, p(a, X, Y), 9 * K, ouro, n=8); g = V(*p(a + 3, X, Y + r + 6)); R_ = r * K
    def f(t): x, y = t.x - g[0], t.y - g[1]; t.cor(OU); t.cor(OUE, y < -R_ * .45); t.cor(TINTA, (abs(t.z - g[2]) > R_ * .2) & ((np.hypot(x, y + R_ * .1) < R_ * .20) | ((abs(x) < R_ * .06) & (y < 0) & (y > -R_ * .85)))); return t.img
    sem_espelho(m, u, 'quadril', [(g[0], g[1] + R_ * np.sin(q), g[2], R_ * max(0, np.cos(q)), R_ * max(0, np.cos(q))) for q in np.radians([-90, -65, -38, -12, 12, 38, 65, 90])], f, 2.)
    for a, X, Y, A_, B_, M_ in pingentes:
        c = V(*p(a, X, Y)); bola(m, u, c, 8 * K, ouro, n=8); c = c - V(0, 52, 0) * K
        def pin(t, c=c, A_=A_, B_=B_, M_=M_): x, y = abs(t.x - c[0]) / (23 * K), abs(t.y - c[1]) / (42 * K); t.cor(A_); t.cor(B_, x + y > .80); (t.cor(M_, x + y < .36) if M_ is not None else None); return t.img
        m.tubo(u, [(c[0], c[1] + 42 * K * y, c[2], 23 * K * k, 7 * K * k) for y, k in ((1, .06), (0, 1), (-1, .04))], pin, 4, (0, 0, 1), livre=True, dens=1.8)
def disco(m, o, c, r, esp):
    """Caracol de ouro sobre disco verde, de pe no eixo do cabo (normal em x)."""
    c = V(*c)
    def f(t): q = XYZ(t) - c; d, g = np.hypot(q[..., 1], q[..., 2]) / r, np.arctan2(q[..., 1], q[..., 2] * np.sign(q[..., 0] + 1e-9)) / (2 * np.pi); t.cor(VD); t.cor(OU, (d > .76) | ((d < .66) & ((d / .34 - g) % 1 < .42))); t.cor(OUE, d > .98); return t.img
    sem_espelho(m, o, 'tronco', [(c[0] + x, c[1], c[2], r * k, r * k) for x, k in ((-esp, 0), (-esp, .9), (-esp * .5, 1), (esp * .5, 1), (esp, .9), (esp, 0))], f, 2.4, (0, 1, 0), (0, 0, 1), 12)
def arlequim(t, R, Y0, passo, larg=.46):
    """Losangos creme e ameixa em volta do membro."""
    g = np.arctan2(t.n[..., 2], t.n[..., 0]) / (2 * np.pi); t.cor(PE); t.cor(PEE, t.n[..., 1] < -.5); t.cor(AM, abs(((R.Y(t.y) - Y0) / passo) % 1 - .5) + abs((g * 2 + .25) % 1 - .5) < larg)
def tronco_(m, R, linhas, faixa, pinta, dens=2.2):
    """Corpo numa pele so, do quadril ao pescoco: linhas = [(Y, X de tras, X da frente, meia largura)] de baixo para cima; faixa = (Y do quadril, Y do tronco)."""
    Q = [(q[0], q[1], q[2], max(0, q[3])) for q in suave(np.array(linhas, float), 2)]; h = np.array([q[0] for q in Q]); w = degrau(-h, -faixa[0], -faixa[1]); G = []
    for Y, b, f, l in Q: c, d = (b + f) / 2, (f - b) / 2; G.append([R.p(l * R.k * np.sin(g) ** .92 if 0 < g < 3.14 else 0, c + d * np.cos(g), Y) for g in np.linspace(0, np.pi, 17)])
    couro(m, ['quadril', 'tronco'], np.array(G), np.repeat(np.stack([1 - w, w], -1)[:, None], 17, 1), pinta, dens, tuple(R.p(0, linhas[0][1], sum(faixa) / 2)))
def cranio(m, R, linhas, pinta, dens=4.):
    G = []
    for q in suave(np.array(linhas, float), 2): Y, b, f, l = q; l = max(0, l); c, d = (b + f) / 2, (f - b) / 2; G.append([R.p(l * R.k * np.sin(g) ** .92 if 0 < g < 3.14 else 0, c + d * np.cos(g), Y) for g in np.linspace(0, np.pi, 17)])
    molde(m, 'cabeca', G, pinta, dens); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
