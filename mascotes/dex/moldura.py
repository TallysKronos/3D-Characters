"""Kit do trio Azurak, Nivara e Ignidra (1059 a 1061): placa ou pena de pano com moldura em relevo, manto em casca, joia lapidada, no de flor, laco de fita e labareda. a = lado, Y para baixo, z para a frente."""
from batuque import *
from cofre import ovo, anel, viga
from truque import casca_
def vira(G, N):
    """Fecha a folha sem colar a ultima coluna na primeira: colada, a pintura trata a peca como tubo e perde o lado das placas largas. Devolve (grade, virou?), com a frente para N."""
    G = np.array(G, float); q = np.array([1, -1, 1]); G[:, -1] += (G[:, 1] - G[:, 0]) * 2e-3 + 1e-3; n = np.cross(np.gradient(G * q, axis=0), np.gradient(G * q, axis=1)); r = (n[:, 1:N.shape[1] + 1] * (N * q)).sum() < 0; return (G[:, ::-1] if r else G), bool(r)
def lam(A, tag, S, b=5., h=3., copa=.10, par=True, nml=None, liso=1, sub=2):
    """Placa com moldura: S = [(ponto da beira 1, ponto da beira 2)] da raiz a ponta; b = largura da moldura, h = meia grossura, copa = quanto o campo estufa, nml = para onde olha.
    Na pintura t.u * 12: 0..2 e 6..8 moldura, 2..3 e 5..6 degrau, 3..5 campo, 8..12 verso. A.LM[tag] guarda as medidas."""
    S = [(V(*(p if hasattr(p, '__len__') else s)), V(*(q if hasattr(q, '__len__') else s))) for s in S for p, q in [s if len(s) == 2 else (s, s)]]
    if liso > 1: B, C = (curva([s[i] for s in S], liso) for i in (0, 1))
    else: k = np.linspace(0, len(S) - 1, (len(S) - 1) * sub + 1); B, C = (np.stack([I(k, range(len(S)), [s[i][j] for s in S]) for j in range(3)], 1) for i in (0, 1))
    W = C - B; w = np.linalg.norm(W, axis=1); M = (B + C) / 2; t = np.gradient(M, axis=0); s = W / (w[:, None] + 1e-9)
    for i in range(len(s)):
        if w[i] < 1.5: s[i] = s[i - 1] if i else W[1] / (w[1] + 1e-9)
    N = np.cross(t, s); N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9; r = V(*nml) if nml is not None else V(M[0][0] * .8, 0, M[0][2]); N *= 1 if (N @ r).sum() > 0 else -1; G = []
    for p, d, n, x in zip(B, s, N, w):
        e = min(b, x * .40); g = min(h, x * .30 + .15); c = copa * x; G.append([p + d * u + n * k for u, k in ((0, 0), (e * .25, g), (e, g), (e * 1.2, g * .45), (x / 2, g * .45 + c), (x - e * 1.2, g * .45), (x - e, g), (x - e * .25, g), (x, 0), (x - e * .25, -g * .6), (x / 2, -g * .6), (e * .25, -g * .6), (0, 0))])
    G, r = vira(G, np.repeat(N[:, None], 7, 1)); A.em(tag); A.grade(G, par); v = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).max(1))]; A.LM = getattr(A, 'LM', {}); A.LM[tag] = dict(r=r, v=v / v[-1], w=w, L=np.r_[0, np.cumsum(np.linalg.norm(np.diff(M, axis=0), axis=1))]); return G
def losa(A, tag, c, n, cima, w, h, e, par=False, dupla=True):
    """Joia em losango, quatro facetas vivas por face: w, h = meias medidas, e = altura da quina."""
    A.LC = getattr(A, 'LC', {}); A.LC.setdefault(tag, []).append(tuple(c)); c, n = V(*c), uni(V(*n)); y = V(*cima); y = uni(y - n * (n @ y)); x = np.cross(y, n); O = [c + y * h, c + x * w, c - y * h, c - x * w]
    for q in (1, -1) if dupla else (1,):
        t_ = c + n * e * q
        for a, b in zip(O, O[1:] + O[:1]): G = np.array([[a, b], [t_, t_ + (b - a) * 1e-3]]); f = np.cross((b - a) * [1, -1, 1], (t_ - a) * [1, -1, 1]); A.em(tag); A.grade(G if f @ (n * q * [1, -1, 1]) < 0 else G[:, ::-1], par)
def florno(A, tag, c, r, n=(0, 0, 1), petalas=4, esp=.24, par=True, giro=45., lados=6, sai=.12):
    """No de flor: alcas de corda em volta de um miolo."""
    c, n = V(*c), uni(V(*n)); y = uni(V(0, -1, 0) - n * -n[1]); x = np.cross(y, n)
    for k in range(petalas): g = np.radians(giro + 360 * k / petalas); d, s = y * np.cos(g) + x * np.sin(g), x * np.cos(g) - y * np.sin(g); corda(A, tag, [tuple(c + d * r * p + s * r * q + n * r * m) for p, q, m in ((.16, 0, .1), (.52, .34, sai), (.92, .20, 0), (.92, -.20, 0), (.52, -.34, sai))], r * esp, par, lados, 2, True)
    ovo(A, tag, tuple(c + n * r * .18), r * .30, r * .30, r * .30, 8, 5, par)
def lacof(A, tag, c, n, P, w, e=4., no=8., par=False):
    """Laco de fita: P = [(ponta, alca?)]; alca abre em asa, fita desce e termina reta. w = meia largura na ponta."""
    c, n = V(*c), uni(V(*n))
    for p, alca in P: p = V(*p); d = p - c; k = w * (1. if alca else .9); tronco(A, tag, [(*(c + d * q + n * m * e), k * a, e * h) for q, a, h, m in (((.04, .22, .8, 0), (.40, .62, 1.3, .6), (.80, 1., 1.3, .5), (.97, .96, 1., .1), (1., .70, .3, 0)) if alca else ((.04, .24, .8, 0), (.35, .50, .9, .3), (.70, .80, .8, .2), (.985, 1., .7, 0), (1., .96, .1, 0)))], 8, par, 1, tuple(n))
    ovo(A, tag, tuple(c + n * e * .5), no, no, no * .9, 9, 6, par)
def fogo(A, tag, L, w, par=False, chato=.62, n=8, liso=3, cima=(0, -1, 0), forma=(.70, 1., .92, .62, .01)):
    """Labareda em S: larga no meio e ponta viva."""
    W = np.interp(np.linspace(0, 1, len(L)), np.linspace(0, 1, len(forma)), forma) * w; tronco(A, tag, [(*q, max(k * chato, .4), max(k, .4)) for q, k in zip(L, W)], n, par, liso, cima)
def chifre_g(A, tag, L, n=8, par=False, cima=(0, -1, 0), liso=3): tronco(A, tag, L, n, par, liso, cima)      # garra ou chifre: L = (a, Y, z, meia largura, meia altura)
def anel_z(A, tag, c, r, rz, alt, Yd, esp=5., par=True, n=24, e=(0, 1, 0), dentro=-2):
    """Tornozeleira em bico: alt = altura da faixa; Yd(graus) sobe ou desce a volta (0 = frente, 90 = +a)."""
    c = V(*c); w = np.linspace(0, 2 * np.pi, n + 1); o = np.stack([np.sin(w), 0 * w, np.cos(w)], 1); d = np.array([Yd(np.degrees(x)) for x in w]); G = [c + o * [r + k, 0, rz + k] + np.outer(alt * q + d, (0, 1, 0)) for q, k in ((-.5, dentro), (-.5, esp * .7), (-.40, esp), (.40, esp), (.5, esp * .7), (.5, dentro))]; G = np.array(G); A.em(tag); A.grade(G if dentro == -2 else vira(G, np.repeat(o[None, :, :], len(G), 0)[:, 1:-1])[0], par)
def aro_t(A, tag, c, P, e=(0, 1, 0), n=16, par=True):
    """Argola fechada de torno(), com as tampas para o lado certo: P = [(avanco, raio)] comeca e acaba no raio de dentro."""
    c, e = V(*c), uni(V(*e)); f = V(0, 0, 1) - e * e[2]; f = uni(f if np.linalg.norm(f) > .1 else V(0, -1, 0) + e * e[1]); s = np.cross(e, f); w = np.linspace(0, 2 * np.pi, n + 1); o = f * np.cos(w)[:, None] + s * np.sin(w)[:, None]; G = np.array([c + e * h + o * r for h, r in P]); A.em(tag); A.grade(vira(G, np.repeat(o[None], len(G), 0)[:, 1:-1])[0], par)
def dedo_g(A, tag, D, n=8, par=True, cima=(0, -1, 0)):
    """Garras do pe: D = [(raiz, ponta, raio)], arqueadas para cima."""
    for a, b, r in D: a, b = V(*a), V(*b); k = b - a; tronco(A, tag, [(*a, r * .80, r * .9), (*(a + k * .30 - V(0, r * .45, 0)), r, r * 1.05), (*(a + k * .66 - V(0, r * .35, 0)), r * .72, r * .78), (*b, .4, .4)], n, par, 2, cima)
