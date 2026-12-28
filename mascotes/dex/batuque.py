"""Kit da linha do Tiquim (1046 a 1050): concha em lente, pinca de crescente com dentes, pata em gota, espinho largo de juba, corda dourada com no e borlas. a = lado, Y para baixo, z para a frente. Medidas em pontos das pranchas de refs/opus-15 (1536 x 1024)."""
from pao import *
from novelo import mec
from rede import no_c
def plano(A, tag, c, n):
    """Plano de uma peca chata: centro, lado (para +a), baixo e frente. A pintura le daqui."""
    n = uni(V(*n)); ex = uni(V(n[2], 0, -n[0])); ey = np.cross(n, ex); ey = ey if ey[1] > 0 else -ey; A.PN = getattr(A, 'PN', {}); A.PN[tag] = (V(*c), ex, ey, n); return A.PN[tag]
def fora_(G):
    """Vira a grade para a face olhar para fora."""
    q = (G * [1, -1, 1]); c = q.reshape(-1, 3).mean(0); f = np.cross(q[1:, :-1] - q[:-1, :-1], q[:-1, 1:] - q[:-1, :-1]); return G[:, ::-1] if (f * (q[:-1, :-1] - c)).sum() > 0 else G
def lente(A, tag, c, n, ra, rb, giro, P, k=28, par=False):
    """Concha: elipse ra x rb no plano de normal n, com o comprido subindo giro graus para +a; P = [(altura, raio)] de tras para a frente."""
    c, ex, ey, n = plano(A, tag, c, n); g = np.radians(giro); u, v = ex * np.cos(g) - ey * np.sin(g), ex * np.sin(g) + ey * np.cos(g); w = np.linspace(0, 2 * np.pi, k + 1)
    G = np.array([c + n * h + (u * (np.cos(w) * ra * r)[:, None] + v * (np.sin(w) * rb * r)[:, None]) for h, r in P]); A.em(tag); A.grade(fora_(G), par)
def crescente(A, tag, c, n, fora, dentro, h, corte=.72, m=6, par=False, passo=26.):
    """Pinca: fora e dentro = beiras no plano (x, y), da ponta de cima a de baixo; os cantos de dentro ficam vivos. h = meia grossura; corte = grossura da beira cortada."""
    c, ex, ey, n = plano(A, tag, c, n); D = np.array(dentro, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(D, axis=0), axis=1))]; s /= s[-1]; F = curva(np.c_[np.array(fora, float), np.zeros(len(fora))], 8)[:, :2]; f = np.r_[0, np.cumsum(np.linalg.norm(np.diff(F, axis=0), axis=1))]; L = f[-1]; f /= L
    q = np.unique(np.r_[s, np.linspace(0, 1, int(L / passo))].round(4)); q = np.array([x for i, x in enumerate(q) if x in s.round(4) or min(abs(s - x)) > .012]); B = np.stack([I(q, f, F[:, i]) for i in (0, 1)], 1); C = np.stack([I(q, s, D[:, i]) for i in (0, 1)], 1); W = np.linalg.norm(C - B, axis=1); G = []
    e = np.linspace(0, 1, m + 1)
    for b, d, w in zip(B, C, W):
        g = h * min(1., w / (h * 1.5)); T = g * np.where(e < .5, 1 - (1 - np.clip(e / .5, 0, 1)) ** 3, 1 - (1 - corte) * ((e - .5) / .5) ** 2); X = b + (d - b) * e[:, None]; P = c + ex * X[:, :1] + ey * X[:, 1:]; G.append(np.concatenate([P + n * T[:, None], (P - n * T[:, None])[::-1]]))
    G = np.array(G); G[:, -1] = G[:, 0]; A.em(tag); A.grade(fora_(G), par); A.VC = getattr(A, 'VC', {}); A.VC[tag] = q; return G
def gota(A, tag, L, par=True, n=8, cima=(0, 0, 1)): tronco(A, tag, [(*q[:3], q[3], q[3] if len(q) < 5 else q[4]) for q in L], n, par, 3, cima)      # pata em gota: L = (a, Y, z, raio) ate a ponta viva
def brota(A, parte, C):
    """Devolve J(tag, L, par): espinho que nasce da pele; os n primeiros pontos pousam nela."""
    def J(tag, L, par=True, n=2, lados=7):
        P = [apoia(A, parte, [q[:3]], .3 + q[4] * .12)[0] for q in L[:n]] if n else []; mec(A, tag, [(*((0 if not par and abs(q[0]) < 1 else x), y, z), *q[3:]) for (x, y, z), q in zip(P, L)] + L[n:], C, par, lados, 3)
    return J
BOCA_C = [(280, 32), (287, 29), (294, 23), (300, 14)]
def rosto_c(A, s, Y0, dz, parte='cabeca'):
    """O rosto do Casquim em outra escala: eixo dos olhos em Y0. Devolve o mapa (a, Y, z do Casquim) -> desenho."""
    g = A.g; f = lambda a, Y, z: (a * s, Y0 + (Y - 233) * s, dz + (z - 30) * s); q = lambda *L: [(*f(*x[:3]), x[3] * s, x[4] * s) for x in L]
    g(parte, 'cranio', q((0, 140, -20, 40, 36), (0, 156, -10, 74, 66), (0, 180, 8, 94, 84), (0, 206, 20, 104, 94), (0, 236, 28, 106, 96), (0, 270, 34, 98, 90), (0, 302, 34, 72, 70), (0, 314, 34, 42, 40)), 18 * s, 2, ponta=.12)
    g(parte, 'cara', q((0, 230, 104, 52, 26), (0, 262, 116, 42, 28), (0, 288, 106, 36, 14)), 18 * s, 2, **UPF); g(parte, 'bico', q((0, 238, 134, 14, 12), (0, 252, 152, 6, 6)), 14 * s, **UPF); boca_d(g, parte, [(f(0, Y, 0)[1], w * s) for Y, w in BOCA_C], f(0, 0, 175)[2], f(0, 0, 96)[2], 6. * s)
    lingua(A, 'lingua', q((0, 302, 100, 20, 8), (0, 297, 114, 20, 8), (0, 299, 126, 13, 6), (0, 302, 131, .5, .5)), 10, 2); mec(A, 'cenho', q((1, 248, 148, 3, 3), (24, 226, 138, 9, 8), (58, 202, 116, 12, 9), (94, 186, 82, 10, 8), (128, 168, 40, .5, .5)), f(0, 220, 0), True, 7, 3); return f, q
def trancada(A, tag, L, R, r, voltas, par=True, fecha=False, n=5, liso=5, passo=None):
    """Corda grossa de dois cabos que se enrolam: R = afastamento do meio, r = grossura de cada cabo."""
    C = curva(np.array([*L[-2:], *L, *L[:3]] if fecha else L, float), liso); C = C[2 * liso:(2 + len(L)) * liso] if fecha else C; m = max(8, int(voltas * 6)); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.r_[C, C[:1]] if fecha else C, axis=0), axis=1))]; X = np.r_[C, C[:1]] if fecha else C
    q = np.linspace(0, s[-1], m + 1)[:m if fecha else m + 1]; P = np.stack([I(q, s, X[:, i]) for i in range(3)], 1); t = np.roll(P, -1, 0) - np.roll(P, 1, 0) if fecha else np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; u = uni(np.cross(t[0], (.3, .2, .93))); F = []
    for x in t: u = uni(u - x * (u @ x)); F.append(u)
    F = np.array(F); W = np.cross(t, F); g = 2 * np.pi * voltas * np.arange(len(P)) / m; v = 0.
    if fecha: v = -np.arctan2(F[-1] @ np.cross(t[0], F[0]), F[-1] @ F[0]) * np.arange(len(P)) / m
    for k in (0, np.pi): h = g + v + k; corda(A, tag, P + (F * np.cos(h)[:, None] + W * np.sin(h)[:, None]) * R, r, par, n, 1 if fecha else 1, fecha)
def pontudo(A, tag, c0, c1, P, n, frente=(0, 0, 1), par=True, m=30, fora=0.):
    """Perneira: P = [(avanco 0..1, raio, sobe nas pontas em pontos, abre nas pontas)]; n pontas, a primeira na frente (+ fora graus). Na pintura t.u = 0 na frente e t.v da boca de cima a barra e volta por dentro."""
    c0, c1 = V(*c0), V(*c1); d = c1 - c0; H = np.linalg.norm(d); d = d / H; f = V(*frente); f = uni(f - d * (f @ d)); s = np.cross(f, d); s = s if s[0] > 0 else -s; w = np.linspace(0, 2 * np.pi, m + 1); q = 1 - np.abs(np.sin((w - np.radians(fora)) * n / 2)) ** .9; G = []
    for h, r, cai, ab in P: G.append(c0 + d * (h * H + cai * q)[:, None] + (f * np.cos(w)[:, None] + s * np.sin(w)[:, None]) * (r * (1 + ab * q))[:, None])
    A.em(tag); A.grade(np.array(G), par); return d, f, s
def pe_garra(A, tag, c, D, par=True):
    """Pe de garras: peito redondo em c e dedos em gota; D = [(raiz, ponta, raio)]."""
    for a, b, r in D: a, b = V(*a), V(*b); k = b - a; gota(A, tag, [(*a, r * .62), (*(a + k * .26 - V(0, r * .22, 0)), r), (*(a + k * .60 - V(0, r * .12, 0)), r * .80), (*(a + k * .86), r * .36), (*b, .5)], par, 9, (0, -1, 0))
def punho_f(A, tag, c, eixo, frente, r, par=False, pol=1):
    """Punho fechado em volta de um cabo: eixo = direcao do cabo, frente = para onde olham os dedos."""
    c = V(*c); e = uni(V(*eixo)); f = V(*frente); f = uni(f - e * (f @ e)); s = np.cross(e, f) * pol; ovo(A, tag, c - f * r * .10, r * .92, r * .98, r * .90, 12, 7, par)
    for k in (-.66, -.22, .22, .66): p = c + e * r * k * 1.1; corda(A, tag, [p + s * r * .80 - f * r * .10, p + s * r * .62 + f * r * .62, p + f * r * 1.02 - s * r * .10, p - s * r * .60 + f * r * .66], [r * .27, r * .30, r * .30, r * .24], par, 7, 2)
    corda(A, tag, [c - s * r * .74 + e * r * .1, c - s * r * .74 + f * r * .62 + e * r * .42, c - s * r * .10 + f * r * 1.08 + e * r * .62, c + s * r * .22 + f * r * 1.02 + e * r * .60], [r * .30, r * .32, r * .28, r * .18], par, 7, 2)
def baqueta(A, tag, p0, p1, r0, r1, R, par=False):
    """Baqueta de p0 (cabo) a p1 (centro da bola de raio R)."""
    p0, p1 = V(*p0), V(*p1); L = np.linalg.norm(p1 - p0); torno(A, tag, p0, [(-r0 * .9, .4), (-r0 * .7, r0 * .8), (0, r0 * 1.1), (r0 * .8, r0 * 1.04), (L * .5, (r0 + r1) / 2), (L - R * .9, r1)], p1 - p0, 10, par); ovo(A, tag + 'b', p1, R, R, R, 14, 9, par)
