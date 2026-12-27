"""Kit da familia da Ceralume (993 a 996): cera que escorre em tufos e petalas, lanterna torneada, chama e asa de membrana com nervuras. a = lado, Y para baixo, z para a frente."""
from campanula import *
def tufo(A, tag, r, p, w, c, par=True, arco=.16, esp=.5, redondo=False, n=6, liso=2):
    """Mecha larga da raiz r a ponta p; c = centro do corpo, para ela arquear para fora; redondo = petala de cera, de ponta cheia."""
    r, p, c = V(*r), V(*p), V(*c); d = p - r; L = np.linalg.norm(d); o = (r + p) / 2 - c; o = o - d * (o @ d) / L ** 2; o = uni(o) * L * arco; q = ((0, .55, .7), (.38, 1, 1), (.80, .90, .9), (.96, .52, .55), (1, .02, .02)) if redondo else ((0, .72, .8), (.34, 1, 1), (.72, .60, .7), (1, .02, .02))
    mec(A, tag, [(*(r + d * t + o * np.sin(np.pi * min(t, 1)) ** .8), max(w * k, .5), max(w * esp * h, .5)) for t, k, h in q], V(0, c[1] + 400, (r[2] + p[2]) / 2) if abs(d[2]) > 1.1 * abs(d[1]) else c, par, n, liso)
def coroa(A, tag, c, r, G, comp, w, cai=.9, sai=.45, tras=0., **k):
    """Volta de tufos em torno do pescoco: c = (Y, z), r = (ra, rz); G = angulos (0 = frente, 180 = costas), so o lado a >= 0; comp e w podem ser funcao do angulo."""
    f = lambda x, g: x(g) if callable(x) else x
    for g in G: s, q = np.sin(np.radians(g)), np.cos(np.radians(g)); a = V(r[0] * s, c[0], c[1] + r[1] * q); tufo(A, tag, a, a + V(s * f(sai, g), f(cai, g), q * f(sai, g) - tras) * f(comp, g), f(w, g), (0, c[0] + 10, c[1]), 0 < g < 180, **k)
def gota(A, tag, c, h, r, par=True): pingo(A, c, h, r, tag, par, 6)
def poca(A, tag, R, h, piso, n=40, lobos=11, onda=.05, fase=0.):
    """Poca de cera no chao: R(graus) = (a, z) da beira, 0 = frente; h = altura; a beira ondula em gomos."""
    w = np.linspace(0, 2 * np.pi, n + 1); B = np.array([R(x) for x in np.degrees(w)]) * (1 - onda + 2 * onda * abs(np.cos(w * lobos / 2 + fase)) ** .7)[:, None]; B[-1] = B[0]; A.em(tag); A.grade(np.array([np.stack([B[:, 0] * k, np.full(n + 1, piso - h * y), B[:, 1] * k], 1) for k, y in ((.01, 1.05), (.70, 1.02), (.86, .94), (.95, .76), (1, .42), (.99, .14), (.95, 0), (.01, 0))]), False)
def chama(A, tag, L, n=12): tronco(A, tag, L, n, False, 3, (0, 0, 1))
def lanterna(A, k, c, e, corpo, S=1., par=False, n=12):
    """Lanterna: c = alto, e = eixo para baixo; corpo = [(tipo, [(avanco, raio)])] com tipo 'metal' ou 'vidro'."""
    for i, (tipo, P) in enumerate(corpo): torno(A, tipo + k + (str(i) if tipo == 'metal' else ''), c, [(h * S, max(r * S, .2)) for h, r in P], e, n, par)
def asa_(A, tag, N, corte, r=4., barriga=0., nu=7, nv=4, par=True):
    """Asa de membrana: N = nervuras (listas de pontos da raiz a ponta), corte = quanto cada beira entra."""
    A.em(tag); A.leque(N, corte, barriga, nu, nv, par, r)
def casco_(A, tag, a, z, Y0, Y1, r, n=12): casco(A, tag, a, z, Y0, Y1, r, n)
