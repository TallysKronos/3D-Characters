"""Kit da familia da Sinetriz (1095 a 1098): lacre de rosa, bico de pena, papel dobrado em ponta, carta e borla. a = lado, Y para baixo, z para a frente. Medidas tiradas das pranchas reduzidas a 1300 pontos de largura."""
from fitas import *
from moldura import lam, losa
from louca import gira_
PAPEL = ((0, .34), (.30, .92), (.50, 1.), (.74, .72), (1., .02)); CURTA = ((0, .55), (.35, 1.), (.68, .80), (1., .02))
def fecha_g(A, tag, G, par, centro=None):
    """Grade em aneis com as faces para fora."""
    q = G * [1, -1, 1]; i, j = G.shape[0] // 2, G.shape[1] // 4; N = np.cross(np.gradient(q, axis=0), np.gradient(q, axis=1)); c = q[i].mean(0) if centro is None else V(*centro) * [1, -1, 1]; A.em(tag); A.grade(G if (N[i] * (q[i] - c)).sum() > 0 else G[:, ::-1], par)
def rosa_(A, tag, c, n, r, e, lobos=9, par=False, m=54, fundo=.10):
    """Lacre de cera: disco de beira ondulada, com degrau por dentro. Guarda centro, normal e raio em A.RO[tag] para a pintura da rosa."""
    c, n = V(*c), uni(V(*n)); y = V(0, -1., 0); y = uni(y - n * (n @ y)); x = np.cross(n, y); w = np.linspace(0, 2 * np.pi, m + 1); on = 1 + fundo * (abs(np.cos(lobos * w / 2)) ** .55 * 1.6 - 1.1); G = []
    for k, h, o in ((.02, -.5, 0), (.80, -.5, .6), (.97, -.2, 1), (1., .25, 1), (.93, .75, 1), (.82, 1., .7), (.74, .84, .3), (.66, .86, 0), (.40, 1.05, 0), (.02, 1.15, 0)): R = r * k * (1 + (on - 1) * o); G.append(c + n * h * e + x * (np.sin(w) * R)[:, None] + y * (np.cos(w) * R)[:, None])
    G = np.array(G); q = G * [1, -1, 1]; N = np.cross(q[8] - q[7], np.gradient(q[7], axis=0)); A.em(tag); A.grade(G if (N @ (n * [1, -1, 1])).sum() > 0 else G[:, ::-1], par); A.RO = getattr(A, 'RO', {}); A.RO[tag] = (c, n, x, y, r); A.RE = getattr(A, 'RE', {}); A.RE[tag] = e
def bico_(A, tag, R, P, w, olha, esp=5., par=True):
    """Bico de caneta: losango comprido com quina no meio. Guarda o eixo em A.BI[tag] para pintar o furo e a fenda."""
    pena(A, tag, R, P, w, olha, esp, (0, 0, 0), par, 4, ((0, .52), (.06, .60), (.34, 1.), (.36, 1.), (1., .02))); A.BI = getattr(A, 'BI', {}); R, P = V(*R), V(*P); d = uni(P - R); o = V(*olha); o = uni(o - d * (o @ d)); A.BI[tag] = (R, d, np.cross(d, o), float(np.linalg.norm(P - R)), w)
def quina_(A, tag, B, T, sai, par=True, n=7, sub=3):
    """Papel dobrado: do contorno B (pontos em volta) ate a ponta T, com quinas vivas. sai = [(lado, Y, frente)] quanto cada canto estufa no meio do caminho."""
    B, T = np.array(B, float), V(*T); k = len(B); s = np.array(sai, float); B = np.concatenate([B[i] + (B[(i + 1) % k] - B[i]) * np.linspace(0, 1, sub, endpoint=False)[:, None] for i in range(k)] + [B[:1]]); s = np.concatenate([s[i] + (s[(i + 1) % k] - s[i]) * np.linspace(0, 1, sub, endpoint=False)[:, None] for i in range(k)] + [s[:1]])
    fecha_g(A, tag, np.array([B * (1 - q) + T * q + s * np.sin(np.pi * q) * (1 - .3 * q) for q in np.r_[np.linspace(0, .94, n), .995]]), par)
def elmo_(A, L, R, T, w, esp, cima=(.35, -.45, .82)):
    """Testa de coruja: faixa em V do bico (L[0]) ate a ponta T, L = [(a, Y, z, meia largura, meia grossura)], e a orelha, uma folha que nasce em R, atras do olho, e termina na mesma ponta."""
    tronco(A, 'elmo', [*L, (*T, .4, .4)], 8, True, 3, cima); pena(A, 'orelha', R, tuple(V(*T) + V(-1, 1.5, 0)), w, (.55, .1, .83), esp, (0, 0, 0), True, 8, ((0, .30), (.18, .80), (.40, 1.), (.72, .55), (1., .02)))
def carta_(A, tag, c, n, w, h, giro=0., par=True, esp=1.6):
    """Envelope fino: retangulo de papel. Guarda os eixos em A.CA[tag]."""
    c, n = V(*c), uni(V(*n)); y = V(0, -1., 0); y = uni(y - n * (n @ y)); x = np.cross(n, y); g = np.radians(giro); x, y = x * np.cos(g) + y * np.sin(g), y * np.cos(g) - x * np.sin(g); lam(A, tag, [(c - x * w + y * h, c + x * w + y * h), (c - x * w - y * h, c + x * w - y * h)], 2., esp, .02, par, tuple(n), 1, 2); A.CA = getattr(A, 'CA', {}); A.CA[tag] = (c, x, y, w, h, n)
def borla_c(A, tag, c, r, L, par=True):
    """Borla de ouro: conta em cima e saia embaixo; c = meio da conta."""
    torno(A, tag, c, [(-r * .62, .3), (-r * .45, r * .42), (0, r * .62), (r * .45, r * .42), (r * .5, r * .3), (r * .9, r * .70), (L * .55, r * .98), (L * .92, r * 1.08), (L, r * .9), (L, .3)], (0, 1, 0), 10, par)
