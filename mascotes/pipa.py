"""Mons de pipa: varetas, esferas, remendo, laco de rabiola e flor de cerejeira."""
from dobra import *
from pomar import tufos
PELE, AGUA = rampa('b07c5c', 'dba980', 'f4d0a4', 'fde4c4'), rampa('07454f', '0b6974', '128893', '33a7ad')
MEL, TERRA = rampa('8a4a0c', 'c67610', 'f09c1c', 'fcc04a'), rampa('3a1c14', '7a4630', 'c08a62')
ALVO, CEREJA = rampa('a08c90', 'cfbfba', 'efe4da', 'fcf6ed'), rampa('a83850', 'da5468', 'f07a88', 'fba4aa')
RUBRO, GRAFITE = rampa('560e20', '86182e', 'ae263e', 'cc4256'), rampa('1c1920', '2e2a34', '423d48', '575160')
tom = lambda r, k=.62, b=.32: lambda t: t.cor(r, luz=t.luz * k + b).img

def bola(m, osso, c, r, pinta, par=False, n=6):
    c = V(*c); m.tubo(osso, [(*(c + V(0, y * r, 0)), k * r, k * r) for y, k in ((1, 0), (.5, .87), (-.5, .87), (-1, 0))], pinta, n, par=par, tampa=False, livre=not par)
def vareta(m, osso, a, b, r, pinta, par=False, n=4):
    a, b = V(*a), V(*b); f = V(0, 1, 0) if abs(uni(b - a)[1]) < .8 else V(0, 0, 1)
    m.tubo(osso, [(*a, r, r), (*b, r, r)], pinta, n, tuple(f), par, tampa=False, livre=not par, dens=.6)
def remendo(t, x, y, r, giro=.2):
    """Retalho claro com pontos escuros em volta; x, y = coordenadas no pano, com zero no centro."""
    k, s = np.cos(giro), np.sin(giro); a, b = x * k + y * s, -x * s + y * k; d = np.maximum(abs(a), abs(b)); w = np.where(abs(a) > abs(b), b, a)
    t.cor(TERRA, (d < r * 1.28) & (d > r * .72) & (abs((w / r * 1.5 + .5) % 1 - .5) < .20), luz=.1); t.cor(PELE, d < r, luz=.72); t.cor(TERRA, (d < r) & (d > r * .74) & (abs((w / r * 1.5 + .5) % 1 - .5) < .20), luz=.1)
def cerejeira(t, x, y, r):
    d, a = np.hypot(x, y), np.arctan2(x, y); g = abs(((a / (2 * np.pi) * 5 + .5) % 1) - .5) * 2           # 0 no meio da petala, 1 entre petalas
    t.cor(CEREJA, d < r * np.where(g < .22, .84 + .7 * g, 1.10 - .62 * g ** 2), luz=.62); t.cor(ALVO, (d < r * .42) & (g < .16), luz=.9); t.cor(ALVO, (d < r * 1.1) & (g > .93), luz=.9)
def laco_fita(m, osso, c, lado, alto, tam, pinta):
    """Laco de rabiola: duas asas dobradas no meio e o no."""
    c, l, a = V(*c), uni(V(*lado)), uni(V(*alto)); n = np.cross(l, a)
    for s in (1, -1):
        meio = c + l * s * tam * .97 + n * tam * .16; f = lambda t: (t.sombra(np.linalg.norm(t.p - c, axis=-1) < tam * .42, .22).cor(MEL, luz=t.luz * .5 + .36), t.img)[1]
        for e in (1, -1): m.placa(osso, [c, c + l * s * tam + a * e * tam * (.62 if e > 0 else .70), meio], f, f, olha=tuple(n), livre=True)
    bola(m, osso, c, tam * .22, liso(MEL, .1), n=5)
def cinta(m, osso, c, rx, ry, r, pinta, n=12):
    """Tira em volta do corpo, no plano x-y."""
    th = np.linspace(0, 2 * np.pi, n + 1); m.tubo(osso, [(c[0] + rx * np.sin(a), c[1] + ry * np.cos(a), c[2], r, r) for a in th], pinta, 4, (0, 0, 1), tampa=False, livre=True, corte=[(np.sin(a), np.cos(a), 0) for a in th], tang=[(np.cos(a), -np.sin(a), 0) for a in th])
def petala(m, osso, a, b, r, pinta):
    """Gomo da rabiola: botao que abre em pontas soltas."""
    a, b = V(*a), V(*b); d = b - a; q = uni(np.cross(d, V(1, 0, 0))); m.tubo(osso, [(*a, r * .28, r * .28), (*(a + d * .42), r, r * .8), (*(a + d * .80), r * .45, r * .4)], pinta, 6, tuple(q), tampa=False, livre=True)
    for v, k in ((V(1, 0, 0), .92), (V(-1, 0, 0), .92), (q, .86), (-q, .98)): p = a + d * .40 + v * r * .42; m.tubo(osso, [(*p, r * .50, r * .50), (*(a + d * k + v * r * .72), 0, 0)], pinta, 4, tuple(q), tampa=False, livre=True)
