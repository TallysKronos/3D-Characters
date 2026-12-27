"""Kit da familia do Mofofo (973 a 976): cogumelo guarda-chuva que derrete e pinga, chapeu, camadas de manto em mechas grossas e casco aberto. Medidas do desenho: a = lado, Y para baixo, z para a frente."""
from chorume import *
def aberta(A, tag, G, para, par=False, faces=1):
    """Grade sem fecho (lado de dentro de uma cupula): vira as colunas para a face olhar na direcao `para`."""
    G = np.array(G, float); i, j = G.shape[0] // 2, G.shape[1] // 4; q = (G * [1, -1, 1]); n = np.cross(q[i + 1, j] - q[i - 1, j], q[i, j + 1] - q[i, j - 1]); p = para(G[i, j]) * [1, -1, 1]; A.em(tag); A.grade(G if n @ p > 0 else G[:, ::-1], par, faces)
def pingo(A, c, L, r, tag, par=False, n=7):
    """Gota escorrendo: fio fino que engorda embaixo."""
    c = V(*c); A.em(tag); A.tubo([c + V(0, L * s, 0) for s in (-.16, .14, .46, .66, .80, .92, 1.)], [r * k for k in (.42, .50, .44, .82, 1., .80, .15)], n, par, 0)
def cogu(A, k, c, R, H, up=(0, -1, 0), pingos=(), tronco=(), galhos=3, par=False, n=20, onda=.17, fase=0., rz=1., rp=5.):
    """Cogumelo: c = centro da beira, R raio, H altura, up = para onde aponta o alto; pingos = (graus, comprimento); tronco = [(a, Y, z, r)] de cima para baixo."""
    c, u = V(*c), uni(V(*up)); ex = uni(V(1, 0, 0) - u * u[0]); ez = np.cross(ex, u); ez = ez if ez[2] > 0 else -ez; w = np.linspace(0, 2 * np.pi, n + 1); w2 = np.linspace(0, 2 * np.pi - .004, n + 1); B = lambda q: onda * H * (.55 * np.cos(5 * q + fase) + .45 * np.cos(8 * q + 2.1 * fase + 1))
    pt = lambda r, h, q, b=0.: c + np.outer(np.sin(q) * r * R, ex) + np.outer(np.cos(q) * r * R * rz, ez) + np.outer(h * H + b * B(q), u)
    A.em('copa' + k); A.grade(np.array([pt(r, h, w, b) for r, h, b in ((.004, 1, 0), (.24, .95, 0), (.48, .81, 0), (.70, .60, 0), (.87, .34, .3), (.975, .08, .8), (1., -.10, 1.), (.93, -.18, 1.))]), par)
    aberta(A, 'forro' + k, [pt(r, h, w2, b) for r, h, b in ((.93, -.18, 1.), (.84, .02, .5), (.55, .26, 0), (.22, .38, 0), (.004, .40, 0))], lambda q: -u, par)
    for g, L in pingos: q = np.radians([g]); pingo(A, pt(.93, -.17, q, 1.)[0], L, rp * (.8 + .4 * L / 60), 'gota' + k, par)
    if len(tronco):
        T = [tuple(c + u * H * .34) + (tronco[0][3] * .8,)] + list(tronco); A.em('tronco' + k); A.tubo([q[:3] for q in T], [q[3] for q in T], 6, par, 2); b = V(*tronco[0][:3]); A.em('galho' + k)
        for i in range(galhos): q = np.array([2 * np.pi * i / galhos + .5 + fase]); e = pt(.60, .20, q)[0]; A.tubo([b, (b * .45 + e * .55) + V(0, 3, 0), e], [tronco[0][3] * .7, tronco[0][3] * .5, tronco[0][3] * .4], 5, par, 0)
def pena(A, L, centro, n=7, liso=2, par=True):
    """Mecha macia: secao em elipse, cheia por fora e chata por dentro; L = (a, Y, z, meia largura, meia altura)."""
    C = curva(L, liso); X = C[:, :3]; t = np.gradient(X, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; f = (X - np.array(centro, float)) * [1, .25, 1]; f = f - t * (f * t).sum(1)[:, None]; f /= np.linalg.norm(f, axis=1)[:, None]
    u = np.cross(t, f); w = np.linspace(0, 2 * np.pi, n + 1); r = np.maximum(C[:, 3:], .3); c = np.cos(w); A.grade(X[:, None] + np.sin(w)[None, :, None] * u[:, None] * r[:, :1, None] + np.where(c > 0, c, c * .45)[None, :, None] * f[:, None] * r[:, 1:2, None], par)
def camada(A, tag, Y0, r0, z0, TH, X, Z, Yp, w, h=.42, centro=None, abre=(0, .10, .34, .70, .97, 1.), desce=(0, .22, .46, .67, .86, 1.), larg=(.45, .86, 1., .88, .52, .04), n=7, liso=2, torce=0.):
    """Uma volta de mechas largas que nascem em Y0, abrem em S e caem em gancho; TH em graus (0 = frente, 180 = costas); X, Z, Yp = ponta em cada angulo. So o lado a >= 0; 0 e 180 ficam no eixo."""
    for i, t in enumerate(TH):
        s, c = np.sin(np.radians(t)), np.cos(np.radians(t)); eixo = abs(s) < .02; a = V(r0[0] * s, Y0, z0 + r0[1] * c); e = V(0 if eixo else X * s ** .8, Yp(t), Z(t)); ww = w(t) if callable(w) else w; L = []; lado = V(c, 0, -s) * (0 if eixo else torce)
        for f, g_, k in zip(abre, desce, larg): q = V(a[0] + (e[0] - a[0]) * f, a[1] + (e[1] - a[1]) * g_, a[2] + (e[2] - a[2]) * f) + lado * np.sin(2 * np.pi * g_); L.append((*q, max(ww * k, .3), max(ww * k * h, .3)))
        A.em(tag); pena(A, L, centro or (0, Y0, z0), n, liso, not eixo)
def lam(A, tag, L, centro, par=True, n=6, liso=2): A.em(tag); pena(A, L, centro, max(n, 7), liso, par)
