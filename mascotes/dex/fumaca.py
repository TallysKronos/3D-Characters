"""Kit da familia do Fuligato (1005 a 1008): fumaca em rolo continuo que engrossa e se enrola na ponta, franja de gomos, orelha de gato, sombrinha aberta e fechada. a = lado, Y para baixo, z para a frente."""
from cofre import *
def rolo(A, tag, L, n=12, par=False, liso=4, chato=1., reto=None):
    """Rolo de fumaca numa pele so: L = (a, Y, z, raio) da raiz a ponta. O anel nao torce ao longo da curva e as duas pontas fecham redondas."""
    C = curva(L, liso); X, r = C[:, :3], np.maximum(C[:, 3], .4); t = UN(np.gradient(X, axis=0))
    if reto: k = np.clip((X[:, 1] - reto[0]) / (reto[1] - reto[0]), 0, 1)[:, None]; k = np.maximum.accumulate(k); t = UN(t * k + V(0, 1, 0) * (1 - k))      # aneis deitados ate reto[0]: a cabeca nao entorta
    F = [uni(np.cross(t[0], (.31, .2, .93)))]
    for q in t[1:]: F.append(uni(F[-1] - q * (F[-1] @ q)))
    F = np.array(F); B = np.cross(t, F); w = np.linspace(0, 2 * np.pi, n + 1); f = lambda i, k, d: X[i] + t[i] * d * r[i] + (np.cos(w)[:, None] * F[i] + np.sin(w)[:, None] * B[i] * chato) * r[i] * k
    G = [f(0, .02, -.6), f(0, .62, -.42)] + [f(i, 1, 0) for i in range(len(X))] + [f(-1, .62, .55), f(-1, .02, .8)]; G = np.array(G); G[..., 1] = np.minimum(G[..., 1], A.chao); A.em(tag); A.grade(G, par)
def franja(A, tag, c, topo, R, V_, G, sai=9., incha=13., n=6, m=9, vira=7.):
    """Franja de fuligem clara numa peca so: casca que desce do alto e termina em gomos cheios. c = (Y, z) do centro da cabeca; R(Y) = (raio do lado, raio da frente) da cabeca;
    V_ = [(graus, Y do vao)] do lado +a, de 0 a 180; G = Y de baixo de cada gomo entre os vaos (o ultimo gomo pode cruzar as costas)."""
    v = list(V_); Q = []
    for (g0, y0), (g1, y1), b in zip(v, v[1:], G):
        for i in range(n): t = i / n; Q.append((g0 + (g1 - g0) * t, y0 + (y1 - y0) * t, b, np.sin(np.pi * t)))
    g0, y0 = v[-1]
    if g0 < 179:
        for i in range(n + 1): t = i / n; Q.append((g0 + (360 - 2 * g0) * t, y0, G[-1], np.sin(np.pi * t)))
        Q += [(360 - g, y, b, s) for g, y, b, s in Q[:-(n + 1)][::-1]]
    else: Q.append((g0, y0, G[-1], 0.)); Q += [(360 - g, y, b, s) for g, y, b, s in Q[:-1][::-1]]
    g, y, b, s = map(np.array, zip(*Q)); g = np.radians(g); s = np.clip(s, 0, 1); beira = y + (b - y) * s ** .62; H = []
    for k in np.linspace(0, 1, m) ** .8:
        Y = topo + (beira - topo) * k; r = np.array([R(q) for q in Y]); e = sai * min(1, k * 4) + incha * s ** .7 * np.sin(np.pi * np.clip(k * .92, 0, 1) ** 2.2); e = e * (1 - .35 * (k > .99)); H.append(np.stack([np.sin(g) * (r[:, 0] + e), Y, c[1] + np.cos(g) * (r[:, 1] + e)], -1))
    r = np.array([R(q) for q in beira - vira]); H.append(np.stack([np.sin(g) * (r[:, 0] - 5), beira - vira, c[1] + np.cos(g) * (r[:, 1] - 5)], -1)); A.em(tag); A.grade(np.array(H), False)
def orelha(A, tag, dentro, fora, ponta, fundo=.55, oca=.22, olha=(.25, 0, 1), m=6, curva_=.10, par=True):
    """Orelha de gato: base de `dentro` a `fora`, ponta viva; oca na frente e cheia atras. Na pintura, t.u de .56 em diante e o lado de dentro."""
    a, b, p = V(*dentro), V(*fora), V(*ponta); o = uni(V(*olha)); L = np.linalg.norm(p - (a + b) / 2); G = []; lado = uni(b - a)
    for s in np.r_[np.linspace(0, .94, m) ** .85, 1.]:
        i, j = a + (p - a) * s - lado * curva_ * L * np.sin(np.pi * s) * .5, b + (p - b) * s + lado * curva_ * L * np.sin(np.pi * s); w = np.linalg.norm(j - i) / 2 * (1.25 if .8 < s < 1 else 1) + .3; k = (i + j) / 2; e = lado * w
        G.append([k - e * np.cos(q) - o * w * fundo * 2 * np.sin(q) for q in np.linspace(0, np.pi, 6)] + [k + e * np.cos(q) * .74 + o * w * (.10 - oca * np.sin(q)) for q in np.linspace(.25, np.pi - .25, 4)] + [k - e])
    A.em(tag); A.grade(np.array(G), par)
def gancho(A, nome, L, une=5, liso=2, parte='fumo'):
    """Gancho de fumaca que nasce da massa: L = (a, Y, z, raio); fica na pele `parte`, fundido com o que encosta nele."""
    A.g(parte, nome, [(a, min(Y, A.chao - r * .8), z, r, r) for a, Y, z, r in L], une, liso)
def mechas(A, parte, L, une=5):
    """Mechas que nascem da propria pele: L = [(nome, raiz, ponta, grossura, altura, arco)]; raiz larga e ponta viva, arqueando `arco` para cima."""
    for nome, r, p, e, h, k in L:
        r, p = V(*r), V(*p); A.g(parte, nome, [(*(r + (p - r) * t - V(0, k * np.sin(np.pi * t), 0)), e * q, h * q) for t, q in ((0, 1), (.35, .86), (.68, .52), (.90, .20), (1, .05))], une, frente=(0, 1, 0), ponta=.5)
def vareta(H, P, sobe, n=4):
    """Pontos de uma vareta arqueada do no H a ponta P."""
    H, P = V(*H), V(*P); return [tuple(H + (P - H) * t - V(0, sobe * np.sin(np.pi * t ** .8), 0)) for t in np.linspace(0, 1, n + 1)]
def sombrinha(A, H, N, corte=.22, r=5., no=9., gota_=(46, 9), barriga=5.):
    """Sombrinha aberta: N = [(ponta, quanto a vareta arqueia)] da frente para tras, so o lado a >= 0. Pecas: pano0.., vara0.., no0.., fio0.. e pingo0..; `no` e o miolo."""
    W = [vareta(H, P, s) for P, s in N]; A.em('pano'); A.leque(W, corte, barriga, 6, 4, True, 0)
    for i, ((P, s), v) in enumerate(zip(N, W)):
        lado = P[0] > 1; A.em(f'vara{i}'); A.tubo(v, [r * 1.1, r, r, r * .9], 5, lado, 2); bola_(A, f'no{i}', P, no, lado, 7)
        if gota_: h, q = gota_; A.em(f'fio{i}'); A.tubo([V(*P), V(*P) + V(0, h * .55, 0)], [r * .55, r * .5], 5, lado, 0); torno(A, f'pingo{i}', P, [(h * .42, .3), (h * .52, q * .42), (h * .78, q * .85), (h * .98, q), (h * 1.14, q * .7), (h * 1.2, .3)], BX, 7, lado)
    bola_(A, 'no', H, no * 1.35, False, 10)
def fechada(A, S, R, r0, r1, gomos_=9, dente=10., funda=.62):
    """Sombrinha fechada de S (ponta) a R (boca larga): cone de pregas com a boca recortada."""
    S, R = V(*S), V(*R); d, u, v = eixos_(R - S); L = np.linalg.norm(R - S); k = gomos_ * 4; w = np.linspace(0, 2 * np.pi, k + 1); q = 1 - (1 - funda) * (.5 - .5 * np.cos(w * gomos_)); f = lambda s, r, z=0.: S + d * (L * s + z)[:, None] + (np.cos(w)[:, None] * u + np.sin(w)[:, None] * v) * r[:, None]; o = np.ones(k + 1)
    G = [f(0 * o, o * .3), f(.02 * o, r0 * o)] + [f(s * o, (r0 + (r1 - r0) * s ** .85) * (1 + (q - 1) * min(1, s * 2.5))) for s in (.2, .45, .7, .92)] + [f(o, r1 * 1.02 * q, dente * (q - funda) / (1 - funda) - dente / 2), f(.93 * o, r1 * .80 * q), f(.80 * o, r1 * .2 * o)]; A.em('dobra'); A.grade(np.array(G), False)
