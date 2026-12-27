"""Kit da familia do Cacareco (1001 a 1004): pata de caranguejo com unha, chave, barra chanfrada, anel, ovo e casca em aneis. a = lado, Y para baixo, z para a frente."""
from ferro import *
def viga(A, tag, L, nor, w, d, par=False, ch=.3, fecha=False):
    """Barra de corte retangular chanfrado pelo caminho L; nor = para onde olha a face larga (um vetor ou um por ponto); w, d = meia largura e meia grossura."""
    L = np.array(L, float); n = len(L); nor = np.broadcast_to(np.array(nor, float), (n, 3)); w, d = np.broadcast_to(w, n), np.broadcast_to(d, n); t = np.gradient(L, axis=0) if not fecha else np.roll(L, -1, 0) - np.roll(L, 1, 0); t = UN(t); s = UN(np.cross(t, nor)); u = np.cross(s, t); c = 1 - ch
    q = np.array([(1, c), (c, 1), (-c, 1), (-1, c), (-1, -c), (-c, -1), (c, -1), (1, -c), (1, c)]); f = lambda i, k, dz=0.: L[i] + t[i] * dz + (s[i] * (q[:, :1] * (w[i] - d[i] * (1 - 1)) * k) + u[i] * (q[:, 1:] * d[i] * k))
    G = [f(i, 1) for i in range(n)]; G = G + G[:1] if fecha else [f(0, .02, -.6), f(0, .97), *G, f(n - 1, .97), f(n - 1, .02, .6)]; A.em(tag); A.grade(np.array(G), par)
def anel(A, tag, c, nor, R, r, par=False, n=12, m=5, chato=1.):
    """Argola de eixo nor; chato < 1 achata a grossura."""
    c, e = V(*c), uni(V(*nor)); f = uni(np.cross(e, (.13, 1, .21))); s = np.cross(e, f); w, h = np.linspace(0, 2 * np.pi, n + 1), np.linspace(0, 2 * np.pi, m + 1); A.em(tag); A.grade(np.array([[c + (f * np.cos(a) + s * np.sin(a)) * (R + r * np.cos(b)) + e * r * chato * np.sin(b) for b in h] for a in w]), par)
def ovo(A, tag, c, rx, ry, rz, n=16, m=8, par=False, e=BX): torno(A, tag, c, [(-ry * np.cos(q), max(rx * np.sin(q), .3)) for q in np.linspace(.04, np.pi - .04, m)], e, n, par, rz / rx)
def pata(A, tag, L, par=True, n=9, liso=3):
    """Pata inteirica: braco que engorda e fecha em unha; L = (a, Y, z, raio). Na pintura t.v corre da raiz a ponta."""
    C = curva(L, liso); A.em(tag); A.tubo([tuple(q[:3]) for q in C], [max(q[3], .4) for q in C], n, par, 0)
def casca(A, tag, S, n=24, sobe=None, par=False):
    """Pele em aneis deitados: S = [(Y, meia largura, z da frente, z de tras[, a])]; sobe(graus, i) desce ou ergue cada ponto."""
    w = np.linspace(0, 2 * np.pi, n + 1); G = []
    for i, q in enumerate(S): Y, r, f, b = q[:4]; dy = np.array([sobe(np.degrees(x), i) if sobe else 0. for x in w]); G.append(np.stack([np.sin(w) * r, Y + dy, np.where(np.cos(w) > 0, np.cos(w) * (f - (f + b) / 2), np.cos(w) * ((f + b) / 2 - b)) + (f + b) / 2], -1))
    A.em(tag); A.grade(np.array(G), par)
def chave_(A, k, P, Q, nor, S=1., tipo='trevo', dente=1.):
    """Chave de P (alto da haste) a Q (ponta). trevo = tres voltas; anel = uma argola. nor = para onde olha a face."""
    P, Q = V(*P), V(*Q); u = uni(P - Q); T = np.linalg.norm(P - Q); z = V(*nor); z = uni(z - u * (z @ u)); v = np.cross(u, z); v = v if v[0] > 0 else -v; f = lambda x, y, h=0.: tuple(P + (v * x + u * y + z * h) * S); g = lambda x, y, h=0.: tuple(Q + (v * x + u * y + z * h) * S)
    if tipo == 'trevo':
        C = [(0, -6), (-24, -18), (-56, -20), (-83, 2), (-84, 32), (-62, 52), (-32, 48), (0, 38), (32, 48), (62, 52), (84, 32), (83, 2), (56, -20), (24, -18), (0, -6)]; A.em('volta' + k); A.tubo([f(x, y) for x, y in C], [16.5 * S] * 2, 7, False, 2); anel(A, 'volta' + k, f(0, 77), z, 34 * S, 16 * S, False, 14, 6)
    else: anel(A, 'volta' + k, f(0, 22), z, 22 * S, 9 * S, False, 14, 6)
    r = 23 if tipo == 'trevo' else 11; torno(A, 'haste' + k, tuple(P), [(-6 * S, .3), (-5 * S, r * .8 * S), (T - 4 * S, r * S), (T, r * .82 * S), (T + .5, .3)], -u, 10); aro_(A, 'aroc' + k, f(0, -52 if tipo == 'trevo' else -14), (30 if tipo == 'trevo' else 12) * S, r * 1.42 * S, -u, 12, dentro=.5)
    q = dente; viga(A, 'dente' + k, [g(r * .6, 46 * q), g(46 * q, 46 * q)], z, 32 * q * S, 11 * q * S); [viga(A, 'dente' + k, [g(38 * q, y * q), g(78 * q, y * q)], z, 11 * q * S, 11 * q * S) for y in (25, 67)]
    return f, g, u, v, z
def chapa(A, tag, c, w, h, d, tomba=0., par=False, r=.18, w1=None):
    """Como a de campanula.py, mas fechada no centro: la sobra uma fresta quando a chapa e mais alta que larga."""
    g = np.radians(tomba); up, nz = V(0, -np.cos(g), -np.sin(g)), V(0, -np.sin(g), np.cos(g)); w1 = w1 or w; L = []
    for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for a in (0, 45, 90): x = np.radians(a0 + a); L.append((sx * (1 - r) + r * np.cos(x), sy * (1 - r * w / h) + r * w / h * np.sin(x)))
    L = np.array(L + L[:1]); W = np.where(L[:, 1] > 0, w, w1) / 2; f = lambda k, z, j=None: V(*c) + (L[:, :1] * W[:, None] * k) * V(1, 0, 0) + L[:, 1:] * (h / 2 * (k if j is None else j)) * up + nz * z; q = 1 - .07 * w / h
    A.em(tag); A.grade(np.array([f(.96, -d / 2), f(1, -d / 3), f(1, d / 4), f(.93, d / 2, q), f(.5, d / 2), f(.0, d / 2)]), par); return nz
def buraco(A, c, d, tomba, r, sobe=0., tag='buraco'):
    """Buraco da fechadura recortado em geometria, rente a face da chapa (c, d, tomba iguais aos dela): roda em cima e saia embaixo. sobe = quanto a roda fica acima do centro."""
    g = np.radians(tomba); up, nz = V(0, -np.cos(g), -np.sin(g)), V(0, -np.sin(g), np.cos(g)); o = V(*c) + up * (sobe - r * .75) + nz * (d / 2)
    L = [(r * np.cos(x), r * .75 + r * np.sin(x)) for x in np.radians(np.linspace(-58, 238, 13))] + [(-r * .84, -r * 1.75), (0, -r * 1.75), (r * .84, -r * 1.75)]; L = np.array(L + L[:1])
    f = lambda k, z: o + L[:, :1] * k * V(1, 0, 0) + L[:, 1:] * k * up + nz * z; A.em(tag); A.grade(np.array([f(1., -1.), f(1., .7), f(.5, .7), f(0., .7)]), False)
