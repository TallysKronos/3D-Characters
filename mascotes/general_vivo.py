"""Generais de armadura pesada (079, 105 e 117) pela ficha, em cor chapada: cara de fera em relevo e em volume, ombreira em cupula, gola, capa em asa, pe de armadura e elmo de duas placas.
p(a, X, Y) = ponto da ficha em pontos da regua (a = distancia do meio) e K = metros por ponto."""
from guerreiro_vivo import *
from couraca import cupula, beira, relevo
def borda(cor, sombra, barra, barra2, baixo=.16, lado=0., cima=0., som=.5, eixo='c', risco=None):
    """Placa chapada com barra embaixo, dos lados e em cima; o avesso fica na sombra."""
    a, b, c, d = map(c1, (cor, sombra, barra, barra2))
    def f(t):
        e = (t.c if eixo == 'c' else t.r) > som; t.cor(a); t.cor(b, e)
        if risco: risco(t)
        q = (t.r > 1 - baixo) | (t.r < cima) | (t.c < lado) | (t.c > 1 - lado) if lado else (t.r > 1 - baixo) | (t.r < cima); t.cor(c, q); t.cor(d, q & e); t.cor(b, t.c > .995); return t.img
    return f
CARA = dict(dragao=[[(.150, .108, -.055), (.088, .040, -.004), (.046, .064, -.002), (0, .038, .018)], [(.122, .018, -.042), (.076, .008, .004), (.036, .004, .014), (0, .012, .036)], [(.070, -.034, -.012), (.048, -.036, .008), (.026, -.036, .022), (0, -.030, .046)], [(.046, -.082, -.006), (.032, -.084, .010), (.016, -.086, .022), (0, -.088, .042)], [(.014, -.112, -.004), (.010, -.117, 0), (.005, -.122, .002), (0, -.130, .006)]],
            ave=[[(.156, .080, -.060), (.092, .050, -.010), (.050, .078, -.004), (0, .042, .014)], [(.142, .016, -.050), (.080, .010, .004), (.036, .006, .014), (0, .010, .034)], [(.086, -.030, -.020), (.054, -.032, .008), (.026, -.032, .026), (0, -.028, .052)], [(.034, -.066, 0), (.024, -.068, .010), (.012, -.070, .030), (0, -.072, .058)], [(.010, -.118, 0), (.007, -.122, .002), (.003, -.128, .006), (0, -.136, .012)]])
def mascara(m, osso, C, n, k, cor, sombra, tinta, olho, tipo='dragao', par=False, dens=2.2, esp=.010):
    """Cara de fera de frente, em relevo (peito, joelho, escudo): k = 1 da .30 de largura."""
    L = [[(-x * k, y * k, d * k) for x, y, d in l] + [(x * k, y * k, d * k) for x, y, d in l[-2::-1]] for l in CARA[tipo]]; c, s, i, o = map(c1, (cor, sombra, tinta, olho))
    def f(t):
        a, b = abs(t.a) / k, t.b / k; t.cor(c); t.cor(s, poli(a, b, [(.028, -.030), (.080, -.012), (.130, .020), (.090, -.050), (.040, -.100), (.016, -.130), (.020, -.080)])); t.cor(s, (b > .012) & (a < .5 * (b - .012)))
        t.cor(i, poli(a, b, [(.012, -.026), (.026, .004), (.092, .034), (.080, .004), (.046, -.022)])); t.cor(o, poli(a, b, [(.026, -.016), (.036, .001), (.076, .018), (.066, .002), (.044, -.013)]))
        if tipo == 'dragao': t.cor(i, poli(a, b, [(.007, -.090), (.016, -.078), (.019, -.090)])); t.cor(i, (abs(b + .106 - .45 * a) < .0032) & (a < .042))
        else: t.cor(i, poli(a, b, [(.004, -.044), (.012, -.036), (.010, -.054)])); t.cor(i, (a < .030) & (abs(b + .066 + .5 * a) < .0032))
        t.cor(s, t.c > .995); return t.img
    return relevo(m, osso, C, n, L, esp * max(k, .5), f, par, dens)
def fera(m, o, C, eixo, k, cor, sombra, tinta, olho, tipo='dragao', cima=(0, 1, 0), dens=2.):
    """Cabeca de fera em volume (par), com o focinho apontado para `eixo`: k = metros por ponto; 115 pontos da nuca ao focinho."""
    C, d = V(*C), uni(V(*eixo)); v = V(*cima); v = uni(v - d * (v @ d)); u = np.cross(v, d); u = u if u[2] > 0 else -u; q = lambda s, y, x=0.: tuple(C + (d * s + v * y + u * x) * k); c, s_, i, w = map(c1, (cor, sombra, tinta, olho)); T = tuple(v)
    L = [(-34, 2, 26, 24), (0, 8, 36, 30), (22, 7, 35, 24), (38, -3, 29, 19), (54, -8, 25, 16), (66, -14, 15, 10), (71, -18, 0, 0)] if tipo == 'dragao' else [(-32, 4, 28, 26), (0, 8, 40, 34), (24, 5, 37, 27), (40, 0, 21, 19), (56, -8, 13, 15), (68, -22, 7, 10), (71, -34, 0, 0)]
    def f(t):
        r = (t.p - C) / k; s, x, y = r @ d, abs(r @ u), r @ v; t.cor(c); t.cor(s_, y < (-6 - .10 * s)); t.cor(i, poli(s, y, [(-2, 31), (20, 25), (46, 4), (43, -8), (24, -2), (3, 12)]) & (x > 9)); t.cor(w, poli(s, y, [(8, 21), (23, 16), (40, 1), (26, 3), (10, 13)]) & (x > 11))
        if tipo == 'dragao': t.cor(i, (s > 12) & (abs(y + 15 + 2.5 * np.sin(s * .55)) < 1.5)); t.cor(i, (np.hypot(s - 60, y + 2) < 3) & (x > 4))
        else: t.cor(i, (s > 22) & (abs(y + 10 + .35 * (s - 22)) < 1.4))
        return t.img
    m.tubo(o, [(*q(s, y), a * k, b * k) for s, y, a, b in L], f, 10, T, True, dens); cl = dupla(cor, sombra)
    e_ = 1 if tipo == 'dragao' else .66
    for x in (1, -1):
        for P in ((((-6, 26, 26, 14), (-40, 38, 34, 13), (-84, 40, 36, 0)), ((-14, -8, 34, 12), (-60, 2, 46, 0))) if tipo == 'ave' else ()) or (((4, 28, 18, 11), (-32, 40, 28, 12), (-84, 34, 30, 0)), ((-14, -4, 30, 10), (-44, 4, 42, 9), (-74, 18, 44, 0)), ((-2, -20, 22, 8), (-28, -22, 32, 0))): m.tubo(o, [(*q(P[0][0] + (s - P[0][0]) * e_, y, x * z), r * k, r * .7 * k) for s, y, z, r in P], cl, 5, T, True, tampa=False)
    if tipo == 'dragao': m.tubo(o, [(*q(24, 25), 6 * k, 6 * k), (*q(-4, 38), 7 * k, 7 * k), (*q(-40, 46), 0, 0)], cl, 5, T, True, tampa=False)
def gola(m, p, K, X0, s, L, pinta, osso='tronco', esp=6, dens=1.6):
    """Gola em volta do pescoco: L = [(Y, raio de lado, raio de frente, bico na frente)]; s = lado para onde o perfil olha (+1 direita)."""
    chapa(m, osso, [[V(*p(rx * np.sin(g), X0 + s * rz * np.cos(g), Y + b * max(0, np.cos(g)) ** 3)) for g in np.radians(np.linspace(0, 180, 11))] for Y, rx, rz, b in L], esp * K, pinta, (1, .1, .2), True, dens)
def asa(m, p, K, T, B, fora, dentro, arco=(0, 0), dobra=9, corte=.47, esp=5, dens=1.1, s=1, fios=None, r=5, garras=()):
    """Capa em asa (par, ossos capa e capa_b): T = beira de cima e B = barra, do meio para fora, em (a, X, Y); arco = (para fora, para cima) da beira de fora; s = lado para onde o perfil olha; garras = colunas com ponta de metal."""
    n = len(T); T, B = np.array(T, float), np.array(B, float); c = np.linspace(0, 1, n); al = np.where(np.arange(n) % 2, 1, -1)
    def linha(t): q = T + (B - T) * t; q[:, 0] += arco[0] * np.sin(np.pi * t ** .8) * c ** 2; q[:, 2] -= arco[1] * np.sin(np.pi * t ** .8) * c ** 2; q[:, 1] += s * dobra * al * t ** .7 * (np.arange(n) > 0) * (np.arange(n) < n - 1); return [V(*p(*x)) for x in q]
    f1, f2, d1, d2 = map(c1, (*fora, *dentro)); G = [linha(t) for t in (0, .16, .32, corte)], [linha(t) for t in (corte - .02, .64, .82, 1)]
    def pt(a, b):
        def f(t): h = a + (b - a) * t.r; w = .10 + .42 * h; e = ((t.c * (n - 1) / 2 + .25) % 1) < w; t.cor(f1); t.cor(f2, e); v = t.c > .995; t.cor(d1, v); t.cor(d2, v & e); return t.img
        return f
    chapa(m, 'capa', G[0], esp * K, pt(0, corte), (0, 0, -1), True, dens); chapa(m, 'capa_b', G[1], esp * K, pt(corte, 1), (0, 0, -1), True, dens)
    if fios: friso(m, 'capa', [l[-1] for l in G[0]], r * K, fios, True, 6); friso(m, 'capa_b', [l[-1] for l in G[1]], r * K, fios, True, 6); friso(m, 'capa_b', G[1][-1], r * .72 * K, fios, True, 5)
    for o, q in (('capa', G[0][1][-1]), ('capa_b', G[1][0][-1])) if garras else (): elip(m, o, tuple(q), (r * 1.9 * K,) * 3, fios, True, 8)
    for i in garras: q = G[1][-1][i]; elip(m, 'capa_b', tuple(q), (r * 1.9 * K,) * 3, fios, True, 8); m.tubo('capa_b', [(*q, r * 1.3 * K, r * 1.3 * K), (*(q - V(-3, 26, 0) * K), 0, 0)], fios, 6, (0, 0, 1), True, tampa=False)
    return G
def pe_armado(m, p, K, a, X0, X1, topo, chao, w, base, dedo):
    """Pe de armadura: calcanhar em X0, bico em X1, tres placas grandes na frente."""
    z0, z1 = p(0, X0, 0)[2], p(0, X1, 0)[2]; L = z1 - z0; h = p(0, 0, topo)[1] - p(0, 0, chao)[1]; x = a * K; w = w * K; H = (0, 1, 0)
    m.tubo('pe', [(x, h * .44, z0, w * .62, h * .42), (x, h * .54, z0 + L * .22, w * .78, h * .54), (x, h * .52, z0 + L * .50, w * .86, h * .52), (x, h * .34, z0 + L * .66, w * .80, h * .33)], base, 10, H, True)
    for d in (-1, 1, 0): b = abs(d); dx = d * w * .60; m.tubo('pe', [(x + dx * .80, h * .48, z0 + L * (.40 - .05 * b), w * .36, h * (.46 - .06 * b)), (x + dx * .95, h * .44, z0 + L * (.66 - .07 * b), w * .43, h * (.44 - .05 * b)), (x + dx, h * .26, z0 + L * (.90 - .09 * b), w * .32, h * .26), (x + dx, h * .12, z0 + L * (1 - .09 * b), w * .10, h * .12)], dedo, 6, H, True, 1.3)
def elmo(m, p, K, testa, queixo, pt, pq, esp=5):
    """Duas placas sobre a cabeca: testa em cima e queixo embaixo; o olho fica no vao."""
    for L, q, o in ((testa, pt, (.3, .3, 1)), (queixo, pq, (.3, -.1, 1))): chapa(m, 'cabeca', [[p(*x) for x in l] for l in L], esp * K, q, o, True, 2.4)
def chifre(m, R, K, pts, pinta, osso='cabeca', n=7): m.tubo(osso, [(*R.p(a * K, X, Y), r * K, r * K) for a, X, Y, r in pts], pinta, n, (1, .1, 0), True, 1.3, tampa=False)
def grade(m, p, K, o, L, pinta, olha=(0, 0, 1), esp=7, dens=1.5, par=True): return chapa(m, o, [[p(*q) for q in l] for l in L], esp * K, pinta, olha, par, dens)
def rabicho(m, p, K, P, r, pinta, no_):
    """Tranca de tres pontos e meio: fita1 e fita2, com no na ponta. Devolve o fim."""
    from etrusco import tranca
    T = [V(*p(*q)) for q in P]; m.osso('fita1', 'quadril', T[0]); m.osso('fita2', 'fita1', T[2]); tranca(m, 'fita1', T[:3], r * K, pinta, r * 1.6 * K); tranca(m, 'fita2', T[2:], r * .95 * K, pinta, r * 1.6 * K)
    if no_: no(m, 'fita2', tuple(T[3]), r * 1.25 * K, no_, (0, 1, 0), False, 9)
    return T[3]
