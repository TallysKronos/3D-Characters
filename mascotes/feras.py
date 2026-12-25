"""Ajudantes do metodo da pele para feras: olho pintado na regua da cabeca, patas com garra, nos de corda, flamulas e pano de dois lados."""
from armadura import *
from etrusco import tranca
from pele import Pele, regua
def olho_pele(t, a, y, z, c, n, rx, ry, iris, onde=True, **k):
    """olhar() para cabeca de pele: a, y, z = coordenadas da regua (volta(t)); c, n = centro e para onde o olho aponta; x positivo = canto de fora."""
    n = uni(V(*n)); x = (a - c[0]) * n[2] - (z - c[2]) * n[0]; f = onde & (t.n @ n > .10) & (abs((a - c[0]) * n[0] + (z - c[2]) * n[2]) < rx * 1.6); velho = t.plano; t.plano = lambda *_: (x, y - c[1], f); olhar(t, None, None, rx, ry, iris, **k); t.plano = velho
def pata(m, p, osso, x, z, k=1., garra=None, abre=.0, longa=1.):
    """Pata de fera na pele, com tres dedos e garras soltas; k = tamanho (1 = meia largura .065)."""
    H = (0, 1, 0); g = lambda *P: [(x + q[0] * k, q[1] * k, z + q[2] * k * (longa if q[2] > 0 else 1), q[3] * k, q[4] * k) for q in P]
    p.gomo('pata', g((0, .040, -.045, .036, .036), (0, .046, 0, .050, .042), (0, .036, .040, .056, .032)), osso, .02, frente=H)
    for d in (-1, 0, 1): p.gomo('dedo', g((d * .036, .032, .040 - abs(d) * .008, .023, .028), (d * (.042 + abre), .027, .082 - abs(d) * .012, .023, .025)), osso, .006, frente=H)
    if garra: garras(m, osso, [(g((d * (.043 + abre), .030, .086 - abs(d) * .012, 0, 0))[0][:3], g((d * (.048 + abre * 1.6), .003, .136 - abs(d) * .016, 0, 0))[0][:3]) for d in (-1, 0, 1)], .0150 * k, garra)
def no(m, osso, c, r, pinta, eixo=(0, 1, 0), par=False, n=7, alto=1.):
    """No de corda em dois gomos em volta de uma vareta (eixo = direcao dela)."""
    c, e = V(*c), uni(V(*eixo)); f = V(0, 0, 1) if abs(e[2]) < .8 else V(0, 1, 0); m.tubo(osso, [(*(c + e * r * s * alto), r * w, r * w) for s, w in ((-1, .72), (-.55, 1), (0, .74), (.55, 1), (1, .72))], pinta, n, tuple(f), par, livre=not par, tang=[tuple(e)] * 5, dens=.8)
def pata_marca(x, y):
    """Mascara de pegada; x, y em volta de zero, tamanho 1."""
    o = (x / .52) ** 2 + ((y + .34) / .40) ** 2 < 1
    for u, v, a, b in ((.70, .12, .20, .27), (.26, .56, .21, .30)): o = o | (((abs(x) - u) / a) ** 2 + ((y - v) / b) ** 2 < 1)
    return o
def flamula(m, osso, a, b, larg, fundo, barra, olha=(0, 0, 1), esp=.010, marca=None, corte=.16, enviesa=.0):
    """Bandeira de a (no) ate b (ponta) com barra clara e pegada; corte = altura do bico, enviesa = um lado mais comprido."""
    a, b, o = V(*a), V(*b), uni(V(*olha)); d = b - a; h = np.linalg.norm(d); l = uni(np.cross(d, o)) * larg; G = [[a + l * w * s + d * (k + (corte * abs(s) if k == 1 else 0) * -1 + enviesa * s * (k > .5)) for s in (-1, 0, 1)] for k, w in ((0, .42), (.34, .92), (.70, 1.), (1., .96))]
    def f(t): t.cor(fundo, luz=t.luz * .5 + .30); (t.cor(marca, pata_marca((t.c - .5) * 2 * larg / (larg * .52), (.50 - t.r) * h / (larg * .52)), luz=.85) if marca is not None else None); t.cor(barra, t.beira < larg * .17, luz=t.luz * .35 + .50); return t.img
    return chapa(m, osso, G, esp, f, tuple(o), False, 1.2)
def pano2(m, osso, linhas, esp, fora, dentro, olha, par=True, dens=1.):
    """Pano com forro de outra cor: duas chapas coladas."""
    G = np.array(linhas, float); N = uni(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1))); N = N if (N @ V(*olha)).sum() > 0 else -N; chapa(m, osso, G, esp * .5, fora, olha, par, dens); chapa(m, osso, G - N * esp * 1.04, esp * .5, dentro, tuple(-V(*olha)), par, dens); return G
def gomos_pano(cor, n=3, k=.14, base=.44):
    """Pano liso com gomos claros e escuros."""
    def f(t): t.cor(cor, luz=base + k * np.cos(t.c * np.pi * 2 * n) + .08 * (1 - t.r)); return t.img
    return f
def orla(cor, barra, larg=.012, k=.45, b=.34):
    """Chapa com barra larga na beirada."""
    def f(t): t.cor(cor, luz=t.luz * k + b); t.cor(barra, t.beira < larg, luz=t.luz * .35 + .50); return t.img
    return f
