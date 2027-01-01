"""Pintura e poses da familia do Portaleza (1091 a 1094): cao creme e castanho, pano vinho, ouro e porta vermelha. O movimento mora em portal.py."""
from arlequim_vivo import *
from goma_vivo import olho_b
from portal import Portal, folhas
C2 = lambda a, b: (c1(a), c1(b))
CC, CJ_, CA_ = C2('fbe6c3', 'dcb98f'), C2('fee2b4', 'd9b283'), C2('fee3bc', 'd7b48a')      # creme de crianca, jovem e adulto
TC, TJ_, TA_ = C2('e6a76d', 'c07e4a'), C2('de9b5c', 'b87342'), C2('cf8853', 'a5673c')      # caramelo
MC, MJ, MA = C2('8f5a3c', '673c29'), C2('a5683c', '744429'), C2('8d5836', '5f3a28')      # castanho das orelhas
WC, WJ, WA = C2('b24652', '87303f'), C2('a93545', '7f2532'), C2('b23645', '85242f')      # vinho
FC, FJ = C2('654039', '472a29'), C2('6d403c', '4b2a2a'); RB2, RJ2, OU_ = C2('e2545b', 'a92f3e'), C2('d2424c', '992c38'), C2('fcca2c', 'c0830f'); NR = C2('33262a', '1c1418'); PI = C2('b98f66', '8a6443')
AMC = ((206, 130, 28), (150, 82, 14), (30, 16, 12)); AMJ = ((240, 172, 40), (196, 112, 18), (34, 18, 12))
def tom(c, k=.45):
    def f(t): duo(t, t.v > -1, c, t.n @ SD > k); return t.img
    return f
def bola_t(c, b=.955):
    def f(t): duo(t, t.v > -1, c, t.n[..., 1] < -.35); t.cor(BRA, t.n @ uni(V(-.30, .55, .78)) > b); return t.img
    return f
def nariz_t(t): duo(t, t.v > -1, NR, t.n[..., 1] < -.2); t.cor(c1('8d7a80'), t.n @ uni(V(-.2, .85, .5)) > .95); return t.img
def moeda_t(t): duo(t, t.v > -1, OU_, t.v < .45); t.cor(c1('ffe98a'), (t.v > .8) & (t.n @ LUZ > .93)); return t.img
def tunel(z, Y, w, alto, Y0, e=0.):
    """Dentro do vao aumentado de e: meia elipse em cima e pilares retos embaixo."""
    return np.where(Y < Y0, np.hypot(z / (w + e), (Y - Y0) / (alto + e)) < 1, abs(z) < w + e)
def dedos_c(t, a, Y, z, c, w, Y0, Y1):
    """Tres riscos de dedo na frente da pata. c = (lado, z) do meio; w = meia largura."""
    x = abs(a) - c[0]; t.cor(TT, (z > c[1]) & (Y > Y0) & (Y < Y1) & (np.minimum(abs(x - .02 * (Y - Y0)), abs(abs(x) - w * .52 - .05 * (Y - Y0))) < w * .030))
def porta_t(A, tag, D, C, V_=None):
    """Folha: moldura mais clara, tabuas e um losango creme nas duas faces."""
    q = A.FL[tag]; z0, z1 = q['z0'], q['z1']; zm = (z0 + z1) / 2; w = abs(z1 - z0); cl = c1('d2525d')
    def f(t):
        a, Y, z = P_(A, t); s = t.n @ SD > .62; duo(t, t.v > -1, D, s); x = abs(z - z0) / w; bo = (x < .11) | (x > .89) | (Y > q['Yb'] - q['b'] * 1.2) | (Y < q['Yh'] + (q['Yt'] - q['Yh']) * np.sin(np.pi / 2 * np.clip(x, 0, 1)) ** .8 + q['b'] * 1.1); t.cor(cl, bo & ~s)
        t.cor(D[1], ~bo & (abs((x * 5 + .5) % 1 - .5) < .045)); duo(t, los(z, Y, (zm, (q['Yt'] + q['Yb']) / 2), w * .16, (q['Yb'] - q['Yt']) * .16) < 1, C, s); return t.img
    return f
def ombra(E=(0, 0, 0)): return {}
def OR(e=0, d=None, abre=0., ab=None):
    """Orelha pendurada: e ergue a raiz para fora; abre leva para a frente."""
    d = e if d is None else d; ab = abre if ab is None else ab; return {'orelha_E': (-abre, 0, e), 'orelha_D': (-ab, 0, -d), 'orelhb_E': (-.4 * abre, 0, .5 * e), 'orelhb_D': (-.4 * ab, 0, -.5 * d)}
def abana(t, n, g=16., f=0.): return {'rabo': (0, g * S(t, n, f), 0), 'rabo2': (0, .8 * g * S(t, n, f - .12), 0)}      # a ponta chega depois da raiz
def pilar(z, a=30., b=95.): f = suave_((z - a) / (b - a)); g = suave_((-z - a) / (b - a)); return f, g
def tombo(M, OL=lambda *q: {}, desce=.50, F=lambda *q, **k: {}):
    """Dano e queda de quem tem quatro patas e um vao: o arco cede, as portas batem."""
    no, L = M.no, M.L; bate = M.soma({**no, **PO(-.03 * L, -.05 * L, -.14 * L)}, Q(-5, 4, 6), CB(-12, 10, 8), {'peito': (-4, 3, 0), 'bacia': (2, 0, 0)}, PE('bE', .05, .20, -.05, -8), OR(26, 18, 10), RB(-18, 10), F(42, 30, 20, 14), BC(6))
    dano = lambda Z: cena((0, Z), (.16, bate, 'bate'), (.38, M.soma({**no, **PO(.04 * L, -.12 * L, -.10 * L)}, Q(4, -3, -5), CB(11, -8, -5), {'peito': (4, -2, 0), 'bacia': (-3, 0, 0)}, PE('bE', .10, 0, -.18), PE('D', .08, 0, -.10), OR(-8, -4, -4), RB(12, -8), F(-6, 16, 10, -4), BC(-10))), (.62, M.soma({**no, **PO(-.01 * L, -.05 * L, -.04 * L)}, CB(-3, 3, 0), PE('bE', .05, .12, -.10), PE('D', .04, 0, -.05), OR(5), F(9, 5))), (.82, M.soma({**no, **PO(0, -.02 * L, 0)}, PE('D', .03, .09, -.02), F(2, 1))), (1, Z))
    d = desce; deita = M.soma({**no, **PO(0, -d * L, -.02 * L)}, Q(2, 0, 3), {'@E': (.40 * d, 0, -.50 * d, 0, 1), '@D': (.40 * d, 0, -.50 * d, 0, 1), '@bE': (.44 * d, 0, .72 * d, 0, 1), '@bD': (.44 * d, 0, .72 * d, 0, 1)}, CB(16, 9, 9), {'peito': (3, 0, 0), 'bacia': (-2, 0, 0)}, OR(-4, 2, 6), RB(16, 6), F(58, 44, 50, 62), BC(-12))
    queda = lambda Z: cena((0, Z), (.12, bate, 'bate'), (.30, M.soma({**no, **PO(.03 * L, -.10 * L, -.08 * L)}, Q(4, 0, -6), CB(9, 0, -6), PE('bE', .12, 0, -.10), PE('D', .12, 0, -.05), OR(4), F(14, 30))), (.46, M.soma(deita, PO(0, .42 * d * L, 0), CB(-13), F(-20, -14), OR(14))), (.60, M.soma(deita, PO(0, -.04 * L, 0), CB(5), F(10, 8)), 'cai'), (.70, M.soma(deita, PO(0, .06 * L, 0), CB(-6), OR(10), F(-6, -8)), 'bate'), (.82, deita, 'cai'), (1, deita)); return dano, queda
