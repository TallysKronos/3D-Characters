"""Kit da Nivara (1060): pano de asa com bainha em arco, lua crescente, rosa de gomos, fio de pingentes e greva de duas pontas."""
from moldura import *
def pano(A, tag, I_, O_, corte=.22, h=1.6, par=True, barriga=0., nml=(0, 0, 1), nu=11, nv=13, liso=4):
    """Pano entre a beira de dentro I_ e a de fora O_ (da raiz a ponta); a bainha entra em arco (corte) entre as duas pontas. Na pintura: t.u < .5 = lado que olha para nml, uv_(t) devolve (u, v, frente)."""
    e = lambda P: (lambda C: np.stack([I(np.linspace(0, 1, 33), np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))] / np.linalg.norm(np.diff(C, axis=0), axis=1).sum(), C[:, i]) for i in range(3)], 1))(curva([V(*q) for q in P], liso)); B, C = e(I_), e(O_); at = lambda X, q: np.stack([I(q, np.linspace(0, 1, 33), X[:, i]) for i in range(3)], -1)
    v, u = np.meshgrid(np.linspace(0, 1, nv), (1 - np.cos(np.pi * np.linspace(0, 1, nu))) / 2 * .5 + np.linspace(0, 1, nu) * .5, indexing='ij'); q = v * (1 - corte * (4 * u * (1 - u)) ** .75); P = at(B, q) * (1 - u[..., None]) + at(C, q) * u[..., None]; N = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); N = uni(N + 1e-9); r = V(*nml); N *= 1 if (N @ r).sum() > 0 else -1
    P = P + N * (barriga * np.sin(np.pi * u) * np.sin(np.pi * np.minimum(v * .9 + .05, 1)))[..., None]; b = h * np.minimum(1, np.minimum(u, 1 - u) * 9)[..., None] * np.minimum(1, (1 - v) * 14)[..., None]; F, T = P + N * b, P - N * b
    G, r = vira(np.concatenate([F, T[:, ::-1][:, 1:]], 1), N[:, 1:-1]); A.em(tag); A.grade(G, par); A.UU = getattr(A, 'UU', {}); A.UU[tag] = np.r_[u[0], 2 - u[0][::-1][1:]][::-1 if r else 1]; return P
def uv_(A, tag, t): k = A.UU[tag]; x = I(t.u * (len(k) - 1), range(len(k)), k); return np.where(x < 1, x, 2 - x), t.v, x < 1
def lua(A, tag, c, R, giro=0., n=(0, 0, 1), cheia=.42, abre=140., par=False, lados=6, chato=.55, m=9):
    """Lua crescente no plano de normal n: giro = para onde fica a barriga (0 = embaixo, 90 = +a); cheia = grossura no meio em partes de R."""
    c, n = V(*c), uni(V(*n)); y = uni(V(0, 1, 0) - n * n[1]); x = np.cross(n * [1, -1, 1], y * [1, -1, 1]) * [1, -1, 1]; x = x * (1 if x[0] >= 0 else -1); L = []
    for k in np.linspace(-1, 1, m): g = np.radians(giro + abre * k); w = max(R * cheia * .5 * np.cos(k * np.pi / 2) ** .8, .35); r = R - w; d = x * np.sin(g) + y * np.cos(g); L.append((*(c + d * r), w, max(w * chato, .35)))
    tronco(A, tag, L, lados, par, 1, tuple(n))
def rosa(A, tag, c, r, n=(0, 0, 1), par=False, gomos=6):
    """Botao de gomos: miolo e uma volta de petalas gordas, mais as de cima."""
    c, n = V(*c), uni(V(*n)); y = V(0, -1, 0) if abs(n[1]) < .9 else V(0, 0, 1); y = uni(y - n * (n @ y)); x = np.cross(y, n); ovo(A, tag, tuple(c), r * .86, r * .86, r * .86, 9, 6, par); ovo(A, tag, tuple(c + n * r * .62), r * .44, r * .44, r * .44, 8, 5, par)
    for k in range(gomos): g = 2 * np.pi * k / gomos; ovo(A, tag, tuple(c + (x * np.cos(g) + y * np.sin(g)) * r * .56 + n * r * .24), r * .47, r * .47, r * .47, 8, 5, par)
def fio(A, tag, c, itens, par=False, n=(0, 0, 1)):
    """Pingente: itens de cima para baixo: ('b', raio) conta, ('l', raio, giro) lua, ('g', meia largura, meia altura) gota lapidada."""
    c = V(*c); y = 0.
    for q in itens:
        if q[0] == 'b': ovo(A, tag, tuple(c + V(0, y + q[1], 0)), q[1], q[1], q[1], 9, 6, par); y += 2 * q[1] - .6
        elif q[0] == 'l': lua(A, tag, tuple(c + V(0, y + q[1] * (.55 if q[2] == 0 else 1.), 0)), q[1], q[2], n, .62 if q[1] < 10 else .56, 118, par); y += (1.55 if q[2] == 0 else 1.25 if q[2] == 180 else 2.) * q[1]
        else: losa(A, tag + 'g', tuple(c + V(0, y + q[2], 0)), n, (0, -1, 0), q[1], q[2], q[1] * .8, par); y += 2 * q[2]
def greva(A, tag, c0, c1_, r0, r1, bico, par=True, n=16):
    """Canela de metal: a borda de cima abre em duas pontas nos lados e desce em V na frente; bico = altura das pontas."""
    c0, c1_ = V(*c0), V(*c1_); w = np.linspace(0, 2 * np.pi, n + 1); o = np.stack([np.sin(w), 0 * w, np.cos(w)], 1); s = abs(np.sin(w)) ** 1.6; t_ = (1 - np.cos(w)) / 2; up = -bico * (1.05 * s + .55 * t_ * (1 - s)) + bico * .45
    G = [c0 + o * (r0 * .7) + np.outer(up * .4, (0, 1, 0)), c0 + o * (r0 * (1.02 + .55 * s + .25 * t_))[:, None] + np.outer(up, (0, 1, 0)), c0 + o * (r0 * (1.12 + .16 * s))[:, None] + np.outer(up * .35 + bico * .35, (0, 1, 0)), c0 + (c1_ - c0) * .45 + o * (r0 * .55 + r1 * .5), c1_ + o * r1]
    A.em(tag); A.grade(np.array(G), par)
